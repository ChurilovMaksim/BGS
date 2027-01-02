# Exponentially many linearly independent, order-one real intensities from full native Floquet returns at each individual Heisenberg clock

At \(N=41^n,\ 5N/4\le m\le7N/4,\ \tau=10^{-80}\), keep the actual \(m\)-step twisted traces \(p_\chi=p_\chi(\tau)\), the subgroup \(\mathcal S=G_m[N]^\perp\) of returning sheets with nonzero bare trace, and the nonzero closed \(p_0\) as in 8ab3bcf6. Let \(Q\) be the largest prime-to-\(82\) divisor of the smaller Smith invariant of \(G_m\), so \(\log Q=(m/2)\log(3+2\sqrt2)+O(\log m)\). The full prime-to-\(82\) summand \(H^*\) of \(\mathcal S\) is \((\mathbb Z/Q)^2\); a primitive displacement means an \(\eta\in H^*\) of exact order \(Q\). Use as base field \(\mathscr F\) the actual observation field of **all** 2,41-primary Bloch matrices of **all** tower levels and all rational time probes and derivatives, over any number field of degree at most \(D\). It includes all the original closed zero-fibre matrices. Define the unnormalized, physically referenced two-return intensity
\[
                       I_{\chi,\eta}=|p_{\chi+\eta}-p_\chi|^2 .
\]
This is a nonnegative real number from the two original full returns, not the trace of an isolated kick.

For every sufficiently large tower level, uniformly for **every** clock in the band, all but \(O(e^{-c m})\) of the primitive \(\eta\) satisfy
\[
            \frac1{|\mathcal S|}\sum_{\chi\in\mathcal S} I_{\chi,\eta}
                      =2+O_A(N^{-A})\qquad\text{for every fixed }A.           \tag{1}
\]
For each of those same \(\eta\), at least \(c/N^2\) of the \(\chi\in\mathcal S\) have \(I_{\chi,\eta}\ge1\). More strongly, among those **actual order-one or larger values** are at least
\[
             \frac{c\,\varphi(Q)}{D N^2}
                   =\exp\big(\tfrac m2\log(3+2\sqrt2)-o(m)\big)               \tag{2}
\]
real numbers linearly independent over the entire \(\mathscr F\) (the displayed equality describes the growth of the lower bound for fixed \(D\)). For each fixed \(\epsilon>0\) the chosen values can also all have individual algebraic degree over \(\mathscr F\) at least \(\exp[(\tfrac12\log(3+2\sqrt2)-\epsilon)m]\), or be transcendental. The displacement is held **the same** throughout (1) and (2) at the given clock. No claim is made for every exceptional displacement, for a single prescribed sheet such as zero, or for one zero-twist unmarked spectral statistic. Linear independence is not mutual algebraic independence.

## 1. Conditional norm on the genuine support and primitive-shift decorrelation

With \(R=G_m[N]\), \(\mathcal S=\widehat{G_m/R}=N\widehat G_m\): a multiple-\(N\) character kills \(R\), and the sizes agree. On this subgroup the original finite winding Fourier transform reads
\[
   p_\chi=\sum_{v\in G_m/R} b_v\chi(v),\qquad b_v=\sum_{x\in v+R}\beta_{N,m}(x).
\]
Here \(v+R\) denotes the fibre for any representative; a common unit normalization changes none of the formulas for intensities. It is essential not to replace \(\sum_v|b_v|^2\) by the full-root sum of \(|\beta|^2\) at an arithmetic resonance: these grouped cosets are coherent. The exact conditional energy is instead
\[
         Z_{\mathcal S}=\sum_v |b_v|^2
               =|\mathcal S|^{-1}\sum_{\chi\in\mathcal S}|p_\chi|^2
               =1+O_A(N^{-A}).                                               \tag{3}
\]
The last equality is precisely the \(h=0\) deck in TRACE1613, with TRACE522's physical cover. In that cover the zero-deck lift satisfies \((R_{\rm base}^m-I)x=0\); its physical central character is \(Nx\), in the corresponding (fixed integral change of) Weyl coordinates. As \(x\) traverses the actual returning group, multiplication by \(N\) visits exactly \(N\widehat G_m\) with equal multiplicity. For \(h=0\) there is no nonidentity closing Weyl factor. The descended finite return and its unitary implementation differ at most by a scalar phase and fibre-basis unitary, immaterial to squared modulus. This identifies (3) also for clocks that are neither completely resonant nor fully nonresonant; no assumption of uniform energy on arbitrary subgroups is being made.

The literal one-root bound \(\max_x|\beta_{N,m}(x)|^2\le C e^{-am}\) for some fixed \(a>0\) is the original Gaussian rank-one/unstable-modulus bound (e.g. TRACE1208/1249 or native_all_rational_return_matched_plateau_and_canonical_charge_signed_uniform_compensation.md §2 (4)); it holds without a primitive restriction. Since \(|R|\le N^2\), \(\max_v|b_v|^2\le C N^4e^{-am}\). Split \(G_m/R=H\oplus P\), \(H\cong(\mathbb Z/Q)^2\) and \(P\) its 2,41-primary summand. As in 8ab3bcf6 §1 the size of \(P\) is polynomial in \(m\) (the valuations of the two small primes are \(O(\log m)\)). Therefore
\[
 w_x=\sum_{v:\,v_H=x}|b_v|^2,\quad \sum_x w_x=Z_{\mathcal S},\qquad
                   \max_x w_x\le C(2m)^C e^{-am}.
\]
For \(\eta\in H^*\), the complex correlation of the two true traces averaged over supported sheets is \(\widehat w(\eta)=\sum_x w_x\eta(x)\), up to a harmless conjugation. By finite Parseval normalized over \(\eta\),
\[
     |H^*|^{-1}\sum_{\eta\in H^*}|\widehat w(\eta)|^2
                             =\sum_x w_x^2\le C(2m)^C e^{-am}.
\]
Primitive \(\eta\)'s have relative frequency \(\prod_{p\mid Q}(1-p^{-2})\ge1/\zeta(2)>0\). Thus except for an \(O(e^{-cm})\) fraction of them, the absolute correlation is \(O(e^{-cm})\), for one sufficiently small \(c>0\). Translation preserves the subgroup. Expanding the physical squared difference gives \(2Z_{\mathcal S}-2\operatorname{Re}\widehat w(\eta)\), proving (1). As unitarity gives \(0\le I\le4N^2\), (1) yields at least \(c/N^2\) of the supported sheets with \(I\ge1\), without a fourth-moment, independence, or a typical pointwise approximation.

## 2. At bare the same displaced interferometer sweeps every tame root of unity equally

For a fixed primitive \(\eta\in H^*\), choose \(u\in H\) inducing \(\eta\) under the perfect polarization of the original charge-\(N\) quadratic. This \(u\) has order \(Q\). As in 8ab3bcf6, parametrize \(\chi\in\mathcal S\) by \(y\in G_m/R\); \(\chi+\eta\) corresponds to \(y+u\). At bare, both traces have precisely modulus \(|p_0(0)|\); from (2) there,
\[
  \frac{I_{\chi,\eta}^0}{|p_0(0)|^2}
                =2-\xi-\xi^{-1},\qquad \xi=q(u)^{-1}\langle y,u\rangle^{-1}.
\]
The phase here ranges **exactly uniformly over all of \(\mu_Q\)** for uniform \(\chi\): \(q(u)\in\mu_Q\) since \(Q\) is odd, and the character of \(y\) has exact order \(Q\). This removes the quadratic-value multiplicities of a single unshifted trace and it holds for every primitive displacement, not just for a typical one. Also \(|p_0(0)|^2=|R|\) is a positive rational integer.

The first collective Taylor-coefficient argument of 8ab3bcf6 §3 transfers lower bounds on the degree of any bare individual intensity over \(J=K(\mu_{2^\infty},\mu_{41^\infty})\) to its actual physical value. A phase of order \(s\mid Q\) gives bare degree at least \(\varphi(s)/(2D)\). Among all \(Q\)-th roots, the fraction having order \(<Q^{1-\delta}\) is at most \(\mathrm d(Q)Q^{-\delta}\), by the divisor bound. For each fixed \(\epsilon\), the sheets failing the asserted exponential individual degree form only \(O_\epsilon(e^{-c_\epsilon m})\) of \(\mathcal S\). Intersecting with the actual physical magnitude set from §1 leaves at least \(c/N^2\) of the original supported sheets. This does not transfer a bare inequality or require the phase scores to remain close to their unperturbed values.

## 3. Linear rank persists on the subset selected by actual nonlinear intensities

Let \(A\subset\mathbb Z/Q\) be the set of distinct phase indices in the intersection just obtained, deleting index zero. Uniformity of the bare phase map proves \(|A|\ge c Q/N^2\) even though membership was determined partly at the actual nonlinear parameter. For \(k\in A\) consider the vector of all conjugates of \(\zeta_Q^k+\zeta_Q^{-k}\) indexed by \(b\in(\mathbb Z/Q)^\times\). Its squared norm is \(2\varphi(Q)+2c_Q(2k)\ge\varphi(Q)\), using the Ramanujan sum \(c_Q(j)/\varphi(Q)=\mu(s)/\varphi(s),\ s=Q/\gcd(Q,j)\), as \(Q\) is odd and \(k\ne0\). The complete matrix with all \(Q\) columns has operator norm at most \(2\sqrt Q\): it is the sum of two unit-row-restricted unnormalized Fourier matrices. Hence the span of these selected conjugate vectors has dimension at least \(|A|\varphi(Q)/(4Q)\), by projecting the full squared norm on that span. Any rational linear dependence of the original scalars is a dependence of their conjugate vectors, so their scalar rational linear span has at least that dimension. The same lower bound minus one applies to \(2-\zeta_Q^k-\zeta_Q^{-k}\) by adjoining the rational constant vector.

Since the prime-to-\(82\) cyclotomic field is linearly disjoint from the union of 2,41 cyclotomic fields, this lower rank persists over that union; adjoining \(K\) of degree \(D\) reduces it by at most the factor \(D\). Thus an indexed subset of at least \(c\varphi(Q)/(DN^2)\) of the genuine bare \(I_{\chi,\eta}^0\)'s is linearly independent over \(J\). Their **actual** values are linearly independent over \(\mathscr F\): otherwise clear the finitely many actual denominators, apply Lindemann–Weierstrass to the resulting finite exponential-polynomial identity and take the smallest nonzero Taylor coefficient among the coefficient vector. This is a linear nonzero relation among the same bare intensities over \(J\), impossible. One can choose any representative sheet of each selected phase index from the high-magnitude, high-degree intersection. This proves (2) with the claimed joint properties.

The proof uses TRACE1613's conditional **second** moment and exponential single-root modulus, not a phase-annealed substitute for the full chronological trace. The mean in (1) is over the actual supported returning sheets, whose fraction among all sheets may be as low as \(N^{-2}\) at some clocks. The result gives real, unnormalized order-one readouts on those sheets but does not transfer that strength to the unmarked critical-full pair subtotal at the single closed pin.
