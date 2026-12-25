# Actual logarithmic invariant distribution and sharp low-band Weyl coboundary barrier

**Registry:** BGS-TRACE-1333.

## A classical invariant distribution and the low-band coboundary obstruction

For the physical detector used above the obstruction to logarithmic-time averaging is not specific to scalar clock polynomials. It persists even when the corrective observable is allowed to be an arbitrary element of the whole ordinary low Weyl band.

::: theorem
[]{#thm:native-low-band-coboundary-barrier label="thm:native-low-band-coboundary-barrier"} Let $A_N=W_{(1,-2)}$ and let $\mathscr L_{N,\beta}$ be the span of the ordinary centered Weyl operators of labels $|v|_\infty\le N^\beta$. For a sufficiently small fixed $\beta_0>0$ and every fixed $0<\beta\le\beta_0$, $$\frac{c_\beta}{\sqrt{\log N}}\le
 \inf_{B_N\in\mathscr L_{N,\beta}}
            \|A_N-(I-Q)B_N\|_{2,N}
 \le\frac{C_\beta}{\sqrt{\log N}} .$$ In particular no coefficient or norm bound on $B_N$ is imposed. The underlying classical obstruction is a nonzero invariant distribution $D_a$, for the physical character $a(x)=e^{2\pi i(1,-2)\cdot x}$, satisfying $$D_a((I-K)b)=0,\qquad D_a(a)>0,\qquad
 \|P_{\le R}D_a\|_2\asymp\sqrt{\log(2+R)}
 \quad (R\to\infty).$$ Here $K$ is the true classical Koopman unitary, $P_{\le R}$ the ordinary Fourier projection, and the norm of the projected distribution is the norm of its finite coefficient vector. The distribution belongs to $H^{-s}$ for every $s>0$, but not to $L^2$.
:::

::: proof
*Proof.* *The classical invariant distribution.* With the inner product linear in the test function, define $$D_a(b)=\sum_{t\in\mathbb Z}
                     \langle K^t a,b\rangle_{L^2},
                    \qquad b\in C^\infty(\mathbb T^2).$$ This series converges absolutely by the actual exponential Hölder mixing bound $C e^{-c|t|}\|b\|_{C^\eta}$ for the fixed mean-zero character $a$. Unitarity gives $D_a((I-K)b)=0$ by exact index translation. The value $D_a(a)$ is the actual classical spectral density of this character at angle zero, which is at least $1/3$ by the zero-free Schur estimate used in Theorem [\[thm:native-optimal-soft-short-clock-filter\]](#thm:native-optimal-soft-short-clock-filter){reference-type="ref" reference="thm:native-optimal-soft-short-clock-filter"}.

For any projected Fourier band the individual projected norms satisfy $\|P_{\le R}K^ta\|_2\le
 C(1+R)^{C_1}e^{-c_1|t|}$, by mixing with each of the $O(R^2)$ retained characters. Choose $J_R=\lceil C_2\log(2+R)\rceil$ sufficiently large that the tail of these bounds over $|t|>J_R$ is uniformly bounded. Absolute summability of the fixed character autocorrelations gives $$\left\|\sum_{|t|\le J_R}K^ta\right\|_2^2
 \le (2J_R+1)\sum_{t\in\mathbb Z}
                                    |\langle a,K^ta\rangle|.$$ Projection cannot increase this norm. Hence $\|P_{\le R}D_a\|_2\le C\sqrt{\log(2+R)}$. Dyadic shells then give $D_a\in H^{-s}$ for every $s>0$, since $\sum_j(1+j)2^{-2sj}<\infty$.

For the reverse energy bound set $b_J=\sum_{|t|\le J}K^ta$. Exact invariance gives $D_a(b_J)=(2J+1)D_a(a)$ and the same correlation estimate gives $\|b_J\|_2\le C\sqrt{2J+1}$. For every fixed $p>s>0$, the compact smooth dynamics has the derivative estimate $\|b_J\|_{H^p}\le C_p(2J+1)e^{C_pJ}$. Take $J=\lfloor c\log R\rfloor$, with $c>0$ sufficiently small for this chosen derivative order. Then $\|(I-P_{\le R})b_J\|_{H^s}
 \le C_p R^{s-p}(2J+1)e^{C_pJ}=o(1)$. The high-frequency pairing with $D_a$ is $o(1)$; the exact full pairing is at least $(2J+1)/3$. Finite Fourier duality thus gives $\|P_{\le R}D_a\|_2\ge c'\sqrt{\log R}$. This proves the asserted sharp energy and non-$L^2$ property.

*Classical low-frequency residual.* Write $R=N^\beta$, $R'=N^{\beta'}$, where $\beta<\beta'<1/2$ are fixed. For any trigonometric polynomial $b$ in the smaller band with $\|b\|_2\le C\log N$, set $r=a-(I-K)b$. By the fixed-time chain rule, $\|Kb\|_{H^p}\le C_p R^p\log N$. For each fixed $s>0$ choose $p$ so large that $$\|(I-P_{\le R'})r\|_{H^s}
            \le C_p(R')^{s-p}R^p\log N=o(1).$$ The distribution pairs with this tail by $o(1)$. Invariance gives $D_a(r)=D_a(a)\ge 1/3$, and the projected distribution norm bound gives $\|P_{\le R'}r\|_2\ge c/\sqrt{\log N}$.

*Automatic quantum coefficient control.* Remove the scalar of $B_N$, which does not affect its coboundary. Let $P_R$ denote the exact nonzero ordinary Weyl projection, and $D_R=P_R Q P_R$ on its range. The true dyadic-weight broad power bound remains valid after this smaller orthogonal label cutoff: $$\|D_R^j\|\le
        \min\{1,C(1+R)^8\,7^{-j}\}.$$ Indeed the smaller band eventually lies inside the actual broad aperture, all no-wrap hypotheses persist, and the admitted-block and disallowed row/column estimates are preserved by compression. Thus $\|(I-D_R)^{-1}\|\le C(1+\log(2+R))$, by summation of the powers. If a candidate residual has norm at most one, its projected identity is $$(I-D_R)B_N=A_N-P_R\{A_N-(I-Q)B_N\}.$$ It follows that $\|B_N\|_{2,N}\le C\log N$ automatically. Candidates with larger residual already satisfy the claimed lower bound.

Identify $B_N$ with its ordinary Fourier symbol $b$; their norms agree exactly in the retained band. The actual finite one-step Weyl Egorov estimate with a fixed finite derivative order gives $$\|Q B_N-\operatorname{Op}_N(Kb)\|_{2,N}
                    \le C N^{-1} R^{C_3}\log N .$$ Choose $\beta_0>0$ with $C_3\beta_0<1/2$. Hence the quantum residual is the ordinary quantization of $r$ up to an inverse power. The Fourier terms of $r$ in the larger band $R'$ quantize isometrically, with no aliasing. The absolute sum of the remaining Fourier coefficients is at most $C_p (R')^{1-p}R^p\log N$ by Cauchy--Schwarz in dimension two and the preceding smoothness envelope. This is an inverse power for sufficiently large fixed $p$. Each remaining harmonic quantizes to a unitary even if aliased. Consequently the actual residual norm is at least $\|P_{\le R'}r\|_2-o(N^{-c})$ for some $c>0$. This proves the lower bound for every candidate.

For the matching upper bound take $J=\lfloor c_\beta\log N\rfloor$ and the classical finite solution $$b=\sum_{t=0}^{J-2}\left(1-\frac{t+1}{J}\right)K^t a,
 \qquad
 a-(I-K)b=\frac1J\sum_{t=0}^{J-1}K^ta .$$ The residual has classical norm $O(J^{-1/2})$. For every fixed derivative order its Sobolev envelope is $C_p J e^{C_p J}$. Thus its truncation to the band $R=N^\beta$ has inverse-power $L^2$ and absolute Fourier tails, for a sufficiently small positive $c_\beta$ and a suitable fixed $p$. The classical residual of the truncated correction differs by an inverse power, by the unitary $K$. Its ordinary quantization has the same residual norm up to an inverse power by the one-step Egorov and high-tail comparison just proved. This completes the matching bound. ◻
:::

The exact stationary projection annihilates every quantum coboundary $(I-Q)B_N$. Since $\gamma_{N,(1,-2)}$ stays bounded below, any upper bound for the stationary excess based on the sum of squared residuals of such low-band corrections is necessarily at least of order $N/\log N$, even if the corrections are optimized in the entire indicated physical band. Over the unrestricted matrix Hilbert space the infimum of the same residual is exactly the stationary projection norm and may be much smaller. Neither the sharp logarithmic filter cost nor the coboundary obstruction is a lower bound on the true stationary excess or the unmarked canonical statistic. They identify a need for genuine high-band or longer-time control rather than further optimization of local correspondence.

#### Sharp stationary absorption at the aperture area.

Let $p_\Omega$ be the ordinary physical area of the fixed broad hard aperture $\Omega$, and let $\Pi$ denote the full $N$-dimensional exact stationary projection of $Q$. If $\mu_j$ are the eigenvalues of $\Pi P_G^{(1)}\Pi$ on its range, then $$\frac1N\sum_{j=1}^N|\mu_j-p_\Omega|
       \le C_\tau
         \left(\frac{\log\log N}{\log N}\right)^{1/6}
       \longrightarrow0 .$$ Indeed sandwich the exact centered ordinary Weyl projection by smooth ordinary multiplier symbols $c_-\le {\bf1}_\Omega\le c_+$ with boundary thickness $r$, values in $[0,1]$, and means $p_\pm$. They can be taken as convolutions of the eroded and enlarged apertures with a nonnegative smooth mollifier of radius $r$ and twice that buffer. Thus $p_+-p_-=O_\tau(r)$, their means enclose $p_\Omega$, and $\|c_\pm\|_{H^k}\le C_k r^{-k}$. Their stationary compressions have the exact symbols $$\Pi C_\pm\Pi=p_\pm I_N+
       \sum_{v\ne0}\widehat c_\pm(v)
                        (|W_{v,ij}^{\rm ord}|^2)_{ij}.$$ The previously established actual spectral-row bound $$N^{-1}\sum_{ij}|W_{v,ij}^{\rm ord}|^4
 \le C(1+\log(1+|v|))\frac{\log\log N}{\log N}
                         +Ce^{-c\log N/\log\log N}$$ holds in the small polynomial ordinary label corridor. Weighted Fourier Cauchy--Schwarz gives $\sum_v|\widehat c_\pm(v)|\sqrt{1+\log(1+|v|)}
 \le C\|c_\pm\|_{H^2}\le Cr^{-2}$. Outside the corridor, the elementary bistochastic entrywise-square matrix has normalized Hilbert--Schmidt norm at most one, and summation of the smooth Fourier tails of any sufficiently high fixed order gives an inverse-power error, even with the finite aliases. It follows that the normalized trace-norm deviation of each smooth compression from its mean scalar is at most $Cr^{-2}\sqrt{\log\log N/\log N}+O(N^{-\eta})
 +Cr^{-2}e^{-c\log N/\log\log N}$, using the normalized Hilbert--Schmidt bound. Minmax sandwiches the ordered hard eigenvalues between the corresponding ordered smooth eigenvalues. Their mean absolute deviation from $p_\Omega$ is therefore bounded by the sum of these two deviations and $O_\tau(r)$. Choose $r=(\log\log N/\log N)^{1/6}$. The invariant scalar line contributes only one eigenvalue, equal to one; it can be removed without changing this limiting empirical law. By the exact stationary absorption identification for the weak exterior mark, the same law holds for the first-order inward radial velocities of the stationary branches, or equivalently the compression of $K_{\rm abs}$ to $\ker H_{\rm eff}$. It establishes a density-one stationary radial absorption law at the geometric area, not the much smaller absolute stationary-excess estimate required for the unmarked canonical bias.
