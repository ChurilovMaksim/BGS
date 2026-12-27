#!/usr/bin/env python3
"""Read exact Git objects for the seven-claim scientific overlay, never the mutable checkout as evidence."""
from collections import Counter,defaultdict
import argparse,ast,hashlib,importlib.util,json,re,subprocess,sys
from pathlib import Path
sys.dont_write_bytecode=True
if not __debug__:raise RuntimeError('Assertions required')
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--repo',type=Path,required=True);p.add_argument('--target',default='91cafb0febe53eb0cfe1e5dc4b08c4ecce9aab3c',help='Exact scientific commit or its exact tree; no mutable worktree used');p.add_argument('--inputs',type=Path,required=True);p.add_argument('--receipt',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();h=lambda b:hashlib.sha256(b).hexdigest();g=lambda *x:subprocess.check_output(['git','-C',str(a.repo.resolve()),*x]);raw=lambda t,n:g('show',t+':'+n);read=lambda t,n:json.loads(raw(t,n));idx=lambda l:{q['id']:q for q in l};base='74381ba36121129df0f249ac555951a9ff0726d2';target=a.target;assert re.fullmatch(r'[0-9a-f]{40}',target);tree=lambda t:g('rev-parse',t+'^{tree}').decode().strip();assert tree(base)=='8f4bf1d6f044466ab678170e628d40a0bd079b8c' and tree(target)=='7cf67fd98cfc3b78d02366ebf4caf331cbf8e557' ;kind=g('cat-file','-t',target).decode().strip();assert kind=='tree' or (kind=='commit' and g('rev-parse',target+'^').decode().strip()==base)
D=a.inputs.resolve(); man='fixed-physical-1815-1821-unfrozen-inputs-v2.json';assert h((D/man).read_bytes())=='38e1ced718384bfc6aa906aab95060fcecef01bdd534dc26772e5451decd1b88';m=json.loads((D/man).read_text());mhash={**m['sha256'],**m['source_fragment_sha256']};assert len(mhash)==77 and all(Path(n).name==n and h((D/n).read_bytes())==z for n,z in mhash.items());assert h(a.receipt.read_bytes())=='ef09c52f61fb7572a5da2cac7fdb5da89d555d5007613d74dcb58bfa6cc531ba';rr=json.loads(a.receipt.read_text());R='record/claims.json';I='record/claim_verification_inventory.json';ep='record/claim_integration_epochs.json';T='manuscript/unified_sections/fixed_map_frontier.tex';M='mathematics/fixed-map/';E='evidence/research/neumann_fixed_physical_monitor_and_gibbs_20261227/';G='record/scientific_dependencies.json';V='record/manuscript_coverage.json';H='record/mathematics_topics.json';X='literature/external_dependencies.json';L='literature/metadata_audit.json';ids={f'BGS-TRACE-{k}' for k in range(1815,1822)};dep=lambda v:v if v.startswith('BGS-') else 'BGS-TRACE-'+v

def files(t):return {p.decode():v.decode().split()[2] for line in g('ls-tree','-rz',t).split(b'\0') if line for v,p in [line.split(b'\t',1)]}
bp,tp=files(base),files(target);assert not set(bp)-set(tp);new=set(tp)-set(bp);changed={n for n in bp if bp[n]!=tp[n]};assert (len(changed),len(new))==(24,74)
b,n=[idx(read(t,R)['claims']) for t in (base,target)];assert set(n)-set(b)==ids and len(b)==1732 and len(n)==1739 and all(n[i]==c for i,c in b.items());assert all(b[x]['state']==n[x]['state']=='open' for x in ('BGS-TRACE-005','BGS-BGS-001'))
rows=[read(t,I) for t in (base,target)];u,v=[idx(q['claims']) for q in rows];assert set(v)-set(u)==ids and all(v[k]==z for k,z in u.items()) and rows[-1]['source_blob_sha']==tp[R]
old,new_epoch=[read(t,ep) for t in (base,target)];assert {k:v for k,v in old.items() if k!='after_wave3'}=={k:v for k,v in new_epoch.items() if k!='after_wave3'};prev,cur=map(idx,(old['after_wave3'],new_epoch['after_wave3']));assert set(cur)-set(prev)==ids and all(cur[k]==q for k,q in prev.items())
oldloc,newloc=[read(t,V) for t in (base,target)];prev,cur=map(idx,(oldloc['claims'],newloc['claims']));assert set(cur)-set(prev)==ids and newloc['registry_sha256']==h(raw(target,R));locator_extensions=0
for k,oldr in prev.items():
 q=cur[k];delta={z for z in set(q)|set(oldr) if q.get(z)!=oldr.get(z)}
 if delta:assert delta=={'prose_locators'} and all(z in q['prose_locators'] for z in oldr['prose_locators']);locator_extensions+=1
oldsources={q['source'] for q in b.values()};over=oldsources&changed;assert over=={'mathematics/open_questions.md','formalization/README.md'}
for p in over:
 x,y=[raw(t,p) for t in (base,target)];first,rest=x.split(b'\n',1);assert y.startswith(first+b'\n') and y.endswith(rest)
attach={q for row in b.values() for f in ('evidence','verifiers','formalization') for q in row.get(f,[])};assert not {n for n in changed & attach if n.startswith(('mathematics/','evidence/research/','computations/verification/','formalization/Bgs/'))}
assert not {t for t in (oldsources|attach) if (t in bp)!=(t in tp)};safe=('manuscript/BGS_unified.pdf','manuscript/current_snapshot.json','ERRATA.md','literature/external_dependencies.json','literature/references.bib');assert all(bp[p]==tp[p] for p in safe)
proofs=set();audits=set();leans=set();verifiers=set();hists={};F=Path('formalization/Bgs');canon=lambda x:json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode();verifyrow=idx(new_epoch['after_wave3']);ids_in_docs=dict()
for row in m['claims']:
 i=dep(row['id']);z=n[i]; assert z['state']=='proved' and z['ledger_status']=='PROVED SCOPED ANALYTIC RESULT'; assert z['source']==M+row['proof'] and z['dependencies']==list(map(dep,row['dependencies'])) and z['external_dependencies']==row['external_dependencies'] and z['title']==row['title'] and z['boundary']==row['boundary'];assert h(canon(z)) in verifyrow[i]['disposition'];iv=v[i];assert iv['spof']=='unformalized_analytic_chain' and 'partial_lean_finite_steps_only' in iv['other_weaknesses'];assert all(iv[f]==z[f] for f in ('state','boundary','title','evidence','formalization','verifiers','ledger_status'));assert cur[i]['registered_boundary']==z['boundary'] and cur[i]['prose_locators'];assert z['manuscript']==[T]
 assert z['evidence']==[E+'README.md']+[E+q for q in row['evidence']] and z['formalization']==[str(F/(f+'.lean')) for f in row['lean']] and z['verifiers']==['computations/verification/'+v['dest'] for v in row['verifiers']];assert all(p in tp for k in ('evidence','formalization','verifiers','manuscript') for p in z[k]);items=[(row.get('source_file',row['proof']),row['proof'],None)]+[(r['file'],r['dest'],r['scope']) for r in row['companions']];
 for src,dest,scope in items:
  pp=M+dest;out=raw(target,pp).decode().splitlines(keepends=True);assert out[1]=='\n' and out[2].startswith('**Registry:** '+i+'.' if scope is None else '**Companion to '+i+'.** '+scope),(pp,out[:3]);assert (out[0]+''.join(out[3:])).rstrip()+'\n'==(D/src).read_text().rstrip()+'\n',pp;proofs.add(pp)
 for src in row['evidence']:assert raw(target,E+src)==(D/src).read_bytes();audits.add(src)
 for src in row['lean']:assert raw(target,str(F/(src+'.lean')))==(D/(src+'.lean')).read_bytes();leans.add(src)
 for vr in row['verifiers']:
  dest=vr['dest'];a1=ast.parse((D/vr['file']).read_bytes());a2=ast.parse(raw(target,'computations/verification/'+dest));doc=ast.get_docstring(a1);norm=lambda tree:[k for k in tree.body if not (isinstance(k,ast.If) and ast.unparse(k.test)=='not __debug__')];a1.body=norm(a1);a2.body=norm(a2);tt=ast.get_docstring(a2);
  if doc is None and tt=='Finite exact or numerical scoped verification, not the analytic theorem.':a2.body.pop(0)
  assert ast.dump(a1,include_attributes=False)==ast.dump(a2,include_attributes=False),dest;verifiers.add(dest)
 todo=list(z['dependencies']);seen=set()
 while todo:
  q=todo.pop()
  if q not in seen:seen.add(q);todo+=n[q]['dependencies']
 assert not any(n[t]['state']!='proved' for t in seen) and not seen&{'BGS-TRACE-639','BGS-TRACE-641','BGS-TRACE-658'};hists[i]=len(seen)
assert (len(proofs),len(audits),len(leans),len(verifiers))==(14,32,11,13);ol,ne=[read(t,H)['topics'] for t in (base,target)];assert set(ol)==set(ne) and all(ol[k]==ne[k] for k in ol if k!='fixed-map') and ne['fixed-map'][:len(ol['fixed-map'])]==ol['fixed-map'] and set(ne['fixed-map'])-set(ol['fixed-map'])==proofs
oldtex,newtex=[raw(t,T) for t in (base,target)];assert newtex.startswith(oldtex);ss=newtex[len(oldtex):];assert h(ss)==rr['candidate']['sha256'] and len(ss)==287860; agg='formalization/Bgs.lean';x,y=[raw(t,agg).decode() for t in (base,target)];assert y.startswith(x.rstrip()+'\n') and all('import Bgs.'+q+'\n' in y for q in leans)
o1,o2=[read(t,G) for t in (base,target)];edges=lambda g:{(x['from'],x['to'],x['type']) for x in g['edges']};ea,eb=edges(o1),edges(o2);delta=eb-ea;assert len(delta)==59 and ea<=eb and set(o2['nodes'])-set(o1['nodes'])==ids and all(x[0] in ids or x[1] in ids for x in delta) and o2['terminal_open_claims']==o1['terminal_open_claims']
active=idx(read(target,X)['dependencies']);po,pn=[read(t,L) for t in (base,target)];assert po['cache']==m['old_cache'] and bp[po['cache']]==tp[po['cache']];pold,pnew=[idx(read(t,p['cache'])['records']) for t,p in [(base,po),(target,pn)]];assert set(pold)==set(pnew)==set(active) and len(active)==128; assert raw(target,pn['digest']).decode().split()[0]==h(raw(target,pn['cache']));reverse=defaultdict(set)
for i,r in n.items():
 for j in r['dependencies']:reverse[j].add(i)
directadd={};transadd={};audittext=raw(target,pn['review']).decode()
for k,aold in pold.items():
 anew=pnew[k];direct={i for i,r in n.items() if k in r['external_dependencies']};seen=set(direct);todo=list(seen)
 while todo:
  for vtx in reverse[todo.pop()]-seen:todo.append(vtx);seen.add(vtx)
 tr=seen-direct;old_d=set(aold['direct_claim_dependencies']);old_t=set(aold['transitive_claim_dependencies']);assert set(anew['direct_claim_dependencies'])==direct and set(anew['transitive_claim_dependencies'])==tr and old_d<=direct and old_t<=tr;d1=direct-old_d;d2=tr-old_t;assert d1|d2<=ids;fields={q for q in set(aold)|set(anew) if aold.get(q)!=anew.get(q)};assert fields<={'direct_claim_dependencies','transitive_claim_dependencies','application_review'};assert ('application_review' in fields)==bool(d1);assert not d1 or anew['application_review'].startswith(aold['application_review'])
 if d1:directadd[k]=sorted(d1)
 if d2:transadd[k]=sorted(d2)
 if d1 or d2:assert f'- {k}: direct additions {", ".join(sorted(d1)) or "none"}; transitive additions {", ".join(sorted(d2)) or "none"}; no removals.' in audittext
assert len(set(directadd)|set(transadd))==39 and set(directadd)==set(m['direct_application_reviews'])=={'EXT-POPESCU-2023'}
out={'status':'PASS','base':base,'base_tree':tree(base),'target':target,'target_tree':tree(target),'prior_tracked_paths_preserved':len(bp),'new_paths':len(new),'changed_prior_paths':len(changed),'prior_claim_and_inventory_rows_unchanged':len(b),'new_scoped_claims':7,'total_claims':len(n),'prior_open_targets_preserved':['BGS-TRACE-005','BGS-BGS-001'],'prior_cross_locators_append_only':locator_extensions,'frozen_checkpoint_payloads_checked':len(mhash), 'complete_proofs_and_companions':len(proofs),'exact_analytic_review_files':len(audits),'canonical_verifier_asts_checked':len(verifiers),'exact_narrow_Lean_module_sources':len(leans),'new_scientific_edges':len(delta),'all_dependencies_of_new_claims_proved_in_base_or_overlay_scope':hists,'external_identity_contracts_unchanged':len(active),'external_graph_attachment_deltas':39,'direct_external_additions':directadd,'rendered_author_text_suffix_sha256':h(ss),'rendered_author_text_suffix_bytes':len(ss),'states':dict(Counter(z['state'] for z in n.values())),'limit':'Only relative to history on #558, not reconciliation with current main. Source, exact preservation, attachment closure, and rendering are not independent re-proofs of the analytic claims.'};a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
