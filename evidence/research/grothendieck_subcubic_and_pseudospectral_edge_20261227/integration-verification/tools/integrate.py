#!/usr/bin/env python3
"""Integrate four scoped scientific claims and one distinct companion on an exact isolated 1831 base; no publication."""
from collections import defaultdict
from pathlib import Path
import argparse,ast,hashlib,importlib.util,json,os,re,subprocess,sys
sys.dont_write_bytecode=True
if not __debug__:raise RuntimeError('Assertions required')
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--repo',type=Path,required=True);p.add_argument('--inputs',type=Path,required=True);p.add_argument('--historical',type=Path,required=True);p.add_argument('--wrapper',type=Path,required=True);p.add_argument('--apply',action='store_true');a=p.parse_args();R=a.repo.resolve();D=a.inputs.resolve();hist=a.historical.resolve();wrapper=a.wrapper.resolve();H=lambda b:hashlib.sha256(b).hexdigest();g=lambda *x:subprocess.check_output(['git','-C',str(R),*x]); rd=lambda n:json.loads((R/n).read_text());js=lambda x:json.dumps(x,ensure_ascii=False,indent=2)+'\n';dep=lambda n:n if n.startswith('BGS-') else 'BGS-TRACE-'+n;M='mathematics/fixed-map/';E='evidence/research/grothendieck_subcubic_and_pseudospectral_edge_20261227/';T='manuscript/unified_sections/fixed_map_frontier.tex'; date='2026-12-27';raw=(D/'frozen-1832-1835.json').read_bytes();assert H(raw)=='70d8d344ee8473bd442e8d97b9baf2b4ba9e6e0d7fc93914a4bfe839c53b14ac';v=json.loads(raw);base=v['base_commit'];bt=v['base_tree'];assert base=='26e89a97c2482837e2fefb3446d35798a01dda03' and bt=='52e352d86fb97fc831fd73600503c8d72d7ccc69';assert g('rev-parse','HEAD').decode().strip()==base and g('rev-parse','HEAD^{tree}').decode().strip()==bt and not g('status','--porcelain');assert R.name=='third-packet';assert H(wrapper.read_bytes())=='e7f8cadb22aa7fd80e54044d473b72f5a9a3ebfc43f59d8dd6bb04c62e2983b1';assert subprocess.check_output([str(wrapper),'--version']).decode().splitlines()[0]=='pandoc 3.12.1';
def mod(f,n,d):
 p=hist/f;assert H(p.read_bytes())==d;sp=importlib.util.spec_from_file_location(n,p);x=importlib.util.module_from_spec(sp);sp.loader.exec_module(x);return x
old=mod('neumann_integrate_native_followup_1778_1781_a359_base.py','a_old','0119fa0feaadf68138363bb0b2c838cb37cef21fa9ee76cbc310a9be1d9a91c3');fmt=mod('neumann_integrate_fixed_physical_1815_1821.py','a_fmt','1b5f3e841c1d33adc3fbb58f2a55fe0bd8ffcc7f65990f0d67ca660e48668751');spec=v['claims'];ids={dep(x['id']) for x in spec};assert ids=={f'BGS-TRACE-{k}' for k in range(1832,1836)};assert len(v['sha256'])==27 and all(Path(n).name==n and H((D/n).read_bytes())==z for n,z in v['sha256'].items());assert not any(r['external_dependencies'] for r in spec);writes={}
def edit(p,s):assert p not in writes;writes[p]=s if isinstance(s,bytes) else s.encode()
def add(p,s):assert not (R/p).exists(),p;edit(p,s)
def ex(n):assert n in v['sha256'];return (D/n).read_bytes()
registry=rd('record/claims.json');prior={r['id']:r for r in registry['claims']};assert len(prior)==len(registry['claims'])==1749 and registry['claims'][-1]['id']==v['previous_last']=='BGS-TRACE-1831' and not ids&prior.keys();rows=[];proofnotes=[];papers=[];audits=set();verifiers={};leans=set();numerics=set();meta={};mathpattern=re.compile(r'\\\[(.*?)\\\]|\\\((.*?)\\\)|\$\$(.*?)\$\$|\$([^$\n]+?)\$',re.S);norm=lambda s:re.sub(r'\s+','',s);count=0
for x in spec:
 key=x['id'];cid=dep(key);title=x['title'];proof=M+x['proof'];src=x['source_file'];body=old.header(ex(src).decode(),key);add(proof,body);proofnotes.append(proof);tex=fmt.render_latex(old,body,key,str(wrapper));assert all(norm(next(f for f in match.groups() if f is not None)) in norm(tex) for match in mathpattern.finditer(body));count+=len(list(mathpattern.finditer(body)));papers.append(tex);audits.update(x['evidence']);leans.update(x['lean']);assert set(map(dep,x['dependencies']))<=prior.keys()|ids; assert all(Path(n).name==n for n in x['evidence']);
 for c in x['companions']:
  ck=key+'-companion-'+Path(c['dest']).stem;cb=old.header(ex(c['file']).decode(),key,c['scope']);cp=M+c['dest'];add(cp,cb);proofnotes.append(cp);ct=fmt.render_latex(old,cb,ck,str(wrapper));assert all(norm(next(f for f in match.groups() if f is not None)) in norm(ct) for match in mathpattern.finditer(cb));count+=len(list(mathpattern.finditer(cb)));papers.append(ct)
 for q in x['verifiers']:assert verifiers.setdefault(q['dest'],q['file'])==q['file']
 rows.append(dict(id=cid,title=title,ledger_status='PROVED SCOPED ANALYTIC RESULT',source=proof,dependencies=list(map(dep,x['dependencies'])),dependency_scope='Exact mathematical source reviewed within its stated assumptions. Finite/numerical and Lean gates cover constituent finite identities only. No full BGS result or unmonitored pinned law; final branch checks remain separate.',evidence=[E+'README.md']+[E+n for n in x['evidence']],verifiers=['computations/verification/'+q['dest'] for q in x['verifiers']],boundary=x['boundary'],state='proved',external_dependencies=[],formalization=['formalization/Bgs/'+n+'.lean' for n in x['lean']],manuscript=[T]));
assert set(verifiers.values())<=v['sha256'].keys();assert len(verifiers)==6 and len(leans)==5 and count==720
for n in sorted(audits):
 original=ex(n).decode()
 if n.endswith('.md'):
  s=re.sub(r' {2}(?=\n)',lambda _:chr(92),original);assert not re.search(r'[ \t]+$',s,re.M),(n,'nonstandard trailing bytes')
 else:s=original
 add(E+n,s)
for dest,n in verifiers.items():add('computations/verification/'+dest,old.canonical_guard(ex(n).decode()))
for n in sorted(leans):add('formalization/Bgs/'+n+'.lean',ex(n+'.lean'))
add(E+'frozen-1832-1835.json',raw);add(E+'exact-submissions.json',js({n:{'sha256':v['sha256'][n],'original_utf8':ex(n).decode()} for n in sorted(v['sha256'])}))
allr={**prior,**{r['id']:r for r in rows}};depsizes={}
for x in rows:
 todo=list(x['dependencies']);seen=set()
 while todo:
  k=todo.pop()
  if k not in seen:seen.add(k);todo.extend(allr[k]['dependencies'])
 assert x['id'] not in seen and all(allr[k]['state']=='proved' for k in seen) and not seen&{'BGS-TRACE-639','BGS-TRACE-641','BGS-TRACE-658'},(x['id'],seen&{'BGS-TRACE-639','BGS-TRACE-641','BGS-TRACE-658'});depsizes[x['id']]=len(seen)
assert all(allr[k]['state']=='open' for k in ('BGS-TRACE-005','BGS-BGS-001'));registry['claims']+=rows;registry['updated']=date;rtext=js(registry);edit('record/claims.json',rtext)
L='literature/metadata_audit.json';pointer=rd(L);oldcache=pointer['cache'];assert oldcache==v['old_cache']=='evidence/source_metadata/registry_metadata_20261227_trace1831.json';cache=rd(oldcache);active={z['id']:z for z in rd('literature/external_dependencies.json')['dependencies']};current={z['id']:z for z in cache['records']};assert len(current)==128 and current.keys()==active.keys();rev=defaultdict(set)
for i,r in allr.items():
 for j in r['dependencies']:rev[j].add(i)
impact={}
for i,r in current.items():
 before=set(r['transitive_claim_dependencies']);direct={j for j,z in allr.items() if i in z['external_dependencies']};assert set(r['direct_claim_dependencies'])==direct;seen=set(direct);todo=list(seen)
 while todo:
  k=todo.pop()
  for vtx in rev[k]-seen:todo.append(vtx);seen.add(vtx)
 tr=seen-direct;assert before<=tr and tr-before<=ids,(i,tr-before);fields=('title','authors','identifier','pinned_version','locator','dependency_role','mapping','project_sources','additional_uses');assert all(r['accepted_registry_fields'].get(k)==active[i].get(k) for k in fields)
 if tr!=before:r['transitive_claim_dependencies']=sorted(tr);impact[i]=sorted(tr-before)
report='record/audits/metadata_cache_refresh_20261227_trace1835/report.md';cp='evidence/source_metadata/registry_metadata_20261227_trace1835.json';dp=cp.replace('.json','.sha256');cache['previous_review']=cache.get('current_review');cache['current_review']=report;cache['checked_on']=date;cache['scope']='Reviewed TRACE-1832–1835 graph update; direct external uses unchanged, all historical identities and observations preserved.';cachetext=js(cache);add(cp,cachetext);add(dp,H(cachetext.encode())+'  '+Path(cp).name+'\n');pointer.update(cache=cp,digest=dp,review=report);edit(L,js(pointer));add(report,'# Reviewed external-metadata attachment closure, TRACE1832–1835\n\nPrior immutable cache: '+oldcache+'. All 128 external identities and their accepted source observations are unchanged. There are no new direct external uses and no removals.\n\n'+'\n'.join(f'- {i}: direct additions none; transitive additions {", ".join(ds)}; no removals.' for i,ds in sorted(impact.items()))+'\n')
EPOCH='record/claim_integration_epochs.json';e=rd(EPOCH);INV='record/claim_verification_inventory.json';iv=rd(INV);cb=rtext.encode();iv['source_blob_sha']=hashlib.sha1(b'blob '+str(len(cb)).encode()+b'\0'+cb).hexdigest();iv['last_reconciled']=date
for x in rows:
 h=H(json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode());e['after_wave3'].append(dict(id=x['id'],state=x['state'],source=x['source'],disposition=f'{date}: explicitly reviewed follow-on claim; registry ledger status: {x["ledger_status"]}. Exact scope/boundary: {x["boundary"]} Dependency scope: {x["dependency_scope"]} Active claim row SHA-256 at admission: {h}. Mandatory exact-head checks remain separate.',review=E+'README.md'));y={k:x[k] for k in ('id','title','state','ledger_status','boundary','evidence','verifiers','formalization')};y.update(receipt_counts={k:len(x[k]) for k in ('evidence','verifiers','formalization')},methods=['analytic_proof','exact_identity','independent_review','lean_formalization','finite_control']+(['float_numerics'] if next(q for q in spec if dep(q['id'])==x['id'])['float_diagnostics'] else []),unevidenced=False,spof='unformalized_analytic_chain',other_weaknesses=['scoped_not_full_bgs','partial_lean_finite_steps_only'],risk_reassessment='SCOPED_DECEMBER_REVIEW');iv['claims'].append(y)
edit(EPOCH,js(e));edit(INV,js(iv));pp='record/mathematics_topics.json';tp=rd(pp);assert not set(proofnotes)&set(tp['topics']['fixed-map']);tp['topics']['fixed-map']+=proofnotes;tp['updated']=date;edit(pp,js(tp));edit(T,(R/T).read_text()+''.join(papers));pp='formalization/Bgs.lean';prev=(R/pp).read_text();assert not any('import Bgs.'+q+'\n' in prev for q in leans);edit(pp,prev.rstrip()+'\n\n'+''.join('import Bgs.'+q+'\n' for q in sorted(leans)))
intro="""# Subcubic monitored rank and shifted pseudospectral counts

Four scoped mathematical results and a separate Parry-word application. TRACE1832 gives a strictly subcubic upper count in a shrinking algebraic annulus. TRACE1833 obtains a subcubic fixed-threshold singular rank at a squared-logarithmic time, mirrored at the correctly shifted clock in the word transfer. TRACE1834 and TRACE1835 quantify small singular values of a shifted monitor, not its algebraic eigenvalues. The unit-circle result retains its logarithmic-squared loss in the lower count.

This extends results for the monitored physical and word maps. It does not settle the unmonitored pinned observable, TRACE005 or BGS001. Prior TRACE1813/1814 already contain the rectangular matrix-modulus inequality; TRACE1316 supplies the genuine one-copy logarithmic gap applied via TRACE1318. The new conclusions concern their application together with the repeated-escape and pressure estimates, not a new general matrix inequality.
""";ls=[intro,'## Scientific scope and supporting evidence','']
for r,x in zip(rows,spec):
 ls.extend([f'- **{r["id"]}:** [{r["title"]}](../../../{r["source"]}). {r["boundary"]}',f'  Finite/formal scope: {x["gate_scope"]}'])
 for c in x['companions']:ls.append(f'  Fully typeset companion: [{c["dest"]}](../../../{M+c["dest"]}). {c["scope"]}')
ls.extend(['','## Exact analytic reviews and execution receipts','',*['- ['+n+']('+n+')' for n in sorted(audits)],'','The [input freeze](frozen-1832-1835.json) pins exact raw submissions and the reviewed base. [Original UTF-8 bytes](exact-submissions.json) preserve every submitted note and executable, including original line endings and Markdown hard breaks. Human-readable receipt copies replace Markdown double-space hard breaks with equivalent terminal backslashes.','','## Independent execution commands','',*['- `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 computations/verification/'+q+'`' for q in sorted(verifiers)],'',*['- `lean Bgs/'+q+'.lean` (from `formalization/`, Lean 4.33.1)' for q in sorted(leans)],'','The finite and floating controls check stated identities, thresholds, clock rounding and explicit finite counterexamples. They do not sample the actual large tower or formalize the full analytic developments. Automated exact-head repository checks and the protected-branch process are separate.'])
add(E+'README.md','\n'.join(ls)+'\n');ll='record/claim_ledger.md';prev=(R/ll).read_text();assert prev.startswith('# Claim ledger\n');chunk='\n## 27 December 2026: subcubic monitored rank and shifted pseudospectral counts\n\n'+''.join(f'- **{x["id"]} (proved within scope):** [{x["title"]}](../{x["source"]}). {x["boundary"]}\n' for x in rows)+f'\n[Scoped reviews, word-transfer companion and finite formal kernels](../{E}README.md). BGS-TRACE-005 and BGS-BGS-001 remain OPEN.\n';edit(ll,prev.replace('# Claim ledger\n','# Claim ledger\n'+chunk,1))
snips={'RESEARCH.md':'**Monitored spectrum at shrinking scales:** TRACE1832–1835 give strictly subcubic upper ranks in a shrinking algebraic annulus and at a squared-logarithmic power, including a properly shifted Parry-word companion. Separate shifted singular counts distinguish fixed interior radius from logarithmic resolution on the unit circle. They do not determine the unmonitored pinned trace.',
 'mathematics/results.md':'; '.join(f'[{x["id"].removeprefix("BGS-")}]({x["source"].removeprefix("mathematics/")}) {x["title"]}' for x in rows)+'. All within their stated scopes.',
 'mathematics/open_questions.md':'**Still open:** a matching algebraic lower count, a strictly subcubic fixed-radius algebraic upper bound, and control of the unmonitored signed pinned trace. The polynomial interior and logarithmic unit-edge laws count shifted singular values, not eigenvalues.',
 'formalization/README.md':', '.join('['+x+'](Bgs/'+x+'.lean)' for x in sorted(leans))+' check finite constituents of TRACE1832–1835; the analytic operator and propagation proofs and the unmonitored BGS target are not fully formalized.'}
for pp,ss in snips.items():
 prev=(R/pp).read_text();j=prev.index('\n');edit(pp,prev[:j+1]+'\n'+ss+'\n\n'+prev[j+1:])

print('Validated four scoped rows and one complete word companion, transitive external changes:',len(impact),'strict formula bodies',count,'source entries',len(v['sha256']),'dependency closure sizes',depsizes,'direct writes',len(writes),flush=True)
if a.apply:
 for pp,b in writes.items():q=(R/pp);q.parent.mkdir(exist_ok=True,parents=True);q.write_bytes(b)
 for f in ('render_bibliography','render_claim_registry','render_errata','render_research_views','render_status','render_results','render_manuscript_scope','render_appendix_a'):subprocess.run([sys.executable,'-B',f'computations/maintenance/{f}.py'],cwd=R,check=True)
 print('Applied in isolated tree. No git commit/push/merge or PDF publication.')
