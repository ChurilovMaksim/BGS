#!/usr/bin/env python3
"""Build a NEW four-file metadata overlay outside the BGS checkout; never edit it.
First run plan_external_impact.py on final assembled registry > plan.json.
Input role JSON: {EXT_ID:{new_direct_claim_ID:"Reviewed specific use and boundary."}}.
Require exact current plan, cache, source registry identities, & explicit roles;
all removals or new EXT contracts refuse. The caller reviews and copies the
four resulting files to its candidate, then runs the maintained audit with
--self-test. Historical material is retained at its original path and intact.
"""
import argparse,copy,datetime,hashlib,importlib.util,json,re,subprocess as sp,sys
from collections import defaultdict,deque
from pathlib import Path
def ok(x,m):
    if not x: raise ValueError(m)
def h(x):return hashlib.sha256(x).hexdigest()
def dump(x):return (json.dumps(x,ensure_ascii=False,indent=2)+'\n').encode()
def read(r,p):
    q=r/p;ok(q.resolve().is_relative_to(r) and q.resolve()==q,'unsafe path '+str(q));return q.read_bytes()
def main():
    a=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
    for k in ['root','plan','direct-roles','out']:a.add_argument('--'+k,type=Path,required=True)
    for k in ['date','key','packet','plan-sha256']:a.add_argument('--'+k,required=True)
    x=a.parse_args();r=x.root.resolve();out=x.out.resolve();key=x.key
    ok(re.fullmatch('[a-z][a-z0-9_]{2,100}',key),'bad key')
    ok(re.fullmatch('evidence/research/[a-z][a-z0-9_]+',x.packet),'bad packet path')
    ok(datetime.date.fromisoformat(x.date).isoformat()==x.date,'bad date')
    ok(not out.exists() and not out.is_relative_to(r),'use a nonexistent output directory outside repository')
    planraw=x.plan.read_bytes();p=json.loads(planraw);ok(h(planraw)==x.plan_sha256,'plan SHA mismatch')
    script=Path(__file__).with_name('plan_external_impact.py')
    replan=sp.check_output([sys.executable,'-B',str(script),'--root',str(r)])
    ok(planraw==replan,'plan is stale or not exact output of planner')
    raw_claims=read(r,'record/claims.json');cr=json.loads(raw_claims); rows=cr['claims']
    ok(h(raw_claims)==p['registry_sha256'],'registry SHA mismatch')
    pointerpath='literature/metadata_audit.json';ptr=json.loads(read(r,pointerpath));raw=read(r,ptr['cache'])
    ok(h(raw)==p['prior_cache_sha256']==read(r,ptr['digest']).decode().split()[0],'parent cache SHA mismatch')
    cpp='literature/external_dependencies.json';contracts=read(r,cpp)
    base_blob=sp.check_output(['git','-C',str(r),'rev-parse','HEAD:'+cpp]).decode().strip()
    ok(hashlib.sha1(b'blob '+str(len(contracts)).encode()+b'\0'+contracts).hexdigest()==base_blob,'external contracts themselves changed; require separate full source review')
    old=json.loads(raw);rv=json.loads(contracts)
    validator=r/'computations/verification/bibliographic_metadata_audit.py'
    module=importlib.util.spec_from_file_location('bgs_validate_metadata',validator);v=importlib.util.module_from_spec(module);module.loader.exec_module(v)
    ok(not v.validate(rv,old),'baseline identity/coverage discrepancy')
    ok(old['schema']=='bgs-bibliographic-metadata-audit-v1' and ptr['schema']=='bgs-metadata-audit-pointer-v1','schema mismatch')
    diffs=p['changed'];ok(len(diffs)==p['changed_count'] and len(old['records'])==p['prior_sources'],'census mismatch')
    ok(diffs and all(not e['remove_direct'] and not e['remove_transitive'] for e in diffs),'not an append-only nonempty impact')
    direct={e['id']:set(e['add_direct']) for e in diffs if e['add_direct']}
    roles=json.loads(x.direct_roles.read_bytes())
    ok(set(roles)==set(direct) and all(isinstance(roles[i],dict) and set(roles[i])==v for i,v in direct.items()),'explicit per-application notes must match every new direct edge and no others')
    for d in roles.values():
        for note in d.values():ok(isinstance(note,str) and len(note.strip())>=25 and '\n' not in note,'missing substantive direct application note')
    cachepath='evidence/source_metadata/registry_metadata_'+x.date.replace('-','')+'_'+key+'.json'
    digestpath=cachepath[:-5]+'.sha256';reviewpath=x.packet+'/metadata_reconciliation.md'
    for z in [cachepath,digestpath,reviewpath]:ok(not (r/z).exists(),'new overlay would overwrite a path: '+z)
    note=['# Source and dependency-impact reconciliation','',f'Graph review date: {x.date}. The {len(old["records"])} inherited source contracts and all accepted bibliography fields and prior source observations are unchanged. Only claim graph impact lists and this explicit supplement change. No new external theorem or proof status is created.','',
          f'- Prior cache: \x60{ptr["cache"]}\x60; SHA256 \x60{h(raw)}\x60.',f'- Claim registry SHA256: \x60{h(raw_claims)}\x60.',f'- Exact impact plan SHA256: \x60{x.plan_sha256}\x60.',f'- Affected external IDs: {len(diffs)}. No previous impact removed.','',
          '## New direct uses and their limits','']
    new=copy.deepcopy(old);by={z['id']:z for z in new['records']};claim={z['id']:z for z in rows};detail=[]
    for i,rs in roles.items():
        rec=by[i];loc=rec['accepted_registry_fields']['locator']
        for c,why in rs.items():note.append(f'- {i} → {c}. {why} Prior contract locator: {loc}')
    note+=['','## Exact induced paths','',
           'One shortest registered prerequisite path for every newly inherited application. The last claim has a direct source edge; an inherited path does not assert an independent new use.','']
    for d in diffs:
        i=d['id'];rec=by[i];prior_d=rec['direct_claim_dependencies'];prior_t=rec['transitive_claim_dependencies']
        ds=set(prior_d)|set(d['add_direct']);ts=set(prior_t)|set(d['add_transitive'])
        rec['direct_claim_dependencies']=sorted(ds);rec['transitive_claim_dependencies']=sorted(ts);paths={}
        # Reverse multi-source BFS. Tie-breaking determined by sorted claim IDs.
        rev=defaultdict(list)
        for c in sorted(claim):
            for par in claim[c].get('dependencies',[]):rev[par].append(c)
        prev={c:None for c in ds};q=deque(sorted(ds))
        while q:
            par=q.popleft()
            for c in rev[par]:
                if c not in prev:prev[c]=par;q.append(c)
        ok(set(prev)-ds==ts,'computed closure mismatch: '+i)
        for c in d['add_transitive']:
            chain=[c]
            while prev[chain[-1]] is not None:chain.append(prev[chain[-1]])
            paths[c]=chain;note.append('- '+i+': '+' → '.join(chain)+'.')
        detail.append(dict(id=i,new_direct=d['add_direct'],new_indirect=d['add_transitive'],paths=paths))
    new['checked_on']=x.date;new['scope']=f'Graph impact extension for {len(diffs)} of {len(old["records"])} unchanged registered sources; no new identity, historical scope, or status inferred.'
    new['previous_review']=old.get('current_review',ptr['review']);new['current_review']=reviewpath
    name='supplemental_editorial_'+key+'_impact';ok(name not in new,'duplicate supplemental key')
    new[name]=dict(scope=new['scope'],previous_cache=ptr['cache'],previous_cache_sha256=h(raw),registry_sha256=h(raw_claims),plan_sha256=x.plan_sha256,changed=detail,direct_application_notes=roles)
    ok(not v.validate(rv,new),'proposed cache fails original validator')
    for oldrow,newrow in zip(old['records'],new['records']):
        ok(all(oldrow[k]==newrow[k] for k in oldrow if k not in ('direct_claim_dependencies','transitive_claim_dependencies')),'unexpected historical record mutation')
    nb=dump(new);pp=ptr|dict(cache=cachepath,digest=digestpath,review=reviewpath)
    files={cachepath:nb,digestpath:(h(nb)+'  '+Path(cachepath).name+'\n').encode(),
           reviewpath:('\n'.join(note)+'\n').encode(),pointerpath:dump(pp)}
    out.mkdir(parents=True,exist_ok=False)
    for k,b in files.items():
        f=out/k;f.parent.mkdir(parents=True,exist_ok=True)
        with f.open('xb') as z:z.write(b)
    print(json.dumps({'scope':'candidate overlay only, no checkout edits','paths_sha256':{k:h(b) for k,b in files.items()},'contracts':len(old['records']),'changed':len(diffs)},indent=2))
if __name__=='__main__':
    try:main()
    except (ValueError,TypeError,KeyError,OSError,sp.SubprocessError) as e:
        print('external overlay refused:',e,file=sys.stderr);sys.exit(1)
