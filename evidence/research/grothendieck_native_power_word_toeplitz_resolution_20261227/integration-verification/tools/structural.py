#!/usr/bin/env python3
"""Independent raw-tree preservation, input projection, registry and bibliography assertions."""
from pathlib import Path
from collections import Counter,defaultdict
import argparse,ast,hashlib,importlib.util,json,re,subprocess,sys
from presentation import repair
if not __debug__:raise RuntimeError('Assertions required')
sys.dont_write_bytecode=True
p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);p.add_argument('--inputs',type=Path,required=True);p.add_argument('--historical',type=Path,required=True);p.add_argument('--wrapper',type=Path,required=True);p.add_argument('--target',required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args()
g=lambda *x:subprocess.check_output(['git','-C',str(a.repo.resolve()),*x]);raw=lambda t,n:g('show',t+':'+n);get=lambda t,n:json.loads(raw(t,n));idx=lambda r:{x['id']:x for x in r};h=lambda b:hashlib.sha256(b).hexdigest();canon=lambda x:json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode();E='evidence/research/grothendieck_native_power_word_toeplitz_resolution_20261227/';M='mathematics/fixed-map/';T='manuscript/unified_sections/fixed_map_frontier.tex';R='record/claims.json';I='record/claim_verification_inventory.json';G='record/scientific_dependencies.json';V='record/manuscript_coverage.json';A='record/claim_integration_epochs.json';Q='record/mathematics_topics.json';L='literature/metadata_audit.json';X='literature/external_dependencies.json';dr='EXT-DR-2009';ids={'BGS-TRACE-'+str(n) for n in range(1855,1860)};dep=lambda n:'BGS-TRACE-'+str(n)
mf=a.inputs/'frozen-1855-1859.json';m=json.loads(mf.read_bytes());target=a.target;t=g('rev-parse',target+'^{tree}').decode().strip();bt=m['base_tree'];assert re.fullmatch(r'[0-9a-f]{40}',target) and g('rev-parse',m['base_commit']+'^{tree}').decode().strip()==bt and raw(t,E+mf.name)==mf.read_bytes() and m['base_count']==1772 and m['previous_last']=='BGS-TRACE-1854'
def paths(t):return {p.decode():v.decode().split()[2] for l in g('ls-tree','-rz',t).split(b'\0') if l for v,p in [l.split(b'\t',1)]}
bp,np=paths(bt),paths(t);assert bp.keys()<=np.keys();changed={n for n in bp if bp[n]!=np[n]};added=np.keys()-bp.keys()
assert all(not n.startswith((M,'evidence/research/','evidence/source_metadata/','formalization/Bgs/','computations/verification/','.github/')) for n in changed)
assert not ({'ERRATA.md','manuscript/BGS_unified.pdf','manuscript/current_snapshot.json','literature/references.bib','manuscript/unified_bibliography.tex','literature/bibliography.md'}&changed)
assert R in changed and X in changed
for k in ('BGS-TRACE-005','BGS-BGS-001'):assert next(z for z in get(t,R)['claims'] if z['id']==k)['state']=='open'
def preserve(old,new):assert set(new)-set(old)==ids and all(new[k]==z for k,z in old.items())
prior,ni=(idx(get(v,R)['claims']) for v in (bt,t));assert len(prior)==1772 and len(ni)==1777;preserve(prior,ni)
oi,niv=(get(v,I) for v in (bt,t));oldi,newi=map(idx,(oi['claims'],niv['claims']));preserve(oldi,newi);assert niv['source_blob_sha']==np[R]
oe,ne=(get(v,A) for v in (bt,t));assert {k:v for k,v in oe.items() if k!='after_wave3'}=={k:v for k,v in ne.items() if k!='after_wave3'};ox,nx=map(idx,(oe['after_wave3'],ne['after_wave3']));preserve(ox,nx)
oldm,newm=(get(v,V) for v in (bt,t));oldm=idx(oldm['claims']);assert newm['registry_sha256']==h(raw(t,R));newm=idx(newm['claims']);assert newm.keys()-oldm.keys()==ids
for k,x in oldm.items():
 y=newm[k];changedfields={f for f in set(x)|set(y) if x.get(f)!=y.get(f)};assert changedfields<= {'prose_locators'} and all(q in y['prose_locators'] for q in x['prose_locators'])
all_old_sources={r['source'] for r in prior.values()};assert all_old_sources&changed<={'mathematics/open_questions.md','formalization/README.md'};assert all((n in bp)==(n in np) for n in all_old_sources)
for n in all_old_sources&changed:
 old=raw(bt,n);new=raw(t,n);first,rest=old.split(b'\n',1);assert new.startswith(first+b'\n') and new.endswith(rest)
submission=get(t,E+'exact-submissions.json');assert submission.keys()==m['sha256'].keys();assert all((a.inputs/n).read_bytes()==z['original_utf8'].encode() and z['sha256']==m['sha256'][n]==h((a.inputs/n).read_bytes()) for n,z in submission.items())
hist=[('neumann_integrate_native_followup_1778_1781_a359_base.py','0119fa0feaadf68138363bb0b2c838cb37cef21fa9ee76cbc310a9be1d9a91c3'),('neumann_integrate_fixed_physical_1815_1821.py','1b5f3e841c1d33adc3fbb58f2a55fe0bd8ffcc7f65990f0d67ca660e48668751')];mods=[]
for j,(n,z) in enumerate(hist):
 f=a.historical/n;assert h(f.read_bytes())==z;sp=importlib.util.spec_from_file_location('checked'+str(j),f);mo=importlib.util.module_from_spec(sp);sp.loader.exec_module(mo);mods.append(mo)
assert h(a.wrapper.read_bytes())=='e7f8cadb22aa7fd80e54044d473b72f5a9a3ebfc43f59d8dd6bb04c62e2983b1';mp=re.compile(r'\\\[(.*?)\\\]|\\\((.*?)\\\)|\$\$(.*?)\$\$|\$([^$\n]+?)\$',re.S);norm=lambda x:re.sub(r'\s+','',x);parts=[];notes=[];proofs=set();lean=set();ver=set();ev=set()
for r in m['claims']:
 k=dep(r['id']);z=ni[k];assert [z[x] for x in ('title','source','dependencies','external_dependencies','boundary','state')]==[r['title'],M+r['proof'],list(map(dep,r['dependencies'])),r['external_dependencies'],r['boundary'],'proved'];assert z['ledger_status']=='PROVED SCOPED ANALYTIC RESULT';assert z['verifiers']==['computations/verification/'+v['dest'] for v in r['verifiers']] and z['formalization']==['formalization/Bgs/'+n+'.lean' for n in r['lean']] and z['evidence']==[E+'README.md']+[E+n for n in r['evidence']] and z['manuscript']==[T];assert h(canon(z)) in nx[k]['disposition'] and newm[k]['registered_boundary']==z['boundary'] and newm[k]['prose_locators'];assert newi[k]['spof']=='unformalized_analytic_chain' and 'partial_lean_finite_steps_only' in newi[k]['other_weaknesses'];assert all(newi[k][f]==z[f] for f in ('id','title','state','ledger_status','boundary','evidence','verifiers','formalization'))
 for key,src,dst,scope in [(r['id'],r['source_file'],r['proof'],None)]+[(r['id']+'-companion-'+Path(c['dest']).stem,c['file'],c['dest'],c['scope']) for c in r['companions']]:
  b=submission[src]['original_utf8'];note=raw(t,M+dst).decode();assert note==mods[0].header(b,r['id'],scope);fresh=mods[1].render_latex(mods[0],note,key,str(a.wrapper.resolve()));latex=repair(fresh,key);forms=[next(q for q in a.groups() if q is not None) for a in mp.finditer(b)];assert all(norm(q) in norm(latex) for q in forms);parts.append(latex);proofs.add(M+dst);notes.append({'key':key,'source':src,'source_sha256':h(b.encode()),'raw_render_sha256':h(fresh.encode()),'production_sha256':h(latex.encode()),'formula_bodies':len(forms),'local_font_only':fresh!=latex})
 for n in r['evidence']:
  orig=submission[n]['original_utf8'];out=raw(t,E+n).decode();assert out==(re.sub(r' {2}(?=\n)',lambda _:chr(92),orig) if n.endswith('.md') else orig);ev.add(n)
 for n in r['lean']:assert raw(t,'formalization/Bgs/'+n+'.lean')==submission[n+'.lean']['original_utf8'].encode();lean.add(n)
 for q in r['verifiers']:
  n=q['file'];dest=q['dest'];x=ast.parse(submission[n]['original_utf8']);y=ast.parse(raw(t,'computations/verification/'+dest))
  for tree in (x,y):tree.body=[j for j in tree.body if not (isinstance(j,ast.If) and ast.unparse(j.test)=='not __debug__')]
  assert ast.dump(x,include_attributes=False)==ast.dump(y,include_attributes=False);ver.add(dest)
 seen=set();todo=list(z['dependencies'])
 while todo:
  w=todo.pop()
  if w not in seen:seen.add(w);todo+=ni[w]['dependencies']
 assert k not in seen and all(ni[w]['state']=='proved' for w in seen) and not seen&{'BGS-TRACE-639','BGS-TRACE-641','BGS-TRACE-658'}
assert sum(z['formula_bodies'] for z in notes)==928 and [z['formula_bodies'] for z in notes]==[149,187,72,148,181,191] and len(lean)==len(ver)==len(proofs)==6
assert [z['key'] for z in notes if z['local_font_only']]==['1856','1856-companion-hard-monitor-true-defect-registers'];suffix=''.join(parts).encode();assert raw(t,T)==raw(bt,T)+suffix
ot,nt=(get(v,Q)['topics'] for v in (bt,t));assert all(ot[k]==nt[k] for k in ot if k!='fixed-map') and nt['fixed-map'][:len(ot['fixed-map'])]==ot['fixed-map'] and set(nt['fixed-map'])-set(ot['fixed-map'])==proofs
assert raw(t,'formalization/Bgs.lean').startswith(raw(bt,'formalization/Bgs.lean').rstrip()+b'\n') and all(('import Bgs.'+q+'\n').encode() in raw(t,'formalization/Bgs.lean') for q in lean)
og,ng=(get(v,G) for v in (bt,t));edges=lambda s:{(q['from'],q['to'],q['type']) for q in s['edges']};ea,eb=map(edges,(og,ng));assert ea<eb and set(ng['nodes'])-set(og['nodes'])==ids and og['terminal_open_claims']==ng['terminal_open_claims'] and all(i in ids or j in ids for i,j,_ in eb-ea)
ob,nb=(get(v,X) for v in (bt,t));oldx,newx=(idx(c['dependencies']) for c in (ob,nb));assert oldx.keys()==newx.keys() and len(newx)==m['base_external'] and {k for k in newx if oldx[k]!=newx[k]}=={dr}
x,y=oldx[dr],newx[dr];assert all(x[f]==y[f] for f in ('id','authors','title','identifier','pinned_version','metadata_audit'));assert y['locator'].startswith(x['locator']) and 'Theorem 2.1' in y['locator'] and y['mapping'].startswith(x['mapping']) and y['project_sources'][:len(x['project_sources'])]==x['project_sources'];assert {q['claim'] for q in y['additional_uses']}=={dep(1856),dep(1859)} and all(q['source']==ni[q['claim']]['source'] and 'p.7' in q['locator'] for q in y['additional_uses'])
p0,p1=(get(v,L) for v in (bt,t));assert p0['cache']==m['old_cache'] and bp[p0['cache']]==np[p0['cache']] and raw(t,p1['digest']).decode().split()[0]==h(raw(t,p1['cache']));before,after=(idx(get(v,z['cache'])['records']) for v,z in ((bt,p0),(t,p1)));assert before.keys()==after.keys()==oldx.keys();rev=defaultdict(set)
for k,z in ni.items():
 for d in z['dependencies']:rev[d].add(k)
changes={};directcount=0
for k,old in before.items():
 new=after[k];d={j for j,r in ni.items() if k in r.get('external_dependencies',[])};old_direct=set(old['direct_claim_dependencies']);assert set(new['direct_claim_dependencies'])==d and old_direct<=d and d-old_direct==({dep(1856),dep(1859)} if k==dr else set())
 if k!=dr:assert {f for f in set(old)|set(new) if old.get(f)!=new.get(f)}<={'transitive_claim_dependencies'}
 else:
  assert old['source_observations']==new['source_observations'] and new['additional_matrix_application_review']['primary_comparison_sha256']==m['sha256']['operator_factorization_prior_and_finite_fixedpoint.md'] and all(new['accepted_registry_fields'].get(f)==newx[k].get(f) for f in ('authors','title','identifier','pinned_version','dependency_role','locator','mapping','additional_uses','project_sources'))
 seen=set(d);todo=list(seen)
 while todo:
  for j in rev[todo.pop()]-seen:todo.append(j);seen.add(j)
 tr=seen-d;oldtr=set(old['transitive_claim_dependencies']);assert tr==set(new['transitive_claim_dependencies']) and oldtr<=tr and tr-oldtr<=ids
 if tr!=oldtr or d!=old_direct:changes[k]={'direct':sorted(d-old_direct),'transitive':sorted(tr-oldtr)};directcount+=len(d-old_direct)
assert directcount==2 and changes[dr]=={'direct':[dep(1856),dep(1859)],'transitive':[dep(1857),dep(1858)]}
rep={'status':'PASS','baseline_tree':bt,'checked_tree':t,'prior_paths':len(bp),'new_paths':len(added),'changed_prior_paths':len(changed),'prior_fixed_map_proof_paths':sum(n.startswith(M) for n in bp),'prior_claim_and_inventory_rows':len(prior),'all_claims':len(ni),'state_counts':dict(Counter(z['state'] for z in ni.values())),'new_ids':sorted(ids),'source_assets_with_sha256':len(submission),'scoped_evidence_files':len(ev),'canonical_verifier_asts':len(ver),'Lean_sources':len(lean),'graph_edges_before':len(ea),'graph_edges_after':len(eb),'prior_external_identities':len(oldx),'new_external_identities':0,'new_direct_matrix_source_uses':directcount,'changed_attachment_identities':len(changes),'metadata_graph_additions':changes,'complete_scientific_sections':len(proofs),'rendered_suffix_sha256':h(suffix),'formula_bodies':sum(z['formula_bodies'] for z in notes),'projection_only_display_scopes':2,'notes':notes}
a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(rep,indent=2)+'\n');print({k:v for k,v in rep.items() if k not in ('notes','metadata_graph_additions')})
