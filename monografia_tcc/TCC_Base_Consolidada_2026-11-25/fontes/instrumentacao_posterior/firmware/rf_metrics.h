#pragma once
#include <cstdint>
#include <esp_err.h>
#include <esp_matter_client.h>

esp_err_t rf_metrics_init();
// true: a ação pertence ao ensaio (incluindo rejeição busy/overflow).
bool rf_metrics_action(bool on,uint32_t code,int64_t recognized_us);
void rf_metrics_poll();
bool rf_metrics_active();
// Hook apenas no driver DA CÓPIA rf_matter_switch, sem alterar o SDK.
bool rf_metrics_invoke(esp_matter::client::peer_device_t *,esp_matter::client::request_handle_t *);
