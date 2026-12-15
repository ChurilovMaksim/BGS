# Weak Jacobi layers and short return channels of the actual map

BGS-TRACE-755. Quantitative project proof, 15 December 2026. All dimensions below are odd, with the exact native map \(U=e^{i\tau N A}M\), \(\tau=10^{-80}\), and unnormalized trace and nuclear norm. This is stability of the actual full statistic, not its evaluation. It extends the weak-bond method of TRACE-543, not its separate complex marked-shell assertions.

## H1. Quantifiers

Use the raw half shift \(h=2^{-1}\pmod N\), not the ordinary real midpoint. In FM-007 (1) the upper bond at row \(x\) is
\[
 b_N(x)=e^{-i\alpha}(1-\cos14\pi q)(1+\cos2\pi q)/200,\qquad q=(x+h)/N.
\]
Let \(\mathcal Z=(\tfrac17\mathbb Z/\mathbb Z)\cup\{\tfrac12\}\). For \(1\le L\le C_0(N\log N)^{1/6}\) delete *any subset* of the bonds with \(\operatorname{dist}(q,\mathcal Z)\le L/N\), including both orientations. More generally multiply each such bond and its conjugate by \(1-c_x\), \(|c_x|\le1\) real. Write B for the deleted part, \(U_s=e^{i\tau N(A-sB)}M\), \(0\le s\le1\). This modifies only the Jacobi kick; the metaplectic factor is unchanged and does not preserve the resulting slabs.

Let \(z_m(W)=\operatorname{Tr}(W^m)/N\). For any \(H\ge1\) consecutive integers \(I\subseteq[-bN,bN]\), \(b>0\) fixed,
\[
 \left(\sum_{m\in I}|z_m(U_1)-z_m(U_0)|^2\right)^{1/2}
 \ll_{b,C_0}|\tau|\,\frac{L^3}{N}(1+H/\log N)^{1/2}.                 \tag{H1}
\]
All implied constants are independent of the selected bonds and the time weights. For arbitrary complex weights of modulus at most one supported on those clocks,
\[
 \left|\sum_m w_m\big(|z_m(U_1)|^2-|z_m(U_0)|^2\big)\right|
 \ll_{b,C_0} \left(|\tau|\,\frac{L^3}{N}+\tau^2\frac{L^6}{N^2}\right)
              (1+H/\log N).                                           \tag{H2}
\]
Thus on the full Heisenberg band any \(L=o((\log N)^{1/3})\) gives **additive** \(o(1)\), even for a varying signed weight and without any bound on the physical plateau. The square roots of nonnegative bounded-weight energies differ by \(o(1)\) for \(L=o((N\log N)^{1/6})\); this preserves any finite limiting value in either direction and also equivalence of boundedness, but does not assert additive \(o(1)\) for a diverging energy on the larger range. Multiply the right side of (H2) by 16 for the native squared tent. The same proof gives Abel-weight versions by partitioning \(m\ge1\) into blocks of N clocks: in (H1) replace \(b\) by \(j+1\) on block j, with only a factor \(j+1\) on the right, and sum with exponential weights.

## H2. Real interpolation, including growing layers

Let S denote the adjacent sites of the selected bonds, P their projection, D the unchanged diagonal of A. The local geometry in TRACE-543 §§2–3 gives \(|S|\ll L\),
\[
 \|B\|+\|(A-sB-D)P\|\ll L^2/N^2,\qquad \|B\|_1\ll L^3/N^2.
\]
Indeed each zero has at most \(2L+2\) adjacent grid bonds; any bond incident to S lies within \((L+1)/N\) of a zero; the quadratic vanishing is bounded by \(196\pi^2\operatorname{dist}(q,\mathcal Z)^2\); the row and column sums are bounded by twice the maximal adjacent entry, with a further factor at most two for the interpolation. These bounds require no \(L\le\sqrt{\log N}\) hypothesis.

The plane-comb proof fixed_power_plane_comb_flatness.md, statement and §3, is uniform for **all** \(j\ge1\) and sufficiently large odd N, with constant 200. Thus
\[
 R=\lfloor\log N/(8\log400)\rfloor,\quad
 \max_{xy}|(U_0^j)_{xy}|\le200^j/\sqrt N\le N^{-3/8}\quad(1\le j\le R).
\]
Unitary Duhamel and telescoping give \(\|U_s^j-U_0^j\|\ll j|\tau|L^2/N\). For any unit vector g supported on S the Gram of \(\{U_s^{-j}g:0\le j<R\}\) has diagonal one, and off-diagonal row sum bounded by
\[
 C(R L N^{-3/8}+R^2|\tau|L^2/N)=o(1)
\]
uniformly on the entire claimed power-law range. By the Schur test and subdivision into blocks of R clocks, for any unit f,
\[
 \sum_{m\in I}|\langle g,U_s^m f\rangle|^2\le2\lceil H/R\rceil.
\]
By singular value decomposition and Minkowski, the square root of the analogous sum for \(\operatorname{Tr}(Y U_s^m)\) is at most \(\sqrt{2\lceil H/R\rceil}\,\|Y\|_1\) whenever \(Y=PYP\).

Write \(K_s^t=e^{it\tau N(A-sB)}\) and
\[
 Y_s=N^2\int_0^1K_s^t B K_s^{-t}\,dt,\qquad
 \widetilde Y=N^2\int_0^1 e^{it\tau ND}B e^{-it\tau ND}\,dt .
\]
Then \(\|\widetilde Y\|_1\ll L^3\) and \(\widetilde Y=P\widetilde YP\). Duhamel applied on the right of P, using that diagonal evolution preserves P, gives \(\|(K_s^t-e^{it\tau ND})P\|\ll|\tau|L^2/N\) throughout \(t,s\in[0,1]\). Consequently \(\|Y_s-\widetilde Y\|_1\ll|\tau|L^5/N\). Exact differentiation and cyclicity give, for signed m (including zero),
\[
 \partial_s z_m(U_s)=-i\tau\,\frac m{N^2}\operatorname{Tr}(Y_s U_s^m).
\]
No further normalized trace factor occurs on this right side. The supported estimate and the trace-norm remainder yield
\[
 \left(\sum_{m\in I}|\partial_s z_m(U_s)|^2\right)^{1/2}
 \ll b|\tau|\frac{L^3}{N}
      \left(\sqrt{1+H/R}+\sqrt H\,|\tau|L^2/N\right).
\]
The second term is absorbed since \(\sqrt R\,L^2/N=o(1)\). Integrate in s to prove (H1). This interpolation avoids the \(\tau^2 L^5/R\) within-clock remainder from a one-shot expansion; it does not extend that expansion itself to large L.

## H3. Signed comparison and references

For the uncut U, grouping clocks into blocks of R and testing \(\langle e_x,U_0^m e_x\rangle\) gives \(\sum_{m\in I}|z_m(U_0)|^2\le2\lceil H/R\rceil\) by the same Gram proof with a singleton and Minkowski. This also follows from TRACE-749 (F2), or TRACE-689 (C4) on the native band. Apply Cauchy–Schwarz to \(2|z_m||\Delta z_m|+|\Delta z_m|^2\) to obtain (H2). No short-time approximation was propagated to times of order N.

Precedents: FM-007 frozen_seven_cut_reduction.md (1), (15) already transfers the seven nearest cuts and bounded variation weights; TRACE-543 physical_native_heisenberg_weak_bond_shells_20261211.md (4), §§2–5 gives the weak-layer Bessel argument and a distinct multiple-encounter theorem; fixed_power_plane_comb_flatness.md supplies the uniform logarithmic input. The point here is the stronger layer range and general bounded-clock weights by real interpolation. The value of the unmodified or trimmed statistic, and the balanced signed primitive complement, remain uncomputed.

## Exact cyclic first-return restrictions

All traces and Hilbert–Schmidt norms in this note are **unnormalized**, except \(z_m(U)=\operatorname{Tr}(U^m)/N\). The pinned U, actual \(\tau=10^{-80}\), zero phase, odd N, is unchanged. The quantitative restriction is on the signed sum of actual cyclic coordinate histories, not their unsigned weight. The scalar inner-power fact appears in TRACE-727 X2. The matrix Schur argument below also controls an unrooted restriction on any chosen site set and simultaneous removal of all its short consecutive returns.

### R1. Sites and exact visit shells

Choose any d sites \(S\) of the physical coordinate basis, \(P=1_S,\ Q=I-P\), and set on \(\operatorname{ran}P\)
\[
 \Phi(z)=zPU(I-zQU)^{-1}P=\sum_{j\ge1}z^j B_j,\qquad
 B_j=PU(QU)^{j-1}P.
\]
At gap j all \(j-1\) intermediate positions are outside S. The incoming and outgoing P sites need not coincide. The matrix is inner: put \(h=z(I-zQU)^{-1}QU f\), \(f\in\operatorname{ran}P\). Then \(h\in\operatorname{ran}Q\) and \(zU(f+h)=\Phi(z)f+h\), so
\[
  \|\Phi(z)f\|^2=|z|^2\|f\|^2-(1-|z|^2)\|h\|^2.
\]
The rational matrix is analytic and contractive inside the unit disk, unitary on the circle except possibly finitely many removable points. In particular for \(a,b\ge0\), Parseval gives
\[
 \int\operatorname{Tr}((\Phi^a)^*\Phi^b)\,d\theta/(2\pi)
   =d\,1_{a=b}.
\]
Indeed on the circle the product is the appropriate positive power or adjoint and \(\Phi(0)=0\).

For every formal positive m, let \(z_{m,k}\) be the normalized trace with exactly k cyclic positions in S, including each repeated visit. The determinant lemma gives
\[
 \det(I-z(Q+uP)U)=\det(I-zQU)\det_P(I-u\Phi(z)).
\]
Taking formal logarithms,
\[
 z_{m,0}=N^{-1}\operatorname{Tr}(QU)^m,\qquad
 z_{m,k}=\frac m{Nk}[z^m]\operatorname{Tr}_P\Phi(z)^k,\quad k\ge1.      \tag{R1}
\]
Here \(\operatorname{Tr}(QU)^m\) denotes the trace of the mth matrix power. Equivalently mark one of k visits, rotate to that mark, and concatenate k first returns. Counting the labelled dates yields exactly \(m/k\) even on repeated orbits. This proof works unchanged for cyclic restrictions on the successive gap lengths. No random phase is inserted into the final sum.

### R2. High visits

On \(1\le m\le bN\), b fixed, for any integer \(K\ge1\),
\[
 \left(\sum_{m\le bN}\left|\sum_{k>K} z_{m,k}\right|^2\right)^{1/2}
 \le b d \left(\sum_{k>K}k^{-2}\right)^{1/2}\le bd/\sqrt K.
\]
Indeed use (R1), Parseval, the functional \(|\operatorname{Tr}X|\le\sqrt d\|X\|_{\rm HS}\), and orthogonality of matrix powers. This holds even after multiplying each k shell by a prescribed scalar of modulus at most one independent of the clock. It does not imply a bound for the sum of absolute microscopic words.

### R3. Unrooted short-gap cancellation inside all lower visits

Let \(D(z)=\sum_{j=1}^r z^j B_j\), \(\varepsilon=\sup_{|z|=1}\|D(z)\|_{\rm HS}\). Define \(z_{m,\mathrm{keep}}\) by retaining zero visits and all \(1\le k\le K\) for which **every** consecutive cyclic pair of visits to S has forward gap greater than r. Thus an isolated visit has gap m. For the omitted short-gap part with \(1\le k\le K\), replace \(\Phi^k\) by \(\Phi^k-(\Phi-D)^k\) in (R1). By grouping the p marked short slots in cyclic order, the generating function after removing the factor \(m/N\) is
\[
 \sum_{p=1}^K\frac{(-1)^{p+1}}p
  \sum_{\ell_i\ge0,\ \sum_i\ell_i\le K-p}
   \operatorname{Tr}\big(D\Phi^{\ell_1}D\Phi^{\ell_2}\cdots D\Phi^{\ell_p}\big).
\]
The factor \(1/p\) follows by choosing one of the p marked slots, cycling it to the front, then cancelling the k possible positions against \(1/k\). With the first \(p-1\) lengths fixed, the last free sum of powers has \(H^2_{\rm HS}\) norm at most \(\sqrt{dK}\) by R1. Bound the other factor in HS by \(\varepsilon^p\) pointwise on the circle, using the HS norm on one D, the operator norm on all remaining D, and unitarity of \(\Phi\). The number of initial tuples is \(\binom{K-1}{p-1}\), including p=1. Hence
\[
 \boxed{
 \left(\sum_{1\le m\le bN}|z_m(U)-z_{m,\mathrm{keep}}|^2\right)^{1/2}
 \le b\left\{d/\sqrt K+\sqrt{dK}\,\varepsilon(1+\varepsilon)^{K-1}\right\}.}  \tag{R2}
\]
More precisely the two terms bound the high-visit part and the actual union of the low-visit short-gap events separately.

### R4. Literal uniform power range

Put \(A_j=PU^jP\) on P. By the maintained plane-comb statement and §3 of fixed_power_plane_comb_flatness.md, all \(j\ge1\) and large odd N satisfy
\(\|A_j\|_{\rm HS}\le d\,200^j/\sqrt N\). First-return inversion gives
\[
 I+\sum_{j\ge1}A_j z^j=(I-\Phi)^{-1}.
\]
If \(E=\sum_{j\le r}\|A_j\|_{\rm HS}\le1/2\), the formal Neumann expansion of \(\Phi=I-(I+\sum A_j z^j)^{-1}\) through degree r yields
\(\varepsilon\le E/(1-E)\le C d\,200^r/\sqrt N\)
by submultiplicativity. No inverse near \(|z|=1\) is required for this finite coefficient estimate.

Take any fixed \(0<\eta<1/6\),
\[
 1\le d\le N^{1/6-\eta},\qquad K=\lceil d^2 N^\eta\rceil,\qquad
 r=\lfloor c_\eta\log N\rfloor,\quad c_\eta\log200\le\eta .
\]
Then \(K\varepsilon=O(N^{-\eta})\), \(d/\sqrt K\le N^{-\eta/2}\), and
\(\sqrt{dK}\,\varepsilon\le K\varepsilon\). The left side of (R2) is \(O_b(N^{-\eta/2})\). This estimate is uniform over all S chosen before the signed sum, including S depending on N. For any bounded nonnegative weight on these clocks, including the canonical squared tent, the square roots of the two band energies differ by \(O_{b,w}(N^{-\eta/2})\). In particular any finite target holds for one iff it holds for the other. The difference of squared energies is not asserted small without a bound on either energy. Nor is the trace restricted to exactly k visits determined by an unsigned transition probability.

One can also first delete a weak layer by the independent H1–H3 proof and then apply R1–R4 to the cut matrix with a set S of adjacent isolated sites of this size. In fact for \(j\le r\) the elementary estimate \(\|U_{\rm cut}^j-U^j\|\le C j|\tau|L^2/N\) from H2 gives the additional bound \(C\sqrt d\,r^2|\tau|L^2/N\) in E. With \(L\le C N^{1/6-\eta}\) it still gives \(K E=o(1)\) with the same power. The true cut, where the kick is diagonal on S but M is retained, is not required for (R2) itself.

**Boundary.** The coherent lower-visit remainder, including paths not visiting S at all and long-gap histories with successive visits, has not been evaluated. The restricted trace is not a new unitary surrogate. No conclusion on the sign of the central distinct-primitive complement follows without one more estimate.

## Coherent short-return channel compression

Use the same pinned U and exact clock traces as in R1–R4 above. The ports below are **superposition directions**, not deletion of coordinate labels. Unlike the low-visit estimate, this assertion is additive for the full band and imposes no cutoff on the visit count.

### P1. Statement

Let \(S\) be a consecutive interval of \(d\le C N^\beta\) coordinate sites, with fixed \(0<\beta<1\). Choose a lifted interval in the coordinate covering; periodic comb entries are unchanged. Let \(P=1_S\), \(Q=I-P\), \(A_j=PU^jP\), \(B_j=PU(QU)^{j-1}P\), and \(\Phi(z)=\sum_{j\ge1}B_jz^j\) on P as in R1. Let \(\lambda=3+\sqrt8\), \(r=\lfloor c\log N\rfloor\) for any fixed \(c>0\). For every fixed \(D>0\) there is one orthogonal projection \(\Pi\le P\), determined by the uncut short plane kernels (independent of m), with
\[
  \operatorname{rank}\Pi \ \ll_{D,c,C} \lambda^r (1+d/\sqrt N)^2\log N,\qquad
  \max_{1\le j\le r}\|B_j-\Pi B_j\Pi\|_{\rm HS}\ll_{D,c,C} N^{-D}.
\]
For \(\beta<1/2\) the logarithm can be dropped, with the constant allowed to depend on \(\beta\). Thus for \(d\asymp N^\beta\), any \(c\log\lambda<\min(\beta,1-\beta)\) gives a bright space of dimension \(o(d)\). In particular one may take power-size layers next to a true Jacobi weak bond. This plane proof itself applies on the *original* U, and does not assume the same complex kernel for a cut or changed kick.

Replace each first-return coefficient \(B_j\), \(j\le r\), by \(\Pi B_j\Pi\), retaining every longer first return and the no-visit trace unchanged. Let \(z'_m\) be the resulting trace sum from (R1), including every \(1\le k\le m\). For every desired fixed \(a>0\), taking \(D>a+6\) gives
\[
 \sum_{1\le m\le bN}\big||z_m(U)|^2-|z'_m|^2\big|=O_{a,b,c,C}(N^{-a})
\]
for fixed \(b>0\). Equivalently, insert \(\Pi+(P-\Pi)\) at each end of every short return and sum all terms containing at least one dark port \(P-\Pi\). This whole signed difference is negligible on the stated scale, even at unbounded visit counts. The retained transfer still contains all long returns; neither the full energy nor the long-return signs are evaluated here.

### P2. Demodulated analytic endpoint estimate

Use fixed_power_plane_comb_flatness.md §§1–3 with \(h=1/(2\pi N)\). For real Q, q the j-step plane kernel \(K_j(Q,q)\) is the analytic-contour integral of that proof. Center the real internal variables at its unique real maximizer \(u_*\) and use the same saturation contour \(u\mapsto u-i\psi(u)\) in centered coordinates. Write \(S(u+u_*;Q,q)\) for its action, including the base quadratic terms. Put \(c_*=S(u_*;Q,q)\) and let \(l_*\) be its real two-component endpoint gradient there, with \(u_*\) held fixed. No derivative of the choice of stationary point is used.

For complex endpoint shifts \(Z=(Z_1,Z_2)\), \(|Z_1|,|Z_2|\le\sqrt h\), use this *fixed* contour. Bounded Hessians on a smaller common strip give the uniform estimate
\[
 |S(u_*+u-i\psi(u);Q+Z_1,q+Z_2)-S(u_*+u-i\psi(u);Q,q)-l_*\cdot Z|
 \le C(|Z|^2+|Z|(|u_1|+|u_{j-1}|)).
\]
Only the first and last edges involve endpoints. At \(j=1\) omit the internal terms; at \(j=2\) the one internal coordinate is counted twice. The Hessian bound is uniform even at arbitrarily large real endpoints because the base is quadratic and the correction has uniformly bounded strip derivatives. In the source the unshifted imaginary part after removing \(c_*\) dominates \(\frac12\sum u_i\psi(u_i)\). By \(u\psi(u)\ge|u|\min(|u|,a_0)\), for sufficiently small h one absorbs the displayed change at cost \(\frac14\sum u_i\psi(u_i)+C'h\): use Young for \(|u|\le a_0\) and \(C\sqrt h\ll a_0\) otherwise. All constants are independent of j and of the real endpoint lifts. Shrink the fixed saturation height once to preserve a common amplitude strip.

The same dominated integral as in the source thus gives an extension of
\[
 e^{-i(c_*+l_*\cdot Z)/h}K_j(Q+Z_1,q+Z_2)
 \quad\text{bounded by } C_1^j h^{-1/2}
\]
on the complex bidisk, holomorphic in its interior. To identify the extension on the real slice, repeat the source Gaussian-regulator argument at the shifted real endpoints but with the original regulator center and contour. The source §1 allows any fixed real center, the vertical sides vanish with regulator, and the bound above permits its removal. At no point is a complex oscillatory bare integral over the original real contour postulated. The \(C_1^j\) bound follows by replacing the one-dimensional factor in (2) in the source by \(\int e^{-u\psi(u)/(4h)}du\ll\sqrt h\); Jacobians and one-edge amplitudes stay uniformly bounded.

### P3. Rows and columns on each real rectangle

For each image and pair of subintervals of S, choose reference endpoints equal to the subinterval centers, with the appropriate integer added on the input. Take the subintervals of length at most \(c_0\sqrt N\) sites, \(c_0>0\) sufficiently small and absolute. Then the scaled endpoint shifts \(Z/\sqrt h\) are in the real square of radius \(1/4\). By Cauchy on the bidisk, truncating each power before L in the two scaled variables costs at most \(C C_1^j h^{-1/2}2^{-L}\) pointwise there (one may use contour radius \(1/2\)). Restoring the real linear modulation multiplies the output and input factors separately by phases of modulus one. Hence each rectangular approximation has matrix rank at most L: group by powers of the output variable. For \(\beta<1/2\), use S itself as one rectangle, even across a cyclic seam by lifting; the bound improves to \(C C_1^j h^{-1/2}(C_2 d/\sqrt N)^L\). Thus in that case one may take L fixed depending on \(D,c,C,\beta\).

For d comparable to or larger than \(\sqrt N\), a straightforward \(L\asymp_{D,c}\log N\) works, which accounts for the logarithm in the stated bound. No uniform fixed-L claim is needed at the scale \(\sqrt N\).

There are \(O((1+d/\sqrt N)^2)\) rectangles and at most \(\lambda^j\) input images in the exact periodization of each j, with prefactor \(\zeta_N^j/N\). Unfolding endpoints across the origin of the coordinate circle is legitimate because the quotient comb is invariant under integral shifts of the real endpoints; equivalently, split into at most two nonwrapping intervals and cover their Cartesian product by the same number of rectangles up to a constant. The HS error of a matrix bounded entrywise by a number is at most d times that number. Thus choose L as above to obtain estimates \(N^{-D-3}\) for the HS errors of all \(A_j\), \(j\le r\), by approximants whose ranges and adjoint ranges together span a space of dimension
\[
 \ll_{D,c,C}\lambda^r(1+d/\sqrt N)^2\log N,
\]
with the logarithm removable at \(\beta<1/2\) by allowing the constant to depend also on \(\beta\). The orthogonal projection onto this span is \(\Pi\). This is the rank used throughout; it is \(o(d)\) at the stated strict inequality on c.

### P4. Uniform transfer without summing a divergent Neumann bound

From \((I+\sum A_j z^j)(I-\Phi)=(I-\Phi)(I+\sum A_j z^j)=I\),
\[
 B_j=A_j-\sum_{\ell=1}^{j-1}A_\ell B_{j-\ell}
       =A_j-\sum_{\ell=1}^{j-1} B_{j-\ell}A_\ell .
\]
Each \(B_k\) has norm at most one by its exact contraction formula. The two identities control \((P-\Pi)B_j\) and \(B_j(P-\Pi)\) separately by \(jN^{-D-3}\) in HS. Hence for
\(\Phi'(z)=\Phi(z)-\sum_{j\le r}(B_j-\Pi B_j\Pi)z^j\),
\(\|\Phi-\Phi'\|_{H^\infty,\mathrm{op}}\ll N^{-D}\).
Here the prime denotes a substitution, not differentiation. The rational inner property of \(\Phi\) implies \(\|\Phi\|_{\infty}\le1\); write \(\delta=\|\Phi-\Phi'\|_\infty\). Uniformly up to \(k\le bN\), the difference of kth powers has norm at most \(k\delta(1+\delta)^{k-1}\). In (R1) divide by k, estimate the trace functional by d in op norm and each Taylor coefficient by the circle supremum. The trace error per m is \(O_b(dN\delta)\). Since \(|z_m(U)|\le1\) and \(d\le N\), the asserted absolute weighted estimate follows. This argument does not infer positivity, or a gap, for \(\Phi'\).
