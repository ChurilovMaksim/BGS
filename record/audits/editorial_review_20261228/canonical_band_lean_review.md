# Canonical squared-tent statement and auxiliary CUE calculus
Draft prepared against baseline ed4fa845d001aa4544bfd17ae31258e7d6db4a27, subsequently staged in this editorial cut.
Files: formalization/Bgs/NativeCanonicalBandStatement.lean and one root import.
Status: uncompiled Lean draft (lean/lake not installed; remote exact-tree build required).
The definition uses TraceStatement.UN directly; that definition fixes tau=1/10^80,
the raw modular Weyl quantization and zero-character MN with exponent
-8^{-1}(3x²-2xy+3y²), not a proxy, Haar draw or altered coupling. VN uses
ordinary matrix trace and exact Finset.Ico 1 (2*N), not normalized trace
inside the statistic; powers are natural and positive. N=41^n, n=0 only
irrelevant initial level. canonicalTarget is a definition of Prop, hence does
not prove any statement about the native dynamics. It is a separate immediate
two-point test from all-order trace005_statement and old smooth b_* test.
Source locator mathematics/open_questions.md under canonical-two-point-test.

Auxiliary results proposed: exact scalar plateau reduction from stipulated
Haar form factor min(m,N) to the plain weighted Riemann sum; pointwise
support and piecewise polynomial; actual interval integral on [5/4,7/4]=8/3.
The latter uses two FTC antiderivatives F=(4/3)(4t-5)^3 and
G=-(4/3)(7-4t)^3. Both half-integrals 4/3, checked independently by exact
Fraction arithmetic. At N=1,41,1681 direct exact finite CUE min-weight sum
equals plateau sum (0, 183360/68921, 12666926720/4750104241 respectively).
No proof of Haar trace moment, no proof of Riemann-sum convergence, no
selected subtotal 4 proof, no proof of canonicalTarget, no full BGS proof.
Existing NativePlateauLogInverseGuard arithmetic and NativePinnedFineAnchoredGuard
moment constants are distinct narrow finite constituents; not duplicated.
No native_decide, sorry or newly introduced axiom in the draft. Actual
axiom disclosures require compilation (all seven theorem prints provided).
