"""Leitura rigorosa do dump do firmware e exportação de ensaios."""
import csv
import json
import math
import re
import statistics
from pathlib import Path

ANSI = re.compile(r'\x1b\[[0-?]*[ -/]*[@-~]')
FIELDS = ('session','trial','id','slot','code','rf_us','request_us','invoke_us','done_us','result','error')
RESULTS = {'success','send_error','response_error','timeout','binding_error','busy'}


def payload(line):
    line = ANSI.sub('', line)
    if 'rf_metrics:' not in line:
        return None
    return line.split('rf_metrics:', 1)[1].strip()


def keyvalues(text):
    values = {}
    for item in text.split(',')[1:]:
        key, value = item.split('=', 1)
        if key in values: raise ValueError('Campo repetido no dump.')
        values[key] = int(value)
    return values


def parse_dump(text):
    begin = end = None
    rows = []
    inside = False
    for line in text.splitlines():
        p = payload(line)
        if p is None: continue
        if p.startswith('METRIC_BEGIN,'):
            if inside: raise ValueError('Dump interrompido por outro início.')
            begin = keyvalues(p); end = None; rows = []; inside = True
        elif p.startswith('METRIC_ROW,') and inside:
            values = next(csv.reader([p]))[1:]
            if len(values) != len(FIELDS): raise ValueError('Linha de métricas incompleta/corrompida.')
            row = dict(zip(FIELDS, values))
            for field in FIELDS:
                if field not in ('slot','result'): row[field] = int(row[field])
            rows.append(row)
        elif p.startswith('METRIC_END,') and inside:
            end = keyvalues(p); inside = False
    if begin is None or end is None or inside:
        raise ValueError('Dump incompleto. Aguarde o fim do ensaio e exporte novamente.')
    if set(begin) != {'session','trial','planned','actual','recognized','rows','overflow'} or set(end) != {'session','trial','rows'}:
        raise ValueError('Cabeçalho do dump inválido.')
    for key in ('session','trial','rows'):
        if begin[key] != end[key]: raise ValueError('Início e fim do dump não correspondem.')
    if begin['overflow'] or begin['rows'] != len(rows) or begin['recognized'] != len(rows):
        raise ValueError('Registros ausentes ou limite de memória excedido: ensaio inválido.')
    if not 1 <= begin['actual'] <= 10000:
        raise ValueError('Quantidade de pressões realizadas inválida.')
    seen = set()
    for row in rows:
        if (row['session'],row['trial']) != (begin['session'],begin['trial']):
            raise ValueError('Linha pertence a outro ensaio.')
        if row['id'] in seen or row['id'] <= 0:
            raise ValueError('ID repetido ou inválido.')
        seen.add(row['id'])
        if row['slot'] not in ('a','b') or row['result'] not in RESULTS:
            raise ValueError('Botão ou resultado inválido.')
        if not 0 < row['code'] <= 0xffffff or row['done_us'] < row['rf_us']:
            raise ValueError('Código/tempos inválidos.')
        req, inv, done, rf = (row[k] for k in ('request_us','invoke_us','done_us','rf_us'))
        if req != -1 and not rf <= req <= done: raise ValueError('Tempo de solicitação inválido.')
        if inv != -1 and (req < 0 or not req <= inv <= done): raise ValueError('Tempo de invoke fora da solicitação.')
        if row['result'] == 'success' and (req < 0 or inv < 0 or row['error'] != 0):
            raise ValueError('Sucesso sem envio/resposta válidos.')
    return begin, rows


def distribution(values):
    if not values: return {'n':0,'median_ms':None,'p95_ms':None,'max_ms':None}
    values = sorted(values)
    return {'n':len(values),'median_ms':statistics.median(values),
            'p95_ms':values[math.ceil(.95*len(values))-1], 'max_ms':max(values)}


def summarize(meta, rows):
    submitted = sum(r['request_us'] >= 0 for r in rows)
    successful = [r for r in rows if r['result'] == 'success']
    counts = {result:sum(r['result'] == result for r in rows) for result in sorted(RESULTS)}
    notes = ['Reconhecimento RF: razão de contagens; duplicações e perdas podem se compensar.',
             'Confirmação Matter não é observação física do LED.',
             'Latências incluem apenas sucessos; falhas estão contabilizadas separadamente.']
    if meta['recognized'] > meta['actual']:
        notes.append('Mais reconhecimentos que pressões: possível duplicação/contagem incorreta; não interpretar como probabilidade.')
    if meta['planned'] != meta['actual']:
        notes.append('Quantidade realizada difere da planejada.')
    return {**meta, 'submitted':submitted, 'results':counts,
            'rf_count_ratio_pct':100*meta['recognized']/meta['actual'],
            'matter_success_pct':100*len(successful)/submitted if submitted else None,
            'confirmed_per_physical_count_pct':100*len(successful)/meta['actual'],
            'rf_to_confirmation':distribution([(r['done_us']-r['rf_us'])/1000 for r in successful]),
            'request_to_confirmation':distribution([(r['done_us']-r['request_us'])/1000 for r in successful]),
            'notes':notes}


def export(text, filename):
    meta, rows = parse_dump(text)
    path = Path(filename)
    with path.open('w',newline='',encoding='utf-8') as handle:
        writer = csv.DictWriter(handle, fieldnames=(*FIELDS,'rf_matter_ms','matter_ms'))
        writer.writeheader()
        for row in rows:
            success = row['result'] == 'success'
            writer.writerow({**row,
                'rf_matter_ms':(row['done_us']-row['rf_us'])/1000 if success else '',
                'matter_ms':(row['done_us']-row['request_us'])/1000 if success else ''})
    result = summarize(meta, rows)
    path.with_suffix('.resumo.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    path.with_suffix('.dump.txt').write_text(text,encoding='utf-8')
    return result


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('log')
    parser.add_argument('csv')
    args = parser.parse_args()
    print(json.dumps(export(Path(args.log).read_text(encoding='utf-8'),args.csv),ensure_ascii=False,indent=2))
