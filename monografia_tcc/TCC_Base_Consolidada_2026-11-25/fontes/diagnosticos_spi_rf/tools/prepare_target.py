#!/usr/bin/env python3
import argparse,pathlib,subprocess,json,shutil
p=argparse.ArgumentParser();p.add_argument('esp_matter');a=p.parse_args()
root=pathlib.Path(__file__).resolve().parents[1];repo=pathlib.Path(a.esp_matter).resolve()
expected=json.loads((root/'VERSIONS.json').read_text())['esp_matter_commit']
if subprocess.check_output(['git','-C',str(repo),'rev-parse','HEAD'],text=True).strip()!=expected:raise SystemExit('Checkout diferente de VERSIONS.json')
dest=repo/'examples'/'rf_target_led'
if dest.exists():raise SystemExit('Destino ja existe')
shutil.copytree(repo/'examples'/'light_switch',dest,ignore=shutil.ignore_patterns('build','sdkconfig','sdkconfig.old','managed_components','dependencies.lock'))
# Somente remove main dentro da copia recem-criada.
shutil.rmtree(dest/'main');(dest/'main').mkdir()
shutil.copy2(
    repo/'examples'/'light_switch'/'main'/'idf_component.yml',
    dest/'main'/'idf_component.yml'
)
shutil.copy2(root/'04_target_led'/'app_main.cpp',dest/'main'/'app_main.cpp')
(dest/'main'/'CMakeLists.txt').write_text('idf_component_register(SRCS "app_main.cpp" INCLUDE_DIRS ".")\ntarget_compile_options(${COMPONENT_LIB} PRIVATE "-DCHIP_HAVE_CONFIG_H")\n')
(dest/'partitions.csv').write_text('# Name, Type, SubType, Offset, Size\nnvs,data,nvs,0xD000,0x6000\nphy_init,data,phy,0x13000,0x1000\nfactory,app,factory,0x20000,0x3E0000\n')
f=dest/'sdkconfig.defaults';s=f.read_text().replace('CONFIG_ENABLE_OTA_REQUESTOR=y','CONFIG_ENABLE_OTA_REQUESTOR=n');f.write_text(s)
print(dest)
