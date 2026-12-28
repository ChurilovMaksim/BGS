# Sparse structural packets recover the full pinned signed scalar and all fixed factorial orders

**BGS-TRACE-2027.** At the literal kick and pin, the complete primitive off-diagonal canonical statistic can be read, up to additive $o(1)$, in **every translated packet** of one growing, bounded-overlap partition of the structural displacement group. Each packet sees only a vanishing fraction of the displacements. There is also a product-group version for the entire signed, finite-Haar-subtracted factorial criterion, including exact zero block clocks. The common value is *not evaluated* here. The carrier sampling law does not use any action phase; success concerns the prescribed deterministic amplitudes, not all conceivable amplitude arrays at once. The carrier is not a new random parameter of the map.

## 1. A rank-two Fourier estimate for a sparse partition of unity

Write $e(t)=\exp(2\pi i t)$. At a positive clock $m$, let $G_m=\ker(L^m-I:\mathbb T^2\to\mathbb T^2)$, $L=S^{-1}$, and $|G_m|=|\det(L^m-I)|\asymp(3+2\sqrt2)^m$. All characters are restrictions of integer covectors since $G_m=(L^m-I)^{-1}\mathbb Z^2/\mathbb Z^2$; the annihilator is $(L^m-I)^T\mathbb Z^2$. In particular $|G_m[d]|\le d^2$ by inclusion in the $d$-torsion of the two-torus. One uniform integer covector modulo a common multiple of the exponents of all groups used at this $N$ restricts to a uniform character at *each* clock. This follows by surjectivity of restriction and equal finite fibers. No independence across clocks is required.

For integer $L_0\ge 2s$ set $h=1/L_0$. On the circle take the $s$-fold convolution $J_h$ of the normalized, centered length-$h$ box, with **even** fixed $s\ge r$, and on the $r$-torus put $K_h(z)=\prod_i J_h(z_i)$, $q=L_0^r$. Here $L_0$ is the inverse width, not the cat $L$. The nonnegative bump has integral one, maximum at most $q$, and support in $|z_i|_{\mathbb T}\le sh/2$ for each coordinate. Its Fourier coefficients are
\[
 c_h(k)=\prod_{i=1}^r\operatorname{sinc}(\pi h k_i)^s\ge0,\qquad c_h(0)=1,\quad \operatorname{sinc}(u)=\sin(u)/u .
\]
Use value one at zero. Fourier orthogonality and $c_h(L_0 n)=0$ for every nonzero vector $n$ show that the $q$ grid translates $\omega_a(z)=K_h(z-a)/q$, $a\in(h\mathbb Z/\mathbb Z)^r$, sum to **one**; at most $(s+1)^r$ are nonzero at any point. The normalization $1/q$ is essential for interpreting total variation across all cells.

For $k\ne0$ let $d(k)=\gcd(|k_1|,\ldots,|k_r|)>0$, ignoring zero coordinates. If $r>t+1$, then
\[
           \sum_{k\ne0} c_h(k)d(k)^t\le C_{r,s,t}q.                 \tag{1}
\]
Indeed $d(k)^t\le\sum_{a\mid k_i\ \forall i}a^t$ for $t\ge0$. Write $B_a=\sum_{j\in\mathbb Z}\min(1,(ha|j|)^{-s})$ with the zero summand one. For $ha\le1$ integral comparison gives $B_a\le C/(ha)$; for $ha>1$, $B_a-1\le C(ha)^{-s}$. Thus $B_a^r-1\le C(ha)^{-r}$ in both ranges. Summing $a^t(B_a^r-1)$ proves (1); all sums converge absolutely.

If $\Xi=(\xi_1,\ldots,\xi_r)$ consists of independent such covectors, then the random character $\xi(k)=\sum_i k_i\xi_i$ is uniform on $d(k)\widehat G_m$: the linear map is a homomorphism, and Bézout gives this exact image. For any complex $f$ on $G_m$, using the unnormalized transform $F(\chi)=\sum_x f(x)\chi(x)$,
\[
       \mathbb E|F(\xi(k))|^2
       \le |G_m[d(k)]|\sum_x |f(x)|^2
       \le d(k)^2\sum_x |f(x)|^2 .                                     \tag{2}
\]
Indeed Parseval over the full dual bounds the sum over its subgroup, whose index is $|G_m[d(k)]|$ by finite character orthogonality. Equivalently the subgroup average is exactly the sum of squared $f$-sums over cosets of $G_m[d(k)]$. This handles composite orders and all aliased characters, including the trivial character. It is not permissible to replace the linear combination by a uniform full character for nonprimitive $k$.

## 2. Complete off-diagonal compensation on a single common carrier

Here use $r=s=4$, $N=41^n$, Heisenberg band supporting the canonical square tent $w$. Use the genuine **exact** W6 rooted coefficient on $G_m$, with its winding and feedback phase, not a phase-averaged model. Let $f_m$ be that coefficient restricted to least-period-$m$ roots, zero elsewhere. We use the [complete primitive displacement input](native_equal_clock_complete_displacement_joint_phase_law.md), §1, and the [exact primitive diagonal](native_primitive_diagonal_displacement_fourier_profile.md), §1: $B_m=\sum|f_m|^2=1+O(e^{-cm})$ in this band, $Z_m=\sum|f_m|=e^{Pm}(1+O(N^{-1}))$, $P>0$, and the root phase is invariant under cyclic rerooting. The unmasked same-orbit sum is $mB_m$, since every primitive root has exactly $m$ reroots with the same coefficient. The discarded improper roots have absolute mass $O(1)$ per canonical clock. The [unmarked energy bound](../trace-bridge/microscopic_unitary_stability_20261027.md), TRACE-115/116, is $V_N=O(N/\log N)$. Cauchy--Schwarz in the band gives
\[
 N^{-2}\sum_m w(m/N)|\textstyle\sum_x f_m(x)|^2
      =V_N+O((\log N)^{-1/2}),\qquad
 N^{-2}\sum_m w(m/N)m B_m=4+o(1).                                      \tag{3}
\]
The second constant is $\int t w(t)dt=4$, not the Haar plateau $8/3$. A common unit phase in an exact trace convention cancels in (3).

For a mask $M=1$, $M=1_{[x]=[y]}$, or $M=1_{[x]\ne[y]}$ on primitive pairs define the actual signed subtotal
\[
 A_{m,M}(b)=\sum_{x,y} f_m(x)\overline{f_m(y)}M(x,y)
                K_h(\Xi(x-y)-b),\qquad
 A_{m,M}^0=\sum_{x,y}f_m(x)\overline{f_m(y)}M(x,y).
\]
Here $\Xi v=(\xi_i\cdot v)_{i=1}^4$ in circle coordinates, and $b$ is *any continuous center*. Use one $\Xi$ across the entire band. Then
\[
 \mathbb E_\Xi\left[N^{-2}\sum_m |w(m/N)|
     \max_M\sup_b|A_{m,M}(b)-A_{m,M}^0|\right]\le C q/N.                \tag{4}
\]
For $M=1$ each nonzero Fourier coefficient of the signed displacement array is the nonnegative $|F_m(\xi(k))|^2$. For the same-orbit mask it is the nonnegative $\sum_O|F_{m,O}(\xi(k))|^2$ using $f_{m,O}=f_m1_O$. Summing (2) over the disjoint orbits still costs only $d(k)^2 B_m$, not $mB_m$. Fourier expansion at any shift, the triangle inequality and (1) with $t=2$ bound the *per-clock* expected supremum error for both masks by $CqB_m$. Subtract them for distinct orbits. This proves (4), with absolute values before the clock sum, but **after** the coherent rooted sum at each clock. It neither takes absolute values over individual root pairs nor assumes they are independent.

Consequently any bounded extra temporal weight and even a different carrier-dependent center at every clock are allowed. For the grid packet masses $a_{m,j}=A_{m,M}(j)/q$, one has $\sum_j a_{m,j}=A_{m,M}^0$ exactly and
\[
 \sum_j |a_{m,j}-A_{m,M}^0/q|
     \le \sup_b |A_{m,M}(b)-A_{m,M}^0|.
\]
Thus (4) controls variation jointly across clocks and **all** packet bins, and arbitrary bounded readouts of those two indices. Any one chosen packet, after multiplication by $q$, reads the full primitive signed remainder $V_N-4+o(1)$ if the bound in (4) is $o(1)$. Any two chosen packet centers have signed difference $o(1)$ under that same normalization, *without* assuming a limit of $V_N$. Off-diagonal phases really are the original phases. No hard cut is claimed for arbitrary subsets of the support and no claim that a whole geometric pair is marked independently of its two rootings.

These tubes genuinely have small volume, not just small Fourier tails. For the normalized unweighted **pair** array put $f=1/|G_m|$ on $G_m$; then $A^0=1$ and its squared mass input in (2) is $1/|G_m|$. For the normalized absolute primitive pair array put $f=|f_m|/Z_m$; here it is $B_m/Z_m^2$. For either array the expected per-clock supremum error of the smooth density is $O(qe^{-cm})$. Apply this also at width $2h$ (no partition of unity needed there). Markov and a union bound, costing only $O(N)$ clocks, give an exponentially small exceptional probability for simultaneous upper and positive lower density bounds at every center and clock, since $q$ is polynomial. The narrower density is bounded by $q$ and supported in the stated box, and the broader spline is bounded below by $c q$ on that box by positivity throughout the interior of its support (for $N$ large so no wrapping issue). Thus every translated support box contains a fraction between $c/q$ and $C/q$ of all structural displacements by counting, and of the complete absolute primitive pair mass. The latter is exponentially large before division by $Z_m^2$. This does **not** make the signed error for a sharp indicator small.

## 3. All fixed factorial orders, including collision strata

Fix order $k\ge2$ and any constant $H>0$. Take the exact finite [factorial Fourier/partition identity](../trace-bridge/trace_to_local_statistics_bridge.md), (4)--(7),(10), with $\mathbf m\in\mathbb Z^k, \sum m_i=0, |m_i|\le HN$. For each partition $\pi$ order its blocks canonically (say by their minima), put $n_B=\sum_{i\in B}m_i$, and denote the ordinary block product by $P_{\pi,\mathbf m}=\prod_B\operatorname{Tr}U_N^{n_B}$. Write $z=\#\{B:n_B=0\}$ and $u=|\pi|-z$.

Use $r=k+2$ and the smallest even $s\ge r$. Give every **block position** an independent $r$-tuple of integer covectors $\Xi_B$; the same positional list may be reused across all clocks and partitions. In particular two distinct positions carry independent maps even when their clocks are equal or opposite. For $n_B\ne0$ let $f_B$ be the complete exact W6 coefficient for the positive trace at $|n_B|$, conjugated when $n_B<0$, restoring any common trace-convention phase, so $\sum f_B=\operatorname{Tr}U_N^{n_B}$. Use **all** roots here, not the primitive truncation in §2. Their squared mass is bounded by $C_{k,H}$ for $1\le |n_B|\le kHN$: the [exact Gaussian scalar and modulus estimates](physical_primitive_diagonal_phase_modulus_joint_20261208.md), §1 (1)--(3), bound its squared modulus above by $C\exp(C|n_B|/N^2)\Lambda_{|n_B|}^{-1}$, where $\Lambda_j$ is the periodic unstable multiplier. This upper bound uses the uniform modulus ratio $1+O(N^{-2})$ *per step* and bounded transverse factor, not the band-only $1+O(1/N)$ expansion at short clocks. Formula (T) of [periodic equidistribution](weighted_periodic_equidistribution.md) at the constant test bounds the sum of inverse unstable multipliers uniformly: $|\det(I-DF^j)|=\Lambda_j(1-\Lambda_j^{-1})^2$ for the oriented hyperbolic map. This proof includes all small positive clocks after increasing the constant. It applies for large odd $N$ without the primary tower restriction.

When $u>0$, define the packet of this term by
\[
 P_{\pi,\mathbf m}(b)=N^z\sum_{(x_B)_{n_B\ne0}}
       \prod_{n_B\ne0} f_B(x_B)\;
       K_h\!\left(\sum_{n_B\ne0}\Xi_B x_B-b\right).                   \tag{5}
\]
When $u=0$ leave the term $P_{\pi,\mathbf m}=N^z$ **exactly unchanged** for all $b$; it contains no root variable. This is a joint tube on the product of the actual structural root groups, not a restriction to equal roots between different trace factors.

Except for the constant Fourier mode, (5) factors into products of *independently probed* Fourier coefficients. Thus (2), scalar Cauchy--Schwarz and independence between block positions give for mode $v\ne0$
\[
 \mathbb E \Big|\prod_{n_B\ne0} F_B(\xi_B(v))\Big|
       \le C_{k,H}d(v)^u .
\]
No such factorization of expectations would follow just by reusing the *same* carrier on repeated clocks. Bounds (1) and $r>u+1$ imply $\mathbb E\sup_b|P_{\pi,\mathbf m}(b)-P_{\pi,\mathbf m}|\le C_{k,H} qN^z$.

For each fixed $\pi$ and fixed set of precisely $z$ zero blocks, when $u>0$ the $z$ zero block equations and the global zero-sum equation are linearly independent. Indeed pivot one distinct coordinate in each zero block and one in a remaining block; the pivot variables are uniquely determined by the others. Therefore there are at most $C_{k,H}N^{k-1-z}$ such tuples. Impossible patterns (e.g. $u=1$) contribute zero. No independence of all the zero constraints is assumed in the separate $u=0$ case. Summing over the fixed finite number of partitions and subsets proves
\[
 \boxed{
 \mathbb E N^{-k}\sum_{\mathbf m}\sum_{\pi}
      |\mu(\pi)|\,\sup_b|P_{\pi,\mathbf m}(b)-P_{\pi,\mathbf m}|
       \le C_{k,H} q/N .}                                             \tag{6}
\]
This is an absolute **approximation error** to the old signed trace products, not absolute comparison of those products to CUE. It is compatible with TRACE-010. It holds simultaneously for any bounded arrays multiplying the summands, including choices made after the carrier (times the supremum bound), and arbitrary individual packet centers. In particular insert the prescribed test weights $(k!)^{-1}\prod_i\widehat b(m_i/N)$ and the signed Möbius coefficients of [the exact open criterion](../../record/remaining_breakthrough_task_20261021.md), §3. Only the deterministic spectral statistic is being reconstructed. Subtract the **same exact finite Haar reference** $e_k(T_{N,b})$ on both sides; no Haar-side packet or Haar comparison is being proved.

For macroscopic nonzero clock tuples having at least one $|n_B|\ge cN$, these joint support boxes also have unweighted pair-product volume comparable to $1/q$, simultaneously over their centers and all such $O(N^{k-1})$ tuples with overwhelming probability. In fact for the normalized counting array the nonconstant Fourier term is the product of annihilator indicators. Bounding by just the indicator on that one large group gives $Cq/|G_{|n_B|}|$ for the expected density error by (1),(2) with $t=2$; use the two-width argument of §2. For small clocks we claim the error in (6), not a uniform volume fraction for groups too small to fill these boxes.

## 4. A single fixed choice and the boundary of the result

Choose $L_0=\lfloor N^{(1-\epsilon)/r}\rfloor$, any fixed $0<\epsilon<1$. Bounds (4),(6) have expectation $O_{k,H}(N^{-\epsilon})$. Consequently some deterministic realization has the stated additive $o(1)$ reconstruction, also satisfying the high-probability volume statements. Equivalently use independent Haar profinite integer coordinate vectors and restrict them at each clock's exponent; the finite restrictions have exactly the finite laws above (successive compatible uniform lifts suffice to construct them). On $N=41^n$, Markov at threshold $N^{-\epsilon/2}$ and summability show that almost every *single compatible profinite carrier array* works eventually for each fixed order, bandwidth and the pair conclusion (use countably many integer bandwidths). No independence in $N$ is needed. Per finite $N$ all these carriers are represented by ordinary integer covectors on the finitely many groups tested; for fixed order and bandwidth, using the product of their determinants as modulus takes only $O_{k,H}(N^2)$ bits per coordinate. Per-$N$ existence applies to all odd $N$; an almost-sure claim over all odd $N$ is not inferred from that summability argument.

The $q/N$ cost in (4) is sharp **in mean on the actual same-orbit and full primitive arrays at the zero center**, when $L_0$ grows. For both masks all extra Fourier intensities there are nonnegative for each carrier. Put $J=\lfloor L_0/4\rfloor$. Among integer vectors in $\{1,\ldots,J\}^4$, at least $(1-\sum_{d\ge2}d^{-4})J^4\ge J^4/2$ have gcd one: nonprimitive vectors lie in the union of the fourfold multiples of some $d\ge2$, and the displayed series is bounded by the integral tail plus its first summand. All these coefficients $c_h(k)$ exceed a positive absolute constant by the sinc bound on $[0,\pi/4]$. Each such $k$ samples the *entire* dual uniformly, so the exact expected intensity on either array is $B_m$, by Parseval classwise or globally. The expected positive excess at this center is therefore at least $c q B_m$ per clock. Its canonical band energy is at least $c' q/N$, because $B_m$ tends uniformly to one and $w$ is positive on a fixed interior interval. This lower bound does not concern the difference of the two arrays (the primitive-frequency mean cancels there), exclude an exceptional better carrier, or give a one-sided bound away from zero. A bad deterministic carrier can fail completely: four zero covectors yield the same coordinate zero at every displacement, making every disjoint packet empty. The small-volume and transfer conclusions are not statements about a prescribed low-frequency direction, Euclidean closeness in physical phase space, a sharp box indicator, or arbitrary marks inside the selected packet. Bounded-overlap weights are used, not necessarily unions of whole unrooted orbits. There is no computational claim of efficient evaluation over exponentially many roots. The original signed $-4/3$ limit for the distinct primitive contribution, the factorial discrepancy, and BGS remain open: the theorem localizes the *unknown pinned value itself*, not merely the already-small part of a discarded subfamily.
