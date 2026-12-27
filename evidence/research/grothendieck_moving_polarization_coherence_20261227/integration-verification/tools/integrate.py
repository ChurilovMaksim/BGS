#!/usr/bin/env python3
"""Integrate four exact native coherence and moving-basis claims on the frozen TRACE1848 evidence base; no publication."""
from collections import defaultdict
from render_repairs import repair
from pathlib import Path
import argparse,ast,hashlib,importlib.util,json,os,re,subprocess,sys
sys.dont_write_bytecode=True
if not __debug__:raise RuntimeError('Assertions required')
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--repo',type=Path,required=True);p.add_argument('--inputs',type=Path,required=True);p.add_argument('--historical',type=Path,required=True);p.add_argument('--wrapper',type=Path,required=True);p.add_argument('--apply',action='store_true');a=p.parse_args();R=a.repo.resolve();D=a.inputs.resolve();hist=a.historical.resolve();wrapper=a.wrapper.resolve();H=lambda b:hashlib.sha256(b).hexdigest();g=lambda *x:subprocess.check_output(['git','-C',str(R),*x]); rd=lambda n:json.loads((R/n).read_text());js=lambda x:json.dumps(x,ensure_ascii=False,indent=2)+'\n';dep=lambda n:n if n.startswith('BGS-') else 'BGS-TRACE-'+n;M='mathematics/fixed-map/';E='evidence/research/grothendieck_moving_polarization_coherence_20261227/';T='manuscript/unified_sections/fixed_map_frontier.tex'; date='2026-12-27';raw=(D.parent/'frozen-1849-1852.json').read_bytes();assert H(raw)=='0bb957a16ec247a019800901c911d87a46b04c37f22be10c3ecb74fcea8a26c1';v=json.loads(raw);base=v['base_commit'];bt=v['base_tree'];assert v['freeze_approved'] is True and base=='d34e4994d99ac915bab655e8a7dc40a26e7b30a8' and bt=='d8be770472b513707c69e64c489fb713a8e8cd56';assert H((D.parent/'render_repairs.py').read_bytes())==v['sha256']['exact-render-only-repairs.py'];assert g('rev-parse','HEAD').decode().strip()==base and g('rev-parse','HEAD^{tree}').decode().strip()==bt and not g('status','--porcelain');assert R.name=='repo' and R.parent==D.parent and R.parent.name=='packet-1849-1852';assert H(wrapper.read_bytes())=='e7f8cadb22aa7fd80e54044d473b72f5a9a3ebfc43f59d8dd6bb04c62e2983b1';assert subprocess.check_output([str(wrapper),'--version']).decode().splitlines()[0]=='pandoc 3.12.1';
def mod(f,n,d):
 p=hist/f;assert H(p.read_bytes())==d;sp=importlib.util.spec_from_file_location(n,p);x=importlib.util.module_from_spec(sp);sp.loader.exec_module(x);return x
old=mod('neumann_integrate_native_followup_1778_1781_a359_base.py','a_old','0119fa0feaadf68138363bb0b2c838cb37cef21fa9ee76cbc310a9be1d9a91c3');fmt=mod('neumann_integrate_fixed_physical_1815_1821.py','a_fmt','1b5f3e841c1d33adc3fbb58f2a55fe0bd8ffcc7f65990f0d67ca660e48668751');spec=v['claims'];ids={dep(x['id']) for x in spec};assert ids=={f'BGS-TRACE-{k}' for k in range(1849,1853)};assert len(v['sha256'])==23 and all(Path(n).name==n and H((D/n).read_bytes())==z for n,z in v['sha256'].items());assert not any(r['external_dependencies'] for r in spec);writes={}
def edit(p,s):assert p not in writes;writes[p]=s if isinstance(s,bytes) else s.encode()
def add(p,s):assert not (R/p).exists(),p;edit(p,s)
def ex(n):assert n in v['sha256'];return (D/n).read_bytes()
registry=rd('record/claims.json');prior={r['id']:r for r in registry['claims']};assert len(prior)==len(registry['claims'])==1766 and registry['claims'][-1]['id']==v['base_last_claim']=='BGS-TRACE-1848' and not ids&prior.keys();rows=[];proofnotes=[];papers=[];audits=set();verifiers={};leans=set();numerics=set();meta={};mathpattern=re.compile(r'\\\[(.*?)\\\]|\\\((.*?)\\\)|\$\$(.*?)\$\$|\$([^$\n]+?)\$',re.S);norm=lambda s:re.sub(r'\s+','',s);count=0
for x in spec:
 key=x['id'];cid=dep(key);title=x['title'];proof=M+x['proof'];src=x['proof'];body=old.header(ex(src).decode(),key);add(proof,body);proofnotes.append(proof);tex=repair(fmt.render_latex(old,body,key,str(wrapper)),key);assert tex==(D.parent/'preflight'/(key+'.tex')).read_text();assert all(norm(next(f for f in match.groups() if f is not None)) in norm(tex) for match in mathpattern.finditer(body));count+=len(list(mathpattern.finditer(body)));papers.append(tex);audits.update(x['evidence']);leans.update(x['lean']);assert set(map(dep,x['dependencies']))<=prior.keys()|ids; assert all(Path(n).name==n for n in x['evidence']);
 for c in x['companions']:
  ck=key+'-companion-'+Path(c['dest']).stem;cb=old.header(ex(c['file']).decode(),key,c['scope']);cp=M+c['dest'];add(cp,cb);proofnotes.append(cp);ct=repair(fmt.render_latex(old,cb,ck,str(wrapper)),ck);assert ct==(D.parent/'preflight'/(ck+'.tex')).read_text() and all(norm(next(f for f in match.groups() if f is not None)) in norm(ct) for match in mathpattern.finditer(ex(c['file']).decode()));count+=len(list(mathpattern.finditer(ex(c['file']).decode())));papers.append(ct)
 for q in x['verifiers']:assert verifiers.setdefault(q['dest'],q['file'])==q['file']
 rows.append(dict(id=cid,title=title,ledger_status='PROVED SCOPED ANALYTIC RESULT',source=proof,dependencies=list(map(dep,x['dependencies'])),dependency_scope='Exact mathematical source reviewed within its stated assumptions. Finite/numerical and Lean gates cover constituent finite identities only. No full BGS result or unmonitored pinned law; final branch checks remain separate.',evidence=[E+'README.md']+[E+n for n in x['evidence']],verifiers=['computations/verification/'+q['dest'] for q in x['verifiers']],boundary=x['boundary'],state='proved',external_dependencies=x['external_dependencies'],formalization=['formalization/Bgs/'+n+'.lean' for n in x['lean']],manuscript=[T]));
assert set(verifiers.values())<=v['sha256'].keys();assert len(verifiers)==4 and len(leans)==4 and count==517
for n in sorted(audits):add(E+n,ex(n))
for dest,n in verifiers.items():
 b=old.canonical_guard(ex(n).decode());assert b==(D.parent/'canonical'/dest).read_text();add('computations/verification/'+dest,b)
for n in sorted(leans):add('formalization/Bgs/'+n+'.lean',ex(n+'.lean'))
add(E+'frozen-1849-1852.json',raw)
for src,dest in v['archival_evidence'].items():add(E+dest,ex(src))
allr={**prior,**{r['id']:r for r in rows}};depsizes={}
for x in rows:
 todo=list(x['dependencies']);seen=set()
 while todo:
  k=todo.pop()
  if k not in seen:seen.add(k);todo.extend(allr[k]['dependencies'])
 assert x['id'] not in seen and all(allr[k]['state']=='proved' for k in seen) and not seen&{'BGS-TRACE-639','BGS-TRACE-641','BGS-TRACE-658'},(x['id'],seen&{'BGS-TRACE-639','BGS-TRACE-641','BGS-TRACE-658'});depsizes[x['id']]=len(seen)
assert all(allr[k]['state']=='open' for k in ('BGS-TRACE-005','BGS-BGS-001'));registry['claims']+=rows;registry['updated']=date;rtext=js(registry);edit('record/claims.json',rtext)
L='literature/metadata_audit.json';pointer=rd(L);oldcache=pointer['cache'];assert oldcache=='evidence/source_metadata/registry_metadata_20261227_trace1848.json';cache=rd(oldcache);active={z['id']:z for z in rd('literature/external_dependencies.json')['dependencies']};current={z['id']:z for z in cache['records']};assert len(current)==128 and current.keys()==active.keys();rev=defaultdict(set)
for i,r in allr.items():
 for j in r['dependencies']:rev[j].add(i)
impact={}
for i,r in current.items():
 before=set(r['transitive_claim_dependencies']);direct={j for j,z in allr.items() if i in z['external_dependencies']};assert set(r['direct_claim_dependencies'])==direct;seen=set(direct);todo=list(seen)
 while todo:
  k=todo.pop()
  for vtx in rev[k]-seen:todo.append(vtx);seen.add(vtx)
 tr=seen-direct;assert before<=tr and tr-before<=ids,(i,tr-before);fields=('title','authors','identifier','pinned_version','locator','dependency_role','mapping','project_sources','additional_uses');assert all(r['accepted_registry_fields'].get(k)==active[i].get(k) for k in fields)
 if tr!=before:r['transitive_claim_dependencies']=sorted(tr);impact[i]={'direct':[],'transitive':sorted(tr-before)}
report='record/audits/metadata_cache_refresh_20261227_trace1852/report.md';cp='evidence/source_metadata/registry_metadata_20261227_trace1852.json';dp=cp.replace('.json','.sha256');cache['previous_review']=cache.get('current_review');cache['current_review']=report;cache['checked_on']=date;cache['scope']='Reviewed TRACE-1849–1852 graph update; direct external uses unchanged, all historical identities and observations preserved.';cachetext=js(cache);add(cp,cachetext);add(dp,H(cachetext.encode())+'  '+Path(cp).name+'\n');pointer.update(cache=cp,digest=dp,review=report);edit(L,js(pointer));add(report,'# Reviewed external-metadata attachment closure, TRACE1849–1852\n\nPrior immutable cache: '+oldcache+'. All 128 external identities and their accepted source observations are unchanged. No new direct external uses; contextual prior sources only.\n\n## Exact attachment changes\n\n'+'\n'.join(f'- {i}: direct additions none; transitive additions {", ".join(z["transitive"]) or "none"}; no removals.' for i,z in sorted(impact.items()))+'\n')

EPOCH='record/claim_integration_epochs.json';e=rd(EPOCH);INV='record/claim_verification_inventory.json';iv=rd(INV);cb=rtext.encode();iv['source_blob_sha']=hashlib.sha1(b'blob '+str(len(cb)).encode()+b'\0'+cb).hexdigest();iv['last_reconciled']=date
for x in rows:
 h=H(json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode());e['after_wave3'].append(dict(id=x['id'],state=x['state'],source=x['source'],disposition=f'{date}: explicitly reviewed follow-on claim; registry ledger status: {x["ledger_status"]}. Exact scope/boundary: {x["boundary"]} Dependency scope: {x["dependency_scope"]} Active claim row SHA-256 at admission: {h}. Mandatory exact-head checks remain separate.',review=E+'README.md'));y={k:x[k] for k in ('id','title','state','ledger_status','boundary','evidence','verifiers','formalization')};y.update(receipt_counts={k:len(x[k]) for k in ('evidence','verifiers','formalization')},methods=['analytic_proof','exact_identity','independent_review','lean_formalization','finite_control'],unevidenced=False,spof='unformalized_analytic_chain',other_weaknesses=['scoped_not_full_bgs','partial_lean_finite_steps_only'],risk_reassessment='SCOPED_DECEMBER_REVIEW');iv['claims'].append(y)
edit(EPOCH,js(e));edit(INV,js(iv));pp='record/mathematics_topics.json';tp=rd(pp);assert not set(proofnotes)&set(tp['topics']['fixed-map']);tp['topics']['fixed-map']+=proofnotes;tp['updated']=date;edit(pp,js(tp));edit(T,(R/T).read_text()+''.join(papers));pp='formalization/Bgs.lean';prev=(R/pp).read_text();assert not any('import Bgs.'+q+'\n' in prev for q in leans);edit(pp,prev.rstrip()+'\n\n'+''.join('import Bgs.'+q+'\n' for q in sorted(leans)))
intro='''# Native pair coherence, moving collision bases and all-phase product capacity

Four scoped results from independent exact-source reviews. TRACE1849 gives a genuine unitary-moment negative control and a separate native primitive polarization gap. TRACE1850 controls intersecting physical dephasing pairs. TRACE1851 and TRACE1852 construct actual moving collision and all-phase product quasimodes, with different exact marginal properties. These are geometric, singular or comparison results, not native algebraic resonances, quantitative all-phase rates or an unmonitored form factor. TRACE-005 and BGS-001 remain OPEN.
''';ls=[intro,'## Scientific scope and supporting evidence','']
for r,x in zip(rows,spec):ls.extend([f'- **{r["id"]}:** [{r["title"]}](../../../{r["source"]}). {r["boundary"]}',f'  Finite/formal scope: {x["gate_scope"]}'])
ls.extend(['','## Exact analytic reviews and execution receipts','',*['- ['+n+']('+n+')' for n in sorted(audits)],'','The [input freeze](frozen-1849-1852.json) records exact original source SHA-256 values and the approved 1848 evidence base. Preflight receipts are not exact integrated-head CI.','','## Independent execution commands','',*['- `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 computations/verification/'+q+'`' for q in sorted(verifiers)],'',*['- `lean Bgs/'+q+'.lean` (from `formalization/`, Lean 4.33.1)' for q in sorted(leans)],'','All finite programs fail closed under Python optimization. The finite and Lean kernels cover only their explicitly indicated parts. Neither the semiclassical native construction nor the unmonitored BGS target is formalized by these modules.'])
add(E+'README.md','\n'.join(ls)+'\n');ll='record/claim_ledger.md';prev=(R/ll).read_text();assert prev.startswith('# Claim ledger\n');chunk='\n## 27 December 2026: native physical pair coherence, moving collision bases and all-phase product capacity\n\n'+''.join(f'- **{x["id"]} (proved within scope):** [{x["title"]}](../{x["source"]}). {x["boundary"]}\n' for x in rows)+f'\n[Scoped reviews and finite formal kernels](../{E}README.md). BGS-TRACE-005 and BGS-BGS-001 remain OPEN.\n';edit(ll,prev.replace('# Claim ledger\n','# Claim ledger\n'+chunk,1))
snips={'RESEARCH.md':'**Native coherence and moving bases:** TRACE1849–1852 distinguish a genuine moment counterexample, physical holonomy exclusion of primitive collision templates, a quantitative obstruction for overlapping translation pairs, and true moving-basis quasimodes. The high-dimensional all-phase product construction has flat complete same-sign marginals before projection, but asserts no rate or native resonance count.',
 'mathematics/results.md':'; '.join(f'[{x["id"].removeprefix("BGS-")}]({x["source"].removeprefix("mathematics/")}) {x["title"]}' for x in rows)+'. All within their stated scopes.',
 'mathematics/open_questions.md':'**Still open:** excluding fixed physical collision templates or constructing moving near-invariants does not determine the sharp two-copy gap of the true holonomy library, actual eigenvalue counts, or the long-time signed form factor.',
 'formalization/README.md':', '.join('['+x+'](Bgs/'+x+'.lean)' for x in sorted(leans))+' check finite constituents of TRACE1849–1852, not full analytic operator proofs or the unmonitored BGS target.'}
for pp,ss in snips.items():
 prev=(R/pp).read_text();j=prev.index('\n');edit(pp,prev[:j+1]+'\n'+ss+'\n\n'+prev[j+1:])

print('Validated four scoped rows, transitive external changes:',len(impact),'strict formula bodies',count,'source entries',len(v['sha256']),'dependency closure sizes',depsizes,'direct writes',len(writes),flush=True)
(D.parent/'integration-plan.json').write_text(js({'base':base,'tree':bt,'destinations':{k:H(b) for k,b in sorted(writes.items())},'external_impact':impact,'formula_count':count,'dependencies':depsizes}))
if a.apply:
 for pp,b in writes.items():q=(R/pp);q.parent.mkdir(exist_ok=True,parents=True);q.write_bytes(b)
 for f in ('render_bibliography','render_claim_registry','render_errata','render_research_views','render_status','render_results','render_manuscript_scope','render_appendix_a'):subprocess.run([sys.executable,'-B',f'computations/maintenance/{f}.py'],cwd=R,check=True)
 print('Applied in isolated tree. No git commit/push/merge or PDF publication.')
