# Every admissible tagged local law is compatible with the exact native short spectrum and nearly maximal band energy

**Status and purpose.** A sharp *nonnative* realization/obstruction theorem, not an assertion that the literal spectrum can be replaced when testing BGS. We keep its exact determinant, all its complex logarithmic power traces, its physical eigenbasis and its actual bare matrix on the same Hilbert space. Within those constraints we characterize **all** possible common-origin weak point-process laws, even conditional on the macroscopic origin. At full limiting intensity there is a matching sharp-order obstruction for what those data can reveal about the original canonical energy. The comparison can always be taken simple, even when the prescribed limit has collisions.

## The theorem

Use $N=41^n$, $U=U_N=e^{iN10^{-80}A_N}M_N$, with the actual zero characteristic. Write angles in turns for local configurations and radians for individual diagonal matrix arguments. Take $H=\lfloor c\log N\rfloor$ with small fixed $c>0$ such that the native short trace bound of TRACE113 gives
$$
 \max_{1\le h\le H}|\operatorname{Tr}U^h|\le C N^{1/4}.                            \tag{1}
$$
For example decrease $c$ in [TRACE1829](pinned-compatible-surgery.md), which uses the same $|\operatorname{Tr}U^h|\le C\rho_0^h$ input. Let $A$ be uniform on $\mathbb T=\mathbb R/\mathbb Z$. For an $N$-spectrum of turns $\theta_i$ its tagged common-origin observation is
$$
 (A,\mathcal X_N),\qquad \mathcal X_N=\sum_{(i,j)\in\{1,\ldots,N\}\times\mathbb Z}\delta_{N(\theta_i-A+j)},           \tag{2}
$$
where the double index in (2) means $1\le i\le N$, $j\in\mathbb Z$, including true multiplicities. Weak convergence of the second coordinate is for the vague topology of locally finite point measures. Write $V_N(W)=N^{-2}\sum_m w(m/N)|\operatorname{Tr}W^m|^2$ with the unchanged $w(t)=16(1-4|t-3/2|)_+^2$.

Let $a\mapsto\mathcal P_a$ be any measurable probability kernel of locally finite point measures. The exact feasibility condition is:
$$
 \mathcal P_a\text{ is translation-stationary and }\lambda(a):=mathbb E_{\mathcal P_a}X([0,1))\le1
                      \qquad\text{for a.e. }a.                                    \tag{3}
$$
There is no ergodicity requirement, no variance bound, no simplicity condition on the limit, and no continuity assumption on $a\mapsto\mathcal P_a$. The bound in (3) is a conditional **mean**, not a bound on every ergodic-component intensity.

For **each** such kernel and **each** prescribed $v_N\to\infty$, $v_N=o(N/\log N)$, there are deterministic simple comparison unitaries $\widetilde U_N$ with

1. $[\widetilde U_N,U_N]=0$ (diagonal in one chosen exact native eigenbasis), $\|\widetilde U_N-U_N\|_{\rm op}=O(1/\log N)$, $\det\widetilde U_N=\det U_N$ **exactly**, and $\operatorname{Tr}\widetilde U_N^h=\operatorname{Tr}U_N^h$ **exactly** for every $|h|\le H$.
2. The second member of the pair is the **unchanged** $M_N$. For all unitary words of length $o(\log N)$ jointly in the two members and their inverses, the difference between the two evaluated matrices tends uniformly to zero in **operator norm**. In particular all fixed mixed free-Haar word laws of the true pair are retained. The bound is $\ell\|\widetilde U_N-U_N\|_{\rm op}$ for words of length $\ell$.
3. The full sequence of tagged observations (2) converges in law to $da\,\mathcal P_a(dX)$. Nevertheless $V_N(\widetilde U_N)\ge v_N$ for all sufficiently large $N$.

Conversely, any sequence satisfying the exact short-trace condition can have only tagged limits satisfying (3). Moreover for **every** such sequence whose limiting mean intensity is one, regardless of ergodicity or construction,
$$
                         V_N=o(N/\log N).                                           \tag{4}
$$
Thus no smaller universal rate can be deduced for even a *specified* admissible full-intensity tagged law: given any diverging $b_N=o(N/\log N)$ one can take, for instance, $v_N=\sqrt{b_N N/\log N}$ in the realization. In particular one may prescribe the constant tagged Sine2 law. This implies the full usual stochastic-zeta determinant limit without altering the near-maximal-energy obstruction, by the [one-origin secular theorem](common_origin_secular_lift_and_cauchy_escape.md). More generally when $\mathcal P_a$ is ergodic for almost every $a$, the [macroscopic conditional secular theorem](macroscopic_conditional_cauchy_drift.md) fixes the entire joint lift: at $A=a$ the real extra slope is centered Cauchy of scale $\pi(1-\lambda(a))$, independent of the local configuration under that conditional law. The empirical macro law is Haar. One must not assert this conditional independence for arbitrary nonergodic kernels.

## 1. Necessity and the sharp upper scale

The exact prefix and (1) imply Haar angular distribution: fixed nonzero normalized Fourier coefficients tend to zero. For any fixed microscopic translation $t$, translation of $\mathcal X_N$ by $t$ corresponds to changing the origin to $A+t/N$ (use the corresponding sign convention); the macroscopic tag changes by $o(1)$. Applying bounded continuous product tests and then disintegrating shows that conditional local laws are stationary, first on rational translations and then all real translations by continuity. For nonnegative continuous tag test $p$ and compact nonnegative local $g$,
$$
 \mathbb E\,p(A)\mathcal X_N(g)=\frac1N\sum_i\int_{\mathbb R}p(\theta_i-x/N)g(x)dx
                    \longrightarrow\int p(a)da\int g(x)dx.
$$
Fatou/truncation in a joint limit yields $\lambda(a)da\le da$, as in the macroscopic conditional theorem. This proves necessity, independently of any matching construction.

The short prefix and (1) also give angular discrepancy $O(1/H)$ uniformly for all arcs, endpoint conventions included. For clarity apply the explicit degree-$H$ upper/lower interval polynomials of [hard bare resolution, (7)](native_sharp_hard_bare_register_resolution.md) to the scalar empirical measure instead of a marked measure: the mean error is $O(1/H)$ and the polynomial $L^2$ norms are uniformly bounded. Each nonconstant Fourier coefficient of the spectrum is $O(N^{-3/4})$, so finite Parseval and Cauchy bound the whole additional error by $O(\sqrt H\,N^{-3/4})$. This is an elementary Erdős--Turán estimate here. Thus the maximum count $M_N^*$ of any one bin of width $1/N$ is $O(N/H)$ (distinct from the bare matrix $M_N$).

Full mean limiting intensity one supplies **first**, not second, count UI. Indeed the count on $[-1,1]$ about the random origin has deterministic mean $2$, converges in law since a stationary finite-intensity limit has no atom at the endpoints, and the limiting count also has mean $2$. Nonnegative random variables converging in law with converging finite expectations are uniformly integrable. In an arbitrary fixed partition into $N$ equal bins with counts $n_b$, the bin containing a given origin is contained in its $[-1,1]$ microscopic window. It follows that $N^{-1}\sum_b n_b\mathbf1_{n_b>D}$ tends to zero uniformly in the tail $D\to\infty$. Since $n_b\le M_N^*$, splitting at $D$ gives $N^{-1}\sum_b n_b^2=o(N/H)$ (the small part is at most $D$, the large part at most $M_N^*$ times the indicated tail). The original pair kernel satisfies $|\sum_m w(m/N)e^{imx}|\le C N(1+N d(x,2\pi\mathbb Z))^{-2}$ by two discrete summations by parts, cf. TRACE1419. The resulting absolutely summable convolution on the cyclic unit bins gives $V_N\le C N^{-1}\sum n_b^2$, by $2n_bn_{b+j}\le n_b^2+n_{b+j}^2$. This proves (4). It does not imply $V_N=O(1)$.

## 2. Arbitrary conditional local laws in approximately equally populated cells

Put $K=\lfloor\sqrt N\rfloor$, $q=H+1$, $k=q\lceil\sqrt{Nv_N/q}\rceil$, and $r=\lfloor N^{3/4}\rfloor$; then $k=o(N)$, $k/q\to\infty$, $k^2/(Nq)\ge v_N$. The regular bulk will have exactly $b=N-k-r$ levels, the other counts being a protected comb and an independent reserve. Partition the turn circle into $K$ equal cells $C_j$ of unfolded length $\ell=N/K$. Require exactly
$$
 b_j=\lfloor(j+1)b/K\rfloor-\lfloor jb/K\rfloor
$$
bulk labels in each $C_j$, so $|b_j-b/K|\le1$ and $b_j/\ell=1-o(1)$ uniformly. The following construction gives the required tagged law, with these **hard counts** and simple bulk angles.

First, for every stationary law $P$ of finite mean intensity $\lambda$, finitely many bounded local Laplace tests of smooth compactly supported nonnegative functions, and every $\epsilon>0$, there is a finite periodic configuration, of integer period $p$, approximating all these law expectations to $\epsilon$ under a uniform origin, and with mean count per unit length within $\epsilon$ of $\lambda$. This works for nonergodic $P$: take long integer windows of equal length $m$ in independent samples, retain their restrictions and concatenate/periodize many of them. The expectation of each sample's normalized integral of a local test on its interior equals the target up to the two boundary strips, of relative width $O(R/m)$ for support radius $R$. The normalized count has finite mean $\lambda$. The weak law of large numbers for these independent vectors (truncation suffices for the count coordinate) gives a deterministic concatenation approximating all expectations simultaneously; choose $m$ large first. Endpoints of the sample windows have no atoms almost surely. No ergodic-component selection or positive probability of an atypical mean is presumed.

At stage $h$ use a fixed finite dyadic partition of the macro circle with mesh tending to zero as $h\to\infty$. On each macro interval $I$ use its *average law* $P_I=|I|^{-1}\int_I\mathcal P_a da$, stationary of intensity at most one. Approximate $P_I$ by a motif as just described for the first $h$ compact Laplace tests. Choose tolerance $\epsilon_h$ tending to zero so fast that $\epsilon_h(1+R_h)\to0$, where $R_h$ bounds their supports. Each small cell $C_j$ takes the motif of the macro interval containing its midpoint. Fill $C_j$ by complete repetitions of that motif, leaving a final remainder of length less than one motif period empty. At fixed stage, all periods and motif counts are finite constants, whereas $\ell\to\infty$; all cell seams, remainders and incorrectly classified cells crossing macro boundaries have vanishing relative length. The unmodified bulk density before enforcing $b_j$ is at most $1+\epsilon_h+o(1)$ in every cell. Remove excess points over $b_j$ as necessary, at most $(\epsilon_h+o(1))N$ overall at fixed stage. Such deletions affect the probability that a fixed radius $R_h$ window sees a change by at most $2R_h$ times the deleted fraction. Where a cell is below its allotment, put all its missing labels together at one site in that cell. Regardless of their number, those additions are seen with probability at most $2R_hK/N$. If simple spectra are required, separate every repeated level by arbitrarily small displacements, keeping it inside its original cell and within $o(1)$ in unfolded units. Added clumps still lie in $K$ negligible windows; elsewhere expected integrated change of a compact smooth Laplace statistic is bounded by the maximum unfolded displacement times a constant depending on its test, because there are only $O(N)$ labels. We may choose these displacements to avoid any other finitely prescribed angles.

For a continuous tag test, replacing its value by a representative on each macro interval costs at most its modulus of continuity at the mesh. The interval average laws then give exactly the desired weighted conditional expectations up to this error. A diagonal choice of an increasing stage, slow enough that each fixed-stage estimate holds for every sufficiently large tower dimension assigned to it, gives the claimed full tagged limit against a countable convergence-determining Laplace/tag family. Joint tightness follows from the uniform mean count bound on compacts. Adding later $k+r=o(N)$ labels has no effect on a bounded microscopic window at a uniform origin, whatever their sites or dependence on the rest. In particular possible very large missing masses *inside the bulk* were collected in few sites, not incorrectly presumed to be $o(N)$ deletions.

Regardless of the locations inside each $C_j$, for $1\le h\le H<K$ the ordinary bulk power sum $B_h$ obeys
$$
 |B_h|\le C(hN/K+K).                                                                \tag{5}
$$
Replace each level by its cell's equally spaced reference point; unit phase changes by at most $2\pi h/K$. Equal weights $b/K$ sum to zero on the $K$ reference grid and the $K$ rounding errors are at most one each. This is the reason a quantitative **exact** native-prefix correction is possible despite completely unrestricted conditional local data.

## 3. Short-invisible, determinant-protected mesoscopic comb

Use $k/q$ groups, each a full rotated $q$-grid, all additionally translated through a common radian angle $\phi$. Give the groups distinct small radian shifts $\gamma_l$ with $|\gamma_l|\le N^{-3}$, chosen so there are no collisions among them or with any fixed bulk level for **any** of the finitely many allowed $\phi=2\pi j/k$ ($0\le j<k$). Each forbidden equality excludes finitely many values at each choice of $\gamma_l$. Every $h=1,\ldots,H$ has zero trace on this comb because $q>H$. Its determinant does not depend on the allowed common placement: $e^{ik\phi}=1$. At every canonical $m$ divisible by $q$, before placement its complex trace is
$$
 z_m=q\sum_{l=1}^{k/q}e^{im\gamma_l}=k(1+O(N^{-2})),
$$
where the last estimate means $|z_m/k-1|=O(N^{-2})$. It is zero at nonmultiples of $q$. All these claims are exact apart from the displayed harmless individual-tooth jitter estimate.

## 4. Free exact complex-prefix correction, determinant and simplicity

Divide the reserve $r=r_1+r_2$ into two equally sized parts up to one; each exceeds $2H$. Use an exact regular $r_2$-grid rotated by $\alpha_2$. Start the other part on an $r_1$-grid at angles $\alpha_1+t_j$, $t_j=2\pi j/r_1$. Before any adjustment both reserves have zero short power traces. Impose $r_1\alpha_1+r_2\alpha_2=c_0\pmod{2\pi}$ to match the desired total determinant, where $c_0$ includes the known fixed grid endpoint contributions, all bulk angles and the comb determinant. It is the same equation at every allowed placement. Only the first reserve will be deformed, by shifts of total sum exactly zero.

In coordinates relative to $\alpha_1$, define target $g_h=e^{-ih\alpha_1}(\operatorname{Tr}U^h-B_h)$ for $1\le h\le H$. Its supremum norm is at most $G=C\sqrt N(1+H)$ by (1),(5). For complex $y=(y_1,\dots,y_H)$ define the **real** shifts
$$
 \delta_j(y)=\sum_{h=1}^H\left[\frac{y_h e^{-iht_j}}{i h r_1}+\overline{\frac{y_h e^{-iht_j}}{i h r_1}}\right].
$$
Discrete orthogonality for $r_1>2H$ gives $\sum_j\delta_j=0$ and $\sum_j ih e^{iht_j}\delta_j(y)=y_h$. Write $F_h(y)=\sum_j e^{iht_j}(e^{ih\delta_j(y)}-1)=y_h+R_h(y)$. The shift sup bound is $2(1+\log H)\|y\|_\infty/r_1$. On the ball $\|y\|_\infty\le2G$, integrating the derivative of the real Taylor remainder $e^{ix}-1-ix$ gives
$$
 \|R(y)-R(y')\|_\infty\le C H^2(1+\log H)^2 G\,r_1^{-1}\|y-y'\|_\infty.
$$
This is $o(1)$ because $G=O(\sqrt N\log N)$ and $r_1\asymp N^{3/4}$. Since $R(0)=0$, $y\mapsto g-R(y)$ maps the ball into itself and is a contraction. Its unique fixed point gives *exactly* the desired complex traces, not just an approximation; negative powers follow by conjugation. The determinant stays exact. Fixed points corresponding to $g,g'$ in this range differ by at most $2\|g-g'\|_\infty$ for all sufficiently large $N$.

Here simplicity can be imposed without disturbing the exact moments. For a fixed $y$ extend $\delta_j(y)$ to a real trigonometric polynomial $\delta(t;y)$ by replacing $t_j$ by $t$. Its derivative is bounded by $2H\|y\|_\infty/r_1=o(1)$; hence the first corrected grid is strictly ordered with no internal coincidences. Vary $\alpha_2$ in a short real interval, setting $\alpha_1=(c_0-r_2\alpha_2)/r_1$ on a continuous branch. Changing $\alpha_1$ changes $g$ by at most $HG|\Delta\alpha_1|$. The fixed-point Lipschitz bound shows $|\Delta\delta_j|\le C(1+\log H)HG|\Delta\alpha_1|/r_1=o(|\Delta\alpha_1|)$, with the $o(1)$ coefficient uniform. Thus all first-grid phases are strictly increasing in $\alpha_1$, and hence decreasing in $\alpha_2$, while all second-grid phases are strictly increasing in $\alpha_2$. Against each other or any fixed level of the bulk and **all** allowed comb placements, coincidences occur on at most finitely many $\alpha_2$ in a bounded interval, using continuous lifts modulo $2\pi$. Avoid them. This is why the determinant is enforced with two counter-rotated reserves rather than an unjustified final generic phase perturbation. All non-comb traces at high clocks are now fixed independently of the final placement.

## 5. High energy, exact native basis and scope

Let $c_m$ be the high-clock trace of the bulk and reserves combined. Restrict the nonnegative energy to $q\mid m$, $k\nmid m$ in the canonical band. Over the $k$ allowed placements, $k^{-1}\sum_j e^{2\pi imj/k}=0$ at exactly these frequencies, so
$$
 \mathbb E_\phi|c_m+e^{im\phi}z_m|^2=|c_m|^2+|z_m|^2\ge k^2(1-o(1)).
$$
The weighted sum over multiples of $q$ is $(N/q)(8/3+o(1))$ by a Riemann sum, since $q=o(N)$. Omitting multiples of $k$ costs $O(1+N/k)=o(N/q)$ because $q\mid k$ and $k/q\to\infty$. Some **single deterministic placement** therefore gives $V_N\ge(8/3-o(1))k^2/(Nq)\ge v_N$ eventually; no uncontrolled destructive cross term remains. This choice changes neither the determinant, the short traces, nor the tagged limit. It does not assert an exact band value or uniform amplification at each clock.

The empirical discrepancy of both the final comparison and the literal native spectrum is $O(1/H)$ by the *identical* short prefix and (1). Sorting their turns on $[0,1)$ thus changes any coordinate by $O(1/H)$: each order statistic differs by $O(1/H)$ from its grid quantile at a uniform continuous reference CDF, also if the native spectrum has multiplicities. Put the final ordered coordinates on the correspondingly ordered **actual eigenvectors of $U_N$**. This gives the claimed exact commutation, operator norm proximity and all-word telescoping with the untouched $M_N$. The enormous microscopic displacement allowed by $O(1/\log N)$ is not confused with an $O(1/N)$ Planck bound.

**Position relative to prior work.** TRACE1829 already constructs exact-prefix/determinant pins with prescribed bounded band levels and a clock local limit. TRACE2261 has exact-native-prefix simple *crystalline* comparators with further coherent-dispersion/nonresonance properties. TRACE2267 has paired fine operator-norm comparators with common weak local class (including a Sine option) and an order-one canonical difference while matching further short controlled data. TRACE2285 establishes a sharp unit-void energy ceiling and complete off-integer form-factor profiles, with short-prefix-matched packet realizations; that is a different observable from the present ordinary positive integer-clock canonical band. Those additional coherent/harmonic constraints, very fine pairwise comparison of two controls, and packet extremal statements are **not** asserted here. Tagged empirical fields are classical in spatial statistical mechanics, e.g. [Leblé–Serfaty, *Large Deviation Principle for Empirical Fields of Log and Riesz Gases*](https://arxiv.org/abs/1502.02970); no energy/entropy LDP is invoked. The simultaneous novelty in this scoped statement is the *entire class of measurable tagged local laws*, exact common native prefix, fixed native eigenbasis, and optimal near-$N/\log N$ freedom after every admissible full-intensity weak law is specified. These are comparison matrices, not new solutions for the actual unmodified $V_N$, trace remainder, or weak BGS conjecture.
