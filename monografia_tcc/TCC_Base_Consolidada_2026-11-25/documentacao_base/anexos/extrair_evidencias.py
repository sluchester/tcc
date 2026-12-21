#!/usr/bin/env python3
"""Extração documental, criada em 24/11/2026; não é firmware histórico.

Lê os quatro logs, preserva seus bytes e gera índices sem credenciais.
Não mede latência física nem reconstrói linhas corrompidas.
Uso: python3 extrair_evidencias.py DIRETORIO_LOGS DIRETORIO_SAIDA
"""
import argparse
import csv
import hashlib
import json
import re
from collections import Counter
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

FILES = [
    ('L1', 'logs-comissionamento-matter(1).txt'),
    ('L2', 'logs-comissionamento-esp2-led.txt'),
    ('L3', 'logs-comissionamento2-esp-led-onoff-completo-total.txt'),
    ('L4', 'logs-controle-esp-matter-funcional.txt'),
]
EVENTS = [
    ('commissioning_concluido', r'Commissioning complete for node ID (0x[0-9A-Fa-f]+): success'),
    ('servidor_commissioning_concluido', r'Commissioning completed successfully'),
    ('identidade_radio', r'PARTNUM=([0-9A-Fa-f]+) VERSION=([0-9A-Fa-f]+)'),
    ('estado_radio', r'MARCSTATE=(\d+)'),
    ('rf_status', r'STATUS,a=\d+,b=\d+,frames=\d+,dispatches=\d+,lost_edges=\d+'),
    ('rf_press_integro', r'PRESS,t_us=\d+,code=\d+'),
    ('rf_dispatch_integro', r'DISPATCH,t_us=\d+,action=(?:on|off),queue_result=ESP_OK'),
    ('matter_resultado', r'Received Command Response Status for Endpoint=\d+ Cluster=0x[0-9A-Fa-f_]+ Command=0x[0-9A-Fa-f_]+ Status=0x[0-9A-Fa-f]+'),
    ('callback_sucesso', r'Send command success'),
    ('erro_console', r'Error: -1'),
    ('console_bound', r'matter esp bound invoke 0x[0-9A-Fa-f]+ 0x[0-9A-Fa-f]+ 0x[0-9A-Fa-f]+'),
    ('console_rf', r'matter esp rf (?:status|action (?:on|off))'),
    ('compilacao_app', r'app_init: Compile time:\s+[^\r\n]+'),
    ('compilacao_boot', r'boot: compile time [^\r\n]+'),
    ('elf_hash_parcial', r'ELF file SHA256:\s+[0-9a-f]+\.\.\.'),
    ('binding_lido', r'Binding: \d+ entries'),
    ('binding_node', r'Node: 20836'),
    ('acl_subject_gateway', r'\[1\]: 29315'),
]

def write_csv(path, rows, fields):
    with path.open('w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)

def analyze(source, dest):
    dest.mkdir(parents=True, exist_ok=True)
    catalog, events, exchanges = [], [], []
    for sid, name in FILES:
        p = source / name
        data = p.read_bytes()
        lines = data.decode('utf-8', errors='replace').splitlines()
        epochs, counts = [], Counter()
        boot = 0
        pending = {}
        last_response = None
        press, manual = None, None
        for i, line in enumerate(lines, 1):
            ep = re.match(r'\[(1[67-9]\d{8}\.\d+)\]', line)
            if ep:
                epochs.append(float(ep[1]))
            if 'boot: compile time' in line:
                boot += 1
                press, manual = None, None
            for kind, pattern in EVENTS:
                m = re.search(pattern, line)
                if m:
                    events.append(dict(source=sid, filename=name, line=i,
                                       boot_segment=boot, kind=kind, excerpt=m[0]))
                    counts[kind] += 1
            m = re.search(r'PRESS,t_us=(\d+),code=(\d+)', line)
            if m:
                press = (i, int(m[2]))
            m = re.search(r'matter esp rf action (on|off)', line)
            if m:
                manual = (i, m[1])
            m = re.search(r'\[E:(\d+[ir]) S:(\d+) M:(\d+)', line)
            if not m:
                if 'Received Command Response Status' in line and last_response:
                    found = re.search(r'Command=(0x[\da-fA-F_]+) Status=(0x[\da-fA-F]+)', line)
                    if found:
                        last_response['command'] = found[1]
                        last_response['status'] = found[2]
                        last_response['status_line'] = i
                if 'app_driver: Send command success' in line and last_response:
                    last_response['callback_line'] = i
                continue
            eid, session, msg = m.groups()
            key = (boot, eid, session)
            if sid == 'L4' and 'IM:InvokeCommandRequest' in line:
                if key not in pending:
                    row = dict(source=sid, boot_segment=boot, exchange=eid,
                               session=session, request_message=msg, request_line=i,
                               first_response_line='', response_occurrences=0,
                               status_line='', command='', status='', callback_line='',
                               press_line='', rf_code='', console_line='',
                               origin='nao_reconstruida', actual_retries=0)
                    if press:
                        row.update(press_line=press[0], rf_code=press[1], origin='press_rf_integro')
                    elif manual:
                        row.update(console_line=manual[0], origin='console_rf_action')
                    pending[key] = row
                    exchanges.append(row)
                    press, manual = None, None
            elif sid == 'L4' and 'IM:InvokeCommandResponse' in line and key in pending:
                row = pending[key]
                row['response_occurrences'] += 1
                if not row['first_response_line']:
                    row['first_response_line'] = i
                last_response = row
            elif sid == 'L4' and re.search(r'<<\d', line) and key in pending:
                pending[key]['actual_retries'] += 1
        tz = ZoneInfo('America/Sao_Paulo')
        catalog.append(dict(source=sid, filename=name, bytes=len(data), lines=len(lines),
                            sha256=hashlib.sha256(data).hexdigest(),
                            host_first=min(epochs) if epochs else None,
                            host_last=max(epochs) if epochs else None,
                            host_first_local=datetime.fromtimestamp(min(epochs),tz).isoformat() if epochs else None,
                            host_last_local=datetime.fromtimestamp(max(epochs),tz).isoformat() if epochs else None,
                            counts=dict(counts)))
    write_csv(dest/'Indice_Evidencias_Logs.csv', events,
              ['source','filename','line','boot_segment','kind','excerpt'])
    write_csv(dest/'Interacoes_Matter_Log_Funcional.csv', exchanges,
              list(exchanges[0]) if exchanges else ['source'])
    summary = dict(catalog=catalog,
                   functional=dict(exchanges=len(exchanges),
                                   origins=dict(Counter(r['origin'] for r in exchanges)),
                                   statuses=dict(Counter(r['status'] for r in exchanges)),
                                   actual_retries=sum(r['actual_retries'] for r in exchanges),
                                   exchanges_with_retries=sum(r['actual_retries']>0 for r in exchanges),
                                   response_occurrences=sum(r['response_occurrences'] for r in exchanges)))
    (dest/'Resumo_Documental_Logs.json').write_text(
        json.dumps(summary, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(summary['functional'],ensure_ascii=False))

if __name__ == '__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('logs', type=Path)
    p.add_argument('output', type=Path)
    a=p.parse_args()
    if a.logs.resolve() == a.output.resolve():
        p.error('Use outra pasta de saída; preserve os logs originais.')
    analyze(a.logs, a.output)
