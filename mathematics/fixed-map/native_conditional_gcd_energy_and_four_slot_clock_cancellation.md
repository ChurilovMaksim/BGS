# Native conditional gcd energy, high repetition affinity, and four-slot carrier-resonant cancellation

**Registry:** BGS-TRACE-1901. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Native fixed-map raw signed theorem.** Literal \(N=41^n\), \(\tau=10^{-80}\), structural integer cat \(L\), \(\lambda=3+2\sqrt2\), \(H=\log\lambda\), \(G_m=\ker(L^m-I:\mathbb T^2\to\mathbb T^2)\). Fix \(0<a<b\le5\). For all macroscopic periods \(aN\le m\le bN\), let \(b_m(x)\) be the actual full-root W6 coefficient, or its restriction to least-period-\(m\) roots, extended by zero as needed. Its negative-clock version is \(\overline{b_m}\). The common W6 scalar calibration is harmless. No phase reassignment, extra spectral averaging, or approximate set selector is used.

This theorem closes the selected four-slot two-shore equal-sum sector at the actual carrier-zero-sum normalization, a case left unestimated by TRACE1897's \(r=2\) all-clock bound. It also deletes dense repeated relative-displacement words of high repetition order by actual positive weight. No bound on the unconditioned four-point product, full canonical pair scalar, or Sine₂ is claimed.

## 1. Statement

For a displacement \(v\in G_m\), write \(W_m(v)=\sum_{x\in G_m}|\beta_m(x+v)\beta_m(x)|\) for the actual unmodified full-root absolute pair weight. Let \(d_j(v)=[L^{j+1}v]_c-L[L^jv]_c\) be its exact half-open centered carry digit and \(\sigma_m(v)=\#\{j\bmod m:d_j(v)\ne0\}\). For every \(g\mid m\), there exist native constants \(c,C>0\) and a fixed alphabet bound \(A\) such that
\[
 \sum_{v\in G_g\setminus\{0\}} W_m(v)
 \le C\big[(1+A e^{-c m/g})^g-1\big]
 \le C A g e^{-c m/g}\exp(A g e^{-c m/g}).                           \tag{1}
\]
For every fixed \(D>0\), some \(\gamma_D>0\) gives a uniform \(O_D(N^{-D})\) bound in (1) whenever \(g\le\gamma_D N/\log(2N)\). The positive bound includes all full-root pairs, hence any primitive/distinct restriction, and allows dense repeated carry words lacking long blanks. A union over all qualifying divisors of \(m\), with one extra \(O(N)\) cost at worst, gives arbitrarily high inverse-power additive deletion on the full original signed normalized pair band. This is not a bound for unrestricted displacements.

For the conditional consequence, use unnormalized root characters \(\widehat f(\chi)=\sum_{x\in G_m} f(x)\overline{\chi(x)}\). Let \(f\) be \(b_m\), its conjugate, or one of these composed with \(\pm L^t\) for any integer \(t\), and optionally restricted to its true primitive roots. For each \(\theta\in\widehat G_g\), take the uniform probability on its extension characters \(\{\chi\in\widehat G_m:\chi|_{G_g}=\theta\}\). Then, uniformly in that extension fiber,
\[
 \left|\mathbb E_{\chi|_{G_g}=\theta}|\widehat f(\chi)|^2
                         -\sum_{G_m}|f|^2\right|
                 \le \sum_{v\in G_g\setminus\{0\}}W_m(v).                \tag{2}
\]
In particular the conditional energy is \(O(1)\) for \(g\le\gamma_1 N/\log(2N)\) and indeed equals its unconditional diagonal up to \(O_D(N^{-D})\) at the corresponding threshold. There is also the elementary unconditional bound \(C|G_g|\) on every such conditional energy, independently of (1).

For four slots choose arbitrary signed frequencies \(\epsilon_i m_i\), \(m_i\in[aN,bN]\cap\mathbb Z\), \(\epsilon_i\in\{+1,-1\}\), satisfying the actual common-origin carrier resonance \(\sum_{i=1}^4\epsilon_i m_i=0\). For each tuple independently choose a single affine row
\[
                    \sum_{i=1}^4 s_i L^{t_i}x_i=\eta,\qquad
             s_i\in\{+1,-1\},\quad t_i\in\mathbb Z,\quad \eta\in\mathbb T^2,      \tag{3}
\]
with each \(x_i\in G_{m_i}\). The signs \(s_i\) in the geometric row are independent of the complex phase signs \(\epsilon_i\). Dates \(t_i\) and offset \(\eta\) may vary arbitrarily with the clock tuple, but are predetermined, not chosen as a function of its unknown roots or their phases. Let \(S^\mathrm{dp}(\mathbf m,\epsilon;s,t,\eta)\) be the exact signed root subtotal with row (3), primitive roots and all four geometric orbit labels distinct. The corresponding \(S\) may instead use full or primitive roots without distinctness. Then for fixed signs and bounded Fourier clock weights,
\[
  \boxed{\quad
   \frac1{N^4}
    \sum_{\substack{\mathbf m\in[aN,bN]^4\cap\mathbb Z^4\\
                   \sum_i\epsilon_i m_i=0}}
        |S^\mathrm{dp}(\mathbf m,\epsilon;s,t,\eta)|
                   \le C_{a,b}\frac{\log(2N)}{N}.\quad}                    \tag{4}
\]
The same bound holds for \(S\). Summing all sixteen sign choices preserves the order. The absolute value here is after each exact root score, not before. Arbitrary further bounded clock selectors and a bounded order-four carrier Fourier weight preserve this order, with a factor at most their supremum norms (and can only improve the bound if bounded by one). A deterministic list of \(K_N\) different affine rows, if used as a disjoint union of actual selected sectors, costs at most \(K_N\) times the bound; no overlap multiplicity correction or arbitrary root-wise row choice is supplied. This is a genuine additive \(o(1)\) deletion at physical fourth factorial normalization, including the previously unresolved \(r=2\) equal-two-shore case of TRACE1897. The result is not a claim that the unmarked fourth cumulant is supported on (3).

## 2. Positive periodic displacement estimate: inherited affinity and exact folding

The independently established native result in physical_arithmetic_radical_suppression_20261204.md §1, equation (2), gives
\[
              W_m(v)\le C\exp[Cm/N^2-c_\tau \sigma_m(v)].                 \tag{5}
\]
It is also explicitly used in physical_uniform_signed_winding_entropy_20261204.md §1 and native_critical_sparse_carry_signed_entropy.md. This fixed-pin Hellinger inequality is **not newly claimed here**. Its periodic phase-map weights are exactly the actual full W6 squared amplitudes up to the uniform pressure comparison, not independent path probabilities.

For clarity, here is an independent proof of the required affinity mechanism with the exact native Fourier anchors, including the uniformity at arbitrarily moving sampled times. In the structural coordinates let \(\mu=h_*m_{\rm area}\) be the genuine physical area Gibbs equilibrium for the fixed geometric unstable potential \(-\phi\), pressure zero. For \(m\le5N\), the actual W6 ground and full-root modulus weights satisfy
\[
 |\beta_m(x)|^2\le C e^{-S_m\phi(x)},\qquad \sum|\beta_m(x)|^2\le C
\]
by TRACE1208/1249/1312 and the \(O(m/N^2)\) comparison of actual modulus pressure. The exact uniform native first-response source physical_native_all_frequency_uniform_first_response_and_peak_orbit_20261208.md gives nonzero coefficients \(z(v)=\int e(v\cdot y)d\mu(y)\) at \(v_1=(7,0),v_2=(0,1)\); the third \(v_3=L^\mathsf T v_2=(-2,3)\) has \(z(v_3)=z(v_2)\ne0\) by invariance. These are precisely the explicit anchors cross-checked in TRACE1878 and TRACE1296, at the literal coupling, not generic orbit phases. The three characters detect every point: simultaneous values one imply \(7y_1=0,y_2=0,2y_1=0\) modulo one. Hence on the compact subset of torus distance \(\ge1/8\) from zero,
\[
       \max_{r=1,2,3}|(e(v_r\cdot y)-1)z(v_r)|\ge\Delta>0
\]
with a fixed strictly positive (possibly extremely tiny) constant.

For any displacement \(v\), put \(M(v)=\#\{j\bmod m:\|[L^jv]_c\|_\infty\ge1/8\}\). Select greedily from those dates at least \(c_q M(v)\) dates separated by a fixed large gap \(q\) (cyclic thinning also works; using only ordinary dates in \(0,\ldots,m-1\) suffices). For each selected \(j\), choose an anchor \(v_j\) with the above discrepancy for \(L^jv\), put \(c_j=e(v_j\cdot L^jv)\), and a unit scalar \(u_j\) so \(\Re(u_j(c_j-1)z(v_j))\ge\Delta\). The real, centered, uniformly bounded Lipschitz tests
\[
 X_j(x)=\Re(u_j c_j(e(v_j\cdot L^j x)-z(v_j))),\qquad
 Y_j(y)=\Re(u_j(e(v_j\cdot L^j y)-z(v_j)))
\]
each have mean zero under \(\mu\), and for \(y=x+v\) obey the exact identity \(Y_j(y)=X_j(x)+\Re(u_j(c_j-1)z(v_j))\ge X_j(x)+\Delta\). Thus at least one of the two empirical averages deviates from its mean by \(\Delta/2\) in the required direction.

Here is the quantitative concentration step, uniform over the chosen times and coefficients. The native mixing Hölder Gibbs code has the exponential relative positive block estimate for two cylinder blocks at gap \(\ell\), \(\mathbb E(FG)\le(1+C e^{-c\ell})\mathbb E F\,\mathbb E G\), independently of block lengths, exactly the input proved/used in TRACE1296 “Weighted sub-Gaussian estimates from the geometric Gibbs measure.” Approximate each time-zero character test by its conditional mean on a fixed-radius \(r_0\) cylinder; uniform Hölder coding diameter and the finite anchor set permit error at most \(\Delta/16\), independently of the unit scalar coefficients and the dates. Its mean is preserved, and all approximants have fixed bounded ranges. For \(|s|\le1\) every centered approximant obeys \(\mathbb E e^{sX}\le e^{C_1s^2}\), e.g. by the exponential's Taylor bound on the fixed bounded range. For \(K\) selected observations at time distance \(q>2r_0\), repeated relative mixing on the full earlier cylinder block gives
\[
 \mathbb E e^{s\sum X_j}
 \le e^{C_1 s^2 K}(1+C_2e^{-c_2(q-2r_0-1)})^{K-1}.
\]
It applies equally to negative \(s\) and the other observables. Choose a sufficiently small fixed \(s>0\) proportional to \(\Delta\), then a fixed \(q\) sufficiently large that the mixing loss is at most \(s\Delta/16\) per factor. Exponential Markov then gives \(C e^{-c K}\) for either wrong tail at fixed threshold \(\Delta/4\). Errors from the chosen cylinder approximation are already below the threshold margin. No growing-time Egorov or independence of the samples is used.

For transfer to actual periodic roots, take sufficiently small ordinary forward \(m\)-Bowen balls around each distinct root. They are disjoint: if two periodic roots stayed within twice this small radius at every date, their real centered differences would follow the homogeneous recurrence (integer discrepancy norm \(<1\)), and periodicity and hyperbolicity would force zero. The uniform Gibbs lower bound gives each ball probability \(\gtrsim e^{-S_m\phi(x)}\). Choose its radius also small enough that every one of the finitely many Fourier anchors changes by at most \(\Delta/16\) at each of the sampled dates in \(0,\ldots,m-1\). Each periodic root in a bad tail has its entire Bowen ball within the corresponding stationary slightly enlarged bad tail, hence its total actual squared-amplitude mass is \(O(e^{-cK})\) by disjointness and the pressure comparison. This uses all sampled dates at once, not a separate loss per clock. Split the exact sum \(W_m(v)\) according to which endpoint satisfies its wrong-tail criterion; Cauchy–Schwarz bounds each part by the square root of that bad squared mass times the uniformly bounded full squared mass. Consequently
\[
                     W_m(v)\le C e^{-c M(v)}.
\]
Every nonzero centered carry has at least one endpoint at sup distance \(\ge1/8\), since \(1+\|L\|_\infty=8\), so \(M(v)\ge\sigma_m(v)/2\). This rederives (5) in the needed uniform band with the actual anchor triple; the earlier separated-time proof already obtains the carry-sensitive conclusion. It also confirms the far-date version without a genericity assumption on the actual fixed pin.

Now the decisive new folding observation is elementary. For \(v\in G_g\), \(g\mid m\), all centered representatives and their literal integer carries are \(g\)-periodic, including half-open seams, hence
\(\sigma_m(v)=(m/g)\sigma_g(v)\).
The bounded alphabet has at most \(A=80\) nonzero digits because \(\|d_j\|_\infty\le4\). A full period-\(g\) centered cyclic word determines at most one \(v\): a difference of two lifts with the same digits solves the real homogeneous periodic recurrence, and \(L^g-I\) is invertible over \(\mathbb R\). The all-zero word occurs only at zero. Thus at most \(\binom gk A^k\) members of \(G_g\setminus0\) have exactly \(k\) nonzero period-\(g\) digits. Apply (5), absorb \(e^{Cm/N^2}\) in the fixed band, and sum over \(k\ge1\). The binomial sum and \( (1+z)^g-1\le gz e^{gz}\) prove (1). In particular when \(g\le\gamma_D N/\log(2N)\) we have \(e^{-c m/g}\le (2N)^{-ca/\gamma_D}\); choose \(\gamma_D\) so that \(g A(2N)^{-ca/\gamma_D}=O(N^{-D})\). This is substantially stronger than paying the full toral kernel size \(e^{Hg}\) against \(e^{-cm/g}\), which would only allow \(g=O(\sqrt N)\).

## 3. Exact conditional character normalization

For an extension character fibers over \(\theta\in\widehat G_g\), choose one extension \(\chi_0\); such an extension exists for every character of a finite Abelian subgroup. Every other extension equals it times a uniform character in the annihilator of \(G_g\) in \(\widehat G_m\). There is no group-cardinality factor on this probability fiber:
\[
 \mathbb E_{\chi|_{G_g}=\theta}|\widehat f(\chi)|^2
   = \sum_{v\in G_g}\overline{\theta(v)}
                         \sum_{x\in G_m} f(x+v)\overline{f(x)}.           \tag{6}
\]
This follows by expanding the squared unnormalized Fourier transform and using the exact annihilator average of \(\chi(x-y)\), zero unless \(x-y\in G_g\). The \(v=0\) term is precisely \(\|f\|_2^2\). The absolute nonzero terms are bounded by the positive overlap on full native roots. Replacing \(f\) by its conjugate changes neither that absolute overlap nor its squared norm. Replacing its argument by \(\pm L^t\) permutes \(G_m\) and \(G_g\), so the entire nonzero sum of bounds on \(G_g\) is unchanged. Primitive restriction can only decrease each positive overlap. This proves (2). For arbitrary \(g\), restriction of uniform characters gives uniform \(\theta\), each fiber having measure \(1/|G_g|\). Thus the nonnegative conditional mean of the squared transform is at most \(|G_g|\,\mathbb E_\chi|\widehat f|^2\le C|G_g|\), proving the fallback cap.

## 4. Full four-slot bound, including arbitrary monomial row coefficients

Substitute \(z_i=s_iL^{t_i}x_i\), each an automorphism of its own fixed group, and \(f_i(z)=b_{m_i}^{\epsilon_i}((s_iL^{t_i})^{-1}z)\). Here \(b_m^{+}=b_m\), \(b_m^{-}=\overline b_m\). Their \(L^2\) norms and unnormalized Fourier sup caps are uniformly \(O(1)\) and \(O(N)\) by the true full Bloch character theorem (TRACE625/1249) and the uniform absolute \(O(1)\) imprimitive mass for primitive restriction. All transforms also satisfy (2). The row becomes \(\sum z_i=\eta\). Let \(G=G_M\) for \(M=\operatorname{lcm}(m_1,\dots,m_4)\), containing each subgroup. If \(\eta\notin G\) there is no contribution. Extend each \(f_i\) by zero and expand the row by one uniform character \(\chi\) of \(G\). Its exact score is
\[
 S=\mathbb E_{\chi\in\widehat G}\chi(\eta)
                           \prod_{i=1}^4\widehat f_i(\chi|_{G_{m_i}}).
\]
The affine phase has modulus one. Two sup bounds and Cauchy on the other two factors (each restriction uniform) give \(|S|\le CN^2\), independently of all lcm sizes, dates, offsets, or signs. We sharpen this as follows.

**Gcd-isolated clocks.** Put a graph on the four slots, joining \(u,v\) if \(\gcd(m_u,m_v)\ge\delta N\), with \(\delta=a(H-\kappa)/(12H)\), \(\kappa=3\cdot10^{10}\tau\), as in TRACE1897. If slot \(v\) is isolated, multiply the row by \(\prod_{u\ne v}(L^{m_u}-I)\), killing the other variables. The integral Euclidean-polynomial identity for \(t^{m_v}-1,t^{m_u}-1\) expresses \(L^{\gcd(m_v,m_u)}-I\) as an integer polynomial combination of those two matrices. Multiplying the three identities on a point killed by \(L^{m_v}-I\) shows that the surviving \(z_v\) belongs to one fixed affine fiber of
\(\prod_{u\ne v}(L^{\gcd(m_v,m_u)}-I)\).
These matrices commute, are invertible over the reals, and are integral. Its toral fiber has size at most \(\exp(3H\delta N)\) by the exact determinant \(D_d=\lambda^d+\lambda^{-d}-2\le e^{Hd}\). The restriction of \(f_v\) to this fiber does not change the score and has absolute sum at most
\(C\exp(3H\delta N-(H-\kappa)m_v/2)\le Ce^{-c_3N}\)
by the true W6 pointwise modulus ceiling. Use this as one sup bound, another ordinary \(CN\) sup bound, and the two \(L^2\) factors. Every such score is \(O(N e^{-c_3N})\). This is the inherited isolation mechanism in TRACE1897, written for the more general row after exact automorphism substitution.

If no slot is isolated, the graph is connected or consists of two size-two components. On each edge the ratio of periods is one of finitely many rational numbers with numerator and denominator at most \(b/\delta\). Fix the labeled graph and spanning trees. If connected, choosing a single root period determines all clocks, so \(O(N)\) tuples. If two pair-components, write their two independent integer representative periods \(m,n\); the other periods are their fixed rational multiples. The zero-sum **signed carrier resonance** is now one linear equation \(c_1m+c_2n=0\) with fixed rational coefficients determined by the two ratios and the signs. If at least one coefficient is nonzero it admits \(O(N)\) tuples in the positive band (or none). If both coefficients vanish, then within each two-slot component the periods must be **equal and the phase signs opposite**. Thus only balanced repeated-clock tuples \((m,m,n,n)\), in arbitrary order, remain. Finitely many graph/ratio choices cost a fixed constant. Connected and nonbalanced cases, even with no improved individual score, contribute \(O(N^{-1})\) after normalization \(N^{-4}\). Isolated cases contribute exponentially small; no use of clock selectors or weights breaks these bounds.

**Balanced clocks and conditional character energy.** Let \(g=\gcd(m,n)\). The intersection \(G_m\cap G_n=G_g\) follows by the same integral Euclidean identity (and the inclusion is immediate). A uniform character on \(G\) restricts to compatible character pairs \((\chi_m,\chi_n)\) on \(G_m,G_n\), precisely those agreeing on \(G_g\). Indeed any agreeing pair defines a unique character on the sum subgroup \(G_m+G_n\) by multiplying its two characters; this is well-defined because of the common restriction. Extend it to \(G\); each pair has the same number of extensions, the kernel of restriction. Conditional on the common \(\theta\), the two restrictions are independently uniform in their own extension fibers, because every agreeing pair is attainable with the same multiplicity. There is no independence assumption between the two slots on the same period.

For the two transformed functions on period \(m\), let
\(E_{m,i}(\theta)=\mathbb E_{\chi_m|G_g=\theta}|\widehat f_{m,i}(\chi_m)|^2\), and similarly \(E_{n,i}\). Taking absolute values and applying ordinary Cauchy within each conditional period fiber gives
\[
 |S|\le
  \mathbb E_{\theta\in\widehat G_g}
             \sqrt{E_{m,1}(\theta)E_{m,2}(\theta)}
             \sqrt{E_{n,1}(\theta)E_{n,2}(\theta)} .                       \tag{11}
\]
The affine phase is already removed in absolute value, and the formula is independent of which signs or monomial dates occur with each period. By (2), if \(g\le\gamma_1N/\log(2N)\), all four conditional means are \(O(1)\) and hence \(|S|\le C\). Independently of this small-g regime, the elementary fallback \(|S|\le C|G_g|\) follows by using the cap \(C|G_g|\) on *one* conditional product and the averaged Cauchy bound \(C\) on the other (averaged conditional energies equal ordinary Plancherel energies). It is important that this gives one \(|G_g|\), not its square. Together with the original \(CN^2\) sup/L2 estimate it already gives a weaker logarithmic saving if one splits at \(g\le c_*\log N\). This fallback does not require the Hellinger improvement.

In the improved small-g regime the at most \(O(N^2)\) pairs contribute \(O(N^{-2})\) after the \(N^{-4}\) normalization. The number of pairs with \(g>\gamma_1 N/\log(2N)\) is at most \(C N^2/(\gamma_1 N/\log(2N))=O(N\log N)\), because
\(\sum_{d>L}\lfloor bN/d\rfloor^2\le C N^2/L\); overcount by divisibility is safe. Use \(CN^2\) raw on these larger-g pairs to get \(O(\log N/N)\). This proves (4) for \(S\).

## 5. Genuine primitive distinctness: direct absolute collision correction

First take each root amplitude restricted to its true primitive period. To pass to all four geometrically distinct slots, consider any pair of indices \(i,j\) whose assigned primitives are equal. Their periods must coincide at some \(d\), and for each possible representative \(x\in G_d\) and \(0\le \ell<d\) the second root is \(L^\ell x\). By exact cyclic rerooting the product of the two amplitude **moduli** is \(|b_d(x)|^2\), regardless of their complex phase signs. Hold these two original roots fixed. Row (3) then determines one of the remaining two roots uniquely as a torus automorphism of the other plus a fixed shift: its coefficient \(\pm L^t\) is an invertible integer toral map. Extending by zero to the common finite ambient group (or using the induced injective map on the compatible subset) and applying Cauchy bounds the absolute sum of the other two factors by their actual \(L^2\) norm product \(\le C\), regardless of their periods or signs. Thus the raw absolute weighted collision subtotal is at most
\[
                       C d\sum_{x\in G_d}|b_d(x)|^2=O(N)
\]
for each specified pair of equal-orbit slots. Overcount intersections only in this positive bound; do not infer a bound for an arbitrary signed subset of (3). There are six possible colliding pairs.

For any such pair there is also an exact period equality \(m_i=m_j\) in the clock sum. Together with the physical zero-sum signed carrier constraint, it admits \(O(N^2)\) tuples: if the pair's phase signs are opposite, the remaining two clocks must be equal and opposite; otherwise the signed relation is a nontrivial linear equation on the three remaining independent positive variables and at most two can be freely chosen. Hence the total removed raw contribution is \(O(N^3/N^4)=O(N^{-1})\), proving (4) also for \(S^\mathrm{dp}\). This argument includes common-root equality and rerooting collisions, even when their row coefficients happen to cancel identically; no lower rank assumption on the fused pair was made.

**Boundaries.** The positive affinity is a prior property of the native actual geometric pressure and fixed nonzero Fourier anchors; its new use is exact period folding and conditional subgroup energy, especially \(g\) as large as a small multiple of \(N/\log N\). The arithmetic clock-count improvement requires the actual zero-sum carrier condition, and the Fourier score requires the exact geometric row (3). The main unmarked BGS problem includes every possible root quadruple; neither the row nor the small-gcd periodic displacement condition is imposed by unitarity alone. We do not infer that the full dense primitive interference or \(V_N\to8/3\) follows. No external novelty priority is claimed.
