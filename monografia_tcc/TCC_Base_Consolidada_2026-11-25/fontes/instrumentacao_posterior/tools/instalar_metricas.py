#!/usr/bin/env python3
"""Instala apenas na cópia rf_matter_switch; preserva SDK, NVS e perfil RF."""
import argparse
from datetime import datetime
from pathlib import Path
import re
import shutil
import subprocess

COMMIT = 'b43e5a8808f6c3cafa33fd5bfa1576bf74dc2fb7'
HOOK = 'if (rf_metrics_invoke(peer_device, req_handle)) return;'


def patch_driver(text):
    if HOOK in text:
        return text
    pattern = r'(void app_driver_client_invoke_command_callback\([^)]*\)\s*\{)'
    text, n = re.subn(pattern, lambda m: m[0] + '\n    ' + HOOK, text, count=1)
    if n != 1:
        raise ValueError('Callback do driver diferente da versão esperada; nenhum arquivo alterado.')
    return '#include "rf_metrics.h"\n' + text


def patch_adapter(text):
    if '#include "rf_metrics.h"' in text:
        return text
    replacements = [
        ('#include "rf_adapter.h"', '#include "rf_adapter.h"\n#include "rf_metrics.h"'),
        ('Control c={0};', 'if(rf_metrics_active() && !(argc==1 && !strcmp(argv[0],"status"))) return ESP_ERR_INVALID_STATE;\n  Control c={0};'),
        ('while(true){\n    Control c;', 'while(true){\n    rf_metrics_poll();\n    if(learn && rf_metrics_active()){learn=0;gate.reset();ESP_LOGW(TAG,"Aprendizado encerrado para iniciar ensaio");}\n    Control c;'),
        ('ESP_LOGI(TAG,"PRESS,t_us=', 'const int64_t recognized_us=esp_timer_get_time();\n    ESP_LOGI(TAG,"PRESS,t_us='),
        ('}else{++actions;matter_action(value==a);}', '}else{++actions;if(!rf_metrics_action(value==a,value,recognized_us))matter_action(value==a);}'),
        ('esp_err_t e=radio_init();if(e!=ESP_OK)return e;', 'esp_err_t e=rf_metrics_init();if(e!=ESP_OK)return e;\n  e=radio_init();if(e!=ESP_OK)return e;'),
    ]
    for old, new in replacements:
        if text.count(old) != 1:
            raise ValueError('rf_adapter.cpp diferente da base esperada; marcador: ' + old)
        text = text.replace(old, new)
    text = re.sub(r'req\.command_path\s*=\s*\{\s*\}\s*;',
                  'req.command_path=chip::app::CommandPathParams(0,0,0,0,{});', text)
    return text


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('project', type=Path)
    parser.add_argument('--apply', action='store_true', help='Sem esta opção, apenas verifica e lista as mudanças.')
    args = parser.parse_args()
    project = args.project.expanduser().resolve()
    if project.name != 'rf_matter_switch':
        parser.error('Selecione o projeto examples/rf_matter_switch já testado.')
    sdk = project.parent.parent
    revision = subprocess.check_output(['git','-C',str(sdk),'rev-parse','HEAD'], text=True).strip()
    if revision != COMMIT:
        parser.error('Commit esp-matter diferente do pacote fixado; não aplicado.')
    main_dir = project / 'main'
    cmake = (main_dir / 'CMakeLists.txt').read_text()
    if not re.search(r'SRC_DIRS\s+"\."', cmake):
        parser.error('CMakeLists de main não usa SRC_DIRS "."; revisão necessária.')
    if 'rf_adapter_start' not in (main_dir / 'app_main.cpp').read_text():
        parser.error('Projeto não contém a integração RF esperada.')
    payload = Path(__file__).resolve().parents[1] / 'firmware'
    # Calcular e validar tudo antes de escrever.
    changes = {
        'rf_adapter.cpp': patch_adapter((main_dir / 'rf_adapter.cpp').read_text()),
        'app_driver.cpp': patch_driver((main_dir / 'app_driver.cpp').read_text()),
    }
    for name in ('rf_metrics.h', 'rf_metrics.cpp', 'rf_metrics_core.hpp'):
        changes[name] = (payload / name).read_text()
    for name in changes:
        print(main_dir / name)
    if not args.apply:
        print('Verificação concluída. Acrescente --apply para instalar com backup.')
        return
    backup = project / ('backup_metricas_' + datetime.now().strftime('%Y%m%d_%H%M%S_%f'))
    backup.mkdir()
    for name in changes:
        if (main_dir / name).exists():
            shutil.copy2(main_dir / name, backup / name)
    (backup / 'novos_arquivos.txt').write_text('\n'.join(n for n in changes if not (main_dir/n).exists()))
    # Backup também dos arquivos de configuração, sem alterá-los.
    for name in ('sdkconfig', 'partitions.csv'):
        if (project / name).exists(): shutil.copy2(project / name, backup / name)
    try:
        for name, text in changes.items():
            (main_dir / name).write_text(text)
    except OSError:
        for name in changes:
            if (backup / name).exists(): shutil.copy2(backup / name, main_dir / name)
            elif (main_dir / name).exists(): (main_dir / name).unlink()
        raise
    print('Instalado. Backup:', backup)
    print('Perfil RF, sdkconfig, partições e SDK preservados. Compile antes de gravar.')


if __name__ == '__main__':
    main()
