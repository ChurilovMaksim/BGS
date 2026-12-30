# A strict canonical cutoff for the whole scalar charge and its small-charge entropy curvature

Use the physical root-word setup, fixed $\tau=10^{-80}$, one-shore symbol $g$, instability $\Lambda$ and full signed Fourier/Schur theorem of [the fixed-kick entropy spectrum](native_fixed_kick_signed_occupation_entropy_spectrum.md). Take the actual maximal expansion rate (or $\Lambda=\log6$ as verified there). Write $a_0=\int g\,d{\rm area}=0$, $D(x,y)=m^{-1}\sum_j(a_{x_j}-a_{y_j})$. In particular any nonzero value is outside every exact modular occupation lock. For invariant one-copy measures define
\[
 J(u)=\min_{\nu g=u}\left(\int\log J_F^u\,d\nu-h_\nu(F)\right),\qquad
 L=\{u:J(u)\le\Lambda/2\}=[u_-,u_+],
\]
where the superscript in $J_F^u$ means *unstable*, not the displayed mean. Off the classical rotation interval set $J=+\infty$. For $|\delta|\le d_*=u_+-u_-$ put
\[
 C(\delta)=\min_{p,q\in L:\ p-q=\delta}[J(p)+J(q)],
 \qquad C(\delta)=+\infty\quad (|\delta|>d_*).
\]
We characterize a cutoff of the proved *upper estimate*, not a transition where the physical answer changes sign or begins to be nonzero.

**Complete single-charge band.** There is a unique $0<d_c<d_*$ with $C(d_c)=\Lambda/2$. Every fixed smooth cutoff $\chi$ compactly supported in $\{|\delta|>d_c\}$ has **vanishing whole signed canonical weight**
\[
 N^{-2}\sum_m w(m/N)\sum_{x,y}\Psi_\tau(x,y)\chi(D(x,y))
       =O_\chi(N^{-\epsilon_\chi})
                                                                            \tag{1}
\]
for some $\epsilon_\chi>0$. If the support is disjoint from $[-d_*,d_*]$, this is $O_{\chi,A}(N^{-A})$ for all $A$. Hence, for each fixed $\eta>0$, replacing the full unfiltered canonical statistic by any smooth central cutoff identically one on $[-d_c-\eta,d_c+\eta]$ changes it by $o(1)$ (only its values on the fixed bounded physical range matter). The deletion includes entire scalar charge shells *strictly inside the admissible difference body*, not just geometrically impossible two-shore records. No assertion about a sharp step-function boundary at $d_c$ is included.

*Proof.* The split estimate on the one-copy coordinates in the companion theorem gives per-clock upper power $2-2\min_{\delta\in\operatorname{supp}\chi}C(\delta)/\Lambda$ and canonical upper power one less. To locate its threshold, $J$ is convex, lower semicontinuous and finite on the compact classical interval; hence continuous there, including its endpoints (use a chord to any interior point for the endpoint upper limit). Compactness ensures the minimum at each mean; affinity of entropy gives convexity. Its unique zero is the area mean. The actual minimum of $g$ is $-1.1$, attained as an invariant mean only on a four-point union of periodic orbits, with $J(-1.1)\ge\log5>\Lambda/2$, by the companion proof. The actual origin $(0,0)$ is also fixed, its gradient vanishes and $g(0,0)=.9>a_0$ directly from the same raw-to-ordinary formula. The mean is zero by its zeroth Fourier coefficient. Mixing each of an invariant minimizing measure and the positive fixed point measure with area shows $u_-<a_0<u_+$. In particular $u_-$ is strictly inside the classical interval and $J(u_-)=\Lambda/2$, while $J(u_+)>0$ regardless of whether $u_+$ coincides with the positive classical endpoint.

The compact projection defining $C$ is even, convex and lower semicontinuous, finite and thus continuous on its closed interval by the same endpoint argument. It vanishes only at zero, so it increases strictly on the positive half: $C(x)\le(x/y)C(y)<C(y)$ for $0<x<y\le d_*$. The unique feasible pair at $d_*$ is $(u_+,u_-)$, giving $C(d_*)=J(u_+)+\Lambda/2>\Lambda/2$. This proves existence, uniqueness and (1), including a positive power on every fixed compact support separated from $[-d_c,d_c]$. It supplies no evaluated numerical value for either threshold.

**Canonical deletion at nearly coincident *admissible* energies.** There exists a nonempty open interval $H$ strictly inside $(u_-,a_0)$ whose closure obeys $\Lambda/4<J(u)<\Lambda/2$. This follows by continuity from $J(u_-)=\Lambda/2$ and $J(a_0)=0$. After shrinking $H$ to a relatively compact such interval, every fixed smooth joint energy filter supported in $H\times H$ has canonical weight $O(N^{-\epsilon_H})$ for some $\epsilon_H>0$ independent of the particular fixed filter (its prefactor may vary). Indeed the sum of the two one-shore dimensions is uniformly strictly less than one there, even though both individual dimensions are strictly **positive**. One may center the filter at equal energies or at two distinct energies of any sufficiently small prescribed nonzero difference. For the latter choose its support away from the zero-charge diagonal. This is interior cancellation on unrestricted same-word-index pairs, not an assertion that the whole small-difference shell vanishes. A joint patch intersecting the zero line is a smooth weighted selection, not an exact resolution of the zero-frequency atom.

**Explicit local curvature of the all-difference power bound.** Let $\sigma_g^2$ be the Green--Kubo variance for the *classical* energy mark $g$ of this same map and its invariant area, equivalently $\lim_T T^{-1}\int(\sum_{j<T}(g-a_0)\circ F^j)^2d{\rm area}$. Then $\sigma_g^2>0$ and, as a statement about the limiting variational spectrum near $\delta=0$,
\[
 C(\delta)=\frac{\delta^2}{4\sigma_g^2}+O(\delta^4),\qquad
 2-\frac{2C(\delta)}{\Lambda}
          =2-\frac{\delta^2}{2\Lambda\sigma_g^2}+O(\delta^4).             \tag{2}
\]
This quantifies the *upper exponent* for arbitrary small **fixed** interior charges. It is not a statement uniform for shrinking $\delta_N$, a Gaussian law for signed paths, or the actual decay exponent.

Indeed write $p(t)=P_F(-\log J_F^u+t g)$, $p(0)=0$. The mixing Anosov Hölder/Gibbs input already used in TRACE394 gives analyticity, $p'(0)=a_0$, $p''(0)=\sigma_g^2$, and zero variance only for a constant plus coboundary; see [Parry--Pollicott, *Zeta functions and the periodic orbit structure of hyperbolic dynamics*, Props. 4.7 and 4.10--4.12, Appendix III](https://smf.emath.fr/system/files/filepdf/AST_1990__187-188__1_0.pdf). Here the four-point minimum and the area mean differ, so a constant plus coboundary is impossible. By the variational principle and compactness, $p(t)=\sup_u(tu-J(u))$; for all sufficiently small $t$ its equilibrium mean $p'(t)$ is in the interior of $L$. Hence the ordinary convex dual of $C$ is $p(t)+p(-t)$ near zero, since the optimizing means $p'(t),p'(-t)$ there obey the separate caps. This analytic even function is $\sigma_g^2t^2+O(t^4)$. Its derivative $p'(t)-p'(-t)=2\sigma_g^2t+O(t^3)$ parametrizes every small difference, and the paired equilibrium measures attain the dual value. Inversion and Legendre substitution prove (2); the absence of a cubic does not rely on $g$ itself being symmetric. The canonical unsigned or signed central statistic and the literal limit $8/3$ remain open.

**One-dimensional pressure formula and a rigorous size bound.** The threshold can be located without optimizing over pairs of invariant measures numerically. With $\psi(t)=p(t)+p(-t)$ there is a unique $t_c>0$ satisfying
\[
 t_c\psi'(t_c)-\psi(t_c)=\Lambda/2,\qquad
 d_c=\psi'(t_c)=\inf_{t>0}\frac{\psi(t)+\Lambda/2}{t},
 \qquad d_c\ge \frac{11}{20}.                                             \tag{3}
\]
Indeed at *total* deficit at most $\Lambda/2$ the two individual caps in $L$ hold automatically by nonnegativity. Thus $d_c$ is the maximum of $p_1-p_2$ subject only to $J(p_1)+J(p_2)\le\Lambda/2$. Temporarily lifting the individual caps on the rest of the difference function gives a convex cost $C_0$ on the full classical interval with dual exactly $\psi$. At $d_c$ one has $C_0(d_c)=C(d_c)=\Lambda/2$: an unconstrained optimizer of smaller cost would itself obey both caps. This $d_c$ is interior even in the full classical interval. Since $g$ is not cohomologous to a constant, the same pressure-variance criterion gives $p''(t)>0$ at every real tilt, hence $\psi'$ is strictly increasing from zero on the positive half-line. Its limit as $t\to\infty$ is the full extreme classical difference: the boundedness of $I_1$ on invariant measures gives $\psi(t)=t\delta_{\max}^{\rm cl}+O(1)$ there, and convexity yields the derivative limit. There is a unique $t_c$ with $\psi'(t_c)=d_c$, so attainment at the two tilted equilibria and Legendre equality give the first identity. The inequality $t d_c\le\psi(t)+\Lambda/2$ for every $t>0$ then gives the infimum, attained at that same $t_c$. Finally choose area on the first shore and the equal mixture of area with a minimizing periodic measure on the second. Its mean is $-11/20$ and its cost is at most $\Lambda/2$ by affinity: the unstable Lyapunov exponent of any periodic orbit is at most the maximal expansion rate. This proves the bound, without evaluating the nonlinear-map pressure from finite data. In particular (1) is a real macroscopic cutoff, not a proof of cancellation of an entire arbitrarily small scalar-difference shell.

