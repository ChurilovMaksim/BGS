from pathlib import Path
import hashlib,json,subprocess as sp,shutil
if not __debug__:raise RuntimeError('Verification requires assertions')
D=Path(__file__).parent;BASE=D.parents[1];RAW=BASE/'neumann-20270101'
h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
refs={'2324':'c7e4c5e1c4a7a22750a2c488eb045f0fd1fbd2d5','2331':'ab4fccecf07a6c457217eef27c9470daf763af92','2335':'4bcf88ea4089afb25beee4aba26d0e7d4ebf4251'}
rows=[
('MOVING-NONCOMMON','2324','moving/native_arbitrary_slow_noncommon_full_pressure_moving_word.md','fa25b99c3c48296092e3c5f761689197b9c21f5c5b532c474a7df0b6fb88942a','True selected moving proper hit/miss word and arbitrary slowly growing scale; half-pressure exponent only, not density proportion or full signed W6.'),
('HARD-RECORD-TV','2335','hard-final-author/native_hard_long_dwell_record_total_variation_and_bulk_noncommon.md','5401763a310ead154267e305e9db1506767e1ff62a623d4295f67a3106c5249c','Actual maximal long-dwell signed record after pushforward, proper geometric/FUP inputs; no absolute root variation or generic noncommon cancellation.'),
('ATOM-MAJORIZATION','2324','atom/continuum_return_atom_majorization_and_true_gamma_deficit.md','ff14ebd8cf44fee3b904df1d987c40d39db2de6ae8965f5d9e17a40003da3af7','Canonical marked field on genuine good port; continuum return spectral atoms and strict Gamma deficit c>0; zero atom not excluded in general.'),
('RETURN-LINE','2324','line-pending/physical_first_return_linear_clock_and_continuous_radiation.md','38730753388a4f26e6024897ded2192c8422b4f49d9e5a48d4cc0ed066d2697e','True finite Haar-port native lines n<=33 and varying-strength arithmetic corridor. Relative AC radiation for general marked base; no zero/no singular-continuous only in proved corridor. Reference erratum: arXiv:1501.05160 Theorem 1.2, Eq. (1.1).'),
('ZERO-COHERENT-ORDER','2331','orders/zero_clock_true_density_and_all_coherent_return_orders.md','642bd09cce62c7543327d2056f67e30bc36dde297347ef278b39e34a8c3046e1','Actual zero atom pins component density/tag, exact Haar-CUE all coherent orders, true good-port speed law and native deterministic delay bounds n<=33 only; no fixed-strength asymptotic criteria proved.'),
('PASSIVE-SIGN','2335','sign-author/single_passive_sign_symmetry_and_collision_classification.md','9ee02c33a001f300c9ad64c8bffff64f1f5e1ff79376c3542cc07488c6419a76','Full path sign symmetry plus distinct-site speed saturation, or homogeneous nonempty multiplicities. Identification conditional on exact stationary bead uniqueness, maintained main fd8671b0 TRACE2695 (exact source a2829385); new passive sign theorem is raw unregistered, PR 727 still draft.'),
('IRRED-TANGENT','2324','irred-pending/native_all_irreducible_tangent_grassmann_flux.md','ed981d640193e33f2bec5176eb33ad235b1606604ed739be9e9694a0fb64cb68','Actual compact irreducible exact Lie tangent profiles, prime-power defining high sites and no additive SO localization loss. No arbitrary diffuse near-Lie rank.'),
('CARTAN-STABILITY','2331','cartan/uniform_cartan_lie_stability_and_native_simple_A.md','f97e3516acf008fea622b7ea9735f85452906458597ffa604d70a612fdae6cb1','Uniform metric Lie stability and actual simple type-A tangent escape, arbitrary physical representation within hypotheses. Not all diffuse approximate subspaces.')]
entries=[]
for name,turn,path,sha,scope in rows:
 src=RAW/('turn-'+turn)/path;assert h(src)==sha
 dest=D/'originals'/src.name;shutil.copyfile(src,dest);assert h(dest)==sha
 blob=sp.check_output(['git','hash-object',str(dest)],text=True).strip()
 entries.append({'name':name,'commit':refs[turn],'checkpoint_turn':turn,'remote_path':'record/checkpoints/neumann-20270101/turn-'+turn+'/'+path,'source':'originals/'+src.name,'git_blob':blob,'sha256':sha,'bytes':dest.stat().st_size,'scope':scope})
(D/'SOURCE_MANIFEST.json').write_text(json.dumps({'base':'fd8671b0ac0ce5bf057b6aa3c887b1f2d1163c5e','remote_verification':'Root all-file verified checkpoint refs. Local byte hashes verified in this stage. No main registration.','entries':entries},indent=2,ensure_ascii=False)+'\n')
