#!/usr/bin/env python3
"""Acrescenta Operate para gateway; nunca cria lista vazia de administradores."""
import argparse,json,pathlib
p=argparse.ArgumentParser();p.add_argument('existing_json');p.add_argument('output_json');p.add_argument('--gateway',type=lambda x:int(x,0),default=0x7283);p.add_argument('--endpoint',type=int,default=1);a=p.parse_args()
rows=json.loads(pathlib.Path(a.existing_json).read_text())
if not isinstance(rows,list) or not any(x.get('privilege')==5 for x in rows):raise SystemExit('Esperava array ACL existente com administrador. Copie o valor correto do chip-tool.')
for row in rows:row.pop('fabricIndex',None) # escrita e filtrada pelo fabric do administrador conectado
entry={'privilege':3,'authMode':2,'subjects':[a.gateway],'targets':[{'cluster':6,'endpoint':a.endpoint,'deviceType':None}]}
if entry not in rows:rows.append(entry)
pathlib.Path(a.output_json).write_text(json.dumps(rows,indent=2))
print('ACL preservada + permissao Operate para OnOff; revisar tamanho/capacidade do alvo antes de escrever.')
