# Endpoint \(N^{-2/3}\) gap by the critical semiclassical cutoff

**Companion to BGS-TRACE-1909.** Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Critical endpoint refinement of the all-power semiclassical norm-gap theorem.** Retain its exact literal native equal-offset two-traceless compression \(A=P V P\), and its already proved estimates (5), (10)--(13). In particular \(c_{\rm cl}>0\) denotes the fixed classical all-power Poincaré constant, \(C\) the fixed comparison constant in (10), and \(C_*\) the fixed primitive-defect tail constant in (12). The constants are independent of \(N,K\) and of the matrix vector.

**Corollary.** For a map-dependent fixed constant \(c_0>0\), for all sufficiently large odd \(N\),
\[
                        \boxed{\quad\|A^2\|\le1-c_0 N^{-2/3}.\quad}        \tag{1}
\]
Hence the true norm powers at clocks \(m\asymp N\) decay at least as \(\exp(-c_1 N^{1/3})\), where \(c_1>0\) also depends on the fixed positive lower clock ratio. No other monitor sectors or full pin conclusion is asserted.

**Proof.** Replace \(c_{\rm cl}\) by \(\min(c_{\rm cl},1)\) if needed. Choose a fixed number \(0<\epsilon<1\) sufficiently small that \(C\epsilon^3\le c_{\rm cl}/16\), and a fixed \(\lambda>0\) sufficiently small that
\[
                        (2C_*/\epsilon)\sqrt\lambda\le c_{\rm cl}/64.
\]
Use the critical cutoff \(K=\lfloor\epsilon N^{2/3}\rfloor\), so for all sufficiently large \(N\), \(1\le K<N/2\) and \(K\ge\epsilon N^{2/3}/2\). If a unit vector \(X\) of the stated range had squared two-step loss \(L=1-\|A^2X\|^2<\lambda N^{-2/3}\), the original (12) would give
\[
    \|X_{>K}\|\le C_* (N/K)\sqrt L
          \le(2 C_*/\epsilon)\sqrt\lambda\le c_{\rm cl}/64 .
\]
The centered low-frequency symbol \(F\) then has norm at least \(1/2\) and at most 1, since \(\|F\|_2^2=1-\|X_{>K}\|^2\). By original (10),(13),
\[
 \delta(F)\le 2\sqrt{2L}+2\|X_{>K}\|
             +C\left(N^{-2}K^3+(K/N)^3+K/N\right)\|F\|_2
           \le c_{\rm cl}/32+c_{\rm cl}/16+o(1).
\]
Here \(N^{-2}K^3\le\epsilon^3\), the two other comparison terms tend to zero uniformly, and \(L\le\lambda N^{-2/3}\) also tends to zero. Thus for all sufficiently large \(N\) this upper bound is \(<c_{\rm cl}/2\), contradicting the original classical lower bound \(\delta(F)\ge c_{\rm cl}\|F\|_2\ge c_{\rm cl}/2\).

Therefore \(L\ge\lambda N^{-2/3}\) for all unit vectors of this compression for all sufficiently large odd \(N\). The square-root inequality gives (1) with \(c_0=\lambda/2\); iterating gives the asserted late-clock norm decay. The argument proves the critical exponent with a map-dependent prefactor, rather than a universal leading constant. It uses no new Egorov estimate or auxiliary assumption.
