# Fixed-map spectral statistics: exact reductions and the remaining estimate

**Collective-diffusion continuation claim:** `BGS-FM-019`.

**Claim IDs:** `BGS-FM-005`, `BGS-FM-006`, `BGS-FM-007`, `BGS-FM-008`, `BGS-FM-009`, `BGS-FM-010`, `BGS-FM-011`, `BGS-FM-012`, `BGS-RES-005`, `BGS-RES-006`, `BGS-RES-007`, `BGS-LOOP-001`, `BGS-TRACE-005`, `BGS-TRACE-007`, `BGS-TRACE-008`, `BGS-CUE-001`, `BGS-FLOW-001`, `BGS-FLOW-002`, `BGS-FLOW-003`, `BGS-FLOW-004`, `BGS-FLOW-005`, `BGS-FLOW-006`, `BGS-FLOW-007`, `BGS-FLOW-008`, `BGS-FLOW-009`, `BGS-FLOW-010`, `BGS-FLOW-011`, `BGS-FLOW-012`, `BGS-FLOW-013`, `BGS-FLOW-014`, `BGS-FLOW-015`, `BGS-FLOW-016`, `BGS-FLOW-017`, `BGS-FLOW-018`, `BGS-FLOW-019`, `BGS-FLOW-020`, `BGS-FLOW-021`, `BGS-FM-018`, `BGS-FM-017`, `BGS-FM-013`, `BGS-FM-016`, `BGS-TRACE-013`, `BGS-TRACE-010`, `BGS-TRACE-011`, `BGS-BGS-001`

**Status, 6 October 2026.** The fixed-map BGS target is open. This chapter
consolidates the recovered research, states the deterministic all-order
criterion and proves its auxiliary original-chain version. The
[supplement](../../supplement/fixed_map/README.md) contains full derivations,
programs, finite certificates and dated audits. External priority is not
claimed. Formalization covers only explicitly stated algebraic kernels.

## The unchanged target

For odd $N\ge3$, use raw modular Weyl operators

$$
(T_N(a,b)\psi)(x)=e_N\bigl(b(x+2^{-1}a)\bigr)\psi(x+a),
\qquad e_N(t)=\exp(2\pi i t/N),
$$

with modular inverses. Let $S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)$ and

$$
(M_N)_{xy}=N^{-1/2}e_N\bigl(-8^{-1}(3x^2-2xy+3y^2)\bigr),
\qquad U_N=\exp(i\tau N A_N)M_N,\quad \tau=10^{-80}.
$$

Here $A_N$ quantizes $f-1/10$ using $e^{2\pi i(kq+lp)}\mapsto T_N(l,k)$,
where

$$
\begin{split}
r(q)&=(1-\cos14\pi q)(1+\cos2\pi q),\\
f(q,p)&=\cos14\pi q+\frac{r(q)}{10}
 +\frac{r(q)\sin2\pi q}{100}
 +\frac{r(q)\cos(2\pi p-\alpha_0)}{100},\\
e^{i\alpha_0}&=(-3+4i)/5.
\end{split}
$$

Centering changes only a common spectral rotation. The
[exact midpoint dictionary and ordering](fixed_map_path_model.md) identify
the same matrices in the ordinary Weyl convention. Neither an auxiliary
coupling average nor independent phases replace this fixed family.

[The fixed-model target](../../record/remaining_breakthrough_task_20261021.md)
is the bulk \(\mathrm{Sine}_2\) law of the **full** unfolded spectrum
after one uniform common origin, along all odd dimensions. Exact symmetry
findings constrain possible explanations; they are not assumptions about
an ensemble or a prescription to discard eigenvalues. The full signed
trace comparison and the mixed-loop criterion below are sufficient
routes to this target, not statements that it is already known.

Writing $p_m=\operatorname{Tr}U_N^m$, the pair target can be expressed as

$$
L_N(s):=N^{-2}\sum_{m\ge1}e^{-2sm/N}|p_m|^2
 \longrightarrow \frac{1-e^{-2s}}{4s^2},\qquad s>0.
$$

The [determinant-ratio reduction](../../supplement/fixed_map/weighted-secular/determinant_boundary.md)
proves equivalence with all compact weighted pair tests, with an explicit
positive-definite tail bound. No estimate establishing this limit for the
displayed $U_N$ has been obtained. All-order universality needs more than
this pair target.

## An exact adjoint-resolvent form of the pair target

**Claim ID:** `BGS-RES-006`. This identity is finite-dimensional and holds
for every unitary $N\times N$ matrix, not just the frozen family. On the
Hilbert--Schmidt space $M_N(\mathbb C)$ define

$$
\mathcal U_N(X)=U_N XU_N^*,\qquad
\mathcal D_N=\frac{N^2}{4}\left(2I-\mathcal U_N-\mathcal U_N^*\right),\qquad
T_N(s)=\frac1N\operatorname{Tr}_{HS}(\mathcal D_N+s^2I)^{-1}.
$$

The map $\mathcal U_N$ is unitary on Hilbert--Schmidt space, so
$\mathcal D_N\ge0$. If $e^{i\theta_j}$ are the eigenvalues of $U_N$, the
matrix units in its eigenbasis diagonalize $\mathcal D_N$, with eigenvalues
$N^2\sin^2((\theta_j-\theta_k)/2)$. Summing the Poisson series with
$q=e^{-2s/N}$ gives the exact identity

$$
1+2L_N(s)=N\sinh(s/N)\cosh(s/N)\,T_N\!\left(N\sinh(s/N)\right).
$$

For every unitary spectrum and every $s>0$ one also has the uniform comparison

$$
0\le \frac{1+2L_N(s)}{s}-T_N(s)
\le \frac{2}{3N}\cosh(2s/N).                         \tag{R1}
$$

To see the sign and the error, set $a=s/N$ and
$y_{jk}=N^2\sin^2((\theta_j-\theta_k)/2)$. The ratio of the $(j,k)$ summand
in $(1+2L_N(s))/s$ to its summand in $T_N(s)$ is

$$
\frac{\sinh(2a)}{2a}\,\frac{y_{jk}+s^2}{y_{jk}+N^2\sinh^2a}.
$$

It lies between $1$ and $\sinh(2a)/(2a)$. Also
$T_N(s)\le N/s^2$, and
$\sinh x/x-1\le x^2\cosh(x)/6$ for $x\ge0$, which proves (R1).
Consequently, for each fixed $s>0$,

$$
L_N(s)\longrightarrow\frac{1-e^{-2s}}{4s^2}
\quad\Longleftrightarrow\quad
T_N(s)\longrightarrow\frac1s+\frac{1-e^{-2s}}{2s^3}.
$$

This is a reformulation of the same open pair limit. It gives no estimate
for $T_N(s)$ for the prescribed $U_N$ and no higher-order joint-trace
comparison. The detailed audit and the companion exact
[spectral-flow and control identities](frozen_spectral_flow_controls.md)
also rule out collapsing the actual iterated kicks into an unordered single
exponential; they do not estimate the ordered product at $m\asymp N$.

## Sharp leading comparison error at fixed resolvent parameter

The comparison (R1) holds for every unitary, and its leading \(1/N\)
constant can be sharpened. Write
\[
 \mathcal E_{N,U}(s)=\frac{1+2L_N(s)}s-T_N(s),\qquad
 z_{jk}=\frac{s^2}{s^2+y_{jk}}\in[0,1].
\]
For \(s\) in a fixed compact subset of \((0,\infty)\), uniformly in
\(U\),
\[
 \mathcal E_{N,U}(s)
 =\frac{1}{3N^3}\sum_{j,k}(2z_{jk}-z_{jk}^2)+O_K(N^{-3}).
\]
To check the order and the coefficient, set \(a=s/N\),
\(c=\sinh(2a)/(2a)\), and \(v=(\sinh a/a)^2-1\). The difference of the
two individual kernels before the outer factor \(1/N\) is exactly
\[
 \frac{z_{jk}}{s^2}
 \left(\frac{c}{1+v z_{jk}}-1\right).
\]
Use \(c=1+2a^2/3+O(a^4)\), \(v=a^2/3+O(a^4)\); expanding the
denominator has a uniformly bounded remainder for \(0\le z_{jk}\le1\).
Each kernel difference is therefore
\((2z_{jk}-z_{jk}^2)/(3N^2)+O_K(N^{-4})\).
There are \(N^2\) summands with outer factor \(1/N\).

Since \(2z-z^2=1-(1-z)^2\), the leading term is at most \(1/(3N)\).
Scalar unitaries have \(z_{jk}=1\) for every pair, so in particular
\[
 \sup_{U\in U(N)}\mathcal E_{N,U}(s)=\frac1{3N}+O_K(N^{-3}).
\]
The supremum here is over arbitrary finite unitaries, not over the
pinned family. The sharp uniform comparison does not determine the
adjoint resolvent limit or the signed trace hierarchy.

## A universal finite-dimensional Abel floor

**Claim ID:** `BGS-TRACE-007`. Every $N$-point unitary spectrum satisfies

$$
L_N(s)\ge \frac1{e^{2s}-1},\qquad s>0,                 \tag{R2}
$$

and the bound is attained by a rotated regular $N$-gon. Here is the precise
energy reduction. For $N=1$ the bound is equality directly. For $N\ge2$, put
$z_j=e^{i\theta_j}$ and

$$
f_q(r)=\frac{1-q^2}{(1-q)^2+qr},\qquad 0<q<1.
$$

This is strictly completely monotone on $[0,4]$. The regular $N$-gon is a
sharp configuration on $S^1$: it is a circular $(N-1)$-design and has
$\lfloor N/2\rfloor$ distinct inner products between different vertices.
Cohn--Kumar, Theorem 1.2 in
[*Universally optimal distribution of points on spheres*](https://arxiv.org/abs/math/0607446v2),
therefore minimizes $\sum_{j\ne k}f_q(|z_j-z_k|^2)$. The diagonal terms of
the full ordered sum are configuration-independent. If eigenangles
coincide, perturb them to distinct angles and pass to the limit; $f_q$ is
continuous at zero. Since

$$
\frac{1-q^2}{|1-qe^{it}|^2}
=\sum_{m\in\mathbb Z}q^{|m|}e^{imt},
$$

the minimized full sum is $N^2+2\sum_{m\ge1}q^m|p_m|^2$. For the regular
polygon $p_m=N$ exactly when $N\mid m$, and is zero otherwise. Taking
$q=e^{-2s/N}$ yields (R2).

The CUE benchmark is strictly above this floor:

$$
\frac{1-e^{-2s}}{4s^2}-\frac1{e^{2s}-1}
=\frac{e^{-s}(\sinh^2s-s^2)}{2s^2\sinh s}>0.
$$

Thus (R2) is a sharp universal lower bound but does not identify the frozen
model's limit or give a uniform excess over the clock value.

## Smooth resolvent transfer for the seven-cut *full* propagator

**Claim ID:** `BGS-RES-007`. Let $U_N$ and $V_N$ be the original and
seven-cut **full** propagators of [`BGS-FM-007`](frozen_seven_cut_reduction.md).
For an arbitrary unitary $W$ write $L_{W,N}$ and $T_{W,N}$ for the pair
Abel and adjoint-resolvent functions above. For every compact
$K\subset(0,\infty)$ and every integer $r\ge0$, there are constants
$C_{K,r},N_{K,r}$ such that, for odd $N\ge N_{K,r}$,

$$
\sup_{s\in K}|\partial_s^r(L_{U,N}(s)-L_{V,N}(s))|
 \le C_{K,r}\frac{\tau}{\log N},                         \tag{R3}
$$

$$
\sup_{s\in K}|\partial_s^r(T_{U,N}(s)-T_{V,N}(s))|
 \le C_{K,r}\left(\frac{\tau}{\log N}+\frac1N\right). \tag{R4}
$$

Thus $T_{U,N}-T_{V,N}\to0$ in $C^\infty_{\rm loc}(0,\infty)$.
This is equivalence of any possible scalar-resolvent limits, not
convergence of either resolvent to the CUE value.

**Proof.** Formula (13) of `BGS-FM-007` expresses $L_{W,N}$ as
$\frac12 C_{2,N}^W(h_s)$ plus terms independent of $W$, where
$h_s(x)=s/(s^2+\pi^2x^2)$. All Abel series and their fixed-order
$s$ derivatives converge absolutely on $K$ at each $N$. For every $r$,
the derivatives $\partial_s^r h_s$ and their $x$ derivatives have
uniformly summable unit-interval suprema as $s$ runs over $K$;
the $x$ derivative is $O_{K,r}(|x|^{-3})$ at infinity. Apply the
phase-coupling estimate (7) there to these differentiated tests.
Its coupled total displacement is $O(\tau)$, and the seven-cut
occupancy is $O(N/\log N)$. The spectrum-independent terms cancel,
giving (R3) uniformly on $K$.

It remains to pass from the Abel functions to the resolvents **with
derivatives**, since (R1) alone bounds only their values. Set
$y_{jk}=N^2\sin^2((\theta_j-\theta_k)/2)$,
$c_N(s)=\sinh(2s/N)/(2s/N)$, and
$b_N(s)=N^2\sinh^2(s/N)$. The exact identity preceding (R1) gives

$$
R_{W,N}(s):=\frac{1+2L_{W,N}(s)}s-T_{W,N}(s)
=\frac1N\sum_{j,k=1}^N\left[
 \frac{c_N(s)}{y_{jk}+b_N(s)}-\frac1{y_{jk}+s^2}\right]. \tag{R5}
$$

On a fixed small complex neighborhood of $K$ in $\Re s>0$ and for all
sufficiently large $N$, the expansions
$c_N(s)=1+O_K(N^{-2})$ and $b_N(s)=s^2+O_K(N^{-2})$
hold uniformly. Both denominators have modulus at least
$c_K(1+y_{jk})$ there. Hence each bracket in (R5) is bounded by
$C_KN^{-2}/(1+y_{jk})$. The $N^2$ terms and the exterior $1/N$
give $\sup |R_{W,N}|\le C_K/N$ uniformly over **every** unitary $W$.
Cauchy's derivative estimates on a slightly smaller neighborhood yield
$\sup_{s\in K}|\partial_s^rR_{W,N}(s)|\le C_{K,r}/N$.
Subtract (R5) for $U_N,V_N$ and use (R3), together with the bounded
derivatives of $1/s$ on $K$, to obtain (R4). $\square$

The proof exploits the already established full-propagator phase coupling;
it neither decomposes $V_N$ into independent spectra nor evaluates
its scalar resolvent at Heisenberg times. The all-order mixed-resolvent
obligation `BGS-TRACE-005` therefore remains open. The separate
[`BGS-TRACE-008` two-clock example](../trace-bridge/two_clock_gram_falsifier.md)
also proves that the necessary Gram moment $4/3$, simple phases,
macroscopic Haar convergence, uniformly bounded unfolded unit occupancy
and nonvanishing traces cannot replace that obligation.

## What the recovered work establishes

For the actual frozen kick, the [exact Jacobi-chain decomposition](frozen_kick_rank_boundary.md)
has $\gcd(N,7)$ irreducible blocks for every odd dimension. With the cited
Hermite--Lindemann input, it implies
$\operatorname{rank}(U_N-zM_N)\ge N-\gcd(N,7)$ for every complex $z$ and
every nonzero algebraic coupling. Its approximate-rank bound applies only
before eigenphase wrapping, $|\tau N|(79/50)\le\pi$; it supplies no fixed-strength
asymptotic control. Separately, the [full-lag classical gap](../resonance-cohomology/frozen_full_lag_resonance.md)
proves a uniform translated Riesz bound for the exact physical symbol under
the *linear* cat map, including small weighted-Fourier perturbations. It
does not treat transport by the nonlinear kicked map. The
[nonlinear bracket pressure theorem](nonlinear_bracket_pressure.md) shows
that this same $\lambda^{-r}$ normalization cannot have a uniform upper
bound for the **actual** nonlinear map: its individual bracket norms grow
at a strictly larger exponential rate. This result is classical and uses
thermodynamic-formalism inputs; none of these results bounds the
Heisenberg-scale joint traces needed for `BGS-TRACE-005`.

An [exact seven-cut reduction](frozen_seven_cut_reduction.md) now gives
$\|U_N-e^{i\tau N A_N^{\rm cut}}M_N\|_1\le28\pi^2\tau/(25N)$
for the same fixed coupling. The two **full** propagators have equivalent
fixed-order sine-kernel targets. Their pair and full Abel statistics differ
by $O_s(\tau/\log N)$ without assuming a CUE limit. The seven paths
belong only to the generator: every proper union of paths exchanges
Hilbert–Schmidt mass $d(N-d)/N$ with its complement under the full
propagator. Thus `BGS-TRACE-005` can be attacked for either full
propagator, with no claim of independent seven-block spectra. The
[all-minor and simple-spectrum theorem](frozen_algebraic_spectral_simplicity.md)
removes exact level multiplicity when $7\nmid N$, while the
[integer commutator-cube certificate](frozen_common_antireversor_certificate.md)
excludes a common antiunitary reversal of $(A_N,M_N)$ except at $N=7$.
For $U_N$ alone its exclusion is only for algebraic-entry antiunitaries;
arbitrary finite-dimensional unitary matrices always have an antiunitary
reversor in a spectral basis. These results are qualitative and do not
determine the limiting ensemble or estimate near-degenerate spacings.
The [arithmetic trace identity and rigidity theorem](frozen_arithmetic_trace_rigidity.md)
also proves exact nonvanishing of every $\operatorname{Tr}U_N^m$
on the odd sequence and classifies scalar powers. The
[effective gap floor](frozen_effective_gap_floor.md) makes spectral
simplicity quantitative for $7\nmid N$, but its bound is far below
the mean spacing $N^{-1}$. Neither result supplies an upper bound for
Heisenberg-time traces or the open Abel limit.

Exact algebraic arguments exclude scalar-algebraic returns for the stated
frozen family except its explicitly treated raw $N=7$ exception. They do not
give microscopic eigenvalue separation. The new qualitative simplicity
theorem covers all odd $7\nmid N$, whereas the older *quantitative*
finite-size certificates cover only specified dimensions. Structured ergodic comparison
controls unfolded RMS motion of subprincipal perturbations under its stated
Egorov and ergodicity hypotheses; transferring factorial correlations also
needs local occupation moments.

The block-memory analysis distinguishes closed quantum propagation from
reset evolution. Mixing of the positive reset chain does not imply decay
of coherent quantum memory. Actual weighted principal-minor computations
show cancellation within and across frequency windows. They do not justify
independent-phase substitution. A rotated deleted clock has exactly the
CUE characteristic-polynomial covariance and nevertheless regular spacings;
covariance alone therefore does not determine pair statistics.

Full statements, assumptions and proofs are in the topic-indexed supplement.
The [shadow-tube analysis](../information-theory/shadow_tube_history_bridge.md), recovered from the
remote branch, likewise keeps its geometric equidistribution assumption
separate from its proved symbolic filling bound. Both local and remote
research lines are retained.

## A conditional route to every compact correlation order

For eigenangles $\theta_j$ in radians and a uniform common origin
$\alpha\in[0,2\pi)$, put

$$
s_N(w)=\frac1N\sum_j\cot\left(\frac{\theta_j-\alpha}{2}-\frac wN\right).
$$

This Herglotz function has unit-mass particles at
$N(\theta_j-\alpha)/2+\pi N\ell$, and intensity $1/\pi$.
Define, using holomorphic extension at coincident arguments,

$$
\begin{split}
\mathcal E_{p,N}(\mathbf w)={}&
\mathbb E[(s_N(w_1)^2+1)\prod_{j=2}^p s_N(w_j)]\\
&+\sum_{j=2}^p\mathbb E\left[
\partial_{w_j}\frac{s_N(w_1)-s_N(w_j)}{w_1-w_j}
\prod_{\ell=2,\ell\ne j}^p s_N(w_\ell)\right].
\end{split}
$$

Theorem 1.9 of Bourgade--Huang,
[*Loop Equations Characterize Random Matrix Statistics*, arXiv:2607.07617v2](https://arxiv.org/abs/2607.07617v2),
provides the external convergence theorem. Our sufficient model hypothesis is

$$
\sup_{\mathbf w\in K^p}
\frac{|\mathcal E_{p,N}(\mathbf w)|}
 {1+\mathbb E\max_j|s_N(w_j)|^{p+1}}\longrightarrow0
$$

for every fixed $p$ and every compact $K\subset\mathbb C\setminus\mathbb R$.
The event in that theorem is the whole origin probability space. Its moment
bootstrap then bounds all local particle-count moments, since
$\mu_N([-B,B])\le(1+B^2)|s_N(i)|$. Uniform integrability upgrades weak
point-process convergence to all compact factorial correlation tests.
Dividing positions by $\pi$ and integrating the origin gives exactly the
usual deterministic anchored statistic, with normalization $1/N$.
The [detailed bridge](../../supplement/fixed_map/resolvent-flow/loop_bridge.md)
checks these steps. This is a conditional implication; the model hypothesis
is unproved. It does not assert pointwise correlation densities.

The [single-anchor and dense-test reduction](../../supplement/fixed_map/resolvent-flow/loop_test_reductions.md)
shows that all fixed anchor orders and pointwise tests on countably dense mixed
tuples suffice for this whole-space compact-uniform hypothesis. FM-007 further
permits normalized first-mixed short-leg deletion with error
$O(N^{-1/40}\log N)$ on fixed positive compact height intervals, keeping the
original full-resolvent denominator and leaving an exact long-long
tensor-resolvent target; the actual anchors, signed target and full hierarchy
remain open. FM-007 is needed only for this deletion, not for the external
characterization or the abstract testing reduction.

## The first two mixed equations

For arguments in the same half-plane every loop residual vanishes for
every unitary spectrum. Indeed, the nonconstant Fourier frequencies in the
uniform origin all have the same strict sign. Such tests cannot verify
universality.

Fix $s>0$, $w=is/2$, $v=-is/2$, $q=e^{-2s/N}$, and define

$$
C_N=N^{-3}\sum_{a,b\ge1}q^{a+b}p_{-a}p_{-b}p_{a+b}.
$$

Absolute Fourier convergence gives the exact mixed identity

$$
\mathcal E_{2,N}(w,v)=8i\left(L_N+C_N-\frac1{4s^2}\right).
$$

The cubic quantity $C_N$ need not be real. Finite circular CUE satisfies
$\mathbb E(L_N+C_N)=1/(4N^2\sinh^2(s/N))$, so the limiting straight-line
equation has a finite-size correction even in the reference ensemble.

Put $Z=s_N(w)$, $M_r=\mathbb E|Z|^r$,
$e_2=L_N+\Re C_N-1/(4s^2)$, and $e_3=\mathcal E_{3,N}(w,v,v)$.
Then

$$
e_3=M_4-1-\frac2{s^2}(M_2+1)\in\mathbb R.
$$

To prove this, write $T=s_N(v)=\bar Z$. Same-half-plane identities give
$\mathbb ET^2=-1$ and $\mathbb E(T'T)=0$. Each differentiated quotient,
multiplied by $T$, has expectation $-(M_2+1)/s^2$. There are two such
terms; the leading expectation is $M_4-1$.

For $P=(Z/i-1)/2$ and $Q=\mathbb E|P|^4$, Fourier orthogonality yields
$M_2=1+4L_N$ and $M_4=1+16L_N+32\Re C_N+16Q$. Eliminating $C_N$ gives

$$
Q=\left(1+\frac1{2s^2}\right)L_N-\frac1{4s^2}
       +\frac{e_3}{16}-2e_2.
$$

Consequently $Q\ge L_N^2$ implies

$$
L_N^2-\left(1+\frac1{2s^2}\right)L_N+\frac1{4s^2}
 \le\frac{e_3}{16}-2e_2.
$$

These conclusions require no probabilistic independence. If
$|e_3|\le\delta_N(1+M_4)$ with $\delta_N\to0$, Jensen gives, for
$x=M_2$ and $t=s^{-2}$,

$$
(1-\delta_N)x^2-2tx-(1+\delta_N+2t)\le0.
$$

Thus $M_2,M_4$ are bounded and $e_3\to0$. A normalized vanishing $p=2$
residual now also vanishes without normalization. Every subsequential
limit $\ell$ of $L_N(s)$ lies in

$$
\frac12+\frac1{4s^2}-\frac12\sqrt{1+\frac1{4s^4}}
 \le\ell\le\frac1{2s^2}.
$$

The interval has positive width. These low-order bounds do not identify
the CUE value or prove convergence; no realizable non-CUE process satisfying
the two vanishing residuals is asserted either. Establishing those residual
hypotheses for the actual map remains a dynamical problem.

## Why a direct noise replacement does not close the estimate

There is also an exact identity for depolarizing noise. Let
$\mathcal P_N(X)=\operatorname{Tr}(X)I/N$ and
$\Phi_{\eta,N}=e^{-\eta}\mathcal U_N+(1-e^{-\eta})\mathcal P_N$ for
$\eta\ge0$. The scalar matrices have eigenvalue $1$ under $\Phi_{\eta,N}$;
on traceless matrices it acts as $e^{-\eta}\mathcal U_N$. Therefore

$$
\operatorname{Tr}_{HS}\Phi_{\eta,N}^m
=1+e^{-m\eta}(|p_m|^2-1).
$$

For
$L_{\eta,N}(s)=N^{-2}\sum_{m\ge1}e^{-2sm/N}\operatorname{Tr}_{HS}\Phi_{\eta,N}^m$,
this gives

$$
L_{\eta,N}(s)=L_N(s+N\eta/2)+\rho_N(s,\eta),\qquad
\rho_N(s,\eta)=\frac1{N^2}\sum_{m\ge1}e^{-2sm/N}(1-e^{-m\eta}),
$$

with $0\le\rho_N(s,\eta)\le(2Ns)^{-1}$. Noise shifts the unknown
parameter from $s$ to $s+N\eta/2$; this identity alone does not recover the
fixed-$s$ pair limit or control Heisenberg-time traces.

For the unitary Brownian generator $G=(2N)^{-1}\sum_a D_{H_a}^2$, with
$\operatorname{Tr}(H_aH_b)=\delta_{ab}$, matrix completeness gives

$$
G|p_m|^2=m^2-m|p_m|^2-
 \frac mN\Re\left(\bar p_m\sum_{a=1}^{m-1}p_a p_{m-a}\right).
$$

Hence exactly

$$
\frac1N GL_N(s)=\frac12\partial_s
 \left[L_N(s)+\Re C_N(s)-\frac{q}{N^2(1-q)^2}\right].
$$

The unknown mixed defect reappears in the attempt to remove noise. For an
exact clock it is nonzero. Moreover, transport directions $V^jAV^{-j}$
have identical diagonal entries in a simple eigenbasis of $V$; Gaussian
linear combinations therefore give rank at most one for instantaneous
eigenphase covariance. Nonlinear bracket effects are not excluded.

A separate elementary obstruction concerns global entropy. On the unfolded
circle of length $N$, let $d_N$ be RMS matching distance to a deterministic
configuration, minimized over permutations and common rotation. Labeled
CUE density is at most $1/N!$ by Hadamard's inequality. A rotation mesh
and a union of Euclidean balls therefore give

$$
Q_N(d_N\le\delta)\le
 \min\left\{1,\left\lceil\frac N\delta\right\rceil
                   (\sqrt{8\pi e}\,\delta)^N\right\}.
$$

Binary relative-entropy contraction shows that $d_N\to0$ in $P_N$
probability forces $D(P_N\Vert Q_N)/N\to\infty$. Thus global entropy
$o(N)$ and microscopic RMS preservation cannot both justify the proposed
comparison. This does not exclude local entropy methods or universality.
The [full proof](../../supplement/fixed_map/resolvent-flow/entropy_obstruction.md)
includes the torus-volume and labeling factors.

## The singular reference boundary and a coboundary control

The [Haar-CUE reference proof](../spectral-obstructions/cue_singular_energy.md) (BGS-CUE-001)
evaluates an unregularized object beyond the fixed-positive-$s$
pair Abel statistic: if $F_{N,2}=\sum_{j\ne k}
|e^{i\theta_j}-e^{i\theta_k}|^{-2}$, then
$\mathbb EF_{N,2}=N(N^2-1)/6$ while its variance
is infinite. Centered $N^{-8/3}F_{N,2}$ has a
spectrally positive $3/2$-stable law, derived from the
published Haar-CUE small-gap Poisson limit and a
project determinantal tail bound. The same proof covers
inverse chord powers $3/2<p<3$.
Moving one eigenphase by $O(N^{-1})$ can preserve
weak local process limits while making the normalized
unregularized inverse-gap energy diverge. Therefore
neither a weak local limit nor the exact positive-$s$
adjoint-resolvent identity permits taking the singular
boundary without an additional gap/uniform-integrability
estimate. None has been established for the maintained
fixed propagator.

The [finite coboundary spectral-flow theorem](coboundary_spectral_flow_bound.md)
(BGS-FLOW-001) controls RMS unfolded phase motion by an
adjoint Birkhoff average of $H=iN[G,UGU^*]$, with
explicit higher-order commutator errors and a sharp
abstract clock example. Its needed logarithmic-time
average and nested-commutator bounds remain unproved
for the frozen family. The related infinitesimal
calculation (BGS-FLOW-002) shows that Gaussian
coboundary kicks produce a sine drift and no radial
Dyson diffusion. The second-order three-exponential
normal form itself was previously proved in
[the Pell coboundary note](../pell/pell_coboundary_resonance.md).
These observations leave the mixed Heisenberg-time
trace obligation unchanged.

## Audited periodic-point control from the 27 September upload

The [all-time annihilator theorem](frozen_periodic_point_annihilator.md)
(`BGS-FM-012`) writes
$C^m=\left(\begin{smallmatrix}x_m&2y_m\\y_m&x_m\end{smallmatrix}\right)$
for $C=\left(\begin{smallmatrix}1&2\\1&1\end{smallmatrix}\right)$,
$C^2=S$, and proves

$$
(S^m-I)^T\mathbb Z^2=
\begin{cases}2x_m\mathbb Z^2,&m\text{ odd},\\
2y_m\mathbb Z\times4y_m\mathbb Z,&m\text{ even}.
\end{cases}
$$

Thus the physical ordinary symbol averages exactly $-1/10,-1/20,0$
over the linear-cat fixed-point sets at times $1,2,\ge3$. This unweighted
identity does not estimate an oscillatory Birkhoff sum or quantum trace.
The [submission audit](../../archive/record/cue_upload_review_20260927.md) rejects
the proposed upgrade from pair-only TG-mean estimates to all-order CUE.
It also corrects the submitted ordinary-symbol translation, bispectrum
Fourier sign, distinct-index convention and Abel cutoff accuracy.
These controls do not change the Heisenberg-scale joint-trace obligation.

## Quadratic noise and its deterministic-transfer boundary

The [quadratic-noise theorem](quadratic_coboundary_noise.md)
(`BGS-FLOW-003`) goes beyond the second-order radial obstruction. For
normalized GUE $G$, put $X=i[G,UGU^*]/\sqrt2-\mathbb E(i[G,UGU^*]/\sqrt2)$
and $m_2=\operatorname{Tr}U^2/N$. Its exact covariance obeys

$$
\frac{1-|m_2|}{N}\operatorname{Tr}T^2
\le\mathbb E(\operatorname{Tr}XT)^2
\le\frac{2+|m_2|}{N}\operatorname{Tr}T^2
$$

for every traceless Hermitian $T$. It is nonsingular precisely when the
spectrum is not contained in two antipodal points. Inverting the square
root of its covariance yields the infinitesimal traceless Dyson generator.
The raw noise is different: for $N\ge4$,
$\int\mathcal L_X|\operatorname{Tr}U^2|^2\,d\mathrm{Haar}=4+2/N^2$.

For a compactly supported smooth local pair statistic, microscopic-time
generators differ by at most
$C_{R,\phi}|m_2|M^2(1+\log N)+2N^{-2}\sup|x^2\phi''|$
if every mean-spacing arc contains at most $M$ phases. That occupancy
bound and its propagation are not proved for the frozen map. A quadratic
noise built from $d$ Gaussian directions has covariance rank at most
$d(d+1)/2$; finitely many smooth directions and logarithmically many
frozen-frame time translates do not yield full instantaneous radial rank.
None of these results supplies deterministic noise removal or the required
all-order Heisenberg trace comparison.

## Quantitative quadratic-noise dynamics: a scoped continuation

The [coupling theorem](quadratic_noise_coupling.md) (`BGS-FLOW-004`)
compares the raw diffusion $U_t$ with traceless unitary Brownian motion
$V_t$ from the same matrix. For $0\le t\le1$,

$$
N\mathbb E\|U_t-V_t\|_{\rm HS}^2
\le10e^3t(1+|\operatorname{Tr}U_0|^2+|\operatorname{Tr}U_0^2|^2).
$$

Symmetry of the covariance square root cancels the relative Itô
commutator. Every-even-moment estimates strengthen this to
$N\|U_{t_N}-V_{t_N}\|_{\rm op}\to0$ in probability when the initial
first two traces are bounded and $t_N\log N\to0$. A separate integrated
translation estimate gives phase-averaged local Laplace and finite-count
comparison for every $t_N\to0$ with bounded initial low traces, without
an occupancy assumption. Those earlier weak-law estimates alone do not give
unbounded moments; FLOW-016 supplies a separate high-moment transport below.

The [reversible correction](quadratic_noise_reversibility.md)
(`BGS-FLOW-005`) is the commuting traceless Hermitian drift

$$
A=-\operatorname{Im}[(m_2+m_1^2/2)U^{*2}+(m_2\bar m_1/2)U^*],
\qquad m_j=N^{-1}\operatorname{Tr}U^j.
$$

Adding $D_A$ puts the generator in Haar divergence form. Moreover
$A=-(4N)^{-1}\operatorname{grad}(|p_2|^2+N^{-1}\operatorname{Re}(p_2\bar p_1^2))$.
For $N\ge4K$, initial $|p_1|,|p_2|\le K/2$, and $t\le1/12$,
Girsanov and an explicit exit estimate give

$$
d_{\rm TV}(P_X^{[0,t]},P_R^{[0,t]})
\le\min(1,2K\sqrt t+16e^{-K^2/(768t)}).
$$

This compares full path laws with the same covariance, not path laws
with Dyson covariance. Haar reversibility does not imply ergodicity;
scalar matrices are absorbing.

The [fixed-trace theorem](quadratic_noise_trace_fluctuations.md)
(`BGS-FLOW-006`) assumes every fixed initial trace is uniformly bounded
and the selected initial traces converge. For fixed $K,T$, it proves
joint path convergence to independent circular complex OU processes
with variance coefficient $b_k^2=k^2(1+\mathbf1_{k=2}/2)$ and rates

$$
a_X(k)=k/2-\mathbf1_{k=2}/2,\qquad
a_R(k)=k/2+\mathbf1_{k=2}/2.
$$

Uniform maximal trace moments justify the limit. From zero initial
traces the raw second-trace variance is $6(1-e^{-t})$, whereas Dyson
has $2(1-e^{-2t})$. Their difference prohibits microscopic operator
coupling at fixed positive time. The reversible limit has variance
$2(1-e^{-3t})$, with Haar-compatible stationary value two; no finite-$N$
stationary convergence or growing-order theorem is implied.

For the odd clock start, the [local-limit theorem](quadratic_noise_clock_limit.md)
(`BGS-FLOW-007`) uses the established circular Dyson clock kernel of
Forrester, with a rederived odd-$N$ normalization and explicit alias
bound. Both quadratic diffusions converge after phase averaging to
Sine$_2$ at $t_N\to0$, $Nt_N\to\infty$, with Laplace error
$O_f(\sqrt t+(Nt)^{-1}+N^{-2})$. The initial clock has exactly one point
per unit interval while Sine$_2$ has a positive hole probability.
Thus low traces and bounded occupancy cannot justify generic noise removal.

The [direct fixed-time model input](fixed_time_wavepacket_trace_bound.md)
(`BGS-FM-013`) is now **proved at project/author-review level**: every fixed
nonzero power trace is O_j(1), along all sufficiently large odd N.
Its exact Gaussian frame and sampled packet residual are separate from
Faure's even-dimensional torus formula. The [historical source route](quadratic_noise_fixed_time_input.md),
and its sharper action-phase amplitudes remain conditional. The direct
Gaussian overlap bound now gives limsup values below 4 and 9 for the first
two traces, closing K=20 for sufficiently large odd N.
No effective threshold, uniform Heisenberg estimate or all-N initial trace
convergence follows. These results leave `BGS-TRACE-005` and `BGS-BGS-001`
open. The [current audit](../../archive/record/expansion_wavepacket_review_20261004.md)
records the strengthened input and its proof boundary.

## From finite coboundary kicks to a spectral diffusion

The [fourth-order calculation](coboundary_fourth_order_drift.md)
(`BGS-FLOW-008`) distinguishes the actual step
$U\mapsto e^{i\varepsilon(G-UGU^*)}U$ from the raw quadratic diffusion.
In its conjugated logarithm, the expected second-degree Hermitian field
is $J=-\operatorname{Im}(m_1U^*)$; a further fourth-degree drift remains
even after frozen subtraction of $J$. Thus covariance alone cannot
identify the limit. Both logarithmic mean terms vanish at $m_1=0$.

The [Möbius reduction](coboundary_mobius_diffusion.md)
(`BGS-FLOW-009`) uses
$\Pi(U)=(U-wI)(I-\bar wU)^{-1}$, with the small $w$ chosen to set
$\operatorname{Tr}\Pi(U)=0$. The faster field $J$ lies on common
Möbius orbits. Phase-averaged local Laplace functionals change by
$O_f(|m_1|)$ under centering, without an occupancy assumption.
At fixed dimension, killed trace moments control the fast mode and
identify the stopped spectral quotient limit at step $\varepsilon^4/2$
with generator $\overline Lf=L_X(f\circ\Pi)$ on the centered slice.
The projected diffusion has an explicit additional Itô drift of operator
norm at most $80/N^2$ for $|m_2|\le1/2$; it admits a dimension-uniform
short-time comparison with Dyson motion.

Consequently, for independent normalized GUE kicks and odd clock start,
if $t_N\to0$ and $Nt_N\to\infty$,

$$
\lim_{N\to\infty,\ N\ {\rm odd}}\limsup_{\varepsilon\downarrow0}
\left|\mathbb E\Phi_{N,f}
 (U^\varepsilon_{\lfloor2t_N/\varepsilon^4\rfloor})
-\Phi_{\rm Sine}(f)\right|=0.
$$

The chain contains no centering drift or covariance whitening. This proof
first fixes dimension; the following extension supplies an explicit joint
regime. No convergence of the original matrix paths is asserted. The initial clock remains
a counterexample to generic noise removal. This auxiliary theorem does not
establish the deterministic map's Heisenberg joint-trace estimate. The
[continuation audit](../../archive/record/coboundary_mobius_review_20260929.md) records
the proof obligations, exact algebra and finite projection checks.

## A dimension-quantitative joint regime for the random chain

The [uniform-step theorem](coboundary_joint_limit.md) (`BGS-FLOW-010`)
strengthens the fast-coordinate estimate to
$\mathbb E[|m_1|;j<\sigma]\le C(\varepsilon/N+\varepsilon^4)$.
Its full quartic mean and absolute sixth-order remainder are retained.
Smooth localization gives backward derivative growth $e^{CNt}$;
a discrete second-trace Lyapunov estimate controls exits directly.
For smooth nonnegative compactly supported tests, the original chain obeys

$$
\left|\mathbb E\Phi_{N,f}
 (U^\varepsilon_{\lfloor2t/\varepsilon^4\rfloor})
-\Phi_{\rm Sine}(f)\right|
\le C_f[\sqrt t+(Nt)^{-1}+N^{-2}+N^{20}e^{CNt}\varepsilon],
\qquad 1/N\le t\le1/12.
$$

Hence $\varepsilon_N=e^{-N}$, $t_N\to0$ and $Nt_N\to\infty$ give
a simultaneous local weak limit. At $t_N=N^{-2/3}$ the smooth-test rate
is $O_f(N^{-1/3})$. Nonnegative $C_c^1$ tests follow by approximation,
without this rate. The displayed exponential step count is not practical.
Its bound also gives a slower polynomial regime at $t=L_N/N$,
$L_N\to\infty$, $L_N=o(\log N)$, $\varepsilon=N^{-a}$, $a>20$;
the earlier denial of any polynomial regime is corrected by ERR-026.
No deterministic noise removal follows. The
[author audit](../../archive/record/coboundary_joint_review_20260930.md) separates
the analytic proof from exact algebra and finite Frechet-gradient checks.

## Polynomial original-coboundary steps with the previous local rate

The [polynomial continuation](coboundary_polynomial_limit.md)
(`BGS-FLOW-011`) proves for the same original chain, odd clock start and
nonnegative $f\in C_c^\infty(\mathbb R)$ that

$$
\left|\mathbb E\Phi_{N,f}
(U^\varepsilon_{\lfloor2t/\varepsilon^4\rfloor})
-\Phi_{\mathrm{Sine}_2}(f)\right|
\le C_f[\sqrt t+(Nt)^{-1}+N^{-2}
+N^4\varepsilon+tN^9\varepsilon+tN^{10}\varepsilon^2],
\quad 1/N\le t\le1/12.
$$

Here the original kicks retain independent normalized GUE and do not
insert centering or covariance whitening. The proof improves two
dimension estimates. On the localized region $|m_2|\le3/5$, writing
$B=N\mathcal C_U$ on the fixed traceless Hermitian Hilbert space,
positive-order derivatives satisfy
$\|D^rB\|_{\rm op}\le C_r$ and
$\|D^rB\|_{\rm HS}\le C_r\sqrt N$.
In the differentiated square-root resolvent, placing one derivative in
the latter norm cancels the exterior $N^{-1/2}$, giving
$\|D^r\mathcal C_U^{1/2}\|_{\rm HS}\le C_r$.
The rank-two Möbius projection has the same normalized structure.
Its contracted noise drift follows from the exact identities

$$
Q_K=I-\tfrac12(m_2\bar m_1U^*+\bar m_2m_1U),\qquad
Q_L=Q_K+2i(T^*U^*-TU)+2vI-\zeta U^{*2}-\bar\zeta U^2,
$$

where $T=\sum_a\bar w_aK_a$, $v=\sum_a|w_a|^2$,
$\zeta=\sum_aw_a^2$ are the FLOW-009 coefficients.
The derivative norms of drift and noise are dimension-uniform, including
the normalized-trace cutoffs. Stochastic-flow variation estimates yield
$\|S_sF\|_6\le Ce^{Cs}\|F\|_6$. Retaining the fast coordinate
$\varepsilon/N+\varepsilon^4$ in the weak sum gives
$tN^4\|F\|_6(\varepsilon/N+\varepsilon^2)$.

For $A=\operatorname{Tr}f_{N,\alpha}(U)\ge0$, positivity bounds its first
derivative by $C_fN\sqrt A$. For orders $j\ge2$, two direction factors
in Schatten-2 norm bound differentiated Fourier traces by $C_{f,j}N^j$.
Partition differentiation of $e^{-A}$ absorbs all remaining powers of
$A$, proving $\|\Phi_{N,f}\|_6\le C_fN^6$, even at collisions.
This completes the stated estimate.

Taking $t=N^{-2/3}$ and $\varepsilon=N^{-26/3}$ gives exactly
$2N^{34}$ steps and error $O_f(N^{-1/3})$. Nonnegative $C_c^1$ tests
have the weak limit by approximation. The
[review](../../archive/record/polynomial_coboundary_review_20261004.md) records the
independent internal check of the new estimates and finite controls.
For a fixed bounded interval $I$, the local counting generating function
converges to $\det(I-(1-z)K_I)$ for $0\le z\le1$; the hole probability
converges to $\det(I-K_I)$, with $K_I$ the restricted sine kernel.
Smooth $L^1$ approximation uses unit intensity; no interval-test rate
or higher-factorial-moment uniform integrability is asserted.
The polynomial exponent is not optimized. FLOW-014 supplies actual-start
relaxation separately at a logarithmic time. Deterministic noise removal
and all-order transfer at that polynomial step schedule remain separate
obligations. FLOW-017 below closes all orders at a different superpolynomial
schedule; deterministic BGS-TRACE-005 and BGS-BGS-001 remain open.

## Retaining the actual initial spectrum in the stochastic comparison

The [general-start proof](coboundary_general_start.md) (`BGS-FLOW-012`)
starts the original uncentered Gaussian coboundary chain at any odd
unitary $A_N$ with $|p_1|+|p_2|\le K$. Its normalized traceless Dyson
reference starts at exactly $\Pi(A_N)$; the algorithm inserts no centering.
For nonnegative compact smooth local Laplace tests, writing
$n=\lfloor2t/\varepsilon^4\rfloor$ and $1/N\le t\le1/12$,

$$
\left|\mathbb E\Phi_{N,f}(U_n^\varepsilon)
-\mathbb E\Phi_{N,f}(D_t[\Pi A_N])\right|
\le C_{f,K}[\sqrt t+N^{-1}+N^4\varepsilon+N^9\varepsilon^2
+tN^9\varepsilon+tN^{10}\varepsilon^2].
$$

The fast coordinate has a decaying initial part as well as the stationary
scale $\rho=\varepsilon/N+\varepsilon^4$. Summation retains
$h\sum_{j<n}\mathbb E[|m_1(U_j)|;j<\sigma]
\le C\varepsilon^2|m_1(A_N)|+Ct\rho$.
The frozen stopped sixth moment bounds exits without an inverse-step
loss from the initial term. The centered initial second trace is $O_K(1)$,
giving an $N^{-2}$ initial exit cost. Backward telescoping then adds
$N^9\varepsilon^2$ to the previous error.
At $t=N^{-2/3}$, $\varepsilon=N^{-26/3}$, exactly $2N^{34}$ steps have
$O_f(N^{-1/3})$ comparison error. FM-013 supplies $K=20$ for the actual
frozen map eventually; the Dyson limit at that faster time is still unknown.

The [prescribed-time obstruction](dyson_relaxation_obstruction.md)
(`BGS-FLOW-013`) constructs, for every selected vanishing $t_N$, a
schedule-dependent globally uniform simple spectrum with bounded fixed
traces and every positive power trace nonzero. Its Dyson local limit is
empty at that time, both before and after centering. The proof combines
$\mathbb E N^{-1}\|B_tA-A\|_{\rm HS}^2\le t$ with spectral matching
and $Q$ narrow balanced clusters. With width $\delta$ and $I\subset[-R,R]$,

$$
\mathbb P(X_{N,t}(I)>0)
\le\frac Q\pi(b+2\pi R/N)
+|I|\frac{2\delta^2+(\pi^2/2)t}{b^2}.
$$

Taking $Q\le\min(N^{1/10},t_N^{-1/6})$ and $b=Q^{-2}$ proves the
empty limit. Existing EXT-POPESCU-2023 supplies all-power nonvanishing
after one algebraic-exponent perturbation. Under $Nt_N\to\infty$,
FLOW-012 also transfers the empty limit to the chain at $\varepsilon=N^{-10}$.
The finite laws retain unit intensity without uniform integrability.
No actual-map counterexample or obstruction to every family-dependent
slower schedule is asserted.

## Logarithmic initial regularity and local heat-phase stationary points

The [corollary](frozen_mesoscopic_regularity.md) (`BGS-FM-017`) uses the
existing FM-007 bound $|p_j(U_N)|\le CN^{39/40}$ for
$1\le j\le J_N=\lfloor c\log N\rfloor$. For
$H_A(z)=N^{-1}\operatorname{Tr}[(A+z)(A-z)^{-1}]$ and
$d_N=CN^{-1/40}$, the absolutely convergent trace series gives

$$
\sup_{|z|\le e^{-g}}|H_{U_N}(z)-1|
\le\frac{2[d_N+e^{-(J_N+1)g}]}{1-e^{-g}}.
$$

At $g_N=4\log J_N/J_N$ this tends to zero. Centering contributes only
$C/[N(1-e^{-g_N})^2]$, so the exact reference initial spectrum has
uniform Poisson-smoothed density down to that logarithmic scale.
Every fixed angular derivative also converges at the larger scale
$J_N^{-1/2}$. This is not a microscopic local law.

At $t_N=\sqrt{g_N}$, FLOW-012 gives vanishing comparison error
$O_f(g_N^{1/4})+o(1)$ for $\varepsilon=N^{-10}$.
For the centered eigenangles $\alpha_j$, the local phase

$$
\mathcal S_N(\zeta;\theta)=\frac{(\zeta-\theta)^2}{2t_N}
+\frac1N\sum_j\log\left[2\sin\frac{\zeta-\alpha_j}{2}\right]
$$

has unique stationary points in the radius-$t_N/8$ disks about
$\theta\pm it_N/2$, with shifts $o(t_N)$ and
$t_N\mathcal S_N''=1+o(1)$ uniformly in $\theta$.
A contraction proof uses $\mathcal S_N'=(\zeta-\theta)/t_N
-iH_A(e^{i\zeta})/2$ and Cauchy bounds in the two off-real strips.
The [route note](../../record/circular_kernel_route_20261004.md) credits the
prior arbitrary-start determinantal formula and checks its normalization.
The real logarithmic potential additionally bounds the unweighted
vertical phase tails by $C\sqrt{t_N/N}\,e^{N a_N(\theta,t_N/2)-cNt_N}$
outside the two stationary neighborhoods. This uses positivity of the
initial Herglotz real part near the real axis and the trace-series bound
away from it, with no lower-gap assumption. The full kernel's amplitudes
are not bounded by this estimate alone; the separate FLOW-014 argument
below handles them. Even the whole
logarithmic trace window cannot abstractly select $t=N^{-2/3}$:
the FLOW-013 family at that time satisfies it and still has an empty limit.

The [review](../../archive/record/general_start_review_20261004.md) states the
independent internal proof-checking boundary. Deterministic noise removal
and the original signed Heisenberg hierarchy remain open.

## Actual-start circular relaxation and the original-chain Sine law

The [full proof](circular_dyson_actual_start.md) (`BGS-FLOW-014`) uses
the prior arbitrary-start circular Brownian biorthogonal kernel of
Kieburg--Li--Zhang--Forrester, with source time $t/(2N)$ and angular
measure $d\theta/(2\pi)$. Its sine-product interpolation and backward
Gaussian heat representation give an exact double contour plus a
crossing term. The crossing-pole residue is negative before rearrangement;
the resulting kernel receives the full positive residue, not a half-residue.
All circle windings are retained.

Let $E_N$ be the initial Herglotz error on the strips $|\Im z|\ge t/8$,
and $v_N$ the real-potential error beyond $g\le t/8$, as explicitly
defined in the full proof. When $E_N\to0$, $v_N/t\to0$ and $Nt\to\infty$,
Cauchy bounds give global horizontal convexity and vertical concavity
of the phase, not merely nonzero local Hessians. The near-axis central
barrier comes from FM-017. With $w=\sqrt{t/N}$, the remaining pole
amplitude is controlled by

$$
\int_{\mathbb R^2}\frac{e^{-|z-a|^2/(4w^2)}}{|z-c|}\,d^2z\le Cw,
$$

uniformly even when the Gaussian center and pole coincide.
Period-cell summation and the $N/t$ prefactor then give a remainder
$C_R\sqrt{N/t}$ in each fixed microscopic window. There are no separately
estimated initial-gap denominators. Define the unfolded kernel by

$$
\widehat K_{N,t}^{\theta_0}(x,y)
=N^{-1}K_{N,t}(\theta_0+2\pi x/N,\theta_0+2\pi y/N).
$$

The explicit crossing term yields, uniformly in $\theta_0$ and $|x|,|y|\le R$,

$$
\left|\widehat K_{N,t}^{\theta_0}(x,y)
-\frac{\sin\pi(x-y)}{\pi(x-y)}\right|
\le C_R[E_N+(Nt)^{-1/2}].
$$

Hadamard bounds and determinant telescoping are summable after division
by $k!$, so the entire Laplace/Fredholm series converges with that error.
Gap-independent estimates pass to repeated initial levels by continuity
of the bounded Laplace test. Full and traceless Brownian motion have
exactly the same uniform-origin observable.

For $A_N=\Pi U_N$, the actual logarithmic trace input gives the required
errors at $g_N=4\log J_N/J_N$, $t_N=8g_N$, and
$E_N+(Nt_N)^{-1/2}=o(\sqrt{g_N})$. Balanced comparison parameters are

$$
\varepsilon_N=N^{-9}/\sqrt{t_N},\qquad
n_N=\lfloor2t_N^3N^{36}\rfloor.
$$

FLOW-012's six terms reduce to
$\sqrt t$, $N^{-1}$, $N^{-5}/\sqrt t$, $N^{-9}/t$,
$\sqrt t$, $N^{-8}$, all $O(\sqrt t)$ for $t\ge1/N$.
Thus the original uncentered chain from the unchanged $U_N$ has

$$
\mathbb E\Phi_{N,f}(U_{n_N}^{\varepsilon_N})
=\mathcal L_{\mathrm{Sine}_2}(f)+O_f(\sqrt{g_N}),
\qquad 0\le f\in C_c^\infty.
$$

This closes the actual-start stochastic relaxation step at the stated
logarithmic time, with an ineffective startup threshold. It does not
compare the noisy spectrum with its deterministic initial spectrum,
prove relaxation at $N^{-2/3}$, or transfer unbounded correlations of the
original chain. Deterministic BGS remains open. The new analytic
implications received an independent internal audit; the prior finite
kernel and inherited project proofs retain their separate trust boundaries.
No external referee report, priority or prize-level significance is asserted.

## All local moments and the original-chain signed criterion

**Claim IDs:** `BGS-FLOW-016`, `BGS-FLOW-017`. The
[transport proof](local_moment_transport.md) matches two period-N fields
with averaged unfolded displacement cost
$c_{p,N}=N^{-1}\sum_j|d_j|^p$. Let
$M(u)=\sup_{r\ge1}B_N([u-r,u+r])/(2r)$ be the reference maximal density.
Its fixed moments are bounded by the periodic Hardy--Littlewood estimate
and the reference's fixed unit-window moments. If
$n=A_N([u-R,u+R])>16(R+1)M$, matching and packing give

$$
\sum_{a_j+\ell N\in[u-R,u+R]}|d_j|^p
\ge\frac{3n^{p+1}}{4\,16^pM^p}.
$$

Hölder and origin integration bound all target count moments $1<s<p+1$.
If $\mathbb Ec_{p,N}\to0$, positive Laplace tests transfer the weak law;
the moment bound supplies uniform integrability for every factorial order
$k<p+1$. All fixed vanishing transport moments therefore transfer every
fixed factorial order. Collapsing K clock points at one location has cost
$N^{-1}\sum_{j<K}j^p$ and kth factorial mean $(K)_k/N$. At $N\sim K^k$
this refutes extending a single pth cost to $k>p+1$. No critical-endpoint
or growing-order theorem is asserted.

Along a unitary logarithm path, Jensen for eigenangle speeds and
Schatten triangle give the matching inequality

$$
c_{p,N}(V,W)\le\frac{N^{p-1}}{4^p}\operatorname{Tr}|V-W|^p.
$$

For the projected diffusion Y and its coupled Dyson reference V, stop the
comparison at $|p_2(Y)|=K_{N,r}$ with
$K_{N,r}^2=C_{K,r}(1+t\log N)$. The inherited covariance and drift
estimates bound both matrix brackets by
$(4K_{N,r}^2+44)N^{-2}I\,ds$. The Hermitian-dilation moment inequality
and the exponential trace exit tail yield

$$
\mathbb Ec_{2r,N}(Y_t,V_t)
\le C_{K,r}(t+t^2\log N)^r+C_{K,r}N^{-2r-4}\to0.
$$

This holds when $t\to0$, $t^2\log N\to0$, including the actual
$t=8g$ with $g=4\log J/J$, $J=\lfloor c\log N\rfloor$.
It proves no largest-displacement estimate at this time. FLOW-014's
gap-independent kernel bounds supply reference count moments, including
repeated starts by fixed-N continuity of bounded smooth factorial majorants.
Thus the projected diffusion has all fixed local factorial limits.

The [original-chain proof](coboundary_all_order_limit.md) strengthens
localization to $\mathbb P(\sigma\le n)\le C_{L,K}(N^{-L}+N^4\varepsilon)$
for every fixed L. It uses the frozen stopped fast moments and
$|p_2|^{2r}$ Lyapunov tests; no inverse-power initial-layer loss occurs.
The exact partition/Fourier formula gives polynomial $C^6$ derivative
norms for each fixed factorial test without spectral-gap denominators.
The dimension-uniform backward semigroup and fast terminal centering then
transfer every fixed test for one sequence satisfying
$N^b\varepsilon_N\to0$ for all fixed b. The algorithm remains

$$
U_{j+1}=\exp[i\varepsilon_N(G_j-U_jG_jU_j^*)]U_j,
\qquad U_0=U_N,
$$

with fresh normalized GUE. At the actual logarithmic time one may take
$\varepsilon_N=N^{-\log\log N}$ and
$n_N=\lfloor2t_NN^{4\log\log N}\rfloor$.
This schedule is superpolynomial; the earlier polynomial bounded-Laplace
result remains valid with its original scope.

Spatial ergodicity of Sine$_2$, from Soshnikov's prior Theorem 7, turns
the barycenter limit and moment bounds into one-chain origin-average
convergence in $L^2$. For a fixed block average $\mathcal A_S\varphi$,
periodicity and Jensen give

$$
\mathbb E_\omega|F_N(\omega)-c|^2
\le\int|\mathcal A_S\varphi-c|^2dQ_N.
$$

Take $N\to\infty$ at fixed S using uniform integrability, then
$S\to\infty$ using the mean ergodic theorem. Schwartz tails also remove
tuples using two copies of the same circle label, whose diameter is at
least N. Hence, writing
$W_N(m;A)=\sum_\pi\mu(\pi)\prod_{B\in\pi}p_{\sum_{i\in B}m_i}(A)$,
for every fixed $\widehat\psi\in C_c^\infty(\mathbb R^k)$,

$$
\mathbb E_\omega\left|
\frac1{N^k}\sum_{\sum_i m_i=0}\widehat\psi(m/N)
\left[W_N(m;U_{n_N})-\mathbb E_{\rm CUE}W_N(m;V_N)\right]
\right|^2\to0.
$$

Every partition counterterm and $p_0=N$ remains present; the modulus
stays outside the whole signed sum. This is a stochastic theorem.
For the original one-step Markov operator $T_\varepsilon$, the exact
discrete defect is

$$
\mathfrak D^{\rm chain}_{N,\psi}
=\sum_{j<n_N}\mathbb E[(T_{\varepsilon_N}-I)F_{N,\psi}(U_j)]
=\mathbb EF_{N,\psi}(U_{n_N})-F_{N,\psi}(U_N).
$$

The deterministic complete signed CUE target for each fixed test is now
equivalent to $\mathfrak D^{\rm chain}_{N,\psi}\to0$, or to
$\mathbb E|F_{N,\psi}(U_{n_N})-F_{N,\psi}(U_N)|^2\to0$.
Its actual vanishing remains open. Independent internal review checked the
new implications; inherited inputs keep their stated evidence levels.
The [finite packet](../../archive/evidence/executions/20261005/all-order/manifest.json)
and [source review](../../literature/all_order_sources_20261005.md) do not
establish deterministic noise removal, world priority, external refereeing,
an all-order polynomial schedule, or full BGS.

## Critical-noise compensation and the entire fixed-degree projection

**Claim IDs:** `BGS-FLOW-018`, `BGS-FLOW-019`. These results sharpen the
transfer route and retain its open deterministic complement. The
[clock proof](clock_structure_and_noise_scale.md) begins with the prior
odd-dimensional Dyson kernel, and the
[projection proof](fixed_degree_heat_projection.md) uses stable Haar trace
moments in exactly the range $2Q\le N$.

For the clock start and $\tau=Nt$, the exact covariance spectral measure is

$$
\mathcal S_{N,t}=\frac1{N^2}\sum_{m\ne0}
\mathbb E|\operatorname{Tr}(B_tC_N)^m|^2\delta_{m/N}.
$$

Define $b_{q,\tau}(\xi)=(1-|\xi-q|)_+e^{-\tau q\xi}$ and

$$
a_{q,N}(\tau)=e^{-\tau q^2/2}
\frac{\sinh(\tau q/2)}{N\sinh(\tau q/(2N))}.
$$

Exact angular Fourier selection gives
$\mathbb E|p_m|^2=N[1-\sum_q b_{q,\tau}(m/N)]
+\mathbf1_{N\mid m}N^2a_{m/N,N}^2$, where the $q=0$ summand is
$(1-|\xi|)_+$. The negative $q\ne0$ mesh mass equals $a_{q,N}^2$
exactly. Consequently

$$
\mathcal S_{N,t}-\mathcal S_N^{\rm CUE}
=\sum_{q\ne0}a_{q,N}^2(\delta_q-\nu_{q,N,\tau}),\qquad
\|\mathcal S_{N,t}-\mathcal S_N^{\rm CUE}\|_{\rm TV}\le8/\tau^2
$$

for $\tau\ge1$, with $\nu$ a probability mesh measure. This signed pair
rate improves the absolute kernel bound by one factor of $Nt$. It is
sharp: if $\tau\to\infty$ and $t\to0$, the rescaled difference converges
against compact weights to $\delta_1+\delta_{-1}-2\delta_0$.
The positive-frequency Abel difference is strictly negative for every
finite positive time and has leading coefficient $e^{-2s}-1$ in this
joint regime. Its lower floor remains TRACE-007; no monotonicity in time
is asserted.

At $Nt\to\tau\in(0,\infty)$ the critical local law is the known
lattice-relaxation phase mixture, with all fixed factorial moments.
Its covariance density on $0<|\xi|<1$ is
$|\xi|(1-e^{-\tau|\xi|})$, and it retains nonzero Bragg atoms.
The ordered-lift Ito estimate

$$
\mathbb E\frac1N\sum_j|N(\theta_j(t)-2\pi j/N)/(2\pi)|^{2r}
\le(2r-1)!![Nt/(4\pi^2)]^r
$$

and synchronous particle-noise contractivity transfer this trichotomy to
starts with vanishing unfolded matching moments of every fixed order.
Clock preservation requires $Nt\to0$, while its Sine relaxation requires
$Nt\to\infty$. The original uncentered chain has the critical all-order
corollary in the stated $t\ge1/N$ superpolynomial step regime. No such
clock matching is established for the actual $U_N$.

The actual-map estimate uses the neutral trace span $\mathcal H_{Q,N}$
of positive and negative weighted degree at most a fixed $Q$. Its Haar
Gram matrix is dimension independent and positive at $N\ge2Q$.
D5 preserves it with generator coefficients $a+b/N$; Haar self-adjointness
makes its projection $\mathsf P_{Q,N}$ commute with heat evolution.
The bounded fixed traces of FM-013 therefore imply

$$
|(P_t-I)\mathsf P_{Q,N}\Phi_{N,f}(U_N)|\le C_{Q,f}t.
$$

A finite CUE cross-window determinant bound additionally proves
$\operatorname{Var}_{\rm CUE}F_N\le C_F/N$ for compact factorial or
Laplace tests. Thus, uniformly at every heat time $t\ge0$,

$$
|P_t\mathsf P_{Q,N}F_N(U_N)-\mathbb E_{\rm CUE}F_N|\le C_{Q,F}N^{-1/2}.
$$

Schwartz factorial tests have qualitative $o(1)$ only. These statements
concern the projected observable, not the full local statistic.
The complementary evaluation remains open. For a narrow positive
Laplace test, its complement has Haar norm $O(N^{-1/2})$ yet has a
nonzero limiting value on the clock. A small Haar norm cannot replace
an actual complementary pointwise estimate. Neither claim closes
TRACE-005 or deterministic BGS. Prior kernels and standard mechanisms
are credited; world priority is unverified.

## Growing neutral degree and the particular missed local test

**Claim ID:** `BGS-FLOW-020`. The
[full proof](growing_degree_trace_projection.md) replaces the fixed-degree
Gram bound by its exact reproducing kernel. For $2Q\le N$, normalized
complex Wick polynomials give an orthonormal basis $E_{\boldsymbol a,\boldsymbol b}$
of the neutral span. With
$\mathcal K_Q(A)=\sum|E_{\boldsymbol a,\boldsymbol b}(A)|^2$,
centered point evaluation has norm $\sqrt{\mathcal K_Q(A)-1}$.
The prior complex Mehler identity gives, for every $s>0$,

$$
\log\mathcal K_Q(A)\le2sQ+\frac{\pi^2}{12s}
+2\sum_{m\le Q}\frac{e^{-sm}}{1+e^{-sm}}\frac{|p_m(A)|^2}{m}.
$$

For the unchanged actual odd-N operator, a fixed-order interaction
packet expansion proves $|p_j(U_N)|\le C_0e^{\alpha|j|}$ uniformly
in dimension. An order-$\ell$ word has at most $\ell$ insertions and
degree at most $3\ell$ after removing accumulated quadratic evolution.
Fixed Schwartz seminorms, weighted sampling and torus lattice overlap
therefore grow exponentially through a logarithmic window. The exact
frame and uniform return-volume bound give the trace estimate there;
unitarity extends the coarse exponential bound outside that window.
It supplies no cancellation at $j\asymp N$.

Set $s=2\alpha+1$, $\gamma=1/(4s)$ and
$Q_N=\lfloor\gamma\log N\rfloor$. The evaluation norm is at most
$CN^{1/4}$, whereas compact local CUE deviation has Haar norm
$C_FN^{-1/2}$. Consequently, uniformly at all heat times,

$$
|P_t\mathsf P_{Q_N}F_N(U_N)-\mathbb E_{\rm CUE}F_N|
\le C'_FN^{-1/4}.
$$

This is a growing-degree projection theorem. A separate stronger bound
$|p_m(A_N)|\le K$ through $m\le Q_N$ gives convergence for
$Q_N\le c(\log N)^2$, $c<3/(2\pi^2)$, but that input is not
proved for the actual operator. No quantitative Schwartz rate follows.

The universal cost obeys
$\mathcal K_Q(A)\ge(33/32)^L$ with
$L=\lfloor(\sqrt{1+4Q}-1)/2\rfloor$, for every unitary in the
stable range. Thus a whole-filtration norm estimate becomes
superpolynomial when $Q/(\log N)^2\to\infty$.
More concretely, choose fixed nonzero
$0\le w\in C_c^\infty((a,b))$, $0<a<b<1/2$, and put

$$
J_{N,w}=N^{-2}\sum_mw(m/N)(|p_m|^2-m).
$$

It is the fixed real even Schwartz pair comparison with
$\widehat\varphi(\xi)=w(|\xi|)/2$. Exactly,

$$
\mathsf P_QJ_{N,w}=0\quad(Q<aN),\qquad
\|J_{N,w}\|_2^2=N^{-4}\sum_m m^2|w(m/N)|^2.
$$

Hence every sublinear degree misses this same microscopic observable.
Its Haar norm is $O(N^{-1/2})$, but its clock value tends to
$-\int_a^b\xi w(\xi)d\xi<0$.

Permutation cut-and-join, transported through the Wick isometry, gives
the attained decay interval $q\pm q(q-1)/N$ on
$\mathcal H_{q,N}\ominus\mathcal H_{q-1,N}$. Each participating
pair term has degree $m$, so

$$
\|P_tJ_{N,w}\|_2\le e^{-a(1-b)Nt}\|J_{N,w}\|_2.
$$

A left inverse recovering this particular local test therefore has
Haar-$L^2$ norm at least $e^{a(1-b)Nt}$. This is a norm obstruction,
not actual point evaluation. The specific signed vector
$J_{N,w}(U_N)$ remains unestimated, as do the full higher-order
counterterms. The [review](../../archive/record/growing_degree_review_20261005.md)
checks the new analytic implications; the
[finite packet](../../archive/evidence/executions/20261005/degree-growth/manifest.json)
does not certify their all-degree limits, priority or BGS.
The complete deterministic target remains OPEN.

## Exact Heisenberg pair heat compensation and the actual smoothed band

**Claim ID:** `BGS-FLOW-021`. The
[full proof](heisenberg_pair_heat_formula.md) diagonalizes the particular
stable pair vector $Q_m=|p_m|^2-m$, $2m\le N$, directly from
determinant-ratio hook modes. Define

$$
H_m(A;y)=\frac{[x^m]}{1-y}
 \frac{\det(I-yxA)}{\det(I-xA)},\qquad H_m(A;1)=p_m(A),
$$

$$
K_m(A;y)=|H_m(A;y)|^2-my^{m-1}
 -(1-y)^2\sum_{k=1}^{m-1}(m-k)y^{m-k-1}|H_k(A;y)|^2.
$$

The complete pointwise identity, including every Wick contraction, is

$$
P_tQ_m(A)=e^{-t[m+m(m-1)/N]}K_m(A;e^{mt/N}).
$$

It holds at repeated eigenvalues and does not require a minimum gap.
The $m^2$ orthonormal modes have rates
$m+m(m-1-r-s)/N$, $0\le r,s<m$, with their repeated-sum
multiplicities retained. In particular

$$
\|P_tQ_m\|_2^2=e^{-2mt}
 \left[\frac{\sinh(m^2t/N)}{\sinh(mt/N)}\right]^2.
$$

This is a Haar-$L^2$ identity, not point evaluation. The local band
has an exact triangular limiting heat spectral measure at time $s/N$.
The clock value is separately $P_tQ_m(C_N)=-me^{-mt}$.

The same determinant formula also gives a quantitative actual-start
estimate. Suppose $|p_j(A)|\le Nd$ through $j\le J$ and put
$\vartheta=a(1-b)$ for fixed $0<a<b<1/2$. If $0<t\le1$ and

$$
d(1+\log J)+\frac{8e^{-aJt/4}}{aJt}\le\vartheta t/16,
$$

then throughout $aN\le m\le bN$,

$$
|P_tQ_m(A)|\le\left[e^b(at)^{-2}+N^2/2+N\right]
 e^{-\vartheta Nt/4}.
$$

The proof reflects the numerator outside the unit disk and takes the
coefficient circle at $e^{-3(m/N)t/4}$. The factor $e^b$ retains the
finite-dimension exponent correction. FLOW-020's actual exponential
trace bound gives $J_N=\lfloor\log N/[2(\alpha+1)]\rfloor$ and
$d_N=C_0N^{-1/2}$. At
$t_N=\max(32,8/a)\log J_N/J_N$, the entire actual smoothed stable
band agrees with the CUE form factor to $o(N^{-H})$ for every fixed
$H>0$. The time constant depends on the band endpoint $a$; no effective
starting dimension or unperturbed universality is inferred.

For every sublinear trace window there are two simple globally uniform
spectra with identical trace data and common exponential bounds, but
one unperturbed pair vector has a negative clock limit while the other
grows as $L\int w>0$. Both smoothed vectors vanish at this schedule.
Thus the full signed noise defects remain distinguishable even when
all the specified short-trace data match. The proof and
[programme](../../archive/record/heisenberg_pair_program_20261005.md) preserve this
input limitation without presenting a chaotic counterexample.

For the original $U_N$, the determinant formula makes the full signed
defect explicit, but does not estimate it. The actual
$N^{-2}\sum_mw(m/N)(|p_m(U_N)|^2-m)$, other Fourier bands and all
higher factorial counterterms remain open. Exact determinant
self-inversiveness supplies no missing uniform quantum remainder.
The complete deterministic BGS target remains OPEN.

## Actual Weyl coercivity, regularized transfer and common-noise invariants

**Claim ID:** `BGS-FM-018`. The
[full proof](frozen_operator_transfer_coercivity.md) keeps the actual
$U_N=e^{i\tau NA_N}M_N$, $\tau=10^{-80}$, and its ordinary Weyl dictionary.
Use normalized Hilbert--Schmidt norm on the traceless space,
$\mathcal P_N=\operatorname{Ad}U_N$, and let $\Pi_R^0$ project onto
$0<|\nu|\le R$ in the centered integer-label Weyl basis. Set

$$
\mathscr L_N=\frac{N^2}{2}\sum_{j=1}^2
 (2I-\operatorname{Ad}T_N(e_j)-\operatorname{Ad}T_N(e_j)^*),\quad
\mathcal T_{u,N}=e^{-u\mathscr L_N}\mathcal P_N.
$$

There are fixed $c,\gamma>0$ and an eventual odd-dimensional threshold
such that, at $T_N=\lfloor c\log N\rfloor$,
$R_N=\lfloor N^\gamma\rfloor<N/4$,

$$
\sup_{|\zeta|=1}
 \left\|\frac1{T_N}\sum_{j=0}^{T_N-1}
        \zeta^{-j}\mathcal P_N^j\Pi_{R_N}^0\right\|^2\le\frac1{16}.
$$

The proof controls every linear combination in the growing band,
using the exact sin commutator, uniform Egorov and product-Sobolev-norm
classical correlations. It introduces no independent-eigenphase input.
For every complete traceless adjoint spectral arc of angular width
$2/T_N$, its low-frequency mass is at most one quarter. Consequently
its diffusion energy is at least $6R_N^2$ times its squared norm,
including every traceless commuting operator. Arbitrary degeneracies
are allowed; the positive exponent and startup are noneffective.

For every $u>0$, the elementary dissipation argument gives

$$
\inf_{|\zeta|=1}\sigma_{\min}
 (\mathcal T_{u,N}|_{\mathcal H_N^0}-\zeta I)
 \ge d_{u,N}:=\min\{(128T_N^2)^{-1},(1-e^{-16uR_N^2})/8\}.
$$

No normality is assumed. Two ordered Gaussian Hamiltonian kicks built
from the real and imaginary parts of $T_N(0,1)$ and $T_N(1,0)$ realize
$\mathbb E\operatorname{Ad}V_{u,\xi}=\mathcal T_{u,N}$ exactly.
For $u_N=N^{-\alpha}$, $0<\alpha<1+2\gamma$, one has
$Nd_{u_N,N}/\log N\to\infty$. Thus the traceless quadratic block
$I-e^{-s/N+i\omega/N}\mathcal T_{u_N,N}$ has minimum singular value
at least $d_{u_N,N}/2$ eventually, for fixed $s\ge0$ and real $\omega$.
This is phase-space diffusion, distinct from FLOW-021 matrix heat.

The full-band classical generator comparison has an actual linear-in-N
discrepancy. The channel trace at Heisenberg time tends to $1$ in the
stated noise regime, rather than the spectral ramp, because fresh-step
noise and fixed-matrix spectral statistics are different. O25 gives an
exact finite discriminator: uniform Weyl and Weyl-Fourier ensembles
have the same averaged adjoint, while their fourth-power trace moments
are respectively $1$ and $N^2$. Their rank-one nonlinear determinant factors
also differ. These controls are not perturbations of the actual map.
A gapped Hessian alone does not determine the nonlinear integral.

Retaining the same Gaussian parameters in $k$ copies instead yields
the ordered common-noise channel

$$
\mathbb E\operatorname{Ad}(V_{u,\xi}^{\otimes k})
 =e^{-uN^2Q_{q,k}/2}e^{-uN^2Q_{p,k}/2}
       \operatorname{Ad}(U_N^{\otimes k}),
$$

where $Q_{q,k},Q_{p,k}$ are sums of squares of collective commutator generators.
For $k=2$ the pair factors do not commute. Full Gaussian support and
explicit Weyl Lie generation prove, for every finite odd $N\ge3$, $u>0$,
that its whole peripheral space is exactly
$\operatorname{span}\{I,\mathsf S_N\}$, with eigenvalue $1$. This also
covers composite $N$. On the orthogonal complement this argument gives a positive
finite-N singular gap. The uniform shrinking-noise rate left open at this
checkpoint is subsequently proved for the original two-kick law in FM-020.
Independent-copy tensorization would erase these common-ensemble moments.

The [source review](../../literature/frozen_operator_transfer_sources_20261006.md)
credits prior noisy-relaxation methods and checks the exact classical
mixing leaf. The [internal audit](../../archive/record/frozen_operator_transfer_review_20261006.md)
reconstructed O1--O29 relative to the inherited Anosov/Gibbs inputs.
Exact finite controls do not prove the analytic asymptotics or priority.
The microscopic reduced rate for the original two-kick law was open at this
checkpoint and is subsequently closed in FM-020. Higher-copy quantitative
rates, the full nonlinear functional and the original signed Heisenberg
noise defect remain OPEN. No deterministic
BGS conclusion follows from the regularized gap or finite uniqueness.

## Uniform collective diffusion and a refined common-noise microscopic mass

**Claim ID:** `BGS-FM-019`. The
[full proof](collective_diffusion_gap.md) keeps both physical copies under
the same noise. For the collective sums of the real/imaginary parts
of $Z=T_N(0,1)$ and $X=T_N(1,0)$, put

$$
A_N^{\mathrm{diff}}=\frac{N^2}{2}\sum_{\ell=1}^2
 (\operatorname{ad}H_\ell^{[2]})^2,\quad
B_N^{\mathrm{diff}}=\frac{N^2}{2}\sum_{\ell=3}^4
 (\operatorname{ad}H_\ell^{[2]})^2,\quad
L_N=A_N^{\mathrm{diff}}+B_N^{\mathrm{diff}}.
$$

These are diffusion superoperators, distinct from the physical kick
Hamiltonian. Let $Q_N$ project onto the whole normalized-HS orthogonal
complement of $\operatorname{span}\{I,\mathsf S_N\}$. There is a
universal $c_0>0$ such that, for every odd $N\ge3$,

$$
\ker L_N=\operatorname{span}\{I,\mathsf S_N\},\qquad
L_N\ge c_0Q_N.
$$

This follows analytically from $N^2$ exact total-Weyl blocks of dimension
$N^2$, including composite N. Translation and a sign gauge give weighted
integral or half-integral lattices with cross antiperiodic holonomy.
A dyadic annular Poincare inequality has no logarithmic loss. Nonzero
even total labels have an additional positive form whose compression
on the two otherwise invariant directions gives a uniform bound.
The sole zero block represents identity/swap.

The original ordered two-pair law is still not the exponential of the
sum. Exact pair-kernel angle $N^{-1/2}$ gives the explicit bound

$$
\begin{aligned}
C_{N,u,1}&=e^{-uA_N^{\mathrm{diff}}}e^{-uB_N^{\mathrm{diff}}}
       \operatorname{Ad}(U^{\otimes2}),\\
\inf_{|\zeta|=1}\sigma_{\min}
 [(C_{N,u,1}-\zeta I)|_{\operatorname{ran}Q_N}]
&\ge\frac{(1-N^{-1/2})(1-e^{-uN^2q_N})}{10},\\
q_N&=16\sin^2\frac{\pi}{2N}\sin^2\frac{\pi}{N}.
\end{aligned}
$$

Its small-u lower bound has order $u/N^2$. The subsequent FM-020 result below
closes a stronger microscopic m=1 rate. FM-019 also closes a quantitative
obligation for an explicitly **refined** ensemble:
sample m independent Gaussian four-vectors, keep their complete sequence
common to the copies, and multiply their sub-kicks before the single U.
The higher-copy law changes, while its one-copy channel remains exactly
$D_{u,N}\operatorname{Ad}U$ at every m. Its two-copy channel is

$$
C_{N,u,m}=
 (e^{-(u/m)A_N^{\mathrm{diff}}}e^{-(u/m)B_N^{\mathrm{diff}}})^m
       \operatorname{Ad}(U^{\otimes2}),\qquad
\|C_{N,u,m}Q_N\|\le e^{-c_0u}+64\pi u^2N^3/m.
$$

The error uses a direct collective-Weyl commutator bound and contraction
Duhamel, not a formal interchange of N and the product limit. At
$u_N=N^{-\alpha}$, $0<\alpha<1$, $m_N=N^3$, the error is $o(u_N)$.
For fixed $s\ge0$, real $\omega$, $z_N=e^{-s/N+i\omega/N}$,

$$
\sigma_{\min}[(I-z_NC_{N,u_N,m_N})|_{\operatorname{ran}Q_N}]
\ge c_0u_N/4,
$$

eventually, so its mass dominates $N^{-1}$. This holds for any U,
and in particular for the unchanged actual fixed-coupling $U_N$.
No normality or simple-spectrum assumption is used.

For each fixed smooth symbol a the refined actual-map ensemble satisfies

$$
\mathbb E\|\operatorname{Ad}(\widetilde V_{N,u,m})\operatorname{Op}_N(a)
       -\operatorname{Op}_N(a\circ G)\|_{HS}^2
\le C_a(u+N^{-4}),
$$

uniformly in m. This precise retention of the classical map follows
from exact one-copy averaging and inherited one-step Egorov. It is
normalized-HS mean square on fixed smooth observables, without a
long-product Egorov or microscopic operator-norm statement.

The [internal review](../../archive/record/collective_diffusion_review_20261006.md)
reconstructed D1--D25; the [source check](../../literature/collective_diffusion_sources_20261006.md)
credits prior moment-semigroup/design and shear-mixing methods without
importing an external gap theorem. Exact finite controls and float64
diagnostics are separate. The full nonlinear quenched functional,
higher-copy quantitative rates and actual original signed noise defect
remain open. The universal regulator gap does not estimate the original
$J_{N,w}(U_N)$; TRACE-005 and BGS-BGS-001 retain their OPEN status.

## Original ordered two-pair microscopic mass

**Claim:** `BGS-FM-020`. The [canonical proof](original_channel_gap.md) keeps the original ordered common-noise law with m=1. Put
$$
\ell_N=1+\log N,\qquad \lambda_N=(1024\ell_N)^{-2}.
$$
For every odd $N\ge3$, $u\ge0$ and unitary U,
$$
\|e^{-uA_N^{\mathrm{diff}}}e^{-uB_N^{\mathrm{diff}}}Q_N\|
\le 1-\frac{1-e^{-2u\lambda_N}}{50}.
$$
The quantity $(1-e^{-2u\lambda_N})/50$ is a lower bound for the unit-circle singular gap after right multiplication by $\operatorname{Ad}(U^{\otimes2})$, and for $I-zC_{N,u,1}$ when $|z|\le1$. At $u=N^{-\alpha}$, $0<\alpha<1$, this displayed lower bound is asymptotic to $u/(25\cdot1024^2\ell_N^2)$ and dominates $N^{-1}$. This is not an asymptotic formula for the actual gap.

In every total-label block, the number of positive eigenvalues of either pair generator below $\lambda$ is at most $4N\sqrt\lambda(1+\log N)$. The shifted integral/half-integral lattice count treats nonzero axes separately. The explicit eigenbases $\delta_a\otimes\mathrm{Fourier}_j$ and $\mathrm{Fourier}_i\otimes\delta_b$ have every overlap of modulus $1/N$. Their low-positive ranks and the existing exact kernel angle therefore give a low-spectral projection angle below $4/5$ on Q. The two-contraction loss estimate yields the stated ordered-product bound without a Trotter approximation.

The [independent internal review](../../archive/record/original_channel_gap_review_20261006.md) reconstructs all parity sectors, projection reduction and loss constants. Exact rational counting checks and float64 spectral diagnostics have distinct scopes. Neither the summed-generator gap nor the refined noise law is used. The bound holds for every U and supplies no model-specific signed spectral estimate. Higher-copy quantitative control, the nonlinear quenched functional, original noise removal and deterministic BGS remain open.

## The exact deterministic noise-removal obligation

**Claim ID:** `BGS-FLOW-015`. The
[full proof](microscopic_noise_removal.md) retains the unchanged $U_N$
and the positive uniform-origin local Laplace test $\Phi_{N,f}$.
For normalized unitary Brownian motion, let
$P_tF(A)=\mathbb E F(B_tA)$ and

$$
G_N=\frac1{2N}\sum_j\partial_j^2+
\frac1{2N}\sum_j\sum_{k\ne j}
\cot\frac{\theta_j-\theta_k}{2}\partial_j.
$$

The generator applied to the smooth Laplace function extends through
collisions by cancellation of its paired derivative differences.
At each fixed dimension, the exact signed identity is

$$
\mathfrak D_{N,f}(A,t)=\int_0^tP_s(G_N\Phi_{N,f})(A)ds
=P_t\Phi_{N,f}(A)-\Phi_{N,f}(A).
$$

FLOW-014 applies directly to the uncentered $U_N$ using FM-007's
logarithmic trace estimate. Consequently its deterministic weak local
Sine$_2$ law is equivalent to $\mathfrak D_{N,f}(U_N,t_N)\to0$
for every nonnegative $f\in C_c^\infty$, at the proved logarithmic time
$t_N=8g_N$. The modulus stays outside the full signed integral.
This equivalence does not establish its vanishing or the stronger
unbounded factorial-moment target TRACE-005.

The full mixed-trace generator splits and merges factor positions,
including the factor $p_0=N$ on opposite-index merging. It preserves
the finite spaces of charge-zero products with positive degree at most q.
Those spanning symbols need not be independent when $q\ge N$;
finite closure does not give uniformly bounded complexity or a
fixed-correlation-order closure. The exact inclusion-exclusion/Fourier
formula still involves signed mixed traces with indices of order N.
FM-007's $e^{Cm}$ error control does not reach that range.

Four precise boundaries follow.

1. For a test supported in width $w<1$, a spectrum with minimum unfolded
   gap greater than w has $\Phi_{N,f}=1-a_f$ on an open neighborhood,
   where $a_f=\int(1-e^{-f})$. Hence every initial generator iterate and
   right heat derivative is zero. Nevertheless the simple family
   $A_N=\operatorname{diag}(e^{iN^{-4}},e^{2\pi i/N},\ldots,
   e^{2\pi i(N-1)/N})$ has all positive traces nonzero and the whole
   logarithmic trace window, but whenever $t_N\to0$, $Nt_N\to\infty$,

   $$
   \mathfrak D_{N,f}(A_N,t_N)\to\delta_f
   \ge(1-a_f/3)e_2>0,
   $$

   $$
   e_2=\frac12\iint h(x)h(y)
   \left[1-\left(\frac{\sin\pi(x-y)}{\pi(x-y)}\right)^2\right]dxdy,
   \qquad h=1-e^{-f}.
   $$

   The proof uses the prior clock theorem and a uniform-origin
   $O_f(N^{-3})$ comparison. It refutes the heat-jet transfer shortcut.
   Its strict-gap hypothesis is not established for the actual map.
2. At a deterministic matrix put $X=|p_1|^2$, $W=X^2$ and
   $Z=\Re(p_2\bar p_1^2)$. The exact equations
   $G_NX=1-X$ and $G_NW=-2W-2Z/N+4X$ give

   $$
   \max\{|G_NX|,|G_NW|\}\ge(\sqrt{17}-1)/4-2K^3/N
   \quad\text{if } |p_1|+|p_2|\le K.
   $$

   FM-013 makes this an eventual actual-map bound with K=20.
   Unscaled full-class stationarity fails; the normalized microscopic
   mixed loop hierarchy remains a possible route.
3. The normalized character of highest weight $(r,0,\ldots,0,-r)$
   has sup norm one and heat multiplier
   $e^{-tr(r+N-1)/N}$. At $r=N$, any sup-norm left inverse containing
   this mode has norm at least $e^{(2N-1)t}$, exceeding every fixed
   polynomial at the chosen logarithmic time. This standard character
   calculation concerns a global growing-degree function space,
   not instability for one fixed local Laplace test.
4. The stationary periodic point field of every finite deterministic
   spectrum has infinite relative entropy to Poisson on every interval
   of length at least two, and infinite specific entropy. An adjacent
   gap $d\le1$ produces an event of a fixed pair distance with positive
   probability $(2-d)/N$, whereas Poisson gives that event probability zero.
   The published Sine-beta free-energy minimizer characterization does
   not supply finite-entropy near-minimality of those raw fields.
   A limit-level or justified regularized variational argument remains open.

The [source audit](../../literature/noise_removal_sources_20261005.md)
credits the character heat input and entropy definition. A bounded packet
checks 348 independent exact radial/trace identities, 630 charge-closure
cases, literal low-trace rows, finite character and rational gap controls,
and separate quadrature diagnostics. Two internal proof passes checked
the new implications. These controls do not establish the outstanding
model-specific defect estimate, external referee validation or priority.

## Classical action completion and the ideal Fourier alphabet

The [Heisenberg-note audit](../../record/heisenberg_note_review_20260930.md)
retains three scoped results. For the unchanged physical symbol, actual
q-circle separation at least $1/7$ gives

$$
\max_{1\le j\le14}|D_q^j\Delta_\delta g|\ge\kappa_0,\qquad
\max_{2\le j\le15}|D_q^j(\Delta_\delta g+\ell q)|\ge\kappa_0,
\quad \kappa_0=\frac{4}{3}\frac{(\sqrt{101}\sin(\pi/7)-1)/100}
{6409325/2286144}.
$$

The [finite-type proof](frozen_phase_finite_type.md) (`BGS-FM-014`)
includes uniform scalar cancellation of order $1/14$ for the plain phase
and $1/15$ with arbitrary linear additions. It also limits the submitted
half-shift Hessian argument to its local Morse--Bott neighborhoods.

The [classical action theorem](frozen_commutator_action.md) (`BGS-FM-015`)
constructs a local mixed-coordinate generating function for
$\Phi_{g_\delta}^t\circ\Phi_g^{-t}$ with

$$
s_{t,\delta}=t\Delta_\delta g+E_{t,\delta},\qquad
\|E_{t,\delta}\|_{C^{15}}\le10^{61}t^2,\qquad
\max_{1\le j\le15}\|D_q^jE_{t,\delta}\|_\infty\le10^{49}t^2.
$$

The analytic flow construction holds for $|t|\le10^{-8}$; finite type
is preserved for $0<|t|\le10^{-52}$, including the maintained
$t=\tau/(2\pi)$. This is a classical chart statement. A uniform quantum
torus FIO with controlled amplitudes and an operator norm gap is still
missing. Different strip labels do not imply the separation hypothesis.

The [ideal-alphabet theorem](offdiagonal_digit_fup.md) (`BGS-FUP-001`)
uses Cohen's pinned prior Fourier criterion and a corrected limiting-set
geometry proof. For $\mathcal A_M=\{(r,s):r\ne s\}$ and $N=M^k$:

| Base | Ideal two-dimensional Fourier compression |
|---|---|
| Odd $M\ge3$ | Some $C N^{-\beta}$ bound with $\beta>0$ |
| $M=2$ | Exact norm $\sqrt{2/N}$ for $k\ge1$ |
| Even $M\ge4$ | Exact norm 1 at every scale, by an explicit Fourier-supported unit vector |

In base 7 the limiting set contains a skew line of direction $(1,-6)$;
the submitted exclusion of such lines is false. Absence of perpendicular
pairs, with closed-drawing boundary issues handled, is the relevant prior
criterion. The 2026 anisotropic Jin--Zhang--Zhang theorem assumes unequal
bases and cannot be specialized directly to this equal-base alphabet.
The [source audit](../../literature/heisenberg_note_sources.md) pins the exact
theorems and limits their source-to-model use.

The [supporting lemmas](../trace-bridge/heisenberg_trace_support.md) give the complete
finite factorial CUE cycle benchmark, corrected raw/ordinary Weyl
dictionary, an explicit conditional Fejer error budget, and near-unitary
transfer for positive and negative times. None supplies the remaining
actual-map quantum normal form, universal renewal weights, CUE plateau or
joint traces at every order. BGS-TRACE-005 and BGS-BGS-001 remain open.

## Prime-resonant blocks and the actual sector obligation

The [prime-resonant audit](prime_resonant_sector.md) (`BGS-TRACE-009`)
retains the exact left-to-right block
$$
C_{p,d_p}=\prod_{j=0}^{d_p-1}e^{i\tau p M_p^jA_pM_p^{-j}},\qquad
U_p^{rd_p}=\zeta_p^r C_{p,d_p}^r.
$$
The known order relation $d_p\mid p-(2/p)$ and the integer determinant
give $d_p>2\log p/\log(3+2\sqrt2)$. For a compact window
$K\subset[a,b]\subset(0,\infty)$, let $S_p(K)$ be the normalized
absolute resonant comparison and $E_p(K)$ the normalized actual
trace-square mass. Then
$$
|S_p(K)-E_p(K)|\le(b-a)/d_p+1/p.
$$
Thus the whole-sector comparison vanishes exactly when its actual
mass does. A single deterministic trace need not equal its CUE ensemble
expectation. The correct reference block is a Haar power, whose smaller
independent component law is Rains' prior theorem; it is not Haar CUE
of dimension $p$.

The exact Fejer pullback is an average of microscopic pair kernels
centered at all rational shifts $h/d_p$. A baseline $1+o(1)$ for that
comb would dispose of the sector; this quantitative hypothesis remains
unproved for the frozen map. Conversely, a trace of size at least $cp$
at positive bounded Heisenberg times on an infinite prime subsequence
would already obstruct the pair law through a positive time-mass.
Finite coherence at $|\tau|p^2\ll1$ is not such a subsequence.

The selected invariant -98 and candidate prime list were reproduced
exactly. At 29 the selected orbit sum is 903/1000; at 97 the norm-colliding
candidate points lie in another orbit and the sum is 9/10. Neither
prime needs exclusion from the scalar test. The stronger scalar-power
exclusion is prior FM-010 and gives no upper trace bound.
Nonresonant powers, composite dimensions and higher joint correlations
remain outside this reduction. TRACE-005 and BGS-BGS-001 remain open.

## A universal boundary on the norm used for the deterministic target

[TRACE-010](../trace-bridge/signed_heisenberg_comparison.md) proves that the unaveraged
all-order absolute CUE trace criterion is impossible. If
$N^{-2}\sum_{j\in[N/8,N/2]}||p_j|^2-j|\to0$, then
$$
\liminf N^{-1/2}N^{-3}\sum_{m,n\in[N/8,N/4]}
|D_N(m,n,-m-n)-2(N-m-n)|\ge1/1024.
$$
The same obstruction grows as $N^{k/2-1}$ at every fixed $k\ge3$
on the stated positive cones. It does not refute BGS: the exact
microscopic bridge uses the weighted **signed** sum, with a modulus
outside the whole sum. TRACE-003's absolute sufficient implication
remains correct, including averages taken before the modulus; its
simultaneous unaveraged all-order premise is excluded.

The continuation calibrates the signed factorial cubic with an exact
Haar-CUE complex variance for arbitrary low-band weights. Its reference
root mean square scale is $O(N^{-1/2})$, with variance
$O(1/(Nd)+1/N^2)$ on the three resonant strips. These are reference
laws, not estimates for this map. A formal quadratic-phase trace table
exhibits rapid signed cancellation but fails moment positivity already
at $N=3$; it is not a unitary construction.

The next direct model-specific attack is the full signed factorial cubic,
separating $d_p\mid m$, $d_p\mid n$, and $d_p\mid m+n$ with the actual
ordered block and retaining the nonzero CUE counterterms above the ramp.
The pair-sector mass alone loses a factor of order $\sqrt{N/d}$ in the
available absolute Cauchy--Schwarz estimate. No such signed actual-map
bound is proved. TRACE-005 and BGS-BGS-001 remain open.

## Resonant cubic deletion from local spectral density

**Claim ID:** `BGS-TRACE-011`. The [full proof](../trace-bridge/resonant_cubic_density_control.md)
closes a conditional sector question and identifies a sharp tail obstruction.
It gives no unconditional Heisenberg estimate for the frozen map.

For the occupancies $n_h$ of the $N$ intervals of length $1/N$, put
$M_s=N^{-1}\sum_h n_h^s$. Fix $0<a<b$, $2b<1$, positive times in
$[aN,bN]$, and let $E_N=N^{-2}\sum_{j\in[aN,2bN],d\mid j}|p_j|^2$.
For every compact smooth complex weight W, the signed union of the three
resonant strips satisfies
$$
\left|N^{-3}\sum_{\substack{m,n\in[aN,bN]\\d\mid m\text{ or }d\mid n\text{ or }d\mid(m+n)}}
 W(m/N,n/N)p_mp_n\overline{p_{m+n}}\right|
 \le C_W\sqrt{E_N M_4}.
$$
The modulus is outside the entire sum. More generally, for $3<s\le4$,
the bound is $C_{W,s}E_N^{(s-3)/(s-2)}M_s^{1/(s-2)}$.
It has no cardinality loss. With $Q_N=N^{-2}\sum_{j\in[aN,2bN]}|p_j|^2$
and $\ell=|[aN,bN]\cap\mathbb Z|/N$, the factorial counterterms cost at most
$$
\|W\|_\infty\left[3\ell E_N+6(\ell/d+1/N)Q_N
                   +12b\ell(\ell/d+1/N)\right].
$$
Therefore $d$ tending to infinity, $E$ tending to zero and bounded $M_s$ for
some $s>3$ delete the full resonant factorial cubic. Critical cubic uniform
integrability is an alternative to the higher moment. Bounded $M_3$ alone fails.

The proof retains phases. A positive Gaussian density at scale 1/N has
Fourier coefficients $e^{-(m/N)^2}p_m/N$, and its $L^s$ norm to the $s$ power
is comparable to $M_s$. Smooth frequency filters have uniformly integrable
convolution kernels. The projection onto $d$-divisible modes is the positive
average over shifts $h/d$. Parseval supplies its $L^2$ bound by the square root
of $E$; Holder supplies $L^4$ bounds for the other two factors. General $W$ follows
by Fourier inversion with translation-independent kernel norms. The union
indicator equals the three strip indicators minus twice the common
intersection. Direct incidence counting gives the displayed counterterm
budget, including the $m+n$ strip.

The critical obstruction is realizable. Take $N=dq^3$, $q$ copies of a $d$-clock
and an $(N-dq)$-clock background. Its active traces are
$dq\,\mathbf1_{d\mid m}$, its $E$ is $O(1/q)$, $M_3$ is bounded and $M_4$ has order $q$.
Yet its resonant factorial cubic tends to the integral of $W$. Tiny phase
perturbations make the spectrum simple and preserve these limits.
The interpolation exponents have constant-order budget on this family.

There is a stronger variant: for odd $q=2^l+1$, $d=q$ and $N=q^4$, select
an $(N-q^2)$-dimensional CUE background instead. Deterministic simple
realizations exist which satisfy every compact smooth signed CUE pair
comparison and have vanishing resonant mass and bounded $M_3$, while both
the resonant and full-box factorial cubic tend to the integral of $W$ for
$0<a<b<1/4$. All-band pair variance follows from a finite projection
cumulant bound $|\kappa_4|\le26(N-q^2)$. The second/fourth/sixth mixed
cubic moments use Diaconis--Evans only when $4bN\le N-q^2$.
Microscopic count covariances are controlled by positive block determinants,
not by independent-bin assumptions. Uniform negative-Sobolev bounds and
summability justify all smooth cubic weights. These are abstract spectra,
not the frozen map, prime-period theorems or weak-process counterexamples.

For the actual primes, the oriented block from TRACE-009 gives exactly
the $E$ above. The needed block-mass bound and spectral density tails remain
open. The quantitative alternative $E=O(1/d_p)$ with $M_4=o(d_p)$ also suffices.
When $d_p$ is comparable to $p$, bounded $Q$ and $E$ tending to zero already close
the sector by the earlier finite-cardinality budget. The new mechanism
addresses growing sectors without assuming they exhaust the prime orders.
Nonresonant signed cubic cancellation, other cones, composites and every
higher factorial order remain separate obligations. A raw $k$-factor version
has budget $C_{W,k}\sqrt{E_N M_{2(k-1)}}$, but does not automatically treat
proper subset resonances and CUE counterterms. TRACE-005 and BGS-BGS-001
remain open; no change to the coupling, unfolding or symmetry class is made.

## Folded-square refinement and block crowding

**Claim ID:** `BGS-TRACE-012`. The [proof](folded_quadratic_resonance_control.md)
sharpens the preceding sufficient density input. With the same positive
Gaussian density and arithmetic projection, put
$G_d=\|P_d(\rho_N^2)\|_2^2$. For every smooth compact complex weight,
the signed three-strip cubic satisfies
$$
|Z_N(W)|\le C_W\sqrt{E_NG_d},\qquad
1\le\|\rho_N\|_2^4\le G_d\le\|\rho_N\|_4^4.
$$
The modulus stays outside the full sum. The factorial counterterm budget
from TRACE-011 is unchanged. Since $Q_N\le e^{8b^2}\sqrt{G_d}$,
$E_NG_d\to0$ and $(1/d+1/N)\sqrt{G_d}\to0$ suffice for deletion.
For actual prime orders $d\le N+1$, $G_d=o(d^2)$ suffices for the
second condition. These actual-map estimates are not proved.

The improvement comes from moving the self-adjoint projection onto
the product of the other two filtered factors. Positivity of the
multiplier-kernel majorants gives
$\|P_d(F_uF_v)\|_2\le C_{u,v}\|P_d(\rho_N^2)\|_2$.
Projected factors and the common intersection obey the same estimate.
Fourier inversion with modulation-independent kernel norms treats W.
An explicit simple-spectrum separation uses $N=L^4$, $d=L^3$, $K=L^2$:
an $(N-K)$-clock plus a tiny split cluster gives $E_NM_4\gtrsim L$,
but $E_NG_d=O(L^{-2})$ and a vanishing resonant factorial cubic.
This abstract spectrum is not claimed to satisfy CUE pairs or be the map.

Write $C=U^d$ and $R=N/d$. For $C=\zeta^{-1}U^d$, rotate the original
phases by a d-th-root phase of $\zeta^{-1}$; $E$, $Q$ and $G_d$ are unchanged.
The normalized block density is
$f_{C,R}(u)=d^{-1}\sum_{j,v}\eta(R(u+dx_j+v))$.
For $g_h(u)=\rho_N((u+h)/d)$ define
$B_d=d\sum_hg_h^2/(\sum_hg_h)^2$. Then exactly
$$
P_d\rho_N(x)=f_{C,R}(dx),\qquad
G_d=\int B_d(u)^2 f_{C,R}(u)^4du,\qquad 1\le B_d\le d.
$$
The block spectrum does not determine root allocation $B_d$.
Concentrated and balanced lifts of the same $C=I$ give a $d^2$ energy
ratio when $N/d$ tends to infinity. Keeping only the block density
therefore loses relevant information. Equivalent positive formulas are
$$
G_d=\frac1d\sum_{h=0}^{d-1}\int\rho_N(x)^2\rho_N(x+h/d)^2dx
=\sum_{r\in\mathbb Z}|\widehat{\rho_N^2}(rd)|^2.
$$
The proof expands the latter as an absolutely convergent fourth
joint-trace energy, providing an explicit dynamical target.

A separate obstruction needs no root-allocation assumption. If K block
phases lie in an arc of turn length $\varepsilon d/N<1$, the positive
anchored factorial r-point measure satisfies
$$
\mu_{N,r}([-\varepsilon,\varepsilon]^{r-1})
\ge\frac{(d-s)(t)_r+s(t+1)_r}{N}
\ge\frac{(K-(r-1)d)_+^r}{Nd^{r-1}},\quad K=dt+s.
$$
This follows by lifting the arc to d microscopic intervals and
balancing their counts, using discrete convexity of the falling factorial.
When $d=o(N)$, $\varepsilon\to0$ and
$K\ge c(Nd^{r-1})^{1/r}$, this excludes Sine factorial comparison.
The argument uses a fixed smooth positive neighborhood before shrinking
it; no weak-process conclusion is inferred from moment mass alone.

The Sine cubic cube mass, and the finite CUE expectation of that mass,
are at most $(3\pi^6/5)\varepsilon^8$. A probability-frequency Gram
identity, Newton divided differences and Hadamard prove this uniform
nonoptimal bound. The actual $p=239$, $d=7$ operator gives a finite
application: $\|A_p+I/10\|\le26/25$ and telescoping put all $K=p$ block
phases in the required arc with $\varepsilon<3\cdot10^{-76}$.
Its factorial cubic mass is at least $254694/239$, while the finite
CUE expectation is below $10^{-600}$. This is analytically certified
at the actual coupling; it is finite coherence, not an infinite-prime
BGS obstruction. The balanced count is a minimum, not a computation
of the actual root multiplicities.

The available degree-$L$ ordered Duhamel remainder is at most
$H^{L+1}/(L+1)!$, with $H=(26/25)|\tau|Nm$. At Heisenberg times
$m\asymp N$, $H$ grows as $|\tau|N^2$; a fixed-degree certificate
does not decay. Fixed orbit moments alone do not justify the required
growing word expansion. Nonperturbative E/G estimates, nonresonant
signed cancellation and the complete TRACE-005/BGS-BGS-001 goals
remain open. The [review](../../archive/record/folded_quadratic_review_20261001.md)
separates proof, finite controls and prior work.

## Fixed-time bounded traces and quantizer overlap

**Claim IDs:** `BGS-FM-013`, `BGS-FM-016`. The [packet proof](fixed_time_wavepacket_trace_bound.md)
retains the exact frozen odd-N family and establishes
$|\operatorname{Tr}U_N^j|=O_j(1)$ for every fixed nonzero integer j.
The method is standard finite-time coherent propagation, reconstructed
with the exact ordinary Weyl symbol and boundary character.

For z=(q,p), the frame is
$$
\psi_{z,N}(x)=\left(\frac2N\right)^{1/4}\sum_{k\in\mathbb Z}
 e^{-\pi N(x/N-q-k)^2}e^{2\pi iNp(x/N-q-k)},
\qquad N\int|\psi_{z,N}\rangle\langle\psi_{z,N}|dz=I.
$$
The p integral sets x=y,k=l; the remaining Gaussian integral is exactly
1/N. Odd midpoint Weyl sampling, the invariant lattice character under
S0 mod2, and clock/shift irreducibility identify the actual matrix M_N.
A degree-five triangular packet expansion has residual O(h^4); sampling
that weighted-Schwartz residual before finite-dimensional Duhamel gives
error O(h^3). Its overlap with the original packet is bounded by
$C_{j,M}(1+\operatorname{dist}(F^jz,z)/\sqrt h)^{-M}+C_jh^3$.
Anosov nondegeneracy of fixed-time periodic points gives sublevel area
O_j(r^2), and the exact frame trace gives O_j(Nh)=O_j(1).
One-step Egorov or a first-order Gaussian approximation alone would not
justify this bound. Keeping the leading Gaussian gives the explicit
fixed-time limsup upper bound
$$
\sqrt2\sum_{z\in\operatorname{Fix}(F^j)}
\frac{\det(I+DF^j(z)DF^j(z)^{\mathsf T})^{1/4}}
{|\det(DF^j(z)-I)|}.
$$
Localized higher packets contribute O(sqrt(h)) after the trace integral;
the norm remainder contributes O(Nh^3). The classical derivative bound
and the 4/32 fixed-point counts yield eventual
$|\operatorname{Tr}U_N|<4$, $|\operatorname{Tr}U_N^2|<9$ and sum below 13.
Thus K=20 is available. No effective dimension threshold or estimate
with j of order N is supplied.

FM-007 had already proved normalized fixed-time traces tend to zero in
an actual logarithmic time window. The new bounded unnormalized input
improves the starting FLOW-003 covariance rate to |m2|=O(1/N), and closes
the fixed-trace boundedness assumptions, with subsequences for convergence
of the initial traces. It does not remove the external noise.

The [Egorov overlap lemma](egorov_overlap_rigidity.md) states that if two
fixed quantized classical maps F,G coincide on area zero, then
$$
N^{-1}\operatorname{Tr}(K_N^*L_N)\to0,\qquad
\inf_{|\zeta|=1}N^{-1/2}\|K_N-\zeta L_N\|_{HS}\to\sqrt2.
$$
If the maps differ at one point, the operator-norm liminf is at least
sqrt(2), by localized coherent states. The four actual fixed-point
Hessians show every fixed nonzero power remains non-affine under C1
conjugacy. Fixed smooth conjugators therefore give the operator separation;
fixed analytic ones also give the HS separation. N-dependent spectral
basis changes are outside these assertions.

## Coherent words despite auxiliary expansion

**Claim ID:** `BGS-TRACE-013`. The [complete counterexample](../spectral-obstructions/arithmetic_word_expansion_obstruction.md)
uses three fixed integral hyperbolic matrices
$$
R=\begin{pmatrix}4&9\\19&43\end{pmatrix},\quad
S=\begin{pmatrix}3&2\\1&1\end{pmatrix},\quad
V=\begin{pmatrix}-5&19\\-24&91\end{pmatrix},\quad VS=R.
$$
R has no integer/topological root and no topological reversor. The proofs
exhaust determinant signs and use incompatible modulo-three/seven Lucas
periods, respectively. The rational fourth root (R+8I)/21 gives
$d_p=\operatorname{ord}_pR\mid(p-1)/4$ for all primes p=1 mod20.
Thus the even Weil sector of odd dimension N=(p+1)/2 has a clock of
unfolded pitch N/d>2, failing Sine2 and its weak local law.

The non-elementary fixed generators S,V have a uniform Cayley gap by
Bourgain--Gamburd. Representation transfer and even-sector irreducibility
therefore give a uniform one-copy quantum mixing gap. Yet its two-copy
invariant rank is D2=(p+7)/4, not the Haar rank two. More generally
$$
D_{k,p}=\frac{2((p+1)/2)^{2k}+(p-3)p(p+1)/2
 +(p^2-1)2^{1-2k}\sum_{l=0}^k\binom{2k}{2l}p^l}{p(p^2-1)}.
$$
The character/frame-potential method is prior Gross--Audenaert--Eisert
mathematics. The complete class calculation gives extensive invariant
memory and, for k>=3, D_k~N^(2k-3)/4.

On the full p-space the symplectic two-copy invariant rank is 2p+1.
Adding a fixed Weyl translation only to the auxiliary channel leaves I
and swap, and compresses every other orbit by -1/(p^2-1). A two-case
Dirichlet argument gives a uniform two-copy gap gamma/18. This channel
mixes parity; the added translation never enters the selected word VS.
It therefore excludes a full-space auxiliary-gap sufficiency criterion,
without asserting a sector-preserving two-copy counterexample.

Label an algebraic eigenbasis of rho(R) by j=1,...,p and perturb by
$D_p=\exp(iA_p/p!)$, $A_p=\sum_j(j/p)|\psi_j\rangle\langle\psi_j|$.
Hermite--Lindemann proves simple spectra, nonzero traces of every positive
power and absence of scalar powers. The perturbation is analytic flat
on each fixed strip; the enlarged two-copy gap remains gamma/36.
Nevertheless, for the even sector,
$$
N^{-2}\sum_{\substack{N\le m\le2N\\d_p\mid m}}
 \left||\operatorname{Tr}((D_p\rho(R))^m)|^2-N\right|\ge2-o(1).
$$
The full p-space lower bound is 4-o(1). At every fixed nonzero time,
the regular Weil character and flat perturbation give bounded traces
1+o(1). Thus all these exact exclusions, fixed-time bounds and auxiliary
gaps coexist with coherent Heisenberg returns. Fixed nonlinear shear
conjugation preserves the joint construction, but retains smooth
arithmetic conjugacy. Earlier project nonlinear arithmetic examples
are credited. This is a different map, not an obstruction established
for the frozen operator.

The [current research audit](../../archive/record/expansion_wavepacket_review_20261004.md)
records exact rational/modular controls, finite character and channel tests,
odd coherent frames, checked source leaves and prior-scope comparison.
The actual frozen block mass, shifted microscopic energy and nonresonant
signed hierarchy remain unproved.

## Verification and remaining work

The recovered supplement includes exact arithmetic replay, an independent
C++ verifier, independent matrix assemblies and numerical identity checks.
The new quartic relation was checked in 27 finite cases and by a separate
internal algebra audit. Its source code and proof are retained. Auxiliary
kick strengths in these tests do not resolve $\tau=10^{-80}$.

The Lean module `CueLoopKernels` states the cubic positive-part identity
and a cleared-denominator elimination kernel over integers. These are a
small algebraic layer; they do not formalize the analytic loop criterion.
Current compilation results are recorded in the publication review.

The remaining task is a model-specific Heisenberg-scale cancellation
estimate for the actual mixed resolvent products, or an equally strong
direct trace comparison. No noise approximation, source theorem or finite
computation in this chapter supplies that missing estimate.

## Operator-resolution continuation

[TRACE-115/116](../trace-bridge/microscopic_unitary_stability_20261027.md) provide direct norm/positive-energy comparison and an original-family compact pair-test transfer through O(N^-2) matrix approximants, using the registered TRACE-113. The [balanced-rounding barrier](balanced_rounding_research_20261027.md) preserves polynomially many short traces at a coarser operator scale while changing the quantizer. Neither result computes the original signed Heisenberg limit.

## It suffices to test the Abel limit at positive integer heights

This is a sampling criterion for the existing pair target, not an
estimate at a tested height. For any sequence of unitary spectra, suppose
\(L_N(j)\to (1-e^{-2j})/(4j^2)\) at each positive integer \(j\) held fixed
as \(N\to\infty\). Then the same limit holds at every positive real height,
locally uniformly in height.

Let \(p_m=\operatorname{Tr}U_N^m\), and form the finite positive measure
\[
 \mu_N=N^{-2}\sum_{m\ge1}|p_m|^2e^{-2m/N}\delta_{\exp(-2m/N)}
 \quad\text{on }[0,1].
\]
Its \(j\)-th moment for \(j\ge0\) is \(L_N(j+1)\). Their prescribed limits
are the moments of the pushforward of
\(\min(t,1)e^{-2t}\,dt\) on \(t>0\) by \(y=e^{-2t}\).
This follows by integrating
\(\int_0^\infty \min(t,1)e^{-2s t}\,dt=(1-e^{-2s})/(4s^2)\).
The zeroth moment is bounded, so polynomial approximation on \([0,1]\)
gives weak convergence of \(\mu_N\) to that measure. Testing with
\(y^{s-1}\) proves the assertion for \(s\ge1\).

For a fixed \(s_0>0\), one also has a uniform bound on \(L_N(s_0)\)
from the bound on \(L_N(1)\). To see this, the exact Poisson formula is
\[
 1+2L_N(s)=\frac1{N^2}\sum_{j,k}
   \frac{\sinh(2s/N)}{\cosh(2s/N)-\cos(\theta_j-\theta_k)} .
\]
For \(s=s_0\) and \(s=1\) the ratio of the two kernels is bounded above
by a constant depending only on \(s_0\), uniformly in \(N\) and in the
angle difference. Indeed the ratio of the numerators is uniformly
bounded, and for the denominator write
\(\cosh(2s/N)-1+(1-\cos(\theta_j-\theta_k))\);
the ratio of the first terms at the two fixed heights is uniformly
bounded in either direction. Thus for \(s>s_0\) the missing endpoint tail
satisfies
\[
 \int_{0<y<\delta}y^{s-1}d\mu_N(y)
 \le \delta^{s-s_0}L_N(s_0).
\]
It vanishes uniformly for \(s\) in a fixed real compact with lower
endpoint greater than \(s_0\). The limiting measure has the same tail
property. Away from zero the family of kernels on that compact is
uniformly approximable by finitely many of its members, completing
the locally uniform convergence.

## A time-zero obstruction invisible in every positive-time band

The following spectral comparison isolates a missing input. The earlier
[band obstruction](cue_bands_without_local_limit_20261129.md) allows a
divergent defect, with a different weak local law and a vanishing trace
prefix. Here the defect is any prescribed positive constant, the weak
local law of the reference is preserved when it exists, and the early
complex traces themselves are preserved. Neither example applies to
the literal quantizer.

Let \(V_n\) have a simple spectrum and the full prescribed Abel limit.
Given \(c>0\) and any even \(D=D_n\ge2\) with \(D=o(n)\), there are
simple spectra \(U_{N(n)}\), where \(N=n+o(n)\), whose first \(D-1\)
nontrivial traces agree exactly with those of \(V_n\). Their time
measures have the limit \(\min(t,1)\,dt+c\delta_0\) on \([0,\infty)\).
Thus every bounded band away from zero has the prescribed limit, while
the full Abel transform converges to \(L_*(s)+c\).

Set \(M=\sqrt{nD}\), \(K=\lfloor\sqrt{c/\pi}\,n/\sqrt{DM}\rfloor\),
\(r=DK\), and \(N=n+r\).
Adjoin the \(r\) phases
\[
 \alpha+2\pi j/D+(l-(K-1)/2)/(MK),\qquad 0\le j<D,\quad 0\le l<K .
\]
The clusters are disjoint for large \(n\), and the rotation \(\alpha\)
can avoid the finitely many coincidences with the reference spectrum.
The added trace \(q_m\) vanishes unless \(D\mid m\). For \(D\mid m\),
its absolute value divided by \(r\) is
\[
 \left|\frac{\sin(m/(2M))}{K\sin(m/(2MK))}\right|.
\]
For \(1\le m\le AN\), \(A\) fixed, \(m/(MK)=O_{A,c}(\sqrt{D/M})=o(1)\). Thus the
square of the ratio equals \(\operatorname{sinc}^2(m/(2M))(1+o_A(1))\),
including the zeros, where \(\operatorname{sinc}(x)=\sin(x)/x\).
The positive Riemann sum at step \(D/M\to0\) for
\(\operatorname{sinc}^2(x/2)\) has integral \(\pi\) over \(x>0\), by
Parseval for the indicator of \([-1/2,1/2]\). The \(O(x^{-2})\) tail
justifies truncation at \(AN/M\to\infty\), and the mass between
\(\delta N/M\) and \(AN/M\) vanishes for each \(\delta>0\).
Since \(r^2 M/(N^2 D)\to c/\pi\), the added time measure tends locally
to \(c\delta_0\).

The reference time measure tends locally on \([0,\infty)\) to
\(\min(t,1)\,dt\), by the preceding positive moment argument; using
\(N\) in place of \(n\) changes time and mass by factors tending to
one. The crossed term vanishes against every compactly supported
continuous test: split at time \(\delta\) and use Cauchy--Schwarz on
each part. The reference mass on \([0,\delta]\) is \(O(\delta^2)\) in
the limit, whereas the added mass tends to zero away from this
interval; then let \(\delta\downarrow0\). This proves the claimed
local convergence.

For completeness the local convergence also controls the Abel tails
here. Put \(b_m=\operatorname{Tr}U_N^m/N\). The sequence \(|b_m|^2\)
is the Fourier sequence of the positive empirical difference measure.
A translated triangular sum of \(|b_m|^2\), with weights
\((1-|j|/H)_+\) at \(m=t+j\), is at most the unshifted sum: it is the
integral of the nonnegative Fejer kernel times \(e^{it\theta}\).
At \(H=\lfloor N/2\rfloor\) the unshifted sum is bounded by the local
convergence already proved. Every block of length \(H\) is bounded
by twice a centered triangular sum. Adding blocks with the Abel
weight bounds the tail beyond \(AN\) by \(O_s(e^{-2sA})\), uniformly
in \(N\). This proves convergence of the entire Abel test and
completes the comparison.

If the reference common-origin local point process has a weak limit,
the comparison has the same limit. The probability that the added
points meet any given bounded unfolded observation window is at most
its length times \(r/N=o(1)\), by a union bound over the added points.
The reference seen at the same origin differs only by a deterministic
spatial dilation \(N/n\to1\), which preserves convergence in the
local vague topology. This statement concerns weak convergence of
point processes, not convergence of their locally unbounded second
moments.

Consequently even exact initial traces through an arbitrary sublinear
prefix of the reference, the correct limit in all compact positive-time
bands, and the reference weak local law do not alone determine pair
moments. The construction changes the dimension by \(o(n)\); it neither
matches the exact physical traces at the enlarged dimension nor
produces a kicked-cat quantizer.

## A count-variance test for the time-zero component

For a uniform circular observation origin, let \(V_N(L)\) denote
the variance of the count in an interval of unfolded length
\(0<L<N\). Parseval for its indicator gives, with the time
measure \(\nu_N=N^{-2}\sum_{m\ge1}|p_m|^2\delta_{m/N}\),
\[
 \frac{V_N(L)}{L^2}
 =2\int_0^\infty \operatorname{sinc}^2(\pi Lt)\,d\nu_N(t).
\]
Bounded \(V_N(1)\) is equivalent to bounded \(\nu_N((0,\delta])\)
at some fixed \(\delta>0\). One direction uses
\(\operatorname{sinc}^2(\pi t)\ge4/\pi^2\) up to \(t=1/2\);
the reverse follows from the translated Fejer bound with
\(H\) a fixed fraction of \(N\) and the quadratic decay at infinity.
In particular the variance tests have uniform \(O(1/R)\) tails
after \(t=R\), for \(L\) in any fixed positive compact.

If both this boundedness and the desired positive-time band law
hold, a subsequential time-zero mass \(c\) adds exactly \(2cL^2\)
to the limiting count variance. Indeed the kernel is continuous at
zero and equals one there. The reference variance
\[
 V_*(L)=2L^2\int_0^\infty\min(t,1)\operatorname{sinc}^2(\pi Lt)\,dt
\]
is \(O(\log(2+L))\) for \(L\ge2\) by splitting at \(1/L\) and 1.
Thus it would suffice to prove
\(\liminf_{L\to\infty}\limsup_{N\to\infty}V_N(L)/L^2=0\),
in this order, in addition to the band law. This hypothesis already
implies the required boundedness: one fixed \(L\) with bounded
variance controls the prefix up to \(t=1/(2L)\).

For the literal map the existing pressure bound
\(|p_m|\le C a^m\) with fixed \(a>1\) gives the weaker unconditional
estimate
\[
 \frac{V_N(L)}{L^2}\le \frac{C'}N+
       C'\left(\frac{N}{L\log N}\right)^2 .
\]
In fact take \(H=\lfloor\log N/(2\log a)\rfloor\). The total
normalized squared traces through \(H\) are \(O(1/N)\), and every
later block of length \(H\) has bounded normalized mass by the
translated Fejer test. Summing the upper envelope of the squared
sinc over those blocks gives the second term. It proves concentration
on shrinking angular intervals wider than order \(1/\log N\),
not the fixed-\(L\) estimates above. The two limit orders cannot
be interchanged on the strength of the pressure estimate alone.

### The time-zero mass is stable under uniformly bounded-rank perturbations

This statement does not require the CUE band profile. Let
\(A_N(\delta)=\nu_N((0,\delta])\), and assume it is bounded at a fixed
\(\delta>0\). Denote by \(\mathscr C\) the cluster set of \(\nu_N\) for vague
convergence on \([0,\infty)\), so a limiting measure can have a time-zero
atom even though the finite measures have none. The translated Fejer bound
gives uniformly bounded measure on each unit interval. In particular
\(\mathscr C\) is nonempty and compact. With \(\sigma_N(L)=\sqrt{V_N(L)}\),
one has both identities
\[
 \begin{split}
 \lim_{L\to\infty}\limsup_{N\to\infty}\frac{\sigma_N(L)^2}{L^2}
 &=2\sup_{\nu\in\mathscr C}\nu(\{0\})
   =2\lim_{\delta\downarrow0}\limsup_{N\to\infty}A_N(\delta),\\
 \lim_{L\to\infty}\liminf_{N\to\infty}\frac{\sigma_N(L)^2}{L^2}
 &=2\inf_{\nu\in\mathscr C}\nu(\{0\})
   =2\lim_{\delta\downarrow0}\liminf_{N\to\infty}A_N(\delta).
 \end{split}
\]
For each fixed \(L\) the kernel \(2\operatorname{sinc}^2(\pi Lt)\)
is continuous at zero, and uniform tails allow evaluation on cluster
measures. Each such measure contributes twice its atom at zero and a
nonnegative remainder. The remainder on \((\delta,\infty)\) is
\(O_\delta(L^{-2})\) uniformly on the cluster set. As
\(\delta\downarrow0\) the supremum of the masses of \([0,\delta]\)
tends to the supremum of time-zero atoms, by compactness and upper
Portmanteau bounds on fixed closed neighborhoods. This proves the
upper identity for \(\sigma_N\). For the lower identity, the atom alone
gives a lower bound, while testing any one fixed cluster measure and
letting \(L\to\infty\) gives the opposite bound after taking the
infimum. The two identities for \(A_N\) follow from the same
Portmanteau bounds: for the upper limit take a subsequence realizing
the shrinking neighborhoods and bound its mass on any fixed closed
neighborhood; for the lower limit, any cluster atom dominates the
limiting lower prefix mass by closed neighborhoods. Conversely,
for each \(\delta>0\), take a cluster measure along a subsequence
realizing the lower prefix mass at \(\delta\), and use a smaller
open neighborhood of zero to bound its atom by that prefix mass.

Suppose two unitary sequences differ by matrices of rank at most
\(r\) uniformly. For any proper arc choose a Cayley pole outside the
arc and both spectra. The two Cayley transforms are Hermitian; their
difference has rank at most \(r\) by the resolvent identity.
The Hermitian min--max rank inequality bounds half-line count
differences by \(r\), so the arc counts differ by at most \(2r\).
Since their uniform-origin means are both \(L\), the difference
of their standard deviations is also at most \(2r\). Boundedness
at \(L=1\) thus passes from one sequence to the other, and dividing
by \(L\) in the two ordered limits proves equality of the extremal
time-zero masses. This does not establish equality of any positive
band profile, nor estimate the time-zero mass of the literal map.
