from pathlib import Path
import subprocess as sp,json,hashlib
if not __debug__:raise RuntimeError('Verification requires assertions')
D=Path(__file__).parent;BASE=D.parents[1];RAW=BASE/'neumann-20270101';G=BASE/'relay-audit/objects.git'
h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
M='fd8671b0ac0ce5bf057b6aa3c887b1f2d1163c5e'
def git(*a):return sp.check_output(['git','--git-dir='+str(G),*a])
tree=git('ls-tree','-r','-z',M);by_blob={};by_path={}
for line in tree.split(b'\0'):
 if not line:continue
 meta,path=line.split(b'\t');blob=meta.split()[2].decode();path=path.decode();by_blob.setdefault(blob,[]).append(path);by_path[path]=blob
def main(blob,name=None):
 assert blob in by_blob,blob
 paths=by_blob[blob]
 if name:assert name in paths;paths=[name]
 proof=git('cat-file','blob',blob)
 return {'status':'maintained main exact tree','main':M,'git_blob':blob,'sha256':hashlib.sha256(proof).hexdigest(),'paths':paths}
def main_path(path,sha=None):
 x=main(by_path[path],path)
 if sha:assert x['sha256']==sha,(path,x['sha256'],sha)
 return x
def raw(path,sha=None):
 p=BASE/path;assert p.is_file(),path
 x={'status':'local exact raw antecedent; no registration inferred','path':path,'sha256':h(p)}
 if sha:assert x['sha256']==sha
 return x
def gate(path):
 p=BASE/path;assert p.is_file(),path
 return {'path':path,'sha256':h(p)}
def chapter(sha):
 e=next(e for e in json.loads((D/'SOURCE_MANIFEST.json').read_text())['entries'] if e['sha256'].startswith(sha))
 return {'status':'this provisional chapter, exact raw source','scope':e['scope'],'sha256':e['sha256'],'checkpoint':e['commit'],'path':e['remote_path']}
prev=raw('neumann-20270101/turn-2316/noncommon/native_maximal_pressure_noncommon_two_shore_signed_deletion.md','ce20224679d4024e534c9eb7fb9df26578dc0152002a80e5ea7e76c36f35fd27')
moving=main('8ffed39394c53c2ac665a35716dcae7d3a25120d','mathematics/fixed-map/native_logarithmic_arc_recurrence_bounded_palm_interference.md')
front=main('6400e97362d5418069428c1413ee9544e3107219')
free=main('4117bebce0699526e609a395478003652f9526bc');w17=main('5262c6035c18b8a0ef4d0a80467060f9e2213a41')
cold=raw('neumann-20270101/turn-2302/cold-frozen/frozen_native_port_and_ergodic_arithmetic_phase_leak.md','63e45eb49992d19e7b628c42ca56c2ae30f67bb5fdad8925647f554f17fcf769')
phase=raw('relay-audit/manuscript-stage/originals/one_port_blind_ergodicity_and_phase_tomography.md','8ebf220911ac830b6aa97de056025dc79f19713884f31b3ac7c25891032fa22c')
cmp=raw('neumann-20270101/turn-2314/compression/compression_only_blind_cold_pair_and_dark_rotation_obstruction.md','4a31cb40b0ce12593fc69275f716146781dc6960f42e3999f3a5cc86f156ec65')
bb=raw('neumann-20270101/turn-2314/compression/physical_compression_positive_broadband_and_poisson_phase_leak.md','a2b2cc4ed5a7fb984f008d073f64e5bd6ba8e4086e291c15bfaf2e753f716532')
norm=raw('neumann-20270101/turn-2302/normalizer/native_all_lie_normalizer_escape.md','e70ce84cd030f7445dd36c3ac4bf6ce82d08e00c7800f77d8009c65139508f62')
tensor=raw('neumann-20270101/turn-2316/tensor/native_tensor_tangent_grassmann_flux.md','255c68e6914a14a8d8fb2d3471125392ebaf1a83da0b2af131683c0017d6fdab')
tensorfix=raw('neumann-20270101/turn-2316/tensor/tensor_tangent_scope_addendum.md','36b482d6dd877da9eaa91767d143c0c608eee598e224dfea680ffe6003a27017')
dirac=raw('relay-audit/raw-relay/record/checkpoints/dirac-20270101/turn-1947/root_bott/native_all_semisimple_irreducible_polynomial_tangent_normalizer_escape.md','1ba5e9b4839daf81fede69b73d8655ff3d50a6ea40ec26ed7f2a539ab09c2ede')
one=main_path('mathematics/fixed-map/all_base_design.md','8218c52235811d45a98bdce12dd9e6c33b7fd6f2803f9511824b055b3fd4afd1')
lie=main_path('mathematics/fixed-map/full_lie_dispersion.md','76a0c93fb123ef7d31dfb16a00748545a330b7726877b325a805dca65e8768b0')
uniq=main_path('mathematics/fixed-map/general_stationary_beta_bead_uniqueness_consolidated_theorem.md','a28293850721c3859579d3a1f3fdefbf41680f8129bd46bb717761126ea4930d')
trace2695=main_path('mathematics/fixed-map/registration_trace_2695.md')
# Exact record status binding; #727 remains draft, this antecedent is a maintained proved row.
claim=json.loads(git('show',M+':record/claims.json'))
def find(x):
 if isinstance(x,list):
  for y in x:
   r=find(y)
   if r:return r
 if isinstance(x,dict):
  if x.get('id')=='BGS-TRACE-2695':return x
  for y in x.values():
   r=find(y)
   if r:return r
row=find(claim);assert row['state']=='proved' and row['source']=='mathematics/fixed-map/registration_trace_2695.md'
uniq['claim_status']=row['ledger_status'];uniq['main_registration']=trace2695
W32=main('4cb7add10edfa4d6720b5fca926b9a32a9639b88');W33=main('2c1956a58c0ea5ce8816bb904b48ce06702a8b18')
rows=[
('MOVING-NONCOMMON',[prev,moving,front,free,w17],['relay-audit/noncommon-review/MANIFEST.sha256','neumann-20270101/turn-2324/moving/moving_manifest.sha256'],'full-pressure rate, not proportion; arbitrary divergence changes selected class'),
('HARD-RECORD-TV',[prev,chapter('fa25b99c'),main('0bbea6e6fe4e52c9286eae2085e3b7dde48f98ec'),free,w17,front,moving,main('62d8471f55c1f9818926f0b6206949eb033d5747'),main('4d74afff29fd1807d09ebcac2981318a6588fc43'),main('fa8f5a938568c32598b9c555efe10b09fa1f2931'),main('677e9e03e30e5a196f8e1196ec6200b041c95b5a')],['frontier_falsifier/hard_tv_peer/SHA256SUMS','neumann-20270101/turn-2335/hard-final-author/hard_manifest.sha256'],'actual record TV after pushforward, not total variation of original signed root measure'),
('ATOM-MAJORIZATION',[phase,cold,bb],['relay-audit/atom-review/MANIFEST.sha256','cold_reflection_jan1/atom-manifest.sha256'],'positive atoms, strict deficit c>0; zero not excluded in general'),
('RETURN-LINE',[chapter('ff14ebd8'),cold,cmp,bb,W32,W33,main_path('mathematics/fixed-map/native_prepared_opening_energy_calibration.md')],['relay-audit/return-line-review/MANIFEST.sha256','cold_reflection_jan1/line-manifest.sha256'],'native n<=33/actual varying-strength corridor; minor reference numbering erratum documented'),
('ZERO-COHERENT-ORDER',[chapter('ff14ebd8'),chapter('38730753'),phase,cold,cmp,W32,W33],['relay-audit/ZERO642_JOINT.sha256','relay-audit/zero-review/MANIFEST.sha256','cold_reflection_jan1/orders-manifest.sha256'],'criterion and actual finite n<=33 tests, not fixed-strength all-tower proof'),
('PASSIVE-SIGN',[chapter('642bd09c'),chapter('ff14ebd8'),cmp,uniq],['relay-audit/SIGN9EE_JOINT.sha256','relay-audit/SIGN9EE_PROVENANCE_ADDENDUM.sha256','cold_reflection_jan1/sign-manifest.sha256'],'maintained exact TRACE2695 antecedent; candidate 9ee itself raw, conditional on native unproved full path symmetry/speed saturation'),
('IRRED-TANGENT',[norm,tensor,tensorfix,dirac,one,lie],['relay-audit/irred-review/MANIFEST.sha256','paired_rank_jan1/irred_packet.sha256'],'actual exact irreducible compact Lie tangent, no arbitrary approximate diffuse tangent'),
('CARTAN-STABILITY',[norm,dirac,one,lie],['frontier_falsifier/cartan_peer/SHA256SUMS','paired_rank_jan1/cartan_packet.sha256'],'uniform type-A Lie inverse and actual exact simple model; full unstructured tangent still open')]
res=[]
for name,dep,gg,scope in rows:
 res.append({'name':name,'scope':scope,'direct_and_selected_transitive_dependencies':dep,'gate_bindings':[gate(x) for x in gg]})
(D/'DEPENDENCY_MAP.json').write_text(json.dumps({'base':M,'claim_status':'Eight raw candidates, no IDs assigned. All referenced maintained blobs verified in exact main base; raw antecedents must be admitted in their own prerequisite order.','entries':res},indent=2,ensure_ascii=False)+'\n')
