from pathlib import Path
import json,subprocess,hashlib,difflib,collections
j=lambda p: json.loads(Path(p).read_bytes()); g=lambda *c:subprocess.check_output(['git',*c])
BASE='a0f05ee0a01074e33dc34d7ada15da2688ce4e9c'; old=lambda p:json.loads(g('show',BASE+':'+p));h=lambda b:hashlib.sha256(b).hexdigest();H=Path('/workspace/shared/hilbert/dec29');P=Path('evidence/research/hilbert_2201_2208_20261229');rsel=j(H/'handoff/next_packet_2201_2208_selected.json');r0=old('record/claims.json')['claims'];r1=j('record/claims.json')['claims'];assert len(r0)==2137 and len(r1)==2145 and r1[:2137]==r0
a=j(P/'MANIFEST.json')['assets'];nassets=0;edits=[];exam={s['id']:s for s in r1}; nids={x['id'] for x in r1[2137:]}
assert nids=={f'BGS-TRACE-{k}' for k in rsel} and len(exam)==2145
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
ap='literature/external_dependencies.json'; bo=old(ap)['dependencies'];bn=j(ap)['dependencies'];assert bn[:len(bo)]==bo and len(bn)==len(bo)+1
ec='literature/metadata_audit.json';mo=old(old(ec)['cache'])['records'];mn=j(j(ec)['cache'])['records'];assert len(mo)==166 and len(mn)==167
direct='direct_claim_dependencies';trans='transitive_claim_dependencies';prev={x['id']:x for x in mo};pc=[0,0]
for x in mn:
 eid=x['id'];o=prev.get(eid,{direct:[],trans:[]}); 
 if eid in prev:assert lhs(x,{direct,trans})==lhs(o,{direct,trans})
 dex={i for i in nids if eid in exam[i]['external_dependencies']}; trex={i for i in nids if any(eid in exam[t]['external_dependencies'] for t in close(i,set()))}-dex
 for idt,(field,expected) in enumerate(((direct,dex),(trans,trex))):
  assert len(x[field])==len(set(x[field]))
  assert set(x[field])-nids==set(o[field]) and set(x[field])&nids==expected,(eid,field)
  pc[idt]+=len(expected)
local=Path('/workspace/scratch/dc3084d96c94/bgs-source-review-dec29');files={h(f.read_bytes()):f for f in local.iterdir() if f.is_file()};metaext=j(H/'handoff/next_external_2201_2208.json');source={}
def page(pdf):
 info=subprocess.check_output(['pdfinfo',pdf]).decode().splitlines();return next(int(i.split(':')[-1]) for i in info if i.startswith('Pages:'))
for x in mn[-1:]:
 eid=x['id'];o=x['source_observations'];file=files[o['response_sha256']];loc=metaext[eid]['locator'].replace('pp.1,8','pp.2,8');assert o['locator']==loc
 txt=file.read_text(); assert len(txt)>10000 and file.name=='DLMF-10.21.html'
 import re,html
 for tag in ('E15','E19'):
  chunk=txt[txt.index('id="'+tag+'"'):]; assert tag in chunk[:1800]
  mt=re.search(r'<math[^>]*alttext="([^"]+)',chunk); assert mt
  alt=' '.join(map(html.unescape,re.findall(r'<math[^>]*alttext="([^"]+)',chunk[:2200]))); assert ('prod' in alt if tag=='E15' else 'sim' in alt)
  source[tag]=alt
 source[eid]=o['response_sha256']
refs=['E15','E19']; leanpath='formalization/Bgs.lean'; oldimports=g('show',BASE+':'+leanpath).decode().splitlines();newimports=Path(leanpath).read_text().splitlines()
imports=collections.Counter()
for k,x in a.items():
 for f in x['formalization']:
  nm='import Bgs.'+Path(f['path']).stem;assert newimports.count(nm)==1 and oldimports.count(nm)==0;imports[nm]+=1
assert len(imports)==8 and imports['import Bgs.NativePinMarkAndRevivalFinite']==3
pins=j(P/'external_contract_pins.json');assert len(pins)==1
for d in bn[-1:]:
 canon={k:v for k,v in d.items() if k!='metadata_audit'}
 assert pins[d['id']]==h(json.dumps(canon,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode())
for p in ['formalization/Bgs.lean','manuscript/BGS_unified.tex']:
 oldlines=g('show',BASE+':'+p).decode().splitlines();newlines=Path(p).read_text().splitlines();assert [t for t in newlines if t in oldlines]==oldlines
v={'base':BASE,'frozen_manifest_sha256':h((H/'handoff/next_packet_2201_2208_selected.json').read_bytes()),'original_assets_checked':nassets,'canonical_differences':edits,'equation_locators':refs,'global_lean_import_reuse':dict(imports),'external_primary_byte_hash_and_counts':source,'preserved_claims':2137,'current_claims':2145,'preserved_external_contracts':len(bo),'total_contracts':len(bn),'old_external_metadata_count':len(mo),'new_external_metadata_count':len(mn),'added_direct_and_transitive_impact_count':pc,'eight_dependency_closure_size':len(cached),'scope':'local exact working tree preflight, not CI or strict PDF'}
(H/'handoff/integration2208/preflight.json').write_text(json.dumps(v,indent=2)+'\n');print({k:v1 for k,v1 in v.items() if k not in ['canonical_differences','external_primary_byte_hash_and_counts']});print(edits)
