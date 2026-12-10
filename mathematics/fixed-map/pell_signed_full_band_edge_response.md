# A signed full-Heisenberg-window response to the primitive physical marks

Claim: **BGS-TRACE-380**.

**10 December 2026.** This computes a nonvanishing signed difference on every clock of the original post-Heisenberg mask, not just a domination, a rounded spectrum, or an equivalence. There are an actual finite theorem at the literal coupling and a sharper asymptotic theorem in a **shrinking-coupling** window. Neither gives the fixed-coupling BGS limit.

Use the unit primitive pair of [the original endpoint theorem](physical_full_pair_equivalence_two_primitive_marks_20261209.md), its positive $\mu=\int\cos\Phi_\tau$, $N=u_r$ for odd $r\ge23$, and its common phase $\eta_m$. With the unchanged post-Heisenberg weight $w$ and $W=\int_1^2w$, set $f=w/W$, $I_w=\int_1^2t f(t)\,dt$ and
\[
 \Delta_N=\frac1{N^2}\sum_{N<m<2N} f(m/N)
      \big(|Y_m|^2/\mu^2-|\operatorname{Tr}U^m|^2\big),\qquad
 K=\frac{29967903}{4000000}\pi^2\sqrt2
   =V/2-\frac{7\pi^2}{10^6}.
\]
Thus $\Delta_N$ is exactly the difference of the two signed scores in $W$ units; they have the **same** discrete background. $V$ is the [independently computed classical edge coefficient](primitive_edge_normalization.md). Then:

* At the fixed $\tau=10^{-80}$, for **every odd $73\le r\le105$**, $\Delta_N>34(N\tau/r)^2>0$. At $r=95$ the scaled answer obeys $|\Delta_N/(N\tau/r)^2-2KI_w|<10^{-5}$. The small absolute size is important: this is a resolved signed response of the two marks, not an order-one change to the original statistic.
* Let odd $r\to\infty$ and $d_*(r)$ be the largest proper divisor of $r$ (one for prime $r$). If
\[
 N^2|\tau_N|\longrightarrow0,\qquad
 \frac{r^2\lambda^{d_*(r)}}{d_*(r)N^4}=o(|\tau_N|),\qquad
 \lambda=3+2\sqrt2,
\]
then $\Delta_N/(N\tau_N/r)^2\to 2KI_w>0$. Sufficient lower scales are $rN^{-10/3}=o(|\tau_N|)$ for arbitrary odd periods, or $r^2N^{-4}=o(|\tau_N|)$ for prime periods. The main term depends on a signed covariance between the intra-cluster velocity and the actual centered mark. Unmarked scalar returns or an absolute count of nearby levels do not supply its value.

## An exact first variation with its physical sign

Use $(G,M,U,\rho,x,H,h,G^\#,A,B)$ from the [physical Pell contact proof, §§1–3](pell_centered_mark_contact.md), with $x=N\tau$. Here $H$ is the genuine finite-fibre Hessian, $G^\#$ the bare period-averaged kick, and $B=\operatorname{Im}(\rho^{-1}U^r)/(rx)$ the exact Hermitian return observable. Write $\operatorname{tr}=\operatorname{Tr}/N$. We will use $\|H\|<278$, sharper than needed there: the sum of the squared displacement sup norms is $(1+\lambda^{-2})/[4(1-\lambda^{-2})]<13/48$, and each contributes at most $2050/2$ times this squared norm. There is no constant Weyl mode, so $\operatorname{tr}H=0$.

Let $K_N=r\operatorname{tr}(HG^\#)$. For a raw coefficient $g_n$ put $q_n=\Re(g_n\sum_{v\in{\cal O}(n)}\overline{g_v})$, summing supported labels in its modular $C$-orbit. All $q_n>0$; the four exceptional overlaps and absence of other returns are proved in the preceding note. It gives the exact formula $K_N=\sum_n q_n\sum_w N^2[1-\cos(2\pi n\cdot w/N)]$. Therefore
\[
 0\le K-K_N\le 3\cdot10^6/N^2.                                          \tag{1}
\]
Indeed $\sum q_n\le(\sum |g_n|)^2<4$, $|n|_1\le10$ and $\sum_w\|w\|_\infty^4<1$ control the quartic Taylor remainder. At $n=(k,l)$ the sum of squared displacement projections is $\sqrt2(6k^2+3l^2-8kl)/32$, the two geometric series on the physical early and late ends. Thus the quadratic coefficient is $\pi^2\sqrt2\,\sum_n q_n(6k^2+3l^2-8kl)/16$. The exact native diagonal sum $\sum_n |g_n|^2(6k^2+3l^2-8kl)$ is $8(4794867/320000)$; replace the four exceptional $|g_n|^2$ by $q_n=|g_n|^2-7/4000000$. Their four polynomial multipliers sum to 36. This is precisely the displayed $K$. In particular $104<K<105$. In the exact intra-cluster observable this yields
\[
 \left|-\frac{Nr}{\tau}\Im\operatorname{tr}[(A-\mu I)B]-K\right|
 \le 3\cdot10^6/N^2 +(2050r+20000)rN|\tau|.                           \tag{2}
\]
This follows immediately from the signed expansion (3) and its covariance proof in the contact note. At literal $r=105$ (2)'s error is below $2\cdot10^{-33}$, without diagonalizing any giant matrix.

## All resonant times have a directed signed effect at the Heisenberg scale

For $m=qr$, $N<m<2N$, set $y=mx$, $T_m=\rho^{-q}\operatorname{Tr}(U^m)/N$,
\[
 D_m=\frac{r}{m\tau^2}\,
       \frac{\rho^{-q}}{N}(\eta_mY_m-\mu\operatorname{Tr} U^m).
\]
We have the finite disk estimate
\[
 |D_m-K|\le P_m:=3\cdot10^6/N^2+70000r/m
             +1112r^2N|\tau|+58mN|\tau|
             +240r\lambda^{-\lfloor m/2\rfloor}/(m|\tau|).             \tag{3}
\]
In fact $\|\rho^{-1}U^r-\exp(irxG^\#)\|\le4r^2x^2$ by the second derivative estimates for the actual product and the single exponential, whose first derivatives coincide. Telescoping $q$ powers in norm therefore costs at most $4mrx^2$. The linear term in $\operatorname{tr}(\exp(iyG^\#)H)$ is $iyK_N/r$; the zeroth term vanishes. The remainder is at most
\[
 \|H\|\frac{y^2}{2}\|G^\#\|_2^2,\qquad
 \|G^\#\|_2^2=\frac{1650797}{4000000r},
\]
where the norms are respectively operator and normalized Hilbert--Schmidt. The first inequality uses the spectral theorem and $|e^{it}-1-it|\le t^2/2$ in normalized trace norm. The second is the [exact native return identity](uniform_orbit_overlap.md). Multiply by $-i\tau/N$ from $A-I=-i\tau H/N+O_{\rm op}(10000\tau^2)$, and use $0\le1-\mu\le60000\tau^2$ to obtain the first four terms of (3). In particular the sign of the physical shift is **positive**, from $(-i\tau/N)(imN\tau)$. For negative $\tau$ the same product is positive.

For the last term the exponential endpoint replacement can be made explicit. At $h=\lfloor m/2\rfloor$ retain the pure early and late displacements for $h$ steps on each side, zero in the middle. Comparing with the exact $(1-\lambda^{-m})^{-1}$ centered displacement, the total discrepancy in $N$-scaled displacement sup norms is at most $(\lambda^{-m}+\lambda^{-h})\sum p/(1-\lambda^{-m})$, where $\sum p<1$. Restoring the two infinite pure ends costs another $\lambda^{-h}\sum p$. Each unit of displacement costs at most $48|\tau|$ by unitary Duhamel. With trace divided by $N$ the total cost is less than $240|\tau|\lambda^{-h}$, as used in (3).

From the same one-return estimates, by telescoping the *actual* $q$ powers,
\[
 |T_m-1|\le t_m:=mN|\tau|
       (0.65/\sqrt r+2rN|\tau|).                                       \tag{4}
\]
Indeed $\|\rho^{-1}U^r-I\|_2\le r|x|(\|G^\#\|_2+2r|x|)$ by Taylor expansion and normalized Hilbert--Schmidt contraction. In terms of (3) the resonant normalized intensity difference is exactly
\[
 \frac{ |Y_m|^2/\mu^2-|\operatorname{Tr}U^m|^2}{N^2(m\tau^2/r)}
 =2\mu^{-1}\Re(\overline{T_m}D_m)
     +\mu^{-2}(m\tau^2/r)|D_m|^2.                                      \tag{5}
\]
At all odd $23\le r\le105$ at literal coupling, $P_m<71$ and $t_m<0.08$ (largest $N^2\tau<0.604$; the exact per-index bounds are in the replay). Thus the right side is greater than $2[104-71-0.08(105+71)]>36$. For the stated shrinking window $P_m+t_m=o(1)$ uniformly, so the right side tends to $2K$ uniformly. These statements are for all the resonant clocks, not yet for the full band.

## The off-resonant clocks cannot overturn this sign in the indicated range

Denote by $\|\cdot\|_{\mathcal W}$ the coefficient $\ell^1$ norm in the finite odd modular Weyl basis, not operator norm. It is submultiplicative by the phase-twisted convolution law and invariant under conjugation by $M$. Write each translated centered word with its $M^m$ on the right. The remaining product of exponentials has $\mathcal W$ norm at most $\exp(2m|x|)$ for every real translated parameter. For the centered average at parameters $+1,-1$ minus the unmarked value at zero,
\[
 \|\hbox{centered interaction difference}\|_{\mathcal W}
 \le e^{2m|x|}(48^2\tau^2+2050|\tau|/N)/4.                            \tag{6}
\]
The two Duhamel differentiations and the product rule here use the Banach algebra bound $e^{2m|x|}$, **not** unitarity in coefficient norm. Each derivative of the translated generator costs respectively $48|\tau|\|d_l\|_\infty$ and $2050|\tau|\|d_l\|_\infty^2/N$; middle metaplectic conjugates are isometries of this norm. Integrate the symmetric second-difference kernel of mass $1/2$ and use $(\sum_l\|d_l\|_\infty)^2\le1/2$ from the [exact finite word](marked_energy_finite_all_time.md).

For $r\nmid m$ and $d=\gcd(m,r)$, every linear Weyl trace satisfies
\[
 |\operatorname{Tr}(W(v)M^m)|^2
   \le|\ker(C^m-I\bmod N)|
   \le |\det(C^d-I)| <\lambda^d .
\]
The first bound is the trace of conjugation in the finite Weyl basis: only fixed labels contribute, each by a unit scalar. Bézout and Smith normal form prove the second bound. For prime $r$ the kernel is in fact trivial. Thus each off-resonant absolute *raw squared-trace difference* is bounded by $1.2\cdot10^6\lambda^d|\tau|/N$ throughout the literal range: the two trace moduli after normalization have sum $<50\lambda^{d/2}$ and their complex difference is at most $24000\lambda^{d/2}|\tau|/N$ after the common phase. Here (6), $\mu^{-1}<1.01$, $(1-\mu)\le106\tau^2$, $e^{2m|x|}<21$ suffice. For the shrinking window the same bound holds eventually, replacing 106 by 60000 as $N|\tau|\to0$.

The original nonnegative mask decreases on $[1,2]$, $\int f=1$, and $f(1)<20$, by [the exact original convolution enclosure](../../computations/verification/replay_ternary_post_heisenberg_interval_20261202.py). Its total sampled mass on the strict full band is at most $N$. Consequently all off-resonant contributions to $\Delta_N$ in absolute value cost less than $3.6\cdot10^6 N^{2/3}|\tau|/N^2$, using $\lambda^{r/3}<(3N)^{2/3}$. This is less than $(N\tau/r)^2$ at every literal odd $73\le r\le105$, checked by the integer inequality $(3600000r^2)^3<N^{10}|\tau|^3$. For the asymptotic improvement group by $d\mid r$, $d<r$: the total weight on all multiples of $d$ is at most $N/d+20$, by monotonicity. Since the successive ratios of $\lambda^{j-1}/(j-1)$ to $\lambda^j/j$ are at most $2/5$ for $j\ge2$,
\[
 |\Delta_{\mathrm{off}}|
 \ \le C\frac{|\tau|}{N^2}\sum_{d\mid r,\ d<r}\frac{\lambda^d}{d}
 \ \le C'\frac{|\tau|}{N^2}\frac{\lambda^{d_*}}{d_*}.
\]
This is $o((N\tau/r)^2)$ throughout the stated shrinking window. The sufficient all-odd rate follows from $d_*\le r/3$, monotonicity of $\lambda^t/t$ for $t\ge1$, and $\lambda^{r/3}<(3N)^{2/3}$.

## Passing the original mask over every integer time

The strict sampling of multiples has total $f$-mass at least $N/r-40$, by integral comparison on the $r/N$ mesh, allowing the two open endpoints. Thus (5) gives a positive resonant contribution $>35(N\tau/r)^2$ before subtracting the full off-resonant budget. For the limit, $(r/N)\sum_{r\mid m} (m/N)f(m/N)\to I_w$ on the same strict interval. Its explicit error is at most $150r/N$: the total variation of $tf(t)$ on $[1,2]$ is at most $2f(1)+\int f<41$ by the product rule for bounded-variation functions; its supremum is at most 40, and either omitted endpoint costs at most this supremum times the mesh. Equations (3)–(6) now prove the two conclusions.

For the higher-precision finite assertion put $P=\sup P_m$ and $t_*=\sup t_m$ over the band (use the right/left endpoint for each positive term). From (5) the absolute difference from $2K$ is at most
\[
 2\mu^{-1}[P+(105+P)t_*]+210(\mu^{-1}-1)
       +\mu^{-2}(2N\tau^2/r)(105+P)^2 .
\]
Multiply by the sampled $tf$ mass, at most $2(1+40r/N)$; add $210\cdot150r/N$ for the Riemann error and the above scaled off-return budget. The [exact rational replay](../../computations/verification/replay_pell_signed_full_band_edge_response.py) verifies the $r=95$ rounding, all signs, and the raw 32-mode coefficient separately. It also checks the matrix signed trace at nonzero literal coupling in small dimension; no $N=u_{95}$ matrix is diagonalized. The coefficient is not advertised as the ordinary central CUE form factor or as a fixed-$\tau$ asymptotic.

## Numerically resolved physical value, with a rounding proof for the original mask

The [independent integer quadrature](../../computations/verification/replay_pell_original_mask_gevrey.py) encloses
\[
 1.10707706043381981938<I_w<1.10707706043381981940,\qquad
 231.536227968640365226 < 2K I_w <231.536227968640365228 .
\]
For $r=83$, $N=29468083200663558275864384257639$, the preceding analytic error guard in the full-response replay is less than $8\cdot10^{-15}$. Thus the *physical entire-window* statistic satisfies
\[
 231.5362279686403572
 <\frac{\Delta_N(10^{-80})}{(N\,10^{-80}/83)^2}<
 231.5362279686403733 .                                                 \tag{7}
\]
The two extra inequalities are certified, not least-squares estimates from simulated eigenvalues.

Here are the quadrature details so that the integration is reproducible without a numerical black box. The positive scalar multiplying $w$ cancels. Put $u=2-t$, $F(a)=\exp[-1/(a(2-a))]$ on $0<a\le1$, $F(0)=0$, and $p(u)=\int_0^u F(a)F(u-a)\,da$. The original bump convolution indeed becomes $p(u)$ by substituting $a=1-x$; $I_w$ is the ratio of the integrals of $(2-u)p(u)^2$ and $p(u)^2$ over $0\le u\le1$. For the disk $|z-a|\le a/2$, $\Re[1/z]\ge 2/(9a)$ and $\Re[1/(2-z)]>0$. Partial fractions give $|F(z)|\le e^{-1/(9a)}$. Cauchy's estimate, maximization of $a^{-k}e^{-1/(9a)}$, and $k!\ge(k/e)^k$ imply $\|F^{(k)}\|_\infty\le18^k(k!)^2$ including flat extension at zero (take the preceding pointwise bound before maximizing). Leibniz and $\sum_{j=0}^k 1/\binom{k}{j}\le3$ give at most $3\cdot18^k(k!)^2$ for the derivatives of the inner integrand. It is flat at **both** endpoints.

On the grid $u=j/L$, $L=65536$, the composite trapezoid inner rule has error at most $12(3/L)^{24}(24!)^2$. Indeed the Euler–Maclaurin endpoint terms vanish; the order-24 remainder has coefficient at most $2\zeta(24)/(2\pi)^{24}$ by the absolutely convergent Fourier series of the periodic Bernoulli polynomial. The integration length is at most one. Every actual $F(j/L)$ is approximated from below to $2/10^{33}$, by outward integer recurrence for alternating terms 42 and 43 of $\exp(-z/128)$, $z=1/(a(2-a))<100$, and seven outward interval squarings. The discarded $z\ge100$ range is less than $10^{-40}$. A carry-free radix $2^{256}$ integer square computes all grid convolutions simultaneously. The extra error in each inner trapezoid is at most $4/10^{33}$ since both factors are bounded by one and the quadrature is positive. Write $e_s$ for the sum of these errors.

Flatness implies $p^{(k)}(u)=\int_0^u F(a)F^{(k)}(u-a)\,da$ for all $k$. The two outer integrands have derivative bound $7\cdot18^k(k!)^2$ by Leibniz. Integrate their degree-16 interpolants on successive panels of 16 grid steps. The rational closed Newton–Cotes weights $w_i$ on a unit panel are constructed by integrating the Lagrange basis and checked on all monomials through degree 16. The unperturbed interpolation remainder is at most $7(18\cdot16/L)^{17}(17!)$ after cancelling one factorial in the divided difference. Data rounding costs at most $4e_s\sum|w_i|$ for each of the two outer integrals; the absolute weights matter since not all are positive. Take the outward quotient of these integral enclosures. Rational Machin arctangent intervals for $\pi$ and a 45-place integer square-root bracket finish the calculation. The square, outer sums, Taylor choices, and every inequality are integer or rational; the reported decimals round outwards.

The [uniform susceptibility refinement](pell_uniform_heisenberg_susceptibility.md) identifies the first-order arithmetic boundary term and removes the lower coupling cutoff for the centered second response.
