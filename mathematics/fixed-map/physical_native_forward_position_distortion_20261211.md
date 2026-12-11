# Uniform classical position distortion and the compressed forward bidisk

**BGS-TRACE-481 (scoped).**

11 December 2026. **Literal model; fixed compact radii, all odd dimensions.**
For \(U_N=e^{i\tau N A_N}M_N\), \(\tau=10^{-80}\), define
\(K_{ab,N}=U_N^a\circ\overline{U_N^b}\) and
\[
 T_N(z,w)=\sum_{a,b\ge1}z^a w^b K_{ab,N},\qquad |z|,|w|<1 .
\]
This is the *forward*, untransposed gap in the [native renewal
identity](physical_native_disjoint_renewal_bridge.md). We establish:

1. The classical all-fixed-power position kernels \(k_a\) satisfy
   \(\sup_{a\ge1}\|k_a-1\|_\infty\le 5\cdot10^6\tau\).
2. The quantum forward operator converges in operator norm, uniformly
   on each fixed compact closed bidisk, to a classical operator that
   **only depends on \(zw\)**. Both the full and mean-zero
   \(I+T_N\) are eventually non-singular on every such bidisk.
3. For each fixed bidegree the forward trace-log terms of logarithmic
   word length at least three have a classical limit. More generally
   a sufficiently high *regularization order* gives convergence of
   determinants on any fixed compact bidisk. The first and second
   trace powers of the **unnormalized** determinant are not included.

The uniformity in item 1 is classical. Items 2 and 3 do not claim a
quantum error uniform for an individual gap \(a=a(N)\) or for radii
tending to one. No signed Heisenberg estimate or limit for the full
microscopic spectral process follows.

## Previously established finite-gap inputs and their scope

In momentum-reflected coordinates (position unchanged), write
\(F=\kappa_\tau S\), \(S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\).
The ordinary Weyl kick symbol \(g\) includes its required half shift,
in the coefficient of \(\cos(2\pi p-\alpha_0)\), and is not the raw
modular symbol. See the [fixed-power proof, §§2–8](../spectral_research/proofs/research_round7_2026_10_21/r7_return_all_fixed_powers_phase_separation.md)
and [its original scoped audit](../../record/spectral_research/sources/research_round7_2026_10_21/r7_audit_all_fixed_powers.md).
It gives
\[
 \left\|K_{aa,N}-[N^{-1}k_a(i/N,j/N)]_{ij}\right\|_{\rm op}\to0
 \quad\text{for each fixed }a ,
\]
where \(k_a(y,s)\) is the position density at \(y\) obtained by
pushing uniform momentum at starting position \(s\) through \(F^a\).
It is positive and analytic and has both marginals one. Distinct
fixed sheets at the *same* time do not simply have different mean
mixed derivatives. If their difference were separable, the cover
periods remove both one-dimensional integration constants, giving a
nontrivial translation intertwined by \(F^a\); §5 there excludes it
at the literal coupling. The fourth-Schatten lattice proof retains
every alias, also for non-coprime \(N\) and covering degree.

For \(a\ne b\), the [distinct-fixed-power proof](distinct_fixed_power_cross_kernels.md)
gives \(\|K_{ab,N}\|_{\rm op}=O_{a,b}(N^{-c_{a,b}})\) for some
\(c_{a,b}>0\). Here the mixed derivatives have different deck means
\(1/(S^a)_{12},1/(S^b)_{12}\). These are prior results, not
conclusions newly deduced by the present note. The [plane-comb
bound](fixed_power_plane_comb_flatness.md) also gives
\(\max_{ij}|(U_N^a)_{ij}|\le C_0^a/\sqrt N,\ C_0=200\), for all
\(a\ge1\) and all sufficiently large odd \(N\), with one threshold.

## 1. Uniform distortion of every classical projected iterate

Use \(\|v\|_* = |v_1|+\sqrt2\,|v_2|\) and \(\lambda=3+2\sqrt2\);
\((1,\sqrt2)S=\lambda(1,\sqrt2)\).
The cited fixed-power proof (3.3) gives the *entrywise* bounds
\[
 (1-\epsilon) S\le DF(\xi)\le(1+\epsilon)S,\qquad
 \epsilon=14000\tau.
\]
Thus \(\|DF\|_*\le\beta=(1+\epsilon)\lambda<7\); for \(v\ge0\)
coordinatewise, \(DFv\ge0\), \(\|DFv\|_*\ge\alpha\|v\|_*\) where
\(\alpha=(1-\epsilon)\lambda>5\), and \((DFv)_1\ge\|DFv\|_*/3\).
For the last assertion the unperturbed coordinate ratios are
\(3/\lambda,4/(\sqrt2\lambda)\), both at least \(4/9\); multiply
their minimum by \((1-\epsilon)/(1+\epsilon)>9/10\).

Here are constants for the nonlinear bound without long-time
differentiation of a quantum parametrix. For the one-step Hamiltonian
field \(X=(g_p,-g_q)/(2\pi)\), reflection and signs preserve this
norm. The symbol has \(\sum|\widehat g|<2,\ |k|+|l|\le9\).
The vector factor for a mode has \(*\)-norm at most \(9\sqrt2\);
the dual norm of its frequency covector is at most \(9\).
Thus \(\|DX\|_*\le2(2\pi)\sqrt2\,9^2<2000\) and
\(\|D^2X\|_*\le2(2\pi)^2\sqrt2\,9^3<10^5\).
For a time-\(\tau\) flow, the variational integral bounds
\(\|D^2\kappa_\tau\|_*\le10^5\tau e^{4000\tau}\).
Since \(\|S\|_*=\lambda<6\),
\(\|D^2 F\|_*\le 10^7\tau\).

At arbitrary fixed initial \((s,p)\) let
\(v_j=\partial_pF^j(s,p),\ d_j=\partial_p^2F^j(s,p)\).
With \(v_0=(0,1), d_0=0\) we have
\(v_{j+1}=A_jv_j,\ d_{j+1}=A_jd_j+D^2F(F^j(s,p))[v_j,v_j]\).
All \(v_j\) lie in the positive cone, so
\(\|v_j\|_*\le\alpha^{-(a-j)}\|v_a\|_*\) for \(j\le a\).
Expanding just the second recurrence gives
\[
 \frac{\|d_a\|_*}{\|v_a\|_*^2}
 \le 10^7\tau\sum_{j=0}^{a-1}
         \beta^{a-1-j}\alpha^{-2(a-j)}
 \le\frac{10^7\tau}{\alpha^2-\beta}\le\frac{10^7\tau}{18}.
\]
Write \(Y(s,p)=(F^a)_1(s,p)\) on the real lift. Thus \(Y_p>0\) and
\(|Y_{pp}|/Y_p^2\le 5\cdot10^6\tau\) for **every** \(a\ge1\).
The degree-\(b_a=(S^a)_{12}\) map \(p\mapsto Y(s,p)\bmod1\) is a
covering. Each positive inverse-Jacobian weight \(v(y)=1/Y_p\) at
a local inverse satisfies \(\partial_y\log v=-Y_{pp}/Y_p^2\).
The logarithmic derivative of their sum \(k_a(y,s)\) is a convex
average of these derivatives. The branches permute at chart seams;
the positive sum and bound are global. Since the \(y\)-marginal is
one and the circle diameter is \(1/2\),
\[
 e^{-D\tau/2}\le k_a(y,s)\le e^{D\tau/2},\qquad
 \|k_a-1\|_\infty\le D\tau,\qquad D=5\cdot10^6.                    \tag{1}
\]
The \(\tau\) in (1) is the literal positive pin; no statement about
mixing at fixed quantum dimension and all positive times is claimed.

## 2. Limit and uniform lower singular value on fixed bidisks

Let \(E_N:\mathbb C^N\to L^2(\mathbb T)\) send a vector entry to
\(\sqrt N\) times that entry on its interval \([i/N,(i+1)/N)\).
Let \(P_a\) be the integral operator with kernel \(k_a\).
At fixed \(a\), the embedded sampled kernel converges to \(P_a\) in
Hilbert--Schmidt norm by uniform continuity (this last assertion
concerns the *sampled classical* kernel, not the physical one).
At fixed \((a,b)\) the two previous quantum inputs give
\[
 E_N K_{ab,N}E_N^*\longrightarrow \mathbf1_{a=b}\,P_a
 \quad\hbox{in operator norm.}
\]
Every \(\|K_{ab,N}\|_{\rm op}\le1\): embed \(e_j\mapsto
e_j\otimes e_j\) and compress the unitary
\(U_N^a\otimes\overline{U_N^b}\). The \(P_a\) are also contractions.
Consequently, by summable geometric tails, uniformly on
\(|z|\le r,\,|w|\le s\) for any fixed \(r,s<1\),
\[
 E_N T_N(z,w) E_N^*\longrightarrow
 T_{\rm cl}(t)=\sum_{a\ge1}t^a P_a,\qquad t=zw.                   \tag{2}
\]
This is not exact rotation invariance of \(T_N\) at finite \(N\).

Let \(J\) be the constant projection and \(Q=I-J\); its sampled
counterparts are denoted \(J_N,Q_N\). They commute with the cell
embedding projection, and
\(E_N Q_N T_N Q_N E_N^*=Q(E_N T_N E_N^*)Q\).
Constants reduce \(P_a\); their eigenvalue for \(I+T_{\rm cl}\) is
\((1-t)^{-1}\). From (1) and the elementary kernel norm bound,
\[
 \|Q_N T_N Q_N\|_{\rm op}\le
          D\tau\,rs/(1-rs)+o_{r,s}(1).                              \tag{3}
\]
Hence a norm-convergent Neumann/logarithm series is available on
mean-zero space wherever the right-hand main term is strictly below one.

There is a stronger zero-free conclusion not requiring that inequality.
Let \(B:L^2(\mathbb T)\to L^2(\mathbb T^2)\) lift a function of position,
and \(\mathcal Lf=f\circ F^{-1}\). Area preservation makes \(\mathcal L\)
unitary and the transfer interpretation gives \(P_a=B^*\mathcal L^a B\).
Consequently
\[
 I+T_{\rm cl}(t)=B^*(I-t\mathcal L)^{-1} B,\qquad
 \Re(I+T_{\rm cl}(t))\ \ge\ {1\over1+|t|}\,I,
\]
by the pointwise minimum of \(\Re (1-t e^{i\theta})^{-1}\) on the
unit circle. Compression to \(Q\) preserves the lower bound. Transfer
(2) through \(E_N\); for the full matrix and the compression on
\(Q_N\mathbb C^N\), the smallest singular value of the appropriate
\(I+T_N\) is **at least** \(1/(1+rs)-o_{r,s}(1)\), uniformly on
the bidisk. An analytic principal logarithm therefore exists throughout
that bidisk for sufficiently large odd \(N\). This need not hold for
all \(N\); neither is a Taylor expansion of the full matrix logarithm
in powers of \(T_N\) asserted on this entire domain.

## 3. What enters an unnormalized trace

Operator-norm convergence does not in general pass through a
growing-dimensional unnormalized trace. The following qualified
result does. For any integer \(p\ge3\) and compact radii satisfying
\(rs\,C_0^{2/p}<1\), convergence (2) also holds in the unnormalized
Schatten \(p\)-norm, including after the mean-zero compression.
Indeed
\[
 \|K_{ab,N}\|_{\mathrm{HS}}^2
  =\sum_{ij}|(U^a)_{ij}|^2|(U^b)_{ij}|^2
  \le C_0^{\,2\min(a,b)}
\]
by flatness for the smaller power and the other unitary's Frobenius
norm \(\sqrt N\). Interpolation with the op-norm bound gives
\(\|K_{ab,N}\|_p\le C_0^{2\min(a,b)/p}\).
At each fixed pair the classical limit is Hilbert--Schmidt, so the
same interpolation on the difference yields convergence in \(p>2\).
The double bound is summable: summing first over \(a\ge b\) gives
a geometric series in \(rs C_0^{2/p}\), and likewise for \(a<b\).
For any fixed \(r,s<1\), some such integer \(p\) exists.

For \(X=T_N\) or its mean-zero compression define the order-\(p\)
regularized log by
\[
 L_p(X)=\operatorname{Tr}\!\left(\log(I+X)
           -\sum_{j=1}^{p-1}{(-1)^{j+1} X^j\over j}\right).
\]
The classical expression means the trace of the combined trace-class
remainder, not an unrestricted interchange of separate infinite traces.
The formula
\[
 \log(I+X)-\sum_{j=1}^{p-1}{(-1)^{j+1} X^j\over j}
  =(-1)^{p-1}\int_0^1 u^{p-1} X^p(I+uX)^{-1}\,du
\]
holds on our accretive branch (integrate the finite geometric
expansion of \(X(I+uX)^{-1}\)). For large \(N\) and the limit,
\(\Re(I+uX)\) is uniformly positive for \(0\le u\le1\).
Schatten Hölder and telescoping give \(X_N^p\to X_{\rm cl}^p\)
in trace norm; the resolvent identity gives convergence of the other
factor in operator norm. Thus \(L_p(X_N)\) and its exponential
\(\det_p(I+X_N)\) converge uniformly on the stated compact bidisks
to their classical counterparts evaluated at \(t=zw\). The embedding
adds a zero block to \(X_N\), which changes neither trace remainder
nor determinant.

In particular take small fixed radii for which \(p=3\) works.
Cauchy's coefficient formula gives a classical limit for every
**fixed** bidegree of the length-at-least-three forward trace-log
tail, zero if the two degrees differ. Equivalently a telescope of
any fixed word of at least three factors pays for one difference
in op norm and two other factors in Hilbert--Schmidt norm. Terms
of lengths one and two, a growing bidegree, the reversed transfer,
the sign of the physical signed sector and BGS are **not** resolved
by this argument.

**Checks.** The accompanying [rational replay](../../computations/verification/forward_position_distortion_replay_20261211.py)
tests the scalar guards, all iterates of selected finite cone families
through the declared time, exact compressed resolvents of a toy
area-preserving finite permutation, and the distinct \(N=3\) native
alias guard. These are finite checks; the infinite-dimensional and
physical input proofs are those stated above. No external priority
claim or new formalization of the physical semiclassical estimates.
