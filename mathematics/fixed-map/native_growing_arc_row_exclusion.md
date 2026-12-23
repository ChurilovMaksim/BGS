# Quantitative native kinetic-row exclusion on a growing number of moving arcs

**Claim:** `BGS-TRACE-1110`.

Use the original \(U_N=e^{iN\tau A_N}M_N\), \(\tau=10^{-80}\), \(N=41^n\), unchanged zero-boundary map, real Hamiltonian \(A_N=\operatorname{Op}_N(g)\), and actual classical Anosov map \(F\) in the convention \(U_N^{-j}A_NU_N^j\sim\operatorname{Op}_N(g\circ F^j)\). For any exact normalized eigenstate \(\psi_a\) with eigenvalue \(\lambda_a\), define its positive native row law
\[
  \nu_{a,N}=\sum_b |\langle\psi_b,A_N\psi_a\rangle|^2
                                    \delta_{\lambda_a/\lambda_b}.
\]
The following uses the independently derived finite small-log Husimi word entropy lemma from the Nonnenmacher hyperbolic dispersive/EUP argument, stated explicitly in §1. It is not a consequence of merely weak-limit AC or weak convergence of these rows.

**Growing-arc claim.** There exist \(c_1,c_2,c_3>0\), independent of native dimension and eigenstate, such that for every sufficiently large native \(N\), every integer \(1\le k\le c_1\log N\), and every union \(E\) of at most \(k\) moving circle arcs of angular radius at most \(c_2/k\),
\[
                           \nu_{a,N}(\mathbb T\setminus E)\ge c_3.       \tag{1}
\]
Thus any fixed or logarithmically growing collection of very narrow Pell teeth cannot hold all but a fixed part of an actual row. This does not control unions of \(O(N)\) interlacing teeth or imply \(P_{jT}\) or unweighted BGS decay. It yields the uniform all-eigenstate bound
\(\int |z^h-1|^2\,d\nu_{a,N}(z)\ge c_4>0\) at every moving \(1\le|h|\le c_1\log N\), by taking the \(|h|\) root neighborhoods.

## 1. Finite entropy input and its needed conditional form

Let \(\mu_{a,N}\) be the Husimi probability of the actual eigenstate, so \(\int f\,d\mu_{a,N}=\langle\psi_a,\operatorname{AW}_N(f)\psi_a\rangle\). A fixed fine smooth square grid partition has functions \(\varphi_i=\pi_i^2\), \(\sum_{i=1}^{B}\pi_i^2=1\), with supports inside a slight enlargement of their respective grid cells. For \(x\) sampled from \(\mu_{a,N}\), draw labels \(L_t\) independently **conditional on x** with probabilities \(\mathbb P(L_t=i\mid x)=\varphi_i(F^t x)\). This is only a way to define the classical smooth word law of the Husimi measure, not a simultaneous quantum measurement claim.

The finite entropy lemma gives a constant \(b_*>0\) such that, if \(J_*=\lfloor c_\tau\log N\rfloor\) with \(c_\tau>0\) sufficiently small, these actual smooth word laws satisfy
\[
                     H(L_0,\ldots,L_{J_*-1})\ge b_* J_* .                \tag{2}
\]
This holds uniformly over actual eigenstates and a fixed finite set of fine shifted grids. The constant \(b_*\) is taken from the strict native expanding-Jacobian versus maximal Lyapunov margin; it need not shrink as the fixed smoothing width is decreased, while \(c_\tau\) and the onset may shrink. The input is the finite Ehrenfest pressure inequality and short-block subadditivity, not the limiting Kolmogorov--Sinai conclusion. See the accompanying finite entropy proof; the primary dynamical input is [Nonnenmacher, Entropy of Chaotic Eigenstates, §§3.8–3.9 and 5.3–5.5](https://arxiv.org/pdf/1004.4964).

Fix an \(L\) independent of dimension. For some \(b'>0,c'>0\), at all \(M\le c'\log N\),
\[
                   H(L_0,\ldots,L_{L-1}\mid L_L,\ldots,L_{L+M-1})
                                \ge b' L .                              \tag{3}
\]
Here is the quantitative reduction from (2). Smooth product words of length \(M+L\) at shifts \(0\le t\le J_*\) have total-variation difference between shifted and initial distributions \(O(N^{-\eta})\), after choosing all log coefficients sufficiently small. Indeed fixed-order derivatives of each word product are bounded by \(\exp(C(M+L))\) uniformly in word (all factors lie in \([0,1]\)); exact eigenstate stationarity under \(U^t\), log-time Egorov, and anti-Wick/Weyl equivalence give a power-small per-word error, and summing \(B^{M+L}\) is harmless at this small coefficient. Fixed-seminorm AW equivalence here follows from the decay of the coherent-state characteristic function: \(\|\operatorname{AW}_N(f)-\operatorname{Op}_N(f)\|\ll N^{-1/2}\sum_v(1+|v|)|\hat f(v)|\). Entropy continuity for the fixed finite word alphabet size \(B^{M+L}\) gives \(o(1)\) for both entropies in the conditional entropy and thus for the conditional difference, uniformly in the shift.

Now split the total length \(J_*\) into \(L\)-blocks, leaving a suffix of length in \([M,M+L-1]\). Reverse chain rule bounds entropy of each earlier block, given its entire later record, by its entropy given the first \(M\) subsequent labels. Approximate stationarity replaces all such terms by the one in (3) plus \(o(1)\). The suffix entropy is at most \((M+L)\log B\). Therefore
\[
 b_* J_*\le (M+L)\log B+(J_*/L)\big(H(L_0,\ldots,L_{L-1}\mid L_L,\ldots,L_{L+M-1})+o(1)\big).
\]
Choose \(c'\) sufficiently smaller than \(c_\tau b_*/\log B\); for large \(N\) this gives \(b'=b_*/2\).

## 2. Finite observations, a small-prediction contradiction, and the shifted grid

Use the audited actual finite signed observation map \(H=(g\circ F^j)_{j\in\mathcal J}\) with a fixed finite uniform fiber bound \(M_H\). For any fixed \(\rho>0\), compactness gives \(d_0>0\) so every preimage \(H^{-1}(B(y,d_0))\) is covered by at most \(M_H\) phase-space balls of radius \(\rho\), also for y off the image. Otherwise take \(M_H+1\) pairwise \(\rho\)-separated points in preimages at radii decreasing to zero and extract a common exact fiber. This is the only fiber consequence needed here.

Take \(L\) large so \((\log M_H)/L < b'/4\), and \(p_0\in(0,1/2)\) small so \(h_2(p_0)/L+p_0\log B<b'/4\). Choose a fixed tiny edge radius \(r>0\) and a sufficiently dense fixed finite set of grid translates so that for every actual row measure some grid has
\[
 \mu_{a,N}\!\left(\bigcup_{t=0}^{L-1}F^{-t}
               \{x:\operatorname{dist}(x,\partial\text{grid})\le r\}\right)
                                       \le p_0/2 .
\]
Indeed for a uniform finite \(q\times q\) set of translates within one grid cell, the fraction of shifts having any **fixed** point in the \(r\)-edge neighborhood is \(O(r+1/q)\), with grid-mesh-dependent constant. Union over the fixed L times and integrate; no invariance of \(\mu_{a,N}\) is needed. Fix all soft partition transitions within \(r/2\) of their edges before applying (2), and take the minimum log coefficient over the finitely many shifts. A convenient smooth square partition is obtained by normalizing translated nonnegative smooth preliminary bumps \(\pi_i\) by \((\sum_i\pi_i^2)^{1/2}\), with exactly one nonzero bump away from edges. The support diameters remain below the small hyperbolic local scale.

Choose \(2\operatorname{Lip}(F)^L\rho<r\), then the corresponding \(d_0\). Suppose a predictor \(\widehat H=(\widehat H_j)_{j\in\mathcal J}\), a function solely of the future labels \(L_L,\ldots,L_{L+M-1}\), has
\[
             \mathbb E\,|H(x)-\widehat H|^2 < p_0 d_0^2/2 .                \tag{4}
\]
Call an outcome good if the prediction error is \(<d_0\) and the first L positions miss the edge neighborhoods. Its complement has probability \(p\le p_0\). For fixed future labels, good points are within the covered H-preimage (at most \(M_H\) balls). Two such points in one ball have the same first L grid name: their orbit distances at each of those dates are \(<r\) and the first point avoids the edges, so they cannot lie in different cells. Outside the transition neighborhoods their soft past labels are deterministic. Thus conditional on the future and the good flag, at most \(M_H\) past names occur. The bad portion has at most \(B^L\). The binary flag inequality bounds the conditional entropy by
\[
                     h_2(p)+\log M_H+pL\log B < b'L/2,
\]
contrary to (3). This uses finite-\(N\) conditional entropy, not continuity of infinite conditional expectations.

## 3. Analytic small-set annihilator with bounded coefficients in \(\ell^2\)

Suppose E is contained in k arcs of radius \(\delta/k\), centers \(\zeta_j\); repeat centers if fewer. A fixed integer \(\ell\) will be chosen below. Let \(r_k=1-(2k)^{-1}\), \(\xi_j=\zeta_j^\ell\), and define on the closed disk
\[
       f(z)=\prod_{j=1}^k
              \frac{1+r_k}{2}\frac{1-\bar\xi_j z}{1-r_k\bar\xi_j z}.
\]
On the unit circle each factor has modulus at most one, since
\((1+r)^2|1-t|^2\le4|1-r t|^2\) for \(|t|=1\); the difference is \(2(1-r)^2(1+\Re t)\). The constant coefficient is \(a_0=f(0)=(1-1/(4k))^k\ge3/4\). Near any \(\xi_j\), regardless of whether the other arcs are separated, \(|f(e^{i\theta})|\le 2k\,d(\theta,\arg\xi_j)\) because the corresponding denominator has modulus at least \(1-r_k\).

Let \(J_D\) be a positive normalized Jackson kernel of Fourier degree \(\le D\) and first angular moment \(O(1/D)\). One can take a normalized fourth power of the sine quotient with order \(m\asymp D/2\); the central region of radius \(1/m\) and the \(O(m^{-3}|\theta|^{-4})\) tail directly give the moment bound. Convolution on the circle produces an **analytic** polynomial \(p_D(z)=\sum_{d=0}^D a_d z^d\) with the same constant coefficient, \(\|p_D\|_\infty\le1\), and \(\sum_d|a_d|^2\le1\). Positivity and the preceding one-factor pointwise bound give
\[
       |p_D(z^\ell)|\le 2\ell\delta+C k/D \qquad(z\in E).
\]
Take \(D=\lceil C_* k\rceil\) with fixed \(C_*\) sufficiently large and \(\delta>0\) sufficiently small after fixing \(\ell\). This makes the polynomial uniformly as small on E as required by (4), while retaining a nonzero constant coefficient and bounded sup norm. In particular no \(2^k\) polynomial amplification appears.

## 4. A fixed future-record predictor, with disjoint windows

For the fixed fine soft grid, the set of points compatible with a signed word of length \(2K+1\) has diameter \(O(e^{-cK})\), uniformly over words. Indeed any two compatible points have all signed pairwise orbit distances within the fixed small cell-support diameter. For the near-cat \(F\), in adapted stable/unstable coordinates the lifted difference vectors obey an averaged derivative uniformly close to the cat or its inverse at each short displacement; the unstable-dominant cone expands forward and the stable-dominant cone backward. Lifts agree by the small support radius. One of the initial directions dominates, yielding the bound by propagation in the corresponding direction. Equivalently this is the usual two-sided finite Bowen-ball contraction for a uniformly hyperbolic diffeomorphism.

Choose a fixed \(K\) so large that g varies by at most a small \(\epsilon>0\) on every such compatible set. For each compatible signed word \(w\) choose a value \(b_w\) of g there, and for empty compatibility choose any fixed bounded value. Define the smooth symbol
\[
       b(x)=\sum_w b_w\prod_{t=-K}^{K}\varphi_{w_t}(F^t x).
\]
This is the conditional mean of \(b_w\) at x; \(\|b-g\|_\infty\le\epsilon\) and its conditional variance is at most \(\epsilon^2\). All its derivative constants are fixed, though they can depend on this K and the selected shift. Put \(\mathsf B_N=\operatorname{Op}_N(b)\); fixed-symbol AW equivalence gives \(\|\mathsf B_N-A_N\|\le\epsilon+o(1)\).

Choose a **fixed** \(\ell>2K\) with \(\ell-K+\min\mathcal J\ge L\). For each delay \(j\in\mathcal J\) and each \(d=1,\ldots,D\), the word \(w(d,j)\) uses dates
\([d\ell+j-K,d\ell+j+K]\). These dates lie in the future after the L block. For fixed j they are disjoint as d varies. Define
\[
     \widehat H_j=-\Re\left(a_0^{-1}
                  \sum_{d=1}^D a_d\, b_{w(d,j)}\right).
\]
Conditionally on x the variances of the summands in d add, since the windows are disjoint and soft labels are sampled independently at each date. Consequently the conditional mean is the same expression with \(b(F^{d\ell+j}x)\), and the conditional variance is \(\le a_0^{-2}\epsilon^2\sum_{d\ge1}|a_d|^2\). We do not multiply any approximation error by a growing coefficient \(\ell^1\) norm. This is why \(\ell\) stays fixed and \(k\) can be proportional to \(\log N\), rather than losing a \(\log\log N\) factor.

For the remaining deterministic prediction error use the exact row polynomial identity. Let \(A_j=U_N^{-j}A_NU_N^j\). For each fixed delay \(j\),
\[
 \left\|\sum_{d=0}^D a_d A_{d\ell+j}\psi_a\right\|^2
       =\int |p_D(z^\ell)|^2\,d\nu_{a,N}(z).
\]
Pull \(U_N^{-j}\) outside; the remaining polynomial is evaluated on \(\lambda_a^\ell U_N^{-\ell}\) acting on \(A_N\psi_a\). Replacing \(A\) by \(\mathsf B\) only in the nonconstant terms costs at most
\(\|p_D-a_0\|_\infty\,\|(A_N-\mathsf B_N)\psi_a\|\le2\epsilon+o(1)\),
again by the exact unitary polynomial identity. This bound is crucial: replacing each term separately would lose \(\sqrt D\,\epsilon\).

Provided \(D\ell+K+\max\mathcal J<L+c'\log N\), ordinary native log-time Egorov transfers the squared norm of this combination to its classical Husimi squared norm
\[
 \int\left|a_0 g(F^j x)+\sum_{d\ge1}a_d b(F^{d\ell+j}x)\right|^2d\mu_{a,N}(x)
\]
up to \(o(1)\), uniformly in \(D,j\), the eigenstate and arc centers. To check this, \(\sum |a_d|\le\sqrt{D+1}\) and the fixed-order derivative bounds of the symbols composed with at most \(C\log N\) iterates grow exponentially in that time. The finite Egorov error is power-small after taking the time coefficient small; their sum costs at most \(\sqrt{D+1}\). The squared-symbol product and AW/Weyl errors are still power-small by the same derivative bounds. All finite shifted choices use the smallest log coefficient among them.

If \(\nu_{a,N}(\mathbb T\setminus E)\) is sufficiently small, the polynomial bound of §3 and the fixed total row mass bound make the exact polynomial norm sufficiently small. Choose fixed \(\epsilon\), the fixed polynomial target value on E, and the outside mass threshold small enough in this order relative to \(p_0d_0^2,|\mathcal J|\). The deterministic prediction error and conditional variance then sum to (4), which is impossible. The future horizon condition holds for every \(k\le c_1\log N\) after taking \(c_1\) small, since \(D=O(k)\) and \(\ell,K\) are fixed. This proves (1).

## 5. Exact limitation at native Pell scale

For \(1\le|h|\le c_1\log N\), apply (1) to the \(|h|\) roots and their radius-\(c_2/|h|\) arcs (shrink \(c_2<\pi\) if necessary). Outside them \(|z^h-1|\ge2\sin(c_2/2)\), proving the stated row deficit. At \(h=jT\asymp N\) the same arc theorem prevents all but \(c_3\) of a row's mass from fitting into any selected \(c_1\log N\) microscopic Pell teeth, but does not estimate its mass on the **whole** Pell comb. The obstruction is not semantic: replacing any fixed circle law \(\sigma\) by its rounding to the nearest \(T\)-th root yields a comb-supported law whose signed moments differ from those of \(\sigma\) by \(O(|m|/T)\) through the entire logarithmic Egorov corridor; Haar even matches all such nonzero moments exactly. Finite logarithmic input alone cannot exclude this interlacing. No moving rank \(N^\delta\), microscopic UI, or canonical fixed-pin BGS limit is inferred.

## 6. Native logarithmically growing rank and short-moving-clock consequences

For a commuting diagonal \(X=\operatorname{diag}(x_a)\) supported on any indices whose actual eigenvalues lie in a union of \(k\le c_1\log N\) arcs of the allowed radii, each supported row has Hamiltonian weight at least \(c_3\) outside that support. Indeed multiplication by \(\lambda_a\) and inversion take the support arcs to arcs of the same radii, and the row law gives (1). The exact two ordered crossing sums then give
\[
                        \|[A_N,X]\|_{2,N}^2\ge2c_3\|X\|_{2,N}^2 .
\]
In particular this holds for actual commuting operators of rank at most \(c_1\log N\) (use simplicity, or for a normal commuting operator diagonalize on each native eigenspace). For a diagonal \(X\) with \(\|X\|_{2,N}=1\), if a largest entry has magnitude \(M\ge2\sqrt{N/(c_1\log N)}\), there are at most \(4N/M^2\le c_1\log N\) entries with magnitude \(\ge M/2\). The same outgoing-row estimate gives \(\|[A_N,X]\|_{2,N}^2\ge c_3 M^2/(2N)\) by summing both ordered directions involving this one entry. This is a quantitative logarithmically growing-rank improvement over diagonalization of the fixed-k results, not a spectral estimate on the physical early multipliers \(jT\).

The detailed finite-entropy input used in §1 is recorded in the [finite-log Husimi entropy proof](finite_log_husimi_entropy_actual_map.md), including the midpoint-Egorov regrouping that removes any exponential count of the discarded earlier histories.
