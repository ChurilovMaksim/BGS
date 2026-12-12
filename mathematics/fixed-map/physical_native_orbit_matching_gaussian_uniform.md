# Uniform information-radius profile with bounded-error log quantiles

12 December 2026. **BGS-TRACE-620**, after [the Gaussian transition](physical_native_orbit_matching_gaussian_crossover.md) (GC). Same fixed map, absolute positive rooted pair law, \(m\asymp N\), \(\tau=10^{-80}\). No signed orbit or spectral inference. The analytic input is the normalized Hölder Ruelle gap already used in global assignment I, the positive pressure variance at the half tilt, and the geometric stopping and Gibbs bounds in GC. The two samples are independent until the usual final restriction to distinct primitive orbits.

## 1. Statement

Set \(L=\log m\), \(r=\log(1/\delta)\), and as in GC set
\[
 P=p(1/2),\quad \chi=-p'(1/2),\quad D=1+2P/\chi,
 \quad V=p''(1/2)>0,\quad \sigma^2=\frac{2P^2V}{D\chi^3}.
\]
Write \(W_\delta\) for any of the two one-sided counts of dates with no admissible neighbor, or the optimal injective partial matching deficit \(J_\delta\). For any fixed \(0<a<b<\infty\), there are constants \(C,c>0\) such that, except with probability at most \(C\exp(-c m/L^3)\), **simultaneously** for all three counts and all \(aL\le r\le bL\),
\[
 \left|\frac{W_{e^{-r}}}{m}
     -\Phi\!\left(\frac{Dr-L}{\sigma\sqrt{Dr}}\right)\right|
      \le \frac C{\sqrt L}.
 \tag{Q1}
\]
Here \(\Phi\) is the standard normal cdf. The constants, including the onset, are not asserted uniform in the coupling.

In particular for \(0<u<1\) let \(\mathcal R_u^{(W)}=\inf\{\delta>0:W_\delta\le u m\}\). Uniformly for \(u\) in any compact subinterval of \((0,1)\), on the same type of event,
\[
 \log\mathcal R_u^{(W)}
   =-\frac{L+\sigma\sqrt L\,\Phi^{-1}(u)}D+O(1).
 \tag{Q2}
\]
The three quantile radii therefore agree to **bounded multiplicative factors**, not merely to subpowers. No limiting multiplicative constant is claimed. This does not address complete coverage \(u=0\), which has a different exponent.

## 2. A normal bound uniform over arbitrary past prefixes

Let \(\nu=\nu_{1/2}\) be the stationary symbolic measure. If \(A\) is any positive-probability event on coordinates \(-k,\ldots,-1\), the conditional law of the future \(0,1,\ldots\) has density \(h_A\) with respect to the stationary future, with
\[
 h_A\ge0,\quad \int h_A\,d\nu=1,\quad \|h_A\|_\theta\le C.
\]
Indeed \(h_A=\mathcal L^k1_{A'}/\nu(A)\) for the corresponding forward \(k\)-prefix \(A'\), by transfer duality. The uniform normalized prefix bound follows by summing the atom bounds [normalized periodic transfer](physical_native_two_short_links_absolute_bound.md) §3 (6)–(7), as in the histogram lemma §2. In particular it holds for unions of prefixes and does not require the event to have large probability. The unconditional density 1 is allowed.

For the centered forward Birkhoff sum, uniformly in such \(A\), in \(n\ge1\) and in real \(x\),
\[
 \left|\Pr_\nu\!\left\{\left.
       \frac{S_n^+\phi-n\chi}{\sqrt{nV}}\le x\,\right| A\right\}
                   -\Phi(x)\right|\le C n^{-1/2}.
 \tag{Q3}
\]
Here is a direct proof. Replace the potential by its one-sided Hölder representative \(\psi\) up to a bounded coboundary; the resulting shift of a sum is \(O(1)\), harmless by cdf sandwiching and bounded Gaussian density. For complex \(u\) near zero the analytic operator \(\mathcal L_u=\mathcal L(e^{iu\psi}\,\cdot)\) has the simple eigenvalue \(\lambda(u)=\exp(p(1/2-iu)-P)\), analytic projection and complementary powers bounded by \(C\rho^n\) for a fixed \(0<\rho<1\), by the normalized gap and the spectral contours about its isolated leading eigenvalue and complementary spectrum. Thus
\[
 \int\mathcal L_u^n h_A\,d\nu
    =c_A(u)\lambda(u)^n+\mathcal E_{A,n}(u),\qquad
 |c_A(u)-1|\le C|u|,\quad
 |\mathcal E_{A,n}(u)|\le C |u|\rho^n .
\]
Indeed \(c_A(0)=1\) and the complementary integral at zero vanishes exactly by invariance; use the uniform norm and Cauchy estimates on a slightly smaller disk. Transfer duality gives the characteristic function of the \(\psi\)-sum for real \(u\). Since \(\log\lambda(u)=i\chi u-Vu^2/2+O(|u|^3)\), the centered standardized characteristic function \(f_{A,n}\) satisfies, for \(|s|\le c_0\sqrt n\) with a fixed sufficiently small \(c_0>0\),
\[
 |f_{A,n}(s)-e^{-s^2/2}|
 \le C n^{-1/2}\left[(|s|+|s|^3)e^{-s^2/4}+|s|\rho^n\right].
\]
Use \(u=s/\sqrt{nV}\) and make the exponential remainder in the Taylor exponent at most \(s^2/4\) in modulus.

For clarity, the smoothing bound used here is
\[
 \|F-\Phi\|_\infty\le C/T+
 C\int_{-T}^T |f(s)-e^{-s^2/2}|\,\frac{ds}{|s|}.
\]
For the finite-moment distributions at hand put \(H=F-\Phi\), which is integrable, and convolve with \(K_T(x)=TK(Tx)\), where the even probability density \(K\) is proportional to \((\sin(x/4)/(x/4))^4\). Its Fourier support lies in \([-1,1]\) by four interval convolutions, so Fourier inversion bounds \(\|H*K_T\|_\infty\) by the displayed integral up to an absolute constant, using the Fourier transform of the derivative of \(H\). Choose \(h=C_0/T\) so that \(K_T\) has mass \(>3/4\) on \([-h,h]\). Evaluate the convolution at \(x+h\) for a positive value \(H(x)\), and at \(x-h\) for a negative one. Monotonicity of \(F\) and bounded Gaussian density lose at most \(2h\|\Phi'\|_\infty\) on the central interval, and the tail costs at most \(\|H\|_\infty/4\). Taking suprema proves the stated smoothing inequality. Apply with \(T=c_0\sqrt n\) to prove (Q3). By stationarity the same **unconditional** estimate holds for consecutive backward sums; no time symmetry of the dynamics is invoked.

## 3. Exact stopping inversion without a logarithmic separation loss

Use GC's balanced stopping partition with \(R=r+\log C_*\) for a sufficiently large fixed \(C_*\) and stopping lengths \(n_+,n_-\). Write \(A(z)\) for the full stopped symbolic label and \(p_A=\nu(A)\). These labels are individual cylinder sets on \([-n_-,n_+-1]\); when reading all of them within a common larger window they may equivalently be viewed as padded unions. Uniformly,
\[
 \operatorname{diam}\pi(A)\le\delta,\qquad
 \log p_A=-R-P(n_-+n_+)+O(1),\qquad
 \mu(B(u,C_1\delta))\le C' p_A\quad(u\in\pi(A))
 \tag{Q4}
\]
for each fixed enlargement \(C_1>0\), as in GC (2)–(3). Here \(\pi\) is the Markov projection and \(\mu=\pi_*\nu\). Each length is comparable to \(R\) for large \(R\).

The forward length is the first \(j\) for which the infimum of \(S_j^+\phi\) over all extensions of the observed prefix \([0,j-1]\) is at least \(R\). These infima increase, because \(\inf\phi>0\); their discrepancy from the actual sums is bounded by the common-word distortion \(C_2\). Thus
\[
 \{S_j^+\phi\ge R+C_2\}\subset\{n_+\le j\}
                         \subset\{S_j^+\phi\ge R\}.
\]
Conditional on **any** past prefix event \(A_0\) as in §2, (Q3) implies
\[
 \sup_{x\in\mathbb R}
 \left|\Pr\!\left\{\left. n_+\le x\,\right|A_0\right\}
        -\Phi\!\left(\frac{x-R/\chi}{\sqrt{VR/\chi^3}}\right)\right|
       \le C R^{-1/2}.
 \tag{Q5}
\]
Indeed at integer \(j\asymp R\) the first Gaussian argument is \((\chi j-R)/\sqrt{Vj}\). It equals the displayed argument \(v\) at \(x=j\) times \(\sqrt{R/(\chi j)}\), a factor bounded above and below whose difference from 1 is \(O(|v|/\sqrt R)\). The resulting cdf error is \(O(v^2 e^{-c v^2}/\sqrt R)\). Bounded displacements of the sum threshold and rounding cost \(O(R^{-1/2})\). Outside a sufficiently wide fixed-ratio interval the actual event is impossible or certain and normal tails are exponentially small. The same inversion for \(n_-\) gives (Q5) unconditionally by stationarity of the backward sums.

Crucially, \(\{n_-=j\}\) is itself an event on \([-j,-1]\) alone. Condition on it in (Q5) and average the resulting cdf for \(n_-+n_+\). This incurs error at most \(C/\sqrt R\) and leaves the convolution of the law of \(n_-\) with a normal of mean \(R/\chi\) and variance \(VR/\chi^3\). Replacing \(n_-\) by the same normal costs at most \(C/\sqrt R\), since convolution with a probability measure contracts uniform cdf distance. We have **not** supposed that opposite halves are independent or removed any symbols. By (Q4), cdf sandwiching and bounded normal density, for \(Z=\log(m p_{A(z)})\),
\[
 \sup_{x\in\mathbb R}\left|\nu\{Z\le x\}
   -\Phi\!\left(\frac{x+DR-L}{\sigma\sqrt{DR}}\right)\right|
           \le C R^{-1/2}.
 \tag{Q6}
\]
This handles either convention at atoms by continuity of the comparator. In particular every interval of length one has \(\nu\)-probability \(O(L^{-1/2})\), uniformly whenever \(aL\le r\le bL\).

## 4. Rare labels: weighted coverage, not a hard threshold loss

Call a label low if \(mp_A\le1\), high otherwise. Write \(p_{\rm low}=\nu\{Z\le0\}\). From (Q6), summing geometric series over unit intervals in \(Z\), for each fixed \(C_3>0\),
\[
 \sum_{mp_A\le C_3} p_A (m p_A)\le C L^{-1/2},
 \qquad
 \sum_{mp_A>1}p_A (mp_A)^{-1/2}\le C L^{-1/2}.
 \tag{Q7}
\]
As in GC §4, any observable of one padded window bounded by a fixed constant has empirical average within \(L^{-1/2}\) of its stationary mean except with probability \(C e^{-c m/L^2}\). Partition both half-periods by residue classes with logarithmically large gaps. Each class has \(\asymp m/L\) dates, and the relative product upper of I §4 transfers independent Hoeffding; the \(O(L)\) class factor is absorbed. Include boundary roots in this exception. This applies also to one event fixed by an independent sample, conditionally on that sample.

For a target date with stopped label \(B\), let \(\mathcal A\) be the family of low labels whose projections meet the \(\delta\)-ball around that date. If this family is nonempty, choose \(u\) in such a projection within \(\delta\) of the date. Then \(\pi(B)\subset B(u,2\delta)\), so (Q4) implies \(p_B\le C_3/m\) using the chosen low label. Conversely all the projections in \(\mathcal A\) are in the \(2\delta\)-ball about the target date, hence the sum of their stationary probabilities is at most \(C p_B\), again by (Q4). For the entire target, with labels \(B_j\), the union of the touching low families therefore has stationary probability at most
\[
 \frac C m\sum_{j=0}^{m-1}(m p_{B_j})1_{\{mp_{B_j}\le C_3\}} .
\]
This is \(O(L^{-1/2})\) except with the stated small probability, by (Q7) and the bounded single-window concentration estimate. Conditional on the target, apply the same concentration to the union on the independent source. The fraction of low source dates with any target is bounded by the resulting fraction, hence \(O(L^{-1/2})\). Concentrate the full low count too. Interchanging roles gives both unsupported fractions at least \(p_{\rm low}-C/\sqrt L\) outside these exceptional events.

## 5. Dense labels: overlap summation before concentration

Work first in a stationary symbolic length-\(m\) block, keeping only the middle \(M=m-2h\) dates whose windows fit, \(h=O(L)\) a uniform half-width. For any one stopped cylinder \(A\) of length \(\ell=n_-+n_+\) and probability \(p_A\), let \(X_A\) count its appearances on these dates. Then
\[
 \operatorname{Var}_\nu X_A\le C m p_A .
 \tag{Q8}
\]
For \(1\le j<\ell\), two appearances at lag \(j\) are either incompatible or specify one length-\(\ell+j\) cylinder. Its probability is at most \(C p_A e^{-c j}\), by the Gibbs bounds on the original and extended cylinders evaluated at one common extension, using \(G-P=-\phi/2-P\le-c\). For \(j\ge\ell\) the covariance in absolute value is at most \(C p_A^2\rho^{j-\ell}\) by the normalized transfer gap, as in the histogram lemma (2). Summing the variance identity yields (Q8), including repetitions with very short self-overlap.

The dense-label absolute discrepancy \(T=\sum_{mp_A>1}|X_A-Mp_A|\) thus satisfies
\[
 \mathbb E_\nu T\le C\sum_{mp_A>1}\sqrt{mp_A}\le C m/\sqrt L
\]
by (Q7). The Doob bound of [histogram anti-concentration](physical_native_orbit_histogram_anticancellation.md) §4 applies unchanged: reveal one symbol at a time, and couple futures given any two possible revealed prefixes to agree after \(C_4L\) letters except with probability \(m^{-3}\) by the uniform prefix transfer gap. With agreeing tails, at most \(C_4 L+2h+1\) retained date labels can change and each changes \(T\) by at most two, by disjointness. Otherwise the change is at most \(2m\). Thus every martingale increment is \(O(L)\) uniformly. Azuma gives
\[
 \Pr_\nu\{T>\mathbb E_\nu T+m/\sqrt L\}\le C e^{-c m/L^3}.
\]
Transfer to the actual rooted law by domination of length-\(m\) cylinders (histogram lemma §5): each such cylinder supports at most one repeating word and its corresponding off-boundary root has weight at most a fixed multiple of the stationary cylinder mass by the Gibbs lower bound and I (1). The omitted endpoint dates and replacing \(M\) by \(m\) cost \(O(L)\) in summed discrepancy. Boundary roots remain exponentially rare.

Apply on each orbit and match as many identical high-label occurrences as possible. Positions are then within \(\delta\) by (Q4). At least \(m(1-p_{\rm low})-C m/\sqrt L\) injective matches result, giving the complementary upper bound on the deficit fraction. Since this fraction dominates both unsupported fractions, all three are within \(C/\sqrt L\) of \(p_{\rm low}\) outside an event of probability \(C e^{-c m/L^3}\).

## 6. Uniformity and inversion

For a fixed \(r\in[aL,bL]\), (Q6) at zero gives the stated profile: replacing \(R=r+\log C_*\) by \(r\) costs \(O(L^{-1/2})\) since the comparator derivative is bounded by \(C/\sqrt L\) on this whole interval and also on a bounded enlargement. All constants above are uniform there. Take a unit grid in \(r\) including the endpoints, with \(O(L)\) grid points. The resulting union cost is absorbed in the tail; use monotonicity of each unmatched count in \(r\) and the comparator derivative bound between adjacent grid points. This proves (Q1).

For (Q2), take an interval \(a<1/D<b\). At \(r_0=(L+\sigma\sqrt L\,\Phi^{-1}(u))/D\) the comparator equals \(u+O(L^{-1/2})\) uniformly on the stated compact set. In a bounded neighborhood of \(r_0\) its derivative is bounded below by \(c/\sqrt L\) for large \(m\), uniformly for these \(u\), since the normal density there is bounded below. Evaluating at \(r_0\pm C_5\) for a sufficiently large fixed \(C_5\) brackets \(u\) strictly even with (Q1)'s error. Monotonicity then proves (Q2), without assuming continuity of any empirical count. Restricting to distinct primitive orbits preserves the assertions by I §1.

Neither the variance nor the radii in this statement are about Floquet eigenphase gaps. They describe the geometry of two independent weighted classical root lists.
