# The sharp resolution of one deterministic spectrum and the trace-length cost of beating it

**Scope.** We measure the full configuration in one fixed nonempty interval, not one fixed linear statistic. A single uniform origin is the only randomization of a fixed spectrum. There is a universal lower bound for the literal fixed-coupling spectrum with no dynamical or universality assumption. The matching upper bound is realized by typical CUE spectra, not asserted for the literal map. In particular neither weak BGS nor the signed canonical remainder is evaluated. No historical priority claim is made.

## 1. One-spectrum theorem

Use unfolded circumference $N$ and an interval $I=[0,b]$, $0<b<\infty$ fixed. For an $N$-label circular configuration $X$, let $P_X$ denote the law on $I$ after periodic extension and a single uniform common shift. Use the bounded metric $d$ equal to one for different counts, zero for two empty configurations, and otherwise
$$ d(x,y)=\min\{1,\max_j|x_{(j)}-y_{(j)}|\} $$
for equal counts in increasing order. Write $W_p$ for the Wasserstein distance for this metric, $1\le p<\infty$ fixed, and $Q_I$ for the restriction of the unit Sine$_2$ process. Endpoints are null for the stationary laws. Put $L=\log N$ and $T=L^{2/3}(\log L)^{1/3}$.

**Theorem A.** With the infimum over actual $N$-point spectra, not unrelated window codebooks,
$$
 \lim_{N\to\infty}\frac{-\log\inf_X W_p(P_X,Q_I)}{T}
   =\left(\frac32\right)^{2/3}p^{-1/3}.                         \tag{1}
$$
In fact if $X_N$ is a single sample of the $N$-particle CUE for each $N$, under *any* joint coupling over dimensions the same limit holds almost surely with the infimum replaced by $W_p(P_{X_N},Q_I)$. The upper bound on approximation accuracy holds for every deterministic $X$, allowing repeated labels. Neither independence of the $N$ origins nor a replacement of the true $X$ by CUE is used in that bound.

There is a second-order distinction depending on the interval length. Define
$$
 A_b=\log\frac{8}{\pi b}-\frac32,\qquad
 u=W_0\left(\frac{3pL}{2}e^{3A_b+3/2}\right),\qquad
 s=\left(\frac{3pL}{2u}\right)^{1/3},                            \tag{2}
$$
where $W_0$ is the positive real Lambert function. Both in the infimum and in the almost-sure CUE statement,
$$ -\log W_p^p=s^2(u-1/2)+O_{b,p}(s\log s).                     \tag{3} $$
In (3) the infimum is taken *before* applying the negative logarithm. The dependence on $b$ at order $s^2$ is thus detectable in the optimal error even though it drops out of (1). Earlier fixed-order dimension bounds such as TRACE-1587 and its publication version P22c give no remainder uniform in the count; merely letting their fixed count tend to infinity does not prove (1).

## 2. A tail-to-resolution principle and its deterministic construction

For a stationary simple unit-intensity reference $Q$ on the line put $q_k=Q(C_I\ge k)$. Suppose for some $a,\gamma>0$,
$$ -\log q_k=(a+o(1))k^\gamma\log k,\qquad
 \log^+\|\rho_k\|_{L^\infty(I^k)}=o(k^{\gamma+1}\log k),           \tag{4} $$
where $\rho_k$ is its ordered factorial density. Negative logarithms and the norm are only used where $q_k>0$, as is automatic eventually in (4). Then
$$
 \lim_{N\to\infty}\frac{-\log\inf_X W_p(P_X,Q_I)}
 {L^{\gamma/(\gamma+1)}(\log L)^{1/(\gamma+1)}}
 =\left(\frac a p\right)^{1/(\gamma+1)}
   \left(\frac{\gamma+1}{\gamma}\right)^{\gamma/(\gamma+1)}.       \tag{5}
$$
No mixing of $Q$ is needed for the existence assertion with an infimum. For unit Poisson, $a=\gamma=1$, giving $\sqrt{2/p}$ on the distinct scale $\sqrt{L\log L}$. For Sine$_2$, Hadamard gives $\rho_k\le1$, and the Holcomb–Valkó fixed-window overcrowding theorem gives $a=1,\gamma=2$; a constant change of unfolding only changes the fixed $b$. The same leading formula as Sine$_2$ applies to every unit-intensity stationary bandlimited determinantal reference satisfying the compact-symbol count estimate of TRACE-1885. The factorial-density hypothesis matters: a random translate of the integer lattice has a one-dimensional exact representation and a rigid cutoff of the count; concentration of counts alone is not a continuous-position small-ball estimate.

**Template lower bound.** Take $2\le k\le N$, $N>b$, $0<h<1$. The ordered circular list has at most $N$ consecutive $k$-templates after anchoring the first label at zero. For a configuration with at least $k$ points to be within $d$-distance $<h$ of a record requires $k$ ordered observed locations whose differences to the first fall within $2h$ in each coordinate of some template. This also covers ties of the deterministic array, ties at a window endpoint, and the closure of its record support by using closed boxes. By integrating factorial densities (an upper bound even without enforcing consecutiveness),
$$
 W_p^p(P_X,Q_I)\ge h^p\left[q_k-Nb\|\rho_k\|_\infty(4h)^{k-1}\right]_+.  \tag{6}
$$
Use $h=\min(1/2,\frac14(q_k/(2Nb\|\rho_k\|_\infty))^{1/(k-1)})$.
Write $T_\gamma=L^{\gamma/(\gamma+1)}(\log L)^{1/(\gamma+1)}$, $K_*=(L/\log L)^{1/(\gamma+1)}$, and $k\sim xK_*$ for fixed $x>0$. By (4), the terms from $\log^+\|\rho_k\|_\infty/(k-1)$ and $|\log q_k|/(k-1)$ are $o(T_\gamma)$. The normalized upper bound on $-\log W_p^p$ from (6) is therefore
$$ f(x)=a x^\gamma/(\gamma+1)+p/x.                              \tag{7} $$
Optimizing at $x=[p(\gamma+1)/(a\gamma)]^{1/(\gamma+1)}$ and dividing by $p$ yields the right side of (5).

**Adaptive count code.** For a parameter $S$ comparable to $L$, write $T_\gamma(S)$ for the same scale with $S$ in place of $L$, $D=H_0 T_\gamma(S)$, where $H_0>0$ is a sufficiently large **fixed** constant, $H=S-8D$, and $K=\lfloor S^{1/(\gamma+1)}\rfloor$. For $1\le k\le K$, quantize sorted point coordinates into $m_k=\lfloor e^{H/k}\rfloor$ equal bins of $I$, recording all bin indices and the count. Use one separate empty category and one overflow for $k>K$. For large $S$ the number of categories $J$ is at most $2+K e^H$ and their diameters in the count-$k$ sector are at most $2b e^{-H/k}$. Let $v$ be their probability vector under $Q_I$ and $z$ under another law $P$. A maximal coupling of categories followed by any coupling conditional on the matched categories gives
$$
 W_p^p(P,Q_I)\le \operatorname{TV}(z,v)+q_{K+1}
  +\sum_{k=1}^K Q(C_I=k)\min(1,2be^{-H/k})^p .                 \tag{8}
$$
This uses the target masses only: matched mass in a category is at most its target mass. Conditional coordinates need not be independent.

Set $S=L$. The tail term in (8) is $e^{-\omega(T_\gamma)}$. With $Q(C_I=k)\le q_k$, the sum has negative logarithm at least $(\min_x f(x)-o(1))T_\gamma$. Indeed for $k/K_*\to x\in(0,\infty)$ the exponent from (4) and $pH/k$ is (7); if $k/K_*\to0$ the second term alone diverges after normalization, and if $k/K_*\to\infty$ the first does. There are only polynomially many terms in $L$, harmless since $\log L=o(T_\gamma)$. The approximation upper bound reduces to a histogram with error $O(e^{-D})$, and $H_0$ may exceed twice $1+\min f$.

**One single circle, exactly $N$ labels.** Partition circumference $N$ into $M=\lfloor N e^{-2D}\rfloor$ equal intervals, each of length $B=N/M$. In each use an independent sample from the restriction of $Q$ to that interval. Origins at which the whole observation window is in one interval leave out at most $b/B$ of the total length. The normalized interior-origin category law $Y_i$ from a block has $\mathbb E Y_i=v$ by stationarity. Since $\sum_a\operatorname{Var}Y_i(a)\le1$, the expected TV of their equally weighted mean from $v$ is at most $\frac12\sqrt{J/M}$. The count of labels across all blocks has mean $N$ and variance at most $CMB^2$: a unit interval has finite second moment by (4) and a finite covering by translates of $I$, and Cauchy–Schwarz bounds the second moment in $B$ by $CB^2$, even without any mixing inside a block. Add/remove the exact discrepancy in labels, taking distinct locations for additions. Each edit affects a set of origins of length at most $b$, so the extra expected TV is $O_b(\sqrt{B/N})$. The expected total histogram error is bounded by the sum of those three bounds, which is $O(e^{-D})$. Hence a deterministic simple realization exists with that error up to a constant. These are comparison arrays, not changes to the given physical spectrum. This proves (5).

## 3. Why one true CUE sample attains the ceiling

The following two-window estimate controls the *combined* variance of an arbitrary histogram; a separate per-bin error times the number of bins would not suffice. The unfolded CUE eigenphase process is the projection DPP of the $N$ consecutive integral Fourier modes on the circle. This follows directly by expressing its Vandermonde-squared density as a squared Fourier determinant and integrating orthonormal columns. Its kernel is, up to a unit-modulus gauge on each window,
$$
 K_N(x,y)=\frac{\sin\pi(x-y)}{N\sin(\pi(x-y)/N)},\qquad K_N(x,x)=1 .
$$
For even $N$ the displayed gauge can be antiperiodic; use the periodic complex Fourier kernel globally. Gauges do not affect determinants. On a fixed interval its difference from $K(x,y)=\operatorname{sinc}(\pi(x-y))$ in this gauge is $O_b(N^{-2})$ with $\operatorname{sinc}(v)=\sin(v)/v$. Across two disjoint translates of $I$ at circular separation of their starting points $d_0$ with $2b+1\le d_0\le N/2$, its absolute value is $O_b(1/d_0)$.

**Janossy comparison lemma.** On a set of fixed finite length, for two positive determinantal contractions with kernel diagonals bounded by one and pointwise discrepancy at most $\epsilon$, their restriction laws differ in TV by $O_b(\epsilon)$. If the second kernel is the first with the two off-diagonal blocks between two windows set to zero, with those entries bounded by $\epsilon$, the bound improves to $O_b(\epsilon^2)$. In the second case the comparison law is the product of the window marginals. To prove this, interpolate between the $n$ by $n$ Gram matrices along their convex segment. Each minor, including a nonprincipal minor, has modulus at most one by the Gram inner product of exterior products of unit-norm-bounded vectors. The first derivative of the determinant is thus bounded by $n^2\epsilon$. In the second case the determinant is even in the multiplier of both off-blocks, by conjugation by the diagonal sign on the second block, so its first derivative at zero vanishes. The second derivative is bounded by $n^4\epsilon^2$, by expanding over two distinct rows and columns; the remaining minors have modulus at most one along the segment. This includes singular matrices by polynomiality. Absolute Janossy inclusion-exclusion follows from the uniform factorial-density bound one. More explicitly, on a set $E$ the TV difference is at most
$$ \frac12\sum_{n\ge0}\frac{2^n}{n!}\int_{E^n}|\rho_n-\rho_n'| .       \tag{9} $$
Indeed expand all labeled Janossy densities and sum the $L^1$ differences with weights $1/(2k!)$. The convergent exponential sum in (9) absorbs the fixed powers of $n$. In particular the annealed one-window bias from Sine is $O_b(N^{-2})$ in full TV, and the two-window mixing error from product marginals is $O_b((1+d_0)^{-2})$, using the trivial bound for small or overlapping separations.

For any finite category map $c$ of configurations on $I$, let $Z_a=N^{-1}\int_0^N 1_{c(X-t)=a}dt$ with each shifted observation restricted to $I$, and $v_N=\mathbb E Z$. Integrating two origins gives
$$
 \sum_a\operatorname{Var} Z_a
 =\frac1{N^2}\int\!\int
  \left[\Pr(c_s=c_t)-\sum_a v_N(a)^2\right]ds\,dt
 \le C_b/N .                                                     \tag{10}
$$
Equality of categories is **one** observation on the joint law, even if the partition is exponentially large. The bound follows from the integrable two-window error; it does not presume independent sliding origins. For one CUE spectrum this gives expected TV of the histogram from $v$ at most $C_b\sqrt{J/N}+C_b N^{-2}$. With the code in (8), $S=L$, this is $O_b(e^{-2D})$.

Changing a single point by insertion or deletion changes the histogram TV by at most $b/N$, by directly coupling the same origins (allow any number of points on this same circumference when extending the function). The scalar functional $\operatorname{TV}(Z,v)$ therefore has that Lipschitz bound in counting-measure total variation norm. The continuous DPP concentration bound of Pemantle–Peres, Theorem 3.5, with mean total count $N$ shows that its probability of exceeding its mean by $e^{-D}$ is at most $3\exp[-c_b N e^{-2D}]$ for large $N$ (changing the norm convention by a factor two changes only $c_b$). The bound is summable since $D=o(\log N)$. Borel–Cantelli gives an $O(e^{-D})$ empirical error almost surely for every sufficiently large $N$; no cross-dimension independence is used. Equations (6) and (8) prove (1) for one CUE sample. The same argument for $m$ independent CUE spectra at dimension $N$ has expected histogram TV at most $C_b\sqrt{J/(mN)}+C_b N^{-2}$ for their equally weighted mixture by (10).

## 4. Paying for a moving spectrum: optimal trace-length law

Let $U(t)$ be a continuous, piecewise real-analytic unitary path on a compact parameter interval, with finitely many pieces analytic up to the endpoints. Its arc length in *unnormalized* trace norm is
$$ \Lambda=\int\|U'(t)U(t)^*\|_{S_1}\,dt . $$
The path need not be closed. The lower bound also holds for any continuously ordered cyclic real lifts $y_j(t)$ with the indicated total-variation bound below, with no assumed analyticity. For any joint law of parameter and common origin let $P_{U,\mathrm{obs}}$ be the resulting record law on $I$. Let $e_N(\alpha)$ be the infimum of $W_p(P_{U,\mathrm{obs}},Q_I)$ over these paths of length at most $N^\alpha$ and choices of observation law. Then for fixed $\alpha\ge0$
$$
 \lim_{N\to\infty}\frac{-\log e_N(\alpha)}{T}
 =(1+\alpha)^{2/3}\left(\frac32\right)^{2/3}p^{-1/3}.          \tag{11}
$$
It is enough on the attaining side to use a uniform continuous independent parameter and uniform independent origin, and commuting diagonal, piecewise paths with positive rank-one generators (or zero) at all differentiability points. The rank-one direction may switch. Neither this construction nor general tightness implies attainability by a single prescribed port or by the prescribed classical map.

**Total variation of the ordered template paths.** Starting with a cyclically ordered unfolded lift, continue labels preserving cyclic order through crossings, $y_{j+N}=y_j+N$. Then
$$ \sum_{j=1}^N\operatorname{Var} y_j
       \le N\Lambda/(2\pi).                                      \tag{12} $$
For completeness, on any local parameter neighborhood choose a slit missing the spectrum at its midpoint, so that a Hermitian logarithm exists there. One-parameter analytic Hermitian diagonalization (Rellich's theorem) gives analytic angular branches and orthonormal eigenvectors on that neighborhood. Differentiating $U v=e^{i\theta}v$ yields $\theta'=\langle v,-iU^*U'v\rangle$. In any such instantaneous orthonormal basis the sum of the absolute real diagonals is bounded by the trace norm, by the spectral theorem and the triangle inequality. Sorting the real angular lifts merely permutes their derivatives almost everywhere; at coincident analytic branches the derivatives agree except at isolated intersections. Compact subdivision and cyclic relabeling with turns preserve this estimate and give (12). A crossing at the chosen circle cut is *not* counted as a jump by $N$; the lifts are continued, not independently sorted anew at each time. This also proves (12) directly on all elementary diagonal paths used below.

For template start $j$, the difference vector $g_j(t)=(y_{j+i}(t)-y_j(t))_{1\le i<k}$ has length in sup norm at most $\sum_{i=1}^{k-1}(\operatorname{Var}y_{j+i}+\operatorname{Var}y_j)$. Summing all starts bounds the total lengths by $2(k-1)\sum_j\operatorname{Var}y_j$. Each continuous curve of length $v$ has an $h$-net of at most $1+v/h$ centers by sampling arc length at multiples of $h$. If a record is within distance $h$ of the family, an anchored observed $k$-tuple is thus within $3h$ of one of at most $N+N(k-1)\Lambda/(\pi h)$ centers. As in (6),
$$ W_p^p\ge h^p\left[q_k-b\|\rho_k\|_\infty
       \left(N+\frac{N(k-1)\Lambda}{\pi h}\right)(6h)^{k-1}\right]_+ . \tag{13} $$
There is no independence or stationarity requirement on the observation law in this bound. For $k>2$, $0<h<1$, the subtracted term is at most $b\|\rho_k\|_\infty N(1+k\Lambda)6^{k-1}h^{k-2}$. Choosing it to be at most $q_k/2$ gives (7) for Sine with $L$ replaced by $S=(1+\alpha)L$; the change $k-1$ to $k-2$ is subleading. This proves the impossibility side of (11). The same proof gives the corresponding one-sided bound for (4) with log-budget $\log[N(1+\Lambda)]$. In particular any $\Lambda_N=N^{o(1)}$ retains the static leading ceiling.

**Sharpness even with forward rank-one controls.** For $\alpha=0$ take a constant path and use Theorem A. For $\alpha>0$ take $m=\max(1,\lfloor N^\alpha/(\log N)^2\rfloor)$ independent CUE spectra and set $S=\log(mN)$ in the code. Their equally weighted, uniform-origin histogram from §3 has expected TV $O_b(e^{-2D})$. The $N^{-2}$ bias is negligible since $D=o(\log N)$ here. With probability tending to one the TV is at most $e^{-D}$.

We need a simultaneous inexpensive way to join them; arbitrary configurations could cost order $N$ per step. For each CUE spectrum $Y$ the count of an arc $J$ has variance $O(\log(2N))$ uniformly. Indeed the projection variance is $\int_J\int_{J^c}|K_N|^2$. The measure of $x\in J$ with $x+v\notin J$ is at most $2|v|$ for circular $|v|\le N/2$, and $|K_N|\le\min(1,C/|v|)$. Integration gives the claimed logarithm. Its count has the law of a sum of independent Bernoulli variables with means the eigenvalues of its compressed kernel by its Fredholm generating function. For centered count $Z$ and $0<t\le1$ its exponential moment in either sign is at most $\exp(Ct^2\operatorname{Var}Z)$: Taylor's bound for each centered Bernoulli of absolute value at most one, then multiply. At fixed small $t>0$ a union bound over the $N+1$ arcs $[0,j]$, $j$ integral, and over the $m$ samples gives, with probability tending to one,
$$ \sup_{r\le m}\sup_{0\le x\le N}
      |\#(Y^{(r)}\cap[0,x])-x|\le C_\alpha\log N .              \tag{14} $$
Use monotonicity between consecutive integer endpoints. For all sorted labels $y_i^{(r)}$ this gives $|y_i^{(r)}-i|\le C_\alpha\log N$ for a common enlarged constant. The spectra are simple and no endpoint atom occurs with probability one. Fix a deterministic successful outcome of (14) and the histogram estimate.

Give spectrum $r$ the common unfolded shift $2r C_\alpha\log N$, without changing *any* uniform-origin record law. Between successive spectra each of the $N$ individual lifted displacements then lies in $[0,4C_\alpha\log N]$. On a common diagonal basis rotate the labels one by one through those nonnegative distances, then wait. During a rotation $-iU'U^*$ is positive rank one and during a wait it is zero; total trace length is at most $8\pi C_\alpha m\log N\le N^\alpha$ eventually. Lifts need not stay sorted during sequential rotations; their endpoint multisets and the trace length do not depend on intermediate crossings. Choose the relative total duration of moves to be $N^{-2}$ and split the remaining waiting time equally among the $m$ endpoints. Uniform sampling of this continuous parameter, independently of the origin, differs in TV from the ideal record mixture by at most $N^{-2}$. The speed is not bounded in this parametrization; (11) charges *length*, not a time bound at fixed speed. Equation (8) with $S=(1+\alpha)L-O(\log L)$ proves sharpness. A family with a fixed rank-one direction throughout was not constructed.

**Consequences for the actual map.** The unchanged $U_N=e^{iN\tau A_N}M_N$, $\tau=10^{-80}$, is a constant path for (1)'s impossibility bound for all odd $N$. A full static turn $e^{it vv^*}U_N$, $0\le t\le2\pi$, has length $2\pi$ exactly, uniformly in the chosen native port $v$ of norm one. A complete phase-turn average, even with an adaptively correlated common origin, cannot raise the leading ceiling of a single realization. For the actual coupling scan $t\mapsto e^{iNtA_N}M_N$ across an interval of width $\delta_N$, $\Lambda=N\delta_N\|A_N\|_{S_1}\le C N^2\delta_N$ by the explicit finite Weyl-symbol norm bound. A scan of fixed coupling width therefore has universal accuracy exponent at most $3^{2/3}$ times the static coefficient, and a width $N^{-2+o(1)}$ cannot improve the leading coefficient. This is not a matching upper bound for any of these prescribed paths and does not assert such scans have a weak sine limit.

## 5. The refined rate

For Sine, TRACE-1885, equation (2), and its matching tail statement give
$$ \log q_k=-k^2\log k-A_b k^2+O_b(k\log k).                    \tag{15} $$
For example in the product formula use $G_k=\prod_{j=1}^{k-1}j!$,
$\log G_k=\tfrac12 k^2\log k-\tfrac34 k^2+O(k\log k)$ by summing $(k-j)\log j$ or integral comparison, and $\log\binom{2j}{j}=2j\log2+O(\log(2+j))$. Then the $k^2$ coefficient in $\log q_k$ is $3/2+\log(2\pi b)-4\log2=-A_b$. The project product input is used **only** for the refinement; (1) and (11) require only the published leading overcrowding coefficient.

Use $S=L$ for (3) and $S=(1+\alpha)L$ for the path infimum analogue of (3). Write $s_0=(S/\log S)^{1/3}$. In (6) or (13) choose $k$ nearest the minimizer of
$$ g(x)=x^2\log x + A_b x^2 + pS/x,\qquad x\ge1. $$
The minimizer lies between positive fixed multiples of $s_0$ for large $S$. In this range the count error in (15) is $O(s_0\log s_0)$. Replacing $k-1$ or $k-2$ by $k$ in the denominator of $pS/(k-j)$ costs $O(S/k^2)=O(s_0\log s_0)$; the additional log losses from $q_k$ in the tube radius, $6^{k-1}$, the factor $k$, and all fixed constants stay within that remainder. Since $\rho_k\le1$, this bounds $-\log W_p^p$ from above by $\min g+O(s_0\log s_0)$ for all observations. Integer rounding costs $O(\log s_0)$ using $g''=O(\log s_0)$ near the minimizer.

For the other direction apply (8) to the constructions above, almost surely in the one-CUE case. Terms with $k$ outside a sufficiently large fixed multiplicative compact neighborhood of $s_0$ have exponents greater than $2\min g$ for large $S$ by the bounds leading to (7), increasing the compact neighborhood as needed. On the compact neighborhood $p(S-H)/k=O(T_2(S)/s_0)=O(s_0\log s_0)$; for the path upper construction the extra $O(\log L)$ from the number of records is harmless. Equation (15) and $\log K=O(\log S)$ thus bound the distortion sum in (8) by $\exp[-\min g+O(s_0\log s_0)]$. Choose $H_0$ sufficiently large that the histogram and overflow errors are smaller. Finally $g'(s)=0$ is $s^3(\log s+A_b+1/2)=pS/2$, giving $s$ and $u$ from (2) with $S$ in place of $L$ and $g(s)=s^2(u-1/2)$. This proves (3), and also its trace-budget analogue with $S=(1+\alpha)L$.

**Boundary of the result.** A larger fixed weak-test error for a physical spectrum is possible, including failure of weak Sine for an unrelated spectrum. A lower bound in a metric optimizing over *all* local tests is not a lower bound for a single prescribed test such as the canonical form factor. An equally spaced clock gives zero probability of a vacant interval of length one, unlike Sine. A point process with singular factorial measures does not satisfy (4) just because its count tails are known. Allowing an unrestricted independent ensemble of spectra, instead of one bounded-length path, evades the template bound entirely: before freezing, the annealed CUE restriction is already $O_b(N^{-2})$ from Sine in TV. This distinction between ensemble and single record is essential.

**Primary sources and provenance.** Holcomb and Valkó, [Overcrowding asymptotics for the Sine-beta process, Theorem 1](https://arxiv.org/abs/1506.07117); Pemantle and Peres, [Concentration of Lipschitz functionals of determinantal and other strong Rayleigh measures, Theorem 3.5, p. 9 of v3](https://arxiv.org/pdf/1108.0687v3#page=9). The standard one-parameter Hermitian analytic perturbation theorem may be replaced everywhere by assuming (12); the explicit sharpness constructions are diagonal, and native paths are real analytic. The project antecedents are TRACE-1587 (fixed-$k$ template tube), TRACE-1880 (fixed finite-alphabet entropy/block encoding) and TRACE-1885 (relative overcrowding product, used in (15)). [Aurzada, Dereich, Scheutzow and Vormoor, *High resolution quantization and entropy coding of jump processes*](https://arxiv.org/abs/0712.0964) study related optimal finite codebooks and Poisson distortions; neither that classical problem nor their Poisson scale is claimed as new. Here the admissible encodings are actual continuous-translation records with prescribed cardinality, and the length-controlled problem includes true spectral curves.
