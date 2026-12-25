# Exact nonlinear hard Green separation, complete one-copy monitored mixing and broad canonical second-trace renewal

**Registry:** BGS-TRACE-1317.

## Nonlinear holonomy cutoffs for the physical hard Green aperture

Consider the actual four-endpoint dynamics $Q_N=(\operatorname{Ad}U_N)^{\otimes2}$. In the consistent reflected endpoint convention write $$u(Z)=z_1-z_2+z_3-z_4,\qquad
 u_h(Z)=h(z_1)-h(z_2)+h(z_3)-h(z_4)$$ for the signed physical and nonlinear conjugacy totals. The projector $P_G$ is the hard ordinary total-residue aperture of fixed small radius $C_G\tau$. In the following statements the Hilbert--Schmidt norm of a finite matrix acting on the four-endpoint Hilbert space is unnormalized.

::: theorem
[]{#thm:native-hard-Green-holonomy-cutoff label="thm:native-hard-Green-holonomy-cutoff"} There is a fixed smooth real function $0\le b\le1$ on the total torus, zero on a fixed enlarged neighborhood of the hard aperture in conjugacy coordinates and one outside a larger fixed small buffer, and a fixed $\delta>0$, with the following properties. Define $$\begin{split}
 C_N^{h}&=\sum_{|v|_\infty\le N^\delta}
                  \widehat b(v)\rho_2(W_v(0)),\\
 B_N&=\tfrac12(C_N^{h}+(C_N^{h})^*),\qquad
 B_{N,j}=Q_N^{-j}B_NQ_N^j ,
 \end{split}$$ where $\rho_2$ is the balanced four-factor holonomy representation. For some fixed $\gamma>0$, $$\|B_N-\operatorname{AW}_N(b(u_h))\|_{\rm op}\le CN^{-\gamma},
 \qquad \|B_NP_G\|_{\rm op}\le CN^{-\gamma}.
 \tag{1}$$ Let $E$ be the orthogonal range projection onto the complete generalized eigenspace of $P_GQ_NP_G$ with eigenvalues $|z|\ge1-\varepsilon_N$, $\varepsilon_N=N^{-a}$, and set $M=\operatorname{rank}E$. Then for every signed integer $j$, $$\|B_{N,j}E\|_{\rm HS}
 \le C\sqrt M\bigl(N^{-\gamma}+|j|\sqrt{\varepsilon_N}\bigr).
 \tag{2}$$ The Fourier terms of $B_{N,j}$ have exactly the transported windings $B^{-j}v$.

There is also a relative pointwise form. Fix a nonlinear total aperture of radius $r=C_0N^{-\alpha}$, $0<\alpha<b_\tau$, on the physical coherent grid, where $b_\tau$ is the established conjugacy Hölder exponent. Its grid cardinality is comparable to $N^8r^{D_2}$, with $D_2$ the signed additive collision exponent. For some fixed $\epsilon',\gamma',c'>0$, outside at most $CN^{-c'}N^8r^{D_2}$ exceptional tuples in this aperture, $$\left\|\left(B_{N,j}-b(L^ju_h(Z))I\right)\Gamma_Z\right\|
       \le CN^{-\gamma'},
 \qquad |j|\le(\tfrac12+\epsilon')\log_\lambda N .
 \tag{3}$$ Here $B=L^{-T}$ is the dual winding automorphism and $\Gamma_Z$ is the actual normalized coherent product vector. Neither (2) nor (3) asserts that the full signed Green trace is determined by the nonlinear total.
:::

::: proof
*Proof.* *Cutoff separation.* In the fixed adapted torus metric, $\|u_h(Z)-u(Z)\|\le C_h\tau$ by the uniform near-identity conjugacy bound. Choose fixed radii $$C_G\tau<r_1<r_2<r_3<r_4,\qquad r_3>r_2+C_h\tau ,$$ all in a sufficiently small no-wrap neighborhood. Choose a smooth real $0\le c\le1$, equal one on the hard aperture and supported within radius $r_1$, and take $b$ zero within radius $r_3$ and one outside radius $r_4$. Smooth cutoffs with these properties are obtained using fixed norm-equivalent coordinate balls and support margins. The ordinary total Weyl harmonics commute exactly, because the balanced outgoing and incoming endpoint signs cancel their symplectic multiplier. Thus $$C_N=\operatorname{Op}_N(c(u)),\qquad C_NP_G=P_G
 \tag{4}$$ exactly, as a scalar multiplier on simultaneous total-residue labels. No smoothing of $P_G$ is required.

The subcritical operator-norm holonomy comparison gives $$\|\rho_2(W_v)-\operatorname{AW}_N(e(v\cdot u_h))\|_{\rm op}
 \le C\{(1+|v|)N^{1/2-b_\tau}+|v|^2/N\}.$$ Choose $\delta<\min(b_\tau-1/2,1/2)$. Smoothness of $b$ gives absolute Fourier summability and a rapidly decreasing tail outside the truncated square. Summation of the displayed bound and contractivity of anti-Wick quantization give $$\|B_N-\operatorname{AW}_N(a)\|_{\rm op}\le CN^{-\gamma_0},
 \qquad a(Z)=b(u_h(Z))
 \tag{5}$$ for fixed $\gamma_0>0$, and in particular $\|B_N\|_{\rm op}\le1+CN^{-\gamma_0}$. Symmetrization costs no extra error because $a$ is real.

Mollify the physical Hölder symbol $a$ with a smooth nonnegative compactly supported mollifier at radius $s=N^{-\nu}$, yielding $a_s$. It differs in supremum norm from $a$ by $O(s^{b_\tau})$; its fixed-order derivatives satisfy $\|a_s\|_{C^p}\le C_p s^{-p}$. Since $a$ vanishes on a fixed neighborhood of the support of $c(u)$, $$a_s c(u)=0
 \tag{6}$$ for all large $N$. For a smooth periodic symbol $p$ on the eight-dimensional physical torus set $M_j(p)=\sum_k(1+|k|)^j|\widehat p(k)|$. Repeated integration in a largest coordinate gives $M_1(a_s)+M_2(a_s)\le Cs^{-14}$. The exact Gaussian anti-Wick multiplier for an ordinary Weyl harmonic differs from one by $O(|k|^2/N)$ in the small centered range; outside that range the cap two is bounded by the same expression. Consequently, $$\|\operatorname{AW}_N(a_s)-\operatorname{Op}_N(a_s)\|_{\rm op}
       \le CN^{-1}M_2(a_s).$$ The exact Weyl product law has scalar phase whose difference from one is bounded by $C|k||l|/N$ on unwrapped Fourier indices. Absolute summation therefore yields $$\|\operatorname{Op}_N(a_s)C_N
       -\operatorname{Op}_N(a_s c(u))\|_{\rm op}
 \le CN^{-1}M_1(a_s)M_1(c(u))\le CN^{-1}s^{-14}.$$ This estimate includes possible finite-lattice aliases. Choose $0<\nu<1/28$. Equations (4)--(6), the anti-Wick comparison and its supremum contraction now give $$\|B_NP_G\|_{\rm op}
 \le C\bigl(N^{-\gamma_0}+s^{b_\tau}+N^{-1}s^{-14}\bigr)
 =O(N^{-\gamma})$$ for a fixed positive $\gamma$, proving (1).

*Complete algebraic near-unit loss.* The Schur triangular form on the invariant generalized eigenspace gives $\|EQ_NE\|_{\rm HS}^2\ge(1-\varepsilon_N)^2M$. The backward compressed adjoint has the same Hilbert--Schmidt norm. Thus $\|(I-E)Q_N^{\pm1}E\|_{\rm HS}\le\sqrt{2\varepsilon_NM}$. By exact signed unitary telescoping and $E\le P_G$, $$\|(I-P_G)Q_N^jE\|_{\rm HS}\le |j|\sqrt{2\varepsilon_NM}.$$ Apply (1) to the retained part of $Q_N^jE$ and the uniform operator bound on $B_N$ to its complement: $$\|B_{N,j}E\|_{\rm HS}
 =\|B_NQ_N^jE\|_{\rm HS}
 \le\|B_NP_G\|_{\rm op}\sqrt M
      +\|B_N\|_{\rm op}|j|\sqrt{2\varepsilon_N M}.$$ This proves (2) without normality. Winding covariance is exact term by term under $Q_N^{-j}(\cdot)Q_N^j$.

*Relative good packets beyond the half-Ehrenfest date.* We use the relative signed collision conditioned Gibbs estimate and its external-block extension established in the relative supercritical corridor. Recall that the signed collision event of radius $r$ has probability comparable to $r^{D_2}$. A sufficiently small expansion threshold $\kappa<H=\log\lambda$ can be chosen strictly above both the ordinary coordinate Gibbs Lyapunov mean and each coordinate graph Gibbs mean, in both signed time directions. Outside relative probability $O(N^{-c_b})$, all signed trajectory prefixes longer than $b_0\log N$, including prefixes beyond the collision Bowen window, have expansion sum at most $\kappa$ times their length. The same holds for every contiguous segment of length at least $b_0\log N$ up to any fixed $O(\log N)$ terminal date. Here $b_0>0$ is any sufficiently small fixed threshold. The external-block estimate is essential: the product Gibbs bound relative to a central Bowen box factors into its central weight, a pressure-zero partition sum for the free gap, and an exponentially small tilted partition sum for the external exceptional block.

Physical grid cells have equal area and diameter $O(N^{-1})$, so their $h$-images change the signed total by $O(N^{-b_\tau})=o(r)$. Apply the collision pressure bounds to slightly enlarged and shrunk apertures to obtain the grid count $N^8r^{D_2}$ up to fixed multiplicative constants. The retained cells failing to meet the relative good set number $O(N^{8-c_b}r^{D_2})$. Choose in every other cell a good physical point at which the full-measure scalar quadratic identity and derivative identities hold. These identities are not sampled directly at the grid centers.

Choose a terminal date $T_N=\lfloor(\frac12+\eta)\log N/H\rfloor$ with fixed $\eta>0$ so small that $\kappa(\frac12+\eta)<H/2$ with spare margin. Signed finite segment expansion transfers from the selected area points to grid centers with a slight fixed threshold increase still below $H$, since their orbit discrepancies through $T_N$ are bounded by $CN^{-1}\Lambda^{T_N}=O(N^{-c})$ with the actual near-linear adapted derivative ceiling $\Lambda$. The Hölder distortion of the log-length observable sums is $o(1)$. The moving adapted-cap pointwise recurrence for the coherent leg therefore gives $$D_j\le C\sqrt{1+\log N}\,N^{-1/2+\omega}e^{\kappa j},
 \qquad0\le j\le T_N ,$$ where $\omega>0$ can be made arbitrarily small by choosing the cap and segment exponents. Set $J=\lfloor a_0\log N\rfloor$, where $a_0>0$ is small enough for the uniform growing early oscillator calculation, and take $\omega<a_0(H-\kappa)/4$. For all $|l|\le C N^{1/2+\epsilon_l}$, with a sufficiently small fixed $\epsilon_l>0$, the late-factor scalar error on the original packet is bounded by $$C|l|\sum_{j=J}^{T_N}\lambda^{-j}(D_j+N^{-1})
 +C|l|^2N^{-1}\lambda^{-2J}
 +C|l|\lambda^{-T_N}.$$ Each term is an inverse power, by $\epsilon_l+\omega<a_0(H-\kappa)$, $2\epsilon_l<2a_0H$, and $\epsilon_l<\eta$. Late factors are replaced from right to left on the original stable and unstable packets separately.

The early oscillator displacement and real quadratic phase error at the chosen area-good points have bounds respectively $$C|l|N^{-1/2}e^{-(H-\kappa)J},\qquad
 C|l|^2N^{-1}(1+\log N)
     N^{b_0(\log\Lambda-H)}e^{-(H-\kappa)J}.$$ These follow from the all-prefix derivative envelopes of the relative good event and the exact scalar quadratic tail decomposition in the growing oscillator proof. They are inverse powers after taking $b_0,\epsilon_l$ sufficiently small. The smooth finite early coefficients transfer from the chosen area points to the cell centers by their fixed-order log-time derivative bounds, with a spare inverse-power margin. Combining the early oscillator formula, the late scalar comparison and the real unitary-deficit identity gives at every retained good leg $$\|W_l(0)\psi_z-
        e^{ic_\tau(l/\sqrt N)_u(l/\sqrt N)_s}
                  e(l\cdot h(z))\psi_z\|\le CN^{-\gamma_1}
 \tag{7}$$ for a fixed positive $\gamma_1$. All estimates are uniform in the stated winding range for the actual map.

In the balanced product $\Gamma_Z$ the common scalar quadratic phase in (7) cancels between the two outgoing and the two conjugate incoming factors. Tensor telescoping gives $$\|(\rho_2(W_l)-e(l\cdot u_h(Z))I)\Gamma_Z\|
 \le CN^{-\gamma_1}.$$ The adjoint obeys the corresponding conjugate scalar estimate by unitarity. Shrink the Fourier truncation exponent $\delta$ so that $0<\delta<\epsilon_l/3$; choose $0<\epsilon'<\epsilon_l-\delta$. Then every transformed winding $B^{-j}v$, $|v|_\infty\le
N^\delta$, $|j|\le(\frac12+\epsilon')\log_\lambda N$, lies inside the corridor of (7). Absolute Fourier summation, the rapid tail and exact covariance prove (3), since $(B^{-j})^T=L^j$. ◻
:::

The positive frame resolution shows precisely the remaining restriction of this estimate. Even if an algebraic near-unit subspace $E$ is already concentrated on the initial aperture of radius $r$, converting (3) to its positive mixed-state loss incurs an additive bound $$C N^4r^{D_2}\bigl(N^{-2\gamma'}+N^{-c'}\bigr)$$ per tested date. Indeed for good coherent packets one uses $\|b(L^ju_h(Z))E\Gamma_Z\|^2\le
2\|E B_{N,j}\Gamma_Z\|^2+CN^{-2\gamma'}$, while bad packets are bounded by one; the exact frame has weight $N^{-4}$. The first term summed over the full frame is bounded by $2\|B_{N,j}E\|_{\rm HS}^2$. There is no general replacement of the factor $N^4r^{D_2}$ by $\operatorname{rank}E$. Additional relative control on adaptive surviving sets or quantum interference is needed to improve the global hard Green rank estimate beyond this accounting. The same cutoff separation and subcritical operator comparison apply in degree one, with two physical legs instead of four.

### Complete one-copy broad Green mixing and the canonical broad-memory renewal

**Actual hard-power theorem.** Let $Q=\operatorname{Ad}U_N$ on the normalized Hilbert--Schmidt matrix space at the literal zero twist. Let $P_G^{(1)}$ be the hard ordinary one-copy signed-total-residue aperture, the projection onto centered physical Weyl labels in the fixed small Green radius, including the scalar. Put $D=P_G^{(1)}QP_G^{(1)}$ on its retained range. There is a sufficiently large fixed $C_*$ such that, with $$T_N=\left\lceil C_*(\log N)^2(1+\log\log N)^3\right\rceil ,$$ the true traceless complement satisfies $$\|D^{T_N}|_{\operatorname{ran}P_G^{(1)}\ominus\mathbb CI}\|
      \le\tfrac12,\qquad
 \|D^m|_{\operatorname{ran}P_G^{(1)}\ominus\mathbb CI}\|
      \le2^{-\lfloor m/T_N\rfloor}.
\label{eq:one-copy-green-power-1}$$ The scalar is an exact reducing eigenvector at one. Consequently the complete monitored trace is $$\operatorname{Tr}D^m
                    =1+O(N^2 2^{-\lfloor m/T_N\rfloor}),$$ and tends to one with arbitrary inverse-power error at positive Heisenberg clocks. This is a true broad one-copy hard-compression theorem, not the earlier microscopic four-endpoint count-two result and not a gap for the uncompressed unitary adjoint. The proof controls singular vectors directly by using the actual phase-uniform two-anchor lower gap.

#### Exact nonlinear cutoff and squared coherent bad-mass bound.

The hard Green nonlinear cutoff separation applies to degree one by the same proof with two signed endpoints. The actual conjugacy displacement is uniformly $O(\tau)$, the ordinary hard projector is an exact commuting-Weyl total-residue multiplier, and the chosen cutoff $b$ is smooth, real, between zero and one, identically zero on a fixed enlarged nonlinear-total neighborhood containing the hard physical aperture, and identically one beyond a larger fixed small radius $r_4$. This radius is taken within the fixed linear lift uniqueness neighborhood. The actual symmetrized finite Fourier holonomy sum $B_N$ satisfies $$\|B_N-\mathcal A_N(b(u_h))\|\le C N^{-\gamma},
      \quad \|B_NP_G^{(1)}\|\le C N^{-\gamma},\quad
      \|B_N\|\le C ,
 \qquad u_h=h(z_1)-h(z_2).$$ For clarity, separation from the hard physical aperture is proved by choosing a smooth ordinary-total multiplier $c$ equal to one on that aperture, whose support has a fixed physical buffer from the support of $b(u_h)$. Its ordinary Weyl quantization obeys $C_NP_G^{(1)}=P_G^{(1)}$ exactly. After mollifying the Hölder symbol $b(u_h)$ at a small inverse-power radius, its symbol product with c is identically zero. The fixed-order ordinary Weyl product and Gaussian anti-Wick comparison, with absolute Fourier coefficient moments, yield an operator error $O(N^{-\gamma})$, including the mollification's inverse-power sup error. The subcritical native holonomy character comparison gives the same order of error for the actual finite smooth Fourier sum of b. These proofs use only the fixed endpoint count, so reducing four endpoints to two preserves all estimates.

Take $J=\lceil C_J\log\log N\rceil$, $C_J>3/H$, and let $B_j=Q^{-j}B_NQ^j$. For $|j|\le J$, exact covariance transforms the holonomy Fourier labels by $B^{-j}$ (here the italic matrix $B=L^{-T}$). Choose the original winding cutoff with a small fixed exponent; its extra factor $\lambda^J$ stays in a strictly subcritical operator-norm corridor. Uniform op scalar comparison and the smooth Fourier tail give, for some fixed $\gamma'>0$, $$\|B_j-\mathcal A_N(b_j)\|\le C N^{-\gamma'},
                         \qquad b_j(Z)=b(L^j u_h(Z)).$$ The Hölder norms of these bounded real symbols grow at most by fixed powers of $\log N$. Mollify at a fixed small inverse-power scale, use absolute Fourier-moment Weyl product and Gaussian anti-Wick comparison for the smooth mollifications and their product, and absorb the polylogarithmic factors. This gives a further uniform inverse-power estimate $$\|B_j^2-\mathcal A_N(b_j^2)\|
                                   \le C N^{-\gamma''}.$$ Here no long-time Egorov error is invoked: the transformed frequencies are in the established subcritical scalar comparison.

For any vector $Y$, its product coherent Husimi measure has total mass $\|Y\|^2$. The mass on $|L^j u_h|\ge r_4$, where $b_j=1$, is at most $\langle Y,\mathcal A_N(b_j^2)Y\rangle
 \le\|B_jY\|^2+C N^{-\gamma''}\|Y\|^2$. Off the union of these bad sets for $|j|\le J$, exact small-lift tracking of the linear dynamics bounds $|u_h|\le C\lambda^{-J}$.

For each fixed native anchor $R_i=\operatorname{Ad}W_{l_i}(0)$, $l_1=(7,0),l_2=(0,1)$, the fixed subcritical op approximation is $\mathcal A_N(e(l_i\cdot u_h))$, with inverse-power error. Anti-Wick quantization is a compression of diagonal multiplication under the coherent frame analysis isometry, so $\|\mathcal A_N(f)Y\|^2\le\langle Y,\mathcal A_N(|f|^2)Y\rangle$. Apply this to $f=e(l_i\cdot u_h)-1$, using the small bound outside the bad union and the cap two everywhere. We obtain the deterministic estimate $$\sum_{i=1}^2\|(R_i-I)Y\|^2
   \le C(\lambda^{-2J}+J N^{-\gamma_2})\|Y\|^2
                              +C\sum_{|j|\le J}\|B_jY\|^2
\label{eq:one-copy-green-anchor}$$ for fixed $\gamma_2>0$. This is a squared positive cutoff bound, not an assertion that all vectors satisfy the holonomy test.

#### Time-Fourier coercivity on an actual compressed trajectory.

Suppose a unit traceless $X_0$ in the hard aperture survives to time $m$ with $\|D^mX_0\|>1/2$. Write $F_t=D^tX_0$, $0\le t\le m$. Every such vector is in the hard aperture, traceless, and has norm between one half and one. The exact loss budget is $$QF_t-F_{t+1}=(I-P_G^{(1)})QF_t=:e_t,\qquad
                     \sum_{t=0}^{m-1}\|e_t\|^2
                            =1-\|F_m\|^2\le1.$$ For a central date $J\le t\le m-J$, true signed unitary telescoping gives $$\|Q^jF_t-F_{t+j}\|^2
      \le |j|\sum_{s\ {\rm between}\ t,t+j}\|e_s\|^2
                 \qquad(|j|\le J).$$ Backward steps use $Q^{-1}F_{s+1}-F_s=-Q^{-1}e_s$; they do not use an inverse compression. Since $F_{t+j}$ is inside the hard aperture, $\|B_NF_{t+j}\|\le CN^{-\gamma}$. For each fixed $j$, summing over central times counts each loss term on at most $|j|$ intervals, and hence $$\sum_{J\le t\le m-J}\|B_j F_t\|^2
       \le C(mN^{-2\gamma}+j^2).$$ Sum [\[eq:one-copy-green-anchor\]](#eq:one-copy-green-anchor){reference-type="eqref" reference="eq:one-copy-green-anchor"} over those times: $$\sum_{J\le t\le m-J}\sum_{i=1}^2\|(R_i-I)F_t\|^2
        \le C\bigl(m\lambda^{-2J}+mJ N^{-\gamma_3}+(1+J)^3\bigr)
\label{eq:one-copy-green-anchor-sum}$$ for fixed $\gamma_3>0$.

Choose a nonzero real smooth $f$ supported strictly in $(1/4,3/4)$ and $f_t=f(t/m)$, extended by zero. For $m>8J$ all nonzero coefficients lie in the central interval. For every phase $|\zeta|=1$ form the actual traceless matrix $Y_\zeta=\sum_t f_t\zeta^{-t}F_t$. Parseval on the phase circle with Haar probability gives $$\int\|Y_\zeta\|^2\,d\zeta
                 =\sum_t f_t^2\|F_t\|^2\ge c_f m .$$ The true covariance residual has the exact expression $$(Q-\zeta)Y_\zeta
   =\sum_t f_t\zeta^{-t}e_t
                +\sum_t\zeta^{1-t}(f_{t-1}-f_t)F_t .$$ Its phase integral of squared norm is at most $C$, using Parseval, the loss budget and $O(m^{-1})$ adjacent coefficient differences. Similarly each phase-integrated anchor residual is its weighted trajectory energy, and their sum is bounded by [\[eq:one-copy-green-anchor-sum\]](#eq:one-copy-green-anchor-sum){reference-type="eqref" reference="eq:one-copy-green-anchor-sum"}.

The actual phase-uniform two-anchor degree-one gap states, for every traceless $Y$ and every $|\zeta|=1$, $$\|(Q-\zeta)Y\|+\sum_{i=1}^2\|(R_i-I)Y\|
                         \ge c_0(\log N)^{-1}\|Y\| .$$ Square, use Cauchy--Schwarz on the three terms and integrate over $\zeta$ with $Y=Y_\zeta$. We obtain $$c_1 m/(\log N)^2\le
         C\left(1+m\lambda^{-2J}+mJ N^{-\gamma_3}+(1+J)^3\right).$$ Because $C_J>3/H$, the terms proportional to m are absorbed into the left at large $N$. The remaining inequality forces $m\le C_2(\log N)^2(1+J)^3$, contradicting $m=T_N$ with a sufficiently large fixed coefficient. Hence the traceless contraction at $T_N$ is at most one half. Submultiplicativity and the exact scalar reducing direction prove [\[eq:one-copy-green-power-1\]](#eq:one-copy-green-power-1){reference-type="eqref" reference="eq:one-copy-green-power-1"} and the claimed trace result. This handles every surviving singular trajectory, rather than only compressed eigenstates.

#### Complete broad-memory signed renewal for the original canonical second trace.

On the complete physical traceless space split $P'=P_G^{(1)}-P_{\rm sc}$ and $R=I-P_G^{(1)}$. In this orthogonal decomposition let $$Q|_{I^\perp}=\begin{pmatrix} A&B_0\\ C&E_{\rm out}\end{pmatrix}.$$ The inside block A has the true power bound [\[eq:one-copy-green-power-1\]](#eq:one-copy-green-power-1){reference-type="eqref" reference="eq:one-copy-green-power-1"}. For every fixed $D_*>0$ take $K=\lceil C_{D_*}T_N\log N\rceil$. Then throughout $m\asymp N$ the exact full actual second trace has the renewal identity $$|\operatorname{Tr}U_N^m|^2
   =1-m[z^m]\log\det\left(
          I-z E_{\rm out}-\sum_{k=0}^{K-1}z^{k+2} C A^k B_0
                    \right)+O(N^{-D_*}).
\label{eq:one-copy-green-renewal}$$ Unlike the earlier four-endpoint microscopic renewal, the eliminated block here is the broad one-copy inside region of the original second trace.

Indeed on $|z|\le\rho_N=e^{-1/N}$, the inside resolvent $H_A(z)=(I-zA)^{-1}$ has the exact series with truncation error $$\left\|H_A(z)-\sum_{k=0}^{K-1}z^kA^k\right\|
                   \le C T_N\,2^{-\lfloor K/T_N\rfloor}.$$ The full Schur determinant is $\det(I-zQ|_{I^\perp})=\det(I-zA)\det S(z)$, where $S(z)=I-zE_{\rm out}-z^2 C H_A(z)B_0$. Its inverse is exactly the outside block of the full contraction resolvent, so $\|S^{-1}(z)\|\le CN$ on this disc. Replacing the inside resolvent by its finite polynomial defines $S_K$, for which $\|S^{-1}(S_K-S)\|$ is smaller than any prescribed inverse power by increasing $C_{D_*}$. Thus $S_K$ is invertible throughout the disc, and the normalized analytic logarithms satisfy $$|\log\det S_K-\log\det S|
                     \le C N^3 T_N\,2^{-\lfloor K/T_N\rfloor}$$ by the absolutely convergent small-matrix logarithm series and dimension at most $N^2$. Multiplication of the m-th Cauchy coefficient by m costs $m\rho_N^{-m}=O(N)$ in the positive Heisenberg band. The inside block's own trace is superpolynomially small there by its true power bound. Restore the exact scalar in the determinant coefficient identity; this proves [\[eq:one-copy-green-renewal\]](#eq:one-copy-green-renewal){reference-type="eqref" reference="eq:one-copy-green-renewal"}. Weighting by the actual canonical weights preserves the arbitrary inverse-power precision by increasing $D_*$.

Thus every occurrence of a longer than K consecutive broad nonscalar inside dwell can be removed collectively in the complete signed second trace, including its arbitrary fragmentation elsewhere and the all-inside histories. The remaining outside determinant retains the actual outside block and every shorter completed return coefficient, without a probabilistic replacement. This is a direct canonical reduction, but it does not evaluate those coefficients' signed aggregate or prove the fixed-twist canonical limit.
