# The exact strict-mask first response and every omitted physical Pell sign

Claim: **BGS-TRACE-387**.

**10 December 2026.** Original unmodified $U_N$, opposite *unit* physical marks, $\tau=10^{-80}$, the original strict $N<m<2N$ mask, and the same two subtracted backgrounds. Write $\Delta_N=N^{-2}\sum_m f(m/N)(|Y_m|^2/\mu^2-|\operatorname{Tr}U^m|^2)$, with $f=w/W$, $W=\int_1^2w$, and $L_N=\Delta_N'(0)$ as in the [uniform susceptibility proof](pell_uniform_heisenberg_susceptibility.md). Let $N=u_r$ be the original odd Pell dimension. Among odd $3\le r\le45$, the physical full-window contrast $\Delta_N$ is **negative precisely at**
\[
                     3,5,9,13,15,17,21,29,37,41.
\]
It is positive at the other twelve periods. Combining with the previous unchanged positive result at $47,49,\dots,105$ classifies **all 52 periods from 3 to 105: ten negative, forty-two positive**. This is a finite family at fixed coupling; it is not an asymptotic sign theorem or a sign of the central BGS statistic.

For numerically useful magnitudes put $X_N=N^3\Delta_N/(2f(1)\tau)$ and $Z_N=N^3L_N/(2f(1))$. Some outward enclosures are:

| $r$ | physical $X_N$ |
|---:|:---|
|3|$(-1.54579701,-1.54579700)$|
|29|$(-242.66488010,-242.66484726)$|
|37|$(-254.30566338,-254.30566333)$|
|41|$(-581.61644452,-581.61644450)$|
|43|$(348.26166833,348.26166835)$|
|45|$(382.24894666,382.24894667)$|

In particular $Z_{u_{45}}\in(76.99421805,76.99421806)$; the positive quadratic correction is **not discarded** or confused with that first derivative.

## 1. Independent Gauss completion with the native sign

Use raw modular Weyl operators $W(k,l)\psi(x)=e_N(k(x+h_Nl))\psi(x+l)$, $h_N=2^{-1}\pmod N$ and $e_q(t)=e^{2\pi it/q}$. Write $\omega((k,l),(p,s))=lp-ks$; multiplication introduces the phase $e_N(h_N\omega)$. The exact bare conjugation is $M W(v) M^{-1}=W(Cv)$, $C=((3,2),(4,3))$. Taking the trace of the **linear map** $X\mapsto W(n)M^m X M^{-m}$ in the orthogonal Weyl basis, not of its modulus square, gives the complex identity
\[
 \overline{\operatorname{Tr}M^m}\operatorname{Tr}(W(n)M^m)
       =\sum_{(I-C^m)v=n} e_N(h_N\omega(n,v)).
                                                                    \tag{1}
\]
Indeed $C^m v=v-n$ on that trace diagonal. This avoids any choice of the phase of a Weil lift.

Put $j=m\bmod r$, $d=\gcd(j,r)$, $u=u_d$, $Q=N/u$. The [Pell kernel factorization](pell_uniform_heisenberg_susceptibility.md) identifies the kernel as $Q(\mathbb Z/N)^2$ and the image as $u(\mathbb Z/N)^2$. When $j\ne0$, write $\lambda^j=A_j+B_j\sqrt2$, $\lambda=3+2\sqrt2$, $a=(1-A_j)/u$ and $b=-B_j/u$. The integers $a,b$ exist since $I-C^j$ has all entries divisible by $u$. Its divided matrix $((a,b),(2b,a))$ is invertible modulo $Q$: otherwise the original kernel would have size greater than $u^2$. If $u$ fails to divide either coordinate of $n$, (1) is zero. Otherwise write $n=u(v_1,v_2)$, take
\[
       c_{j,d}=-b[2(a^2-2b^2)]^{-1}\pmod Q .
\]
Then (1) is **exactly** $u^2 e_Q(c_{j,d}(v_2^2-2v_1^2))$: applying the adjugate to $(v_1,v_2)$ in $\omega$ leaves $-b(v_2^2-2v_1^2)/(a^2-2b^2)$, and all $u^2$ lifts have identical phase. If $Q=1$ the character is trivial. At $j=0$ the product in (1) is real for every surviving mode, so it contributes zero to the signed derivative.

Let $g_n$ be the **original raw** Fourier coefficients, before any finite aliasing. For the exact centered displacement $d_l$ of that time, define
\[
 h_{n,m}=N^2\sum_{l=0}^{m-1}[1-\cos(2\pi n\cdot d_l/N)] .
\]
By the [true linear response identity](pell_uniform_heisenberg_susceptibility.md), writing $G_{m}^{[m]}=0$ at $r\mid m$, we have at all other $m$
\[
 G_{m}^{[m]}=u^2\sum_{n=u(v_1,v_2)}
   \Re(g_n)\,h_{n,m}
    \sin[2\pi c_{j,d}(v_2^2-2v_1^2)/Q],\qquad
 Z_N=\sum_{N<m<2N}\frac{f(m/N)}{f(1)}G_m^{[m]}.                   \tag{2}
\]
The two opposite native modes have the same quadratic character and opposite imaginary coefficients, explaining $\Re(g_n)$. Formula (2) is exact for **every** odd period and retains the frequency in the translation factor before taking it modulo $N$. It handles raw aliases even when $N=7$ and the $\pm7$ rows collapse; a coefficient may not be folded *before* translating it. At a scalar return an aliased constant still has real correlation and contributes no first derivative. For $d\ge5$ odd all modes vanish; at $d=3$ only the $\pm(7,0)$ modes can survive.

## 2. A cyclic primitive depending on $N\bmod r$, not a box count

In (2) let $G_j$ denote the **periodic** coefficient obtained by using the two infinite pure geometric displacement arms $w$ in $h_{n,N}^{\infty}=N^2\sum_w(1-\cos(2\pi n\cdot w/N))$ in place of the time-$m$ arms. It is an odd $r$-periodic function. For $m\ge N\ge41$ the replacement error is at most $10000u_d^2\lambda^{-\lfloor m/2\rfloor}$; this follows from $\|H(w)-H(w')\|_{\mathcal W}\le1025(\|w\|+\|w'\|)\|w-w'\|$, the geometric split of the exact displacement, and its $O(\lambda^{-\lfloor m/2\rfloor})$ total displacement discrepancy. Norms on $w$ are sup norms. The same calculation works at $m\ge41$ with no quantum ergodicity input. We do not make this replacement at $N=7$.

Set $s=N\bmod r$, $\delta_{j,s}=((j-s-1)\bmod r+1)/r\in(0,1]$. The value 1 (not zero) when $j=s$ keeps the strict lower endpoint. For any odd $r$-periodic $G$ define
\[
   T_r(s;G)=\sum_{j=0}^{r-1}(1/2-\delta_{j,s})G_j .
\]
It satisfies $T_r(s+1;G)-T_r(s;G)=-G_{s+1}$ and $T_r(0;G)=\sum_{1\le j<r/2}(1-2j/r)G_j$. This nontrivial signed discrete antiderivative, rather than a count of the surviving divisors, is the leading strict-mask response.

To see this quantitatively, let $p(u)=\int_0^u F(a)F(u-a)\,da$ for $F(a)=\exp[-1/(a(2-a))]$, $F(0)=0$; then $f(t)=p(2-t)^2/\int_0^1p(u)^2du$. The extension by zero at $t\ge2$ is flat. Since $p'=F*F'\ge0$ and $p''=F'*F'\ge0$, $f$ is decreasing convex on $[1,2]$, and $\int_1^2|f''|=|f'(1)|$. On $a\in[1/4,3/4]$ both factors in $p(1)$ are at least $\exp(-16/7)$; hence $p(1)\ge e^{-32/7}/2>1/200$. Also $p'(1)\le F(1)^2=e^{-2}<1/7$. Thus $|f'(1)|/f(1)=2p'(1)/p(1)<400/7$. The shifted Euler--Maclaurin formula (first Bernoulli endpoint term, then order-two remainder) on the mesh $h=r/N$ yields, for each residue,
\[
 \left|\sum_{\substack{N<m<2N\\m\equiv j\bmod r}}f(m/N)
      - N/r -(1/2-\delta_{j,s}) f(1)\right|
 \le \frac h{12} (|f'(1)|+\int_1^2|f''|)<10 h f(1).
\]
Here $|B_2|\le1/6$; the second endpoint term and integral remainder each have multiplier at most $h/12$. The common term $N/r$ cancels against the *exact* odd periodic $G$ before bounding any approximation error.

For mass bounds the replay uses $G^0_j$ from replacing $h_{n,N}^{\infty}$ by $2\pi^2\sqrt2(6k^2+3l^2-8kl)/32$ for $n=(k,l)$, the sum of the two squared directional projections. The error at each surviving residue is at most $1320000u_d^2/N^2$ by the quartic cosine remainder, $|n|_1\le10$, $\sum|\Re g_n|<2$ and $\sum_w\|w\|_\infty^4<1$. Including arithmetic rounding below, define $E_j=u_d^2(1320000/N^2+10^{-15})$ on the contributing residues, zero otherwise. For $N\ge u_9$ we use the explicit absolute error about the computed primitive $T_r(s;G^0)$
\[
 \frac12\sum_j E_j+\frac{10r}{N}\sum_j(|G^0_j|+E_j)
       +490000\,N\,5^{-\min(\lfloor N/2\rfloor,120)}.               \tag{3}
\]
The last term also uses $f(1)\ge1$ and total discrete mask mass at most $N$. No error of order $N\sum E_j$ has been substituted for the actual cancellation.

## 3. Restoring the physical statistic and auditing small dimensions

For $3\le r<23$ odd a very conservative bound sufficient here is
\[
                         |X_N-Z_N|\le 3000000 N^5|\tau|.
\]
For completeness, differentiate the interaction word twice in translation in the Weyl coefficient norm, as in the [exact linear extraction](pell_uniform_heisenberg_susceptibility.md). The residual after its exact finite Hessian costs at most $e^{2m|N\tau|}(576+1025m)\tau^2$ in coefficient norm, without a restriction on aliasing. For *all* clocks, replace the individual bare Weyl trace bound by $N$. Writing $p=\operatorname{Tr}U^m$, $q=\operatorname{Tr}M^m$, $z=-i(\tau/N)\operatorname{Tr}(h_mM^m)$ and $\delta=\eta_mY_m/\mu-p$, use $|p|\le N$, $|p-q|\le42mN^2|\tau|$, $|z|\le513|\tau|$, $|\delta-z|\le50000m\tau^2 N$. Indeed $\|h_m\|_{\mathcal W}\le2050(\sum\|d_l\|)^2/2\le513$ and $1-\mu<106\tau^2$. The terms $2|p||\delta-z|+2|p-q||z|+|\delta|^2$ cost at most $3000000m\tau^2N^2$ given literal $m\tau^2<10^{-8}$. Sum with mask mass at most $N$, $m<2N$ and the displayed scaling. This bound includes both resonant clocks (where the derivative is zero) and off-resonant clocks. No operator exponential is inferred to equal its first derivative at fixed $\tau$.

For $23\le r\le45$, keep the resonant quadratic contribution separately, rather than applying a crude all-clock Taylor bound. After subtracting the now evaluated $\tau L_N$, the [resonant estimate and quadrature for the same strict mask](pell_signed_full_band_edge_response.md) put its scaled coefficient within
\[
 2(1+40r/N)\left\{2\mu^{-1}[P+(105+P)t_*]+210(\mu^{-1}-1)
       +\mu^{-2}(2N\tau^2/r)(105+P)^2\right\}+31500r/N
\]
of $\Gamma=2KI_w$. Here $P$ and $t_*$ are precisely the explicit sup bounds (3) and (4) there. All other clocks after exact linear extraction cost at most $7000000r^2 S_r/N^2$ in this coefficient, $S_r=\sum_{d\mid r,d<r}u_d^2/d$. Multiply the resulting enclosure for the coefficient by $N^5\tau/(2r^2f(1))$ to add it to $Z_N$. In particular the r=45 enclosure includes its sizeable positive quadratic term. All the above physical error comparisons use exact rational bounds for the literal $\tau$.

The [replay](../../computations/verification/replay_pell_signed_boundary.py) computes every modular inverse, the original raw coefficient and each sign with rational outward error. It uses no numerical eigensolver or unrounded sine. For sine/cosine, reduce a turn into $[-1/2,1/2]$, use a rational Machin bracket and Taylor through degree at least 48, and round each center with error $<10^{-19}$. For $r=3$ it uses the time-specific projected displacement
\[
        n\cdot d_l=\frac{(k/2-l_0\sqrt2/4)\beta^l
                    -(k/2+l_0\sqrt2/4)\beta^{m-l}}{1-\beta^m},
        \quad n=(k,l_0),\quad\beta=3-2\sqrt2 .
\]
The successive rational powers have error $<4\cdot10^{-26}$ by contraction. For $r=5,7$ it retains 21 time steps at each pure end with a summed geometric cosine-tail bound. In all three small cases it computes **every strict mask sample** by the flat-endpoint trapezoid convolution on a grid divisible by $N$, of size at least 4096; every required $u=2-m/N$ lands exactly on it. The order-16 Euler--Maclaurin error is $12(3/L)^{16}(16!)^2$ plus the outward bump rounding $4/10^{20}$, by the already proved [Gevrey quadrature bounds](pell_signed_full_band_edge_response.md). Thus even the $N=7$ calculation uses the physical finite fibre and the actual unrounded coupling, not a bare large-$N$ surrogate. An independent $L=32768$ integer convolution and order-16 outer polynomial quadrature give $7.7961601713595<f(1)<7.7961601713606$. The full physical matrix is not constructed at the large Pell dimensions.

The [boundary jet companion](pell_boundary_jets_and_parity.md) controls the zero-coupling derivative to all algebraic orders and records a certified failure of a mod-four sign rule for the strict derivative.
