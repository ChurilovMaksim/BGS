# A signed first-return pressure certificate for the full native symbol

For the fixed physical $\tau=10^{-80}$, let $d_c(\Lambda)=\inf_{t>0}[\psi(t)+\Lambda/2]/t$ be the cutoff of the established full signed occupation **upper exponent**; $\psi(t)=P_F(-\log J_F^u+tg)+P_F(-\log J_F^u-tg)$ for the true $F=G_{\tau/(2\pi)}^{-1}$. On the native tower, $D=m^{-1}(\sum a_{x_j}-\sum a_{y_j})$, $\Psi_\tau(x,y)$ are the actual two-shore words in the generator eigenbasis. Write $h_0=\log(3+2\sqrt2)$ and $\Lambda_*=\lim_{n\to\infty} n^{-1}\log\sup\|DF^n\|$ for the physical expanding rate (changing the norm does not affect it). Then
\[
 1.159<d_c(\Lambda_*)<1.161,\qquad
 1.168<d_c(\log6)<1.170.                                           \tag{1}
\]
The two intervals are for **different constants in the entropy–rank bound**, not two thresholds of the physical matrix. For a fixed smooth compact filter $\chi$ supported on $|D|\ge d$, define
\[
 E_N(\chi)=N^{-2}\sum_m w(m/N)\left|\sum_{x,y}\Psi_\tau(x,y)\chi(D)\right|.
\]
For the original nonnegative canonical band, or its analogue with a bounded nonnegative weight on a fixed compact positive clock band,
\[
 \begin{array}{c|c|c}
 d & \text{choice of }\Lambda & E_N(\chi)\\ \hline
 1.161&\Lambda_*&O_\chi(N^{-1/1000})\\
 1.170&\Lambda_*\ \text{or }\log6&O_\chi(N^{-1/1000})\\
 1.200&\Lambda_*\ \text{or }\log6&O_\chi(N^{-1/20}) .
 \end{array}                                                       \tag{2}
\]
The exponents in (2) are conservative. There is no removal of a microscopic or central charge and no count-UI assumption. The price is always paid before summing the **absolute value of the complete signed clock subtotal**, not the individual path moduli. Realizations of $D$ strictly beyond the threshold exist classically, since invariant means include $-1.1$ and $.9$. We do not prove that the entropy bound is sharp for the system or that $V_N\to8/3$.

**Actual geometry and elementary lower mechanism.** The previous certified toral-pressure reduction (the $17/20,6/5$ note) proves that with $A=S^{-1}$ and $P_0(V)=P_A(V)-h_0$,
\[
 |\psi(t)-P_0(tg)-P_0(-tg)|\le 10^{-6}(1+|t|),\qquad h_0\le\Lambda_*\le h_0+10^{-6}.
                                                               \tag{3}
\]
For the second upper inequality the adapted-norm one-step bound is $(3+2\sqrt2)(1+\delta)$, $\delta=\sqrt2(\exp(3000|\tau|/(2\pi))-1)<10^{-8}$ by FM-001. For the lower, apply Ruelle's inequality to the invariant measure of maximal entropy for the topologically conjugate cat. In (3) the conjugacy displaces by at most $8400|\tau|/(2\pi)$ and each invariant unstable-Jacobian integral is within $10^{-7}$ of $h_0$. Thus the linear pressure is not substituted for the quantum answer. For positive smooth $f$, $\exp P_0(\log f)$ is the growth factor of the Haar integrals $\int\prod_{j<n} f(A^j z)\,dz$. This follows by the bounded Gibbs-cylinder distortion for Haar (constant geometric potential) and the pressure partition sum, as in the previous reduction; see [Bowen, chapters 1–4](https://doi.org/10.1007/BFb0081279).

One may improve the old coarse lower barrier even without a large matrix: average over the $49$ translates by the invariant finite subgroup $(\tfrac17\mathbb Z/\mathbb Z)^2$. It is permuted, not pointwise fixed, by $A$. At every length Jensen and Haar invariance lower-bound the exponential integral by the one for the subgroup-average potential. With $c=\cos(14\pi q)$, $d=\cos(2\pi q)$, $v=\sin(2\pi q)$ the exact ordinary midpoint symbol is
\[
 g=c-.1+(1-c)(1+d)(.1+.01v)+.01(1+c)(1-d)\cos(2\pi p-\alpha),
 \quad (\cos\alpha,\sin\alpha)=(-3/5,4/5).
\]
Its subgroup average is precisely $.9 c$. The Fourier coefficients of $e^{u c}$ are nonnegative for $u\ge0$, so at least its constant Fourier word gives $I_0(u)^n$; shift by the fixed half-turn $(1/2,0)$ for the negative sign. Hence $\psi(t)\ge 2\log I_0(.9t)-10^{-6}(1+t)$ for all $t>0$. This explains a substantial part of the lower barrier; (1) is stronger and uses the complete mixed symbol on both sides.

**Finite transfer and signed elimination.** For a real positive trigonometric polynomial $f=\sum_{\gamma} f_\gamma e^{2\pi i\gamma\cdot z}$ supported in $|k|\le H=63$, $|\ell|\le P=3$, a Fourier word closes precisely if its zero-start lattice recurrence
\[
                v_{j+1}=C(v_j+\gamma_j),\qquad C=A^{-T}=
                       \begin{pmatrix}3&2\\4&3\end{pmatrix}
\]
returns to zero after $n$ steps. Indeed $v_n=C^n\sum_{j<n}(A^T)^j\gamma_j$. For $v=(r,s)$ the coordinates $\xi_\pm=r\pm s/\sqrt2$ have multiplier $\lambda^{\pm1}$, $\lambda=3+2\sqrt2$. On a returning path, summing the stable past and unstable future geometric series shows
\[
 |\xi_-|\le K/(\lambda-1),\quad |\xi_+|\le\lambda K/(\lambda-1),
 \qquad K=H+P/\sqrt2 .
\]
In particular $|r|\le K/\sqrt2$, $|s|\le K$. A rational enclosure containing every such state is $|r|,|s|\le B=66,\ |7r+5s|\le9B,\ |7r-5s|\le2B$, since $|5-7/\sqrt2|<.051$. There are 4445 states and 685563 edges before dropping zero coefficients. Put $T_{v,C(v+\gamma)}=f_\gamma$ for edges within that set, other entries zero. The Haar integral is exactly $(T^n)_{00}>0$ although $T$ is generally complex. In particular signs of the physical symbol need not be discarded. The bounded-carry argument and return criterion extend verbatim to other full-dimensional finite Fourier forcings for an integral hyperbolic toral automorphism, with its stable/unstable projections in place of $\xi_\pm$.

Separate the zero state and write $T=\left(\begin{smallmatrix}a&b\\ c&D_0\end{smallmatrix}\right)$. For real $x$ above the radius of $|D_0|$ put
\[
              s(x)=x-a-b(xI-D_0)^{-1}c .
\]
This is real by the involution $v\mapsto-v$ conjugating all coefficients. Suppose $r_-<r_+$, a nonnegative coordinatewise upper matrix $U\ge |D_0|$, and positive real vectors supply
\[
  (r_- I-U)p>0,\quad (r_- I-U)y_1\ge |c|,\quad
  (r_- I-U)y_2\ge y_1,\quad |b|y_2<1 .
\]
Here absolute values on matrices/rows are entrywise. Then $\rho(U)<r_-$ by the $p$-weighted maximum norm. Moreover $|s'(x)-1|\le |b|(xI-U)^{-2}|c|\le |b|y_2<1$ on the entire real ray $x\ge r_-$. If $s(r_-)<0<s(r_+)$, the scalar first-return function has precisely one zero $r$ on this ray. The signed Haar growth factor equals $r$. Indeed its return generating function is $[(I-zT)^{-1}]_{00}=1/[z\,s(1/z)]$. This has a pole at $z=1/r$ and no positive singularity before it. Its Taylor coefficients are the **positive Haar integrals**, not the signed transfer entries. A power series with nonnegative coefficients and finite radius has a singularity at its positive radius: otherwise expand around a real interior point just below the radius into a disk passing it, and interchange the two power series by positivity. This is Pringsheim's theorem (see the [authors' proof, Theorem IV.6](https://algo.inria.fr/flajolet/Publications/book051001.pdf#page=239)). Hence no nearer nonreal singularity can control these coefficients. This argument makes no claim that every eigenvalue of $T$ is bounded by $r$.

**Exact enclosures and the global infimum.** For $t=63/40,13/8,67/40$ and both signs form the degree-14 Taylor polynomial in $tg$ with Gaussian rational Fourier coefficients (the full original $4000g$ has Gaussian integer coefficients). Truncate to the rectangle above and round both coordinates of each coefficient to the nearest $10^{-9}$, symmetrically under conjugation. If $E$ is the sum of all absolute real/imaginary coefficient errors plus $8(1.1|t|)^{15}/15!$, then $|f-e^{tg}|\le E$: $|g|\le1.1$, $|tg|<2$ and $e^2<8$. In all six cases $E<2/10^6$. Thus $f>0$ and $|\log f-tg|\le9E$ pointwise. Pressure is 1-Lipschitz in the sup norm.

For a proposed approximate solution $v$ to $(xI-D_0)v=c$, the signed scalar value $x-a-bv$ has error at most $|b|p\,\|(xI-D_0)v-c\|_\infty/\min_i[(r_-I-U)p]_i$. This is an upper bound for **any** input vector: the companion verifier proposes rational finite vectors, then checks every row, both residual signs and every rounding bound with integer arithmetic. It takes $U$ by rounding each coefficient modulus up to a $10^{-9}$ grid, two rational endpoints three millionths apart in every case and 4444 nonzero-state rows. The largest certified derivative correction $|b|y_2$ is below $.182$. Normalized pressure intervals after the log bounds, both signed transfers, and (3), are:
\[
\begin{array}{c|cc}
 t&\psi_{\rm lo}(t)&\psi_{\rm hi}(t)\\ \hline
 1.575& .9461727& .9462182\\
 1.625&1.0035856&1.0036371\\
 1.675&1.0624621&1.0625217 .
\end{array}                                                          \tag{4}
\]
These are rigorous intervals with outward rounding. Only proposed test-vector construction uses floating point; an erroneous proposal cannot pass the signed-residual and positive-supersolution inequalities. The verifier also checks a signed bivariate closure control independently on 137256 short words. Its compact output records each signed pole interval and strict residual guard.

To see why three tilts suffice, let $\Phi_c(t)=\psi(t)+\Lambda/2-ct$ and write $L_j,U_j$ for its certified endpoint bounds at the three equally spaced tilts. If
\[
 L_->U_0,\quad L_+>U_0,\quad L_0>0,\quad 2L_0>\max(U_-,U_+),
\]
then $\Phi_c$ has a uniform positive lower bound for all $t>0$. Outside the three-point interval this follows from monotonicity of convex secants, inside by extrapolating the chord from the *opposite* half through the center, giving at least $\min(L_0,2L_0-\max U_\pm)$. To conclude the strict $d_c>c$, not only $\Phi_c>0$, note that the positive outer-right secant gives $\liminf_{t\to\infty}\Phi_c(t)/t\ge (L_+-U_0)/(t_+-t_0)>0$, and as $t\downarrow0$, $\Phi_c(t)\to\Lambda/2>0$. For $(\Lambda,c)=(\Lambda_*,1.159)$ the first two strict margins are both at least $.000485$, the last exceeds $.000597$; for $(\log6,1.168)$ they exceed $.000424$ and $.000432$ respectively. Apply (4) just at $t_0=13/8$ for both upper endpoints. This proves (1). In (2) the upper canonical logarithmic exponent is at most $1-2(t_0d-\psi_{\rm hi}(t_0))/\Lambda$ by the actual signed-energy theorem. Inserting (3)–(4) gives the three displayed strict rates. If the entropy–rank input requires a uniform derivative-growth constant, apply it with any fixed $\Lambda>\Lambda_*$ sufficiently close to $\Lambda_*$ before passing to the dimension limit: submultiplicativity gives $\sup\|DF^n\|\le C_\Lambda e^{n\Lambda}$ and the displayed strict negative margins are open in $\Lambda$. The reversed bound follows in dimension two by area preservation and norm equivalence. No uniformity at the exact asymptotic rate itself is needed. No analytic continuation in a coupling, unproved numerical optimality, or Gibbs interpretation of complex path amplitudes enters.

This is a numerical certification of the physical geometric-pressure criterion and a general signed-return method, not a proof of the BGS law, of an actual threshold for signed cancellation, or of pressure capacity saturation by semiclassical states.
