#!/usr/bin/env python3
"""Exact local-only integration of scoped independently reviewed research packet.
Requires explicit frozen input manifest and exact published #549 ancestry. No git
commit, merge, push or artifact publication. --apply is explicit and opt-in."""
from __future__ import annotations
import argparse, importlib.util, hashlib, json, os, re, subprocess
from pathlib import Path
D='2026-12-27'; BASE='8225ba9ffd8fbde181e066c29ede45aa940192b8'; TREE='e9ef2cbb7753c296bab25365c4ae7158ec9883f6'
OLD_CACHE='evidence/source_metadata/registry_metadata_20261227_trace1789.json'; TEX='manuscript/unified_sections/fixed_map_frontier.tex'; M=Path('mathematics/fixed-map'); E=Path('evidence/research/neumann_native_radial_arithmetic_followup_20261227')
RENDERER='neumann_integrate_native_followup_1778_1781_a359_base.py'; RENDERER_SHA='0119fa0feaadf68138363bb0b2c838cb37cef21fa9ee76cbc310a9be1d9a91c3'
def sha(x):return hashlib.sha256(x).hexdigest()
def dump(x):return json.dumps(x,ensure_ascii=False,indent=2)+'\n'
def load(p):return json.loads(Path(p).read_text())
def dep(i):return i if i.startswith('BGS-') else 'BGS-TRACE-'+i
def render_latex(old,raw,key,pandoc):
 # Display-only: raw source's math delimiters are respected. Disable optional
 # Pandoc superscript/subscript/footnote syntax via pinned local wrapper.
 raw=raw.replace('$ (1-r)^2+4r\\sin^2(\\pi x/N)$',r'\((1-r)^2+4r\sin^2(\pi x/N)\)')
 # Shield plain mathematical underscores and star superscript/subscript in
 # prose from Markdown emphasis parsing; keep true inline/display TeX and
 # backtick code spans untouched. Original raw source remains identical.
 toks=re.split(r'(\\\[.*?\\\]|\\\(.*?\\\)|\$\$.*?\$\$|\$[^$\n]+?\$|`[^`]*`)',raw,flags=re.S)
 for i in range(0,len(toks),2):
  toks[i]=re.sub(r'(?<!\\)_',r'\\_',toks[i]);toks[i]=re.sub(r'(?<=[_^])\*',r'\\*',toks[i])
 raw=''.join(toks)
 s=old.latex(raw,key,pandoc)
 for u,tex in {'γ':r'\ensuremath{\gamma}','Ω':r'\ensuremath{\Omega}','∫':r'\ensuremath{\int}','ι':r'\ensuremath{\iota}','ℓ':r'\ensuremath{\ell}','⋮':r'\ensuremath{\vdots}','⋆':r'\ensuremath{\star}','ℝ':r'\ensuremath{\mathbb R}','ℂ':r'\ensuremath{\mathbb C}','ℤ':r'\ensuremath{\mathbb Z}','∥':r'\ensuremath{\|}','≍':r'\ensuremath{\asymp}','⊕':r'\ensuremath{\oplus}','ℋ':r'\ensuremath{\mathcal H}','ℒ':r'\ensuremath{\mathcal L}','⌊':r'\ensuremath{\lfloor}','⌋':r'\ensuremath{\rfloor}','⇒':r'\ensuremath{\Rightarrow}','↓':r'\ensuremath{\downarrow}'}.items():s=s.replace(u,tex)
 s=re.sub(r'([a-f0-9]{64})',r'\\nolinkurl{\1}',s)
 s=re.sub(r'\\texttt\{([A-Za-z0-9_\\/.-]+\.md)\}',lambda q:'\\nolinkurl{'+q.group(1).replace(r'\_','_')+'}',s)
 # A single backslash at end of a multi-row math line is the audited
 # source's row-separator transcription; restore the TeX separator only.
 s=re.sub(r'(?<!\\)\\\n(?=\s*[^\n]*&)',lambda m:'\\\\\n',s)
 return s
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--root',required=True,type=Path);ap.add_argument('--manifest',required=True,type=Path);ap.add_argument('--pandoc',required=True);ap.add_argument('--apply',action='store_true');a=ap.parse_args()
 manifest=a.manifest.resolve();w=manifest.parent;v=load(manifest);spec=v['claims'];ids={dep(x['id']) for x in spec};assert len(ids)==len(spec) and sorted(int(x['id']) for x in spec)==list(range(1790,1790+len(spec)))
 assert v['base_commit']==BASE and v['base_tree']==TREE
 # Exact source evidence freeze, incl companion as audited original and revised.
 for f,h in v['sha256'].items():assert sha((w/f).read_bytes())==h,f
 rp=w/RENDERER;assert sha(rp.read_bytes())==RENDERER_SHA
 modspec=importlib.util.spec_from_file_location('preserved_integration_renderer',rp);old=importlib.util.module_from_spec(modspec);modspec.loader.exec_module(old)
 assert all(f in v['sha256'] for x in spec for f in [x.get('source_file',x['proof']),*(q['file'] for q in x.get('companions',[])),*x['evidence'],*(q['file'] for q in x['verifiers']),*(q+'.lean' for q in x['lean'])])
 root=a.root.resolve();os.chdir(root)
 def git(*args):return subprocess.check_output(['git',*args]).decode().strip()
 assert git('rev-parse','HEAD')==BASE and git('rev-parse','HEAD^{tree}')==TREE
 assert not git('status','--porcelain=v1'), 'Expected clean isolated worktree'
 assert subprocess.check_output([a.pandoc,'--version'],text=True).splitlines()[0].split()[:2]==['pandoc','3.12.1']
 r=load('record/claims.json'); by={x['id']:x for x in r['claims']};assert len(by)==len(r['claims'])==1707 and not ids&by.keys()
 rows=[];writes={};newpaths=set();ct=[];append_tex=[];audits=set();verifiers={};leans=set()
 def edit(p,s):assert str(p) not in writes;writes[str(p)]=s
 def addnew(p,s):assert not Path(p).exists(),p;edit(p,s);newpaths.add(str(p))
 for x in spec:
  cid=x['id'];f=x['proof'];p=M/f;raw=(w/x.get('source_file',f)).read_text();text=old.header(raw,cid);addnew(p,text);ct.append(str(p));append_tex.append((cid,text))
  for z in x.get('companions',[]):
   p2=M/z['dest'];text2=old.header((w/z['file']).read_text(),cid,z['scope']);addnew(p2,text2);ct.append(str(p2));append_tex.append((cid+'-companion-'+Path(z['dest']).stem,text2))
  ds=list(map(dep,x['dependencies']));assert set(ds)<=set(by)|ids
  audits.update(x['evidence']);leans.update(x['lean']);
  for q in x['verifiers']:assert verifiers.setdefault(q['dest'],q['file'])==q['file']
  rows.append(dict(id=dep(cid),title=x['title'],ledger_status='PROVED SCOPED ANALYTIC RESULT',source=str(p),dependencies=ds,dependency_scope='Independent mathematical review of exact scoped analytic result. Finite replays and Lean verify stated constituent finite identities and numerical gates only; mandatory exact-head checks separate. No literal BGS resolution.',evidence=[str(E/'README.md')]+[str(E/f) for f in x['evidence']],verifiers=['computations/verification/'+q['dest'] for q in x['verifiers']],boundary=x['boundary'],state='proved',external_dependencies=x.get('external_dependencies',[]),formalization=['formalization/Bgs/'+q+'.lean' for q in x['lean']],manuscript=[TEX]))
 for f in sorted(audits):addnew(E/f,(w/f).read_text())
 for dest,f in sorted(verifiers.items()):addnew(Path('computations/verification')/dest,old.canonical_guard((w/f).read_text()))
 for f in sorted(leans):addnew(Path('formalization/Bgs')/(f+'.lean'),(w/(f+'.lean')).read_text())
 for src,dest in v.get('archival_evidence',{}).items():assert src in v['sha256'];addnew(E/dest,(w/src).read_text())
 # Exact reviewed external leaf admission and narrowly scoped existing
 # Popescu direct applications. The 126 old source contract bytes and all
 # historical seals stay unchanged; no automatic allowlist or blanket bypass.
 pointer=load('literature/metadata_audit.json');assert pointer['cache']==OLD_CACHE
 cache=load(OLD_CACHE);ex=load('literature/external_dependencies.json');records={z['id']:z for z in cache['records']};active={z['id']:z for z in ex['dependencies']};assert set(records)==set(active) and len(active)==126
 last=spec[-1]['id'];report=Path(f'record/audits/metadata_cache_refresh_20261227_trace{last}/report.md');cacheout=Path(f'evidence/source_metadata/registry_metadata_20261227_trace{last}.json')
 admission_name='schensted-1796-external-admission.json';assert admission_name in v['sha256'];admission=load(w/admission_name);externalid='EXT-SCHENSTED-1961-LDS';assert admission['row']['id']==admission['record']['id']==externalid and externalid not in active and 'BGS-TRACE-1796' in ids
 admission['row']['metadata_audit']=str(cacheout)+'#'+externalid
 ex['dependencies'].append(admission['row']);cache['records'].append(admission['record']);active[externalid]=admission['row'];records[externalid]=admission['record']
 fields=('title','authors','identifier','pinned_version','locator','dependency_role','mapping','project_sources','additional_uses');impact=[]
 expected_direct={z['id']:{x['id'] for x in rows if z['id'] in x['external_dependencies']} for z in cache['records']};assert {k for k,d in expected_direct.items() if d}=={'EXT-POPESCU-2023',externalid} and expected_direct[externalid]=={'BGS-TRACE-1796'}
 assert {k for k,d in expected_direct.items() if d}==set(v['direct_application_reviews'])|{externalid}
 for key,description in v['direct_application_reviews'].items():
  assert key=='EXT-POPESCU-2023' and isinstance(records[key].get('application_review'),str)
  records[key]['application_review']+=' 2026-12-27 scoped following applications (no historical contract change): '+description
 for key,rec in records.items():
  for f in fields:assert rec['accepted_registry_fields'].get(f)==active[key].get(f),(key,f)
  direct={q['id'] for q in r['claims']+rows if key in q.get('external_dependencies',[])};closure=set(direct)
  while True:
   delta={q['id'] for q in r['claims']+rows if closure.intersection(q.get('dependencies',[]))}-closure
   if not delta:break
   closure.update(delta)
  tr=closure-direct;od=set(rec['direct_claim_dependencies']) if key!=externalid else set();ot=set(rec['transitive_claim_dependencies']);assert direct-od==expected_direct[key] and not od-direct and not ot-tr and tr-ot<=ids,(key,direct-od,ot-tr,tr-ot)
  if direct!=od or tr!=ot:impact.append((key,sorted(direct-od),sorted(tr-ot)));rec['direct_claim_dependencies']=sorted(direct);rec['transitive_claim_dependencies']=sorted(tr)
 assert len(records)==127
 for x in rows:
  q=list(x['dependencies']);seen=set();allrows={**by,**{z['id']:z for z in rows}}
  while q:
   k=q.pop()
   if k not in seen:seen.add(k);q.extend(allrows[k]['dependencies'])
  assert not seen.intersection({'BGS-TRACE-639','BGS-TRACE-641','BGS-TRACE-658'}),(x['id'],seen)
 print('Exact frozen #549 source base; new claims:',len(rows),'metadata reviewed attachment deltas:',len(impact),'one exact Schensted leaf, existing Popescu scoped uses, no old contract or withdrawn input change.');print(json.dumps(impact,ensure_ascii=False))
 if not a.apply:return
 assert v.get('freeze_approved') is True, 'Cannot apply unfrozen reviewed manifest'
 # Explicit newly reviewed exact source identity, reproducible negative
 # guard and test-count extension. Preserve all predicates and prior rows.
 assert admission['source_attribution_file'] in v['sha256'] and admission['independent_review'] in v['sha256']
 addnew(admission['source_attribution_path'],(w/admission['source_attribution_file']).read_text())
 ex['updated']=D;edit('literature/external_dependencies.json',dump(ex))
 p='computations/verification/wave2_integration_audit.py';gs=Path(p).read_text();target="'EXT-NISSIM-2026-WEINGARTEN'}";assert gs.count(target)==1;edit(p,gs.replace(target,"'EXT-NISSIM-2026-WEINGARTEN',\n             'EXT-SCHENSTED-1961-LDS'}"))
 p='computations/maintenance/tests/test_external_epoch_preservation.py';gs=Path(p).read_text();assert gs.count('(39,87)')==2;edit(p,gs.replace('(39,87)','(39,88)'))
 p='literature/references.bib';gs=Path(p).read_text();assert '10.4153/CJM-1961-015-3' not in gs;edit(p,gs.rstrip()+'\n\n'+admission['bibtex'])
 p='manuscript/unified_bibliography.tex';gs=Path(p).read_text();assert '10.4153/CJM-1961-015-3' not in gs and gs.count(r'\end{thebibliography}')==1;edit(p,gs.replace(r'\end{thebibliography}','\n'+admission['tex_bibitem']+'\n'+r'\end{thebibliography}'))
 p='literature/bibliography.md';gs=Path(p).read_text();assert '10.4153/CJM-1961-015-3' not in gs;edit(p,gs.rstrip()+'\n\n'+admission['bibliography_md'])
 # Preserve every previous row, prior proof, erratum and epoch. All proof text
 # included as canonical TeX with only formatter/delimiter repairs afterward.
 p='formalization/Bgs.lean';s=Path(p).read_text();assert not any('import Bgs.'+q in s for q in leans);edit(p,s.rstrip()+'\n\n'+''.join('import Bgs.'+q+'\n' for q in sorted(leans)))
 ev=['# Independent scoped native radial trace, arithmetic phase and pin-information results — 27 December 2026','','Exact audited sources, separate finite replays and partial Lean kernels. New narrow Schensted finite combinatorial leaf, no literal fixed-strength Heisenberg pin universality, no BGS-TRACE-005/BGS-BGS-001 resolution. Mandatory target-head repository CI, full Lean build, canonical manuscript publication and source review remain separate.','', '## Registered proof packages']
 for x in rows:ev.append(f'- **{x["id"]}:** [{x["title"]}](../../../{x["source"]}). {x["boundary"]}')
 ev+=['','## Full companions (not duplicate claims)']+[f'- [{z["dest"]}](../../../{M/z["dest"]}): {z["scope"]}' for x in spec for z in x.get('companions',[])]
 ev+=['','## Exact original audited SHA-256 manifest']+[f'- {name}: `{h}`' for name,h in sorted(v['sha256'].items())]
 ev+=['','## Replay commands (repository root)']+[f'- `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 computations/verification/{dest}`' for dest in sorted(verifiers)]
 ev+=['','## Scope of formalization','Lean modules below are finite arithmetic/exact identity gates, not formalizations of native analytic transfer, stationary phase, Baire, distributional Fourier limits or spectral laws.','',*['- `'+f+'`' for f in sorted(leans)],'', 'All exact raw proof revisions and companion scopes are listed in the manifest. Earlier source audit receipts explicitly qualify any revision.']
 addnew(E/'README.md','\n'.join(ev)+'\n')
 s=Path(TEX).read_text()
 for key,text in append_tex:s+=render_latex(old,text,key,a.pandoc)
 edit(TEX,s)
 r['updated']=D;r['claims'].extend(rows);edit('record/claims.json',dump(r))
 epoch=load('record/claim_integration_epochs.json')
 ext=epoch['external_dependency_extension'];assert len(ext['added_ids'])==87 and externalid not in ext['added_ids'];ext['added_ids'].append(externalid);ext['reviewed_on']=D;ext['scope']+=' '+admission['epoch_scope_append'];ext['source_reviews']+=[admission['source_attribution_path'],str(report),str(E/admission['independent_review'])]
 for x in rows:
  h=sha(json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode());epoch['after_wave3'].append(dict(id=x['id'],state=x['state'],source=x['source'],disposition=f'{D}: explicitly reviewed follow-on claim; registry ledger status: {x["ledger_status"]}. Exact scope/boundary: {x["boundary"]} Dependency scope: {x["dependency_scope"]} Active claim row SHA-256 at admission: {h}. Mandatory exact-head checks remain separate.',review=str(E/'README.md')))
 edit('record/claim_integration_epochs.json',dump(epoch))
 inv=load('record/claim_verification_inventory.json');raw=writes['record/claims.json'].encode();inv['source_blob_sha']=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest();inv['last_reconciled']=D
 for x in rows:
  y={k:x[k] for k in ('id','title','state','ledger_status','boundary','evidence','verifiers','formalization')};y.update(receipt_counts={k:len(x[k]) for k in ('evidence','verifiers','formalization')},methods=['analytic_proof','exact_identity','independent_review','lean_formalization','finite_control','float_numerics'],unevidenced=False,spof='unformalized_analytic_chain',other_weaknesses=['scoped_not_full_bgs','partial_lean_finite_steps_only'],risk_reassessment='SCOPED_DECEMBER_REVIEW');inv['claims'].append(y)
 edit('record/claim_verification_inventory.json',dump(inv))
 topics=load('record/mathematics_topics.json');topics['updated']=D;assert not set(ct)&set(topics['topics']['fixed-map']);topics['topics']['fixed-map'].extend(ct);edit('record/mathematics_topics.json',dump(topics))
 p='record/claim_ledger.md';s=Path(p).read_text();assert s.startswith('# Claim ledger\n');addition='\n## 27 December 2026 — reviewed native radial trace and arithmetic pin-information follow-up\n\n'+''.join(f'- **{x["id"]} (proved within the stated scope):** [{x["title"]}](../{x["source"]}). {x["boundary"]}\n' for x in rows)+f'\n[Independent reviews and exact finite kernels](../{E}/README.md). BGS-TRACE-005 and BGS-BGS-001 remain OPEN.\n';edit(p,s.replace('# Claim ledger\n','# Claim ledger\n'+addition,1))
 snippets={'RESEARCH.md':'**Compatible trace radial law and actual pin-information obstructions:** '+', '.join(x['id'].removeprefix('BGS-') for x in rows)+' provide stronger compatible radial trace laws under the precise weak corridor, exact arithmetic field/Weyl distinctions, and actual pin-information or arithmetic-cover barriers. No unconditional pinned scalar asymptotic.', 'mathematics/results.md':'; '.join(f'[{x["id"].removeprefix("BGS-")}]({x["source"].removeprefix("mathematics/")}) {x["title"]}' for x in rows)+'. All within stated scopes.', 'mathematics/open_questions.md':'**Still open actual pin:** stronger compatible conditional weak-strength radial trace results, arithmetic phase distinctions, finite clock and exact channel information barriers do not evaluate native fixed-strength microscopic law or canonical energy. No transfer from conditional to pinned scalar.', 'formalization/README.md':', '.join(f'[{q}](Bgs/{q}.lean)' for q in sorted(leans))+' are finite arithmetic and exact identity gates only, not full formalizations of analytic results.'}
 for p,snip in snippets.items():s=Path(p).read_text();n=s.find('\n');edit(p,s[:n+1]+'\n'+snip+'\n\n'+s[n+1:])
 lines=['# Explicit reviewed graph impact, TRACE-1790–'+last,'',f'Prior immutable cache: {OLD_CACHE}. One reviewed exact Schensted finite combinatorial identity added; existing Popescu source contract unchanged with narrowly scoped new direct uses. All old attachments preserved.','', '## Exact scoped new claims']+[f'- {x["id"]}: {x["source"]}; prerequisites {", ".join(x["dependencies"])}. {x["boundary"]}' for x in rows]+['','## Exact graph impact']+[f'- {key}: direct additions {", ".join(direct) or "none"}; transitive additions {", ".join(new) or "none"}; no removals.' for key,direct,new in impact]+['',f'Exact changed attachment entries: {len(impact)}. Prior cache and source observations preserved.']
 cache['previous_review']=cache.get('current_review');cache['current_review']=str(report);cache['checked_on']=D;cache['scope']='Reviewed TRACE-1790–'+last+' graph/application update incl exact Schensted finite leaf; all old source contracts and source observations retained.';cachetext=dump(cache);addnew(report,'\n'.join(lines)+'\n');addnew(cacheout,cachetext);digest=cacheout.with_suffix('.sha256');addnew(digest,sha(cachetext.encode())+'  '+cacheout.name+'\n');pointer.update(cache=str(cacheout),digest=str(digest),review=str(report));edit('literature/metadata_audit.json',dump(pointer))
 for p,s in writes.items():q=Path(p);q.parent.mkdir(parents=True,exist_ok=True);q.write_text(s)
 for script in ('render_bibliography.py','render_claim_registry.py','render_errata.py','render_research_views.py','render_status.py','render_results.py','render_manuscript_scope.py','render_appendix_a.py'):subprocess.run(['python3',str(Path('computations/maintenance')/script)],check=True)
 print('Integrated',len(rows),'claims,',len(writes),'direct paths; no commit/merge/push. Strict gates and independent exact head review required.')
if __name__=='__main__':main()
