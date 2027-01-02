#!/usr/bin/env python3
"""Independent read-only evidence audit. Pass path to pinned git repository; use previously fetched immutable ZIPs/extracted turn directories in cwd. No upstream scripts executed. Fails identically under -OO."""
from pathlib import Path, PurePosixPath
from hashlib import sha256
import ast, collections as C, json, os, re, subprocess as S, sys, tempfile, zipfile

def require(c, label):
 if not c: raise RuntimeError(label)

def sha(b):return sha256(b).hexdigest()
def readj(path):return json.loads(Path(path).read_bytes())
def blob(rev):return S.check_output(['git','-C',str(repo),'show',rev])
def tree(rev):return S.check_output(['git','-C',str(repo),'ls-tree','-r','--name-only','-z',rev]).decode().split('\0')[:-1]

def secure_zip_completeness(z):
 names=z.namelist(); require(len(set(names))==len(names),'duplicate ZIP names'); require(all(not p.startswith('/') and '..' not in PurePosixPath(p).parts and not p.endswith('/') for p in names),'bad entry'); require(z.testzip() is None,'damaged ZIP CRC'); hashed={}
 for line in z.read('SHA256SUMS').decode().splitlines():
  digest,name=line.split('  ',1); require(name not in hashed,'duplicate sha record'); require(sha(z.read(name))==digest,name);hashed[name]=digest
 require(set(names)-set(hashed)=={'SHA256SUMS'},'incomplete/extra SHA256SUMS entries');return hashed
repo=Path(sys.argv[1] if len(sys.argv)>1 else '/tmp/bgs-jan2')
main='fd8671b0ac0ce5bf057b6aa3c887b1f2d1163c5e';h='3720f6c5f8ad6e00b72905ecd887189618a182ed';prefix='record/checkpoints/hilbert-20270102';report={};mt=set(tree(main));ht=tree(h+':'+prefix);report['main_files']=len(mt)
parts=[Path('1243/jan2-provisional-80.zip.part-0'+str(i)).read_bytes() for i in [0,1]];report['part_sha256']=[sha(x) for x in parts];require(report['part_sha256']==['3120bea7faa1c79fae61ffa504392c921ef03a0810162862da43afe422ee4ca6','7274f5ec7e31e288808e5e9105613acf122af66775b55cf3325e85c180af8997'],'part mismatch');require(all(len(p)==6632090 for p in parts),'part length');report['zip_sha256']=sha(b''.join(parts));require(report['zip_sha256']=='1be0414761d52fc0c604cc7ef0c2580506a831283d7c102b0deac42a2a785441','complete zip sha');require(Path('stable-80.zip').read_bytes()==b''.join(parts),'reassembly bytes');
z=zipfile.ZipFile('stable-80.zip');u=zipfile.ZipFile('1241/jan2-id-free-admission-84.zip');report['queue_zip_sha256']=sha(Path(u.filename).read_bytes());hs=secure_zip_completeness(z);hu=secure_zip_completeness(u);report['zip_files']=[len(hs)+1,len(hu)+1];assets80=z.namelist();m=json.loads(z.read('EDITION_MANIFEST.json'));q=json.loads(u.read('QUEUE.json'));rr=json.loads(z.read('RENDER_RECEIPT.json'));require(q['base_main']==main==m['base_main'],'main'); require(q['raw_edition_manifest']==hs['EDITION_MANIFEST.json'],'frozen manifest sha');require(m['article_sha256']==hs['full_article.md']==rr['md_sha256'] and rr['pdf_sha256']==hs['full_article.pdf'],'article hash');require(rr['tex_sha256']==hs['full_article.tex'],'tex hash'); report['edition_manifest']=hs['EDITION_MANIFEST.json'];report['article_pdf_sha256']=hs['full_article.pdf'];
for n in ['EDITION_MANIFEST.json','RENDER_RECEIPT.json','full_article.md']: require(z.read(n)==Path('1241/chapter-staging-80',n).read_bytes(),n)
for n in ('BLOCKERS.md','EXTERNAL_PRIORS.json','MAIN_PRIORS.json','QUEUE.json','QUEUE.md','admission.dot'): require(u.read(n)==Path('1241/admission-queue-80plus',n).read_bytes(),n)
art=z.read('full_article.md');M=m['records'];Q=q['records'];require(len(M)==80 and len(Q)==84 and q['post_snapshot_records']==4,'counts');require([r['key'] for r in M]==[r['key'] for r in Q[:80]],'snapshot crosswalk');require([r['ordinal'] for r in Q]==list(range(1,85)),'ordinals'); require(len({r['key'] for r in Q})==84,'duplicate record');
for r in M:
 for f in [r['proof'],r['independent_review'],*r['ancillary']]:require(hs[f['path']]==f['sha256'] and z.getinfo(f['path']).file_size==f['bytes'],f['path']);
 require(art.count(z.read(r['proof']['path']))==1,'full original not embedded once: '+r['key'])
lean={x for x in assets80 if x.endswith('.lean')};require(len(lean)==64==len(m['compiled_kernels']),'lean length');
for k in m['compiled_kernels']: require(hs[k['path']]==k['sha256'],k['path']);require(any(Path(s).stem==Path(k['path']).stem for s in lean),k['path']);
with tempfile.NamedTemporaryFile(suffix='.pdf') as f:
 f.write(z.read('full_article.pdf'));f.flush(); pi=S.check_output(['pdfinfo',f.name],text=True);pages=int(re.search(r'^Pages:\s*(\d+)',pi,re.M)[1]);require(pages==234==rr['pages']==len(rr['page_checks']),'PDF pages');report['pdf_pages']=pages
cs={};refs=[]; repeated=C.Counter();peers=set();priors=set();other=[];explicit=0
for e,r in enumerate(Q):
 for a in [r['proof'],r['peer'],*r['assets']]:
  p=a['path'];data=(z.read(p) if e<80 else u.read('supplemental-raw/'+p.removeprefix('assets/')));require(len(data)==a['bytes'] and sha(data)==a['sha256'],p);dest=a['candidate'];require(dest not in cs or cs[dest]==a['sha256'],'destination hash conflict: '+dest);cs[dest]=a['sha256'];refs.append((dest,r['key']));repeated[dest]+=1
 peers.add(r['peer']['sha256']);priors.update(r['named_main_files']);other.extend((r['key'],s) for s in r['named_other_sources']);explicit+=len(r['proposed_after']);
require(len(cs)==611,'target count');collisions=sorted(set(cs)&mt);require(priors<=mt,'missing named main path');L=q['proposed_editorial_layers'];lp={k:i for i,row in enumerate(L) for k in row};require(set(lp)=={r['key'] for r in Q} and sum(len(row) for row in L)==len(lp),'invalid layers');require(all(lp[d]<lp[r['key']] for r in Q for d in r['proposed_after']),'invalid layer ordering');actualdot=re.findall(r'"([^"\n]+)"\s*->\s*"([^"\n]+)"',u.read('admission.dot').decode());require(set(actualdot)=={(d,r['key']) for r in Q for d in r['proposed_after']},'DOT mismatch');report.update({'editions':len(M),'kernel_sources_and_logs':len(lean),'queue_entries':len(Q),'unique_peer_receipts':len(peers),'target_references':len(refs),'unique_target_paths':len(cs),'path_collisions_with_actual_main':collisions,'receipt_uris_not_current_main':len(cs)-len(collisions),'editorial_layer_sizes':[len(p) for p in L],'editorial_edges':explicit,'named_other_source_crossreferences':len(other),'same_later_layer_named_refs':[(s,t) for s,t in other if lp[t]>=lp[s]],'named_main_paths':len(priors)});
mr={r['id']:r for r in json.loads(blob(main+':record/claims.json'))['claims']}; mp=json.loads(u.read('MAIN_PRIORS.json'));er={r['id']:r for r in json.loads(blob(main+':literature/external_dependencies.json'))['dependencies']}; ep=json.loads(u.read('EXTERNAL_PRIORS.json'));require(all(mr[i]==v for i,v in mp.items()),'stale named main records');require(all(er[i]==v for i,v in ep.items()),'stale external contracts');report.update({'main_claim_rows':len(mr),'last_main_trace':max(int(k.split('-')[-1]) for k in mr if k.startswith('BGS-TRACE-')),'exact_main_claim_records_compared':len(mp),'exact_external_contracts_compared':len(ep)});
# Syntax-level files/cases only; does not by itself adjudicate any computed fact.
for key,v in [('chapter',z),('queue_zip',u)]:
 stats=C.Counter();samples=[]
 for n in v.namelist():
  if not n.endswith('.py'):continue
  nodes=list(ast.walk(ast.parse(v.read(n))));a=sum(isinstance(e,ast.Assert) for e in nodes);r=sum(isinstance(e,ast.Raise) for e in nodes);stats['python_files']+=1;stats['explicit_asserts']+=a;stats['files_with_asserts']+=int(a>0);stats['files_with_asserts_without_explicit_raise']+=int(a>0 and r==0)
 report[key+'_ast']=dict(stats)
print(json.dumps(report,indent=2,ensure_ascii=False,sort_keys=True));
