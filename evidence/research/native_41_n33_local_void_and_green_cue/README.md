# TRACE-846: finite local void and original off-zero Green comparison

[Analytic proof](../../../mathematics/fixed-map/physical_native_41_n33_local_void_and_green_cue.md). Preimage is the independently checked merged main commit 5ab905044e3abc46e0b1f5f753cee1f9d03bb8a1 with tree 79d46ad58ae5e08368589ac1b297a30dd83490e0.

Independent mathematical checks cover the exact first-return input, nearest-trim origins, sinc and determinant estimates, all disjoint-window void bounds, the exact finite Poisson statistic and its true CUE moment, and the separate conditional scopes. No human refereeing, new native experiment, or Lean proof is claimed.

Exact standard-library controls:

~~~sh
python -B computations/verification/replay_bgs_native_n33_local_void_and_green_exact.py
python -B -OO computations/verification/replay_bgs_native_n33_local_void_and_green_exact.py
~~~

Expected in both modes:

~~~text
local void and unweighted Green: 23 exact rational guards PASS
Scope: finite proof constants only; no native spectrum run or tower limit.
~~~

They test 23 rational constants only, not the TRACE-832 native input or analytic proof. Inputs and conclusions concern the original physical spectrum, not a substituted ensemble, except for the explicitly matched finite Haar-CUE comparison law.

Proof SHA-256: 85acf176dada0024cd380a0c42460fa538549a7d2f595762607574a2cb76bd0d

Replay SHA-256: fdce13bc27d6461fc7cf4c309eb612468aed6e93cfda84c04508b4276f9fee6a
