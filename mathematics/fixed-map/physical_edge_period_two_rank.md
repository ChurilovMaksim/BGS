# Exactly eight period-two fluctuation directions at the actual unitary edge

**BGS-TRACE-414 (scoped).**

At \(\tau=10^{-80}\) let \(X(z)=\operatorname{Im}z/(16\pi\tau)\), acting on the **actual unitary endpoint** \(E_{N,+}\). The classical Green–Kubo matrix for the eight successive real endpoint tests
\[
                        X,\ X^2,\ \ldots,\ X^8
\]
is strictly positive definite. The corresponding eight Hermitian one-time tests use exact functional calculus; this does not assert eight simultaneous sharp measurements of their noncommuting orbit sums. More sharply, **eight is exactly the affine dimension of all period-\(\le2\) edge pushforward probabilities**. Thus period two gives a fully specified low-degree family, whereas arbitrarily long periods give the [unbounded rank theorem](physical_edge_functional_calculus.md). This is not a proof of spectral pair statistics.

## Complete two-arm phase, point by point

Write \(S(q,p)=(3q+4p,2q+3p)\), \(\rho=3-2\sqrt2\), and \(U_0=g_q/(2\pi), V_0=g_p/(2\pi)\) for the derivatives of the ordinary-midpoint symbol. On a bare orbit \(y=Sx,\ S^2x=x\), the actual scaled-symbol continuation \(X_0(x)=\lim_{t\to0}\sin\Phi_t(H_tx)/(16\pi t)\) is
\[
             X_0(x)=\frac{4U_0(x)-3V_0(x)-V_0(y)}{64}.                   \tag{1}
\]
Indeed put \(f=U_0-V_0/\sqrt2,\ g_+=U_0+V_0/\sqrt2\). The full two-arm sum at \(x\), including the **forward shift of the second arm**, gives
\[
 16X_0(x)=\frac{ f(x)+\rho f(y)-\rho g_+(y)-\rho^2 g_+(x)}{1-\rho^2}.
\]
Use \((1+\rho^2)/(\sqrt2(1-\rho^2))=3/4\) and \(2\rho/(\sqrt2(1-\rho^2))=1/4\). The difference from the smooth time-cohomologous force \((U_0(x)-V_0(x))/16\) is \((V_0(x)-V_0(y))/64\): it vanishes in the **linear** period average but cannot be discarded before taking powers.

The entire fixed set of \(S^2\) has 32 points on the eighth grid: \(S^2-I=\left(\begin{smallmatrix}16&24\\12&16\end{smallmatrix}\right)\), determinant \(-32\) and inverse with denominators dividing eight. There are four fixed points and fourteen two-cycles. On both lines \(q=0,1/2\), the full \(\nabla g\) vanishes identically for every \(p\); the replay checks each derivative's three Fourier rows in \(p\) exactly. Consequently the kick fixes each such point, and the one-step averaged derivatives used in the full phase vanish there as well. All four fixed points and six bare two-cycles have every point on these lines. They are **exact actual orbits with zero phase**, not approximate shadows. The eight remaining two-cycles continue under the structural conjugacy. The degenerate zero-phase cycles are their own labeled continuations: \(H_t\) is a continuous path from identity; hyperbolic continuation is locally unique, and the displayed orbits are constant along that path. The conjugacy accounts for the complete period-\(\le2\) list.

For the active orbits below the first column gives the representative \(8x\); the last two columns give the algebraic numerators \(32000X_0(x),32000X_0(Sx)\). Eighth-root cosine/sine values are in \(\mathbb Q(\sqrt2)\). The replay independently uses both the two-arm geometric formula and (1) at all 32 points.
\[
\begin{array}{c|r|r}
 (2,0)&12136&-12648\\
 (2,1)&12240+5\sqrt2&12240-117\sqrt2\\
 (2,2)&12356&-12700\\
 (2,3)&12240+117\sqrt2&12240-5\sqrt2\\
 (2,4)&12344&-12472\\
 (2,6)&12124&-12420\\
 (6,1)&-12560-27\sqrt2&-12560+107\sqrt2\\
 (6,3)&-12560-107\sqrt2&-12560+27\sqrt2
\end{array}
\]

For a varying coupling write \(X_t(x)=\sin(\Phi_t(H_t x))/(16\pi t)\), with the analytic continuation (1) at zero. Let \(M_{ij}(t)\) be the two-point average of \(X_t^j\) on the labeled cycle \(i\), \(j=1,\ldots,8\). At \(t=\tau\) these are exactly the means of the fixed tests in the statement on the actual orbit. The reference protected orbit has all eight means zero. At \(t=0\),
\[
 \det M(0)=\frac{D}{2^8 32000^{36}},\qquad
 D=1831820813017781309194703338943081590243271028548296949738399159961596378090669749535540673879917369281092939205358877514137600000.
\]
There is no \(\sqrt2\) part: field conjugation interchanges two row pairs (permuting endpoints in each), hence has positive determinant sign. Two independent exact algorithms check the value: field Gaussian elimination and integer exterior expansion over all subsets of the eight columns. In particular \(4.66\cdot10^{-36}<\det M(0)<4.68\cdot10^{-36}\); relying on ordinary floating-point determinant evaluation would not establish this.

## Literal-coupling interval; sharp rank for these clocks

Use the [effective physical source polydisk](physical_edge_cumulant_hierarchy.md), \(R=10^{-19}\). Labeled \(a_{s,t}(x)=\sin(t\Psi_t(H_tx))/t\) is holomorphic in \(t\), and pointwise \(|a_{s,t}(x)|<251\) throughout \(|t|\le R\) because \(\|\Psi_t\circ H_t\|_\infty<250\). For each orbital point the exact Cauchy remainder for \(X=a_s/(16\pi)\) from zero to the literal coupling is bounded by
\[
       \epsilon=\frac{251}{48(10^{61}-1)}<6\cdot10^{-61}.
\]
The bare endpoints after division by 32000 lie in \((-2/5,2/5)\), hence \(|X|\le1\) at both ends of this comparison. Each moment entry changes by at most \(8\epsilon<5\cdot10^{-60}\); each matrix entry has absolute value at most one. Telescoping the eight factors of each term in the Leibniz determinant gives
\[
 |\det M(\tau)-\det M(0)|\le 8!\,8\,(8\epsilon)<2\cdot10^{-54},\qquad
                4.66\cdot10^{-36}<\det M(\tau)<4.68\cdot10^{-36}.          \tag{2}
\]
Thus no nonzero linear pencil of these eight tests can have identical averages on all periodic orbits, whether or not its area mean has been subtracted. The Hölder zero-variance/coboundary criterion gives the strict positive Green–Kubo matrix. The eight row differences from the protected orbit also prove affine dimension at least eight for this finite period set. There are at most nine distinct pushforward measures: one common point mass for the four fixed points and six protected two-cycles, and at most eight more for the active cycles. This proves equality, without claiming that a short-period minimum eigenvalue is a lower bound for the Green–Kubo eigenvalues.

The Lean companion also verifies a second **invertibility** certificate without relying on a compiled determinant: the displayed rational matrix \(B\) in that file obeys \(\max_{ij}|(I-M(0)B)_{ij}|<.001\) and \(\max_{ij}|B_{ij}|<2\cdot10^8\). These 64 interval residuals and the matrix-size bounds are checked directly by the Lean kernel with no axioms; the native Fourier endpoint reconstruction uses only standard propositional extensionality. Thus \(\|I-M(\tau)B\|_\infty<.008+6.4\cdot10^{-50}<1\) in induced row-sum norm, proving literal invertibility by Neumann's criterion independently of the exact exterior determinant. Lean's separate full determinant computation uses its compiled native evaluator; the Python performs both exterior and field-Gaussian algorithms independently.

The exact replay records the complete native Fourier checks, algebraic endpoints, determinant and literal perturbation. These calculations are not a numerical test of any large-\(N\) limit.
