if not __debug__:raise RuntimeError('nonoptimized only')
from pathlib import Path
import json,hashlib
M=Path('/tmp/legacy-spectrum-fast')
ROOT=Path('/tmp/bgs-audit-main/computations/verification/lineJ')
J=Path('/tmp/legacy-recheck223');S=Path('/workspace/scratch/c12a6acdc42e/bgs-fast-spectrum')
def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        while x:=f.read(1<<20):h.update(x)
    return h.hexdigest()
tight=json.load(open(M/'tightened_existing.json'))
builders={}
for old in sorted((ROOT/'data/cert').glob('[VE]_*.json')):
    name=old.stem; pre=J/name if name=='V_2_s4' else S/name
    a=json.load(open(old));b=json.load(open(str(pre)+'.json'))
    builders[name]={'original_source':'computations/verification/lineJ/code/certG_build_sector.py',
                    'original_argv':a['provenance']['argv'],'BGS_SECTOR':a['provenance']['sector'],
                    'fresh_metadata_sha256':sha(str(pre)+'.json'),'fresh_trace_norm':b['trace_norm'],
                    'classes':b['classes'],'D':b['D'],
                    'delta1':b['delta1'],'delta2':b['delta2'],'Delta':b['Delta'],'Xnorm':b['Xnorm'],
                    'fresh_provenance':b['provenance']}
    if a['trace_norm']!=b['trace_norm']:raise RuntimeError('trace norm mismatch')
recs={}
for old in sorted((ROOT/'logs/cert').glob('*.json')):
    typ=old.stem.rsplit('_',1)[-1]
    if typ not in ('rest','dom','disc'):continue
    key=old.stem;name,b0=key.rsplit('_b',1);b=int(b0.split('_')[0])
    fresh=(J/(typ+'.json')) if name=='V_2_s4' and b==1 and typ!='rest' else M/f'actual_trace223_{key}.json'
    a=json.load(open(old));d=json.load(open(fresh));prov=d['provenance']
    cert=d if typ=='rest' else d['best']
    if not cert['certified']:raise RuntimeError('missing strict cert '+key)
    fkey='F_R2' if typ=='rest' else 'F'
    recs[key]={'kind':typ,'family':name,'sector':b,'class':builders[name]['classes'][str(b)],
               'original_cert_argv':a['provenance']['argv'],'fresh_result_name':str(fresh.name),
               'fresh_result_sha256':sha(fresh),'original_mid_sha256':a['provenance']['mid_sha256'],'fresh_mid_sha256':prov['mid_sha256'],
               'original_rad_sha256':a['provenance']['rad_sha256'],'fresh_rad_sha256':prov['rad_sha256'],
               'fresh_build_json_sha256':prov['build_json_sha256'],'strict_F_upper':cert[fkey],
               'fresh_provenance':prov}
    if typ=='rest':
        recs[key].update(p=d['p'],R=d['R'],strict_F_str=d['F_R2_str'],tight_R=tight[key]['R'],tight_p=tight[key]['p'],tight_F_str=tight[key]['F_str'])
    else:
        recs[key].update(best=cert)
from collections import Counter
if Counter(v['kind'] for v in recs.values())!=Counter(rest=122,dom=6,disc=6):raise RuntimeError('census mismatch')
source_hashes={p.name:sha(p) for p in [J/n for n in ('certG_build_sector.py','gstates_sector.py','law.py','gstates.py','rig_dom3b.py','rig_disc.py')]+[M/n for n in ('rest_dyadic.py','redecide_rational.py','redecide_tight_rational.py','check_count_disc.py','tightened_225_fresh_check.py','tighten_existing.py')]}
r=dict(schema='fresh-historical-lineJ-certificate-manifest-v1',census={'rest':122,'dom':6,'disc':6},
       independent_scope='All134 fresh actual matrix certs, all six count3 and all six disc1 radius1e-7, registered common radii and separately selected tighter radii for finite TRACE225 table. Classical IEEE non-Strassen premise.',
       source_sha256=source_hashes,builders=builders,certificates=recs)
(M/'trace223_full_manifest.json').write_text(json.dumps(r,indent=2))
print('manifest',len(recs),'certificates',len(builders),'families',sha(M/'trace223_full_manifest.json'))
