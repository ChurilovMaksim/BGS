# Fixed-coupling dimension echoes: a prescribed double-logarithmic mesoscopic CUE law fails for the actual unmarked spectrum

**Model and quantifiers.** Use the exact original odd-dimensional zero-character cat propagators $U_N=e^{iN10^{-80}A_N}M_N$, not powers or new choices of their kicks. Write $e(t)=\exp(2\pi i t)$, $e(\theta_{j,N})\in\operatorname{spec}U_N$ with multiplicities, $p_m(N)=\operatorname{Tr}U_N^m$, $\lambda=3+2\sqrt2$, and use natural logarithms. For large $N$ set
\[
 M(N)=\left\lfloor\frac{\log\log N}{2\log\lambda}\right\rfloor,
 \quad \phi(t)=(1-2|t-3/2|)_+,\qquad
 f(x)=\left(\frac{\sin(\pi x/2)}{\pi x/2}\right)^2\cos(3\pi x).
\]
Take the continuous value at zero. Then $\widehat f(t)=\phi(t)+\phi(-t)$ and $\int f=0$. With precisely **one common uniform origin** $X$ on the turn circle, take the genuine centered real statistic
\[
 L_N(X)=\sum_{j=1}^N\sum_{k\in\mathbb Z} f\bigl(M(N)(\theta_{j,N}-X+k)\bigr).
\]

**Theorem.** In every fixed residue class containing arbitrarily large odd integers, there is an infinite sequence of such untouched dimensions on which **either** $L_N\to0$ in $L^2(dX)$ **or** $|L_N|\to\infty$ in probability. In the latter case the variances tend to infinity. In particular $L_N$ does **not** converge through all odd $N$ to the standard normal law, and its variance does **not** tend to $1$. For Haar $U(N)$ the identical statistic does converge to the standard normal and its variance to $1$. Equivalently, a positive, unmasked mesoscopic band form factor of the literal matrix fails the Haar ramp benchmark on an infinite subsequence, not just for finitely many levels or a changed coupling. No dimension average is used in the observable.

This is an obstruction at turns of order $1/\log\log N$, i.e. at order $N/\log\log N$ in unfolded space. It is **not** an obstruction at bounded unfolded distances, a computation of the Heisenberg correction $-4/3$, a statement on the subfamily $41^n$, or a disproof/proof of fixed-window weak $\mathrm{Sine}_2$. The alternative depends on a fixed transfer spectral radius: its sign relative to one is not assumed or identified. No priority claim.

## 1. Two distinct uses of the established native trace formulas

Write $F$ for the physical map, and $a_{m,x}=|\det(I-DF_x^m)|^{-1/2}$ at $x\in\operatorname{Fix}F^m$. In the calibrated convention of TRACE-113, TRACE-765 and TRACE-847 let
\[
 P_{D,0}(m)=\zeta_D^m\sum_{F^m x=x} \epsilon_{m,x}\,e(D S_{m,x})\,a_{m,x},                 \tag{1}
\]
where $D$ is odd, $S_{m,x}$ is the critical physical action including its winding boundary term, $\epsilon_{m,x}=(-1)^{n_q n_p}$ for the winding, and $\zeta_D=e((3D-1)/8)$ in the plane-to-comb convention. A common per-step phase difference between calibrated lifts merely rotates the fixed comparison spectrum below and is immaterial. The action modulo one and the winding sign are invariant under cyclic rerooting: see the exact odd trace/algebraic rigidity source §§7–9, particularly (9.3)–(9.6). Actions and real positive weights have no $D$ dependence. The unstable multiplier $\Lambda_m>5^m$ gives $a_{m,x}=\Lambda_m^{-1/2}/(1-\Lambda_m^{-1})$; the exact count $\#\operatorname{Fix}F^m=\lambda^m+\lambda^{-m}-2$ is smaller than $\lambda^m$.

**Large observation dimension.** For all sufficiently large odd $N$, with absolute model constants independent of $N,m$,
\[
 |p_m(N)-P_{N,0}(m)|\le C m C_1^m N^{-1/2},\qquad m\ge1.                              \tag{2}
\]
Only its very short clock use below is nonvacuous. To verify (2), use the exact contour identity before dropping the transverse complement, TRACE-113 §2 and `gaussian_cocycle_and_modulus.md` §§4, 7 and 9. On each root the factor multiplying $\zeta_N^m\epsilon e(NS)$ is $\lambda^{-m/2}\operatorname{Tr}\prod_{j<m}K_{\sqrt h}(F^jx)$ with $h=(2\pi N)^{-1}$. The trace-norm expansion (7.1) gives $\sup_x\|K_{\sqrt h}(x)-K_0(x)\|_1\le C\sqrt h$; operator norms are uniformly bounded. Telescoping the product costs $Cm C_0^{m-1}\sqrt h$ in trace norm. The full cyclic zero-order Gaussian trace times $\lambda^{-m/2}$ is exactly $a_{m,x}$, including the factor $(1-\Lambda_m^{-1})^{-1}$; keeping just its ground phase here would be wrong. Sum over the at most $\lambda^m$ roots. No Heisenberg-time stationary-phase accuracy is invoked.

**Fixed reference dimension.** Fix one sufficiently large odd integer $d$ in the desired congruence class, once and for all. There is a fixed finite complex matrix $B$ of size $d$ such that
\[
 P_{d,0}(m)=\operatorname{Tr}B^m+O_d(\kappa^m),\qquad 0<\kappa<1,
 \quad m\ge1.                                                                            \tag{3}
\]
Here $B$ is the outer band of the **uncorrected** transfer, section 1 of `physical_native_uncorrected_orbit_spectral_response.md` (TRACE-847), not $U_d$ and not the feedback-corrected band. For clarity about the all-clock use: take $s=0$ in that construction and in the graph computation TRACE-765 §G. The same compact operator has its rank-$d$ annular projector; on the complement the $|w|=1/2$ contour bounds powers by $C_d2^{-m}$. One trace-class factor bounds the complementary trace. The graph-to-orbit loss is the omission of the stable/contracting lifted determinants, relative $O(.2^m)$ at each root exactly as in §G; $e^{sB_{m,x}/d}$ is now 1. The sum of the absolute orbit weights is $O((\lambda/\sqrt5)^m)$, and $.2\lambda/\sqrt5<.53$. Thus, e.g., one may enlarge the decay base to $.54$. This proof fixes $d$ so needs no uniform power estimate for $B$ itself. It is the classical principal trace that is being sampled at the phase multiplier $d$, not the full quantum Fresnel trace at $d$.

## 2. Simultaneous action return at a predetermined clock scale

Let $M$ run over all sufficiently large integers, $H=2M$. For each $1\le m\le H$ list the distinct **geometric orbits** among the $m$-fixed points (count one action for each at this clock). If $r_H$ is the resulting list length, then
\[
 r_H\le (\lambda/(\lambda-1)+o(1))\,\lambda^H/H<1.4\lambda^H/H.                         \tag{4}
\]
In fact the number of primitive orbits of length $m$ is at most $\lambda^m/m$. Geometric orbits of proper divisor periods add $O(m\lambda^{m/2})$ per clock. Finally $\sum_{m\le H}\lambda^m/m\sim[\lambda/(\lambda-1)]\lambda^H/H$ by splitting at $m=H/2$ and using dominated convergence on the reversed upper half. This geometric instead of rooted count is useful at the endpoint in $M(N)$.

Let $D$ be a fixed common multiple of 8 and the prescribed congruence modulus. Set $L=\lceil\exp(2\lambda^H)\rceil$, $Q=\lceil e^{2H}\rceil$. Given the finite action list $(S_j)_{j\le r_H}$, place the $Q^{r_H}+1$ multiples of $(DL S_j)_j$ in $Q^{r_H}$ equal torus cubes. Two share a cube, so some integer $1\le q\le Q^{r_H}$ has $\max_j\|qDL S_j\|_{\mathbb R/\mathbb Z}\le1/Q$. Choose
\[
                          N=d+DLq .                                                      \tag{5}
\]
This is a genuine unchanged odd dimension in the chosen residue class. No Diophantine independence, no independence of orbits, and no variation of the kick are needed. For large $H$, $\log q<3\lambda^H$ by (4), hence
\[
 2\lambda^H\le\log N\le 6\lambda^H,\qquad
 H\log\lambda+\log2\le\log\log N\le H\log\lambda+\log6.
\]
As $6<\lambda^2$, $M(N)=M$ **exactly**. Increasing $M$ produces disjoint dimension ranges. Each $\zeta_N$ equals $\zeta_d$; every winding sign is unchanged. For all $m\le H$, (1), (2) give
\[
 \max_{1\le m\le H}|p_m(N)-P_{d,0}(m)|
 \le C H C_2^H N^{-1/2}+C(\lambda/\sqrt5)^H e^{-2H}=o(1).                              \tag{6}
\]
All roots are present and each original multiplicity is retained. A fixed congruence factor $D$ has no influence on these clock asymptotics. More qualitatively the same finite clocks and any fixed precision recur on a relatively dense set of dimensions in the progression: the rotations by $D(S_j)$ on the closure of their cyclic subgroup are minimal there, and finitely many translates of an open identity neighborhood cover this compact group. The assertion of relative density is for each fixed finite list; there is no uniform large-clock density claim.

## 3. Collapse or escape for the actual common-origin law

Absolute summability of the periodized $f$ and its finite Fourier support give
\[
 L_N=2\Re Z_N,\quad Z_N=M^{-1}\sum_{M<m<2M}\phi(m/M)p_m(N)e(-mX).
\]
The unweighted mean is zero, and $\mathbb E_X L_N^2=2M^{-2}\sum_{M<m<2M}\phi(m/M)^2|p_m(N)|^2$. By (3),(6), replacing $p_m(N)$ in $Z_N$ by $\operatorname{Tr}B^m$ has uniform $o(1)$ error. Let $\rho$ be the largest eigenvalue modulus of this one fixed matrix. Algebraic multiplicities give its trace powers even without diagonalizability.

If $\rho\le1$, these power sums are bounded by $d$ for every $m$. Orthogonality in the common origin gives $\mathbb E_X L_N^2=O_d(1/M)+o(1)$, proving collapse. If $\rho>1$, let $\rho z_j$ be the distinct outermost eigenvalues, $|z_j|=1$, with positive algebraic multiplicities $n_j$. From any sequence of $M$ extract a subsequence on which $z_j^{2M}\to\eta_j$ simultaneously, $|\eta_j|=1$. At $m=2M-k$, $1\le k\le M/2$, the tent equals $2k/M$ exactly. The lower half of the band on this normalized scale is exponentially negligible, as are all eigenspaces of strictly smaller modulus. Thus uniformly in $X$ along this subsequence
\[
 M^2\rho^{-2M} e(2MX) Z_N(X)\ \longrightarrow\
 H(e(X))=2\sum_j n_j\eta_j\frac{e(X)/(\rho z_j)}{(1-e(X)/(\rho z_j))^2}.                \tag{7}
\]
For example the tail after a fixed $k=K$ on the right is bounded by $C_d\sum_{k>K}k\rho^{-k}$; errors in (6) are also negligible under this normalization. This rational function has distinct double poles at $\rho z_j$ with nonzero principal parts; hence it is not identically zero and has at most finitely many zeros on the circle. The pair $(X,2MX\bmod1)$ under one uniform $X$ tends to independent uniform $(X_0,Y_0)$ by character orthogonality and trigonometric approximation. Consequently $M^2\rho^{-2M} L_N\Rightarrow 2\Re[e(-Y_0)H(e(X_0))]$ on the extracted subsequence, with no atom at zero. The normalizing factor tends to zero, proving $\Pr(|L_N|\le A)\to0$ for every fixed $A$. Since every sequence has such a subsequence, this conclusion holds on the whole constructed family in the $\rho>1$ case; the variances then diverge. The limiting independent rotation is a theorem about the one physical origin, not additional prelimit randomness.

## 4. Haar calibration and scope

For CUE, absorb the common origin into the Haar matrix. By Diaconis–Evans, *Linear functionals of eigenvalues of random matrices*, Transactions AMS 353 (2001), 2615–2633, DOI [10.1090/S0002-9947-01-02800-8](https://doi.org/10.1090/S0002-9947-01-02800-8), [author report, Theorem 2.1(a), pp. 3–4](https://statistics.berkeley.edu/sites/default/files/tech-reports/577.pdf), Haar mixed moments of the $p_m$ equal those of independent $\sqrt m$ times standard circular complex Gaussians when both positive and negative weighted power sums are at most $N$. This is the corrected degree condition, not an unrestricted all-clock Wick law. For each fixed moment order $k$, the expansion here has totals at most $2kM\le N$ eventually. Thus its moments match those of a centered real normal of variance
\[
 2 M^{-2}\sum_{M<m<2M}m\phi(m/M)^2\ \longrightarrow\ 2\int_1^2t\phi(t)^2\,dt=1.
\]
Gaussian moment determinacy proves the asserted CUE limit. Equivalently this calibration can be checked directly by expanding the power-sum symmetric functions in Schur characters: for the same total $K\le N$ all Young diagrams of $K$ fit, and column orthogonality gives $\delta_{ab}\prod_j j^{a_j}a_j!$; differing totals vanish by scalar invariance.

This result rules out using an all-odd, uniform-through-mesoscopic CUE central limit or ramp as a premise for a proof at fixed unfolded windows. Such an extrapolation can fail for the actual unmodified matrices even though the microscopic limit may still hold. Frequency-space clocks here are of double-logarithmic order; no estimate on $m\asymp N$ or on a fixed prime-power tower is implied. Nor do we prove that the alternative is the same in distinct residue classes or prescribe an actual value of $\rho$.
