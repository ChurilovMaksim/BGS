# Exact path and input-binding changes

These are new canonical imports. The raw checkpoint verifiers are unaltered in original_path_sources/. The SHA256 checks run before either verifier reports success; the stable/effective program performs its finite arithmetic before reading the proof paths, just as in the original. All four proof paths are rejected if their bytes are changed.

## verify_curvature_nonmeasure_brownian.py

Original: b6f3fbee610f08242570705fc5b3a15709c51212744ebab951dd366325e9dbc5

Canonical: fb7ba37badac9fb7891952aa0c510d7ec0779a82429e122ff67862410e2710a1

```diff
--- evidence/research/grothendieck_2145_2148_20261229/original_path_sources/verify_curvature_nonmeasure_brownian.py
+++ computations/verification/verify_curvature_nonmeasure_brownian.py
@@ -13,9 +13,15 @@
     if not ok: raise ArithmeticError(key)
     C[key]+=1
 def digest(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
-here=Path(__file__).resolve().parent
+here=Path(__file__).resolve().parents[2]/'mathematics'/'fixed-map'
 nm_source=Path(sys.argv[1]) if len(sys.argv)>1 else here/"native_nonmeasure_curvature_and_infinite_variation.md"
 clt_source=Path(sys.argv[2]) if len(sys.argv)>2 else here/"native_brownian_log_resolution_projective_curvature.md"
+# Source binding: verify the exact registered proof notes before reporting.
+if hashlib.sha256(nm_source.read_bytes()).hexdigest() != '1f0706bad12ae1be729b0eb96654b5bd0158d6b0b59da00ca5c8a2a7119a9a26':
+    raise RuntimeError('Invalid exact proof source: native_nonmeasure_curvature_and_infinite_variation.md')
+if hashlib.sha256(clt_source.read_bytes()).hexdigest() != 'ba5c830ccc0efb5f4dad7ab94355f025014fe92b3a0e63a3a08202cda6276dcf':
+    raise RuntimeError('Invalid exact proof source: native_brownian_log_resolution_projective_curvature.md')
+
 def step(x): return (3*x[0]+4*x[1],2*x[0]+3*x[1])
 def back(x): return (3*x[0]-4*x[1],-2*x[0]+3*x[1])
 def add(a,b):return tuple(x+y for x,y in zip(a,b))
```

## verify_stable_effective_curvature.py

Original: ae77ce9ba21cbc3c2a1838c1e3596784f7808530d69a526dbfdc13e9b636b91d

Canonical: 1996827e296cf8e5dd36679cb661db0f987076feacb082b11ae195a171bea5f1

```diff
--- evidence/research/grothendieck_2145_2148_20261229/original_path_sources/verify_stable_effective_curvature.py
+++ computations/verification/verify_stable_effective_curvature.py
@@ -108,7 +108,13 @@
             a0=sum(v[(k+j)%q] for j in range(-m,m));a1=sum(v[(k+j+1)%q] for j in range(-m,m))
             ck(a1-a0==v[(k+m)%q]-v[(k-m)%q],"actual_two_ends_asymptotic_invariance")
     ck(sum(v[k] for k in range(q))==sum(v[(k+1)%q] for k in range(q)),"invariant_weight_stationarity")
-here=Path(__file__).resolve().parent
+here=Path(__file__).resolve().parents[2]/'mathematics'/'fixed-map'
 paths=[Path(sys.argv[j]) if len(sys.argv)>j else here/s for j,s in enumerate(("native_stable_local_curvature_casimir_coercivity.md","native_polylog_holonomy_transfer_mixing_effective_curvature_variance.md"),1)]
+# Source binding: verify the exact registered proof notes before reporting.
+if hashlib.sha256(paths[0].read_bytes()).hexdigest() != 'c49034de7367db24dcff2bd0774ccce7f373dfa5886ca78d063441ea9bda534b':
+    raise RuntimeError('Invalid exact proof source: native_stable_local_curvature_casimir_coercivity.md')
+if hashlib.sha256(paths[1].read_bytes()).hexdigest() != 'd8951978f5d8c7dcd4244ad1d28d4c5985cbc1e825bbea317217744f45716914':
+    raise RuntimeError('Invalid exact proof source: native_polylog_holonomy_transfer_mixing_effective_curvature_variance.md')
+
 print(json.dumps({"scope":"finite kernels and explicit comparators only, not a numerical evaluation of actual sigma_N or effective asymptotic constants","sources":[hashlib.sha256(p.read_bytes()).hexdigest() for p in paths],"counts":dict(sorted(counts.items()))},sort_keys=True,indent=2))
 
```
