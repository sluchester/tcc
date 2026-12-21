#!/usr/bin/env python3
"""Terminal com registro: python capture_serial.py COM5 bancada.log --baud 115200."""
import argparse,threading,sys,time
import serial
p=argparse.ArgumentParser();p.add_argument('port');p.add_argument('log');p.add_argument('--baud',type=int,default=115200);a=p.parse_args()
with serial.Serial(a.port,a.baud,timeout=.2) as s,open(a.log,'a',buffering=1) as f:
 stop=threading.Event()
 def read():
  while not stop.is_set():
   data=s.readline().decode(errors='replace')
   if data:sys.stdout.write(data);sys.stdout.flush();f.write(data)
 t=threading.Thread(target=read,daemon=True);t.start()
 try:
  for line in sys.stdin:s.write(line.encode())
 except KeyboardInterrupt:pass
 finally:stop.set();t.join(timeout=1)
