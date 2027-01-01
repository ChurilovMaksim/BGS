# Large exponentially thin leaf overlap forces many polynomially near-horizontal sections
**Scope.** Under the Hilbert-bundle hypotheses of the foregoing groupoid spectral representation, suppose the stable and unstable transport actions satisfy a finite-time transverse commutator modulus stated below. A large exponentially thin joint spectral overlap forces a large near-kernel of a bounded Wilson connection Dirichlet form, for actual open transports along both leaves, at the almost-Heisenberg energy scale. No dimension-uniform upper bound on this near-kernel is asserted. Throughout \(d=N^4\) in the actual degree-two application, and all constants at any fixed derivative order are uniform in \(N\).

## 1. Statement
Let \(A(s),B(u)\) be the two strongly continuous unitary actions, with selfadjoint generators \(P_s,P_u\). Assume exact clock conjugation by a unitary \(\mathcal U\) with hyperbolic dilation factors \(\lambda,\lambda^{-1}\), uniform own-leaf generator derivative bounds as in the preceding theorem, and, for small \(|v|\) and arbitrary real \(s\), the bound
\[
\|[B(v),A(s)]\|\le C(|v|+\sqrt{|s v|}).
\tag{1}
\]
Here the bracket is an operator difference, and the large-displacement bound may be capped by 2. In the actual scalar-free holonomy charts (1) follows from exact open transport composition, finite-cutoff transverse base derivative \(C|v|\lambda^J\) and tail \(C|s|\lambda^{-J}\); choose \(J\) balancing these two bounds, and use \(T_v-I=O(|v|)\). There is no assumption of independent actual deck conjugacies.

For \(w=\exp(-N^\beta)\), \(0<\beta\le1\), suppose
\[
\mathcal C(w,w)=\|1_{|P_s|\le w}1_{|P_u|\le w}\|_{\rm HS}^2\ge c_0 N.
\tag{2}
\]
Then for any fixed polynomial length \(L=N^D\), there is a positive trace-class contraction \(Q_N\) on sections with \(\operatorname{Tr}Q_N\ge c_0 N\) and
\[
\operatorname{Tr}(\mathcal E_L Q_N)
 \le C\frac{\log^2N}{N^\beta}\operatorname{Tr}Q_N,
\quad
\mathcal E_L=f(L P_s)+f(L P_u),\quad f(t)=\frac{t^2}{1+t^2}.
\tag{3}
\]
Consequently the spectral projection of the true bounded connection form \(\mathcal E_L\) at threshold \(C'\log^2N/N^\beta\) has rank at least \(c_0N/2\), for a suitable enlarged \(C'\). One may equivalently use averaged finite-shift energies on the polynomial leaf intervals; the scalar multipliers are comparable. This is an actual large-rank converse, not a proof that this rank is small.

## 2. Hyperbolic near-invariant spectral filter
Write \(F(a,b)=\mathcal C(a,b)\); it is nondecreasing in both widths, obeys \(F(a,b)=F(\lambda a,\lambda^{-1}b)\), and is bounded by \(C d\) for both widths at most one by the trace-class directional tail estimate. Consider the symmetric scale range \([w,\sqrt w]\) and partition its logarithm into blocks of length \(C_1\log N\). By (2), and \(d=N^4\), total logarithmic growth of \(F(t,t)\) is \(O(\log N)\); there is an interior block with multiplicative ratio \(1+\eta\), where
\[
\eta=O(\log^2 N/N^\beta).
\]
Choose its centre \(t\). Discrete hyperbolic dilation allows width \(a\asymp N^{-B}\) and \(b=t^2/a\), with \(B\) an arbitrarily large fixed constant. By increasing the selected block length constant, all widths reached by simultaneous enlargement/shrinkage by \(\lambda^{\pm C_2\log N}\), and their rebalancing to symmetric widths (within fixed factor \(\sqrt\lambda\)), have overlap ratios within \(1+O(\eta)\). In particular all these widths lie inside the chosen block after rebalancing.

Fix an even smooth real \(\chi\) with \(0\le\chi\le1\), equal to one on \([-1/2,1/2]\) and zero outside \([-1,1]\). Define \(S_a=\chi(P_s/a), U_b=\chi(P_u/b), C=S_a U_b\). The trace overlap comparison by positive filter squares gives \(\|C\|_{\rm HS}^2\ge F(a/2,b/2)\ge c_0N\); trace class follows by the directional rank-one expansion. To compare widths and clock-conjugated filters, choose common outer projectors \(P_+,Q_+\) and inner ones \(P_-,Q_-\) covering the block. Each filter lies between the corresponding inner and outer projectors, with the difference supported on the difference of these projections. The squared HS error of replacing \(S_a U_b\) by \(P_+Q_+\) is at most a fixed multiple of \(F_+-F_-\): replace one factor at a time, use the projection supports and positive trace, e.g.
\[
\|(S_a-P_+)Q_+\|_{\rm HS}^2\le\operatorname{Tr}(Q_+(P_+-P_-)Q_+),
\]
and similarly on the other side. The same holds for all clock-rescaled filters with \(|j|\le C_2\log N\). Thus
\[
\|\mathcal U^j C\mathcal U^{-j}-C\|_{\rm HS}
 \le C\sqrt\eta\,\|C\|_{\rm HS}.
\tag{4}
\]
Choose the block length constant to accommodate the fixed polynomial parameters used below; it does not depend on \(N\).

## 3. From near-clock rigidity to both open leaves
The stable action directly satisfies \(\|(A(s)-I)C\|_{\rm HS}\le |s|a\|C\|_{\rm HS}\). For the unstable action use (1) and the smooth Fourier convolution functional calculus,
\[
\|[B(v),S_a]\|\le C(|v|+a^{-1/2}\sqrt{|v|}).
\tag{5}
\]
The Fourier transform of \(\chi\) is Schwartz, so the two moments in this estimate are finite. A bounded operator estimate cannot be multiplied by the infinite rank of a spectral projection. The required Hilbert--Schmidt estimate is instead obtained directly from the deck Fourier basis \(e=\phi_{k,j}\):
\[
C=\sum_e |S_a e\rangle\langle U_b e|.
\]
For \(|k|>F=N^{B'}\), the summable directional product bound gives tail trace norm \(O_m(d F^{-m+2})\), uniformly for both widths at most one. For the \(O(dF^2)\) remaining terms, generator moment or direct translation gives \(\|(B(v)-I)e\|\le C|v|(1+F)\). Together with (5), the trace-norm triangle estimate yields
\[
\|(B(v)-I)C\|_{\rm HS}
\le C dF^2(a^{-1/2}\sqrt{|v|}+|v|(1+F))
 +O_m(dF^{-m+2}).
\]
Take \(m,B'\) fixed sufficiently large, and \(v=\lambda^{-j}u\) with \(j=C_2\log N\) large enough for all \(|u|\le N^{D'}\), where \(D'\) is any desired fixed power. The right side is \(o(1)\). Exact hyperbolic normalization of \(B\), then (4), gives
\[
\|(B(u)-I)C\|_{\rm HS}\le C\sqrt\eta\|C\|_{\rm HS}+o(1).
\]
For the stable side choose \(B\) large enough that \(N^{D'}a\) is below this same error. These are simultaneous genuine open-transport defect bounds, not asserted invariance under the pinched finite holonomy matrices. Integrating finite-shift energies over \([-L,L]\) yields (3) for \(Q_N=C C^*\); the scalar multiplier \(2-2\operatorname{sinc}(L t)\) is bounded above and below by constants times \(f(Lt)\). Since \(C\) is a contraction, \(0\le Q_N\le I\). Positivity and the spectral theorem give \(\operatorname{Tr}((I-1_{\mathcal E_L\le C'\eta})Q_N)\le C\operatorname{Tr}Q_N/C'\), hence the asserted high rank for large \(C'\).

**Independent audit.** Exact overlap partition and trace/Hilbert--Schmidt factorization, multiplicative pigeonhole, simultaneous filter HS bounds, finite directional-basis tail regularization, actual open-leaf modulus, hyperbolic conjugation, and minmax have been independently reviewed. A small near-horizontal rank would close this route, but the currently proved exact-charge heat theorem is about a dephased system and is not sufficient. Neither (2) nor (3) gives the desired native frame-potential bound on its own.
