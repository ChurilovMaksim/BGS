"""Role-qualified, append-only PDF-source use of the already registered factorization."""
from copy import deepcopy
from collections import defaultdict
ID='EXT-DR-2009'; TARGETS=('BGS-TRACE-1856','BGS-TRACE-1859')
def changed_registry(reg,rows,M):
    old=deepcopy(reg)
    x=next(z for z in reg['dependencies'] if z['id']==ID)
    assert x['identifier']=='arXiv:0903.3639v1' and x['dependency_role']=='proof_input_with_internal_reproof' and x.get('additional_uses') is None
    assert x['project_sources']==['mathematics/pell/pell_sharp_orbit_coercivity.md'] and 'scalar' in x['locator']
    for k in ('title','authors','identifier','pinned_version'): assert x[k]
    x['additional_uses']=[]
    for cid,role,note in [(TARGETS[0],'load-bearing square-matrix right outer factor with normalized uniqueness','Uniformly positive finite square-matrix Laurent polynomials have a right outer analytic polynomial factor of the same degree bound. Normalization at zero provides uniqueness. Continuity for this bounded finite tuple and its native fixed-point transfer are established internally; the matrix factorization is not reproved.'),(TARGETS[1],'load-bearing finite semidefinite square-matrix right factor; no uniqueness dependence','A normalized finite positive matrix-weighted rotation polynomial has a square right analytic factor with the original degree bound; semidefinite data may also follow by fixed-dimensional compactness after strict-positive approximation. No robust continuous factor selector is required at arbitrary horizons.')]:
        r=next(z for z in rows if z['id']==cid);assert r['source'].startswith(M) and ID in r['external_dependencies']
        x['additional_uses'].append({'claim':cid,'source':r['source'],'role':role,'locator':'Section 2, Theorem 2.1, printed p.4; proof pp.4–7; normalized uniqueness in the following remark on printed p.7.','scope':note,'checked_on':'2026-12-27'})
        x['project_sources'].append(r['source'])
    x['locator']+=' (historical scalar use); separately Section 2, Theorem 2.1, printed p.4, proof pp.4–7 and normalized uniqueness after the proof on p.7 (new finite square-matrix uses)'
    x['dependency_role']='Historical scalar proof input with internal reproof; separately a load-bearing external matrix factorization for the specified new uses, without internal reproof'
    x['mapping']+=' New operator applications and their distinct hypotheses and roles are specified under additional_uses. The scalar argument is not used as a proof of matrix factorization.'
    x['checked_on']='2026-12-27';reg['updated']='2026-12-27'
    assert all(a==b for a,b in zip(old['dependencies'],reg['dependencies']) if a['id']!=ID)
    return reg
def reviewed_cache(cache,reg,oldclaims,allr,ids,sha,reviewpath):
    act={z['id']:z for z in reg['dependencies']};current={z['id']:z for z in cache['records']};assert set(act)==set(current)
    rev=defaultdict(set)
    for k,r in allr.items():
        for j in r['dependencies']:rev[j].add(k)
    touches={}
    fields=('title','authors','identifier','pinned_version','locator','dependency_role','mapping','project_sources','additional_uses')
    for key,r in current.items():
        olddirect={i for i,z in oldclaims.items() if key in z.get('external_dependencies',[])};assert set(r['direct_claim_dependencies'])==olddirect
        newdirect={i for i,z in allr.items() if key in z.get('external_dependencies',[])};assert newdirect-olddirect==(set(TARGETS) if key==ID else set())
        if key==ID:
            assert r['source_observations']['primary_text_check']['pdf_sha256']=='2460c366cf8972546c8db0b606f82d904abc38b795ca1933ea34ee6dc1c3969e' and olddirect==set()
            x=act[key];r['checked_on']='2026-12-27';r['accepted_registry_fields']={f:deepcopy(x.get(f)) for f in fields};r['project_sources']=x['project_sources']
            r['additional_matrix_application_review']={'scope':'External finite square-matrix theorem, not an internal reproof; no new bibliographic identity. Historical scalar observation is unchanged.','reviewed_primary_text':'https://arxiv.org/pdf/0903.3639v1','statement_locator':'Section 2 Theorem 2.1, printed page 4; proof pages 4–7; uniqueness remark page 7','additional_uses':deepcopy(x['additional_uses']),'primary_comparison_note':reviewpath,'primary_comparison_sha256':sha,'reviewed_on':'2026-12-27'}
            r['application_review']+=' New square-matrix applications are separately scoped under additional_matrix_application_review and retain their external load-bearing role.'
            r['direct_claim_dependencies']=sorted(newdirect)
        else:
            assert all(r['accepted_registry_fields'].get(k)==act[key].get(k) for k in fields)
        before=set(r['transitive_claim_dependencies']);seen=set(newdirect);todo=list(seen)
        while todo:
            for n in rev[todo.pop()]-seen:todo.append(n);seen.add(n)
        tr=seen-newdirect;assert before<=tr and tr-before<=ids
        if key==ID:assert tr-before=={'BGS-TRACE-1857','BGS-TRACE-1858'}
        if tr!=before:r['transitive_claim_dependencies']=sorted(tr)
        if tr!=before or newdirect!=olddirect:touches[key]={'direct':sorted(newdirect-olddirect),'transitive':sorted(tr-before)}
    return touches
