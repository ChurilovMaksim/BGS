# Explicit separation of the sharp assignment threshold at the literal kick

12 December 2026. **BGS-TRACE-617**, notation of [sharp bottleneck theorem](physical_native_assignment_bottleneck_threshold.md) (22), fixed \(\tau=10^{-80}\). The root reviewer identified the protected fixed point giving the lower bound. Combining it with a uniform Fourier upper certificate gives
\[
 \boxed{31\,\tau<\tfrac12-\alpha_*<32\,\tau},
 \qquad
 \alpha_*=\frac{\underline\chi}{\underline\chi+2P}.
 \tag{37}
\]
This is the exponent of the geometric bottleneck radius under *absolute* root weights; no phase/spectral conclusion is implied. It does not decide the constant-multiple critical window.

## 1. Pressure and the actual fixed point

Use \(H=\log(3+2\sqrt2)\), \(p(t)=P_F(-t\phi)\), \(P=p(1/2)\). The pressure has \(p(0)=H,\ p(1)=0,\ p'(1)=-\chi_1\) for the area equilibrium. The already used pressure disk [the pressure disk](physical_primitive_diagonal_phase_modulus_joint_20261208.md) §5, on \(|t-1|\le1/4,\ |\tau|\le R=10^{-19}\), gives
\[
 p(t)=(1-t)H+(t^2-t)V\tau^2/2+\mathcal E(t),\quad
 V=(62\,677\,248\,488/32\,000\,000)\pi^2<19332,\quad
 |\mathcal E|\le .06(\tau/R)^3/(1-\tau/R).
\]
Here the coefficient identity holds throughout the disk by the pressure Taylor expansion and analytic continuation; the remainder is Cauchy's estimate in \(\tau\). Thus \(|\mathcal E'(1)|\le 4\cdot .06(\tau/R)^3/(1-\tau/R)\), giving \(\chi_1>H-\tau\). Convexity yields
\[
 H-\tau<\chi_1\le 2P\le H.
 \tag{38}
\]
No extension of that pressure disk to \(t=1/2\) is needed.

Use the corrected ordinary midpoint Hamiltonian of [the fixed model](fixed_model_symmetry_theorem.md) (1), (4):
\[
 r(q)=(1-\cos14\pi q)(1+\cos2\pi q),\quad
 g=\cos14\pi q+r(q)/10+r(q)\sin(2\pi q)/100
      +r(q+1/2)\cos(2\pi p-\gamma)/100-1/10,
 \quad \cos\gamma=-3/5,\quad\sin\gamma=4/5.
\]
At \(z=(1/2,1/2)\), \(Lz-z\in\mathbb Z^2\) for \(L=S^{-1}\); both \(r,r'\) vanish at \(1/2,1\), so the kick fixes \(z\) and \(g_{pp}=g_{pq}=0\). Since \(r''(1/2)=8\pi^2,\ r''(1)=392\pi^2\) and \(\cos(\pi-\gamma)=3/5\),
\[
 g_{qq}(z)=\pi^2(196+8/10+392\cdot3/500)=\pi^2\,24894/125.
\]
The negative-time Hamiltonian derivative is exactly a positive lower shear, since the linearized field is nilpotent. With \(k=\tau g_{qq}(z)/(2\pi)\),
\[
 DF(z)=\begin{pmatrix}1&0\\ k&1\end{pmatrix}
       \begin{pmatrix}3&-4\\-2&3\end{pmatrix},\qquad
 \underline\chi\le\log\lambda_u(DF(z))=\operatorname{arcosh}(3-2k)
 \le H-\frac{24894\pi}{250\sqrt2}\tau<H-221\tau.
 \tag{39}
\]
Use determinant one, the concavity tangent bound at 3 and \(H=\operatorname{arcosh}3\). The shift in \(r(q+1/2)\) is essential.

## 2. A global bound in the opposite direction

The analytic forward unstable log-multiplier pulled back by the structural conjugacy satisfies
\[
 \|\phi_\tau^{\rm fwd}-H-\tau B\|_\infty
 \le 3\cdot10^{10}\tau^2/(R-\tau),\qquad
 B=(g_{pp}-2g_{qq})/(4\pi\sqrt2).
 \tag{40}
\]
This is the coefficient and Cauchy remainder from [the analytic unstable potential](physical_exact_tripling_pressure_sign.md), “Model, orientation, exact jet” and “Explicit holomorphic physical potential on a tiny disk”: on \(|z|\le R\) that gauge has \(\|\phi_z^{\rm fwd}-H\|_\infty\le3\cdot10^{10}|z|\). The mean multipliers of the forward and inverse maps agree for every invariant probability by the area-preserving determinant identity and the bounded endpoint ratio of the stable/unstable parallelogram areas; pullback by conjugacy bijects the invariant probabilities. Thus (40) bounds \(\underline\chi\) despite the gauge and direction change.

For \(x=2\pi q,\ c_j=\cos(jx),\ s_j=\sin(jx)\) write \(T=(g_{qq}-g_{pp}/2)/\pi^2\). The \(p\)-independent terms are
\[
 -176.4c_7-.4 c_1+7.2c_6+12.8c_8
    -.04s_1-.08s_2-.25s_5-.72s_6+1.28s_8+.81s_9.
\]
Indeed \(r=1+c_1-c_7-(c_6+c_8)/2\) and
\(r s_1=s_1+s_2/2+s_6/2-s_8/2+s_5/4-s_9/4\).
The \(p\)-dependent term is the translate by \(q\mapsto q+1/2\) of
\((2-2c_1+194c_7+127c_8+71c_6)\cos(2\pi p-\gamma)/100\).
Combining the coefficients at 1, 6, 8 by the Euclidean amplitude rather than separate absolute sums yields
\[
 |T|\le 176.4+20.4\sqrt{1.01}+1.14+3.96<202.01,\qquad
 |B|=\pi |T|/(2\sqrt2)<224.5.
\]
Consequently \(\underline\chi>H-225\tau\) by (40). From this, (38) and (39), using \(1.762<H<1.763\),
\[
  \frac{220\tau}{4H}<
    \frac{2P-\underline\chi}{2(\underline\chi+2P)}
       =\tfrac12-\alpha_*<
    \frac{225\tau}{7.04}.
\]
The endpoint rational bounds imply (37). The attached exact replay **bgs_20261212_assignment_threshold_fixed_replay.py** checks all finite coefficient identities and rational margins; it is not a formalization of the analytic pressure inputs.
