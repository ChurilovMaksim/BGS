#!/usr/bin/env python3
"""Stage fresh TRACE rows only, never infer scientific status, publish, or commit.

Usage: python assemble_registry.py --root DIR --input packet.json [--apply [--preflight DIR]]
Default read-only plan. --apply requires the exact base SHA+tree and a separate
non-main worktree, all metadata and generated surfaces unchanged from HEAD,
strictly sequential new ids or exact reserved_ids, actual packet files present,
and explicit reviewed inventory classification. --apply writes canonical files
then runs each maintained renderer and its --check. It does NOT integrate new
EXT contracts, their transitive metadata, verify_workspace, chapter inclusion,
Lean imports, or strict PDF: those inputs must be authored separately. Refuses
unknown direct EXT contracts rather than inventing scientific dependencies.
No --preflight success represents hosted CI or referee proof.
Input schema:
 {base_commit,base_tree,date,title,reserved_ids:[...],entries:[
   {id,title,state,ledger_status,source,dependencies,dependency_scope,
    external_dependencies,evidence,verifiers,formalization,manuscript,
    proof_dependencies,boundary,review:<path>,disposition:<text>,
    inventory:{methods:[...],spof,other_weaknesses:[...],risk_reassessment},
    topic:"fixed-map"}]}
The author must bind all claims to explicit exact primary/review bytes. Choose
review receipts honestly per entry, not by mechanically tagging all as passed.
"""
import argparse, datetime, hashlib, json, os, re, subprocess as sp, sys, tempfile
from pathlib import Path, PurePosixPath

CJ='record/claims.json'; IV='record/claim_verification_inventory.json'
EP='record/claim_integration_epochs.json'; TP='record/mathematics_topics.json'
LG='record/claim_ledger.md'; RB='RESEARCH.md'
CAN=(CJ,IV,EP,TP,LG,RB)
REND=('render_research_views','render_claim_registry','render_appendix_a','render_manuscript_scope',
      'render_bibliography','render_results','render_status')
GEN=('docs/corpus_atlas.md','record/scientific_dependencies.json','record/scientific_dependency_graph.md',
 'record/claim_registry.md','manuscript/appendix_a_claim_index.tex','manuscript/appendix_c_scope_concordance.tex',
 'manuscript/registry_snapshot.tex','record/manuscript_coverage.json','literature/references.bib','RESULTS.md',
 'STATUS.md','mathematics/results.md','README.md','README.ru.md','manuscript/README.md')
META=('id','title','state','ledger_status','boundary','evidence','verifiers','formalization')
LINKS=('evidence','verifiers','formalization')
COL=('id','title','state','ledger_status','source','dependencies','dependency_scope','external_dependencies',
     'evidence','verifiers','formalization','manuscript','proof_dependencies','boundary')
LS={'dependencies','external_dependencies','evidence','verifiers','formalization','manuscript','proof_dependencies'}
IK={'methods','spof','other_weaknesses','risk_reassessment'}
def check(b,s):
    if not b: raise ValueError(s)
def js(o): return (json.dumps(o,ensure_ascii=False,indent=2)+'\n').encode()
def git(r,*a): return sp.check_output(['git','-C',str(r),*a])
def sha(b): return hashlib.sha256(b).hexdigest()
def blob(b): return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def txt(x): return isinstance(x,str) and x.strip()==x and bool(x) and '\n' not in x and '\r' not in x
def strs(x): return isinstance(x,list) and all(txt(v) for v in x) and len(x)==len(set(x))
def path_ok(r,p):
    check(txt(p) and not p.startswith('/') and '\\' not in p and str(PurePosixPath(p))==p
          and '..' not in PurePosixPath(p).parts,'invalid path: '+str(p))
    q=r/p
    check(q.resolve().is_relative_to(r) and q.is_file() and q.resolve()==q,'missing or indirect file: '+p)
def fields(d,required,allowed=None):
    check(isinstance(d,dict) and set(required)<=set(d) and set(d)<=set(allowed or required),
          'unexpected/missing keys: expected '+str(sorted(required))+' got '+str(list(d) if isinstance(d,dict) else type(d)))
def atomic(p,b):
    f=tempfile.NamedTemporaryFile(dir=p.parent,prefix='.bgs-newrows-',delete=False)
    try:
        with f:
            os.fchmod(f.fileno(),p.stat().st_mode & 0o777)
            f.write(b)
        os.replace(f.name,p)
    finally:
        if os.path.exists(f.name): os.unlink(f.name)
def prep(root,spec):
    r=root.resolve()
    fields(spec,{'base_commit','base_tree','date','title','entries'}, {'base_commit','base_tree','date','title','entries','reserved_ids'})
    for k,target in [('base_commit','HEAD'),('base_tree','HEAD^{tree}')]:
        check(re.fullmatch('[a-f0-9]{40}',spec[k]) and git(r,'rev-parse',target).decode().strip()==spec[k],k+' mismatch')
    check((r/'.git').is_file(), 'use a separate worktree, not the primary checkout')
    branch=git(r,'rev-parse','--abbrev-ref','HEAD').decode().strip()
    check(branch not in ('main','master'),'never assemble on main/master')
    date=datetime.date.fromisoformat(spec['date']).isoformat(); check(date==spec['date'] and txt(spec['title']),'invalid date/title')
    check(isinstance(spec['entries'],list) and spec['entries'],'empty packet')
    for p in CAN+GEN:
        path_ok(r,p)
    # Never overwrite pre-existing uncommitted changes, including staged versions.
    dirty=git(r,'status','--porcelain=v1','--untracked-files=no','--',*(CAN+GEN)).decode()
    check(not dirty, 'metadata/generated paths already dirty; assemble from clean base: '+dirty)
    old={p:(r/p).read_bytes() for p in CAN}; data={p:json.loads(old[p]) for p in (CJ,IV,EP,TP)}
    C,I,E,T=[data[p] for p in (CJ,IV,EP,TP)]
    check([x['schema'] for x in (C,I,E,T)]==['bgs-claims-v1','bgs-claim-verification-inventory-v1','bgs-follow-on-claim-epoch-v1','bgs-mathematics-topics-v1'],'schema drift')
    check(I['source_blob_sha']==blob(old[CJ]),'stale verification inventory at base')
    prior={x['id'] for x in C['claims']}
    check(prior=={x['id'] for x in I['claims']} and len(prior)==len(C['claims'])==len(I['claims']),'registry/inventory mismatch')
    all_epoch={x['id'] for x in E['after_wave3']}
    ids=[x['id'] for x in spec['entries']]; reserve=spec.get('reserved_ids',[])
    check(strs(ids) and strs(reserve) and not (set(ids+reserve)&(prior|all_epoch)) and not(set(ids)&set(reserve)),'IDs duplicate or already registered')
    tag='BGS-TRACE-'
    check(all(re.fullmatch(r'BGS-TRACE-[1-9]\d{3}',i) for i in ids+reserve),'new IDs must be four-digit TRACE IDs')
    last=max(int(x[len(tag):]) for x in prior if x.startswith(tag))
    check(reserve+ids==[tag+str(i) for i in range(last+1,last+1+len(ids)+len(reserve))],'IDs must follow actual frontier with exact reserved_ids')
    ext=json.loads((r/'literature/external_dependencies.json').read_bytes())
    # Repository contract key is dependencies; do not silently accept a changed schema.
    sets=[{e['id'] for e in v} for v in ext.values() if isinstance(v,list) and v and
          all(isinstance(e,dict) and isinstance(e.get('id'),str) and e['id'].startswith('EXT-') for e in v)]
    check(len(sets)==1,'ambiguous or missing EXT contract list'); exts=sets[0]
    prior_states={x['state'] for x in C['claims']}; available=set(prior); ledger={p:[] for p in (LG,RB)}
    for entry in spec['entries']:
        fields(entry,set(COL)|{'inventory','topic','disposition','review'})
        c={k:entry[k] for k in COL}; i=c['id']
        for k,v in c.items(): check(strs(v) if k in LS else txt(v),i+' malformed '+k)
        check(c['state'] in prior_states and c['source']==f'mathematics/fixed-map/registration_trace_{i.rsplit("-",1)[1]}.md',i+' state or source invalid')
        check(set(c['dependencies'])<=available,i+' forward, missing, or self dependency')
        check(set(c['external_dependencies'])<=exts,i+' new EXT contract requires separate explicit registration')
        for p in [c['source'],entry['review'],*c['proof_dependencies'],*c['manuscript'],*sum((c[k] for k in LINKS),[])]: path_ok(r,p)
        check(c['proof_dependencies'] and c['manuscript'] and txt(entry['disposition']),i+' missing proof/chapter/disposition')
        wrapper=(r/c['source']).read_text(); check(i in wrapper,i+' absent from wrapper')
        check(any(i in (r/p).read_text() for p in c['manuscript']),i+' absent from full article chapter(s)')
        inv=entry['inventory'];fields(inv,IK)
        check(strs(inv['methods']) and set(inv['methods'])<=set(I['method_enumeration']) and txt(inv['spof']) and
              strs(inv['other_weaknesses']) and txt(inv['risk_reassessment']),i+' invalid reviewed inventory classification')
        un=c['state']=='open' or not any(c[k] for k in LINKS)
        check((inv['methods']==['unevidenced'])==un and (un or (('lean_formalization' in inv['methods'])==bool(c['formalization']))),i+' methods/links inconsistency')
        topic=entry['topic'];check(topic in T['topics'],i+' unknown topic')
        for p in [*c['proof_dependencies'],c['source']]:
            if p not in T['topics'][topic]: T['topics'][topic].append(p)
        C['claims'].append(c); I['claims'].append({**{k:c[k] for k in META},'receipt_counts':{k:len(c[k]) for k in LINKS},
            'methods':inv['methods'],'unevidenced':un,**{k:inv[k] for k in ('spof','other_weaknesses','risk_reassessment')}})
        E['after_wave3'].append({k:c[k] for k in ('id','state','source')}|{'disposition':entry['disposition'],'review':entry['review']})
        for dest,prefix in [(LG,'../'),(RB,'')]:
            label=c['title'].replace('[',r'\[').replace(']',r'\]')
            ledger[dest].append(f'**{i} ({c["state"]}):** [{label}]({prefix}{c["source"]}). {c["boundary"]}')
        available.add(i)
    for o,k in [(C,'updated'),(I,'last_reconciled'),(T,'updated')]:
        check(date>=o.get(k,'0001-01-01'),'date predates registry');o[k]=date
    out={p:js(data[p]) for p in (CJ,EP,TP)}; I['source_blob_sha']=blob(out[CJ]);out[IV]=js(I)
    for p in (LG,RB):
        head,sep,tail=old[p].decode().partition('\n\n')
        check(head.startswith('# ') and sep and all(not re.search(r'(?<!\w)'+re.escape(i)+r'(?!\d)',tail) for i in ids),p+' already mentions new ID or bad header')
        out[p]=(head+sep+'## '+date+': '+spec['title']+'\n\n'+'\n\n'.join(ledger[p])+'\n\n'+tail).encode()
    return r,old,out
def main():
    a=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('--root',required=True,type=Path);a.add_argument('--input',required=True,type=Path)
    a.add_argument('--apply',action='store_true');a.add_argument('--preflight',type=Path)
    op=a.parse_args(); check(not op.preflight or op.apply,'--preflight requires --apply')
    spec=json.loads(op.input.read_bytes());r,old,out=prep(op.root,spec)
    plan={'mode':'apply' if op.apply else 'plan','base':spec['base_commit'],'ids':[e['id'] for e in spec['entries']],
          'reserved_not_created':spec.get('reserved_ids',[]),'planned_canonical_sha256':{k:sha(v) for k,v in out.items()}}
    print(json.dumps(plan,indent=2),flush=True)
    if not op.apply: return
    check(all((r/p).read_bytes()==v for p,v in old.items()),'concurrent edit before write')
    # No automatic rollback: it could overwrite concurrent user edits. Failure => leave isolated candidate for inspection, no commit.
    for p,b in out.items():
        check((r/p).read_bytes()==old[p],'concurrent edit: '+p);atomic(r/p,b)
    def run(script,*args): sp.run([sys.executable,'-B',f'computations/maintenance/{script}.py',*args],cwd=r,check=True)
    run('reconcile_claim_inventory','--check')
    for script in REND: run(script,*(['--root',str(r)] if script=='render_research_views' else []))
    for script in REND: run(script,'--check')
    if op.preflight: run('registry_preflight','--root',str(r),'--output-dir',str(op.preflight.resolve()))
    print('Canonical and render steps completed; all independent gates, strict PDF and exact SHA release review remain separate.')
if __name__=='__main__':
    try: main()
    except (ValueError,TypeError,KeyError,OSError,sp.SubprocessError) as e:
        print('registry assembly stopped:',e,file=sys.stderr);sys.exit(1)
