# Infinite coherent tower obstruction: one fixed primitive action reassignment, exact unitary polynomials at every level, and arbitrarily prescribed zero/large canonical energies

**Scope.** This is an information-barrier theorem about the literal W6 primitive library, not a perturbation of the fixed physical map. It resolves the countably infinite simultaneous exact-polynomial fitting issue left explicitly open at the end of TRACE1233, with the important qualification that the exact **growing native complex pressure prefixes** are replaced by the identical sharp pressure upper bound and by exact protected common finite prefixes of arbitrarily long prescribed length. The dimension-independent action shifts are real, not restricted to rational shifts. No smooth local realization, native auxiliary-dimensional exact W17 identity or native inter-orbit action relation is asserted.

Keep the actual fixed map, coupling tau=10^-80, zero characteristic, actual geometric primitive orbit list, actual monodromies $T_{\gamma,N}$, periods $d_\gamma$, positive stability data and half-pressure $P=P_F(-\phi/2)>0$. Fix any finite integer $L_*$ and any subset $\mathcal H\subset\mathbb N$. For all sufficiently large base exponents $n_0$ there is **one** family of real primitive action increments $\Delta S_\gamma\in\mathbb R/\mathbb Z$, independent of dimension at every primitive, and finite unitary comparison matrices $V_N$ for **every** $N=41^n,n\ge n_0$, such that:

1. All primitive periods at most $L_*$ are pointwise unchanged, at every dimension. At all larger or smaller periods the only change in the W6 library is multiplication of $T_{\gamma,N}$ by $e^{2\pi iN\Delta S_\gamma}$, with its exact multiplicative repeat law. Thus all actual positive moduli, norms, transverse ratios, pressure/stability data, same-geometric pair weights (including every lap), and **every coefficient of the entire matched W6 ratio** are exactly unchanged, simultaneously at all levels.
2. At every such $N$ the resulting primitive Fredholm Euler germ is **exactly** $\det(I-zV_N)$, not a polynomial times an ancillary analytic unit. Each $V_N$ has dimension $N$, the actual determinant, simple eigenvalues, and the same exact complex traces as the reassigned library on all integer clocks. In particular it has the original native complex traces through $L_*$.
3. Put $q_N=\lfloor\log N/P\rfloor$. The complete new consecutive pressure prefix obeys the actual sharp TRACE632 bound
\[
 |\operatorname{Tr} V_N^j|\le e^{Pj}(1+Cj/N^2+C\vartheta^j),
 \qquad 1\le j<q_N,
\tag{1}
\]
with fixed $C<\infty,\ 0<\vartheta<1$. Its exact native *values* beyond the fixed protected prefix are not required. There is a fixed $K$ with exact transition zeros $\operatorname{Tr} V_N^j=0$ for $q_N\le j<q_N+K$.
4. With the original nonnegative tent $w(t)=16(1-4|t-3/2|)_+^2$ and $E_N=N^{-2}\sum_m w(m/N)|\operatorname{Tr}V_N^m|^2$, the one shared action family can prescribe the following arbitrary binary pattern across the entire infinite tower:
\[
 \begin{array}{ll}
 E_N=O((\log N)^{16}/N)\to0,& n\notin\mathcal H,\\[2mm]
 \displaystyle\frac{q_N}{N}E_N\to\frac83,& n\in\mathcal H.
 \end{array}                                                    \tag{2}
\]
The asymptotics apply along whichever specified subsequences are infinite. On low levels the minimum angle spacing is $\gtrsim N^{-1}$, and the fixed-window weak limit is a mixture of the empty process of mass $1-1/H_0$ and the randomly translated $1/H_0$-lattice of mass $1/H_0$, for one fixed $H_0>2$. Along the high levels the weak process is empty, although every finite spectrum has intensity one.
5. The assignment can additionally be chosen to keep exponentially small signed **marked** repeats at all active levels: for every $d\ge q_N$, every bare character $J$ on $G_d=\operatorname{Fix}(S^{-d})$, and every $2\le k\le39$,
\[
 \left|\sum_{X:\,\operatorname{leastperiod}X=d}
 e^{2\pi iNk\Delta S_{\gamma(X)}}
 \operatorname{Tr}(T_{\gamma(X),N}^{k})J(X)\right|
 \le C e^{-(\ell_0-.0008)(k-1)d},\qquad
 \ell_0=\tfrac12\log(3+2\sqrt2).
\tag{3}
\]
In particular every unmarked imprimitive trace subtotal at $m\ge2q_N$ is $O(e^{-c m})$, uniformly at all retained dimensions; and the signed pure primitive square sum at $d\ge q_N$ is exponentially small. This is a numerical signed-repeat control, not the exact auxiliary-dimensional identity W17 and not its full all-exponent numerical version.

Consequently even exact finite unitarity at **all infinitely many tower dimensions at once**, genuine shared dimension powers on each primitive, the full actual matched W6 library and these signed-repeat and pressure controls do not force a positive canonical lower bound or even a fixed-window weak limit. Taking both subsets infinite gives nonconvergence of the comparison's canonical energy (indeed also of its weak law). This does **not** refute the actual physical Sine2 law or evaluate the native distinct-primitive signed remainder. Exact growing native complex prefix data, a local action cocycle, genuine auxiliary-dimensional identities, and/or other correlations of distinct geometric primitive phases remain additional information.

## 1. Uniform actual-library inputs

Use TRACE1223 sections 1,3,5 (native_primitive_rephasing_exact_matched_zero_canonical_obstruction.md), TRACE1233 section 1 (finite_block_coherent_rephase_exact_polynomial_full_prefix_obstruction.md), and TRACE632 (physical_native_raw_clock_pressure_prefix.md, (C4)). These are precisely the already independently reviewed actual-library bounds used in the finite-block theorem. For $a_{\gamma,N}=d\operatorname{Tr}T_{\gamma,N}$, $S_{d,N}=\sum_{\gamma:d}|a_{\gamma,N}|$, $M_{d,N}=\max_{\gamma:d}|a_{\gamma,N}|$, uniformly for all large $d,N$,
\[
 S_{d,N}\ge c e^{(P-C/N^2)d},\qquad
 M_{d,N}\le C d e^{-c_0d+Cd/N^2},
\tag{4}
\]
where $c_0>0$. At every period $e<d$, for arbitrary shared or independent unit scalars on those earlier monodromies, their complete proper-divisor subtotal in clock $d$ at level $N$ satisfies
\[
 |I_{d,N}|\le C e^{Cd/N^2}.
\tag{5}
\]
Indeed $|\operatorname{Tr}T_{\gamma,N}^r|\le C\Lambda_\gamma^{-r/2}e^{Crd_\gamma/N^2}$, with $\Lambda_\gamma\ge5^{d_\gamma}$ and $\sum_{\gamma:e}e\Lambda_\gamma^{-1}\le C$. A proper divisor $e\mid d$ costs $C e^{Cd/N^2}5^{-(d/2-e)}$; sum over integer $e\le d/2$. The magnitude lower bound on each trace follows from the actual ground eigenvalue modulus times $1-O(.175^d)$, and its absolute classical primitive partition is $\gtrsim e^{Pd}$, yielding (4) including arbitrarily large periods.

The proof of TRACE632 (C4) bounds the **sum of absolute values over all roots**, not merely the already-canceled trace: the periodic real partition is $e^{Pj}(1+O(\vartheta_1^j))$, while each rooted coefficient is bounded by the corresponding half-Jacobian weight times $e^{Cj/N^2}(1+C\vartheta_0^j)$. Thus (1) holds for every possible primitive unit rephasing, for $j<q_N$, with the same constants enlarged once. Crucially its leading constant is one, $P>.88$ as in TRACE632. No unitarity of a partial reassigned sequence is needed to deduce this prefix bound.

For the marked part use TRACE1223 section 5 (6), the actual spectral ground bound $\max_{\gamma:d}|\alpha_{\gamma,N}|\le e^{-(\ell_0-.0002)d}$, the transverse relative bound and the actual stability sum. In particular for every $k\ge2$,
\[
 \sum_{\gamma:d}d^2|\operatorname{Tr}T_{\gamma,N}^{k}|^2
 \le C d\,e^{Cd/N^2}e^{-2(\ell_0-.0002)(k-1)d}.
\tag{6}
\]
The maximum constants in (4)--(6) can be taken simultaneously for all $d\ge q_{41^{n_0}}$, $n\ge n_0$, by increasing $n_0$. For the proof of (3) only the fixed finite $k$-range is used. The bare character group and root multiplicity are the actual ones in TRACE1223: each orbit has $d$ roots and $|G_d|\le C\lambda^d$, $\lambda=3+2\sqrt2$.

## 2. A joint phase disk for linearly many lacunary levels, with continuous exact selection by a probabilistic covering

This is the principal new mechanism; it avoids fixing the number of levels or using reserve blocks whose inverse constants depend on the highest frequency. Let $d\to\infty$, $r\le C_1d$, $K_j=41^j$ for $0\le j<r$, and finite families of complex coefficients $a_{i,j}$ with positive aggregate $S_j=\sum_i|a_{i,j}|$. Suppose
\[
 \max_{i,j}|a_{i,j}|/S_j\le C e^{-c_1d}.
\tag{7}
\]
There is then an exact simultaneous phase assignment $\eta_i\in\mathbb T$ for every target $t$ satisfying $|t_j|\le S_j/8$:
\[
 \sum_i a_{i,j}\eta_i^{K_j}=t_j\quad\text{for all }0\le j<r.
\tag{8}
\]
The assertion holds uniformly for all sufficiently large $d$ in terms of the constants in (7) and the linear bound on $r$; there is no exponentially poor radius in $r$. The indices $i$ are the same in every coordinate, and every phase is one real angle, not a separately chosen phase at each dimension.

**Frequency separation.** For a vector $z=(z_j)_{j<r}\in\mathbb C^r$ with $|z_j|\le1/4$, put $z_{i,j}=z_j\overline a_{i,j}/|a_{i,j}|$ if $a_{i,j}\ne0$ and zero otherwise. Use the real density on the angle circle with normalized Haar
\[
 f_i(\theta;z)=\prod_{j<r}(1+z_{i,j}e^{-iK_j\theta}+\overline z_{i,j}e^{iK_j\theta}).
\tag{9}
\]
It lies between $2^{-r}$ and $(3/2)^r$. The integer frequencies from expanding it are uniquely represented by sums $\sum_j\varepsilon_j41^j$, $\varepsilon_j\in\{-1,0,1\}$. Indeed if two expressions coincide, their difference has highest nonzero digit of absolute value at least one, whereas the sum of all lower absolute contributions is at most $2(41^h-1)/40<41^h$. Thus the constant Fourier coefficient is exactly one and
\[
 \int e^{iK_j\theta} f_i(\theta;z)\,d\theta/(2\pi)=z_{i,j}.
\tag{10}
\]
Moreover for $2\le k\le39$ the coefficient at $-kK_j$ is zero. To represent $k41^j$, the entire lower block would be divisible by $41^j$ and has magnitude $<41^j/40$, hence is zero. Reducing the remaining integer divided by $41^j$ modulo 41 gives one of $0,\pm1$, whereas $k\in\{2,\ldots,39\}$ is none of these. This is the classical elementary lacunary Riesz-product construction; its exact Fourier property is proved here. The new use is uniform joint phase fitting with a growing number of coordinates.

**Use a random continuous map, not independent samples for each test.** Independently for each $i$ choose a number $U_i$ uniformly in $[0,1]$. Let $F_i(\theta;z)=\int_0^\theta f_i(v;z)dv/(2\pi)$ and define 
$\theta_i(z)=F_i(\cdot;z)^{-1}(U_i)\in[0,2\pi]$.
Each inverse exists, is continuous in all $z$, with the same fixed $U_i$ for the entire parameter domain. This is an auxiliary random-existence argument for the **nonnative** reassignment only. Set
\[
 G_j(z)=S_j^{-1}\sum_i a_{i,j}e^{iK_j\theta_i(z)}.
\tag{11}
\]
For each fixed $z$, (10) gives $\mathbb E G_j(z)=z_j$. With the coordinate sup norm on the polydisk, the product telescoping bound gives
\[
 \sup_\theta|F_i(\theta;z)-F_i(\theta;z')|
 \le 2r(3/2)^{r-1}\|z-z'\|_\infty.
\]
The CDF derivative is at least $2^{-r}/(2\pi)$; apply this lower monotonicity bound to the two inverse images of $U_i$ to get
\[
 |\theta_i(z)-\theta_i(z')|\le C r3^r\|z-z'\|_\infty.
\]
Hence every $G_j$ is Lipschitz with constant $C r\,123^r$, using $|e^{iu}-e^{iv}|\le|u-v|$, $K_j\le41^{r-1}$ and normalized absolute coefficient sum one. This is a Lipschitz deterministic bound uniform in all random seeds.

Here is the bounded concentration estimate used. For independent centered real variables $X_i$ with $|X_i|\le2b_i$, convexity between the endpoints gives $\mathbb E e^{tX_i}\le\cosh(2tb_i)\le e^{2t^2b_i^2}$ (compare the even series,$(2h)!\ge2^hh!$). Markov applied to the product and optimized in $t$ gives probability at most $2e^{-u^2/(8\sum b_i^2)}$ of absolute sum exceeding $u$. Apply this to centered real and imaginary parts and a union bound, using threshold $u/\sqrt2$ in each: for independent complex summands bounded by $b_i$ in modulus, their centered sum has tail at most
\[
 4e^{-u^2/(16\sum b_i^2)}.
\tag{12}
\]
In (11), $b_i=|a_{i,j}|/S_j$ and $\sum b_i^2\le\max_i b_i$, exponentially small by (7). Thus at any fixed $z$ and $j$ the probability of deviation $>1/32$ is $\le4\exp[-c e^{c_1d}]$.

A mesh of the closed complex polydisk of spacing at most $1/[1000(1+Cr123^r)]$ in sup norm can be chosen with at most $\exp(O(r^2+r\log(2r)))$ points (cover its real/imaginary bounding box by squares, take a parameter point from each intersecting product cell). The Lipschitz bound extends all mesh inequalities $|G_j(z)-z_j|\le1/32$ to the uniform bound $\|G(z)-z\|_\infty\le1/16$. The union bound over the grid and $r=O(d)$ coordinates tends to zero, because its logarithmic count is $O(d^2+d\log d)$ but the negative exponent in (12) grows exponentially in $d$. Thus there is a *single deterministic selection* of all seeds with this uniform approximation. There is no conditioning of the native measure.

Let $y_j=t_j/S_j$, so $|y_j|\le1/8$. The continuous map $z\mapsto z+y-G(z)$ maps the closed radius-$1/4$ polydisk into itself, since $|y_j|+1/16\le3/16<1/4$. Brouwer fixed point yields $G(z_*)=y$. One can apply exactly the closed Euclidean ball version of the theorem (existing external contract EXT-BROUWER-CLOSED-BALL): the polydisk is the unit ball of a finite-dimensional norm, and is continuously homeomorphic to the Euclidean unit ball by the radial rescaling $x\mapsto x\|x\|_2/\|x\|_\infty$ off zero, with continuous inverse. Choosing $\eta_i=e^{i\theta_i(z_*)}$ proves (8). This does not claim that a uniformly continuous choice of $z_*$ in $t$ is necessary or supplied.

## 3. Simultaneous all-covered signed repeat estimates in the same selection

Apply the preceding construction with $a_{\gamma,j}=d\operatorname{Tr}T_{\gamma,41^{n_0+j}}$, active levels contiguous beginning at $n_0$. For $2\le k\le39$ and a bare character $J\in\widehat G_d$, consider on the very same parameter polydisk the random function
\[
 Z_{j,k,J}(z)=\sum_{\gamma:d} e^{ikK_j\theta_\gamma(z)}
 \operatorname{Tr}(T_{\gamma,41^{n_0+j}}^k)
 \sum_{X\text{ rooted on }\gamma}J(X).
\]
By the absence of the indicated higher Fourier modes of (9), its mean is zero at each fixed $z$. Its squared summand modulus budget is bounded by (6), since the root-character sum has modulus at most $d$. Choose $n_0$ large enough for $C/N^2<.0001$ uniformly in (6). With threshold
$u_{k,d}=e^{-(\ell_0-.0008)(k-1)d}$, (12) at $u_{k,d}/2$ bounds the failure probability by
\[
 4\exp[-c d^{-1}\exp(.0011d)],
\]
uniformly $2\le k\le39$: the variance comparison exponent is $2(.0008-.0002)(k-1)d-.0001d\ge.0011d$. For all of these functions the Lipschitz constant is bounded by $e^{C'd}$, because $kK_j\le39\cdot41^{r-1}$, the quantile bound is $Cr3^r$, and the absolute coefficient budget is at most $\sum_{\gamma:d}d|\operatorname{Tr}T_{\gamma,N}^k|\le C e^{Ckd/N^2}$ by the stability sum; $k\le39$. The smallest threshold in this fixed range is $\ge e^{-C''d}$. Refine the previous mesh to spacing $e^{-C'''d}$ for a sufficiently large fixed $C'''$, so the additional Lipschitz error is at most $u_{k,d}/2$. Its count is still $\exp(O(d^2))$. The number of tests is $\le38r C\lambda^d$, and the preceding first-moment tests remain covered. This enlarged union bound still tends to zero. A single successful seed family therefore obeys all repeat bounds everywhere on the polydisk and the first-moment approximation. The **same** Brouwer fixed point used to get exact first sums retains every repeat bound, proving (3).

For the signed pure square sum replace the character-weighted summand by $d(\operatorname{Tr}T_{\gamma,N})^2$, still bounded in squared mass by the right side of (6), up to a fixed constant from $|\operatorname{Tr}T_{\gamma,N}|\le C|\alpha_{\gamma,N}|$. Its absolute and Lipschitz bounds are the same, and its expectation is zero by $k=2$. Include these $r$ extra tests in the same union. Thus $\left|d\sum_{\gamma:d}e^{4\pi iN\Delta S_\gamma}(\operatorname{Tr}T_{\gamma,N})^2\right|\le C e^{-(\ell_0-.0008)d}$ at active levels.

No vanishing higher frequency for $k=40,41$ is claimed: $40\cdot41^j=41^{j+1}-41^j$, $41\cdot41^j=41^{j+1}$. This is a genuine limitation of the Riesz product, not a harmless omission of a test. But for the complete *unmarked* imprimitive subtotal of a clock $m\ge2q_N$, a two-lap period $m/2$, when it exists, is active, so its contribution is bounded by (3) at $k=2,J=1$. Every other proper period $e\mid m$ is at most $m/3$, and the absolute bound from section 1 improves to $C e^{Cm/N^2}5^{-m/6}$ per such period. Summing at most $m$ periods preserves a uniform exponential bound for large $N$. This proves the unmarked conclusion of part 5 including all higher laps.

## 4. Every admissible pressure prefix can be completed in either of two sharply distinct ways

For each $N=41^n$ suppose arbitrary complex numbers $b_1,\ldots,b_{q_N-1}$ obey (1), and prescribe the next $K$ moments to be zero. (Later these will be already-assigned actual numbers of the infinite rephasing induction.) Put $Q=q_N+K$, $t_j=b_j/N$ for the prefix, $t_j=0$ for $q_N\le j<Q$, $t_0=1$, and conjugate symmetry. The underlying quadrature and smooth correction results are TRACE632 sections 2--6 and TRACE1219 (native_exact_pressure_prefix_zero_canonical_comparator.md) sections 1--4. Their hypotheses are verified anew for these arbitrary prefix values, not assumed because they happened to be native.

Indeed let $r_P=e^{-P}$. With $u=q_N-j$, $|t_{q_N-u}|\le r_P^u(1+o(1))$ for fixed $u$, and $|t_{q_N-u}|\le C r_P^u$ uniformly. In the $Q\times Q$ Toeplitz Gram one side of each row has length at most $Q/2$, contributing $o(1)$. The other side costs $\le r_P/(1-r_P)+o(1)<.72$, since $P>.88$. The total off-diagonal absolute sum is bounded by $2\sum_{u\ge1}(u+K) C r_P^u=O_K(1)$. These estimates also hold for the scaling factors of modulus at most 1.1 in the Haar-mixed positive density construction. The inverse expansion in TRACE632 (C5) gives $a^*G^{-1}a=Q+O_K(1)$; their finite unitary extension quadrature therefore has $Q$ distinct angles, weights $1/Q+O_K(Q^{-2})$, separation $\gtrsim_K Q^{-1}$. The proof of (C5) uses the uniform off-diagonal row bound $<.8$ and the total bounded by a fixed constant, not specifically its value 3. All constants are uniform in the chosen prefix. The corresponding mollified Haar-mixed density has exact required moments, positive lower and finite fixed upper bounds, and derivative $O_K(Q)$.

For the **low completion**, carry out the TRACE1219 cell-segment construction for $Q$: $M=\lceil Q^8\rceil$ equal angular cells with integer rounded correct masses, fill a centered segment of each with equally spaced angles at spacing $2\pi/(H_0N)$ for fixed $H_0>2$ larger than twice the uniform density upper bound. Rotate the whole spectrum to the native determinant and then correct the normalized prefix moments with the TRACE632 sum-zero trigonometric deformation. Its target moment error divided by clock frequencies has norm $O_K(Q/M+M/N+Q/N)$; the correction Gram has uniform lower spectral bound from the positive density, and the first and second derivatives of the deformation tend uniformly to zero by the fixed-inverse contraction proof there. The determinant remains exact. Within each segment high-clock phase increments are $(2\pi/H_0)(m/N)(1+o(1))$, uniformly away from $0,2\pi$; total variation of these increments within a segment < $C\|d''\|/M$. Geometric summation by parts therefore gives $O(1)$ per segment and $O(M)$ per high clock, exactly as TRACE1219. This proves the low line of (2) and the spacing. The full occupied segments have total unfolded length $N/H_0+o(N)$; their $O(M)$ boundary points affect any bounded observation window with probability $o(1)$. In the interiors, spacings converge uniformly to $1/H_0$. Common uniform origin there has phase uniformly distributed modulo $1/H_0$ up to $o(1)$ by counting the subintervals of length one local spacing; the other origins see the empty measure. This proves the stated full weak low law, not just its void probability.

For the **high completion**, the TRACE632 section 5 construction applies with $Q$ and $R=\lceil Q^6\rceil$ reserve labels. Take the quadrature for normalized prescribed moments rescaled by $N/(N-R)$ (still admissible with the same bounds), round atom masses to integer multiplicities summing $N-R$, split each tightly into distinct angles within $N^{-5}$. Add a rotated regular $R$-gon to match the determinant, then adjust only that reserve by the exact small sum-zero correction: the unnormalized prefix error is $O(Q+Q N^{-4})$, hence the reserve normalized correction norm $O(Q/R)$. It obeys $Q^{5/2}\|\Delta\|=o(1)$ and the initial reserve Gram is the exact Haar Gram, so contraction gives exact all prefix moments; arbitrarily tiny additional exact-level perturbation avoids any collision with cluster labels (the full-rank deletion argument of TRACE632 section 5). All eigenvalues simple. The normalized high traces differ uniformly for $m\asymp N$ from $\sum_{a=1}^Q c_a e^{im\theta_a}$, $c_a=n_a/N$, by at most $O(R/N+N^{-4})$. The diagonal sum $\sum_a c_a^2=1/Q+O(Q^{-3}+R/N)$ follows from the quadrature weights and $\sum_a w_a=1$. Distinct center separations $\gtrsim Q^{-1}$ give every weighted clock sum $\left|\sum_m w(m/N)e^{im(\theta_a-\theta_b)}\right|\le C_wQ$, by discrete summation by parts (uniformly bounded total variation of the sampled weight); sum over $a\ne b$ with $c_a c_b$ has total cost $O_w(Q)$. The normalized trace error just noted costs $O_w(R+N^{-3})=o(N/Q)$ in the energy. Thus
\[
 E_N=\left(\sum_m w(m/N)\right)\big[1/Q+O(Q^{-3}+R/N)\big]
                +O_w(Q+R),
\]
and $N^{-1}\sum_m w(m/N)\to8/3$. Since $Q/q_N\to1$, this proves the high line of (2). In a fixed unfolded window, the probability of meeting any of the $Q$ clusters is $O_L(Q/N)$ (their angular radii are $N^{-5}$); the probability of seeing any reserve label is $O_L(R/N)$. Hence the empty weak limit, despite exact finite intensity one. All this is a direct completion of arbitrary admissible prefixes, with uniform constants and the native determinant; it does not depend on phases at yet unassigned periods.

## 5. Infinite induction over primitive period, not over tower length

Choose $n_0$ large so that $q_{41^{n_0}}>L_*$, all preceding uniform estimates hold, and (7) follows from (4) for all $d\ge q_{41^{n_0}}$ and all levels $n\ge n_0$. For the latter, divide the two inequalities in (4), absorb $d$ and $2Cd/N^2$ in a strict fixed exponential, and use $P+c_0>0$. Set $q_n=q_{41^n}$. Start with all $d<q_{n_0}$ phases exactly unchanged. For each integer $d\ge q_{n_0}$, let the active levels be
\[
 \{n\ge n_0:q_n\le d\}=\{n_0,n_0+1,\ldots,n_0+r_d-1\}.
\]
This is a nonempty finite consecutive range and $r_d\le C_1 d$, since $q_n=\lfloor n\log41/P\rfloor$.

Assume all phases of periods $e<d$ have already been fixed once and for all (as unit phases at base level $41^{n_0}$). For an active $n$, its known proper-repeat subtotal $I_{d,41^n}$ satisfies (5). If $q_n\le d<q_n+K$, target the complete trace zero. If $d=q_n+K$, construct the comparison spectrum of section 4 from its already-fixed $Q-1$ full traces: for $j<q_n$ these obey (1) regardless of choices at earlier periods, and the $K$ transition zeros were assigned at the preceding stages. Choose the high or low completion exactly as the stipulated set $\mathcal H$ requires. Keep that finite spectrum for all later stages $d\ge q_n+K$, targeting its actual power traces. No later primitive contributes to any previously fixed clock, so this is not circular.

The normalized vector target for the new period is the desired trace minus the already-determined $I_{d,41^n}$, divided coordinatewise by $S_{d,41^n}$. It is in the radius-$1/8$ polydisk uniformly. For transition stages the ratio of (5) to (4) is at most $C e^{-(P-2C/N^2)d}=o(1)$ as the minimum $q_{n_0}$ grows, uniformly even at huge $d$. For later stages use the trivial unitary bound $N$ plus (5) for the numerator. The lower bound (4) is increasing exponentially in $d$; at the first possible $d=q_n+K$ it is at least $c e^{P(K-1)}N(1-o(1))$, uniformly $n\ge n_0$, since $q_n=O(\log N)$. Choose fixed $K$ sufficiently large that $c e^{P(K-1)}>64$, then $n_0$ large. This bounds the $N/S_{d,N}$ ratio by $1/32$, and the repeat ratio by $1/32$, so their sum is $<1/8$. The choice of $K$ precedes that of the final $n_0$; all comparison density constants may depend on $K$, not on $d,N$.

Apply sections 2--3 to the actual primitive coefficients at period $d$, with $j=n-n_0$ labeling exactly the active levels. Conditions (7), the cardinality $r_d\le C_1d$, and the normalized target bound hold uniformly. Obtain one unit phase $\eta_\gamma$ per primitive of this period, so the exact new first sums at all active levels have their required values and all marked/pure-square tests hold. At inactive levels no targets are prescribed at this stage. Their full clock-$d$ trace is nevertheless now exactly determined by the phases assigned through period $d$, not by any future choice. When they become active later, it is part of their genuine reassigned prefix satisfying (1). Complete the induction for countably many integer periods (at each stage finitely many choices with a nonempty solution set). This is why the argument is not a finite-block compactness limit: the fixed smallest level is fitted at *every* later period, the new levels enter sequentially, and the phase disk has a uniform radius for linearly growing dimension.

Choose an argument $\theta_\gamma$ of each phase $\eta_\gamma$, and set $\Delta S_\gamma=\theta_\gamma/(2\pi 41^{n_0})$ modulo one; unchanged periods use zero. At level $41^n$ the multiplier is exactly $\eta_\gamma^{41^{n-n_0}}$, so all genuine multiplicative repeat laws at these dimensions are respected by one fixed action increment. At each fixed $n$, the induction has matched all powers of its chosen comparison: initially its already-determined prefix, then transition zeros, then all later trace targets. The rephased local norm and trace-power bounds remain exactly the native bounds, so the rephased Fredholm Euler product has the same absolute convergence neighborhood of zero as in TRACE1223. There its logarithm is
\[
 -\sum_{m\ge1}\frac{z^m}{m}\sum_{d\mid m}\sum_{\gamma:d}
    d, e^{2\pi iN(m/d)\Delta S_\gamma}
       \operatorname{Tr}(T_{\gamma,N}^{m/d})
 =-\sum_{m\ge1}\frac{z^m}{m}\operatorname{Tr}V_N^m.
\]
The two analytic germs normalized to one at zero are exactly equal. Thus the Euler germ is the exact degree-$N$ characteristic polynomial, not a zero-set comparison. The determinant and finite spectral properties follow from section 4.

Finally each local primitive numerator-ratio coefficient of degree $k$ is homogeneous of degree $k$ in its monodromy. Every equal-multiplicity matched coefficient product therefore cancels the phase with its conjugate, at every level and to every order, as in TRACE1223 section 4. The same applies to the equal-geometric full repeated trace squares. This completes the proof.

## 6. Boundaries, attribution and comparisons

TRACE1223 already realizes perfect polynomials with separately chosen dimension phases (and strong numerical marked repeats), while TRACE1233 realizes a fixed *finite* block with exactly shared dimension powers and every individual literal pressure prefix. The rational, global compatible comparison in native_dimension_compatible_rational_rephase_zero_free_obstruction.md only gives a zero-free analytic correction, and its fixed rational closure constraints are not circumvented by asserting that its shifts can be chosen exactly. The new mechanism is the lacunary Riesz product of bounded coordinate radius and continuous inverse-CDF random-map covering with topological exact filling; it removes the fixed-block restriction and yields literal polynomials simultaneously on the entire infinite tower. The tradeoff is explicit: beyond the fixed protected prefix, the exact native short values may change, and the shifts are arbitrary real orbit-by-orbit numbers. All rephased prefix values are instead fitted exactly and satisfy the original sharp upper bound.

The construction uses no average over a physical parameter, dimension or random origin; probabilities in sections 2--3 are solely a proof of deterministic existence for artificial phases. It uses the classical Brouwer fixed-point theorem (existing exact dependency EXT-BROUWER-CLOSED-BALL); the Riesz product frequency calculation, concentration bound, and covering estimate are proved directly. It does not imply these reassignments arise from any local smooth symbol or physical action, obey the exact exotic auxiliary-dimension constraints, or even preserve all unmarked literal short traces. The genuine dimension-coupled action relations, not merely finite-polynomiality and same-orbit stability plus shared powers, must be used to calculate native $J_2$.
