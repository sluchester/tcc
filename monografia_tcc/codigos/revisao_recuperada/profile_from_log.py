#!/usr/bin/env python3
"""Gera perfil IDF a partir do dump real e registros SAVED do firmware Arduino."""
import argparse,re,pathlib
p=argparse.ArgumentParser();p.add_argument('log');p.add_argument('output');a=p.parse_args()
s=pathlib.Path(a.log).read_text(errors='replace')
dumps=re.findall(r'REGS,((?:[0-9A-Fa-f]{2},){46}[0-9A-Fa-f]{2})',s)
if not dumps:raise SystemExit('Falta linha REGS com 47 registradores: execute dump.')
regs=[int(v,16) for v in dumps[-1].split(',')]
codes={}
for label,value,bits,proto,pulse in re.findall(r'SAVED,([AB]),(\d+),(\d+),(\d+),(\d+)',s):
 if int(bits)!=24 or int(proto)!=1:raise SystemExit('Overlay suporta somente 24 bits/protocolo 1. Investigue o sinal antes de migrar.')
 codes[label]=(int(value),int(pulse))
if set(codes)!=set('AB'):raise SystemExit('Cadastre e registre A e B com os comandos a/b.')
if codes['A'][0]==codes['B'][0]:raise SystemExit('A e B iguais; capture novamente.')
if any(not 0<v<2**24 or not 100<=t<=1000 for v,t in codes.values()):raise SystemExit('Codigo/pulso fora da faixa do prototipo.')
if abs(codes['A'][1]-codes['B'][1])>0.2*codes['A'][1]:raise SystemExit('Tempos A/B divergem mais de 20%; investigar.')
if regs[0]!=0x0d or regs[2]!=0x2e or regs[8]!=0x30 or regs[0x12]&0x7F!=0x30:
 raise SystemExit('Perfil nao e OOK assincrono sem sync/Manchester e com GDOs previstos.')
freq=((regs[0x0D]<<16)|(regs[0x0E]<<8)|regs[0x0F])*26e6/65536
if not 432e6<=freq<=435e6:raise SystemExit('Frequencia fora da faixa de bancada esperada; confirmar cristal de 26 MHz.')
pulse=round((codes['A'][1]+codes['B'][1])/2)
out='''#pragma once
#include <cstdint>
// GERADO de captura fisica; revisar REGS e frequencia antes de usar.
'''
out+=f'constexpr uint32_t RF_PULSE_US={pulse};\n'
out+=f'constexpr uint32_t RF_CODE_A={codes["A"][0]}u, RF_CODE_B={codes["B"][0]}u;\n'
out+='constexpr uint8_t RF_REGS[47]={'+','.join(f'0x{x:02X}' for x in regs)+'};\n'
pathlib.Path(a.output).write_text(out)
print(f'Perfil gerado: {freq/1e6:.6f} MHz (cristal assumido 26 MHz), T={pulse} us')
