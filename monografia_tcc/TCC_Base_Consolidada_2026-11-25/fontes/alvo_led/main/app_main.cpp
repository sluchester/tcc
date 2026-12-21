// Alvo Matter de bancada opcional: segundo ESP32 + LED externo em GPIO21.
#include <esp_matter.h>
#include <esp_matter_console.h>
#include <esp_log.h>
#include <esp_timer.h>
#include <nvs_flash.h>
#include <driver/gpio.h>
#include <cinttypes>
#include <cassert>
#include <app-common/zap-generated/cluster-objects.h>
static uint16_t ep_id=0;
static esp_err_t attributes(esp_matter::attribute::callback_type_t type,uint16_t ep,uint32_t cluster,uint32_t attr,esp_matter_attr_val_t *v,void*){
 using namespace chip::app::Clusters;
 if(type==esp_matter::attribute::PRE_UPDATE && ep==ep_id && cluster==OnOff::Id && attr==OnOff::Attributes::OnOff::Id){
  gpio_set_level(GPIO_NUM_21,v->val.b);
  ESP_LOGI("target","ACTUATE,t_us=%" PRId64 ",on=%d",esp_timer_get_time(),v->val.b);
 }
 return ESP_OK;
}
static esp_err_t identify(esp_matter::identification::callback_type_t,uint16_t,uint8_t,uint8_t,void*){return ESP_OK;}
static void events(const chip::DeviceLayer::ChipDeviceEvent*,intptr_t){}
extern "C" void app_main(){
 ESP_ERROR_CHECK(nvs_flash_init());
 gpio_set_direction(GPIO_NUM_21,GPIO_MODE_OUTPUT);gpio_set_level(GPIO_NUM_21,0);
 esp_matter::node::config_t nc={};
 auto *node=esp_matter::node::create(&nc,attributes,identify);assert(node);
 esp_matter::endpoint::on_off_light::config_t lc={};
 auto *ep=esp_matter::endpoint::on_off_light::create(node,&lc,esp_matter::ENDPOINT_FLAG_NONE,nullptr);assert(ep);
 ep_id=esp_matter::endpoint::get_id(ep);ESP_LOGI("target","ENDPOINT=%u",ep_id);
 ESP_ERROR_CHECK(esp_matter::start(events));
 {
  esp_matter::lock::ScopedChipStackLock guard(portMAX_DELAY);
  esp_matter_attr_val_t state={};
  using namespace chip::app::Clusters;
  if(esp_matter::attribute::get_val(ep_id,OnOff::Id,OnOff::Attributes::OnOff::Id,&state)==ESP_OK){
   gpio_set_level(GPIO_NUM_21,state.val.b);
  }
 }
#if CONFIG_ENABLE_CHIP_SHELL
 esp_matter::console::diagnostics_register_commands();
 esp_matter::console::wifi_register_commands();
 esp_matter::console::factoryreset_register_commands();
 esp_matter::console::init();
#endif
}
