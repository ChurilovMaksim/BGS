#!/usr/bin/env python3
"""Fail-closed policy for the exact Lean environment scan. Draft: not deployed CI."""
import argparse, gzip, hashlib, json, os, re, subprocess, tempfile
from pathlib import Path
from collections import Counter
SCOPE='environment declarations and transitive axiom footprint, not theorem-equivalence or proof of BGS'
ORDINARY={('propext',),('Classical','choice'),('Quot','sound')}
KINDS={'axiom','definition','theorem','opaque','quotient','inductive','constructor','recursor'}
HERE=Path(__file__).resolve().parent
def require(x,msg):
 if not x:raise ValueError(msg)
def sha(b):return hashlib.sha256(b).hexdigest()
def canonical(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def parts(v):
 require(isinstance(v,list) and v and all(type(x) is str and x or type(x) is int and x>=0 for x in v),'invalid structural Lean name')
 return tuple(v)
def read_json(path):
 def no_dup(pairs):
  d={}
  for k,v in pairs:
   require(k not in d,'duplicate JSON key: '+k);d[k]=v
  return d
 return json.loads(Path(path).read_text(),object_pairs_hook=no_dup)
def native_candidate(k):
 # Merely a classifier; matching the generated name cannot authorize it.
 return len(k)>=3 and k[-3:-1]==('_native','native_decide') and isinstance(k[-1],str) and re.fullmatch(r'ax_\d+_\d+',k[-1]) is not None
def manifest(root,head=None):
 def git(*a):return subprocess.check_output(['git','-C',str(root),*a])
 actual=git('rev-parse','HEAD').decode().strip()
 if head:require(actual==head,'wrong checkout HEAD')
 tree=git('rev-parse','HEAD^{tree}').decode().strip()
 paths=git('ls-tree','-r','--name-only',actual,'formalization').decode().splitlines()
 selected=sorted(p for p in paths if p=='formalization/Bgs.lean' or p.startswith('formalization/Bgs/') and p.endswith('.lean') or p in {'formalization/lean-toolchain','formalization/lakefile.toml','formalization/lake-manifest.json'})
 files={}
 for p in selected:
  b=git('show',actual+':'+p)
  require((root/p).is_file() and (root/p).read_bytes()==b,'source/worktree drift '+p)
  if p.endswith('.lean'):
   # Conservative separate safeguard: environment import not independent kernel rechecking.
   require(not re.search(rb'set_option\s+debug\.skipKernelTC\s+true\b',b),'kernel typechecking bypass marker '+p)
  files[p]=sha(b)
 mods={p.removeprefix('formalization/').removesuffix('.lean').replace('/','.'):digest for p,digest in files.items() if p.endswith('.lean')}
 # Detect untracked/new project source too, not just the committed list.
 actualfiles={str(p.relative_to(root)) for p in (root/'formalization/Bgs').rglob('*.lean')}|{'formalization/Bgs.lean'}
 require(actualfiles=={p for p in files if p.endswith('.lean')},'module filesystem/commit mismatch')
 require((root/'formalization/lean-toolchain').read_text().strip()=='leanprover/lean4:v4.33.1','wrong pinned Lean toolchain')
 return dict(head=actual,tree=tree,sources=files,modules=mods,closure_sha256=sha(canonical(files)))
def validate(scan,man,policy):
 require(scan.get('schema')=='bgs-environment-axiom-scan-v1','scan schema')
 require(scan.get('private_environment') is True and scan.get('trust_level')==0,'private data or trust level invalid')
 modules=scan.get('modules');rows=scan.get('declarations')
 require(type(modules) is list and type(rows) is list and rows,'scan empty')
 require(scan.get('module_count')==len(modules) and scan.get('declaration_count')==len(rows),'scan count mismatch')
 require(scan.get('serialized_declaration_count')==len(rows),'serialized/kernel roster count mismatch')
 module_names=[m.get('name') for m in modules]
 require(len(set(module_names))==len(module_names) and set(module_names)==set(man['modules']),'project module roster mismatch')
 require(all(m.get('has_data') is True and m.get('private_loaded') is True for m in modules),'private module data missing')
 by_key={}
 for row in rows:
  k=parts(row.get('key'));require(k not in by_key,'duplicate declaration key')
  require(row.get('module') in man['modules'] and row.get('kind') in KINDS,'unmapped module or kind')
  require(isinstance(row.get('name'),str) and type(row.get('unsafe')) is bool and type(row.get('partial')) is bool and type(row.get('boolean_eq_true')) is bool,'row metadata')
  require(type(row.get('axioms')) is list,'missing axiom list')
  by_key[k]=row
 require(policy.get('schema')=='bgs-native-axiom-policy-v1','policy schema')
 permits=policy.get('reviewed_native',[]);require(type(permits) is list,'allowlist')
 require(not permits or policy.get('closure_sha256')==man['closure_sha256'],'reviewed native policy source closure drift')
 def permit_key(x):
  return (x['decl_module'],parts(x['decl_key']),x['axiom_module'],parts(x['axiom_key']))
 allow={}
 for x in permits:
  k=permit_key(x)
  require(k not in allow and type(x.get('review_note')) is str and x['review_note'].strip(),'duplicate or empty native review')
  require(x['decl_module'] in man['modules'] and x['axiom_module'] in man['modules'],'native review outside project')
  require(x.get('decl_source_sha256')==man['modules'][x['decl_module']] and x.get('axiom_source_sha256')==man['modules'][x['axiom_module']],'native review source drift')
  require(native_candidate(parts(x['axiom_key'])),'review entry is not native candidate')
  allow[k]=x
 used=set();events=[];hard=[];pending=[];counts=Counter()
 for k,row in by_key.items():
  mod=row['module']
  if row['unsafe'] or row['partial']:pending.append({'declaration':row['name'],'module':mod,'reason':'unsafe_or_partial_constant_review'})
  seen=set()
  for ax in row['axioms']:
   ak=parts(ax.get('key'))
   require(ak not in seen,'duplicate axiom key in declaration');seen.add(ak)
   require(type(ax.get('name')) is str and type(ax.get('module')) is str and ax['module'] and ax.get('kind') in KINDS and type(ax.get('boolean_eq_true')) is bool and type(ax.get('unsafe')) is bool,'axiom provenance metadata')
   event={'decl_name':row['name'],'decl_module':mod,'decl_key':list(k),'axiom_name':ax['name'],'axiom_module':ax['module'],'axiom_key':list(ak)}
   if ax['module'] in man['modules']:
    require(ak in by_key,'project axiom absent from declaration enumeration')
    origin=by_key[ak]
    require(origin['module']==ax['module'] and origin['kind']==ax['kind'] and origin['boolean_eq_true']==ax['boolean_eq_true'] and origin['unsafe']==ax['unsafe'],'inconsistent project axiom metadata')
   if ak in ORDINARY and not ax['unsafe']:
    event['class']='ordinary'
   elif 'sorryAx' in ak:
    event['class']='forbidden_sorry';hard.append(event)
   elif native_candidate(ak) and ax['kind']=='axiom' and ax['boolean_eq_true'] and not ax['unsafe'] and ax['module'] in man['modules']:
    pkey=(mod,k,ax['module'],ak)
    if pkey in allow:
     event['class']='reviewed_native_trust';used.add(pkey)
    else:
     event['class']='native_trust_pending_review';pending.append(event)
   else:
    event['class']='forbidden_unknown_axiom';hard.append(event)
   counts[event['class']]+=1;events.append(event)
  if not seen:counts['no_axioms']+=1
  if row['kind']=='axiom' and k not in seen:
   hard.append({'declaration':row['name'],'module':mod,'reason':'axiom_self_missing_from_footprint'})
 unused=set(allow)-used
 require(not unused,'stale/unused reviewed native exception')
 status='FAIL' if hard else 'PENDING_REVIEW' if pending else 'PASS'
 return dict(schema='bgs-environment-axiom-policy-result-v1',scope=SCOPE,head=man['head'],tree=man['tree'],closure_sha256=man['closure_sha256'],declarations=len(rows),module_count=len(modules),module_declaration_counts=dict(Counter(x['module'] for x in rows)),axiom_edge_counts=dict(counts),status=status,hard_failures=hard,pending_review=pending,events=events)
def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('--root',type=Path,required=True)
 p.add_argument('--expected-head')
 p.add_argument('--policy',type=Path,default=HERE/'native_policy.initial.json')
 p.add_argument('--output-dir',type=Path,required=True)
 args=p.parse_args();root=args.root.resolve();args.output_dir.mkdir(parents=True,exist_ok=True)
 # Caller must execute this after successful exact clean-tree lake build.
 # No reuse of an arbitrary hand-supplied scan, and no claim of independent recheck.
 man=manifest(root,args.expected_head)
 version=subprocess.check_output(['lake','env','lean','--version'],cwd=root/'formalization',text=True,timeout=30).strip()
 require(re.search(r'\bversion 4\.33\.1(?:[ ,)]|$)',version) is not None,'unexpected compiler version: '+version)
 with tempfile.TemporaryDirectory(prefix='bgs-axiom-scan-') as tmp:
  path=Path(tmp)/'scan.json'
  env=dict(os.environ,BGS_AXIOM_SCAN_OUT=str(path))
  proc=subprocess.run(['lake','env','lean','-t','0',str(HERE/'EnvironmentAxiomScan.lean')],cwd=root/'formalization',env=env,capture_output=True,text=True,timeout=600)
  (args.output_dir/'lean.log').write_text(proc.stdout+proc.stderr)
  require(proc.returncode==0 and path.is_file(),'Lean scan failed or no receipt; not PASS')
  scan=read_json(path)
  after=manifest(root,man['head']);require(after==man,'tree drift during scan')
  result=validate(scan,man,read_json(args.policy))
  # Canonicalize ordering on storage; policy validates actual raw data above.
  (args.output_dir/'scan.json').write_bytes(canonical(scan))
  result.update(compiler_version=version,validator_sha256=sha(Path(__file__).read_bytes()),scanner_sha256=sha((HERE/'EnvironmentAxiomScan.lean').read_bytes()),policy_sha256=sha(args.policy.read_bytes()),scan_sha256=sha(canonical(scan)),source_manifest=man)
  (args.output_dir/'policy_result.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
  print(result['status'],result['axiom_edge_counts'])
  return 0 if result['status']=='PASS' else 2 if result['status']=='PENDING_REVIEW' else 1
if __name__=='__main__':raise SystemExit(main())
