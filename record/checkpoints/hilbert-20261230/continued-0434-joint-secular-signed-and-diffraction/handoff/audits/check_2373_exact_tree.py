"""Portable exact fourth-packet, independent of the assembly implementation.
Usage: python check_2373_exact_tree.py --repository PATH --pdf PATH --logs PATH --selection JSON --head SHA
"""
import sys
if sys.flags.optimize:raise SystemExit('REFUSED: assertions disabled')
from pathlib import Path
import argparse,subprocess,re,json,hashlib,collections,functools
p=argparse.ArgumentParser(description=__doc__)
for x in ('repository','pdf','logs','selection'):p.add_argument('--'+x,type=Path,required=True)
p.add_argument('--head',required=True);a=p.parse_args()
H=lambda b:hashlib.sha256(b).hexdigest();g=lambda *args:subprocess.check_output(['git',*args],cwd=a.repository)
h=a.head;base='970c8dfed97b98ce6534dcf0dc256d28f0231bca'
assert g('rev-parse',h).decode().strip()==h
g('merge-base','--is-ancestor',base,h);g('diff','--check',base,h)
@functools.cache
def read(n,rev=h):return g('show',rev+':'+n)
def J(n,rev=h):return json.loads(read(n,rev))
E='evidence/research/hilbert_general_frontier_2366_2373_20261230/'
C='manuscript/unified_sections/hilbert_general_frontier_2366_2373.tex'
R=J('record/claims.json')['claims'];R0=J('record/claims.json',base)['claims']
ext=J('literature/external_dependencies.json')['dependencies']
assert len(R)==2310 and len(R0)==2302 and R[:len(R0)]==R0 and len(ext)==179
ext0=J('literature/external_dependencies.json',base)['dependencies']; assert [v['id'] for v in ext]==[v['id'] for v in ext0]
for k in ('BGS-BGS-001','BGS-TRACE-005'):assert next(v for v in R if v['id']==k)['state']=='open'
sel=json.loads(a.selection.read_bytes());M=J(E+'MANIFEST.json');assert M['base']==base and M['chapter_sha256']==H(read(C))
pdf=J(E+'strict-pdf.json');rr=J(E+'independent_integration_replay.json')['rows']
assert len(rr)==88 and len(sel)==8 and len(M['assets'])==8
by=collections.defaultdict(list);counts=collections.Counter()
for r in rr:by[r['source']].append(r)
parts=[r'\begingroup\sloppy\setlength{\emergencystretch}{5em}'];imps=read('formalization/Bgs.lean').decode().splitlines();allmd=[]
for r in R[-8:]:
 cid=r['id'];n=cid[-4:];d=M['assets'][cid];hasset={k:H(read(k)) for k in d};assert hasset==d
 rawset=set(sel[n].values()); treeSha=set(d.values());assert rawset.issubset(treeSha),(cid,rawset-treeSha)
 proof,=r['proof_dependencies'];assert r['state']=='proved' and r['manuscript']==[C];assert proof in d and r['source'] in d
 reviews=[k for k in d if '/audits/' in k and k.endswith('.md')]
 assert any(d[proof] in read(k).decode() for k in reviews); allmd.extend(reviews)
 if n=='2370':
  assert len(reviews)==2 and len({d[k] for k in reviews})==2
 for e in r['external_dependencies']:assert any(x['id']==e for x in ext)
 for k in r['verifiers']:
  zz=by[Path(k).name];assert len(zz)==4 and all(z['sha256']==d[k] for z in zz)
  assert {(z['kind'],z['flag'],tuple(z['extra_environment'].items()),z['exit']) for z in zz}=={('normal','',(),0),('guard','-O',(),1),('guard','-OO',(),1),('guard','',(('PYTHONOPTIMIZE','1'),),1)}
  assert all((not z['stdout'] and z['stderr'].strip()) if z['kind']=='guard' else z['stdout'].strip() for z in zz)
 for k in r['formalization']:
  assert 'import Bgs.'+Path(k).stem in imps
  zz=by[Path(k).name];assert len(zz)==2 and all(z['sha256']==d[k] and z['exit']==0 and 'sorryAx' not in z['stdout'] for z in zz)
  z=next(z for z in zz if z['kind'].startswith('axiom'));assert len(z['declarations'])>0
  for dec in z['declarations']:assert "'"+dec+"'" in z['stdout']
  counts['lean_lemmas']+=len(z['declarations'])
 tx=read(E+'original_tex/'+n+'.tex').decode()
 for lab in re.findall(r'\\label\{([^}]+)\}',tx):
  tx=tx.replace('{'+lab+'}','{hilbert30:'+n+':'+lab+'}')
 if n=='2373':tx,num=re.subn(r'(\\tag\{1\})\s*(\\end\{split\})',r'\2 \1',tx);assert num==1
 parts.extend([r'\noindent\textbf{'+cid+r'.} \BgsSource{'+proof+r'}{Proof source.}\par',tx.rstrip()])
 counts['asset_bindings']+=len(d);counts['raw_selected']+=len(sel[n]);counts['complete_sections']+=1
parts.append(r'\endgroup');ch=re.sub(r'(\\\))(?=[A-Za-z])',r'\1 ','\n'.join(parts)+'\n').encode()
assert ch==read(C),'entire chapter differs'
gates=J(E+'structural-gates.json')['gates'];assert len(gates)==21
for gate in gates:
 f=a.logs/(gate['name']+'.log');assert H(f.read_bytes())==gate['output_sha256'] and gate['exit']==0
assert pdf['sources_unchanged'] and not pdf['forbidden_warnings'] and pdf['status']=='PASS'
for path,sh in pdf['source_sha256'].items():assert H(read(path if path.startswith('manuscript/') else 'manuscript/'+path))==sh
for q in pdf['passes']:assert q['returncode']==0 and H((a.pdf/q['log']).read_bytes())==q['sha256']
assert len(pdf['passes'])==3 and len(pdf['source_sha256'])==169 and pdf['page_count']==5636 and pdf['pdf_bytes']==33745697
assert H((a.pdf/'BGS_unified.pdf').read_bytes())==pdf['pdf_sha256']=='fbe232df8938abd2d969944465cf1bf9d2f6c35881cb5fd8e2a20e3bcd300d85'
issues=[]
for line in g('diff','--name-only',base,h).decode().splitlines():
 if line.endswith(('.md','.tex')) and re.search(r'\\n(?=[^a-z]|$)',read(line).decode()):issues.append(line)
print(json.dumps(dict(status='FORMAT_REPAIR_REQUIRED' if issues else 'EXACT_LOCAL_PASS',head=h,tree=g('rev-parse',h+'^{tree}').decode().strip(),scientific_review_files=len(allmd),replay_bindings=len(rr),gate_log_hashes=len(gates),strict_sources=169,strict_pages=5636,pdf=pdf['pdf_sha256'],format_issues=issues,scope='independent repository evidence and scientific-review bindings, not hosted CI or branch approval',**counts),indent=2,sort_keys=True))
if issues:raise SystemExit(2)
