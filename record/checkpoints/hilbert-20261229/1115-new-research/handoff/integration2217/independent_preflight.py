from pathlib import Path
import json,subprocess,hashlib,difflib,collections
j=lambda p: json.loads(Path(p).read_bytes()); g=lambda *c:subprocess.check_output(['git',*c])
BASE='5ed9d233ae028fa7799b6c011124ff503b5b07a9'; old=lambda p:json.loads(g('show',BASE+':'+p));h=lambda b:hashlib.sha256(b).hexdigest();H=Path('/workspace/shared/hilbert/dec29');P=Path('evidence/research/hilbert_2209_2217_20261229');rsel=j(H/'handoff/next_packet_2209_2217_selected.json');r0=old('record/claims.json')['claims'];r1=j('record/claims.json')['claims'];assert len(r0)==2145 and len(r1)==2154 and r1[:2145]==r0
a=j(P/'MANIFEST.json')['assets'];nassets=0;edits=[];exam={s['id']:s for s in r1}; nids={x['id'] for x in r1[2145:]}
assert nids=={f'BGS-TRACE-{k}' for k in rsel} and len(exam)==2154
for k,z in rsel.items():
 v=exam['BGS-TRACE-'+k]; assert (v['title'],v['dependencies'],v['external_dependencies'])==(z['title'],z['dependencies'],z['externals'])
 for typ in ('proofs','audits','verifiers','formalization','receipts','independent_controls'):
  assert len(z[typ])==len(a[k][typ])
  for x,y in zip(z[typ],a[k][typ]):
   f1=(H/x['path']).read_bytes();f2=Path(y['path']).read_bytes();assert h(f1)==x['sha256']==y.get('original_sha256',y['sha256']) and h(f2)==y['sha256']
   if f1!=f2:
    assert not typ=='proofs' and Path(y['original_path']).read_bytes()==f1
    edits.append((k,typ,list(difflib.unified_diff(f1.decode().splitlines(),f2.decode().splitlines(),n=1))))
   nassets+=1
dep={x['id']:x['dependencies'] for x in r1};cached={}
def close(c,visited):
 assert c not in visited,(c,visited)
 if c not in cached:cached[c]=set().union(*(close(i,visited|{c})|{i} for i in dep[c]))
 return cached[c]
for c in nids:close(c,set())
def lhs(z,skip):return {k:v for k,v in z.items() if k not in skip}
ap='literature/external_dependencies.json'; bo=old(ap)['dependencies'];bn=j(ap)['dependencies'];assert bn[:len(bo)]==bo and len(bn)==len(bo)+2
ec='literature/metadata_audit.json';mo=old(old(ec)['cache'])['records'];mn=j(j(ec)['cache'])['records'];assert len(mo)==168 and len(mn)==170
direct='direct_claim_dependencies';trans='transitive_claim_dependencies';prev={x['id']:x for x in mo};pc=[0,0]
for x in mn:
 eid=x['id'];o=prev.get(eid,{direct:[],trans:[]}); 
 if eid in prev:assert lhs(x,{direct,trans})==lhs(o,{direct,trans})
 dex={i for i in nids if eid in exam[i]['external_dependencies']}; trex={i for i in nids if any(eid in exam[t]['external_dependencies'] for t in close(i,set()))}-dex
 for idt,(field,expected) in enumerate(((direct,dex),(trans,trex))):
  assert len(x[field])==len(set(x[field]))
  assert set(x[field])-nids==set(o[field]) and set(x[field])&nids==expected,(eid,field)
  pc[idt]+=len(expected)
local=Path('/workspace/scratch/dc3084d96c94/bgs-source-review-dec29');files={h(f.read_bytes()):f for f in local.iterdir() if f.is_file()};metaext=j(H/'handoff/next_external_2209_2216.json');source={}
def page(pdf):
 info=subprocess.check_output(['pdfinfo',pdf]).decode().splitlines();return next(int(i.split(':')[-1]) for i in info if i.startswith('Pages:'))
for x in mn[-2:]:
 eid=x['id'];o=x['source_observations'];file=files[o['response_sha256']];loc=metaext[eid]['locator'].replace('pp.1,8','pp.2,8');assert o['locator']==loc
 # Source observations are raw PDF bytes; read exact cited pages, including page numbers.
 assert file.suffix.lower()=='.pdf'; count=page(file)
 pdf_text=subprocess.check_output(['pdftotext','-layout',file,'-']).decode().split(chr(12))
 if 'RAINS' in eid:
  assert 'Theorem 1.1.' in pdf_text[1] and 'increasing' in pdf_text[1] and count>=2
  source[eid]=dict(sha256=o['response_sha256'],pages=count,locators=[2])
 else:
  assert 'Theorem 15.' in pdf_text[10] and 'Corollary 17.' in pdf_text[12] and count==14
  source[eid]=dict(sha256=o['response_sha256'],pages=count,locators=[11,13])
refs={'Rains primary PDF':[2],'Meckes primary PDF':[11,13]}; leanpath='formalization/Bgs.lean'; oldimports=g('show',BASE+':'+leanpath).decode().splitlines();newimports=Path(leanpath).read_text().splitlines()
imports=collections.Counter()
for k,x in a.items():
 for f in x['formalization']:
  nm='import Bgs.'+Path(f['path']).stem;assert newimports.count(nm)==1 and oldimports.count(nm)==0;imports[nm]+=1
assert len(imports)==11 and all(n==1 for n in imports.values())
pins=j(P/'external_contract_pins.json');assert len(pins)==2
for d in bn[-2:]:
 canon={k:v for k,v in d.items() if k!='metadata_audit'}
 assert pins[d['id']]==h(json.dumps(canon,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode())
for p in ['formalization/Bgs.lean','manuscript/BGS_unified.tex']:
 oldlines=g('show',BASE+':'+p).decode().splitlines();newlines=Path(p).read_text().splitlines();assert [t for t in newlines if t in oldlines]==oldlines
v={'base':BASE,'frozen_manifest_sha256':h((H/'handoff/next_packet_2209_2217_selected.json').read_bytes()),'original_assets_checked':nassets,'canonical_differences':edits,'equation_locators':refs,'global_lean_import_reuse':dict(imports),'external_primary_byte_hash_and_counts':source,'preserved_claims':2145,'current_claims':2154,'preserved_external_contracts':len(bo),'total_contracts':len(bn),'old_external_metadata_count':len(mo),'new_external_metadata_count':len(mn),'added_direct_and_transitive_impact_count':pc,'nine_dependency_closure_size':len(cached),'scope':'local exact working tree preflight, not CI or strict PDF'}
(H/'handoff/integration2217/preflight.json').write_text(json.dumps(v,indent=2)+'\n');print({k:v1 for k,v1 in v.items() if k not in ['canonical_differences','external_primary_byte_hash_and_counts']});print([(k,t,len(x)) for k,t,x in edits]);assert all(t=='verifiers' and all(v.startswith(('---','+++','@@',' ', '+if not __debug__:', "+    raise RuntimeError('optimized Python prohibited')")) for v in x) for k,t,x in edits)
