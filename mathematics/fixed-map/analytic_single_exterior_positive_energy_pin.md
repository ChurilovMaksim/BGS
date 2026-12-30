# One remote positive experiment pins both an ergodic weak law and its unbounded energy

**General theorem.** On any increasing dimension sequence take arbitrary deterministic unitaries $U_N$, selfadjoint $A_N$ with $\sup_N\|A_N\|\le L$, and $U_N(h)=e^{ihA_N/N}U_N$ at real $h$. Let $X_{N,h}$ be the unfolded periodic eigenpoint process under one uniform continuous origin. Fix the true canonical energy
\[
 V_N(h)=N^{-2}\sum_m w(m/N)|\operatorname{Tr}U_N(h)^m|^2,
 \qquad w(t)=16(1-4|t-3/2|)_+^2.
\]
Take any one fixed probability $\eta$ on the real parameter line such that there are constants $R,c>0$ and $p>1/2$ with
\[
                 \eta(dh)\ \ge\ c\,1_{|h|\ge R}(1+h^2)^{-p}\,dh .       \tag{1}
\]
This permits a fixed arbitrarily large excluded interval about the pin; e.g. use the true Matérn density $2a^3/[\pi(a^2+h^2)^2]$ conditioned on $|h|\ge R$, any fixed $a>0$. No mass inside the exclusion, parameter atom at zero, or near-pin observation is required. Suppose only that this **same one positive experiment** satisfies
\[
 \int \mathcal L(X_{N,h})\,d\eta(h)\Rightarrow P,
 \qquad \limsup_N\int V_N(h)\,d\eta(h)\le E_P,                        \tag{2}
\]
where $P$ is a stationary translation-ergodic point-process law and $E_P=\mathbb E_P|\sum_{x\in X}\phi(x)|^2<\infty$ for $\phi(x)=e^{3\pi i x}\operatorname{sinc}^2(\pi x/4)$, with $\operatorname{sinc}(t)=\sin(t)/t$. Then for every bounded moving real $h_N$ the true weak law is $P$, and
\[
             V_N(h)\longrightarrow E_P
\tag{3}
\]
locally uniformly on the **whole complex plane** for its entire continuation defined by reflecting the second trace, with all positive-order complex derivatives tending locally uniformly to zero. In particular Sine2 gives the literal weak limit and $V_N(0)\to8/3$. Neither a fourth reading, variance measurement, separate intensity-UI hypothesis, native Birkhoff velocity decay, nor a rate in either part of (2) is assumed. The actual scalar kick is a specialization with physical displacement $h/N^2$. No claim is made that (2) is already verified for that family. Unlike exact signed two-window interpolation and variance-only exterior bounds, a *single* exterior law here suffices because the weak point-law benchmark supplies a universal lower energy bound.

## A dimension-free compact analytic bound from exterior polynomial tails

Write $\mathcal E_B$ for finite complex exponential polynomials $f(z)=\sum_j c_j e^{i\omega_j z}$ with $|\omega_j|\le B$, and $\lambda_p(dh)=(1+h^2)^{-p}dh$, a finite measure. There is a constant $C_{B,p,R}<\infty$ such that
\[
       \int |f|^2d\lambda_p\le C_{B,p,R}\int_{|h|\ge R}|f|^2d\lambda_p
                   \qquad(f\in\mathcal E_B).                          \tag{4}
\]
Moreover each compact $K\subset\mathbb C$ has $\sup_{z\in K}|f(z)|^2\le C_{K,B,p}\|f\|_{L^2(\lambda_p)}^2$. To prove the latter fix a smooth compact real frequency cutoff $\chi$ identically one on the whole band. The exact Fourier inversion formula for each exponential, then finite linearity, gives
\[
             f(z)=\int_{\mathbb R}\kappa_z(h)f(h)\,dh,
 \quad \kappa_z(h)=\frac1{2\pi}\int \chi(\omega)e^{i(z-h)\omega}d\omega .
\]
For $z$ in a complex compact the kernels and any fixed number of their $z$-derivatives decay faster than every power in real $h$, uniformly, by repeated integration by parts on the fixed compact frequency domain. Cauchy--Schwarz with weight $\lambda_p$ therefore gives the stated compact bound with no separation of frequencies or dependence on their number. To prove (4) by contradiction normalize a failing sequence by its full norm, so its exterior norm tends to zero and full norm equals one. The compact bound and Montel give a subsequential entire locally uniform limit. Its exterior integral is zero by Fatou, and by continuity it vanishes on an exterior open interval. The identity theorem forces the limit identically zero; uniform convergence on $[-R,R]$ makes the interior norm tend to zero too, contradicting the normalization. This proves existence of a finite constant, not an asserted sharp or numerically optimized constant. Combining (1) and (4), for **any finite number of components** $f_j\in\mathcal E_B$ and nonnegative weights $c_j$,
\[
  \sup_{z\in K}\sum_j c_j |f_j(z)|^2\le C_{K,B,p,R,c}
                         \int\sum_j c_j|f_j(h)|^2d\eta(h).            \tag{5}
\]
Indeed apply the scalar pointwise inequality to each component before summing; vector dimension is irrelevant. No uniform compact-window estimate for arbitrary finite exponential polynomials would be true with a light-tailed fixed sampling law in general. The polynomial tails and bounded omitted central interval are doing real work in this step.

## Application to the exact physical trace curve

In an eigenbasis of the selfadjoint $A_N$, every $N^{-1}\operatorname{Tr}U_N(h)^m$ is a finite polynomial in $h$ with real frequencies $N^{-1}\sum_{j=1}^m a_{x_j}$. For the positive weight dates $0<m/N<7/4$ every frequency has absolute value at most $B=(7/4)L$. Denote these normalized amplitudes by $q_m(h)$; in particular this is the whole signed trace, not a phase-annealed input or an independent-row model. The entire continuation of the energy is
\[
           \widetilde V_N(z)=\sum_m w(m/N)q_m(z)\overline{q_m(\bar z)} .
\]
By (5), Cauchy--Schwarz over the dates on a compact $K$ enlarged by its conjugate, and the bounded single positive mean in (2), $\widetilde V_N$ is locally uniformly bounded on the entire plane. Thus it is a normal family. On the real line it is exactly the original nonnegative $V_N$.

The preceding analytic scalar-coupling weak transfer theorem (or its weak-only Poisson-Laplace version) applies to (2) because the support in (1) contains accumulation points. It gives the weak point law $P$ at every bounded moving real pin, without any native speed estimate. At every such sequence we also know
\[
                 \liminf_N V_N(h_N)\ge E_P .                           \tag{6}
\]
Here is the exact step: finite periodization of $\phi$ has Fourier coefficients $N^{-1}\widehat\phi(m/N)$ and $|\widehat\phi(t)|^2=w(t)$, with the turn convention $e^{2\pi i t x}$. Therefore the expectation over the one common origin of $|\sum_{x\in X_{N,h}}\phi(x)|^2$ is precisely $V_N(h)$ by Parseval. Every finite process has first intensity one, and any weak stationary limit has intensity at most one. Since $|\phi(x)|=O((1+|x|)^{-2})$, truncation to bounded spatial intervals, vague convergence, and the uniform expected absolute tail $O(R^{-1})$ give weak convergence of the complex pulses without using count-square UI. Portmanteau for the nonnegative continuous squared modulus proves (6). In the intensity-one Sine2 case the standard Fourier covariance identity $\mathbb E|\sum\phi|^2=\int w(t)\min(|t|,1)dt=8/3$ applies; $\widehat\phi(0)=0$ and the whole band is above one. There is no inferred equality in (6) from weak convergence alone.

Take any locally uniformly convergent subsequence of the normal family with entire limit $V_*$. By (6), $V_*(h)\ge E_P$ for every real $h$. Fatou on the nonnegative actual real energies and the second part of (2) imply $\int V_*d\eta\le E_P$. Consequently $V_*=E_P$ almost everywhere for $\eta$; by (1), continuity and the identity theorem, $V_*$ is identically $E_P$ on $\mathbb C$. Every subsequence has that same further compact-open limit. Cauchy differentiation gives the full conclusion (3), including all derivatives and bounded real moving pins. No assumption about a limiting variance of the positive readings was used; their unbounded higher powers may still fail UI, and the theorem says nothing about integrating (3) over a moving unbounded region without further information.

**Controls and scope.** Even positive polynomials show why the weak benchmark matters: $E(h)=|1-e^{i\omega h}|^2$ has a zero at the pin and positive mean on the exterior, while $|1+e^{i\omega h}|^2$ has strict pin excess, despite finite bandwidth and one positive mean. A single isolated parameter is not a uniqueness support in the general family, as the earlier analytic weak theorem demonstrates; the present exterior density condition is stronger because controlling a genuinely unbounded energy requires a normal-family bound. For native $A_N$ the recent one-positive-mean excess theorem has a sharper explicit constant and full Hilbert-vector coherence using actual RMS speed. The new general statement here requires no velocity decay, allows a completely excluded central neighborhood, allows arbitrary fixed exterior polynomial-tail laws (not just one Matérn density), and concludes analytic compact-open energy flattening from the same one origin weak and energy benchmark. Its proof is not an evaluation of the physical positive mean or a resolution of the central signed sector. The earlier conditional secular lift, rank-one pin, weak analytic mixture transfer, and exterior sharp mean/variance studies are acknowledged dependencies or distinct related results; no novelty is asserted for elementary Fourier smoothing or normal families.
