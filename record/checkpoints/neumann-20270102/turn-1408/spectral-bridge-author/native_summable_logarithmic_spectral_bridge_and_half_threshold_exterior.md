# A summable logarithmic bridge from true long-calendar W6 data to the ordinary cold quantum spectrum

Keep the fixed nonzero physical strength, exact odd tower, original W6 coefficients $B_m(d;r,s)$ and $\mathcal I_N=[L_N/2,2L_N]\cap\mathbb Z$, $L_N=\log_\lambda N$, of 1243d214 and 226ed1d8. The result below strengthens the preceding *fixed*-period trace identification to an entire growing part of the unheated ordinary spectral sequence, with total error tending to zero, not just pointwise control. Write
$$ C_{N,m}(d)=N^2\sum_{r,s\in\mathcal I_N}rs\,B_m(d;r,s),\qquad H=\log(3+2\sqrt2). $$
At $\tau=10^{-80}$, uniformly in the true physical clocks $5N/4\le m\le7N/4$,
$$
 \boxed{\quad\sum_{1\le d\le L_N/10} e^{d/50}
 \left|C_{N,m}(d)-|\operatorname{Tr}U_N^d|^2\right|\ \longrightarrow\ 0.\quad} \tag{1}
$$
This includes arbitrary signed/complex tests of absolute size at most $e^{d/50}$ on this entire prefix. We recover squared ordinary traces, not their common scalar phases. There is no average over $N,\tau$, or twists. We do not assert a uniform inverse-polynomial rate in (1), nor infer the form factor at a Heisenberg period, the canonical law or cold Sine statistics from a logarithmic prefix.

We also remove a genuine larger exterior portion of the **original half-threshold** travelling-front sum 65ef97c7 (2). Let $R=\lfloor bN\rfloor$ be its macroscopic box, $j=2l-m$ its threshold offset, and $a_{N,d}$ its true real-normalized endpoint profile. For every $|j|\le L_N/10$ (with matching parity),
$$
 \sum_{1\le d\le L_N/10}\!
 \left|m^2 \!\!\sum_{\,L_N/8\le r,s\le R}
   (r+s-d-j+1)_+\,a_{N,d}(r)\overline{a_{N,d}(s)}\right|
 = O(N^{-.013}).                                                          \tag{2}
$$
There is **no upper logarithmic cutoff** in (2). It includes $j=0,1$. Shorter and negative overhangs and the other slips remain; (2) is not a value or vanishing theorem for the unrestricted threshold.

## 1. A fixed contour below the square-root entropy boundary

Let $Z_{d,N}$ be the unmarked uncorrected inverse prequantum orbit sum in 226ed1d8 (1), $\eta=10^{-5}$, $a=(H+\eta)/2$. The positive sum of absolute stability half-weights is $\le C e^{a d}$ since $R_d\ge e^{(H-\eta)d}$ and the number of roots is $\le\lambda^d$. Use the actual corrected determinant-cancelled orbit coefficients of TRACE765--766 (sources 04603021 §§D,G and 6995d388 §§1–2), *not* an independent unmarked surrogate. With the pure guiding mark $D_0=I$, their normalized Fourier coordinate in 2ace261a (1) is the true prequantum sum with coefficients $\exp(B_{d,X}/N)/\sqrt{|\det(I-DF_X^d)|}$ divided by $N$. The metaplectic normalization is common and the possible inverse orientation conjugates the whole uncorrected sum. The cyclic integral $|B_{d,X}|\le10^{-62}d$ follows from the actual scalar feedback $|b|\le10^{18}$ on the trapping polydisc and total kick time $d\tau$; no branchwise relative-error assumption for the true spectral trace is made. Therefore the difference between the corrected sum and the corresponding uncorrected sum is bounded by $C d e^{a d}/N$ for $d\le L_N/10$.

For a signed *squared* trace it matters that the uniform remainder in the unnormalized zero coordinate decays faster than $e^{-a d}$ up to its $d/N$ cost. The displayed $2^{-d}$ remainder in 2ace261a (1) alone does not establish this: $e^a/2>1$. We prove its stronger version with $\theta=2/5$:
$$
 \|p_d-u_d\|_{\ell^2((\mathbb Z/N)^2)}
     \le C_C\{(d+1)/N^2+\theta^d/N\},\qquad 1\le d\le C N .               \tag{3}
$$
Here $u_d(k)=N^{-1}\operatorname{Tr}(D_k^*U_N^d)$ and $p_d$ is the **same complete normalized vector** as in that source. A bounded number of small $d$, in particular $d=1$, are harmless for (3).

To verify the admissible contour quantitatively, the actual transverse bare step and its complete vertical factor in 04603021 §D have, uniformly on the fixed zero-radius packet space, power difference from the vacuum at most $10^{12}\lambda^{-d}$ for $d\ge1$; the bounded vacuum times its true guiding unitary power remains. The group-average guiding factors are not perturbed away from unitarity to estimate this. The corresponding nontrivial exterior twists in 2ace261a §§2–3 have bare additional norms $\le\lambda^{-d}$ (the exterior power of the diagonal vertical contraction and the extra stable line). Their total bare power norm is $\le C_0\lambda^{-d}$ with, for example, $C_0=10^{14}$: the transverse bare packet and vertical power estimate there is at most $10^{12}$ in the difference plus its bounded vacuum (bounded by taking the norm limit of powers of the bare transverse operator, whose gap-space bound is $10^6$). The finite exterior norm on the diagonal contraction is at most one before this additional decay; there is no exponentially growing exterior dimension factor in its *operator norm*. For the untwisted complement write the same Neumann series using the bare powers minus their vacuum powers. For the vacuum itself use the unitary resolvent bound $1/(1-|w|)$ and the bounded vacuum projection. The resulting bare resolvents on the **whole annulus** $2/5\le |w|\le1/2$ are bounded by $10^{16}$: $\sum_{d\ge0}\lambda^{-d}|w|^{-d-1}\le(2/5-\lambda^{-1})^{-1}<5$. By the actual one-step radius-gaining estimate in 2ace261a §3 the noncentral kick perturbation of a bare step is bounded by $10^{50}\tau=10^{-30}$ there, uniformly for the small real transverse parameter. A central unitary factor is already in the comparison step, not estimated by $O(\tau)$ independently of $N$. The same Neumann resolvent argument preserves this annulus, so the projections enclosed by the old and new circles are exactly the same.

For completeness none of the other steps in the supertrace changes. The two-endpoint radius gains and transverse Hilbert--Schmidt inclusions in 2ace261a §§3–5 keep their original norms. In the middle factor $E(\zeta)^{d-2}Q(\zeta)$ apply the Cauchy formula and double resolvent identity on $|w|=\theta$: each coefficient through first degree and its uniform $O(\zeta^2)$ remainder now costs $C\theta^{d-2}$. The first variation of the partial trace still vanishes by actual transverse parity and the alternating inner traces at parameter zero still cancel exactly by the same scalar-control identity. Thus the inner partial trace in guiding operator norm is $O(N^{-1}\theta^d)$ at $\zeta=N^{-1/2}$. The unchanged outer rank-$N$ band comparison is $O_C((d+1)N^{-2})$ in that norm. The determinant-cancelled graph supertrace is the same one; normalized Weyl Parseval yields (3). No estimate of Trotter convergence uniform in $d$ is introduced, and no operator norm is inferred from a single trace.

Bounding the one coordinate $k=0$ by the **complete vector norm** and then multiplying by $N$ proves
$$
 \big||Z_{d,N}|-|\operatorname{Tr}U_N^d|\big|
 \le C\big((d+1)e^{ad}/N+\theta^d\big)
 \qquad(1\le d\le L_N/10).                                                 \tag{4}
$$
Hence the error in the two squares is at most $C((d+1)e^{2ad}/N+q^d)$ with $q=\theta e^a$; here the right side of (4) is bounded and $|Z|\le C e^{ad}$. Crucially $e^{1/50}q<.986<1$ (using $\lambda=3+2\sqrt2$, $\sqrt\lambda=1+\sqrt2$). The first term remains summably negligible even after weighting by $e^{d/50}$ up to $L_N/10$. For each bounded $d$ independently, actual odd fixed-period stationary phase and the calibrated action comparison in 226ed1d8 §2 give $||Z|^2-|\operatorname{Tr}U_N^d|^2|\to0$. Truncate the weighted series at a **fixed** $D$, take $N\to\infty$ in this finite part, and then $D\to\infty$ in the uniform geometric tail. This is what handles arbitrarily slowly growing $d$ without pretending there is an $N$-uniform fixed-time stationary-phase constant. Finally the uniform calendar error $O(N^{-.13})$ of 226ed1d8 (6) costs at most $O((1+\log N)e^{L_N/500}N^{-.13})=o(1)$ in the same weighted sum. These estimates prove (1).

## 2. Lowering the physical overhang cutoff and removing its entire upper boundary

In 907d3fe2 §§1–2 the original $|a_{N,d}(r)|\le C N^C e^{-c r_+}$ throughout the full finite macroscopic box, including arbitrary negative dates for the polynomial part. With $r,s\ge L_N/8$ any term with either date above $K\log N$ therefore costs $O_M(N^{-M})$ in the complete sum (2), after choosing a sufficiently large **fixed** $K$ depending on $M$. The hinge is at most polynomial and there are only polynomially many slips and dates; the bound is on the actual individual coefficients, not merely an unconditioned signed sum. No decay for a negative $r$ was used to obtain this true upper truncation.

On the remaining positive interval $I'=[L_N/8,K\log N]\cap\mathbb Z$ repeat 1243d214 §1 at each genuine short root. Even if $K$ is larger than a previously advertised factor 100, its value is *fixed*: bd53b09d is valid for any fixed coefficient range, and the per-root exact chart formula, relative imaginary bound $O((d+t+\log N)/N)$ and hard-face estimate of 11f97d1f §§1–2 use no upper constant on the middle iterate (bounded lifted charts and exponentially *contracting* initial axes). Alternatively cover $[2L_N,K\log N]$ using the trivial per-root $\ll v$ size of the true and calibrated fields from their exact fixed-size hard rectangles; $v\lesssim N^{-.999}$ from $t\ge2L_N$, so even a logarithmic insertion is harmless. Choose $K$ large enough that the omitted high-calendar calibrated tail is arbitrarily small. For $r\ge L_N/8$ the new per-root maximum is $v\le N^{1-.99999/8}$. The near- and far-frequency bounds around $v=N^{1/4}$ give the per-root $\ell^1$ error
$$
 O\big(N^{-.2425}+N^{-.2475}
      +N^{.01-.99999/8}+(1+\log N)N^{-.99999/8}\big)=O(N^{-.11498}).
$$
The discarded calibrated *early* dates $t<L_N/8$ have $v\gtrsim N^{.874}$ at the boundary, so their zeroth and first moments outside this interval cost at most $O((1+\log N)N^{-.874})$ per root by the geometric high-frequency bound. With the same at most $N^{.050001}$ sum of short-root weights,
$$
 P'=N\sum_{I'}G=O(N^{-.06497}),\qquad
 Q'=N\sum_{I'}rG=Z_{d,N}+O((1+\log N)N^{-.06497}).
$$
In particular $|Q'|\le C N^{.050001}$. The true signed hinge is linear on $I'^2$ for the whole stipulated $j$ range. Both actual hard lengths exceed half since $s-d\ge L_N/40$, so bd53b09d applies directly at $k=\lfloor m/2\rfloor$. Its positive remainder has $Q_*=d$, $E=r+s-d$, $B_*=(d+r)+\max(d,s-d)\le r+s+2d$. One may keep the large $K$ harmless by using $\lambda^{-[1-2(1-\beta)](r+s)}$, which is maximal at the two *smallest* dates, and the remaining extra exponent $4(1-\beta)d$. Thus after $N^2$ the error is $O(N^{-.1499}(1+\log N)^2)$ per entry, uniformly; a logarithmic hinge and all remaining sums do not threaten the stated result. Use 65ef97c7 (1) to identify the actual *pair products* of $a_{N,d}$, not one-endpoint phases. As in 226ed1d8 §2 the main total is $b_{m,h}[2\Re(Q'\overline{P'})+(1-d-j)|P'|^2]$. It is $O(N^{-.01496})$ before summing the slips; the logarithmic number of slips and bounded $(m/N)^2$ give (2). The possible signed contributions with one very early or negative overhang are not silently discarded.

## 3. What the calibrated continuum does and does not imply beyond this wedge

There is a useful exact all-threshold identity for the *calibrated* $W$, not a proof of physical exterior control. Put $D(t)=\sum_X A_X(N)D_X(t)/\sqrt{R_d(X)}$ with the true full-axis primitive of 226ed1d8 §1. Then $W(t)=D(t)-D(t+1)$. Two discrete summations by parts give
$$
 \sum_{r,s\in\mathbb Z}(r+s-d-j+1)_+ W(r)\overline{W(s)}
       =\sum_{r+s=d+j}D(r)\overline{D(s)} .                               \tag{5}
$$
The second backward difference of $(k+1)_+$ is $\mathbf 1_{k=0}$, so it is exactly this one anti-diagonal, not an adjacent one. The exponentially localized $D$ gives absolute weighted convergence at each $N,d$, justifying both summations. Uniformly $|D_X(t)|\le C\min(v_{X,t},1/v_{X,t})$. If $d+j$ lies below $2\log N/(H+\eta)$, setting $T_0=\log N/(H+\eta)$ bounds this by $C e^{-(H-\eta)(T_0-t)_+}$ and also provides a geometric upper tail beyond $\log N/(H-\eta)$. Summing the convolution over its two tails and middle interval gives the calibrated bound
$$
 C(1+\log N+|d+j|)\,\exp\{(H+\eta)d-(H-\eta)(2T_0-d-j)\}.
$$
For example fixed $|j|$ and $d\le .99L_N$ yield power decay of this *calibrated* all-date hinge. Outside the physical range justified in (2), (5) alone cannot replace the original true W6/Gibbs overhang field; the issue is not repaired by applying a fixed-period trace formula at growing $d$.
