# Exact verifier bindings and original sources

The previous canonical verifier for the 69a and 5176 sources is completely unchanged from TRACE2157. Its numerical fixture for 5176 is byte-identical to the proof now registered in TRACE2164. The following two newly imported verifiers retain their original complete calculation and filed output; only path resolution and exact proof digest checks differ.

## verify_whole_winding_tuple.py

Original: fab407620a5459aae99ec7d04be4cae74911b18bf5a4839c49311d1a6bdebb32

Canonical: 0522cbf0af577e40592dcaec813e6051770abbeeac8afe67a6b3ca1e9e094137

```diff
--- evidence/research/grothendieck_2163_2167_20261229/original_path_sources/verify_whole_winding_tuple.py
+++ computations/verification/verify_whole_winding_tuple.py
@@ -57,6 +57,8 @@
 def en(R):
     T=ma(R,I3,-1);return mm(mt(T),T)
 ck(det(ma(en(Rs[1]),en(Rs[3])))>0,"separate_per_label_fixers_do_not_imply_tuple_bad")
-here=Path(__file__).resolve().parent
-p=Path(sys.argv[1]) if len(sys.argv)>1 else here/"native_whole_winding_tuple_double_exponential_compatible_sine2.md"
+root=Path(__file__).resolve().parents[2]
+p=Path(sys.argv[1]) if len(sys.argv)>1 else root/'mathematics/fixed-map/native_whole_winding_tuple_double_exponential_compatible_sine2.md'
+if hashlib.sha256(p.read_bytes()).hexdigest()!='e03ef005c4f02ea38a7272a7267de6f6835eff58e902ab466bd52788500fa26e':
+    raise RuntimeError('Invalid exact proof source: '+p.name)
 print(json.dumps({"scope":"genuine finite adjoint representation and algebra/negative controls, not numerical BGS or full QE","source":hashlib.sha256(p.read_bytes()).hexdigest(),"counts":dict(sorted(ct.items()))},indent=2,sort_keys=True))
```

## verify_all_harmonic_whole_spectrum.py

Original: 7716afdd57476a8e03e388cdf951a7c3b49232bcd112412720b60b7b32228f21

Canonical: 0f5af745dbacbb2cca9683113200044043f3547e61173f8ec383a32edb96d451

```diff
--- evidence/research/grothendieck_2163_2167_20261229/original_path_sources/verify_all_harmonic_whole_spectrum.py
+++ computations/verification/verify_all_harmonic_whole_spectrum.py
@@ -85,6 +85,9 @@
 z=np.diag([1.,-1.]);w=np.array([[0.,1.],[1.,0.]])
 ck(np.array_equal(np.sort(np.linalg.eigvals(z)),np.sort(np.linalg.eigvals(w))) and np.linalg.norm(z-w,2)>1,
    "untwirled_frame_negative_control")
-p=Path(__file__).resolve().parent
-paths=[Path(sys.argv[j]) if len(sys.argv)>j else p/f for j,f in enumerate(("native_all_harmonic_polylog_winding_and_chronological_transfer.md","native_whole_spectrum_cue_coupling_stretched_resolution.md"),1)]
+root=Path(__file__).resolve().parents[2]
+paths=[Path(sys.argv[j]) if len(sys.argv)>j else root/s for j,s in enumerate(('mathematics/fixed-map/native_all_harmonic_polylog_winding_and_chronological_transfer.md', 'mathematics/fixed-map/native_whole_spectrum_cue_coupling_stretched_resolution.md'),1)]
+for path,expected in zip(paths,('a246d19e559614d1913ac60c1373fd2310c5d4e08949cc0234cfd66773b1c5de', 'f024263fdfb101ad5abf6085c8145fc436d6b0432669ce4bdcb0436b451675f1')):
+    if hashlib.sha256(path.read_bytes()).hexdigest()!=expected:
+        raise RuntimeError('Invalid exact proof source: '+path.name)
 print(json.dumps({"scope":"genuine finite matrix identities; symbolic/class mixture fixtures are not a numerical evaluation of the native limit or actual ultra-late CUE coupling","sources":[hashlib.sha256(z.read_bytes()).hexdigest() for z in paths],"counts":dict(sorted(ct.items()))},sort_keys=True,indent=2))
```
