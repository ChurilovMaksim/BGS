# The whole coincidence sector cannot be erased at all compact Heisenberg bands: an exact Haar stationary-overlap and signed-contact obstruction

**Object and scope.** Let $U\in U(N)$, $W=U\otimes\bar U$, and $P$ be the full rank-$N$ position-coincidence projection onto $(x,x)$; write $W_0=(I-P)W(I-P)|_{P^\perp}$. This is precisely the unchanged native physical contact calculus (TRACE823–824 and the critical moving theorem), with the original single fixed detector. We first prove a deterministic obstruction in its stationary overlap Gram. We then evaluate enough of the **finite exact Haar unitary reference**, with the basis fixed as in the actual contact experiment, to prove a nonzero signed compact-band contact statistic. Haar is used solely as a reference and never as an input for the literal fixed native matrix. The result is not an evaluation of the canonical tent-square contact subtotal or the actual native $J_2$.

## 1. Stationary overlap forces a scalar-log energy floor

Let $H(z)=P(I-zW)^{-1}P|_P$, $g(z)=\operatorname{Tr}\log H(z)$, analytic at zero. Put $B=P E_W(\{1\})P|_P$, where $E_W$ is the orthogonal spectral projection, not a Cesàro approximation to finite-dimensional Haar. For real angular displacement $\theta$, $r=e^{-a/N}$ and $0<a<1$, the positive operator Poisson identity is
\[
 \Re H(re^{i\theta})=\tfrac12 I+\tfrac12 P \mathcal P_r(e^{i\theta}W)P,
 \quad \mathcal P_r(e^{i\phi})=\frac{1-r^2}{|1-re^{i\phi}|^2}.
\]
If $|\theta|\le a/N$, then $\mathcal P_r(e^{i\theta})\ge N/(2a)$: numerator $\ge a/N$ for $N\ge2$, denominator $\le(a/N)^2+\theta^2$. Keeping only the stationary spectral projection gives $\Re H\succeq\tfrac12(I+(N/(2a))B)$. For any accretive matrix $H$, $|\det H|\ge\det\Re H$ because conjugation by $(\Re H)^{-1/2}$ leaves $I+iK$ with Hermitian $K$. Thus if at least $\delta N$ eigenvalues of $B$ are $\ge c/N$ for fixed $\delta,c>0$,
\[
 \Re g(re^{i\theta})\ge N[-\log2+\delta\log(1+c/(2a))].                \tag{1}
\]
Choose $a>0$ sufficiently small depending only on $\delta,c$ to make the bracket strictly positive, say $\gamma$. The normalized angular integration over $|\theta|\le a/N$ then gives $\|g\|_{H^2}^2\ge a\gamma^2 N/\pi$. Consequently the sufficient global erasure condition $\|g\|^2=o(N)$ of the sharp matrix-log conservation theorem is incompatible with a positive fraction of stationary channel-overlap eigenvalues of size $1/N$. This is a genuine necessary flatness condition for that *global log criterion*, not a necessary condition for vanishing on one selected clock band. The actual literal eigenvector-intensity Gram has not been shown to satisfy the hypothesis of (1).

For simple eigenphases $\lambda_i$ and an orthonormal eigenbasis $V$, put $M_{xi}=|V_{xi}|^2$; then the stationary compression is exactly $B=M M^T$. Both $M$ and $B$ are doubly stochastic. The normalized identity direction has eigenvalue 1, all other eigenvalues are those of $B_c=B-J$, $J=\mathbf1\mathbf1^T/N$. With degeneracies $B\succeq M M^T$ still holds by keeping the $N$ diagonal eigenoperators. Thus (1) is uniform in the spectral input once this intensity-Gram condition is established. For a completely flat eigenbasis $M=J$, $B_c=0$ despite a simple angular spectrum; a Haar slope cannot be deduced from eigenphase statistics alone.

## 2. Exact finite Haar Gram moments prove the obstruction with nonvanishing probability

For Haar $U(N)$ one may sample the eigenangles with their exact CUE law and independently sample a Haar orthonormal eigenbasis $V$; this standard disintegration follows from conjugation invariance and simple spectrum (its gauge phases do not affect intensities). The reference statement below also holds for any deterministic simple spectrum with an independent Haar eigenbasis. Set $p_i=|V_{xi}|^2$ for a fixed row, $S_j=\sum_i p_i^j$. A Haar complex row has Dirichlet $(1,\ldots,1)$ weights, so elementary simplex moments give
\[
 ES_2=\frac2{N+1},\quad ES_3=\frac6{(N+1)(N+2)},\quad ES_2^2=\frac{4(N+5)}{(N+1)(N+2)(N+3)}.                 \tag{2}
\]
Condition on row $x$, represented by a unit vector $v$. Another row $y$ is Haar on $v^\perp$, dimension $N-1$. Let $D_v=\operatorname{diag}(p_i)$, $Q_v=I-vv^*$, and $X=\langle y,D_v y\rangle=B_{xy}$. Its conditional squared mean formula is
\[
 E(X^2\mid v)=\frac{(1-S_2)^2+(S_2-2S_3+S_2^2)}{N(N-1)}
             =\frac{1-S_2-2S_3+2S_2^2}{N(N-1)}.                  \tag{3}
\]
Here $\operatorname{Tr}Q_v D_v=1-S_2$, $\operatorname{Tr}(Q_vD_vQ_v)^2=S_2-2S_3+S_2^2$. The same sphere moment yields $E(S_{2,y}\mid v)=2(N-2+S_2)/[N(N-1)]$, hence the covariance of two row participation sums is $2\operatorname{Var}(S_2)/[N(N-1)]$. Combining (2),(3), using $B_c=B-J$, gives the exact identities
\[
 E\operatorname{Tr}B_c=\frac{N-1}{N+1},\quad
 \operatorname{Var}(\operatorname{Tr}B_c)=\frac{4(N-1)}{(N+1)^2(N+3)},\quad
 E\operatorname{Tr}B_c^2=\frac{2(N-1)(N+4)}{(N+1)(N+2)(N+3)}.    \tag{4}
\]
In particular with probability $\ge 3/4$ for all sufficiently large $N$, we have $\operatorname{Tr}B_c\ge3/4$ and $\operatorname{Tr}B_c^2\le16/N$, by Chebyshev and Markov. The part of the trace carried by eigenvalues below $1/(4N)$ is at most $1/4$. Thus Cauchy–Schwarz forces at least $N/64$ eigenvalues above $1/(4N)$ on that event. This uses eigenvalues with multiplicity on the full centered intensity space, not separate independent rows. Equation (1) now proves for exact Haar a positive probability (and positive expectation lower) of $\|g\|_{H^2}^2\ge c_* N$. The constant is dimension-independent and may be very small; no optimized RMT asymptotic is needed.

## 3. Uniform matrix-resolvent estimate for the actual Haar reference on every physical Abel circle

We next establish $E\|H_c(re^{i\theta})\|_{HS}^2\le C_a N$ uniformly over all angles for fixed $a>0$, $r=e^{-a/N}$, $H_c=H-(1-z)^{-1}J$. This bound is what permits a compact-clock transfer without unproved high-time absolute trace estimates. Keep the *same* Haar $U$ (and hence same basis and eigenangles) at all dates.

Write $z=re^{i\theta}$, $d_{ij}=(1-z\lambda_i\bar\lambda_j)^{-1}$, $d_0=(1-z)^{-1}$, and $p_m=\operatorname{Tr}U^m$. Conditional on eigenangles, for two distinct rows $v,y$ of the Haar eigenbasis,
\[
 H_{xy}=y^*K_v y,\; (K_v)_{ij}=d_{ij}v_i\bar v_j,
 \quad v^*K_v v=H_{xx},\quad \operatorname{Tr}K_v=d_0.
\]
We use only ordinary matrix HS norm. Conditional on $v$, the independent remaining row is uniform on $v^\perp$. Its exact first moment and centered second moment bound (also for complex nonnormal $K_v$) are
\[
 E_y H_{xy}=\frac{d_0-H_{xx}}{N-1},\quad
 E_y|H_{xy}-E_yH_{xy}|^2\le\frac{\|K_v\|_{HS}^2}{N(N-1)}.        \tag{5}
\]
Indeed for any complex matrix $C$ on an $n$-dimensional complex Haar sphere, $E|y^*Cy|^2=(|\operatorname{Tr}C|^2+\|C\|_{HS}^2)/(n(n+1))$. The orthogonal compression $Q_vK_vQ_v$ cannot increase HS norm. Thus centering against $d_0/N$ changes the conditional mean by $(d_0/N-H_{xx})/(N-1)$. Also
\[
 E_v\|K_v\|_{HS}^2=\frac{\sum_{ij}|d_{ij}|^2+N|d_0|^2}{N(N+1)}. \tag{6}
\]
The exact Haar reference trace second moment $E|p_m|^2=\min(m,N)$ and elementary character orthogonality also give $E|p_m|^4\le2m^2$: expand $p_m^2=p_{(m,m)}$ in Schur characters of degree $2m$ and integrate over $U(N)$, retaining only partitions of length $\le N$. The full symmetric-group character square sum at cycle type $(m,m)$ is its centralizer size $2m^2$, an upper bound even when $2m>N$. These are finite reference identities, not Gaussian approximation (the single-cycle version was used in the exact Haar echo theorem).

By the Poisson formula and nonnegative Fourier coefficients $|p_m|^2$,
\[
 \sum_{ij}|d_{ij}|^2\le(1-r^2)^{-1}(N^2+2\sum_{m\ge1}r^m|p_m|^2),
 \qquad E\sum_{ij}|d_{ij}|^2\le C_a N^3.                       \tag{7}
\]
The positive diagonal expansion of $H$ has $|H_{xx}(re^{i\theta})|\le H_{xx}(r)$. At real radius, with $p_i=|v_i|^2$, $H_{xx}(r)=\sum_{ij}p_i p_j\Re (1-r\lambda_i\bar\lambda_j)^{-1}$, whose summands' coefficients are nonnegative. Every Dirichlet product moment of total degree four is at most $24/[N(N+1)(N+2)(N+3)]\le24/N^4$. Therefore
\[
 E_v H_{xx}(r)^2\le\frac{24}{N^4}\left(N^2+\sum_{m\ge1}r^m|p_m|^2\right)^2 .
\]
The $L^2$ norm over Haar eigenangles of the parenthesis is $\le N^2+\sqrt2\sum r^m m\le C_a N^2$ by the fourth trace bound. Thus $E|H_{xx}(z)|^2\le C_a$, including rare stationary poles at the physical radius. Using (5)–(7), $E|H_{xy}-d_0/N|^2\le C_a/N$ for $x\ne y$, and the analogous diagonal bound is $C_a$. Their sum proves the claimed $E\|H_c\|_{HS}^2\le C_a N$. The singular identity direction was removed **exactly**, not estimated by this calculation.

The centered compression $H_c|_{\mathbf1^\perp}$ is accretive with real part $\succeq I/2$. Consequently $\Re g_c\ge-(N-1)\log2$, $|\Im g_c|\le\pi(N-1)/2$, and the determinant bound by the geometric mean of squared singular values gives $\Re g_c\le\frac{N-1}{2}\log(\|H_c\|_{HS}^2/(N-1))$. Its positive part is at most $\|H_c\|_{HS}^2/2$. Together with the scalar identity block $-\log(1-z)$ this proves the uniform, genuinely all-angle reference estimate
\[
                     \sup_\theta E|g(e^{-a/N+i\theta})|\le C_aN. \tag{8}
\]
For a deterministic simple eigenvalue list plus Haar basis, the same calculation holds provided $N^{-4}(N^2+\sum r^m|p_m|^2)^2$ is bounded at each fixed radius; this explicitly identifies its solely angular input. It cannot simply be applied to the literal *position* basis.

## 4. A nonzero complete signed Haar contact statistic on some fixed compact Heisenberg band

Set $\Delta_m=\operatorname{Tr}W^m-\operatorname{Tr}W_0^m$, real here by conjugation symmetry of the two-copy matrix and detector. Its exact generating log is $g(z)=\sum_{m\ge1}\Delta_m z^m/m$. On the good event in §2, (1) at $\theta=0$ gives $g(e^{-a/N})/N\ge-\log2+\delta\log(1+c/(2a))$. Always $g(e^{-a/N})/N\ge-\log2$. So for all sufficiently large $N$,
\[
 E g(e^{-a/N})/N\ge -\log2+\tfrac34\delta\log(1+c/(2a)),
 \quad \delta=1/64,\ c=1/4 .                                  \tag{9}
\]
Here $g$ on the real radius is real by the real coefficient symmetry of $H$ (equivalently eigenvalues of the real accretive matrix occur in conjugate pairs). The right side tends to infinity as the fixed parameter $a\downarrow0$, while (8) at $a=1$ gives $E|g(e^{-1/N})|/N\le C_1$. Choose a sufficiently small fixed $a\in(0,1)$ so that for all large $N$ the difference of the expected real logs divided by $N$ is $>2$. This gives the positive bounded full-horizon signed statistic with weight $(e^{-at}-e^{-t})/t$, extended continuously at zero. It survives the following compactization, which is essential: a lower bound with an unrestricted singular Abel weight alone would not answer the compact-clock obstruction.

For small fixed $d>0$ and large fixed $B_*>0$, take positive smooth cutoffs $\chi_{\rm lo}(t/d)$ (zero $t\le d$, one $t\ge2d$) and $\chi_{\rm hi}(t/B_*)$ (one $t\le B_*$, zero $t\ge2B_*$), each $\le1$; denote their product $\chi$. With $a$ fixed above, take $F_N(\theta)=E g(e^{-a/(2N)+i\theta})$. By (8) $\sup|F_N|\le C_{a/2}N$. The full-minus-cut signed statistic multiplied by $N$ equals the angular integral of $F_N$ against the finite or absolutely summable Fourier kernel with coefficients
\[
        (1-\chi(t))M(t),\quad M(t)=e^{-at/2}-e^{-(1-a/2)t},\quad t=m/N,quad m\ge1.
\]
The kernel decomposes into low and high tail parts. For a function $J$ extended by zero to the negative line with $J(0)=0$, integrable and with first derivative of bounded variation (including the derivative jump at zero), two finite differences bound the sample kernel by
\[
 \left|\sum_{m\ge1}J(m/N)e^{-im\theta}\right|
 \le\min\left(\sum_m |J(m/N)|,\; \frac{C\operatorname{TV}(J')}{N\|\theta/(2\pi)\|_{\mathbb T}^2}\right).
\]
Indeed the triangular-hat bound gives $\sum_m|\Delta^2 J(m/N)|\le C\operatorname{TV}(J')/N$. With $J=(1-\chi_{\rm lo})M$ the first term is $O_a(Nd^2)$ for large $N$, since $M(t)=O_a(t)$ near zero, and $\operatorname{TV}(J')=O_a(1)$. The angular $L^1$ norm of the envelope is $O_a(d)$ by splitting its inverse-square tail at the crossover. With the high-tail $J=\chi_{\rm lo}(1-\chi_{\rm hi})M$, for $B_*>2d$ the low cutoff is one throughout its support; both $N^{-1}\sum|J(m/N)|$ and $\operatorname{TV}(J')$ are $O_a(e^{-c_a B_*})$. The corresponding $L^1$ norm is $O_a(e^{-c_a B_*})$. These estimates include negative-frequency omissions and do not assume any smoothness of the trace coefficients. Thus replacing the full statistic by the compact one costs at most $C_a(d+e^{-c_a B_*})$ after normalization by $N$. Choose $d$ and $B_*$ to make this less than one. The resulting fixed nonnegative smooth window $h$ satisfies
\[
 h(t)=\chi(t)\frac{e^{-at}-e^{-t}}t,\quad \operatorname{supp}h\subset[d,2B_*],\quad
 \liminf_{N\to\infty} E_{U\sim\mathrm{Haar}}\frac1{N^2}\sum_{m\ge1}h(m/N)\Delta_m\ge1.          \tag{10}
\]
One may rescale $h$ to a bounded unit pulse without losing strict positivity. This is the **complete unselected signed Haar coincidence-contact contribution**, with exact trace removal and all possible visits, on a fixed compact positive Heisenberg band. It is not a claim about a specified original tent around $3/2$, and the sign is an ensemble expected statistic, not proved for every Haar realization. It rules out a universal theorem deleting *all* synchronized contacts in every positive compact band while preserving the Haar reference. In the actual deterministic map, only high-density and bright-count subtotals have been excised so far. The sector that remains is genuinely relevant even for the intended CUE target.

## 5. The remaining literal band comparison, without a false vanishing target

At each deterministic native level, the exact quantity to be compared with the Haar contact reference for the original pulse $w$ is
\[
 N^{-2}\sum_m w(m/N)\Delta_m=
 N^{-1}\int g(e^{-a/N+i\theta})\sum_m (m/N)w(m/N)e^{am/N-im\theta}\,\frac{d\theta}{2\pi} .
\]
The same formula holds for Haar expectation. The coefficient kernel has $L^1=O_a(1)$ for the canonical piecewise-smooth tent-square. Thus a direct route is the band-specific centered analytic difference $N^{-1}(g_{\rm native}-Eg_{\rm CUE})$ under this one fixed kernel, **not** a vanishing scalar-log criterion. Exact matrix-log conservation and the floor (1) show why a globally traceless limit can fail even in the desired reference model. Native intensity-Gram asymptotics, the scalar logarithm at the original angles, and the precise reference value for this particular tent remain open here. A comparison of the no-contact compressed trace is a separate necessary companion for the full scalar. No BGS theorem follows from this obstruction alone.
