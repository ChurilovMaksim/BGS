"""Nonpublishing minimal fixture, intentionally not a BGS registry or scientific test."""
import copy, importlib.util, json, os, subprocess as S, tempfile, sys
from pathlib import Path
src=Path(__file__).with_name('assemble_registry.py')
sp=importlib.util.spec_from_file_location('reg',src); mod=importlib.util.module_from_spec(sp); sp.loader.exec_module(mod)
def write(r,p,data):
    q=r/p;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(data if isinstance(data,bytes) else data.encode())
def test():
    with tempfile.TemporaryDirectory() as d:
        r=Path(d)/'base';r.mkdir(); w=Path(d)/'candidate'
        def git(base,*args): return S.check_output(['git','-C',str(base),*args],stderr=S.DEVNULL).decode().strip()
        git(r,'init','-q','-b','main');git(r,'config','user.name','Local Fixture');git(r,'config','user.email','fixture@invalid')
        for p in mod.CAN+mod.GEN: write(r,p,'fixture\n')
        prev={'id':'BGS-TRACE-2629','state':'proved'}
        cj=mod.js({'schema':'bgs-claims-v1','updated':'2026-12-31','claims':[prev]})
        write(r,mod.CJ,cj); write(r,mod.IV,mod.js({'schema':'bgs-claim-verification-inventory-v1','source_blob_sha':mod.blob(cj),'method_enumeration':['analytic_proof'],'claims':[prev]}))
        write(r,mod.EP,mod.js({'schema':'bgs-follow-on-claim-epoch-v1','after_wave3':[prev]}));write(r,mod.TP,mod.js({'schema':'bgs-mathematics-topics-v1','updated':'2026-12-31','topics':{'fixed-map':[]}}))
        write(r,mod.LG,'# Claim ledger\n\nEarlier records\n');write(r,mod.RB,'# Research brief\n\nEarlier brief\n')
        write(r,'literature/external_dependencies.json','{"dependencies":[{"id":"EXT-FIXTURE"}]}')
        git(r,'add','.');git(r,'commit','-qm','Minimal isolated test fixture');git(r,'worktree','add','-qb','candidate',str(w),'HEAD')
        rid='BGS-TRACE-2634'; proof='mathematics/fixed-map/proof.md'; source='mathematics/fixed-map/registration_trace_2634.md';chapter='manuscript/unified_sections/new.tex';review='evidence/review.md'
        for p in [source,chapter,proof,review]:write(w,p,rid+' synthetic fixture, not a result.\n')
        ent=dict(id=rid,title='Synthetic fixture',state='proved',ledger_status='SYNTHETIC',source=source,dependencies=[prev['id']],dependency_scope='Example',external_dependencies=['EXT-FIXTURE'],evidence=[review],verifiers=[],formalization=[],manuscript=[chapter],proof_dependencies=[proof],boundary='Not a scientific test.',
         inventory=dict(methods=['analytic_proof'],spof='fixture',other_weaknesses=[],risk_reassessment='fixture'),topic='fixed-map',disposition='Fixture only.',review=review)
        s=dict(base_commit=git(w,'rev-parse','HEAD'),base_tree=git(w,'rev-parse','HEAD^{tree}'),date='2027-01-01',title='Synthetic',reserved_ids=['BGS-TRACE-'+str(n) for n in range(2630,2634)],entries=[ent])
        _,old,out=mod.prep(w,s)
        assert mod.blob(out[mod.CJ])==json.loads(out[mod.IV])['source_blob_sha']
        assert len(json.loads(out[mod.CJ])['claims'])==2 and all(rid not in old[p].decode() for p in mod.CAN)
        assert '(../mathematics/' in out[mod.LG].decode() and '](mathematics/' in out[mod.RB].decode()
        assert all((w/p).read_bytes()==v for p,v in old.items())
        trials=0
        def fail(f):
            nonlocal trials
            try: f()
            except ValueError: trials+=1;return
            raise AssertionError('unaccepted mutation passed')
        def alteration(fn):
            new=copy.deepcopy(s);fn(new);return lambda:mod.prep(w,new)
        for f in [lambda x:x.update(base_commit='0'*40),lambda x:x.update(base_tree='0'*40),
                  lambda x:x.update(reserved_ids=[]),lambda x:x['entries'][0].update(id=prev['id']),
                  lambda x:x['entries'][0].update(dependencies=[rid]),lambda x:x['entries'][0].update(external_dependencies=['EXT-ABSENT']),
                  lambda x:x['entries'][0].update(proof_dependencies=['../outside']),lambda x:x['entries'][0].update(topic='absent'),
                  lambda x:x['entries'][0]['inventory'].update(methods=['unknown']),lambda x:x['entries'][0].pop('boundary'),
                  lambda x:x['entries'][0].update(review='absent.md')]:
            fail(alteration(f))
        fail(lambda:mod.prep(r,s))
        write(w,mod.RB,'# New unsaved note\n\n');fail(lambda:mod.prep(w,s))
        print(json.dumps({'scope':'synthetic dry-run only; no real checkout touched','positive_plans':1,'adversarial_rejections':trials,'status':'PASS'}))
if __name__=='__main__':test()
