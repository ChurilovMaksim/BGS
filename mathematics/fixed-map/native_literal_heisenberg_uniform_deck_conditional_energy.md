# Heisenberg-time energy on every individual native deck fibre

**Registry:** BGS-TRACE-1613.


**Theorem, fixed literal coupling.** Let $N=41^n\to\infty$, $t=\tau=10^{-80}$, $\beta=N\tau$. Use the actual compatible one-body return $B_m(x)W_{Jh}$ from TRACE-522, in the integer Weyl conventions below. For **every** $h\in(\mathbb Z/N)^2$ set
$$
 E_{N,m}(h)=\frac1{|\det(R^m-I)|}\sum_{(R^m-I)x=h/N}|\operatorname{Tr}(B_m(x)W_{Jh})|^2 .
$$
For each $B,D>0$, uniformly when $C_D(\log N)^4(1+\log\log N)^3\le m\le N^B$,
$$ \boxed{\qquad E_{N,m}(h)=1+O_{B,D}(N^{-D})\qquad(\text{all }h).\qquad} \tag{1}$$
In particular this holds on every fixed positive Heisenberg band. It controls the **unaveraged deck index** at growing native quantum strength. Previously the full compatible average $N^{-2}\sum_h E_{N,m}(h)$ was known to be one with exponential clock precision. The new assertion is nontrivial precisely at large bare resonances, where for zero coupling the individual energies instead range from zero to $N^2$. No pointwise estimate at a particular twist $x$ or upper fourth-moment Haar law follows. Constants and onset in (1) can depend severely on the small fixed coupling: finite literal anomalies through $n=33$ are compatible with the asymptotic result.

A stronger operator statement drives (1): an actual one-copy adjoint trajectory, observed through hard ordinary Weyl apertures centered at the moving **nonzero** orbit $T^j z\bmod N$, loses at least a constant squared norm in every block of $O((\log N)^3(1+\log\log N)^3)$ dates, uniformly in its start, the nonzero congruence point, and the snapshot vector (no trace-zero assumption). The corresponding zero-centered estimate on traceless vectors is the existing TRACE-1317. The translated result does not assume the higher-copy joint gap.

## 1. Physical inputs and every translated block

Put $T=\left(\begin{smallmatrix}3&2\\4&3\end{smallmatrix}\right)$, $R=T^t$, $J(d_1,d_2)=(-d_2,d_1)$, $L=JTJ^{-1}$ and $\lambda=3+2\sqrt2$. Let $Q=\operatorname{Ad} U_N$ be the true pinned one-copy adjoint, using HS norm normalized so $\|I\|_2=1$. The ordinary Weyl total of $W_d$ is $d$, and its physical displacement coordinate is $Jd/N$ (from $W_lW_dW_l^*=e(l\cdot Jd/N)W_d$). For $a=2048\tau N$ and $G=\{k\in\mathbb Z^2:|k_1\pm k_2/\sqrt2|\le a\}$, let $P_z$ retain all residues $d\in z+G\pmod N$. Here $P_0$ includes the full small broad Green aperture, not just the scalar. For a starting $z$ let $z_t=T^t z\bmod N$, $y_t=Jz_t/N$ in the physical torus: $y_{t+j}=L^j y_t$. We write $\mathcal T_m(z)=P_{z_m}Q P_{z_{m-1}}\cdots P_{z_1}Q P_z$. All projections are ordinary Weyl coordinate subspaces at zero physical twist; no independent kicks or external randomization are present.

The following native inputs are used at their pinned versions:
* [TRACE-1317, nonlinear cutoff, exact winding covariance, small residuals at the center of a true hard-survival trajectory, and time-Fourier proof](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/native_complete_one_copy_broad_green_mixing_and_canonical_second_trace_renewal.md). It specifies the genuine holonomy anchors $R_l=\operatorname{Ad} W_l(0)$; these are **not** bare Weyl translations. A fixed $R_l$ approximates in full op norm the positive coherent quantization $\mathcal A_N(e(l\cdot u_h))$, $u_h(x_1,x_2)=h(x_1)-h(x_2)$, where $h F=Lh$ is the physical-to-linear structural coordinate. Its direct and covariantly transported mild growing Fourier versions through $O(\log\log N)$ are stated in that proof. Use $e(u)=e^{2\pi i u}$.
* [TRACE-1551, native one-copy gap, §1 input (1)](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/native_sharp_one_copy_joint_holonomy_gap_and_bridge_coercivity.md): on every traceless matrix, every unit phase $\zeta$, the sum of its $(Q-\zeta I)$ defect and its $(R_l-I)$ defects at $l=(7,0),(0,1)$ dominates $c(\log N)^{-1}$ times its HS norm.
* [TRACE-1426, start of the actual coherent track theorem](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/native_logarithmic_coherent_translation_track_exclusion_and_displacement_entropy.md) records the verified **nonzero Fourier coefficients at both integral basis frequencies** of $\nu=h_*\mathrm{area}$ (that paper writes the inverse convention for $h$). These nonzero constants may be extremely small, but do not depend on $N$. The full track large-deviation theorem is not needed here.
* [TRACE-522, exact native Weyl cover, cutoff and compatible trace formula](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/physical_native_bloch_higher_moment_floor.md) is used in §5 to identify each physical deck energy, not to assume sectorwise mixing.

In particular for $l=e_1,e_2$,
$$
 |\operatorname{tr}_N W_l(0)|^2
  =N^{-2}\operatorname{Tr}_{HS} R_l
  =N^{-4}\sum_{x_1,x_2\text{ on the coherent grid}} e(l\cdot(h(x_1)-h(x_2)))+o(1)
  \longrightarrow |\widehat\nu(l)|^2>0 . \tag{2}
$$
This uses only the fixed-winding op approximation; its normalized trace error is no larger than its op error. The two reflected grids have the ordinary uniform marginal and converge by continuity to area. The resulting lower bound $|\operatorname{tr}_N W_l(0)|\ge b_*>0$ holds eventually on both basis frequencies, regardless of scalar gauge. Neither input anchor of TRACE-1551 is required to have such a trace: the energy test below includes their union with $e_1,e_2$.

## 2. Moving cutoffs give genuine *phased* unitary constraints

Set $J_0=\lceil C_0\log\log N\rceil$, $C_0$ sufficiently large. The proof of TRACE-1317, translated as follows, gives for every normalized incoming $F_0\in\operatorname{ran}P_z$ and the raw trajectory $F_{t+1}=P_{z_{t+1}}QF_t$, $0\le t<m$,
$$
 \sum_{t=J_0}^{m-J_0}\sum_{l\in\mathcal L}
       \|(R_l-e(l\cdot y_t)I)F_t\|_2^2
 \le C\{m\lambda^{-2J_0}+mJ_0N^{-\gamma}+(1+J_0)^3\},\qquad
 \mathcal L=\{(7,0),(0,1),(1,0)\}. \tag{3}
$$
Constants are uniform in all centers. We give the translation argument, as applying a stationary-gap theorem to $e(l\cdot y_t)$ directly would not be correct.

Choose the smooth real $b$ of TRACE-1317, zero on a fixed enlarged ball about zero and one outside a further small radius $r_4$. For each center $y$ use the same cutoff translated in its argument: form the symmetrized genuine holonomy Fourier sum $B(y)$ using $\widehat b(l)e(-l\cdot y)R_l$ up to the source cutoff. Its operator comparison is $\|B(y)-\mathcal A_N(b(u_h-y))\|\le C N^{-\gamma}$. Uniformly for $y=Jz/N$, it annihilates the corresponding hard aperture up to this same precision: choose the translated ordinary smooth multiplier $c(u-y)$ equal to one on the translated hard set. The uniform near-identity structural displacement gives the same positive separation margin between its support and that of $b(u_h-y)$ for every $y$. All Fourier-moment, Hölder mollification and Weyl product estimates in TRACE-1317 use absolute norms unchanged by the inserted unit phases; the seminorms of these families are uniform under translation in the value. Thus $\|B(y)P_z\|\le CN^{-\gamma}$.

At any reference time $t$ and $|j|\le J_0$ use the transported cutoff $B_{t,j}=Q^{-j}B(y_{t+j})Q^j$. The genuine winding covariance transforms each index by the dual of $L^j$. The old phase evaluates at $y_{t+j}=L^j y_t$, so the resulting symbol is exactly $b(L^j(u_h-y_t))$. The extra frequency factor $\lambda^{J_0}$ is polylogarithmic, hence remains in the source's op-norm corridor; the positive square also obeys $\|B_{t,j}^2-\mathcal A_N(b(L^j(u_h-y_t))^2)\|\le CN^{-\gamma'}$ by its mollification and product argument. If the lifts of $L^j(u_h-y_t)$ stay within $r_4$ for $|j|\le J_0$, the small successive lifts track without integer jumps; the future and past endpoints bound $\|u_h-y_t\|\le C\lambda^{-J_0}$. Otherwise the total Husimi mass of the bad set on any $Y$ is bounded above by the sum of the $\|B_{t,j}Y\|^2$ plus $CJ_0 N^{-\gamma'}\|Y\|^2$. Positive coherent quantization and $R_l\approx\mathcal A_N(e(l\cdot u_h))$ therefore give
$$ \sum_{l\in\mathcal L}\|(R_l-e(l\cdot y_t)I)Y\|_2^2
     \le C(\lambda^{-2J_0}+J_0N^{-\gamma''})\|Y\|_2^2+C\sum_{|j|\le J_0}\|B_{t,j}Y\|_2^2. $$
The finite collection includes any fixed $l$; the argument does not require $Y$ traceless.

The actual losses $QF_t-F_{t+1}=e_t$ satisfy $\sum_{t<m}\|e_t\|_2^2\le1$. For each central time,
$\|Q^jF_t-F_{t+j}\|_2^2\le |j|\sum_{s\text{ between}}\|e_s\|_2^2$ also in negative time. Since $B(y_{t+j})F_{t+j}=O(N^{-\gamma})$, on summing over $t$ each fixed lag costs $C(mN^{-2\gamma}+j^2)$. Summing all lags gives (3).

## 3. Remove the time-dependent phases by the HS matrix absolute value, not by an illicit scalar retiming

Assume a unit input survived to $m$ with $\|F_m\|_2>1/2$, so all preceding norms lie in $[1/2,1]$. Write $A_t=|F_t|=(F_t^*F_t)^{1/2}$ and $Y_t=A_t-\operatorname{tr}_N(A_t)I$, with $c_t=\operatorname{tr}_N(A_t)\ge0$. For any square complex matrices,
$$ \||A|-|B|\|_2\le\sqrt2\,\|A-B\|_2. \tag{4}$$
Indeed the selfadjoint dilation with off-diagonal blocks $A,A^*$ has absolute value $\mathrm{diag}(|A^*|,|A|)$. For selfadjoint $H,K$, $\||H|-|K|\|_{HS}\le\|H-K\|_{HS}$ follows by expanding in their two orthonormal eigenbases and using $||a|-|b||\le|a-b|$. Applying this to the two dilations proves (4). The absolute value is covariant under unitary conjugation and invariant under scalar phases. Consequently the traceless $Y_t$ inherit the **unphased** anchor defects at $(7,0),(0,1)$ bounded by $\sqrt2$ times the corresponding phased defects of $F_t$. Also $\|QY_t-Y_{t+1}\|_2\le\sqrt2\|e_t\|_2$, since scalar projection is contractive.

Choose a fixed smooth real $f$ supported in $(1/4,3/4)$, identically one on $[1/3,2/3]$, and put $f_t=f(t/m)$. Apply the phase-uniform stationary one-copy joint gap to the traceless $\sum_t f_t\zeta^{-t}Y_t$ and integrate in $\zeta$. Parseval, (3), the adjacent difference bound $|f_t-f_{t-1}|\le C/m$, and the squared transport loss give
$$
 \sum_{m/3\le t\le2m/3}\|Y_t\|_2^2
 \le C(\log N)^2\{1+m\lambda^{-2J_0}+mJ_0N^{-\gamma}+(1+J_0)^3\}. \tag{5}
$$
The endpoint tapers vanish outside the central region for $m>8J_0$. To see that the free time term is O(1), reindex the second part of $(Q-\zeta)\sum f_t\zeta^{-t}Y_t$: its integrated square is at most twice the sum of $f_t^2\|QY_t-Y_{t+1}\|^2$ plus twice the sum of $|f_t-f_{t-1}|^2\|Y_t\|^2$. This uses the genuine unitary $Q$, with no inverse compression or norm contraction assumed for $Y_t$. Crucially (5) controls individual-date deviations in mean square, not merely the absolute value of a time-averaged density.

At any central date choose a unitary polar extension $V_t$ with $F_t=V_t A_t$ (square finite matrices admit a unitary on the polar kernel complements). Then $\|F_t-c_tV_t\|_2=\|Y_t\|_2$ and $\|F_t\|_2^2=c_t^2+\|Y_t\|_2^2$. For any one of the true normalized unitary $W_l(0)$ and $\alpha=e(l\cdot y_t)$ the trace test is
$$ |1-\alpha|\,|\operatorname{tr}_N W_l(0)|\ \le\
                     \|W_l(0)V_t W_l(0)^*-\alpha V_t\|_2 . \tag{6}$$
Multiply on the right by $W_l(0)$ and on the left by $V_t^*$; the difference is between $V_t^*W_l(0)V_t$ and $\alpha W_l(0)$, so take the normalized trace. By (2), when $d(y_t,0)\ge\epsilon_0$ (a fixed small threshold), at least one of $l=e_1,e_2$ satisfies $|1-e(l\cdot y_t)|\ge c_{\epsilon_0}>0$ and has normalized trace at least $b_*$. If $\|Y_t\|_2\ge1/4$ this date already costs an absolute positive amount in (5). Otherwise $c_t\ge\sqrt{1/4-1/16}$ and the right side of (6), multiplied by $c_t$, is at most $\|(R_l-\alpha I)F_t\|_2+2\|Y_t\|_2$. Therefore each such informative date contributes at least some fixed $c_*>0$ to
$$ \|Y_t\|_2^2+\sum_{l\in\mathcal L}\|(R_l-e(l\cdot y_t)I)F_t\|_2^2. \tag{7}$$

## 4. Every nonzero congruence orbit supplies enough informative dates

Choose the fixed threshold $\epsilon_0>0$ small enough that consecutive lifts in its centered ball track $L$ without a lattice jump. No block of $2K_N+1$ successive $y_t$ at a nonzero congruence point can remain within that ball, for some $K_N=C\log(2N)$. Otherwise stable/unstable propagation from both ends of that block forces the middle representative to have norm $O(\lambda^{-K_N})<1/N$. This is impossible for a nonzero $N$-torsion point, and $L$ is an automorphism of the finite congruence group. Thus at least $c m/\log N$ dates of the middle third are informative for $m$ much larger than $\log N$. This is a deterministic statement, including degenerate/nonprimitive residues; it does not assert a positive density independent of $N$.

Summing (7) and using (3),(5) would force
$$ c\,m/\log N\le C(\log N)^2[1+m\lambda^{-2J_0}+mJ_0N^{-\gamma}+(1+J_0)^3]. $$
Choose $2C_0\log\lambda>4$ so the terms proportional to $m$ on the right are $o(m/\log N)$. Then for $T_N=\lceil C_* (\log N)^3(1+\log\log N)^3\rceil$ and sufficiently large fixed $C_*$ this contradicts $m=T_N$. We have shown
$$ \|\mathcal T_{T_N}(z)\|\le1/2\quad\text{for every }z\ne0. \tag{8}$$
The time-shifted center after each block remains nonzero, so $\|\mathcal T_m(z)\|\le 2^{-\lfloor m/T_N\rfloor}$. At $z=0$, TRACE-1317 gives exactly the scalar line and the analogous full traceless decay (with a smaller block length); in particular its trace at time $m$ is $1+O(N^2\,2^{-\lfloor m/T_N\rfloor})$.

## 5. Return to the *unaveraged* physical deck energy

Write the unprojected adjoint lifted dynamics on $\operatorname{End}\mathbb C^N$-valued Fourier series as $\mathscr L f(x)=\operatorname{Ad}B(x) f(Rx)$ and $\mathscr D_h f(x)=\operatorname{Ad}W_{Jh} f(x-h/N)$. On a basis vector $e(k\cdot x)W_d$ its deck character is $e(h\cdot(d-k)/N)$. Thus the offset $z=d-k\bmod N$ is an exact sector index for $\mathscr D_h$, and one step of $\mathscr L$ sends that sector to $Tz$, since both the ordinary base Fourier index and the internal Weyl label undergo the same one-step cat and the same kick innovation. Only $T^m z=z$ contribute to the ordinary diagonal trace of $\mathscr L^m\mathscr D_h$. That trace, computed by the same finite-cover Fourier diagonal as TRACE-522 but before summing over $h$, equals $E_{N,m}(h)$: the endpoint is exactly $R^mx-h/N=x$, and the matrix-fibre trace is $|\operatorname{Tr}(B_m(x)W_{Jh})|^2$.

Here is a direct uniform finite-rank comparison, so no $N$-uniform nuclear norm of the unprojected infinite transfer is being assumed. Cut the single adjoint exponential at $s_N=\lceil64\tau N\rceil$ Taylor terms (degree $s_N$) and write $\varepsilon=2^{-s_N}$. For all sufficiently large $N$ the uniform step error on the real cover, including the pin, is $\le\varepsilon$ by TRACE-522. The sampled product's adjoint trace changes by at most $N^2m\varepsilon(1+\varepsilon)^m$. Each cut lifted edge has internal and external total $k'=Tk+n$ with $|s(n)|,|u(n)|\le16s_N$. On a closed integer base history, stable and backwards unstable propagation give at all dates
$$ |s(k)|\le16s_N/(1-\lambda^{-1}),\qquad |u(k)|\le16s_N/(\lambda-1), $$
so $k\in G$ by the strict margins for all sufficiently large $N$. Conversely, within such a translated sector a physical ordinary step from $z_t+k$ to $z_{t+1}+k'$, $k,k'\in G$, has for the cut kick precisely the same coefficient as on the lift: any bounded innovation congruent to $k'-Tk$ equals it as an integer, since $8\sqrt2 a+9 s_N<N$. Internal alias phases from $W_d$ are included using the actual finite matrix blocks, not discarded. Thus the closed trace at fixed $h$ for the polynomial multiplier is exactly the sum of traces of the moving pinned **cut-step** compressions with their deck factors $e(h\cdot z/N)$. This is a correspondence of every finite closed Fourier history; no stationary-twist equidistribution has been used. Replacing the cut physical steps by $Q$ costs at most $N^2m\varepsilon(1+\varepsilon)^m$ per returned sector, since its retained rank is at most $N^2$. Therefore
$$ E_{N,m}(h)=\sum_{z:T^m z=z} e(h\cdot z/N)\operatorname{Tr}\mathcal T_m(z)
                   + O(N^4m\varepsilon(1+\varepsilon)^m). \tag{9}$$
For a returned nonzero sector, the absolute value of its trace is at most $N^2 2^{-\lfloor m/T_N\rfloor}$ by (8), and there are at most $N^2$ such sectors. Inserting the zero sector proves (1), with the sharper error $O(N^4 2^{-\lfloor m/T_N\rfloor}+N^4 m\varepsilon(1+\varepsilon)^m)$, uniform in $h$.

## 6. Consequences and remaining obstruction

At a genuine bare resonance $T^m=I\bmod N$, each $h$ is constant over the $N^2$ different lifts of any given physical twist in its sector. The subset has relative physical mass $1/N^2$. Nevertheless *each* of the $N^2$ sectors has conditional mean energy $1+O_D(N^{-D})$ in the literal Heisenberg limit. Thus coherent coupling anomalies at a single small finite dimension do not persist at the level of these conditional means. By Jensen and the exact magnetic proportionality $\mathbb E_{x\mid h}\operatorname{Tr}(B_m(x)W_{Jh})=b_h Z_{N,m}$ for the specified bare $b_h$, at a bare resonance
$$ |Z_{N,m}(N\tau)|\le N^{-1}(1+O_D(N^{-D})) $$
since $|b_0|=N$. In particular its coherent fourth floor $N^2|Z|^4$ is $O(N^{-2})$ rather than order one or larger; this is a genuine simultaneous growing-strength consequence. More generally conditional Markov gives, uniformly in $h$, a proportion at most $(1+O_D(N^{-D}))/R^2$ of lifts with $|\operatorname{Tr}|>R$. None of these assertions bounds the conditional fourth moment by a constant: fluctuations **inside** a deck sector can still carry substantial fourth power. No pinned boundary or full high-sector singular gap is concluded.
