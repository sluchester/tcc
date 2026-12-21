// Overlay experimental ESP-IDF, sem dependencias Arduino.
#include "rf_adapter.h"
#include "rf_metrics.h"
#include "rf_profile.h"
#include "ev1527.hpp"
#include <cstring>
#include <cstdlib>
#include <cinttypes>
#include <driver/gpio.h>
#include <driver/spi_master.h>
#include <esp_timer.h>
#include <esp_system.h>
#include <esp_rom_sys.h>
#include <esp_log.h>
#include <nvs.h>
#include <freertos/FreeRTOS.h>
#include <freertos/queue.h>
#include <freertos/task.h>
#include <esp_matter.h>
#include <esp_matter_client.h>
#include <esp_matter_console.h>
#include <app-common/zap-generated/cluster-objects.h>

static constexpr gpio_num_t CS=GPIO_NUM_27,RX=GPIO_NUM_25;
static const char *TAG="rf_adapter";
static spi_device_handle_t spi;
static QueueHandle_t edges,controls;
static portMUX_TYPE irq_mux=portMUX_INITIALIZER_UNLOCKED;
static uint32_t lost=0,edge_seq=0;
static int64_t previous_edge=0;
struct Edge {int64_t at;uint32_t duration,sequence;uint8_t level;};
struct Control {char op;};
extern uint16_t switch_endpoint_id;

static esp_err_t transaction(uint8_t address,uint8_t value,uint8_t *readback=nullptr){
  // Bus exclusivo desta tarefa. CS manual permite esperar CHIP_RDYn com timeout.
  gpio_set_level(CS,0);int64_t start=esp_timer_get_time();
  while(gpio_get_level(GPIO_NUM_19)){
    if(esp_timer_get_time()-start>10000){gpio_set_level(CS,1);return ESP_ERR_TIMEOUT;}
  }
  spi_transaction_t tr={};tr.flags=SPI_TRANS_USE_TXDATA|SPI_TRANS_USE_RXDATA;
  tr.length=16;tr.tx_data[0]=address;tr.tx_data[1]=value;
  esp_err_t e=spi_device_polling_transmit(spi,&tr);gpio_set_level(CS,1);
  if(e==ESP_OK && readback) { *readback=tr.rx_data[1]; }
  return e;
}
static esp_err_t strobe(uint8_t command){
  gpio_set_level(CS,0);int64_t start=esp_timer_get_time();
  while(gpio_get_level(GPIO_NUM_19)){
    if(esp_timer_get_time()-start>10000){gpio_set_level(CS,1);return ESP_ERR_TIMEOUT;}
  }
  spi_transaction_t tr={};tr.flags=SPI_TRANS_USE_TXDATA;tr.length=8;tr.tx_data[0]=command;
  esp_err_t e=spi_device_polling_transmit(spi,&tr);
  if(e==ESP_OK && command==0x30){
    start=esp_timer_get_time();
    while(gpio_get_level(GPIO_NUM_19)){
      if(esp_timer_get_time()-start>10000){e=ESP_ERR_TIMEOUT;break;}
    }
  }
  gpio_set_level(CS,1);return e;
}
static esp_err_t radio_init(){
  gpio_set_direction(CS,GPIO_MODE_OUTPUT);gpio_set_level(CS,1);
  gpio_set_direction(GPIO_NUM_26,GPIO_MODE_INPUT); // TX inativo nesta etapa
  spi_bus_config_t bus={};bus.mosi_io_num=23;bus.miso_io_num=19;bus.sclk_io_num=18;
  bus.quadwp_io_num=-1;bus.quadhd_io_num=-1;
  esp_err_t e=spi_bus_initialize(SPI2_HOST,&bus,SPI_DMA_DISABLED);if(e!=ESP_OK)return e;
  spi_device_interface_config_t dev={};dev.clock_speed_hz=1000000;dev.mode=0;dev.spics_io_num=-1;dev.queue_size=1;
  e=spi_bus_add_device(SPI2_HOST,&dev,&spi);if(e!=ESP_OK)return e;
  gpio_set_level(CS,0);esp_rom_delay_us(10);gpio_set_level(CS,1);esp_rom_delay_us(50);
  e=strobe(0x30);if(e!=ESP_OK)return e;vTaskDelay(pdMS_TO_TICKS(5));
  uint8_t part=0,version=0;
  e=transaction(0xF0,0,&part);if(e!=ESP_OK)return e;
  e=transaction(0xF1,0,&version);if(e!=ESP_OK)return e;
  ESP_LOGI(TAG,"PARTNUM=%02X VERSION=%02X",part,version);
  if(part!=0 || version==0 || version==255)return ESP_ERR_NOT_FOUND;
  for(unsigned a=0;a<47;a++){e=transaction(a,RF_REGS[a]);if(e!=ESP_OK)return e;}
  e=strobe(0x33);if(e!=ESP_OK)return e; // SCAL
  vTaskDelay(pdMS_TO_TICKS(10));
  e=strobe(0x34);if(e!=ESP_OK)return e; // SRX
  vTaskDelay(pdMS_TO_TICKS(10));
  uint8_t state=0;e=transaction(0xF5,0,&state);
  if(e!=ESP_OK)return e;
  ESP_LOGI(TAG,"MARCSTATE=%u",state&31);
  return (state&31)==13?ESP_OK:ESP_ERR_INVALID_STATE;
}
static void edge_isr(void*){
  int64_t now=esp_timer_get_time();
  int level=gpio_get_level(RX);
  int64_t dt=now-previous_edge;previous_edge=now;
  Edge e={now,static_cast<uint32_t>(dt>UINT32_MAX?UINT32_MAX:dt),++edge_seq,static_cast<uint8_t>(!level)};
  BaseType_t wake=pdFALSE;
  if(xQueueSendFromISR(edges,&e,&wake)!=pdTRUE){
    portENTER_CRITICAL_ISR(&irq_mux);++lost;portEXIT_CRITICAL_ISR(&irq_mux);
  }
  if(wake)portYIELD_FROM_ISR();
}
static void matter_action(bool on){
  using namespace esp_matter;
  using namespace chip::app::Clusters;
  client::request_handle_t req;
  req.type=client::INVOKE_CMD;
  req.command_path=chip::app::CommandPathParams(0,0,0,0,{});
  req.command_path.mClusterId=OnOff::Id;
  req.command_path.mCommandId=on?OnOff::Commands::On::Id:OnOff::Commands::Off::Id;
  lock::ScopedChipStackLock guard(portMAX_DELAY);
  esp_err_t result=client::cluster_update(switch_endpoint_id,&req);
  ESP_LOGI(TAG,"DISPATCH,t_us=%" PRId64 ",action=%s,queue_result=%s",esp_timer_get_time(),on?"on":"off",esp_err_to_name(result));
  // Resultado de enfileiramento NAO e confirmacao fisica do destino.
}
static esp_err_t console_handler(int argc,char **argv){
  if(rf_metrics_active() && !(argc==1 && !strcmp(argv[0],"status"))) return ESP_ERR_INVALID_STATE;
  Control c={0};
  if(argc==2 && !strcmp(argv[0],"learn")){
    if(!strcmp(argv[1],"a")) { c.op='a'; }
    if(!strcmp(argv[1],"b")) { c.op='b'; }
  }else if(argc==1 && !strcmp(argv[0],"status"))c.op='s';
  else if(argc==1 && !strcmp(argv[0],"clear"))c.op='c';
  else if(argc==2 && !strcmp(argv[0],"action")){
    if(!strcmp(argv[1],"on")) { c.op='1'; }
    if(!strcmp(argv[1],"off")) { c.op='0'; }
  }
  if(!c.op){printf("matter esp rf learn a|b / status / clear / action on|off\n");return ESP_ERR_INVALID_ARG;}
  return xQueueSend(controls,&c,0)==pdTRUE?ESP_OK:ESP_ERR_TIMEOUT;
}
static void worker(void*){
  uint32_t a=RF_CODE_A,b=RF_CODE_B;
  nvs_handle_t nv;
  ESP_ERROR_CHECK(nvs_open("rf_map",NVS_READWRITE,&nv));
  // Uma chave ausente usa o perfil exportado; clear persiste zeros para desabilitar.
  nvs_get_u32(nv,"a",&a);nvs_get_u32(nv,"b",&b);
  Ev1527 decoder(RF_PULSE_US);PressGate gate;
  char learn=0;int64_t deadline=0;uint32_t previous_seq=0,frames=0,actions=0;
  while(true){
    rf_metrics_poll();
    if(learn && rf_metrics_active()){learn=0;gate.reset();ESP_LOGW(TAG,"Aprendizado encerrado para iniciar ensaio");}
    Control c;
    while(xQueueReceive(controls,&c,0)==pdTRUE){
      if(c.op=='a'||c.op=='b'){learn=c.op;deadline=esp_timer_get_time()+30000000;gate.reset();ESP_LOGI(TAG,"LEARN,%c,timeout=30s",learn);}
      if(c.op=='c'){learn=0;gate.reset();a=b=0;ESP_ERROR_CHECK(nvs_set_u32(nv,"a",a));ESP_ERROR_CHECK(nvs_set_u32(nv,"b",b));ESP_ERROR_CHECK(nvs_commit(nv));}
      if(c.op=='s'){
        portENTER_CRITICAL(&irq_mux);uint32_t dropped=lost;portEXIT_CRITICAL(&irq_mux);
        ESP_LOGI(TAG,"STATUS,a=%" PRIu32 ",b=%" PRIu32 ",frames=%" PRIu32 ",dispatches=%" PRIu32 ",lost_edges=%" PRIu32,a,b,frames,actions,dropped);
        ESP_LOGI(TAG,"MEM,free=%" PRIu32 ",minimum=%" PRIu32 ",queued_edges=%u",esp_get_free_heap_size(),esp_get_minimum_free_heap_size(),static_cast<unsigned>(uxQueueMessagesWaiting(edges)));
      }
      if(c.op=='1'||c.op=='0')matter_action(c.op=='1');
    }
    if(learn && esp_timer_get_time()>deadline){learn=0;ESP_LOGI(TAG,"LEARN_TIMEOUT");}
    Edge edge;
    if(xQueueReceive(edges,&edge,pdMS_TO_TICKS(10))!=pdTRUE)continue;
    if(previous_seq && edge.sequence!=previous_seq+1){decoder.reset();gate.reset();}
    previous_seq=edge.sequence;
    if(esp_timer_get_time()-edge.at>500000){decoder.reset();gate.reset();continue;}
    uint32_t value=0;
    if(!decoder.pulse(edge.level,edge.duration,value))continue;
    ++frames;
    // Desconhecidos nao contaminam a supressao dos botoes cadastrados.
    if(!learn && value!=a && value!=b)continue;
    if(!gate.frame(value,edge.at))continue;
    const int64_t recognized_us=esp_timer_get_time();
    ESP_LOGI(TAG,"PRESS,t_us=%" PRId64 ",code=%" PRIu32,edge.at,value);
    if(learn){
      if(!value || (learn=='a'&&value==b) || (learn=='b'&&value==a)){
        ESP_LOGW(TAG,"Codigo zero ou duplicado: cadastro recusado");continue;
      }
      if(learn=='a')a=value;else b=value;
      ESP_ERROR_CHECK(nvs_set_u32(nv,learn=='a'?"a":"b",value));ESP_ERROR_CHECK(nvs_commit(nv));
      ESP_LOGI(TAG,"LEARN_SAVED,%c,%" PRIu32,learn,value);learn=0;
    }else{++actions;if(!rf_metrics_action(value==a,value,recognized_us))matter_action(value==a);}
  }
}
esp_err_t rf_adapter_start(){
  esp_err_t e=rf_metrics_init();if(e!=ESP_OK)return e;
  e=radio_init();if(e!=ESP_OK)return e;
  edges=xQueueCreate(512,sizeof(Edge));controls=xQueueCreate(8,sizeof(Control));
  if(!edges||!controls)return ESP_ERR_NO_MEM;
  gpio_config_t io={};io.pin_bit_mask=1ULL<<RX;io.mode=GPIO_MODE_INPUT;io.intr_type=GPIO_INTR_ANYEDGE;
  ESP_ERROR_CHECK(gpio_config(&io));
  // ISR convencional: medir perdas/jitter com Wi-Fi. RMT e evolucao se necessario.
  e=gpio_install_isr_service(0);if(e!=ESP_OK && e!=ESP_ERR_INVALID_STATE)return e;
  previous_edge=esp_timer_get_time();
  ESP_ERROR_CHECK(gpio_isr_handler_add(RX,edge_isr,nullptr));
  if(xTaskCreate(worker,"rf_worker",6144,nullptr,5,nullptr)!=pdPASS)return ESP_ERR_NO_MEM;
#if CONFIG_ENABLE_CHIP_SHELL
  static const esp_matter::console::command_t cmd={.name="rf",.description="Cadastro RF local e diagnostico",.handler=console_handler};
  esp_matter::console::add_commands(&cmd,1);
#endif
  return ESP_OK;
}
