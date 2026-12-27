# Actual first-clock arithmetic sign and unfolded projective spectral separation on the 41-adic tower

**Registry:** BGS-TRACE-1784. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Scoped analytic theorem candidate.** 27 December 2026. This is a fixed **one-step** result for the literal real physical coupling, not a Heisenberg-clock form-factor estimate or a local BGS conclusion. It strengthens the known exact nonidentity of actual half-character pins (TRACE610, TRACE1740) to a dimension-uniform magnitude/sign bound at this clock and proves actual first-power energy nonconvergence even on the sparse dimension tower, without any normality assumption on an action number. It also rules out microscopic projective Wasserstein closeness of two compatible real boundary characters, despite exact equality of their complete deck laws.

## 1. Statement

Keep the original literal physical map, $\tau=10^{-80}$, odd dimension $N\to\infty$ (the final tower is $N=41^n$), and $v=\pi\tau/125$. Use the four actual one-step boundary characters $\xi=(u,w)\in(\mathbb Z/2)^2$ of TRACE610, in its exact integer plane winding convention, with $U_{00}=U_N(\tau)$. By its §2 they are, up to unitary conjugation and scalar, the four actual translated-symbol pins of TRACE1740, with translation $(w,u)/2$. Denote ordinary unnormalized one-step energies $I_{uw}(N)=|\operatorname{Tr}U_{uw}|^2$. Define $D_{N,1}=I_{00}-\frac14\sum_{u,w}I_{uw}$, the exact full cross-color winding subtotal of TRACE610(2), here on the four primitive fixed roots.

For all sufficiently large odd $N$, with onset allowed to depend on the tiny fixed $\tau$,
\[
 I_{u0}(N)-I_{j1}(N)>21000v\quad(u,j=0,1),\qquad
 D_{N,1}>10900v>0.                                      \tag{1}
\]
Thus in particular the actual pin and the half-character translating its position by $1/2$ have a strictly positive first-clock energy difference bounded below independently of dimension. This is a genuine sign/magnitude result at fixed physical strength, not the weak Taylor-in-$N\tau$ argument or algebraic exact nonzero without a lower bound.

Let $\mu_{uw,N}$ be the normalized empirical eigenangle probability measure of $U_{uw}$ on the angle circle. For circular geodesic distance in **unfolded** units $d_N(\theta,\phi)=\frac N{2\pi}\min_{k\in\mathbb Z}|\theta-\phi+2\pi k|$, write $W_{1,N}$ for the coupling transportation cost. Then, uniformly in the two groups,
\[
 \inf_{\gamma\in\mathbb R/2\pi\mathbb Z}
 W_{1,N}(\mu_{u0,N},(\theta\mapsto\theta+\gamma)_*\mu_{j1,N})>28\tau. \tag{2}
\]
This is a separation of actual spectra in a projective transport metric at mean-spacing scale (and therefore of any rotation-optimized maximum-distance matching too), with tiny but fixed lower bound. It is not a separation of limiting stationary local laws. Two different spectral arrays with the same Sine limit could satisfy (2). All complete per-deck laws and marks trivial on the order-two subgroup are still *exactly* identical, by TRACE1740. Consequently those data alone cannot guarantee an $o(1)$ projective unfolded Wasserstein identification of the pin.

On the specific tower $N=41^n$ no dimension-density averaging is needed: the actual energies have genuinely nonconstant subsequential limits, and
\[
 \limsup_{n\to\infty} I_{00}(41^n)-\liminf_{n\to\infty} I_{00}(41^n)>v/20000,\qquad
 \limsup_{n\to\infty} D_{41^n,1}-\liminf_{n\to\infty} D_{41^n,1}>v/20000. \tag{3}
\]
No equidistribution, normality or more-than-three-clock phase assertion on this lacunary tower follows.

## 2. Four signed stationary sectors, no shifted-map approximation

The exact maintained plane sector identity is TRACE610(1), with $L=\begin{pmatrix}3&-4\\-2&3\end{pmatrix}$ and $\beta_X$ the actual rooted contributions (original odd-comb sign included):
\[
 \operatorname{Tr}U_{uw}^m=\sum_{X\in\operatorname{Fix}L^m}(-1)^{(u,w)\cdot (L^m-I)\widetilde X}\beta_X.
\]
The proof descends the same plane map to four comb characters. In particular at one step the four sector amplitudes are **the same**; only the character signs change. This avoids applying an uncontrolled independent stationary approximation to four translated maps.

Use the maintained [protected fixed-point proof](../spectral_research/proofs/research_round13_2026_10_21/orbit_correlations/protected_actions_and_one_step_trace.md), §§2–5, which derives the actual per-sector stationary formula with $O(N^{-1})$ remainder, uniformly over the finite four sectors, at the fixed small physical coupling. For clarity its input ordinary symbol is $a(q,p)=V(q)+r(q+1/2)c(p)/100$, $V(q)=\cos(14\pi q)+r(q)/10+r(q)\sin(2\pi q)/100-1/10$, $r(q)=(1-\cos(14\pi q))(1+\cos(2\pi q))$, $c(p)=(-3\cos(2\pi p)+4\sin(2\pi p))/5$. Both lines $q=0,1/2$ have $da=0$ and constant $a=9/10,-11/10$, respectively. Their four points $(q,p)=(a/2,b/2)$, $a,b\in\{0,1\}$, are actual fixed points and represent all sectors by the strict concavity of the one-step lifted action. The square-zero linearized Hamiltonian kick on these lines gives exact $D\Psi=\left(\begin{smallmatrix}1&0\\t_* a_{qq}&1\end{smallmatrix}\right)L$, $t_*=\tau/(2\pi)$. The stationary principal amplitude is $(\operatorname{Tr}D\Psi-2)^{-1/2}$ by the generating-function Hessian identity there. Inserting the actual four Hessians $a_{qq}/\pi^2=(-19606,-19594,24306,24894)/125$ gives the four positive amplitudes
\[
 b_{00}=(4+39212v)^{-1/2},\quad b_{01}=(4+39188v)^{-1/2},\quad
 b_{10}=(4-48612v)^{-1/2},\quad b_{11}=(4-49788v)^{-1/2}.
\]
The exact protected actions are linear in $\tau$, because the whole kick characteristic is constant there. In the winding sector formula before its common scalar $\zeta_N=e^{2\pi i(3N-1)/8}$, the four bare action residues are $0,1/2,3/4,3/4$ and the kick phases are $e^{i9\tau N/10}$, $e^{i9\tau N/10}$, $e^{-i11\tau N/10}$, $e^{-i11\tau N/10}$. The odd-comb factor cancels its half lattice exponent exactly (protected source §3); hence for odd $N$ the four contributions in order are
\[
 (b_{00}E,-b_{01}E,b_{10}h_N F,b_{11}h_N F)+O(N^{-1}),\quad
 E=e^{i9\tau N/10},\ F=e^{-i11\tau N/10},\ h_N=e^{-i\pi N/2}.
\]
Here the error statement is componentwise, as demonstrated by the separate stationary integrals, not reconstructed from the old total trace. This input is also used in the registered TRACE510 first-clock formula, where the original $α$, $β$ below appear.

The raw integer n of each fixed representative is $(L-I)(a,b)^t/2=(a-2b,-a+b)$. Its color $(a,a+b)\bmod2$ takes all four values. Thus its sign in character $(u,w)$ is $(-1)^{u a+w(a+b)}$. Define
\[
 A=b_{00}-b_{01}<0,\quad B=b_{10}+b_{11}>0,\quad
 C=b_{00}+b_{01}>0,\quad D=b_{10}-b_{11}<0,\quad
 R_N=\Re(E\overline{h_NF})=\Re(e^{2i\tau N}\overline h_N).
\]
After the common scalar the trace formulas are $AE+(-1)^u B h_NF$ for $w=0$ and $CE+(-1)^{u+1}D h_NF$ for $w=1$, each with $O(N^{-1})$ error. Squaring bounded amplitudes gives
\[
 \begin{split}
 I_{u0}&= A^2+B^2+2(-1)^u AB R_N+O(N^{-1}),\\
 I_{u1}&= C^2+D^2+2(-1)^{u+1}CD R_N+O(N^{-1}).             \tag{4}
 \end{split}
\]
Orthogonality of the four characters gives their common mean $\sum_{a,b} b_{ab}^2+O(N^{-1})$, and
\[
 (A^2+B^2)-(C^2+D^2)=4(b_{10}b_{11}-b_{00}b_{01}),\quad
 D_{N,1}=2(b_{10}b_{11}-b_{00}b_{01})+2AB R_N+O(N^{-1}). \tag{5}
\]
Unlike a bare quantum Taylor jet at coupling $N\tau$, the principal action expressions are exact in the fixed physical $\tau$. The only asymptotic error is the one-step semiclassical $O(N^{-1})$ inherited above.

## 3. Quantitative sign and metric bounds

The following explicit conservative rational guards avoid subtracting nearly equal floating radicals at scale $10^{-80}$. For $0<v\le10^{-8}$ all radical arguments lie in $[4-1/1000,4+1/1000]$. For $b(x)=(4+x)^{-1/2}$ on $|x|\le1/1000$,
\[
 499/1000<b(x)<501/1000,\qquad 10/161<|b'(x)|<10/159.
\]
These follow by squaring positive rationals: $ (499/1000)^2(4+.001)<1<(501/1000)^2(4-.001)$ and $4(4+.001)^3<(161/10)^2$, $4(4-.001)^3>(159/10)^2$. Hence write $l=.499, h=.501, a=10/161, b=10/159$. Mean value in the arguments gives $24av\le|A|\le24bv$, $1176av\le|D|\le1176bv$, both $B,C\in[2l,2h]$. The center gap in (5) is bounded below using
\[
 b_{10}b_{11}-b_{00}b_{01}
 =b_{10}(b_{11}-b_{01})+b_{01}(b_{10}-b_{00})
 \ge la(88976+87824)v=la\,176800v.
\]
In particular with exact rational constants
\[
 4la\,176800>21918,\quad 4hb\,1200<152,\quad
 2la\,176800-4hb\,24>10956.
\]
The difference in (4) between groups is therefore $>21766v+O(N^{-1})$, and (5) is $>10956v+O(N^{-1})$. Literal $v=\pi\tau/125<10^{-8}$ is fixed positive; for sufficiently large $N$ absorb the $O(N^{-1})$ term in the strict margins and obtain (1). All four unnormalized traces have magnitude $<1.1$ eventually by the same upper bounds. The energy gap $>21000v$ thus gives $|\operatorname{Tr}U_{u0}|-|\operatorname{Tr}U_{j1}|>7000v$, allowing denominator 3.

For any angular coupling at any common relative rotation $\gamma$, chord distance is bounded by radian geodesic distance and the reverse triangle inequality gives
\[
 \frac{|\operatorname{Tr}U_{u0}|-|\operatorname{Tr}U_{j1}|}{N}
 \le\left|\int e^{i\theta}\,d\mu_{u0,N}-\int e^{i(\phi+\gamma)}\,d\mu_{j1,N}\right|
 \le (2\pi/N)\int d_N(\theta,\phi+\gamma)\,d\pi.
\]
Taking the infimum in $\pi,\gamma$ proves (2), since $7000v/(2\pi)=28\tau$. This does not require simple spectra, a specified matching or a preferred global phase.

## 4. A lacunary, quantitative first-clock oscillation without normality

At $N=41^n$ we have odd residue $N\equiv1\pmod4$, so $R_N=-\sin(2\tau41^n)$, and $y_n=\sin(2\tau41^n)$ obeys exactly $y_{n+1}=T_{41}(y_n)$, the Chebyshev polynomial (since $41\equiv1\bmod4$). Let $K$ be its nonempty compact omega-limit in $[-1,1]$; continuity gives $T_{41}(K)=K$. We prove $\operatorname{diam}K\ge1/50000$.

For integer $q=41$, every fixed point of $T_q$ in $[-1,1]$ has derivative of absolute value $\ge q$: at interior $y=\cos\theta$, $\cos(q\theta)=\cos\theta$ implies $\sin(q\theta)=\pm\sin\theta$, so $T_q'(y)=\pm q$; at endpoints its absolute derivative is $q^2$. Also $\sup|T_k'|\le k^2$ follows directly from $|\sin(k\theta)|\le k|\sin\theta|$ (geometric series). For odd $q$, $T'_q=qU_{q-1}=q(1+2\sum_{j=1}^{(q-1)/2}T_{2j})$, by the same trigonometric geometric sum. Consequently
\[
 \|T_{41}''\|_\infty\le2q\sum_{j=1}^{20}(2j)^2=q^2(q^2-1)/3=941360.
\]
If $K$ has span $d<1/50000$, then $T_q(\min K)\ge\min K$ and $T_q(\max K)\le\max K$ provide a fixed point in its spanning interval by continuity. The derivative lower bound there and the second derivative cap guarantee $|T'_q|>41-941360/50000>20$ throughout this interval, with fixed sign. Mean value gives $\operatorname{diam}T_q(K)>20d$ for $d>0$, impossible. If $d=0$ the actual sequence tends to a repelling fixed point of $T_q$; locally distance increases by a factor $>2$ unless the sequence is exactly at that point. Thus eventual equality to it would be necessary. But $\sin(41\theta)=\sin\theta$ forces $\theta/(2\pi)$ rational; for $\theta=2\tau41^n$ this would force $\tau/\pi$ rational, contradicting irrationality of $\pi$ and nonzero rational $\tau$. This excludes $d=0$. Hence $\limsup y_n-\liminf y_n\ge1/50000$ (no assumption on base-41 digits).

On the literal tower the wave in both $I_{00}$ and $D_{N,1}$ in (4),(5) has nonzero coefficient of size $2|AB|\ge96la v$. Therefore each has oscillation width at least $(96la/50000)v>v/20000$; the $O(41^{-n})$ error tends to zero and does not affect limsup/liminf. This proves (3). The same simple argument actually extends to the two $w=1$ characters via their larger nonzero $D$ coefficient. These are deterministic low-power quantum spectral fluctuations, not a bound on the long-clock odd winding scalar subtotal. There is no step equating dimension oscillation here with independent temporal samples.

## 5. Exact inputs and limits of novelty

- TRACE610 `physical_native_four_fibre_cross_color.md` SHA 39f4e2e7db0851bed332854ce5d29eb927c0322e2d53c8833cbe0a97ad9ffb32 §§1–3, exact character winding sectors and translation; its finite-range weak derivative sign bounds at selected Heisenberg clocks are distinct and not extended here.
- `mathematics/spectral_research/proofs/research_round13_2026_10_21/orbit_correlations/protected_actions_and_one_step_trace.md` exact deposited SHA 03b35f91b9dca100d0a37aefbcb2d1c1bd879d2a947032548db7a2ab4f5ad3c8 §§1–5, genuinely sectorwise stationary expansion; maintained one-step formula also in registered TRACE510 `physical_native_protected_mixed_trace_cycle_type_coherence.md` SHA 8868b60aca7ced70873c926722389c47f35ad0b9f9299b78c7eb012265d27bf8. The earlier strict bound on $|\operatorname{Tr}U_{00}|$ alone is not claimed new.
- TRACE1740 exact identical all-deck data / algebraic nonidentity at fixed dimensions; new quantitative microscopic transport distinction and actual lacunary nonconvergence are limited to first-clock fluctuation observables, with no deduction of differing limiting BGS laws. The protected sign mechanism uses the exact low-clock fixed points, and does not extrapolate to growing m. In particular the unshadowed full canonical odd scalar cancellation remains unresolved.

Independent finite checks should use exact rational derivative/radical inequalities (no floating subtraction at $\tau$), all four winding colors and signed phase table, Chebyshev derivative bound and positive rational width margin. A standard Lean finite proof can certify these rationals and colors only; analytic stationary phase and the complete circle-map argument are not thereby formalized.
