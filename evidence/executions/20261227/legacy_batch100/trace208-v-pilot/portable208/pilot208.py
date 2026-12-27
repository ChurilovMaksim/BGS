#!/usr/bin/env python3
"""Single disk-streamed V208 candidate. Plan only by default; not authorized while main heavy job runs."""
if not __debug__:raise RuntimeError('optimized interpreter forbidden')
import argparse,os,sys,json,time,subprocess,hashlib,shutil
from pathlib import Path
HERE=Path(__file__).resolve().parent
SOURCES={
 'cert49_build.py':('computations/verification/lineH/code/cert49_build.py','2b5d693fe60da8f56e5e5e78dcf9a08bbbd84dd649212055831971b7bb363610'),
 'ghat_arb.py':('computations/verification/lineH/code/ghat_arb.py','09b4e8ac1bbd58f23b95adde761302bd75c5211822dd003321acb1d99a1649c5'),
 'lawlib.py':('computations/verification/lineE/step2/lawlib.py','73b49942dd94d625f54e5d0a0739c05da375579c5a397bf6638af6857be0bc9e')}
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  while x:=f.read(1<<20):h.update(x)
 return h.hexdigest()
def mem():
 for x in Path('/proc/meminfo').read_text().splitlines():
  if x.startswith('MemAvailable:'):return int(x.split()[1])
 raise RuntimeError('no Linux MemAvailable available')
def rss(pid):
 try:
  for x in Path(f'/proc/{pid}/status').read_text().splitlines():
   if x.startswith('VmRSS:'):return int(x.split()[1])
 except FileNotFoundError:pass
 return 0
def main():
 p=argparse.ArgumentParser()
 p.add_argument('--repo',type=Path,required=True);p.add_argument('--work',type=Path,required=True)
 p.add_argument('--sector',type=int,choices=[0,2,4,6],default=2)
 p.add_argument('--stream-builder',action='store_true',help='use hash-pinned memory-streamed raw output transform; requires independent review/coordination')
 p.add_argument('--existing-prefix',type=Path)
 p.add_argument('--existing-sha-json',type=Path,help='required with --existing-prefix; keys build_json_sha256, mid_sha256, rad_sha256 from independently authenticated actual builder receipt')
 p.add_argument('--execute',action='store_true',help='default plan only')
 p.add_argument('--memory-clearance',choices=['supervisor-approved'])
 p.add_argument('--threads',type=int,default=2)
 p.add_argument('--min-available-mib',type=float,default=4096)
 p.add_argument('--max-child-rss-mib',type=float,default=1400)
 p.add_argument('--max-builder-rss-mib',type=float,help='optional separate supervisor-approved cap for raw builder; default child cap')
 p.add_argument('--timeout',type=float,default=7200)
 a=p.parse_args();repo=a.repo.resolve();work=a.work.resolve(); b=a.sector
 if work==repo or repo in work.parents:raise RuntimeError('work must be outside pinned repo')
 if a.stream_builder and a.existing_prefix:raise RuntimeError('stream-builder and existing-prefix mutually exclusive')
 if a.threads<1 or min(a.min_available_mib,a.max_child_rss_mib,a.timeout)<=0 or (a.max_builder_rss_mib is not None and a.max_builder_rss_mib<=0):raise RuntimeError('invalid resource guard')
 for _,(rel,digest) in SOURCES.items():
  if sha(repo/rel)!=digest:raise RuntimeError('source hash mismatch '+rel)
 prefix=a.existing_prefix.resolve() if a.existing_prefix else work/'raw'/f'prodV{b}'
 build=[work/'source'/'load_builder.py','V','-1','2','0.85','30','3.5','150','40',b,prefix,128,24]
 pwr=[*range(1,{0:13,2:17,4:21,6:17}[b]),*([16,32] if b==0 else [24])]
 cert=[HERE/('dom_anchored.py' if b==0 else 'rest_anchors.py'),prefix,b,*(['1.5','.05'] if b==0 else ['1.45']),','.join(map(str,pwr)),work/f'V{b}_fresh.json']
 print('candidate only; NOT started unless --execute and --memory-clearance supervisor-approved given. Sector',b)
 print('builder',[str(x) for x in build]);print('certificate',[str(x) for x in cert])
 print('BGS_STREAM_GEMM=1 BGS_FINAL_GRAM=1 BGS_MATRIX_SCRATCH='+str(work/'scratch'))
 print('stream builder',a.stream_builder)
 print('min available MiB',a.min_available_mib,'max child RSS MiB',a.max_child_rss_mib,'builder-only RSS MiB',a.max_builder_rss_mib,'timeout seconds',a.timeout)
 if not a.execute:return
 if a.memory_clearance!='supervisor-approved':raise RuntimeError('explicit supervisor coordination required, no launch while TRACE173 heavy')
 if work.exists() and any(work.iterdir()):raise RuntimeError('pilot work must be new; never overwrite audit receipts')
 if mem()<a.min_available_mib*1024:raise RuntimeError('available memory below guard')
 for sub in ('raw','source','scratch'): (work/sub).mkdir(parents=True,exist_ok=True)
 if shutil.disk_usage(work).free<8*1024**3:raise RuntimeError('need >=8GiB disk scratch')
 # Reject tmpfs for work: on Linux find the longest mount path from /proc/self/mountinfo.
 best=None
 for l in Path('/proc/self/mountinfo').read_text().splitlines():
  pre,post=l.split(' - ',1); mp=pre.split()[4].replace('\\040',' '); fs=post.split()[0]
  try:work.relative_to(Path(mp))
  except ValueError:continue
  if best is None or len(mp)>len(best[0]):best=(mp,fs)
 if best is None or best[1] in ('tmpfs','ramfs'):raise RuntimeError('scratch must be disk-backed, not tmpfs/ramfs')
 for n,(rel,digest) in SOURCES.items():shutil.copyfile(repo/rel,work/'source'/n)
 # Original absolute sys.path entries cannot shadow the pinned local support.
 (work/'source'/'load_builder.py').write_text("if not __debug__:raise RuntimeError('optimized forbidden')\nimport sys,runpy,importlib.util\nfrom pathlib import Path\nhere=Path(__file__).resolve().parent\nfor mod in ('ghat_arb','lawlib'):\n sp=importlib.util.spec_from_file_location(mod,here/(mod+'.py'));m=importlib.util.module_from_spec(sp);sys.modules[mod]=m;sp.loader.exec_module(m)\nsys.argv=[str(here/'cert49_build.py'),*sys.argv[1:]]\nrunpy.run_path(sys.argv[0],run_name='__main__')\n")
 if a.stream_builder:
  from stream_builder import transform
  orig=work/'source'/'cert49_build.py'; transformed=work/'source'/'cert49_build_streamed.py'
  transformed.write_text(transform(orig.read_text()))
  loader=work/'source'/'load_builder.py';loader.write_text(loader.read_text().replace('cert49_build.py','cert49_build_streamed.py'))
 env=os.environ.copy();env.pop('PYTHONOPTIMIZE',None);env.update(BGS_STREAM_GEMM='1',BGS_FINAL_GRAM='1',BGS_MATRIX_SCRATCH=str(work/'scratch'),PYTHONDONTWRITEBYTECODE='1')
 for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BGS_BLAS_THREADS','NUMEXPR_NUM_THREADS'):env[k]=str(a.threads)
 def run(cmd,log,rss_cap=None):
  cap=a.max_child_rss_mib if rss_cap is None else rss_cap
  if mem()<a.min_available_mib*1024 or (work/'PAUSE').exists():raise RuntimeError('guard before child')
  start=time.monotonic();peak=0;low=mem()
  with (work/log).open('w') as f:
   proc=subprocess.Popen([sys.executable,*map(str,cmd)],cwd=work/'source',stdout=f,stderr=subprocess.STDOUT,env=env)
   while proc.poll() is None:
    peak=max(peak,rss(proc.pid));low=min(low,mem())
    if rss(proc.pid)>cap*1024 or mem()<a.min_available_mib*1024 or time.monotonic()-start>a.timeout or (work/'PAUSE').exists():
     proc.terminate()
     try:proc.wait(5)
     except subprocess.TimeoutExpired:proc.kill();proc.wait()
     raise RuntimeError(f'pilot guard stopped: peak {peak}KiB, min available {low}KiB')
    time.sleep(.5)
  print(log,'exit',proc.returncode,'peak RSSKiB',peak,'min availableKiB',low,'seconds',time.monotonic()-start,flush=True)
  if proc.returncode!=0:raise RuntimeError('pilot failed '+log)
 if not a.existing_prefix:run(build,'build.log',a.max_builder_rss_mib)
 else:
  if not all(Path(str(prefix)+s).is_file() for s in ('.json',f'_b{b}_mid.npy',f'_b{b}_rad.npy')):raise RuntimeError('existing actual inputs missing')
 # For existing-prefix this is a candidate only: supervisor must separately
 # authenticate its source/build/array SHA against actual fresh builder receipts.
 if a.existing_prefix:
  if not a.existing_sha_json:raise RuntimeError('existing actual input requires independently authenticated SHA receipt')
  expected=json.loads(a.existing_sha_json.read_text()); actual={field:sha(Path(str(prefix)+suff)) for suff,field in (('.json','build_json_sha256'),(f'_b{b}_mid.npy','mid_sha256'),(f'_b{b}_rad.npy','rad_sha256'))}
  if any(actual[k]!=expected.get(k) for k in actual):raise RuntimeError('existing actual input SHA mismatch')
  print('existing input exact SHA',actual)
 d=json.loads(Path(str(prefix)+'.json').read_text())
 if tuple(d[k] for k in ('typ','s','K0','rho','beta','K','K2','Nmax','Rmax','D','prec'))!=('V',-1,2,'0.85','3.5',30,24,150,40,6762,128):raise RuntimeError('fresh builder parameters mismatch')
 if str(b) not in d.get('sectors',{}) or 'secs' not in d:raise RuntimeError('builder did not complete its final receipt')
 suffs=(".json",f"_b{b}_mid.npy",f"_b{b}_rad.npy")
 before={suff:sha(Path(str(prefix)+suff)) for suff in suffs}
 proof_files=("rest_anchors.py","rest_dyadic.py","dom_anchored.py")
 proof_before={n:sha(HERE/n) for n in proof_files}
 (work/'pre_certificate_input_hashes.json').write_text(json.dumps(before,indent=2))
 run(cert,'certificate.log')
 after={suff:sha(Path(str(prefix)+suff)) for suff in suffs}
 if before!=after:raise RuntimeError('actual builder input changed during certificate')
 if proof_before!={n:sha(HERE/n) for n in proof_files}:raise RuntimeError('verifier source changed during certificate')
 out=json.loads((work/f'V{b}_fresh.json').read_text())
 if not out.get('certified'):raise RuntimeError('not a strict certified candidate')
 manifest=dict(pilot_code_sha256=sha(Path(__file__)),stream_builder_code_sha256=sha(HERE/"stream_builder.py") if a.stream_builder else None,transformed_builder_sha256=sha(work/"source"/"cert49_build_streamed.py") if a.stream_builder else None,loader_sha256=sha(work/"source"/"load_builder.py"),execution_log_sha256={n:sha(work/n) for n in ("build.log","certificate.log") if (work/n).is_file()},proof_code_sha256={n:sha(HERE/n) for n in ("rest_anchors.py","rest_dyadic.py","dom_anchored.py")},builder_source_sha256={n:sha(work/"source"/n) for n in SOURCES},actual_inputs_sha256=after,pre_certificate_input_hashes_sha256=sha(work/"pre_certificate_input_hashes.json"),builder_argv=[str(x) for x in build],certificate_argv=[str(x) for x in cert],result_sha256=sha(work/f"V{b}_fresh.json"),resource_guard={"threads":a.threads,"stream_builder":a.stream_builder,"min_available_mib":a.min_available_mib,"max_child_rss_mib":a.max_child_rss_mib,"max_builder_rss_mib":a.max_builder_rss_mib,"timeout":a.timeout})
 (work/"pilot_manifest.json").write_text(json.dumps(manifest,indent=2))
 print('Candidate strict result. Independent reviewer must check v208 adaptive/streamed code and receipt before status promotion.')
if __name__=='__main__':main()
