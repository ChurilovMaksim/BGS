# Exact extreme-band large deviations, two-scale pair condensation, and a first-order circular log-gas transition

Write the eigenangles in unit turns \(\theta_i\in\mathbb R/\mathbb Z\) and \(p_m=\sum_j e^{2\pi i m\theta_j}\). Take the actual nonnegative canonical band weight, or any fixed nonnegative, nonzero, compactly supported continuous weight \(w\), positive on an interval and with derivative of bounded variation (in the absolutely continuous, piecewise smooth sense). Put
\[
 b_N=N^{-1}\sum_m w(m/N),\quad
 V_N=N^{-2}\sum_m w(m/N)|p_m|^2,\quad X_N=V_N/(N b_N)\in[0,1].
\]
Only sufficiently large \(N\) with \(b_N>0\) are needed. For the canonical post-Heisenberg weight only, \(b_N=v_N=\mathbb E_{\rm CUE}V_N\), and its limit is \(8/3\). For general \(\beta\) the normalizer here is **not** asserted to be its finite ensemble mean.

For fixed \(\beta>0\), use the genuine finite circular Gibbs law proportional to
\[
  \prod_{i<j}|e^{2\pi i\theta_i}-e^{2\pi i\theta_j}|^{\beta}\,
     e^{R_N(\theta)}\prod_i d\theta_i,
 \qquad \operatorname{ess\,osc} R_N=o(N^2\log N).                       \tag{1}
\]
Measurable bounded (at each size) perturbations suffice; bounded macroscopic one- or two-body potentials of total size \(O(N^2)\) are allowed. The untilted circular beta law has \(R_N=0\); at \(\beta=2\) this is actual CUE. Work with labelled angles, with normalization adapting accordingly. Set \(a_N=N^2\log N\).

1. \(X_N\) satisfies a complete large-deviation principle with speed \(a_N\) and good rate \(I_\beta(x)=\beta x/2\) on \([0,1]\), infinite off it.
2. Fix \(0<x<1\) and condition (1) on \(X_N\ge x\). For the empirical law of \(-\log\operatorname{dist}_{\rm turns}(\theta_i,\theta_j)/\log N\) over ordered distinct pairs, the conditional limit in probability is
\[
                           (1-x)\delta_0+x\delta_1 .                       \tag{2}
\]
More finely, for *every* fixed \(\delta>0\) the fraction of ordered pairs at unfolded distance \(N\operatorname{dist}_{\rm turns}\le\delta\) converges in this conditional probability to \(x\). For each fixed \(\eta>0\) the fraction at unfolded distance \(\le N^{-\eta}\) converges to zero. There is no inferred unique number of clusters in this conditional experiment.
3. For the actual attractive Gibbs tilt of (1) by \(\exp(t a_N X_N)\) with fixed real \(t\), the limiting normalized log partition ratio is \((t-\beta/2)_+\); the tilted rate on \([0,1]\) is
\[
                  I_{\beta,t}(x)=(\beta/2-t)x+(t-\beta/2)_+.
\]
For \(t<\beta/2\), \(X_N\to0\) in probability; this is only an extreme-scale statement, not microscopic universality. For \(t>\beta/2\), \(X_N\to1\), and a single interval of unfolded length tending to zero contains a fraction tending to one of all the particles in probability (with a data-dependent location). At \(t=\beta/2\) this leading rate is flat and makes no selection claim.

## 1. Kernel bound and the true logarithmic cost

Let \(K_N(y)=N^{-1}\sum_m w(m/N)\cos(2\pi m y/N)\), on the unfolded circle of length \(N\). Then \(K_N(0)=b_N\to b=\int w>0\), \(|K_N(y)|\le b_N\), and
\[
 |K_N(y)|\le C/(1+\operatorname{dist}_N(y,0)^2),\qquad
 X_N=(N^2b_N)^{-1}\sum_{i,j}K_N(N(\theta_i-\theta_j)).
\]
These identities include diagonal pairs, and the bound follows from two finite summations by parts using \(\sum_m|\Delta^2 w(m/N)|\le \operatorname{TV}(w')/N\). Also \(K_N\) has an absolute dimension-uniform Lipschitz bound by the compact frequency support. Riemann sums converge uniformly on fixed compact sets of unfolded arguments to \(\int w(t)\cos(2\pi t y)dt\). This last function is strictly less than \(b\) for \(y\ne0\): positivity on an interval precludes equality in the cosine bound. Consequently for every \(\delta>0\) there is \(c_\delta>0\) so that \(K_N(y)/b_N\le1-c_\delta\) whenever \(\delta\le\operatorname{dist}_N(y,0)\le N/2\), for all large \(N\); combine compact convergence and the decaying envelope.

Write \(d_{ij}=\operatorname{dist}_{\rm turns}(\theta_i,\theta_j)\), \(R=\log(2N)\), and \(q_N=N^{-2}\#\{i\ne j:Nd_{ij}\le R\}\). The particle diagonals cost at most \(1/N\). Thus \(q_N\ge X_N-o(1)\) deterministically, uniformly in configurations. Set
\[
 A_N=N^{-2}\sum_{i\ne j}\frac{-\log\min(1,2\pi d_{ij})}{\log N}.
\]
Each close pair contributes at least \(h_N=1-\log(2\pi R)/\log N=1-o(1)\) to the sum before averaging. Also an ordered pair term incurs the stated exponent in the joint density: the chord is no more than \(2\min(1,2\pi d)\). Hence, for fixed \(z\ge0\),
\[
             \Pr(A_N\ge z)\le \exp[-(\beta z/2)a_N+o(a_N)].                \tag{3}
\]
Indeed the labelled pure Vandermonde normalizer lies between 1 and \(2^{\beta N(N-1)/2}\). The lower bound is Jensen against independent uniform angles, since \(\int_0^1\log|2\sin(\pi u)|du=0\) (integrating the standard logarithmic sine Fourier series by Abel regularization). Adding the oscillation of \(R_N\) affects either log estimate by \(o(a_N)\). No finite determinantal, independence, or exact Selberg normalization is assumed for \(\beta\ne2\). Since \(A_N\ge h_Nq_N\ge h_N(X_N-o(1))\), (3) yields the full closed-set upper bound (the rate is increasing on the compact support).

## 2. Optimal labelled configurations and the local lower bound

For any \(y\in(0,1)\), put \(k=\lfloor\sqrt y\,N\rfloor\), \(\eta_N=1/\log(2N)\), and prescribe the first \(k\) labels in small disjoint boxes evenly spaced within an angular interval of length \(\eta_N/N\) about zero. Boxes may have one tenth of the center spacing. Prescribe the other \(N-k\) labels likewise, uniformly spaced within \([1/4,1/2]\). For all allowed positions the first cluster contributes \((k/N)^2+o(1)\) to \(X_N\), since its unfolded diameter tends to zero and the kernel is uniformly Lipschitz. All cross terms vanish in the limit by separation and the envelope. Background points are separated by a fixed positive unfolded spacing; their absolute pair sum is \(O(N)\) by the summable kernel, hence disappears after division by \(N^2\). Thus \(X_N\to y\) uniformly on the boxes.

The volume of their Cartesian product has log \(-O(N\log N+N|\log\eta_N|)\). Within the small cluster the chord of sites \(j\) and \(l\) is bounded below by \(c\eta_N |j-l|/(k N)\), uniformly over all positions in their boxes. For any \(k\ge1\),
\[
       \sum_{1\le j<l\le k}\log(k/(l-j))\le k\sum_{h=1}^k\log(k/h)
                      \le k^2 ,
\]
the last inequality following from \(\log k!\ge k\log k-k\). So the logarithm of the Vandermonde to power \(\beta\) inside the cluster is at least \(-\tfrac\beta2 k(k-1)\log N-o(a_N)\), as \(|\log\eta_N|=o(\log N)\). The same separation estimate at true macroscopic length controls the background by \(-O_\beta(N^2)\); the cross-chords are bounded below by a positive constant. The pure normalizer costs at most \(O_\beta(N^2)\), and the oscillation in (1) is harmless. This proves the matching LDP lower for a neighborhood of each \(y\in(0,1)\). Every open set meeting an endpoint contains interior points arbitrarily close (relative topology), giving the full open-set lower including the zero-rate endpoint. In particular \(a_N^{-1}\log\Pr(X_N\ge x)\to-\beta x/2\) for \(0<x<1\). There is no claim of positive probability for equality at the maximum.

## 3. Conditioned pair scales and the thermodynamic transition

Condition on \(X_N\ge x\). The just-proved denominator and (3) show \(A_N\le x+o_{\Pr}(1)\); the deterministic lower inequalities force both \(q_N\to x\) and \(A_N\to x\). On the close set each exponent in \(A_N\) is at least \(h_N\); on its complement it is nonnegative. Hence the mean excess above this baseline, \(A_N-h_N q_N\), tends conditionally to zero. Markov's inequality for the empirical pair measure shows that the exponents on the close set approach 1 in measure, and those on its complement approach 0. Changing \(-\log\min(1,2\pi d_{ij})\) into \(-\log d_{ij}\) changes each exponent by \(O(1/\log N)\), and replacing \(N^2\) by \(N(N-1)\) changes asymptotic bounded-test averages by \(o(1)\). This proves (2), and excludes a positive fraction at unfolded distances \(\le N^{-\eta}\). For fixed \(\delta>0\), let \(q_{\rm ann}\) be the fraction with \(\delta<Nd_{ij}\le R\). The uniform off-zero kernel gap from §1 gives
\[
                     X_N\le q_N-c_\delta q_{\rm ann}+o(1).
\]
Together with \(X_N\ge x\) this forces \(q_{\rm ann}\to0\), proving the sharpened subspacing statement. A point pair can have distance \(o(1/N)\) and exponent tending to 1 without inconsistency.

Finally the exponential tilt uses a bounded continuous linear function on the compact state space. Finite interval coverings in the LDP upper bound, plus the open-interval lower at each interior point, give the normalized log partition ratio \(\sup_{0\le u\le1}(t-\beta/2)u\) and the displayed tilted rate; no differentiability is used at the transition. When \(t>\beta/2\), the minimizer is one. Deterministically \(1-X_N\) bounds below \(c_\delta\) times the fraction of pairs separated by \(\delta\) unfolded, for any fixed \(\delta>0\) and all large \(N\). Averaging over the possible particle centers gives at least one whose unfolded radius-\(\delta\) interval contains at least the covered pair fraction of the particles. Thus for each fixed \(\delta\) this fraction tends to one in probability. A diagonal choice \(\delta_N\downarrow0\) gives the asserted single-bunch statement; no location law or critical finite-size mixture is inferred.

**Context and boundary.** Circular-beta pair statistics and their fluctuations have a substantial literature, including Aguirre and Soshnikov, [Electron. Commun. Probab. 27 (2022), no. 38](https://doi.org/10.1214/22-ECP481). Holcomb and Valkó proved the fixed-interval overdensity law for the limiting Sine-beta process, [arXiv:1506.07117](https://arxiv.org/abs/1506.07117), a different scaling and observable. The argument here is finite-density Vandermonde geometry for an extreme *global sum of microscopic pairs*, not a claim about priority over all such research. It estimates genuine circular references, not the distribution of the deterministic native BGS spectrum under one common origin. The speed and reference event are also different from the fixed-tolerance Bernstein result 12ca213e.
