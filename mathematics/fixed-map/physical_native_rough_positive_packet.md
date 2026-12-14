# Haar Bott current, a commutator obstruction and spectral thinning for the pinned map (BGS-TRACE-742)

**Unconditional operator result.** The original deck insertions are almost multiplicative in operator norm. Yet the two generators cannot commute to order $N^{-1}$, even with a fixed polylogarithmic loss. For $\lambda=3+\sqrt8$ and the literal fixed kick, §§T7–T9 prove
\[
 N^{-1+.025\tau/\log\lambda}
 \ll \|[D_{e_1},D_{e_2}]\|_{\rm op}
 \ll \log^2(2N)\,N^{-1+3000\tau/(\log\lambda+3000\tau)} .
\]
The mechanism is the contrast between the Bott current paired with a positive quantization, which sees Haar measure, and the normalized trace state, which sees the smoothed preimage of physical area. The quantization in §T5 also yields the unconditional spectral selection inequality (T2). Its interpretation as concentration of the band on a small exceptional set requires the additional hypothesis in (T3); it is not an evaluation of the band.

**14 December 2026. Scoped analytic proof.** Use the literal fixed kick $\tau=10^{-80}$, zero boundary phase and odd $N$. The operator estimate and the quantitative thinning inequality below are unconditional. Their implication under a *hypothetical* upper bound on the signed critical-blank mass does not establish that bound, a limiting law, or any scarcity of exceptional spectral clusters. No changes of dimension, time band, phases or normalization are made when energy is assigned to a subset of eigenvalue labels.

## T1. Statement

Use [the unmarked deck test](physical_native_unmarked_deck_planck_test.md), including its $E_{\rho,N}$, $w_m=16(1-4|m/N-3/2|)_+^2$, $I_N=[5N/4,7N/4]\cap\mathbb Z$, $R=R_N=\lfloor N^{.001}\rfloor$, and $\kappa=10^{-4}d^2/(8\log\lambda)>0$. Fix $\rho>0$. For eigenvalues $e(x_j/N)$ of $U=U_N$ listed with multiplicity, write
\[
 V_N(S)=\sum_{m\in I_N}w_m
 \left|N^{-1}\sum_{j\in S}e(mx_j/N)\right|^2,\qquad
 V_N=V_N(\{1,\ldots,N\}),\qquad e(x)=e^{2\pi i x}.
\]
Let $D_b=D_{N,b}=C_N(e(b\cdot x))=\Omega_b B_{N,Jb}$ on the pinned fibre, with seam as in [J8–J9](physical_native_midpoint_holonomy_complement.md). Put $\lambda=3+\sqrt8$, $M_0=\lambda e^{3000\tau}$, and $a=\log\lambda/\log M_0>1-10^{-75}$. Then, **in operator norm**, for every $b,c\in\mathbb Z^2$,
\[
 \|D_bD_c-D_{b+c}\|_{\rm op}
       \ll |b|_1|c|_1 \log^2(2N)\,N^{-a}.                 \tag{T1}
\]
In particular this is $O(N^{-.99})$ throughout the square $|b|_\infty,|c|_\infty\le R$. This is not inferred from a normalized Hilbert–Schmidt symbol error.

For some fixed $\delta>0$ there is a set $A_N$ of **actual eigenvalue labels** such that
\[
 \begin{split}
 |A_N|&\ll N^{1-\delta},\\
 V_N(A_N^c)&\ll_{\rho} N^{-\kappa}(E_{\rho,N}+4)+N^{-\delta}.
 \end{split}                                                       \tag{T2}
\]
All inequalities are for sufficiently large $N$; in particular $E_{\rho,N}+4>0$ by (D2). Thus on any subsequence where $E_{\rho,N}=o(N^\kappa)$,
\[
 V_N(A_N^c)=o(1),\qquad
 \left|\sqrt{V_N}-\sqrt{V_N(A_N)}\right|=o(1).                    \tag{T3}
\]
The second conclusion is the reverse triangle inequality for the weighted **clock vectors**. It does not discard their cross term by assuming positivity. If $V_N$ is bounded, $V_N=V_N(A_N)+o(1)$ then follows. The exceptional set can be dropped without changing any subsequential weak limit of the uniformly translated local process: on each compact window of length $L_0$, the expected number of removed labels including periodic copies is $L_0|A_N|/N$.

The proof first constructs a genuine positive contraction with nearly full trace using (T1). This is essential: a small mean square of diagonal errors alone does not make the purported retention probabilities lie in $[0,1]$.

## T2. A finite Weyl commutator seminorm

Use the ordinary integer Weyl convention $W_v$ for frequency $v=(k,l)$ (thus the position-shift index is $l$). In the conventions of [J1–J3](physical_native_midpoint_holonomy.md) the raw modular Weyl is $(-1)^{v_1v_2}W_v$; reserve $D_b$ here for the entire deck insertion, not that raw Weyl. Write
\[
 W_vW_w=e(-\sigma(v,w)/(2N))W_{v+w},\quad \sigma(v,w)=v^tJw,\quad
 J(q,p)=(p,-q).
\]
In particular $\|[W_v,W_w]\|\le 2\pi |v|_1|w|_1/N$. All unqualified operator norms henceforth are operator norms. Put
\[
 {\cal L}(X)=\max_{j=1,2}p_j^{-1}\|[W_{e_j},X]\|,
 \qquad (p_1,p_2)=(1,1/\sqrt2).
\]
The estimate $\|[W_v,X]\|\le (p_1|v_1|+p_2|v_2|){\cal L}(X)\le |v|_1{\cal L}(X)$ follows by writing each integer Weyl as a product of generators and their inverses times a scalar. The seminorm obeys the usual product rule inequality.

Write $G_\xi=\mathrm{Op}_N(g(\cdot+J\xi/N))$, $G=G_0$, $K_s=e^{iNsG}$ and $U=K_\tau M$. For the literal finite symbol, $\sum_v|\widehat g_v|<2$ and $|v|_1\le11$ on its support, as in J11. For $Y(s)=K_s X K_s^*$ and $W=W_{e_j}$,
\[
 \partial_s[W,Y]=iN[G,[W,Y]]+iN[[W,G],Y].
\]
The first summand propagates by an operator-norm isometry. In the second, $[W,G]$ is a sum of Weyls $W_{v+e_j}$ with coefficients bounded by $2\pi|v|_1|\widehat g_v|/N$. Hence $N\|[[W,G],Y]\|\le 2000{\cal L}(Y)$ since $2\pi\cdot 11\cdot 12\cdot2<2000$. Dividing by $p_j$ raises this constant to at most $3000$. Duhamel and Gronwall in either time direction give
\[
 {\cal L}(K_s X K_s^*)\le e^{3000|s|}{\cal L}(X).
\]
The bare action $M W_v M^*=W_{Tv}$ has $T=L^{-t}=\left(\begin{smallmatrix}3&2\\4&3\end{smallmatrix}\right)$; the matrices of absolute values of $T$ and $T^{-1}$ are both $T$, and $p^t T=\lambda p^t$ with $p$ the column of weights above. Pulling the tested generators back by the inverse bare conjugation therefore costs at most $\lambda$ in either direction. Thus the forward conjugation, bare then kick, and the inverse one, inverse kick then inverse bare, cost at most $M_0$ each. In particular
\[
 {\cal L}(U^{-t}XU^t)\le M_0^{|t|}{\cal L}(X)\qquad(t\in\mathbb Z). \tag{T4}
\]

## T3. One translated interaction

For $0\le s\le\tau$ use the **right** generator
\[
 Z_\xi(s)=e^{iNsG_\xi}K_s^*,\qquad
 Z_\xi'(s)=iZ_\xi(s)\,H_\xi(s),\qquad
 H_\xi(s)=N K_s(G_\xi-G)K_s^* .
\]
Every $H_\xi$ is self-adjoint. The two finite-difference estimates
\[
 \begin{split}
 N\left|\widehat g_v\big(e(v\cdot J\xi/N)-1\big)\right|
     &\le 2\pi|\widehat g_v|\,|v|_1|\xi|_1,\\
 N\left|\widehat g_v\big(e(v\cdot J\xi/N)-1\big)
                         \big(e(v\cdot J\eta/N)-1\big)\right|
     &\le (2\pi)^2|\widehat g_v|\,|v|_1^2|\xi|_1|\eta|_1/N
 \end{split}
\]
give, writing $|\xi|=|\xi|_1$,
\[
 \begin{split}
 \|H_\xi\|&\ll|\xi|,& {\cal L}(H_\xi)&\ll|\xi|/N,&
 \|[X,H_\xi]\|&\ll|\xi|{\cal L}(X),\\
 \|H_{\xi+\eta}-H_\xi-H_\eta\|&\ll|\xi||\eta|/N .
 \end{split}
\]
For the second bound conjugate $N(G_\xi-G)$ by $K_s$ using T2; for the third pull $X$ back by $K_s^*$ and expand the same finite sum. Commuting $X$ into the right-generator equation gives $[X,Z_\xi]'=i[X,Z_\xi]H_\xi+iZ_\xi[X,H_\xi]$. Its homogeneous evolution is isometric. Thus, also using $X=W_{e_j}$ with the sharper bound $\mathcal L(H_\xi)$,
\[
 \|Z_\xi-I\|\ll|\xi|,\quad
 {\cal L}(Z_\xi)\ll|\xi|/N,\quad
 \|[X,Z_\xi]\|\ll|\xi|{\cal L}(X).                                \tag{T5}
\]
The right generator of $Z_\xi Z_\eta$ is $Z_\eta^*H_\xi Z_\eta+H_\eta$. Its difference from $H_{\xi+\eta}$ is $O(|\xi||\eta|/N)$ using (T5) with $X=H_\xi(s)$ at that fixed time. Duhamel between the two unitary evolutions starting at $I$ gives
\[
           \|Z_\xi Z_\eta-Z_{\xi+\eta}\|\ll|\xi||\eta|/N.          \tag{T6}
\]
All estimates hold at $s=\tau$, which is implicit below.

## T4. Seam, chronological order and almost multiplicativity

Put $d_b=-b$ (the profile parameter in J2, not the scalar bias $d$). With real stable and unstable projections of $T$ let
\[
 \theta_{t,b}=\begin{cases}T^tP_u d_b,&t<0,\\-T^tP_s d_b,&t\ge0,\end{cases}
 \qquad \xi_{t,b}=\theta_{t,b}-b\,{\bf1}_{t=0}.
\]
These profiles are linear in $b$ and $|\xi_{t,b}|\le C|b|\lambda^{-|t|}$. Define
\[
 \begin{split}
 \omega_b&=e\big(\sigma(\theta_{0,b},T\theta_{-1,b})/(2N)\big),\\
 X_{t,b}&=W_b^{{\bf1}_{t=0}}Z_{\xi_{t,b}},\qquad
 Y_{t,b}=U^{-t}X_{t,b}U^t,\qquad
 D_b=\omega_b\prod_{t\in\mathbb Z}^{\leftarrow}Y_{t,b}.          \tag{T7}
 \end{split}
\]
Larger times are on the left. To verify (T7), J3 at zero has
$e^{iN\tau G_{\theta_{0,b}}}(-1)^{b_1b_2}W_b K_\tau^*$.
Since $W_b W_v W_b^*=e((Jb)\cdot v/N)W_v$, this equals
$(-1)^{b_1b_2}W_b Z_{\theta_{0,b}-b}$. The sign cancels the one in $\Omega_b=(-1)^{b_1b_2}\omega_b$, leaving exactly (T7). The phase argument is a real quadratic form divided by $N$, so
$|\omega_b\omega_c-\omega_{b+c}|\ll |b||c|/N$.
In particular $D_0=I$. These identities retain the actual seam, not just the modulus of an insertion.

For $t\ne0$, (T5)–(T6) give
\[
 \begin{split}
 \|X_{t,b}-I\|&\ll |b|\lambda^{-|t|},&
 {\cal L}(X_{t,b})&\ll |b|\lambda^{-|t|}/N,\\
 \|[Q,X_{t,b}]\|&\ll |b|\lambda^{-|t|}{\cal L}(Q),&
 \|X_{t,b}X_{t,c}-X_{t,b+c}\|&\ll |b||c|\lambda^{-2|t|}/N.
 \end{split}                                                       \tag{T8}
\]
They hold also at $t=0$: use $\|W_b-I\|\le 2|b|$ for integer $b$, the Weyl commutator and the seminorm rule. For the last bound at zero, commute $Z_{\xi_{0,b}}$ past $W_c$ at cost $O(|b||c|/N)$ by (T5); multiply $W_bW_c$ at the same cost in phase, then use (T6) and linearity of $\xi$.

By (T4) and (T8), conjugating a cross commutator by $U^i$ gives
\[
 \|[Y_{i,b},Y_{j,c}]\|\ll |b||c|\lambda^{-|i|-|j|}
                        M_0^{|i-j|}/N.
\]
There is also the bound twice the product of the distances from $I$. Grouping by $n=|i|+|j|$, we get
\[
 \sum_{i,j}\|[Y_{i,b},Y_{j,c}]\|
 \ll |b||c|\sum_{n\ge0}(n+1)\lambda^{-n}\min(1,M_0^n/N)
 \ll |b||c|\log^2(2N)N^{-a}.                                     \tag{T9}
\]
Indeed up to $\lfloor\log_{M_0} N\rfloor$ the factor after $n+1$ is at most $N^{-a}$, and thereafter use a geometric sum.

First truncate both products to $-k\le t\le k$. In the product for $b$ followed by the one for $c$, move each $c$ factor in decreasing order of time past the $b$ factors of strictly lower time to pair it on the right of the factor of equal time. Each swap costs at most the corresponding commutator in (T9), without amplification since all factors are unitary. Replace the resulting adjacent pairs by $Y_{t,b+c}$ using the last estimate of (T8) conjugated by $U^{-t}$; the sum of those costs is $O(|b||c|/N)$. Include the seam phase difference. The products converge in norm as $k\to\infty$ for each $b,c,N$ by (T8). This proves (T1) uniformly, including modes outside the growing square.

## T5. A positive quantization for bounded tests

For any measurable $f:\mathbb T^2\to[0,1]$, take $Q=\{0,\ldots,R\}^2$ and
\[
 B(x)=|Q|^{-1/2}\sum_{b\in Q} e(-b\cdot x)D_b,\qquad
 P(f)=\int_{\mathbb T^2} f(x)B(x)^*B(x)\,dx .
\]
Here $dx$ is normalized Haar measure. Since $\int B^*B=I$ exactly, $0\le P(f)\le I$. If $g_f$ is the convolution of $f$ with the product Fejér kernels of degree $R$ and mass one, then
\[
 \begin{split}
 P(f)&=|Q|^{-1}\sum_{b,c\in Q}\widehat f(c-b)D_b^*D_c,\\
 C_N(g_f)&=|Q|^{-1}\sum_{b,c\in Q}\widehat f(c-b)D_{c-b},\\
 \|P(f)-C_N(g_f)\|&\ll (R+1)^2 N^{-.99}\ll N^{-.988}.           \tag{T10}
 \end{split}
\]
The second line counts pairs of each difference; the error uses $\|D_b^*D_c-D_{c-b}\|=\|D_c-D_bD_{c-b}\|$ and (T1), not an asserted equality $D_b^*=D_{-b}$. All terms have the displayed order and the convention $\widehat f(v)=\int f(x)e(-v\cdot x)\,dx$.

Now choose $f=f_N$ to be the cutoff of the Birkhoff average in D7, so $g_f=g_N$ in (D9). Specifically for $Y(x)=\operatorname{Re}(\zeta e(b_*\cdot x))$ of mean $d>0$ under $\nu=(H^{-1})_*dz$, let $S_n=n^{-1}\sum_{j=0}^{n-1}Y\circ L^j$, $n=\lfloor10^{-4}\log_\lambda N\rfloor$. Use $f_N=F_0(S_n)$ for the fixed $[0,1]$-valued Lipschitz cutoff zero at and below $d/2$, one at and above $3d/4$. The two estimates inherited from D7–D8 are
\[
 \begin{split}
 \sum_b|\widehat g_N(b)|^2&\le e^{-nd^2/8}\ll N^{-\kappa},\\
 \left\|C_N(g_N)-\mathrm{Op}_N^\square(g_N\circ H^{-1})\right\|_\tau
    &\ll R N^{-.009}\ll N^{-.008}.                               \tag{T11}
 \end{split}
\]
Here $\|\cdot\|_\tau$ is the normalized Hilbert–Schmidt norm, the second line follows from (D10) by Fourier Cauchy, and the trace of the centered square quantization is exactly the zeroth Fourier coefficient. These estimates concern the original, not a modified, quantization. In particular, with $\tau_N=\mathrm{Tr}/N$,
\[
 0\le q_N:=\tau_N(I-P(f_N))
       \le \nu\{S_n\le 3d/4\}+O(N^{-.0008}).                       \tag{T12}
\]
Indeed the Fejér convolution has uniform error $O(\lambda^n\log(2R)/R)=O(N^{-.0008})$ by D7. Ergodicity alone gives $q_N=o(1)$, sufficient for the version with $o(N)$ omitted labels.

### Polynomial defect from the already used Gibbs coding

The stronger assertion $q_N\ll N^{-\delta}$ follows from the same [Gibbs and pressure inputs](weighted_periodic_equidistribution.md), §§1–3, as the area identification. Here are the details to avoid requiring any rate in the ergodic theorem, or any differentiability of $H$. Use the coding there for $G_{\rm cl}=F^{-1}$ with equilibrium potential $u$ on the mixing two-sided subshift, $P_{\rm top}(u)=0$, symbolic Gibbs measure $\mu$, and $\pi_*\mu=dz$. The distribution of the forward $F$ sum under area equals that of the $G_{\rm cl}$ sum by stationarity and reversing the order of the block. Pulling through $H$ and the coding thus gives the distribution of $n S_n$ under $\nu$ as that of the forward sum of $Y\circ H^{-1}\circ\pi$ under $\mu$.

Approximate this continuous symbolic test uniformly within $d/32$ by a locally constant $Y_0$. Its mean is at least $31d/32$ and the event in (T12) implies that its average is at most $25d/32$. By pressure differentiation (the cited §2, Proposition 4.10) at zero in the direction $-Y_0$, for some fixed $t>0$,
\[
                 P_{\rm top}(u-tY_0)\le -7td/8.
\]
The Gibbs cylinder inequalities (the cited §2, Proposition 3.2 and Theorem 3.5) for $u$ and $u-tY_0$ imply
\[
 \int\exp\left(-t\sum_{j<n}Y_0\circ\sigma_{\rm sh}^j\right)d\mu
 \le C_t\exp\big(nP_{\rm top}(u-tY_0)\big).
\]
Indeed on each $[0,n-1]$ cylinder the sums of the Hölder potentials have uniformly bounded distortion, by summing distance to the nearer endpoint geometrically. Multiply the upper cylinder estimate for $u$ by the test exponential, compare to the lower cylinder estimate for $u-tY_0$, and sum over the latter probability measure. Here $\sigma_{\rm sh}$ is the symbolic shift. Exponential Markov now gives $\nu\{S_n\le 3d/4\}\le C_t e^{-3tdn/32}$. Thus one may take
\[
              \delta=\min\!\left(.0008,\frac{3td\,10^{-4}}{32\log\lambda}\right)>0.      \tag{T13}
\]
This choice is existential, not an effective numerical threshold for the tiny fixed kick.

## T6. Deterministic thinning at the original clocks

Write $\mathfrak V(X)=\sum_{m\in I_N}w_m|\tau_N(XU^m)|^2$. The zeroth mode is included in (D8): for a nonnegative sequence $\mathcal E_N=E_{\rho,N}+8/3+o(1)$ there holds
\[
 \sum_{|b|_\infty\le R}\mathfrak V(D_b)\le 2\rho^{-2}\mathcal E_N .
\]
By weighted Cauchy and (T11),
\[
 \sqrt{\mathfrak V(C_N(g_N))}\ll_\rho N^{-\kappa/2}\sqrt{\mathcal E_N}.
\]
For $P=P(f_N)$ the error in replacing this clock vector is at most
\[
 \sqrt{\mathfrak V(P-C_N(g_N))}
 \le\Big(\sum_m w_m\Big)^{1/2}\|P-C_N(g_N)\|
 \ll \sqrt N(R+1)^4N^{-a}\log^2(2N)=o(N^{-\delta/2})            \tag{T14}
\]
by the unsimplified (T1) and the first two lines of (T10). The factor $\sqrt N$ is important; a general $o(1)$ symbol approximation would not suffice.

In any orthonormal eigenbasis $\psi_j$ of $U$, including in degenerate eigenspaces, put $p_j=\langle\psi_j,P\psi_j\rangle\in[0,1]$. Retain label $j$ independently with probability $p_j$, and let $A$ be the omitted set. This is a probabilistic existence argument about subsets of the original spectrum, not an assumption that its levels are random. The two expectations are
\[
 \mathbb E|A|=N q_N,\qquad
 \mathbb E V_N(A^c)=\mathfrak V(P)+\frac{\sum_m w_m}{N^2}
                       \sum_j p_j(1-p_j)\le\mathfrak V(P)+C q_N .
\]
The second identity follows by expanding each squared clock: its mean amplitude is $\tau_N(PU^m)$ and the diagonal variance is $N^{-2}\sum_j p_j(1-p_j)$. By Markov, a deterministic realization has both quantities at most four times their respective expectations (if an expectation is zero the conclusion holds almost surely). In particular,
\[
 \sqrt{V_N(A_N^c)}
 \ll_\rho N^{-\kappa/2}\sqrt{\mathcal E_N}
       +\sqrt{q_N}+\sqrt N(R+1)^4N^{-a}\log^2(2N).                 \tag{T15}
\]
This proves (T2)–(T3). The same labels work simultaneously for every nonnegative subweight bounded by a fixed multiple of the canonical weights, since the energy of the retained labels is monotone in the weights. With ergodicity alone the same proof gives $|A_N|=o(N)$ and (T3).

Under $E_{\rho,N}=o(N^\kappa)$, a subsequence with $V_N\ge c>0$ would therefore have polynomial crowding among the exceptional labels themselves. Indeed divide the unfolded circle into $N$ unit cells and let $a_j$ count omitted labels there. Then
\[
             V_N(A_N)\ll N^{-1}\sum_{j=0}^{N-1}a_j^2.
\]
To see this, the normalized kernel $N^{-1}\sum_m w_m e(ms/N)$ is bounded by $C/(1+\mathrm{dist}(s,N\mathbb Z)^2)$ from (S3) in [the signed plateau comparison](physical_native_plateau_unsigned_barrier.md), or by taking two discrete differences of $w_m$. Replace distance by cyclic cell distance up to an absolute constant in the bound, then sum using $2a_j a_k\le a_j^2+a_k^2$. By (T2)–(T3), $\sum a_j^2\gg N$ while $\sum a_j\ll N^{1-\delta}$, so $\max_j a_j\gg N^\delta$. In fact cells with $a_j\le N^{\delta/2}$ contribute $o(N)$ to that squared sum. This is a necessary concentration **if both hypotheses hold**, not an unconditional assertion of it. The known logarithmic spectral occupancy ceiling does not exclude these polynomial clusters. Nor does insensitivity of a weak local law to deleting $o(N)$ labels justify dropping those labels from the full quadratic statistic.

## T7. Bott charge and a cyclic trace identity

The remaining sections use only §§T1–T5 and [the winding test and its physical symbol estimates](physical_native_unmarked_deck_planck_test.md), not the small-mass hypothesis in §T6. Every result here is unconditional. In particular none assumes small signed mass, eigenangle estimates, or a limit process. Trace without subscript is **ordinary**, $\tau_N=\mathrm{Tr}/N$, and $\|X\|_{p,\tau}=(\tau_N|X|^p)^{1/p}$, with operator norm at $p=\infty$.

Set
\[
 A=D_{e_1},\qquad B=D_{e_2},\qquad
 Y=ABA^*B^*-I=[A,B]A^*B^*,\qquad
 \Delta=C_0 \log^2(2N)N^{-a},\quad
 a=\frac{\log\lambda}{\log\lambda+3000\tau}.
\]
Take $C_0$ sufficiently large for (T1), so $\|Y\|\le2\Delta$. The same bound holds uniformly if the kick time in the operators is replaced by any $t\in[0,\tau]$ with the exponent still defined using the upper endpoint. Indeed (T4) uses at most $M_0$, (T5)–(T6) are uniform, and (T8) gives summable uniform tails in the two-sided products. For each fixed $N$, the generators are therefore norm-continuous along this path.

For all sufficiently large $N$, $\|Y(t)\|<1/2$ throughout. Then the trace of the principal logarithm of $I+Y(t)$ is continuous and belongs to $2\pi i\mathbb Z$: the determinant of the multiplicative commutator is one. At time zero the generators are scalar phases times the ordinary Weyls by (T7), so
$ABA^*B^*=e(-1/N)I$ by $\sigma(e_1,e_2)=1$. The principal trace logarithm is thus $-2\pi i$ and is constant on this path. Taking the power series gives
\[
              \mathrm{Tr}\,Y=-2\pi i+O(N\Delta^2).                 \tag{B1}
\]
Only the fixed endpoint is used in the assertions below.

For every nonzero $b=(k,l)\in\mathbb Z^2$,
\[
        |\mathrm{Tr}(D_bY)|\ll N(1+|b|_1)^2\Delta^2 .             \tag{B2}
\]
First, (T1) implies $\|D_b-A^kB^l\|\ll |b|_1^2\Delta$. To see this, walk from zero along signed coordinate steps, the first axis before the second. At $v$ the positive step $e_j$ costs at most $|v|_1\Delta$ in replacing $D_{v+e_j}$ by $D_vD_{e_j}$. The negative step costs at most $|v-e_j|_1\Delta$ in replacing $D_{v-e_j}$ by $D_vD_{e_j}^*$, using (T1) from $v-e_j$ to $v$. The sum gives the claim. Multiplying the error by $Y$ and taking trace costs $O(N|b|_1^2\Delta^2)$.

For any integers $r,s$, telescoping positive and inverse powers gives
$\|[A^r,B^s]\|\le |rs|\,\|[A,B]\|$.
For $k\ne0$ use
\[
   0=\mathrm{Tr}\big([A^k,B]B^{l-1}\big),\qquad
   [A^k,B]=
   \begin{cases}
    \displaystyle\sum_{r=0}^{k-1} A^r[A,B]A^{k-1-r}, & k>0,\\
    \displaystyle-\sum_{r=k}^{-1} A^r[A,B]A^{k-1-r}, & k<0 .
   \end{cases}
\]
After cycling $[A,B]$ to the front, each unsigned trace term differs from
$\mathrm{Tr}([A,B]A^{k-1}B^{l-1})$
by at most $N|r(l-1)|\|[A,B]\|^2$, by exchanging $B^{l-1}$ and $A^r$. Divide by $|k|$ to obtain a bound $O(N(1+|b|_1)^2\Delta^2)$ for this common term. If $k=0$ and $l\ne0$, use
$0=\mathrm{Tr}([A,B^l]A^{k-1})$.
Expand with $B^r[A,B]B^{l-1-r}$ for $0\le r<l$ when $l>0$, and their negatives for $l\le r<0$ when $l<0$. After cycling, exchange $B^{l-1-r}$ and $A^{k-1}$ at cost at most $N|(l-1-r)(k-1)|\|[A,B]\|^2$ per term. This gives the same conclusion. Finally,
\[
 \mathrm{Tr}(A^kB^lY)=\mathrm{Tr}([A,B]A^*B^* A^kB^l)
 =\mathrm{Tr}([A,B]A^{k-1}B^{l-1})+O(N|k|\|[A,B]\|^2),
\]
proving (B2) without a positivity assumption on $Y$.

## T8. The current sees Haar, whereas the state sees smoothed physical area

Let $P(f)$ be the positive operator of T5 with $R=\lfloor N^{.001}\rfloor$. Uniformly over all measurable $0\le f\le1$, including $N$-dependent tests,
\[
 \boxed{\quad
 \mathrm{Tr}(P(f)Y)=-2\pi i\int_{\mathbb T^2}f\,dx
                  +O\big(N(R+1)^4\Delta^2\big).\quad}              \tag{B3}
\]
Indeed (T10) and (T1) give $\|P(f)-C_N(g_f)\|\ll (R+1)^4\Delta$ before simplifying exponents. Pair this error with $Y$ at cost at most $2N\Delta$ times that norm. Use (B1) for the zeroth coefficient $\widehat g_f(0)=\int f\,dx$, and sum (B2) over the other $O((R+1)^2)$ coefficients of modulus at most one. The total error in (B3) is $O(N^{-.99})$. This is a complex trace pairing, not the assertion that $Y$ defines a positive measure.

Separately, by (D10) and Fourier Cauchy as in (T11), uniformly for the same tests,
\[
 \tau_N(P(f))=\int_{\mathbb T^2}g_f\,d\nu+O(N^{-.008}),\qquad
               \nu=(H^{-1})_*dz,                                  \tag{B4}
\]
where $g_f$ is the product Fejér smoothing from T5. Here $\sum |\widehat g_f|\ll R+1$ by Parseval, so no regularity of $f$ is needed in (B4). The Haar measure in (B3) and the smoothed physical-area law in (B4) are different.

Apply (B3) to the cutoff $f_N$ in T5. Its Haar integral is $o(1)$ by (T11) at frequency zero. Equations (B1), (T12) and (T13) show
\[
      \mathrm{Tr}((I-P(f_N))Y)=-2\pi i+o(1),\qquad
      0\le\tau_N(I-P(f_N))\ll N^{-\delta}.
\]
For $1<p\le\infty$, let $p'$ be the dual exponent. Since $0\le I-P(f_N)\le I$, normalized Schatten Hölder implies
\[
 \boxed{\quad
 \|[A,B]\|_{p,\tau}=\|Y\|_{p,\tau}
            \gg_p N^{-1+\delta(1-1/p)}.\quad}                     \tag{B5}
\]
Indeed $\|I-P(f_N)\|_{p',\tau}\le(\tau_N(I-P(f_N)))^{1/p'}$ and the normalized pairing has modulus asymptotic to $2\pi/N$. This uses the Gibbs rate in T5. The next operator-norm bound does not need that rate.

## T9. A stronger operator-norm obstruction from one actual fixed point

Let $\lambda_0$ be the expanding multiplier of the physical $F$ at $0$, where
$F=\Phi_g^{-\tau/(2\pi)}L$. As in [the fixed-point calculation in §D7](physical_native_unmarked_deck_planck_test.md), the fixed point has $g_{pp}=g_{qp}=0$ and $g_{qq}=-156.848\pi^2$, and hence
\[
 \lambda_0+\lambda_0^{-1}=6+313.696\pi\tau.
\]
In particular $\lambda_1=\lambda e^{50\tau}$ satisfies $\lambda<\lambda_1<\lambda_0$. For example, the derivative of $\lambda e^s+\lambda^{-1}e^{-s}$ is less than 7 for $0\le s\le50\tau$, while $350<313.696\pi$.

Put $y=H^{-1}(0)$ and $\gamma_1=\log\lambda_1/\log\lambda$. Then for small $r>0$,
\[
                   \nu(B_r(y))\ll r^{2\gamma_1}.                   \tag{B6}
\]
In fact $Ly=y$. For $n=\lfloor\log_\lambda(c/r)\rfloor$ all points of $B_r(y)$ stay within $C_L c$ of $y$ under $L^j$ for $|j|\le n$. Choose $c>0$ sufficiently small using continuity of $H$, so their images under $H$ stay in a fixed physical chart at $0$ under $F^j$ on this whole two-sided interval. In smooth local coordinates straightening the two transverse local invariant curves, $F$ has unstable coordinate $u'=a_+(u,s)u$ and $F^{-1}$ has stable coordinate $s'=a_-(u,s)s$, with both factors equal to $\lambda_0$ at zero. This follows from invariance and division along the coordinate axes; shrink the chart so the expressions hold and both factors exceed $\lambda_1$. The forward $n$ iterates force $|u|\ll\lambda_1^{-n}$ and the backward $n$ iterates force $|s|\ll\lambda_1^{-n}$. Bounded chart Jacobian gives area $O(\lambda_1^{-2n})$ as claimed. This argument does not require $H$ to preserve volume or be differentiable.

Take $r=N^{-.00025}$ and $f(x)=(1-\mathrm{dist}(x,y)/r)_+$ in the flat torus metric. Then $0\le f\le1$, $\int f\,dx\asymp r^2$, and
$\|g_f-f\|_\infty\ll r^{-1}\log(2R)/R$ by the Fejér first moment. This is $O(N^{-.00075}\log(2N))=o(r^{2\gamma_1})$, since $\gamma_1=1+50\tau/\log\lambda<1.1$. The errors in (B3) and (B4) are also negligible. Thus
\[
 |\mathrm{Tr}(P(f)Y)|\gg r^2,\qquad
 0\le\tau_N(P(f))\ll r^{2\gamma_1}.
\]
Use positivity of $P(f)$ to bound the first quantity by $N\tau_N(P(f))\|Y\|$. Combined with (T1), this proves
\[
 \boxed{
 N^{-1+\frac{.025}{\log\lambda}\tau}
     \ \ll\ \|[D_{e_1},D_{e_2}]\|_{\rm op}
     \ \ll\ \log^2(2N)\,N^{-1+\frac{3000\tau}{\log\lambda+3000\tau}} .
 }                                                                \tag{B7}
\]
The lower exponent increment is $.0005(\gamma_1-1)=.025\tau/\log\lambda$. Both estimates refer to the same fixed pair of physical insertions. Constants may depend on the literal map; the lower bound is asymptotic, not a prediction for numerically accessible dimensions. In particular an $O(N^{-1})$ operator commutator, even with a fixed polylogarithmic loss, is impossible. Nothing here computes the optimal exponent or the unmarked plateau.

## Finite controls

The [replay record](../../evidence/research/20261214_positive_packet/README.md) distinguishes the exact Fejér, signed-power and sampling tests from the finite 180-digit diagnostic with truncated interaction products. In particular the latter uses an explicit short profile, not a bound on the infinite product tail. Neither computation assumes or tests a small asymptotic winding sum.
