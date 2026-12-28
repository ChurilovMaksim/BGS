# Exact verifier bindings and original sources

TRACE2157 registers the 69a199ce compatible-return theorem only. The raw 5176d703 numerical fixture is shared with a distinct prospective result; including these bytes does not register that analytical companion here. Every other adapted verifier change is the repository fail-closed assertion guard, with exact archived programs.

## verify_explicit_compatible_rectangles.py

Original: cf8939d0a1fd31773f5a367d2484d806cbaae845b97ab821c9f6d21df7b968f9

Canonical: a64812099ee8225c92e9eedd3458f66eaa3cf4709c06194aa2758457ebb184b9

```diff
--- evidence/research/grothendieck_2154_2157_20261229/original_path_sources/verify_explicit_compatible_rectangles.py
+++ computations/verification/verify_explicit_compatible_rectangles.py
@@ -176,6 +176,9 @@
         else:raise ArithmeticError("pigeonhole failed")
         q=k-seen[key]
         ck(1<=q<=K**N and all(min((q*S*x)%1,(-q*S*x)%1)<=F(1,K) for x in eig),"same_clock_Dirichlet_box_difference")
-here=Path(__file__).resolve().parent
-paths=[Path(sys.argv[j]) if len(sys.argv)>j else here/s for j,s in enumerate(("native_explicit_triple_log_compatible_sine2_via_stabilizer_rounding_corrected.md","native_explicit_shrinking_rectangles_with_same_clock_collapsed_pin.md"),1)]
+root=Path(__file__).resolve().parents[2]
+paths=[Path(sys.argv[j]) if len(sys.argv)>j else root/s for j,s in enumerate(('mathematics/fixed-map/native_explicit_triple_log_compatible_sine2_via_stabilizer_rounding_corrected.md', 'evidence/research/grothendieck_2154_2157_20261229/numerical_input_only/native_explicit_shrinking_rectangles_with_same_clock_collapsed_pin.md'),1)]
+for path,expected in zip(paths,('69a199ce68fd5e5166476c9127b67e112aefc1477d930c22be3c50afc4bde092', '5176d703e6dfcba0c02912bff1a32b9bfd03d219b0f9f5dcfd172c71b78dd728')):
+    if hashlib.sha256(path.read_bytes()).hexdigest()!=expected:
+        raise RuntimeError('Invalid exact proof source: '+path.name)
 print(json.dumps({"scope":"genuine exact B-grid and exact finite kernels/negative models; not a computation of a Sine2 limit, QE lower bound, or a full proof in Lean","sources":[hashlib.sha256(p.read_bytes()).hexdigest() for p in paths],"counts":dict(sorted(ct.items()))},sort_keys=True,indent=2))
```
