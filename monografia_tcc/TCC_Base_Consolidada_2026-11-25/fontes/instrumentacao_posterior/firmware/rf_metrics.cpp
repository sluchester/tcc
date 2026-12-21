#include "rf_metrics.h"
#include "rf_metrics_core.hpp"
#include <cinttypes>
#include <cstring>
#include <cstdlib>
#include <esp_log.h>
#include <esp_timer.h>
#include <esp_random.h>
#include <esp_matter.h>
#include <esp_matter_console.h>
#include <freertos/FreeRTOS.h>
#include <freertos/semphr.h>
#include <app/clusters/bindings/binding-table.h>

using rfperf::Result;
static const char *TAG="rf_metrics";
static rfperf::Trial trial;
static SemaphoreHandle_t mutex;
static uint32_t session;
extern uint16_t switch_endpoint_id;
struct Guard {
    Guard() { xSemaphoreTake(mutex,portMAX_DELAY); }
    ~Guard() { xSemaphoreGive(mutex); }
};
static const char *phase_name() {
    switch(trial.phase) {
    case rfperf::Trial::Phase::idle:return "idle";
    case rfperf::Trial::Phase::running:return "running";
    case rfperf::Trial::Phase::draining:return "draining";
    case rfperf::Trial::Phase::finished:return "finished";
    }
    return "unknown";
}
static bool single_binding() {
    using namespace chip::app::Clusters::Binding;
    unsigned matches=0;
    for (auto &entry:Table::GetInstance()) {
        if (entry.local!=switch_endpoint_id || (entry.clusterId.has_value() && entry.clusterId.value()!=6)) continue;
        if (entry.type!=MATTER_UNICAST_BINDING) return false;
        ++matches;
    }
    return matches==1;
}
static void complete(uint32_t id,Result result,uint32_t error) {
    const int64_t now=esp_timer_get_time(); // instante capturado antes do mutex/log
    Guard guard;
    trial.finish(id,result,error,now);
}
bool rf_metrics_active() {
    Guard guard;
    return trial.phase==rfperf::Trial::Phase::running || trial.phase==rfperf::Trial::Phase::draining;
}
void rf_metrics_poll() {
    Guard guard;
    const auto before=trial.phase;
    trial.tick(esp_timer_get_time());
    if (before==rfperf::Trial::Phase::draining && trial.phase==rfperf::Trial::Phase::finished)
        ESP_LOGI(TAG,"METRIC_STATE,session=%" PRIu32 ",trial=%" PRIu32 ",phase=finished",session,trial.number);
}
bool rf_metrics_action(bool on,uint32_t code,int64_t recognized_us) {
    uint32_t id;
    {
        Guard guard;
        // stop fecha a janela de coleta; RF posterior volta ao comportamento normal.
        if (trial.phase!=rfperf::Trial::Phase::running) return false;
        id=trial.begin(on?'a':'b',code,recognized_us);
        if (!id) { ESP_LOGE(TAG,"METRIC_OVERFLOW: ensaio invalido; limite=256"); return true; }
        if (trial.find(id)->result==Result::busy) return true;
    }
    esp_matter::lock::ScopedChipStackLock chip_guard(portMAX_DELAY);
    if (!single_binding()) { complete(id,Result::binding_error,0); return true; }
    {
        Guard guard;
        if (!trial.submit(id,esp_timer_get_time())) return true;
    }
    esp_matter::client::request_handle_t req;
    req.type=esp_matter::client::INVOKE_CMD;
    req.command_path=chip::app::CommandPathParams(0,0,6,on?1:0,{});
    // Token inteiro, nunca desreferenciado. Bit alto distingue os tokens de
    // ponteiros de RAM do ESP32 clássico. IDs não são reutilizados neste boot.
    req.request_data=reinterpret_cast<void *>(static_cast<uintptr_t>(0x80000000u|id));
    esp_err_t e=esp_matter::client::cluster_update(switch_endpoint_id,&req);
    if (e!=ESP_OK) complete(id,Result::send_error,static_cast<uint32_t>(e));
    return true;
}
bool rf_metrics_invoke(esp_matter::client::peer_device_t *peer,esp_matter::client::request_handle_t *req) {
    if (!req || req->type!=esp_matter::client::INVOKE_CMD) return false;
    uintptr_t token=reinterpret_cast<uintptr_t>(req->request_data);
    if (!(token&0x80000000u)) return false;
    const uint32_t id=static_cast<uint32_t>(token&0x7fffffffu);
    {
        Guard guard;
        // Callback tardio/duplicado nunca é atribuído a outra solicitação.
        if (!trial.claim(id,esp_timer_get_time())) return true;
    }
    auto success=[id](void *,const chip::app::ConcreteCommandPath &,const chip::app::StatusIB &status,chip::TLV::TLVReader *) {
        complete(id,status.IsSuccess()?Result::success:Result::response_error,
                 static_cast<uint32_t>(status.mStatus));
    };
    auto failure=[id](void *,CHIP_ERROR error) {
        complete(id,error==CHIP_ERROR_TIMEOUT?Result::timeout:Result::response_error,error.AsInteger());
    };
    esp_err_t e=esp_matter::client::interaction::invoke::send_request(
        nullptr,peer,req->command_path,"{}",success,failure,chip::NullOptional,
        chip::MakeOptional(chip::System::Clock::Milliseconds32(5000)));
    if (e!=ESP_OK) complete(id,Result::send_error,static_cast<uint32_t>(e));
    return true;
}
static void print_state() {
    ESP_LOGI(TAG,"METRIC_STATE,session=%" PRIu32 ",trial=%" PRIu32 ",phase=%s,planned=%" PRIu32
        ",actual=%" PRIu32 ",recognized=%" PRIu32 ",rows=%u,pending=%u,overflow=%" PRIu32,
        session,trial.number,phase_name(),trial.planned,trial.actual,trial.recognized,
        static_cast<unsigned>(trial.count),static_cast<unsigned>(trial.pending()),trial.overflow);
}
static bool number(const char *s,uint32_t &n) {
    if (!s || !*s) return false;
    for(const char *p=s;*p;++p) if (*p<'0'||*p>'9') return false;
    char *end=nullptr;unsigned long v=strtoul(s,&end,10);
    if (*end || v>10000 || !v) return false;
    n=static_cast<uint32_t>(v);return true;
}
static esp_err_t command(int argc,char **argv) {
    if (argc<1) return ESP_ERR_INVALID_ARG;
    uint32_t n=0;
    if (argc==2 && !strcmp(argv[0],"start") && number(argv[1],n)) {
        // Ordem de locks: sempre chip -> métricas; nunca segurar métricas ao
        // adquirir chip. A task RF usa a mesma ordem durante o envio.
        esp_matter::lock::ScopedChipStackLock chip_guard(portMAX_DELAY);
        if (!single_binding()) { ESP_LOGE(TAG,"Ensaio exige exatamente um binding unicast OnOff");return ESP_ERR_INVALID_STATE; }
        Guard guard;
        if(!trial.start(n))return ESP_ERR_INVALID_STATE;
        print_state(); return ESP_OK;
    }
    Guard guard;
    trial.tick(esp_timer_get_time());
    if (argc==2 && !strcmp(argv[0],"stop") && number(argv[1],n)) {
        if(!trial.stop(n))return ESP_ERR_INVALID_STATE;
        print_state();return ESP_OK;
    }
    if (argc==1 && !strcmp(argv[0],"status")) {print_state();return ESP_OK;}
    if (argc==1 && !strcmp(argv[0],"dump")) {
        if(trial.phase!=rfperf::Trial::Phase::finished)return ESP_ERR_INVALID_STATE;
        ESP_LOGI(TAG,"METRIC_BEGIN,session=%" PRIu32 ",trial=%" PRIu32 ",planned=%" PRIu32
            ",actual=%" PRIu32 ",recognized=%" PRIu32 ",rows=%u,overflow=%" PRIu32,
            session,trial.number,trial.planned,trial.actual,trial.recognized,static_cast<unsigned>(trial.count),trial.overflow);
        for(size_t i=0;i<trial.count;++i) {
            const auto &r=trial.rows[i];
            ESP_LOGI(TAG,"METRIC_ROW,%" PRIu32 ",%" PRIu32 ",%" PRIu32 ",%c,%" PRIu32 ",%" PRId64
                ",%" PRId64 ",%" PRId64 ",%" PRId64 ",%s,%" PRIu32,
                session,trial.number,r.id,r.slot,r.code,r.rf_us,r.request_us,r.invoke_us,r.done_us,rfperf::name(r.result),r.error);
        }
        ESP_LOGI(TAG,"METRIC_END,session=%" PRIu32 ",trial=%" PRIu32 ",rows=%u",session,trial.number,static_cast<unsigned>(trial.count));
        return ESP_OK;
    }
    ESP_LOGI(TAG,"matter esp perf start <1..200> | stop <pressoes_reais> | status | dump");
    return ESP_ERR_INVALID_ARG;
}
esp_err_t rf_metrics_init() {
    mutex=xSemaphoreCreateMutex(); if(!mutex)return ESP_ERR_NO_MEM;
    session=esp_random();
#if CONFIG_ENABLE_CHIP_SHELL
    static const esp_matter::console::command_t cmd={.name="perf",.description="Ensaios RF-Matter",.handler=command};
    return esp_matter::console::add_commands(&cmd,1);
#else
    return ESP_OK;
#endif
}
