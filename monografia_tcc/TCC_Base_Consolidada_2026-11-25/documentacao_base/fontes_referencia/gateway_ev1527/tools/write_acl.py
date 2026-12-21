#!/usr/bin/env python3
"""Executa a escrita explicitamente solicitada na bancada, usando argumentos sem shell."""
import argparse,json,pathlib,subprocess
p=argparse.ArgumentParser();p.add_argument('chip_tool');p.add_argument('json_file');p.add_argument('--target',default='0x5164');a=p.parse_args()
obj=json.loads(pathlib.Path(a.json_file).read_text())
if not isinstance(obj,list) or not any(x.get('privilege')==5 for x in obj):raise SystemExit('ACL sem administrador; recusada.')
subprocess.run([a.chip_tool,'accesscontrol','write','acl',json.dumps(obj),a.target,'0'],check=True)
