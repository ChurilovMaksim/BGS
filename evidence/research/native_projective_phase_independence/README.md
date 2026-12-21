# Exact finite replay for BGS-TRACE-1005

The [maintained proof](../../../mathematics/fixed-map/native_projective_phase_independence.md) reduces the small residue-injectivity cases to arithmetic over two degree-20 quotients of F5. It proves higher depths by a determinant argument and uses the reviewed monodromy machinery of TRACE-826.

From the root run:

~~~sh
python -OO computations/verification/replay_native_projective_phase_independence.py > /tmp/bgs-projective-independence.txt
cmp /tmp/bgs-projective-independence.txt evidence/research/native_projective_phase_independence/expected.txt
~~~

Both ordinary and optimized runs give the same transcript. This finite program checks the low-depth algebraic residue predicate only, not the physical eigenvalue gaps, convergence rate of the Cesàro average, or the full unmarked limit.
