# Independent audit of F10: all odd moduli with fixed small dimensionless kick, and finite n42–44

**Reviewed draft.** `F10_weak_uniform_and_finite42_44.md` together with the previously audited F6/F7/F8 operator and arithmetic interfaces. **PASS** for its all-odd fixed-small-dimensionless-phase theorem and independently for literal n42–44. The latter is a finite extension beyond the original n34–36 reconstruction. Neither identifies a pinned zero characteristic, a full probability law in TV, higher moments, or the literal growing-\(\beta\) asymptotic. The alternative even-discriminant-layer proof below is recorded separately as an independent arithmetic improvement, not needed for F10's own more efficient pairing bookkeeping.

## 1. General theorem: validity on every odd modulus, no shrinking upper phase window

The required inherited result is **exactly the graph alternative (1)**, not the later scalar compatible fourth-moment application with smaller phase window, of `mathematics/fixed-map/hyperbolic_weyl_wrapped_strip_polylog_escape.md` (TRACE-550). At the source checkout it explicitly applies to *every odd* \(N\ge3\), for each fixed hyperbolic integral unimodular T, routing chart U, fixed k, normalized f with \(f(0)=0\), \(\sum f=0\). Its alternatives are \(A(f)>a\,l^{-12}\) or \(\|Df-\zeta f\|>d\,l^{-4}\), \(l=\log(2N)\). The wrapped-strip proof depends on irrational quadratic slopes and exact periodic lattice uncertainty, not on expansion/order of T modulo prime powers. TRACE-527 supplies the eight actual singleton routing directions on every odd dimension and their nonzero native Fourier coefficients; the old large comparison \(D_*\) and phase window \(10^{-32}\) from its scalar application are not premises of F10. The new F7 relative-residual argument already derives its two-endpoint budget on the full base-constant fibre for \(|\beta|\le10^{-12}\) without prime powers. Its support-orbit tests are on *integer base frequencies*, not the modular Weyl labels. All 32 native Fourier coefficients are unchanged and exact Weyl covariance holds for every odd modulus. Thus applying these ingredients for odd composite or nonsplit dimensions does not invoke any unsupported finite orbit theorem.

Take \(c_N=c_*l^{-12}\) with a fixed sufficiently small positive \(c_*\), eventual \(0<c_N\le.046\), and \(\varepsilon=10^{-6}c_N\beta^2\). The F7 budget for a hypothetical full-cover approximate kernel gives
\(I\le2.00002c_N,\ \delta<4.2\beta^2\sqrt{c_N}=O(\beta^2l^{-6})\).
The full normalized internal vector \(g\) decomposes into orthogonal total-zero/total-nonzero components \(g_0,g_\perp\). Both projections commute with D, and every observed Lie operator \([J_v,\cdot]\) sends total d to d+v, so the component norm squares, including all singleton scores, add orthogonally. Both invariant vectors I and Swap have total zero. If \(\|g_0\|\ge1/\sqrt2\), the actual normalized neutral coordinates \(W_a\otimes W_a^*\) have \(f(0)=0\) (orthogonality to I) and zero total sum (orthogonality to Swap). The normalized phase defect is at most \(\sqrt2\delta=o(l^{-4})\) uniformly for \(0<|\beta|\le10^{-12}\). The graph alternative therefore forces \(I(g)\ge a_0 l^{-12}\) using the actual observed routing coefficients and the neutral graph identity. Choosing \(c_*<a_0/3\) contradicts the F7 upper.

If \(\|g_\perp\|\ge1/\sqrt2\), the F6 detector needs no special modulus: the scalar centered phases \([T^j e_1,d]/N\) on \(|j|\le C\log N\), if all small, lift into the exact trace-six recurrence; both centered terms at j=0,1 become less than \(1/N\) and must be zero. The determinant \(\det(e_1,Te_1)=4\) is a unit for **every** odd modulus, so nondegeneracy forces d=0. The Newton identity \(J_v^2-J_{2v}=2W_v\otimes W_v\) uses the unchanged unreduced ordinary midpoint relation \(W_v^2=W_{2v}\). Both physical seeds \(e_1,2e_1\) and their negatives are observed singleton Fourier modes; their nonzero coefficients do not require any modulus arithmetic. Orthogonal summation over d gives the uniform detector inequality for the Lie norms at transported seeds, and bare telescope at \(|j|\le C\log N\) costs \(O(l^3\delta^2)=o(1)\). Hence \(I(g)\ge a_1/l\), again contradicting \(O(l^{-12})\) at sufficiently large N. Neither branch assumes a fixed total is preserved under D (only the zero vs nonzero decomposition is).

The already independently checked F6/F7 resolvent + exact operator-valued partial trace then yields, for every h and m and every sufficiently large odd N,
\[
 \|\mathfrak M^{(2)}_{h,m}-\Pi_{\rm H}\|_1
 \le C N^4l^{12}\beta^{-2}\exp(-c_*\beta^2(m-1)/l^{12}).
\]
Constants are independent of \(0<|\beta|\le10^{-12}\). For each fixed nonzero \(\beta\) in this small phase range and \(m\ge a N\), exponent \(\gg N/l^{12}\) beats the prefactor and all powers of N. The same holds for \(\beta=N^{-a}\), \(0<a<1/2\), and all positive subpower-magnitude sequences \(N^{-o(1)}\) within this small window. This is a genuine general all-odd complete degree-two weak-phase result. At fixed small dimensionless β the physical kick t is \(\beta/N\), **not** the fixed physical \(\tau\) map as \(N\to\infty\).

## 2. Wider explicit phase budget for the three next finite levels

F10 §2's extension from \(|\beta|\le10^{-12}\) to \(|\beta|\le10^{-9}\) is justified, not a phase extrapolation of an implicit constant. All original Taylor, weighted reciprocal norm and bare/perturbed resolvent estimates keep the same constants because \(15|\beta|\le1.5\cdot10^{-8}\), well within the original series and Neumann bounds. F7's relative operator remainder \(10^7|\beta|^3 b_g\) and scalar remainder \(10^6|\beta|^3 b_g^2\) remain valid; the unchanged strict second-order norm coefficient <2.355 gives \(\|\Delta\|\le2.365\beta^2 b_g+2\varepsilon\) as claimed. In the unchanged (B) radial loss .36\(b_g^2-.017b_g\delta\), all positive errors after squaring and dividing by \(\beta^2 b_g^2\), other than residual-only terms, are bounded by
\[
 2\cdot10^6|\beta|
   +(0.034\cdot2\cdot2.365+2.04\cdot2.365\cdot4.68+
                    2(2.365)^2)\beta^2 <.003.
\]
There is no division by a possible tiny \(b_g\): this is a bound on the coefficient of \(\beta^2 b_g^2\). The residual excess after \(4\varepsilon\), in units \(\varepsilon\), is at most \((.136\cdot4.68+4.08\cdot4.68^2)\beta^2+8\varepsilon<10^{-4}\). Thus \(|z|^2\le1-.717\beta^2 b_g^2+4.0001\varepsilon\). The strict ratio \((2+4.0001\cdot10^{-6})/.717<2.79\) holds, so \(b_g^2\le2.79c\). Also \(\big||z|-1\big|\le c\beta^2\) from this upper bound and the assumed radial lower bound, including when \(|z|>1\). The normalized phase defect obeys \(\delta/\beta^2\le2.365\sqrt{2.79c}+(1+2\cdot10^{-6})c<4.2\sqrt c\) uniformly \(c\le.046\). The relative positive scalar errors in the separate singleton loss bound give \(I\le2.006c\); e.g. normalized coefficient at most \(2+.002\cdot2.79+4\cdot10^{-6}\) plus negligible bounded terms of order \(\beta^2\). The same trace-class factor 3400\(N^4\) remains valid. This verifies the actual claimed widened Schur interface. All estimates stay uniform even at the extremely small c choices used here.

## 3. Literal n42–44: primary/independent alternative arc margins

At these three finite levels the literal \(\beta=N10^{-80}\le10^{-9}\), take \(L=15\cdot10^{40}\), \(c=2000/(\beta^2m_0)\), \(m_0=5N/4\); \(0<c\le.046,\ \sqrt N<L<P_n\). F10's own proof directly applies F8's weighted completion bound with \(t\le22\), \(P/p^t\le5p^{21}\), logarithmic factor <170, and yields
\[
 \eta_0=58/p^3+(17\cdot45\cdot5p^{21}\cdot170)/L
       =.03286366411990549\ldots<.033.
\]
The same-side mixed bound is \(b_{\rm mix}<.0017\) and low cap .84 unchanged. Its sharpened pairing bookkeeping \(V_d\le2\eta I+(M-2\eta)P,\ M=1.84\), is valid since the low value is ≤M and the high one ≤\(2\eta\); at d=0 delete each (different) zero coordinate by its actual invariant orthogonality. Summing the two MUB chart projectors yields
\(4-8\eta-2(M-2\eta)(1+2p^{22}/N)-4b_{\rm mix}>.181\).
No stronger Fourier cutoff is assumed in this primary proof.

**Independent even-layer refinement.** For arbitrary s in the actual F8 conductor calculation, improve (2) to
\[
 |C(h)|/P\le17p^{-t}p^{\lfloor d_h/2\rfloor}.
\]
Odd discriminant valuation \(d_h<t\) leaves zero roots, and at \(d_h=t\) even if t is odd the exact zero-square-root count is \(p^{\lfloor t/2\rfloor}\). All other stationary and imprimitive cases were previously checked. Expand the upper weight via integer layers \(p^{\lfloor d_h/2\rfloor}\le\sum_{j=0}^{u}p^j1_{d_h\ge2j}\), \(u=\lfloor t/2\rfloor\). For each positive j the bad h occupy at most two classes with modulus ≥\(p^j\), so its contribution after weighting by \(p^j\) is at most \(2p^j+2(P/L)H_0\), with the exact same class bound \(H_0=2+\log(2P)\). Summing these integer layers costs \(1+2/(1-p^{-1})<3.05\), giving the improved deterministic estimate
\[
 |F(a)|\le 52p^{-\lceil t/2\rceil}
     +17(1+2\lfloor t/2\rfloor)\frac{P}{L p^t}(2+\log(2P)).
\]
It is valid for complete and incomplete windows by the same geometric coefficient proof, all twist coefficients and conductors, and yields the alternative high cap \(\eta_1<.017122\) for 12≤s≤44. This proof alone permits the older weaker pairing bookkeeping \(V_d\le2\eta_1 I+MP\), yielding the simpler resulting lower \(4-8\eta_1-2M(1+2p^{22}/N)-4b_{\rm mix}>.176\). This independent improvement is not used to repair F10's already valid primary inequality.

With the wider Schur constants in §2, the directed near-kernel upper values at n42/43/44 are respectively about .00005544253, .002273144, .09319890, all strictly below .094 and hence below either lower bound. Therefore the exact same full-cover Fredholm/Cauchy argument yields the complete trace-norm inequality with prefactor \((2.125\cdot10^6)N^5\) and decay exponent \(2000-c\beta^2\). The author's guard \(<10^{-506}\) is safe. My independent directed rational guard is stronger: \((2.125\cdot10^6)N^5<2\cdot10^{361}\) for \(N\le41^{44}\), \(\log_{10}2<.31\), and \(2000-c\beta^2>(507+361.31)\cdot2.30259\); additionally \(\ln10<2.30259\). These strict rational comparisons prove \(<10^{-507}\) through all three levels. Thus the literal finite theorem extends through 44 (no n45 assertion), uniform on each h and \(m\ge5N/4\).

The independent `audit-F10-weak-dense-replay.py` exactly checked all widened scalar/transport constants, both complementary high-conductor/paired bookkeeping choices, both corresponding lower bounds, every late finite upper, and the sharpened exponent. All passed. It is an arithmetic guard, not a new numerical calculation of a high-dimensional transfer operator. The referenced source graph alternative and full operator derivation above are the analytic proof of the separately stronger general theorem.
