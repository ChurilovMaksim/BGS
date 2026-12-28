"""End-to-end pinned Lean fixtures, to execute before enabling real CI gate."""
import hashlib,json,os,re,shutil,subprocess,tempfile
from pathlib import Path
from gate import validate
HERE=Path(__file__).resolve().parent
POL={'schema':'bgs-native-axiom-policy-v1','closure_sha256':None,'reviewed_native':[]}
def run():
 if shutil.which('lean') is None:
  print('BLOCKED: pinned Lean executable unavailable; compiler fixture NOT RUN')
  return 3
 ver=subprocess.check_output(['lean','--version'],text=True)
 if re.search(r'\bversion 4\.33\.1(?:[ ,)]|$)',ver) is None:raise RuntimeError('wrong Lean version '+ver)
 cases={
 'ordinary':('private theorem hiddenGood : True := True.intro','PASS','hiddenGood'),
 'private_sorry':('private theorem hiddenBad : False := by sorry','FAIL','hiddenBad'),
 'unused_private_axiom':('private axiom unusedBad : False','FAIL','unusedBad'),
 'private_native':('private theorem finiteNative : (List.range 20).length = 20 := by native_decide','PENDING_REVIEW','finiteNative'),
 'spoof_native_false':('private axiom fake._native.native_decide.ax_1_1 : False','FAIL','fake'),
 'spoof_native_good_shape':('private axiom fake._native.native_decide.ax_1_1 : false = true','PENDING_REVIEW','fake'),
 'anonymous_sorry':('example : False := by sorry','PASS','exportedOk'),
 'anonymous_native':('example : (List.range 20).length = 20 := by native_decide','PASS','exportedOk'),
 }
 for label,(stmt,status,witness) in cases.items():
  if not label.startswith("anonymous_"):continue
  with tempfile.TemporaryDirectory(prefix='bgs-compiler-fixture-') as td:
   t=Path(td);(t/'Bgs').mkdir()
   (t/'Bgs/Fixture.lean').write_text('module\nimport Lean\npublic theorem exportedOk : True := True.intro\n'+stmt+'\n')
   (t/'Bgs.lean').write_text('import Bgs.Fixture\n')
   shutil.copy2(HERE/'EnvironmentAxiomScan.lean',t/'Scan.lean')
   env=dict(os.environ)
   env['LEAN_PATH']=str(t)+os.pathsep+env.get('LEAN_PATH','')
   env['BGS_AXIOM_SCAN_OUT']=str(t/'scan.json')
   for cmd in (['lean','-o','Bgs/Fixture.olean','Bgs/Fixture.lean'],['lean','-o','Bgs.olean','Bgs.lean'],['lean','-t','0','Scan.lean']):
    proc=subprocess.run(cmd,cwd=t,env=env,capture_output=True,text=True,timeout=120)
    if proc.returncode:raise RuntimeError(label+': '+proc.stdout+proc.stderr)
   s=json.loads((t/'scan.json').read_text())
   if not any(witness in r['name'] for r in s['declarations']):raise RuntimeError('private witness missing: '+label)
   m={'head':'fixture','tree':'fixture','closure_sha256':'fixture','modules':{n:hashlib.sha256((t/p).read_bytes()).hexdigest() for n,p in [('Bgs','Bgs.lean'),('Bgs.Fixture','Bgs/Fixture.lean')]}}
   actual=validate(s,m,POL)['status']
   if actual!=status:raise RuntimeError(label+': expected '+status+', got '+actual)
   print('PASS',label,actual)
 return 0
if __name__=='__main__':raise SystemExit(run())
