#!/usr/bin/env python3
"""Restaura somente os fontes guardados pelo instalador de métricas."""
import argparse
from pathlib import Path
import shutil

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('backup',type=Path)
args=parser.parse_args()
backup=args.backup.expanduser().resolve()
if not backup.name.startswith('backup_metricas_') or backup.parent.name!='rf_matter_switch':
    parser.error('Selecione o backup gerado dentro de rf_matter_switch.')
allowed={'rf_adapter.cpp','app_driver.cpp','rf_metrics.h','rf_metrics.cpp','rf_metrics_core.hpp'}
new=set((backup/'novos_arquivos.txt').read_text().splitlines())
if not new <= allowed:parser.error('Manifesto do backup inválido.')
for name in allowed:
    destination=backup.parent/'main'/name
    if (backup/name).exists():shutil.copy2(backup/name,destination)
    elif name in new and destination.exists():destination.unlink()
print('Fontes restaurados. Recompile antes de gravar novamente. NVS e SDK não foram alterados.')
