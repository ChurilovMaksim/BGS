# Exact verifier bindings and original sources

The following two verifiers retain their original numerical computations and output, with only canonical input paths and fail-closed exact digest validation added. Both historical originals are archived verbatim.

## verify_joint_tower_power_laws.py

Original: 8798754ee7572300a2e946e75cfd8ccc18089e85e23c8612af272e54eb656e4b

Canonical: 8a0c49dca23f4379488759288a123c499851e2e2280d39d03fee7ec9c024395c

```diff
--- evidence/research/grothendieck_2168_2172_20261229/original_path_sources/verify_joint_tower_power_laws.py
+++ computations/verification/verify_joint_tower_power_laws.py
@@ -107,6 +107,9 @@
         ck(mul(S,cm)==cpm,"literal_B_inherited_grid_exact_integer_relation")
         dm=abs(cm[0][0]*cm[1][1]-cm[0][1]*cm[1][0]);dt=abs(cpm[0][0]*cpm[1][1]-cpm[0][1]*cpm[1][0])
         ck(dt%dm==0 and (p==1 or dt>dm),"true_periodic_grid_inclusion_not_same_fresh_grid")
-here=Path(__file__).resolve().parent
-paths=[Path(sys.argv[j]) if len(sys.argv)>j else here/f for j,f in enumerate(("native_single_twist_all_level_independent_whole_cue_spectra.md","native_inherited_return_grids_sine_superposition_and_poisson_power_laws.md"),1)]
+root=Path(__file__).resolve().parents[2]
+paths=[Path(sys.argv[j]) if len(sys.argv)>j else root/s for j,s in enumerate(('mathematics/fixed-map/native_single_twist_all_level_independent_whole_cue_spectra.md', 'mathematics/fixed-map/native_inherited_return_grids_sine_superposition_and_poisson_power_laws.md'),1)]
+for path,expected in zip(paths,('fad43f2bf3f9312b79fc73948bd30b650b2688a79363e0bbf28be8510cfff4e6', '0931de623b1629cead1e4db177dad402106557956f4e5dbbe881f3bccad9bbce')):
+    if hashlib.sha256(path.read_bytes()).hexdigest()!=expected:
+        raise RuntimeError('Invalid exact proof source: '+path.name)
 print(json.dumps({"scope":"genuine exact B and numerical size arithmetic plus Lie/finite Haar identities, not a simulation of the actual asymptotic ensemble or Lean proof of analytic coupling","sources":[hashlib.sha256(z.read_bytes()).hexdigest() for z in paths],"counts":dict(sorted(ct.items()))},sort_keys=True,indent=2))
```

## verify_multiplet_extreme_shapes.py

Original: 9b7b0d87d4721f80a5777e71e0c562ed3c0f0886a1a48d5145f42464cabcfef6

Canonical: 06f3577b260cf9e7760cec523a965df9115798c7754df882e5c3b179dd29400a

```diff
--- evidence/research/grothendieck_2168_2172_20261229/original_path_sources/verify_multiplet_extreme_shapes.py
+++ computations/verification/verify_multiplet_extreme_shapes.py
@@ -108,6 +108,8 @@
                 y=[(K[(i+s)%n]-K[i])%H for s in range(1,q)]
                 z=[(J[(i+s)%n]-J[i])%H for s in range(1,q)]
                 ck(max(abs(a-b) for a,b in zip(y,z))<=2,"all_order_arc_shape_transfer_cost_two_matching_errors")
-here=Path(__file__).resolve().parent
-src=Path(sys.argv[1]) if len(sys.argv)>1 else here/"native_single_twist_all_multiplet_extreme_poisson_shapes.md"
+root=Path(__file__).resolve().parents[2]
+src=Path(sys.argv[1]) if len(sys.argv)>1 else root/'mathematics/fixed-map/native_single_twist_all_multiplet_extreme_poisson_shapes.md'
+if hashlib.sha256(src.read_bytes()).hexdigest()!='32ddddd4e2f142f318cc10ae4fecc95493d64f066c996cd21550227ded689199':
+    raise RuntimeError('Invalid exact proof source: '+src.name)
 print(json.dumps({"scope":"finite exact determinant coefficients, cluster overlap and genuine modulo-circle transfer; does not formalize asymptotic probability or evaluate the native astronomical clock","source":hashlib.sha256(src.read_bytes()).hexdigest(),"checks":dict(sorted(ct.items()))},sort_keys=True,indent=2))
```
