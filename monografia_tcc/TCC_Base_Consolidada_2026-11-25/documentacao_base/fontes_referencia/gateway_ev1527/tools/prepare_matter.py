#!/usr/bin/env python3
"""Cria exemplo separado; nao altera o exemplo oficial nem aceita ref diferente."""
import argparse, pathlib, shutil, subprocess, json
p=argparse.ArgumentParser();p.add_argument('esp_matter');p.add_argument('--name',default='rf_matter_switch');a=p.parse_args()
root=pathlib.Path(__file__).resolve().parents[1];repo=pathlib.Path(a.esp_matter).resolve()
expected=json.loads((root/'VERSIONS.json').read_text())['esp_matter_commit']
actual=subprocess.check_output(['git','-C',str(repo),'rev-parse','HEAD'],text=True).strip()
if actual!=expected:raise SystemExit(f'Checkout esperado: {expected}; encontrado: {actual}. Nao aplicarei patch em API diferente.')
if '/' in a.name or a.name in ('.','..','light_switch'):raise SystemExit('Use nome simples novo.')
dest=repo/'examples'/a.name
if dest.exists():raise SystemExit(f'Destino ja existe: {dest}; escolha --name diferente.')
profile=root/'03_matter_overlay'/'rf_profile.h'
if '#error' in profile.read_text():raise SystemExit('Gere o perfil real antes de preparar Matter.')
shutil.copytree(repo/'examples'/'light_switch',dest,ignore=shutil.ignore_patterns('build','sdkconfig','sdkconfig.old','managed_components','dependencies.lock'))
for src in (root/'03_matter_overlay').iterdir():
 if src.is_file():shutil.copy2(src,dest/'main'/src.name)
f=dest/'main'/'app_main.cpp';s=f.read_text();marker='    ABORT_APP_ON_FAILURE(err == ESP_OK, ESP_LOGE(TAG, "Failed to start Matter, err:%d", err));'
if s.count(marker)!=1:raise SystemExit('Ponto de integracao nao localizado. Diretorio copiado; revisar manualmente.')
s='#include "rf_adapter.h"\n'+s
s=s.replace(marker,marker+'\n    ESP_ERROR_CHECK(rf_adapter_start());')
f.write_text(s)
# Particao de desenvolvimento unica, sem OTA, para nao exigir duas imagens em 4 MB.
(dest/'partitions.csv').write_text('''# Name, Type, SubType, Offset, Size
nvs,data,nvs,0xD000,0x6000
phy_init,data,phy,0x13000,0x1000
factory,app,factory,0x20000,0x3E0000
''')
f=dest/'sdkconfig.defaults';s=f.read_text().replace('CONFIG_ENABLE_OTA_REQUESTOR=y','CONFIG_ENABLE_OTA_REQUESTOR=n');f.write_text(s)
print(dest)
print('Executar idf.py set-target esp32, menuconfig (conferir BSP/botao GPIO0), build e size.')
