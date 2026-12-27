# One randomly chosen interior point detects the full circular Gibbs specification

**Scope.** Deterministic circular arrays of \(N\) labels on a circle of unfolded length \(N\), seen from one common uniform origin, with fixed \(\beta>0\). The theorem replaces an \(n\)-fold resampling in every fixed window by one uniformly selected particle and a single real integral. It does not assert that the fixed kicked-cat unitary passes either residual. No independent physical randomness, fixed density of every ergodic component, count-square bound, uniform sampler spectral gap, or Gibbs identity conditional on an undetected mark is assumed. The proof uses the pre-residual compactness lemma of TRACE-1584 and a deterministic exterior estimate of Kuijlaars–Miña-Díaz (KMD). No claim of historical priority.

## 1. Statement and directly evaluable test

Write \(P_N\) for the stationary law of the unwrapped array, \(I_A=[-A,A]\) for a fixed positive integer \(A\), \(n=\xi(I_A)\), and \(z_s(y)=\exp(2\pi i(s+y)/N)\), where \(s\) is the uniform origin in unfolded units. Let \(\chi_N\) be the monic polynomial of all the eigenvalues on the circle. \(Q_{N,A}\) leaves the exterior unchanged. If \(n=0\) it does nothing; otherwise choose one of the \(n\) **labels** \(x_i\) uniformly. Replace it in \(I_A\) with density with respect to \(dy\) proportional to
\[
 q_i(y)=\left|\frac{\chi_N(z_s(y))}{z_s(y)-z_s(x_i)}\right|^\beta .
\]
Use the polynomial quotient, including at the removable zero. No factor involving the original derivative at the deleted label is needed. All other labels, including the other interior labels, are retained. \(K_{N,I}\) denotes the usual full circular Gibbs heat bath: retain exterior and count, and use the \(\beta\)-power of all internal and internal-to-exterior chords in the joint density of the new interior. When using the periodic representative, a changed label's periodic copies are changed as well.

For \(F_\phi(\xi)=\exp(-\int\phi\,d\xi)\), \(\phi\in C_c(\mathbb R),\phi\ge0\), consider
\[
  (O_\beta)\qquad P_N(F_\phi-Q_{N,A}F_\phi)\longrightarrow0
       \quad\text{for all such }\phi\text{ and each integer } A\ge1 .
\]
Each finite residual is a spatial average of scalar ratios. On \(n>0\), for large enough \(N\) that the compact probe sees at most one copy of each replaced particle, its integrand is
\[
 \frac1n\sum_{i=1}^{n}F_\phi(\xi-\delta_{x_i})
 \left[e^{-\phi(x_i)}
   -\frac{\int_{I_A} e^{-\phi(y)}q_i(y)\,dy}{\int_{I_A}q_i(y)\,dy}\right].
\]
The integrand is zero for \(n=0\). The formula concerns differences of bounded test expectations, **not** total variation between a deterministic fibre and a continuous density.

**Theorem.** \((O_\beta)\) is equivalent to the vanishing bounded Laplace residual for \(K_{N,I}\) on every fixed bounded rational interval \(I\). Each subsequential weak limit is a stationary finite-intensity canonical **line** \(\beta\)-DLR law. In particular at \(\beta=2\) it is a mixture of scaled sine processes, with the full circular Green restrictions of TRACE-1584/1585/1593. Any of the previously justified selectors, for example absence of a vacuum weak component on every subsequence, therefore gives weak unit Sine\(_2\). This last selection is not automatic. No classification at \(\beta\ne2\) is asserted.

## 2. Passing the one-point kernel to the limit

Here is the existing ingredient used from TRACE-1584, §2, (2)–(5); it precedes and does not assume any resampling identity. Along every weakly convergent subsequence of \(P_N\), pass further if necessary. There are jointly \(X\sim P\), an almost surely finite real \(h\) (not assumed determined by \(X\)), and compensators \(h_N\) such that, simultaneously for all fixed centered integer windows, the inside labelled multiset and the exterior logarithmic weight obey local weak convergence and
\[
 W_{N,A}(y)+yh_N\Rightarrow W_A^X(y)\text{ in }C(I_A),\quad h_N\Rightarrow h,
 \qquad
 W_A^X(y)=\operatorname{pv}\sum_{|u|>A}\log|1-y/u|.
\]
Here \(W_{N,A}\) is the sum of log exterior chord ratios, normalized to be zero at \(y=0\). The common compensator is obtained by a slowly growing Poisson smoothing; its weak tightness follows from the Herglotz subunit-power bound rather than a second moment. Exact prelimit intensity one gives tightness, stationarity of \(P\), intensity at most one, and no atoms at deterministic endpoints. Both one-sided spatial densities of \(X\) exist and agree, say \(m\); \(m=0\) occurs only on the vacuum. The symmetric principal value \(\sum 1/u\) at infinity exists almost surely, and \(\sum_{|u|>1}u^{-2}<\infty\).

Represent the joint convergence almost surely if desired. Count and ordered inside coordinates, with multiplicity, then stabilize/converge on every fixed interval with no point on its boundary. Divide each remaining interior chord by the constant \(2\pi/N\); the factors converge uniformly in the trial variable. Thus for each fixed \(i\) the **unnormalized**, constant-adjusted candidate density converges uniformly to
\[
  e^{\beta W_A^X(y)-\beta h y}\prod_{j\ne i,\,x_j\in I_A}|y-x_j|^\beta .
\]
Its integral is strictly positive even if there are input collisions: it vanishes only at finitely many interior coordinates, and the exterior potential is finite and continuous on the compact window. This proves convergence of normalized one-particle integrals, including bounded local Laplace values. Bounded convergence and \((O_\beta)\) imply
\[
   P(F)=\mathbb E_\Pi[(Q_{A,h}F)(X)]                                      \tag{1}
\]
for each integer \(A\). Initially \(F\) is a local Laplace probe; such probes determine laws, so (1) holds for all bounded Borel \(F(X)\). It need not hold for tests depending on \(h\).

The limiting configuration is simple. Use (1) with the number of excess coincident labels in \(I_A\), multiplied by \(\mathbf1_{n\le B}\), a bounded Borel test. If a redundant label is selected this excess drops by exactly one; otherwise it stays unchanged, almost surely, since the candidate has a Lebesgue density. The excess can only decrease and the decrease has positive conditional probability whenever there is a repeat and \(n\le B\). Take all \(B,A\).

## 3. A one-particle neutral-potential lemma

Fix a typical simple \(X\) with \(m>0\); now let \(A\to\infty\) through the positive integers. Put \(n=\#I_A\sim2mA\), \(t_j=x_j/A\) and \(\mu_A=n^{-1}\sum\delta_{t_j}\). The two one-sided densities give \(\mu_A\Rightarrow dt/2\) on \([-1,1]\). For each possible deletion define
\[
 L_{A,i}(t)=\frac{2}{n}\left(W_A^X(At)+\sum_{j\ne i}\log |t-t_j|\right),
 \quad V(t)=(1+t)\log(1+t)+(1-t)\log(1-t).
\]
Constants from the internal factor \(A^{\beta(n-1)}\) do not depend on the trial location. Uniformly in the deleted label,
\[
 \limsup_{A\to\infty}\ \sup_{i,t\in[-1,1]}L_{A,i}(t)\le-2,\qquad
 \sup_i\left|\frac1{|J|}\int_J L_{A,i}(t)\,dt+2\right|\to0                 \tag{2}
\]
for every fixed closed interval \(J\subset(-1,1)\) of positive length. In the first supremum \(i\) ranges over the inside labels and \(t\) over \([-1,1]\).

For the exterior apply [KMD, Proposition 1.5, (1.22)–(1.24)](https://arxiv.org/pdf/1703.02349) to the simple doubled-infinite configuration \(mX\) at radius \(mA\). Its two-sided labeling obeys \(p_j/j\to1\), and the symmetric reciprocal sum converges; the exterior slope tends to zero. The log of their squared exterior product on the scaled argument \(t\) is exactly \(2W_A^X(At)\). The upper bound with \(V(t/\alpha)\), then \(\alpha\downarrow1\), gives \(2W_A^X(At)/n\le -V(t)+o(1)\) uniformly up to the endpoints. The lower bound with \(V(\alpha t)\) gives uniform convergence to \(-V\) on each interior compact (choose \(\alpha\) close enough there).

For the interior, truncate \(\log|t-s|\) from below at \(-B\). The resulting kernel is continuous on the compact square, so the weak convergence of \(\mu_A\) gives uniform convergence of the integrals in \(t\). Removing one mass costs \(O((1+B)/n)\) in the upper bound. For the limiting uniform law, removing the truncation costs \(O(e^{-B})\) uniformly in \(t\) by integrating on \(|s-t|<e^{-B}\). Since
\[
          2\int_{-1}^1\log|t-s|\,ds/2=V(t)-2 ,
\]
this gives the first claim. For the second, \(s\mapsto |J|^{-1}\int_J\log|t-s|\,dt\) is continuous and bounded on the entire compact interval, including \(s\in J\). Weak convergence applies directly and omitting any one term costs \(O_J(1/n)\). Fubini against \(dt/2\) gives the claimed cancellation with the exterior. No pointwise lower bound for the interior product, which actually has zeros, is used.

The deleted-label-independent conclusion of (2) is that when \(h>0\) the trial particle tends to the **left** endpoint on the \(A\)-scale; when \(h<0\) it tends to the right endpoint. Indeed its \(t\)-density is proportional to
\[
       \exp\{(\beta n/2)[L_{A,i}(t)-2hAt/n]\}.
\]
For \(h>0\), \(2hA/n\to h/m>0\). Fix \(0<\delta<1\). Bound the integral over \([-1+\delta,1]\) using the uniform upper estimate in (2), and bound the whole partition integral from below by the integral over \(J=[-1+\delta/4,-1+\delta/2]\), using Jensen and the second estimate. The two exponents differ by a negative constant times \(n\) for all sufficiently large \(A\), uniformly in \(i\). For \(h<0\) reflect. There is no uniformity requirement as \(h\to0\) or across realizations.

## 4. Expelling a hidden field with an unmarked edge count

Let \(E_{A,\delta}=\{y\in I_A:|y|>(1-\delta)A\}\). Apply (1) to the **unnormalized** edge count times \(\mathbf 1_{n\le B}\). Only one point changes, the full count is conserved, and then \(B\to\infty\) is harmless for the bounded difference. Consequently
\[
 \mathbb E_\Pi\!\left[\mathbf1_{n>0}\frac{\#(X\cap E_{A,\delta})}{n}\right]
     =\mathbb E_\Pi[\mathbf1_{n>0}\Pr(\text{trial point in }E_{A,\delta}\mid X,h)].
\]
The left side tends to \(\delta\,\Pr(m>0)\). On \(m>0,h\ne0\) the conditional probability on the right tends to one by (2). All its other contributions are nonnegative. Fatou gives \(\Pr(m>0,h\ne0)\le\delta\,\Pr(m>0)\). Let \(\delta\downarrow0\). Thus \(mh=0\) almost surely without any claim that (1) holds after conditioning on \(h\). On the vacuum the transition is the identity regardless of \(h\); hence \(P=P Q_{A,0}\).

## 5. The finite-fibre Gibbs lemma and return to the circle

The exterior and \(n\) are invariant under \(Q_{A,0}\). Disintegrating stationarity over those variables gives conditional stationarity on almost every such fibre (use bounded products with outside/count tests and a countable determining class). For \(n>0\) lift the unordered law by a uniform random labeling. The transition commutes with label permutations, so this symmetrized lift is stationary: both its image and itself are exchangeable lifts of the same unordered law. Let \(G\) be the normalized labelled Gibbs density proportional to
\[
      e^{\beta\sum_j W_A^X(y_j)}\prod_{j<k}|y_j-y_k|^\beta
\]
on \(I_A^n\). It is positive Lebesgue-a.e. Each single-coordinate heat bath is the corresponding conditional expectation under \(G\); the uniform random scan \(Q\) is therefore reversible with respect to \(G\).

To see uniqueness without a mixing-rate assertion, condition on a coordinate-update schedule. Once every coordinate has been refreshed, the final vector has a joint Lebesgue density: the vector of all successive draws has a density by iterated conditioning, and the final coordinates are distinct entries of this vector. The chance a coordinate has not been selected after \(k\) updates is at most \(n(1-1/n)^k\) (for \(n=1\) take \(k\ge1\)). Thus any invariant probability is \(\ll G\). Write \(f=d\nu/dG\). Reversibility and stationarity imply \(f=Qf\), \(G\)-a.e. Strict concavity of \(u/(1+u)\), Jensen, and preservation of \(G\) force \(f(y)=f(x)\) for \(G(dx)Q(x,dy)\)-a.e. transitions. Iteration gives the same for \(Q^n\); its component which updates coordinates \(1,\ldots,n\) in order has positive weight and strictly positive Lebesgue-a.e. density for every initial configuration (each forbidden equality is a hyperplane). Thus \(f\) is a.e. constant and \(\nu=G\). This includes fibres with no uniform bound on the number, configuration, or potential. \(n=0\) is trivial.

It follows that \(P\) has the full canonical line specification on each \(I_A\); on every smaller interval the same statement follows by conditioning the finite Gibbs density further (the additional exterior is finite; normalization constants independent of trial coordinates cancel). For any fixed bounded rational \(I\), enclose it in an \(I_A\). The finite circular full kernel on \(I\) converges along the joint subsequence to its line counterpart on \(m>0\): combine the exterior of \(I_A\) from §2, where now \(h=0\), with the finitely many retained labels in \(I_A\setminus I\); internal chord factors converge uniformly. On the vacuum there is no replacement. A normalized density remains well-defined exactly as before. Hence the finite circular full residual tends to zero along every subsequence. At \(\beta=2\), the classification, Green restrictions, and separately hypothesized selections in the statement follow from TRACE-1576/1584/1585/1593; true weak Sine without an additional selector is not implied.

## 6. Converse and precise scope at general beta

For \(\beta=2\), TRACE-1584 §3 applied to the full residual gives \(mh=0\) for the **same type of joint limit**, and full conditional Gibbs stationarity of \(P\). The one-step limit in §2 is therefore invariant and all its bounded residuals vanish. Merely knowing the marginal law were a sine mixture would not justify dropping a hidden field; its absence on positive material matters here.

For fixed arbitrary \(\beta>0\) the full-kernel tilt-expulsion proof is unchanged by the exponent. More explicitly, on \(m>0\) the full reference empirical measure on \(t\in[-1,1]\) has limiting variational functional, at speed \(\beta n^2/2\),
\[
 J_\gamma(\nu)=\iint \log|s-t|\,d\nu(s)d\nu(t)-\int V(t)\,d\nu(t)
                         +\gamma\int t\,d\nu(t),\qquad \gamma=-h/m .
\]
KMD's exterior comparisons in §3 give the global upper and local lower estimates needed here. If \(\gamma\ne0\), the true limit \(\nu_*=dt/2\) is not a maximizer: replacing it by \((1+bt)\,dt/2\) changes the untilted functional by \(O(b^2)\), since its first variation cancels by the log integral in §3, and changes the tilt by \(\gamma b/3\). Take small \(b\) of the appropriate sign. Shrinking the support slightly away from the endpoints preserves the strict improvement and leaves a bounded density. For this trial measure a Jensen integral lower bound on the partition function gives its \(J_\gamma\) at the displayed speed: the volume-versus-product-density cost has logarithm \(O(n)\). For empirical measures in a closed neighborhood of \(\nu_*\) a uniform upper bound follows by truncating the logarithm from below at \(-B\), taking the supremum of the resulting continuous functional on that neighborhood, and then \(B\to\infty\) using compactness. Its supremum is strictly less than the trial value for a sufficiently small neighborhood (upper semicontinuity of \(J_\gamma\)). Hence the resampled empirical measure avoids such a neighborhood asymptotically. By contrast the original empirical measure converges a.s. to \(\nu_*\) on \(m>0\), and is defined as \(\nu_*\) on the vacuum. Apply full unmarked stationarity to the bounded distance from \(\nu_*\) at each fixed \(A\), then Fatou as \(A\to\infty\): this again excludes \(m>0,h\ne0\). Full conditional Gibbs stationarity follows exactly as for \(\beta=2\), so its one-particle marginal transition is invariant. This proves the claimed equivalence without importing an unproved uniqueness theorem for infinite-volume Sine\(_\beta\).

## 7. References, scope of verification, and possible guards

- A. B. J. Kuijlaars and E. Miña-Díaz, [Universality for conditional measures of the sine point process](https://arxiv.org/pdf/1703.02349), *J. Approx. Theory* **243** (2019), 1–24, [DOI](https://doi.org/10.1016/j.jat.2019.03.002). §3 above uses deterministic Proposition 1.5 only; Theorem 1.3 enters the previously established beta-two line classification.
- [TRACE-1584, §2 and §3, immutable source revision](https://github.com/ChurilovMaksim/BGS/blob/55fa9da5d3592569ece1ffceb689dc223926c411/mathematics/fixed-map/circular_beta2_residual_vacuum_tilt_selection.md), and [TRACE-1576/1577, line classification](https://github.com/ChurilovMaksim/BGS/blob/55fa9da5d3592569ece1ffceb689dc223926c411/mathematics/fixed-map/stationary_beta2_dlr_density_mixture_and_weak_transfer.md). Source snapshot, not an assertion about merge or branch checks. The old finite counterexample/handoff and (C) bounds on finitely many native levels are not infinite obstructions to \((O_\beta)\).
- Suggested independent finite replay (not a proof or a reported run): on distinct small circular arrays compare the polynomial quotient against direct chord products, the \(n=0,1\) branches, and the one-step change of the edge count. On the symmetric integer lattice, compute an artificially tilted one-particle update stably via log-sum-exp on increasing boxes for both signs; the updated point should approach the two different edges, whereas the old edge fraction is \(\delta+o(1)\). Such a replay uses a model, not the physical native array.
- Suggested limited Lean targets: the exact one-update edge-count difference; the abstract inequality \(0\le p\le\delta q\) for all \(0<\delta<1\), \(0\le q\le1\), implies \(p=0\); strict-concavity equality in a finite-state reversible fibre analogue. Do not mark the analytic compactness, KMD input, continuous-fibre uniqueness or full theorem Lean-verified on the strength of finite lemmas.
