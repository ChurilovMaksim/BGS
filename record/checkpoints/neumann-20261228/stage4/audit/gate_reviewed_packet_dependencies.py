#!/usr/bin/env python3
'''Run independently checkable source, fixture, finite-Lean and publication gates on a named immutable registered BGS tree. Read-only against the source checkout. No credentials, commits, refs, CI policy edits or merging. The output log directory must be outside the checkout.'''
from pathlib import Path
import argparse,ast,concurrent.futures,hashlib,json,os,re,subprocess,sys,tempfile
if not __debug__:raise SystemExit('guard/check driver requires unoptimized Python')
req=lambda c,msg: None if c else (_ for _ in ()).throw(ValueError(msg))
h=lambda b:hashlib.sha256(b).hexdigest()
def main(z):
 w=z.worktree.resolve(); out=z.output_dir.resolve();req(not out.is_relative_to(w) and not out.exists(),'fresh out-of-tree output directory required');out.mkdir(parents=True); req(re.fullmatch(r'[0-9a-f]{40}',z.tree) and re.fullmatch(r'[0-9a-f]{64}',z.manifest_sha256),'full exact tree and manifest hashes required');git=lambda *a:subprocess.check_output(['git','-C',str(w),*a]);actual=git('write-tree').decode().strip();req(actual==z.tree and git('diff','--name-only')==b'', 'wrong index tree or unstaged source edits');mp=Path(z.registered_manifest);req(not mp.is_absolute() and '..' not in mp.parts and mp.parts[:2]==('evidence','research') and mp.name=='MANIFEST.json','registered evidence path required');b=(w/mp).read_bytes();req(h(b)==z.manifest_sha256,'manifest SHA mismatch');m=json.loads(b);files={f['path']:f['sha256'] for f in m['files']};
 for p,sha in files.items():
  pp=w/p;req(pp.resolve().is_relative_to(w) and pp.is_file() and not pp.is_symlink() and h(pp.read_bytes())==sha,'drift or link '+p)
 reg={r['id']:r for r in json.loads((w/'record/claims.json').read_text())['claims']};rs=[reg[x] for x in m['claim_ids']]; env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1');env.pop('PYTHONOPTIMIZE',None);env.pop('PYTHONPATH',None); records=[]
 def run(title,cmd,cwd=w,environment=env,timeout=600,log=True):
  v=subprocess.run(cmd,cwd=cwd,env=environment,capture_output=True,timeout=timeout);ss=v.stdout+v.stderr
  if log:(out/(title+'.txt')).write_bytes(ss)
  return v
 if z.phase=='scoped':
  lp=z.lean.resolve() if z.lean else None;req(lp and lp.is_file(),'pinned Lean executable needed');pin=(w/'formalization/lean-toolchain').read_text().strip().rsplit(':v',1)[-1];lv=run('lean-version',[str(lp),'--version']);req(lv.returncode==0 and ('version '+pin+',') in lv.stdout.decode(),'Lean version disagrees with lean-toolchain');items=sorted(set(t for r in rs for t in r['verifiers']+r['formalization']));
  declared={};prior_stdout={}
  for rid in m['claim_ids']:
   rp=mp.parent/(rid.rsplit('-',1)[-1]+'_independent_replays.json'); req(rp.as_posix() in files,'no immutable replay ledger '+str(rp)); lr=json.loads((w/rp).read_bytes()); req(lr.get('claim')==rid and lr.get('result')=='PASS','wrong per-scope replay ledger'); records_for_row=lr.get('replays',[]); req({one['source'] for one in records_for_row}==set(reg[rid]['verifiers']+reg[rid]['formalization']),'declared replay coverage mismatch '+rid)
   for one in records_for_row:
    p=one['source'];req(p in files and one['sha256']==files[p],'unfrozen per-row replay');v=one.get('local_module_sha256',{});req(p not in declared or declared[p]==v,'undeclared conflicting helper maps');declared[p]=v
    if p.endswith('.py'):
     hh=next(x['stdout_sha256'] for x in one['cases'] if x['mode']=='normal'); req(p not in prior_stdout or prior_stdout[p]==hh,'prior stdout digest conflicts');prior_stdout[p]=hh
  def scoped(p):
   src=w/p;req(p in files and src.is_file(),'unfrozen fixture '+p);d=out/src.stem;d.mkdir();f=d/src.name;f.write_bytes(src.read_bytes());rec=dict(path=p,sha256=files[p]);
   mods=declared[p];rec['checked_sibling_module_sha256']=mods
   for rel,sha in mods.items():
    pp=Path(rel);req(pp.parts[:2]==('computations','verification') and len(pp.parts)==3 and pp.suffix=='.py' and pp.name!=src.name and re.fullmatch(r'[0-9a-f]{64}',sha),'invalid fixture module');txt=git('show',actual+':'+rel);req((w/pp).resolve().is_relative_to(w) and (w/pp).is_file() and not (w/pp).is_symlink() and (w/pp).read_bytes()==txt and h(txt)==sha,'module drift '+rel);(d/pp.name).write_bytes(txt)
   if src.suffix=='.lean':
    v=run(src.stem,[str(lp),'-DwarningAsError=true','-o',str(d/(src.stem+'.olean')),str(f)],d);req(v.returncode==0 and b'warning:' not in v.stdout+v.stderr,'Lean '+p);return dict(**rec,kernel='PASS',version=pin)
   no_assert=not any(isinstance(x,ast.Assert) for x in ast.walk(ast.parse(f.read_bytes())));base=None;cases=[]
   for name,flags,mv in [('normal',[],{}),('-O',['-O'],{}),('-OO',['-OO'],{}),('env-1',[],{'PYTHONOPTIMIZE':'1'}),('env-2',[],{'PYTHONOPTIMIZE':'2'})]:
    v=run(src.stem+'-'+name,[sys.executable,*flags,str(f)],d,env|mv);oh=h(v.stdout)
    if name=='normal':req(v.returncode==0 and oh==prior_stdout[p],'normal proof/replay output drift '+p);base=oh;status='PASS'
    elif v.returncode==0:req(no_assert and oh==base,'silent optimization or changed output '+p);status='EXPLICIT_CHECKS_PASS'
    else:req(not v.stdout and any(k in v.stderr.lower() for k in (b'assert',b'optim',b'-o',b'normal python')),'non-guard optimized failure '+p);status='EARLY_REFUSAL'
    cases.append(dict(mode=name,exit=v.returncode,status=status,stdout_sha256=oh))
   return dict(**rec,cases=cases)
  with concurrent.futures.ThreadPoolExecutor(max_workers=4) as a:records=list(a.map(scoped,items))
 elif z.phase=='registration':
  cmds=[['computations/verification/scientific_registry_audit.py'],['computations/verification/bibliographic_metadata_audit.py','--self-test'],['computations/verification/repository_audit.py'],['computations/verification/text_control_audit.py'],['computations/verification/legacy_audit_coverage.py','--check-reviewed'],['computations/maintenance/frozen_packets.py','--check'],['computations/maintenance/frozen_packets.py','--compile-check'],['computations/maintenance/assertion_policy.py']]+[['computations/maintenance/'+n+'.py','--check'] for n in ('render_bibliography','render_claim_registry','render_errata','render_research_views','render_status','render_results','render_manuscript_scope','render_appendix_a')];
  for i,cmd in enumerate(cmds):v=run(str(i)+'-'+Path(cmd[0]).stem,[sys.executable,*cmd]);req(v.returncode==0,'failed '+str(cmd));records.append(dict(command=cmd,result='PASS'))
 elif z.phase=='manuscript':
  cmd=[sys.executable,'computations/maintenance/build_unified_manuscript.py','--engine',z.engine,'--output-dir',str(out/'full-manuscript')];v=run('full-manuscript',cmd,timeout=2400);req(v.returncode==0,'full manuscript failed');rec=json.loads((out/'full-manuscript/build_manifest.json').read_text());req(rec['status']=='PASS' and rec['sources_unchanged'] and not rec['forbidden_warnings'],'publication receipt did not pass');records.append(dict(status='PASS',pages=rec['page_count'],pdf_sha256=rec['pdf_sha256']))
 req(git('write-tree').decode().strip()==actual and not git('diff','--name-only'),'tree drift while checking');report=dict(phase=z.phase,tree=actual,manifest_sha256=z.manifest_sha256,outcome='PASS',checks=records,scope='Selected local gate only, no complete scientific proof or hosted merge clearance inferred.');(out/'result.json').write_text(json.dumps(report,indent=2)+'\n');print(f'{z.phase}: PASS, {len(records)} controls, tree {actual}')
if __name__=='__main__':
 a=argparse.ArgumentParser(description=__doc__);a.add_argument('--worktree',required=True,type=Path);a.add_argument('--tree',required=True);a.add_argument('--registered-manifest',required=True);a.add_argument('--manifest-sha256',required=True);a.add_argument('--output-dir',type=Path,required=True);a.add_argument('--phase',choices=['scoped','registration','manuscript'],required=True);a.add_argument('--lean',type=Path);a.add_argument('--engine',choices=['pdflatex','tectonic'],default='pdflatex')
 try:main(a.parse_args())
 except (ValueError,KeyError,FileNotFoundError) as e:raise SystemExit('REFUSED: '+str(e))
