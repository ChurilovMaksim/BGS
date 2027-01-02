"""Independent exact SHA recovery gate after executor reset.
Pinned prior independent local manifest and plan SHA are recomputed from full official receipts.
No scientific source or hosted artifact is changed.
"""
from pathlib import Path
import json,hashlib,sys
D=Path(__file__).parent
RUN=53309253199
HEAD='baed0d387cb0f4f1d939e1c939dd503c4ea71909'
BASE='509610976f073dce87a0b5a12ff6f56c1ff40e29'
MERGE='784729b347a3ebc9a34f66169096dce5eafe5cf4'
TREE='72ad2b5936650570de9323810c2a57fc9a68b362'
SOURCE='2609cab17fb5996f62bc6bad3934b31c9f91c5ba722814b52de25d9a9cbf9310'
PLAN='25ee73adb64f0d24e2f4b902a2af56d889726511ee1b6719b67d7b6548772535'
PINS={'numpy':'2.3.5','sympy':'1.14.0','mpmath':'1.3.0','matplotlib':'3.10.8','scipy':'1.17.0','python-flint':'0.8.0','threadpoolctl':'3.6.0'}
NEW_LOGS=dict(zip([f'verify_neumann_20270102_{n}_{k}' for n in range(2775,2780) for k in ('author','peer')],[
 '44c983e66046f05fe5842a70b4ce34cba006494c0eacf35c52dae16eb81f1094','a0b4bfed826ce056ad77ada1f13f62865ac61419a3230246834b7151668ed6e8',
 '8ba24fefdf18557a1e706c61fde91be6b82aa499552630973f4e2546b9aeb3e9','2b2f0bd752d194f2eeaee90c3dedfd85758a63400bfcb7d48e7cf7cc88b74230',
 '9f86ef337346bbef751681e1b58e0546a79774b560d10f52916e6b070b9aac24','c6ebb651a3b18014548943b8c7dc83cabf0547ee7b0f623347f61a7834e528a9',
 '6bc8bbb10989f2986a19b1215992cbfa7225b481db9ffc19ed84319aee34c22b','7a05cdd8995aabb5ab348bcc6f2de83093fae2afc9b120c3c57cf34b6c8c5898',
 '16d4d3f580e991226e63a5dbb911c24f4859ab5a906bf2dacc0752539d978401','3117764cd3820c9df382ad9b996506d16e6fdb8086f9b86eb9673f22b8687023']))
def ck(v,m):
 if not v:raise RuntimeError(m)
def sha(f): return hashlib.sha256(Path(f).read_bytes()).hexdigest()
def digest(x):return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def own(name,producer):
 k=producer or name
 if k.startswith('cpp_') or k in {'pell_floquet_regression','extremal_resonance'}:return 0
 return 1+int.from_bytes(hashlib.sha256(k.encode()).digest()[:8],'big')%7
def port(cmd,a):
 result=[]
 for arg in cmd:
  if arg==a['python']: result.append('$PYTHON');continue
  p=Path(arg);new=arg
  if p.is_absolute():
   for k in sorted(('root','build','logs','certificates'),key=lambda k:-len(a[k])):
    q=Path(a[k])
    if p.is_relative_to(q):
     rel=p.relative_to(q).as_posix();new='$'+k.upper()+('/'+rel if rel!='.' else '');break
  result.append(new)
 return result
coverage={};files={};reports=[];entries={};manifest=None;golden_mismatches=[]
for d in sorted(D.glob(f'workspace-shard-{RUN}-1-*')):
 if not d.is_dir():continue
 s=int(d.name.split('-')[-1]);X=json.loads((d/'workspace.json').read_text());root=d/'checks'
 ck(X['input_commit']==MERGE and X['source_mode']=='git','merge ref/source mode')
 ck(X['source_manifest'] and digest(X['source_manifest'])==X['source_tree_sha256_before']==X['source_tree_sha256_after']==SOURCE and len(X['source_manifest'])==47076,'source fingerprint')
 if manifest is None:manifest=X['source_manifest']
 ck(X['source_manifest']==manifest,'identical all source maps')
 ck(X['complete_plan_sha256']==PLAN and X['source_tree_unchanged'] and X['git_status_before']==X['git_status_after']==[] and not X['allow_dirty'],'source stable exact plan')
 ck(X['selection']=={'mode':'workspace-shard','index':s,'count':8} and X['source_validation_error'] is None,'exact partition provenance')
 ck(set(q.name for q in d.iterdir())=={'checks','workspace.json'},'exact shard artifact shape')
 tool=X['toolchain'];ck(tool['packages']==PINS and all(dict(tool['installed_distributions']).get(k)==v for k,v in PINS.items()),'all pinned observed and installed distributions')
 ck(tool['requirements_sha256']==manifest['requirements.txt'] and tool['verify_workspace_sha256']==manifest['computations/maintenance/verify_workspace.py'],'exact toolchain source')
 ck(tool['cmake_lists_sha256']==manifest['CMakeLists.txt'] and tool['python_executable']==X['path_anchors']['python'] and X['python_assertions']=='Child PYTHONOPTIMIZE=0; verifier assert statements enabled.','exact toolchain and asserts')
 rows=X['checks'];a=X['path_anchors'];ck(X['passed']==X['total']==len(rows),'all shard pass')
 def chkpath(path,h,size=None):
  p0=Path(path);base=Path(a['logs']);ck(p0.is_absolute() and p0.is_relative_to(base),'physical path anchor')
  rel=p0.relative_to(base).as_posix();p=root/rel
  ck(p.is_file() and not p.is_symlink() and sha(p)==h,'physical downloaded artifact '+rel)
  if size is not None:ck(p.stat().st_size==size and size>0,'size')
  return rel
 progress=chkpath(X['progress_receipt'],X['progress_receipt_sha256'])
 events=[json.loads(line)for line in (root/progress).read_text().splitlines()]
 indexed={e['index']:e['row']for e in events if e['event']=='check_completed'}
 ck(len(indexed)==len(rows) and all(indexed[j]==r for j,r in enumerate(rows)),'progress exact order')
 ck(events[0]['event']=='run_started' and events[-1]['event']=='checks_finished' and events[-1]['checks_and_source_pass'],'progress terminal')
 ck(events[0]['input_commit']==MERGE and events[0]['source_tree_sha256']==SOURCE and events[0]['selection']==X['selection'] and events[-1]['git_status_after']==[] and events[-1]['source_tree_unchanged'] and events[-1]['source_validation_error'] is None and not any(e['event']=='runner_error' for e in events),'progress provenance')
 exe_hashes={}
 for r in rows:
  name=r['name'];prod=r.get('producer');ck(name not in coverage and own(name,prod)==s,'duplicate and lane')
  ck(r['sha256']==manifest[r['source']] and r['source_unchanged'] and r['exit_code']==0 and r['execution_status']=='passed','source row')
  cmd=list(r['command'])
  h=r['executable_sha256'];ck(len(h)==64 and h!='0'*64 and all(c in '0123456789abcdef' for c in h) and exe_hashes.setdefault(cmd[0],h)==h,'executable provenance')
  if r.get('staged_source'):
   ck(r['staged_source_unchanged'],'source staging')
   chkpath(r['staged_source'],r['sha256']);chkpath(r['output_artifact'],r['output_artifact_sha256']);cmd[1]=str(Path(a['root'])/r['source'])
  entries[name]={'name':name,'source':r['source'],'command':port(cmd,a),'producer':prod}
  chkpath(str(Path(a['logs'])/(name+'.log')),r['log_sha256'])
  for f in r.get('declared_output_artifacts',[]):chkpath(f['path'],f['sha256'],f['bytes'])
  if prod:
   ck(r['input_artifact_unchanged'] and prod in coverage,'producer ordering')
   prev=coverage[prod];ck(any(f['path']==r['input_artifact'] and f['sha256']==r['input_artifact_sha256'] for f in prev['declared_output_artifacts']),'input certificate')
   chkpath(r['input_artifact'],r['input_artifact_sha256'])
  if name in NEW_LOGS and NEW_LOGS[name]!=r['log_sha256']:golden_mismatches.append({'name':name,'required_golden_sha':NEW_LOGS[name],'actual_log_sha':r['log_sha256']})
  coverage[name]=r
 for f in root.rglob('*'):
  ck(not f.is_symlink(),'symlink prohibited')
  if f.is_file():
   rel=f.relative_to(root).as_posix();ck(rel not in files,'file collision');files[rel]=sha(f)
 reports.append({'index':s,'checks':len(rows),'receipt':sha(d/'workspace.json')})
print('partial exact shards',len(reports),'rows',len(coverage),'files',len(files),flush=True)
out={'status':'FORENSIC_ONLY_GATE_BLOCKED' if golden_mismatches else 'PARTIAL' if len(coverage)!=2681 else 'ALL_SHARDS_EXACT','head':HEAD,'merge_ref':MERGE,'source_sha':SOURCE,'source_paths':47076,'plan_sha':PLAN,'shards':reports,'checks':len(coverage),'file_count':len(files),'all_pins':True,'golden_mismatches':golden_mismatches}
(D/'shards_forensic_not_gate.json').write_text(json.dumps(out,indent=2)+'\n')
A=D/f'independent-computation-{RUN}'
if not A.is_dir():sys.exit(0)
ck(len(coverage)==2681 and len(reports)==8,'all 8')
ck(set(NEW_LOGS)<=set(coverage),'all ten canonical scientific logs')
x=json.loads((A/'workspace.json').read_text())
ck(x['input_commit']==MERGE and x['source_manifest']==manifest and digest(x['source_manifest'])==x['source_tree_sha256_before']==x['source_tree_sha256_after']==SOURCE,'aggregate exact source')
ck(x['complete_plan_sha256']==PLAN and x['source_tree_unchanged'] and x['selection']=='complete Python/C++ surface' and x['passed']==x['total']==2681,'aggregate complete')
names=[r['name'] for r in x['checks']]
ck(len(set(names))==len(names)==len(coverage) and [coverage[n]for n in names]==x['checks'],'aggregate exact row order')
# Independently reconstruct PORTABLE canonical complete plan and bind its order to historic local digest.
ck(digest([entries[n]for n in names])==PLAN,'reconstructed independent COMPLETE ordered plan SHA')
for d in sorted(D.glob(f'workspace-shard-{RUN}-1-*')):
 if d.is_dir():
  t=json.loads((d/'workspace.json').read_text()); lane=t['selection']['index']; ck([r['name'] for r in t['checks']]==[n for n in names if own(n,entries[n]['producer'])==lane],'exact original shard subsequence')
ck(files==x['artifact_file_sha256'],'aggregate exact file path map')
for k,h in x['artifact_file_sha256'].items():ck(sha(A/'checks'/k)==h,'physical aggregate artifact '+k)
for k,z in enumerate(x['raw_shard_receipts']):
 f=A/'checks'/'_workspace_shard_receipts'/f'{k}.json';ck(sha(f)==z['sha256']==reports[k]['receipt'],'copied raw shard receipt')
progress=A/'checks'/'_workspace_shard_receipts'/'aggregate_progress.jsonl';ck(sha(progress)==x['progress_receipt_sha256'],'aggregate progress')
events=[json.loads(line) for line in progress.read_text().splitlines()];ev=[e['row']for e in events if e['event']=='check_completed'];ck(ev==x['checks'] and events[-1]['checks_and_source_pass'],'aggregate progress exact order')
replay=D/f'explicit-replay-{RUN}-1';r=json.loads((replay/'explicit-replay-receipt.json').read_text())
ck(r['input_commit']==MERGE and r['source_manifest']==manifest and r['source_tree_sha256']==SOURCE and r['workflow_sha256']==manifest['.github/workflows/ci.yml'],'explicit exact source pin')
ck(r['kind']=='explicit-replay-successful-job-files' and r['logs'],'explicit status')
for k,h in r['logs'].items():ck(sha(replay/'checks'/k)==h==sha(A/'checks'/'_explicit_replays'/k),'explicit physical and aggregate log '+k)
ck(sha(A/'checks'/'_explicit_replay_receipt.json')==sha(replay/'explicit-replay-receipt.json')==x['explicit_replays']['receipt_sha256'],'explicit receipt')
ck(sha(A/'fixed-map-replay'/'verification.json')==sha(replay/'fixed-map-replay'/'verification.json')==r['supplement_sha256']==x['explicit_replays']['supplement_sha256'],'explicit supplement')
out.update(status='FORENSIC_ONLY_GATE_BLOCKED' if golden_mismatches else 'PASS',reconstructed_plan_digest=PLAN,explicit_logs=len(r['logs']),aggregate_receipt_sha256=sha(A/'workspace.json'),aggregate_progress_sha256=sha(progress))
p=D/'final_forensic_not_gate.json';p.write_text(json.dumps(out,indent=2)+'\n');print(out,sha(p))
