#!/usr/bin/env python3
"""Preserve all reviewed metadata non-graph fields on an isolated local candidate.
Merge only monotonic reviewed field extensions. Nonmonotonic values fail closed.
No remote write, branch change, or source observation invented. Input manifest is
an earlier exact local-only mechanical resolver output. Output new manifest.
"""
import argparse,copy,hashlib,json,os,subprocess
from pathlib import Path
ap=argparse.ArgumentParser();ap.add_argument('worktree');ap.add_argument('input_manifest');ap.add_argument('output_manifest');args=ap.parse_args()
root=Path(args.worktree);os.chdir(root);manifest=json.loads(Path(args.input_manifest).read_text());main=manifest['main'];research=manifest['research'];before=manifest['resolved_tree']
def g(*a):return subprocess.check_output(['git',*a])
def load(ref,p):return json.loads(g('show',ref+':'+p))
def index(x):z={v['id']:v for v in x};assert len(z)==len(x);return z
def dump(p,x):Path(p).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
assert g('rev-parse','HEAD').decode().strip()==main and g('write-tree').decode().strip()==before
assert not g('diff','--name-only').strip() and not g('ls-files','--others','--exclude-standard').strip()
def rec(ref):
 ptr=load(ref,'literature/metadata_audit.json');data=g('show',ref+':'+ptr['cache']);assert hashlib.sha256(data).hexdigest()==g('show',ref+':'+ptr['digest']).decode().split()[0];return index(json.loads(data)['records'])
M,R=map(rec,(main,research));ptr=json.loads(Path('literature/metadata_audit.json').read_text());path=Path(ptr['cache']);cache=json.loads(path.read_text());C=index(cache['records']);assert set(C)==set(M)|set(R)
no={'direct_claim_dependencies','transitive_claim_dependencies'}
def merge(a,b,loc):
 if a==b:return copy.deepcopy(a)
 if isinstance(a,str)and isinstance(b,str):
  if b.startswith(a):return b
  if a.startswith(b):return a
 if isinstance(a,list)and isinstance(b,list):
  if b[:len(a)]==a:return copy.deepcopy(b)
  if a[:len(b)]==b:return copy.deepcopy(a)
 if isinstance(a,dict)and isinstance(b,dict):
  z=copy.deepcopy(a)
  for k,v in b.items():z[k]=merge(a[k],v,loc+'.'+k)if k in a else copy.deepcopy(v)
  return z
 raise AssertionError(('nonmonotonic metadata conflict, requires explicit independent review',loc))
changes=[]
for i in sorted(C):
 a={k:v for k,v in M.get(i,{}).items()if k not in no};b={k:v for k,v in R.get(i,{}).items()if k not in no};c={k:v for k,v in C[i].items()if k not in no}
 z=merge(a,b,i)
 # Preserve any existing reviewed field from local current cache only if exact
 # monotonic extension; never add a new observation to source records.
 assert merge(z,c,i)==z,(i,'unexplained current field')
 for k in sorted(z):
  if c.get(k)!=z[k]:changes.append({'id':i,'field':k,'from_current':'absent'if k not in c else 'prefix','parent_source':'main'if k in a and a[k]==z[k]else 'research or monotonic union'})
 for k in c:assert k in z
 d={k:v for k,v in C[i].items()if k in no};C[i].clear();C[i].update(z);C[i].update(d)
assert changes,'no correction needed'
# No graph change, just preserved previously reviewed ancillary fields.
prior=path.read_bytes();dump(path,cache);Path(ptr['digest']).write_text(hashlib.sha256(path.read_bytes()).hexdigest()+'  '+path.name+'\n')
report=Path(ptr['review']);oldreport=report.read_text();report.write_text(oldreport+'\n## Independent preservation correction\n\nIndependent peer review caught previously reviewed historical audit fields missing in the earlier research cache. Retain all exact currently reviewed parent source fields via monotonic prefix/dictionary union; no fresh source assertion. This supplement restores the following exact fields from their reviewed parent caches (not an application upgrade):\n\n'+''.join('- '+json.dumps(x,ensure_ascii=False,sort_keys=True)+'\n'for x in changes))
# Preserve metadata provenance with a distinct audit receipt in reconciliation folder.
r=Path(manifest['prior_research_canonical_receipt']).parent/'metadata-field-preservation-correction.json';assert not r.exists();dump(r,dict(main=main,research=research,prior_local_tree=before,prior_candidate_cache_sha256=hashlib.sha256(prior).hexdigest(),corrected_cache_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),fields_restored=changes,graph_unchanged=True,source_observation_fabricated=False))
g('add','--',str(path),ptr['digest'],str(report),str(r));assert not g('diff','--name-only').strip() and not g('ls-files','--others','--exclude-standard').strip()
after=g('write-tree').decode().strip();changespaths=g('diff','--name-only',before,after).decode().splitlines();assert set(changespaths)=={str(path),ptr['digest'],str(report),str(r)}
manifest['prior_unpublished_tree']=before;manifest['resolved_tree']=after;manifest['metadata_non_graph_preservation_correction']=changes;manifest['metadata_non_graph_correction_receipt']=str(r);manifest['metadata_non_graph_correction_paths']=changespaths
for side,ref in [('relative_main',main),('relative_research',research)]:manifest[side]={'shortstat':g('diff','--shortstat',ref,after).decode().strip(),'paths':g('diff','--name-status',ref,after).decode().splitlines()}
dump(args.output_manifest,manifest)
print('Corrected local-only tree',after,changes)
