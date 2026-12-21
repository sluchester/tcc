#!/usr/bin/env python3
"""Fixtures SINTETICAS, nao sao codigos medidos no controle do usuario."""
import unittest,tempfile,pathlib,subprocess,sys,json,csv
ROOT=pathlib.Path(__file__).resolve().parents[1]
class ToolsTest(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.d=pathlib.Path(self.tmp.name)
 def tearDown(self):self.tmp.cleanup()
 def run_tool(self,name,*args):
  return subprocess.run([sys.executable,str(ROOT/'tools'/name),*map(str,args)],capture_output=True,text=True)
 def log(self,reg18=0xB0,codeb=11259362,protocol=1):
  regs=[0]*47;regs[0]=0x0d;regs[2]=0x2e;regs[8]=0x30;regs[0x12]=reg18
  f=round(433920000*65536/26000000);regs[13:16]=[(f>>16)&255,(f>>8)&255,f&255]
  p=self.d/'synthetic.log'
  p.write_text(f'SAVED,A,11259361,24,{protocol},350\nSAVED,B,{codeb},24,{protocol},355\nREGS,'+','.join(f'{x:02X}' for x in regs)+'\n')
  return p
 def test_profile_valid(self):
  out=self.d/'rf.h';r=self.run_tool('profile_from_log.py',self.log(),out)
  self.assertEqual(r.returncode,0,r.stderr);self.assertIn('RF_PULSE_US=352',out.read_text())
 def test_manchester_rejected(self):
  self.assertNotEqual(self.run_tool('profile_from_log.py',self.log(reg18=0xB8),self.d/'rf.h').returncode,0)
 def test_duplicate_buttons_rejected(self):
  self.assertNotEqual(self.run_tool('profile_from_log.py',self.log(codeb=11259361),self.d/'rf.h').returncode,0)
 def test_other_protocol_rejected(self):
  self.assertNotEqual(self.run_tool('profile_from_log.py',self.log(protocol=2),self.d/'rf.h').returncode,0)
 def test_acl_preserves_admin(self):
  p=self.d/'old.json';o=self.d/'new.json';admin={'privilege':5,'authMode':2,'subjects':[112233],'targets':None}
  p.write_text(json.dumps([admin]));r=self.run_tool('merge_acl.py',p,o)
  self.assertEqual(r.returncode,0,r.stderr);data=json.loads(o.read_text());self.assertEqual(data[0],admin);self.assertEqual(data[1]['privilege'],3)
 def test_acl_refuses_no_admin(self):
  p=self.d/'old.json';p.write_text('[]')
  self.assertNotEqual(self.run_tool('merge_acl.py',p,self.d/'new.json').returncode,0)
 def test_analysis_denominator_and_missing_latency(self):
  p=self.d/'synthetic.csv';p.write_text('trial_id,scenario,rf_ok,matter_ok,physical_ok,duplicate_actions,latency_ms\n1,test,1,1,1,0,100\n2,test,1,0,0,0,\n')
  r=self.run_tool('analyze_trials.py',p);self.assertEqual(r.returncode,0,r.stderr);x=json.loads(r.stdout)['test']
  self.assertEqual(x['physical_success'],.5);self.assertEqual(x['latency_samples'],1);self.assertEqual(x['latency_p95_ms'],100)
if __name__=='__main__':unittest.main()
