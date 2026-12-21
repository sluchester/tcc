#!/usr/bin/env python3
"""Analisa tentativas reais preenchidas no CSV; nao infere atuacao a partir de DISPATCH."""
import argparse,csv,collections,math,statistics,json
p=argparse.ArgumentParser();p.add_argument('csv');a=p.parse_args()
groups=collections.defaultdict(list)
with open(a.csv,newline='') as f:
 for r in csv.DictReader(f):
  if not r['trial_id'].strip():continue
  for k in ('rf_ok','matter_ok','physical_ok'):
   if r[k] not in ('0','1'):raise SystemExit(f'{r["trial_id"]}: {k} deve ser 0 ou 1')
  if int(r['duplicate_actions'])<0:raise SystemExit('Duplicacoes negativas')
  if r['latency_ms'] and (not math.isfinite(float(r['latency_ms'])) or float(r['latency_ms'])<0):raise SystemExit('Latencia invalida')
  groups[r['scenario']].append(r)
def wilson(k,n):
 z=1.96;p=k/n;d=1+z*z/n;c=(p+z*z/(2*n))/d;h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
 return [round(c-h,4),round(c+h,4)]
result={}
for name,rs in groups.items():
 n=len(rs);lat=sorted(float(r['latency_ms']) for r in rs if r['physical_ok']=='1' and r['latency_ms'])
 ok=sum(int(r['physical_ok']) for r in rs)
 result[name]={'n':n,'rf_success':sum(int(r['rf_ok']) for r in rs)/n,'matter_success':sum(int(r['matter_ok']) for r in rs)/n,'physical_success':ok/n,'physical_success_wilson95':wilson(ok,n),'duplicate_actions':sum(int(r['duplicate_actions']) for r in rs),'latency_samples':len(lat),'latency_median_ms':statistics.median(lat) if lat else None,'latency_p95_ms':lat[math.ceil(.95*len(lat))-1] if lat else None}
print(json.dumps(result,indent=2,ensure_ascii=False))
