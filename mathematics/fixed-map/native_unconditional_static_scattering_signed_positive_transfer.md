# Unconditional native signed and positive static scattering transfer

**Registry:** BGS-TRACE-1450.

# Static unitary scattering and exact canonical comparison

#### Microscopic count squeeze for the static kick-diagonal exterior. {#sec:native-kick-diagonal-static-count-squeeze}

We use the actual unitary $Q=\operatorname{Ad}U_N$ at the literal coupling, and its reducing scalar projection $P_{\rm sc}$. On $I^\perp$ put $P=D_A-P_{\rm sc}$ and $R=I-D_A$. This is the *kick-diagonal split*, not the broad Green aperture. Write $$Q_0=Q|_{I^\perp}
       =\begin{pmatrix}A&B\\ C&D\end{pmatrix}.$$ Here $A$ is the centered compression of the actual one-step stochastic matrix $P_N$, so its previously established singular gap gives $\|A\|\leq\rho<1$ uniformly. Define the exact exterior graph and scattering operators for $|\lambda|=1$ by $$X(\lambda)=(\lambda-A)^{-1}B,\qquad
 S(\lambda)=D+C X(\lambda),\qquad S_0=S(1).$$ For a unitary $F$ denote by $n_F(J)$ its eigenangle count in the closed angular interval $J$, with multiplicity and angular branch near zero.

For every fixed $L>0$ there are $\eta_N\to0$ and $k_N=o(N)$ such that uniformly for $-L\leq u\leq v\leq L$, $$\begin{split}
 n_{Q_0}([u/N,v/N])
   &\leq n_{S_0}([(u-\eta_N)/N,(v+\eta_N)/N])+k_N,\\
 n_{S_0}([u/N,v/N])
   &\leq n_{Q_0}([(u-\eta_N)/N,(v+\eta_N)/N])+k_N .
 \end{split}
 \label{eq:native-kick-diagonal-static-count-squeeze}$$ The full $Q$ count restores the single removed scalar if the interval contains zero. All other stationary multiplicities are retained. In particular the criterion of $O(N)$ central microscopic counts on every fixed bounded rescaled interval is equivalent for $Q$ and for the static exterior unitary $S_0$, without a delay-weighted pencil. This does not assert the criterion itself.

For the proof, $\rho<1$ gives uniform bounds on $X(e^{it})$, $S(e^{it})$ and their fixed first two angular derivatives. Unitarity of $Q_0$ and the exact identity $$Q_0\binom{X(\lambda)y}{y}
        =\binom{\lambda X(\lambda)y}{S(\lambda)y}$$ give $\|S(\lambda)y\|=\|y\|$, hence unitarity of $S(\lambda)$. Differentiating this identity at $\lambda=e^{it}$, and pairing the differentiated identity against the undifferentiated one, the two inner products involving $X'$ cancel. The remaining equality is $$S(e^{it})^*\partial_t S(e^{it})
                         =-i X(e^{it})^*X(e^{it}).$$ In particular $\partial_t S(e^{it})|_{t=0}
                    =-i S_0 X(1)^*X(1)$. These are exact fixed-gap scattering relations.

Use the high-rank microscopic spectral diffusion theorem [\[eq:native-regular-diagonal-microscopic-diffusion\]](#eq:native-regular-diagonal-microscopic-diffusion){reference-type="eqref" reference="eq:native-regular-diagonal-microscopic-diffusion"}. Intersect its diagonal subspace with $I^\perp$, losing at most one dimension, and denote the resulting projection by $H_N\leq P$. Set $E_N=P-H_N$, with $k'_N=\operatorname{rank}E_N=o(N)$. The diffusion bound implies, for every fixed $C_0>0$, $$\sup_{|\zeta|=1}
   \|H_N{\bf1}_{\{|\lambda-\zeta|\leq C_0/N\}}(Q_0)\|
                                \longrightarrow0 ,$$ since for orthogonal projections $\|H_N\Pi\|^2=\|H_N\Pi H_N\|$ and subprojection preserves the bound. Thus $H_N$ has arbitrarily small operator overlap with every microscopic spectral arc. This is a statement about high diagonal directions, not a localization assertion about all near-angle eigenoperators.

#### Forward squeeze.

Let $J_N=[u/N,v/N]$, $t_0=(u+v)/(2N)$, $\lambda_0=e^{it_0}$, $w_N=(v-u)/(2N)$ and $\delta_N=2\sin(w_N/2)$. Every $f$ in the centered spectral subspace $\mathcal W=
\operatorname{ran}{\bf1}_{J_N}(Q_0)$ satisfies $\|e\|\leq\delta_N\|f\|$, where $e=(Q_0-\lambda_0)f$ also lies in $\mathcal W$. Restrict this space by the two linear conditions $E_N f=0$ and $E_N e=0$, costing codimension at most $2k'_N$. Writing $x=Pf$, $y=Rf$, we have $x=H_N f$, $Pe=H_N e$, and hence uniformly $$\|x\|=o(1)\|f\|,\qquad
 \|Pe\|=o(1)\|e\|,\qquad
 \|y\|\geq(1-o(1))\|f\|.$$ In particular the exterior map is injective on the restricted subspace.

The exact block equations at $\lambda_0$ give $$\begin{split}
 x&=X(\lambda_0)y-(\lambda_0-A)^{-1}Pe,\\
 (S(\lambda_0)-\lambda_0)y
                 &=Re+C(\lambda_0-A)^{-1}Pe .
 \end{split}$$ Since the resolvent of $A$ is uniformly bounded and $\delta_N=O_L(N^{-1})$, these imply $$\|X(\lambda_0)y\|=o(1)\|y\|,\qquad
 \|(S(\lambda_0)-\lambda_0)y\|
                \leq(\delta_N+o(N^{-1}))\|y\|.$$ The fixed derivative bound for $X$ and $|t_0|=O_L(N^{-1})$ likewise give $\|X(1)y\|=o(1)\|y\|$. The exact scattering derivative and uniform second derivative bound yield $$(S(\lambda_0)-S_0)y
    =-it_0S_0X(1)^*X(1)y+O(t_0^2)\|y\|
    =o(N^{-1})\|y\|.$$ Therefore $$\|(S_0-\lambda_0)y\|
                   \leq(\delta_N+o(N^{-1}))\|y\|$$ on an exterior subspace whose dimension is at least $n_{Q_0}(J_N)-2k'_N$, uniformly over the indicated intervals.

Choose $\eta_N\to0$ dominating the uniform scaled residual error, so that outside the enlarged interval $[(u-\eta_N)/N,(v+\eta_N)/N]$ the chord distance from $\lambda_0$ is strictly greater than the preceding residual bound. This is possible uniformly in $u,v$: near its endpoints the derivative of $2\sin(s/2)$ with respect to angular separation $s$ is bounded below, and distant circular phases have larger chord distance. It includes the case $u=v$. If the approximate exterior subspace had dimension greater than the rank of the spectral projection of $S_0$ on the enlarged interval, a nonzero vector perpendicular to that spectral range would violate the residual bound by the singular spectral theorem for the unitary $S_0$. This proves the first inequality of [\[eq:native-kick-diagonal-static-count-squeeze\]](#eq:native-kick-diagonal-static-count-squeeze){reference-type="eqref" reference="eq:native-kick-diagonal-static-count-squeeze"}.

#### Reverse squeeze.

Let $\mathcal Y$ be the spectral subspace of $S_0$ on $J_N$. For $y\in\mathcal Y$ put $f=\binom{X(1)y}{y}$. The exact scattering equation gives $$(Q_0-I)f=\binom{0}{(S_0-I)y},
       \qquad
       \|(Q_0-I)f\|\leq C_LN^{-1}\|f\| .$$ To control its diagonal component, fix $R_0>0$ and split the $Q_0$-spectrum by chord radius $R_0/N$ about $1$. Denote that projection by $\Pi$. By the spectral theorem the far tail satisfies $\|(I-\Pi)f\|\leq C_L R_0^{-1}\|f\|$. Consequently $$\|H_N f\|\leq
           \|H_N\Pi\|\|f\|+C_L R_0^{-1}\|f\| .$$ For each fixed $R_0$ the first coefficient tends to zero by microscopic spectral diffusion. Taking $N\to\infty$ first and then $R_0\to\infty$ proves $\|H_N f\|=o(1)\|f\|$, uniformly over all such $y$ and all intervals with endpoints bounded by $L$. Because $X(1)$ is uniformly bounded, the same is $o(1)\|y\|$.

Impose $E_N X(1)y=0$, costing at most $k'_N$ dimensions inside $\mathcal Y$. Then $x=X(1)y=H_N f$ has norm $o(1)\|y\|$ and $\|f\|\geq\|y\|$. At the interval midpoint the exact residual is $$(Q_0-\lambda_0)f
         =\binom{(1-\lambda_0)x}{(S_0-\lambda_0)y},
       \qquad
       \|(Q_0-\lambda_0)f\|
             \leq(\delta_N+o(N^{-1}))\|f\|.$$ The lift $y\mapsto f$ is injective. The same unitary spectral theorem dimension argument, with $\eta_N$ enlarged if necessary to dominate both uniform errors, gives the second count squeeze. Take $k_N=2k'_N$. At $\lambda=1$ the exact scattering equation also identifies the stationary multiplicities of $Q_0$ and $S_0$ before the scalar is restored.

#### Scope of the static count criterion.

If either unitary has $O(N)$ counts on every fixed bounded microscopic interval, the two squeezes imply the same cap for the other (using a slightly larger fixed interval). Under that cap the normalized rescaled local counting measures are uniformly locally finite. Any jointly convergent vague subsequences have identical limits: apply the squeeze at common continuity endpoints, using $\eta_N\to0$ and $k_N/N\to0$, and then determine the measures from such intervals. Consequently normalized differences of compact continuous microscopic test integrals tend to zero *conditionally on* that $O(N)$ cap. Without it the shrinking endpoint slack may contain too many eigenangles, and no unconditional normalized test agreement is inferred. In particular this removes the delay weighting from a static exterior count criterion only for the special kick-diagonal split, not for the broad Green angular pencil. It supplies neither the actual static exterior count, the full microscopic Floquet law nor the canonical unmarked $V_N$ limit.

#### Exact phase family of the static exterior. {#sec:native-static-kick-diagonal-phase-family}

There is a useful exact model-specific simplification of the static exterior matrix in this split. Fix the exact kick-energy eigenbasis and let $K_\omega=\operatorname{diag}(\omega_i)$ with $|\omega_i|=1$. On the off-diagonal matrix space let $$\Omega_\omega(E_{ij})
                =\omega_i\overline{\omega_j}E_{ij},
                      \qquad i\ne j .$$ Conjugation by $K_\omega$ acts as the identity on every diagonal matrix, including the scalar, and as the unitary $\Omega_\omega$ on the exterior $R$. Write the centered blocks of the bare adjoint $\operatorname{Ad}M_N$, in this same fixed kick-diagonal split, as $A_{\rm b},B_{\rm b},C_{\rm b},D_{\rm b}$. Then the exact blocks of $\operatorname{Ad}(K_\omega M_N)$ are $$\begin{pmatrix}
 A_{\rm b}&B_{\rm b}\\
 \Omega_\omega C_{\rm b}&\Omega_\omega D_{\rm b}
 \end{pmatrix}.$$ In particular $A_{\rm b}$ is the phase-independent centered positive transition matrix with its uniform singular gap. The static Schur scattering matrix at $\lambda=1$ therefore has the exact factorization $$S_0(\omega)=
       \Omega_\omega S_{0,{\rm b}},\qquad
 S_{0,{\rm b}}=
 D_{\rm b}+C_{\rm b}(I-A_{\rm b})^{-1}B_{\rm b}.
 \label{eq:native-static-kick-diagonal-phase-family}$$ For the literal physical kick the phase in $\Omega_\omega$ on $E_{ij}$ is $\exp(iN\tau(E_i-E_j))$. The bare scattering matrix can also be written $$S_{0,{\rm b}}=D_{\rm b}+C_{\rm b}B_{\rm b}
       +C_{\rm b}A_{\rm b}(I-A_{\rm b})^{-1}B_{\rm b}.$$ The last term is collectively compact in operator norm: $A_{\rm b}$ has the uniform finite-rank approximations of [\[eq:native-one-step-quantum-compactness\]](#eq:native-one-step-quantum-compactness){reference-type="eqref" reference="eq:native-one-step-quantum-compactness"}, $(I-A_{\rm b})^{-1}$ is uniformly bounded by the centered singular gap, and the outer block factors have norm at most one. This gives a fixed-precision finite-rank description of the higher diagonal-return resummation in the bare exterior; it is not a rank bound at $1/N$ accuracy.

The preceding static count equivalence is asserted at the literal fixed coupling, where the proved high diagonal spectral diffusion applies. Formula [\[eq:native-static-kick-diagonal-phase-family\]](#eq:native-static-kick-diagonal-phase-family){reference-type="eqref" reference="eq:native-static-kick-diagonal-phase-family"} is an exact identity for every diagonal phase profile, but it does not establish that such profiles have the same microscopic count, nor estimate the literal static spectrum. The energy-difference phase structure has not been replaced by independent random phases.

#### Signed canonical comparison at strictly subcritical rank. {#par:shrinking-static-signed-comparison}

The same exact rank factor gives a signed comparison for the canonical smooth tent-square weight, without a microscopic angular cutoff. Write $$w(t)=16(1-4|t-3/2|)_+^2,\qquad
            F_N(\theta)=\sum_{m\ge1}w(m/N)e^{im\theta}.$$ The derivative satisfies $$\|F_N'\|_{L^1(\mathbb R/2\pi\mathbb Z)}
                                             \le C N .
 \label{eq:shrinking-static-test-variation}$$ For clarity put $h(t)=t\,w(t)$, which is compactly supported and continuous, with first derivative of bounded variation. Its distributional second derivative is a finite measure, so the sum of absolute second differences of the samples $h(m/N)$ is at most $C/N$, by the triangular convolution formula for second differences and bounded overlap of the triangular kernels. Twice discrete summation by parts gives $$\left|\sum_m h(m/N)e^{im\theta}\right|
       \le \min\!\left(CN,\frac{C}{N|1-e^{i\theta}|^2}\right).$$ Its circular $L^1$ norm is bounded by a constant, splitting at distance $1/N$ from zero. Since $F_N'=iN\sum_m h(m/N)e^{im\theta}$, this proves [\[eq:shrinking-static-test-variation\]](#eq:shrinking-static-test-variation){reference-type="eqref" reference="eq:shrinking-static-test-variation"}.

On a circular cut avoiding the two finite spectra, the cumulative count discrepancy between $Q$ and $\operatorname{diag}(I_P,S_0)$ is bounded by $d$ by the same Cayley rank argument, and their full dimensions agree. Integration by parts against the smooth periodic test $F_N$ has no boundary term and gives a weighted signed trace difference bounded by $C d N$, by [\[eq:shrinking-static-test-variation\]](#eq:shrinking-static-test-variation){reference-type="eqref" reference="eq:shrinking-static-test-variation"}. Removing the added identity block contributes at most $d|F_N(0)|\le C dN$, and restoring the original scalar costs $O(N)$. Therefore, with the canonical $N^{-2}$ normalization, $$\left|V_N-\frac1{N^2}\sum_{m\ge1}
                         w(m/N)\operatorname{Tr} S_0^m\right|
                       \le C(d+1)/N .
 \label{eq:shrinking-static-signed-rank}$$ The estimate holds for the actual static exterior unitary from any of the preceding polynomial shrinking apertures. In particular $R_N=N^\alpha$ with fixed $0<\alpha<1/2$ has $d=O(N^{2\alpha})=o(N)$, so [\[eq:shrinking-static-signed-rank\]](#eq:shrinking-static-signed-rank){reference-type="eqref" reference="eq:shrinking-static-signed-rank"} gives a full signed canonical comparison with $o(1)$ additive error. The inside inverse exists uniformly in the sense already established by the weighted algebraic gap; no rate on the exterior unitary is used.

The exact stationary multiplicity of $S_0$ is $N-1$. Its stationary contribution to the right side of [\[eq:shrinking-static-signed-rank\]](#eq:shrinking-static-signed-rank){reference-type="eqref" reference="eq:shrinking-static-signed-rank"}, plus the removed scalar if restored, tends to $\int_0^\infty w(t)\,dt=8/3$. Consequently for any fixed $0<\alpha<1/2$ the canonical problem is equivalently $$\frac1{N^2}\sum_{m\ge1} w(m/N)
       \operatorname{Tr}\!\left(S_0^m(I-E_{S_0,1})\right)
                             \longrightarrow 0 ,$$ where $E_{S_0,1}$ is its exact stationary projection. This is an unweighted static exterior unitary, rather than the time-dependent exterior memory determinant or the local angular delay pencil. The comparison is exact to $o(1)$ at the level of the complete weighted statistic; the nonstationary signed static trace itself remains unevaluated.

#### Unconditional determinant transfer through the kick-diagonal exterior. {#par:kick-diagonal-unconditional-static-transfer}

Consider the literal adjoint $Q=\operatorname{Ad}U_N$ restricted to the orthogonal complement of the scalar matrix, and split this centered space into the centered kick-diagonal space $P$ and its exterior $R$. We also use $P,R$ for their orthogonal projections. Write $$Q=\begin{pmatrix}A&B\\C&D\end{pmatrix},\qquad d=\operatorname{rank}P=N-1,
 \qquad X=(I-A)^{-1}B,\qquad S_0=D+CX .$$ The actual centered one-step singular gap supplies $\|A\|\le\rho<1$, uniformly in $N$. The high-rank kick-diagonal microscopic diffusion theorem gives a projection $H_N\le P$ with $\operatorname{rank}(P-H_N)=o(N)$ and vanishing compression norm on microscopic spectral arcs of $Q$. In particular, for every fixed $L$, $$\operatorname{Tr}\bigl(P\Pi_Q(|\lambda-1|\le L/N)\bigr)=o(N).
 \label{eq:kick-diag-weighted-micro-mass}$$ Indeed the contribution of $H_N$ is at most its rank times the vanishing compression norm, and its exceptional complement has rank $o(N)$. This weighted trace statement requires no bound on the rank of the microscopic spectral projection.

We prove that for every fixed real continuous $w$ compactly supported in $(0,\infty)$ such that the distributional second derivative of $t w(t)$ is a finite measure, $$\frac{1}{N^2}\sum_{m\ge1}w(m/N)
       \left(\operatorname{Tr}Q^m-\operatorname{Tr}S_0^m\right)=o(1).
 \label{eq:kick-diag-unconditional-static-signed}$$ Moreover the positive Poisson traces satisfy, for fixed $0<a_0\le a_1<\infty$ and $L<\infty$, $$\sup_{\substack{a_0\le a\le a_1\\ |\theta|\le L/N}}
 \frac{1}{N^2}\left|
 \operatorname{Tr}K_Q(e^{-a/N}e^{i\theta})
 -\operatorname{Tr}K_{S_0}(e^{-a/N}e^{i\theta})\right|=o(1).
 \label{eq:kick-diag-unconditional-static-positive}$$ Both conclusions are unconditional on the total microscopic eigenvalue count.

To prove these assertions, norm conservation on $Q(Xy,y)=(Xy,S_0y)$ gives unitarity of $S_0$. Applying $Q^*$ to the same identity gives $A^*X+C^*S_0=X$, hence $$C(I-A)^{-1}=S_0X^* .$$ For $|z|<1$ set $H_z=(I-zA)^{-1}$, $J_z=H_z(I-A)$; both $J_z$ and $X$ are uniformly bounded. Exact Schur elimination uses $$S(z)=D+zCH_zB=S_0+(z-1)S_0X^*J_zX,$$ where $zH_z-H_1=(z-1)H_zH_1$ and $H_zB=J_zX$. Factoring the exterior Schur complement and applying Sylvester's determinant identity gives $$\begin{aligned}
 \det(I-zQ)&=\det(I-zA)\det(I-zS_0)\det T_z,\\
 T_z&=I_P+z(1-z)J_zX(I-zS_0)^{-1}S_0X^* .
 \label{eq:kick-diag-static-det-factor}
\end{aligned}$$ All determinants here are nonzero in the open disk. The exact inverse identity is $$T_z^{-1}=I_P-z(1-z)J_zX(I-zS(z))^{-1}S_0X^* .$$ The inverse in this expression is the exterior compression of $(I-zQ)^{-1}$, by the same Schur elimination. Therefore $$\|T_z\|,\ \|T_z^{-1}\|
 \le 1+C\frac{|1-z|}{1-|z|}.$$ For $z=re^{i\theta}$, $r=e^{-a/N}$, $-\pi\le\theta\le\pi$, and $a$ in a fixed compact subinterval of $(0,\infty)$, the determinant modulus, as the product of singular values, satisfies $$\left|\log|\det T_z|\right|\le C N\log(2+N|\theta|).
 \label{eq:kick-diag-static-global-log}$$

The sharper local estimate is $$\sup_{\substack{|1-z|\le C_0/N\\1-|z|\ge c_0/N}}
 \left|\log|\det T_z|\right|=o(N)
 \label{eq:kick-diag-static-local-log}$$ for all fixed $C_0,c_0>0$. First let $\Pi=\Pi_{S_0}(|\lambda-1|\le L'/N)$ and define $L_X:y\mapsto(Xy,y)$. Then $\|L_X\|\le C$, $PL_X=X$, and $$(Q-I)L_X\Pi=(0,(S_0-I)\Pi),\qquad
 \|(Q-I)L_X\Pi\|\le L'/N.$$ For each fixed $R_0>0$, let $\Pi_Q=\Pi_Q(|\lambda-1|\le R_0/N)$. The spectral theorem gives $\|(I-\Pi_Q)L_X\Pi\|\le L'/R_0$; consequently $$\|X\Pi\|_{\mathrm{HS}}
 \le \|P\Pi_Q\|_{\mathrm{HS}}\|L_X\|
       +\|P\|_{\mathrm{HS}}L'/R_0 .$$ Here $\|P\Pi_Q\|_{\mathrm{HS}}^2=\operatorname{Tr}P\Pi_Q=o(N)$ by [\[eq:kick-diag-weighted-micro-mass\]](#eq:kick-diag-weighted-micro-mass){reference-type="eqref" reference="eq:kick-diag-weighted-micro-mass"}, while $\|P\|_{\mathrm{HS}}=\sqrt d\le\sqrt N$. Dividing by $\sqrt N$, taking $N\to\infty$ first and then $R_0\to\infty$, proves $$\operatorname{Tr}(X\Pi X^*)=\|X\Pi\|_{\mathrm{HS}}^2=o(N)
 \label{eq:kick-diag-static-weighted-micro-mass}$$ for every fixed $L'$. In particular no factor depending on the unknown rank of $\Pi$ is incurred.

For $z$ in the region of [\[eq:kick-diag-static-local-log\]](#eq:kick-diag-static-local-log){reference-type="eqref" reference="eq:kick-diag-static-local-log"}, the spectral decomposition of $S_0$ gives $$\bigl\|(1-z)X(I-zS_0)^{-1}S_0X^*\bigr\|_1
 \le \sum_{\lambda\in\operatorname{spec}S_0}
       \frac{|1-z|}{|1-z\lambda|}
             \operatorname{Tr}(X\Pi_{S_0,\lambda}X^*).$$ On $|\lambda-1|\le R_1/N$ the ratio is uniformly bounded by $C_0/c_0$, and the total trace weight is $o(N)$ by [\[eq:kick-diag-static-weighted-micro-mass\]](#eq:kick-diag-static-weighted-micro-mass){reference-type="eqref" reference="eq:kick-diag-static-weighted-micro-mass"}. Outside this arc, $|1-z\lambda|\ge |1-\lambda|-|1-z|$, so the ratio is at most $C_0/(R_1-C_0)$ for $R_1>C_0$. The full trace weight is $\|X\|_{\mathrm{HS}}^2\le CN$, since the range of $X$ lies in $P$. Taking $N\to\infty$ and then $R_1\to\infty$ shows $\|T_z-I_P\|_1=o(N)$ uniformly in the indicated region. There $\|T_z^{-1}\|\le C$ also gives $\|T_z^{-1}-I_P\|_1=o(N)$.

For any matrix $E$ with $I+E$ invertible, $\log|\det(I+E)|\le\|E\|_1$. To see this, Schur triangularization gives the determinant as a product of $1+\lambda_j(E)$, and $\log(1+|\lambda_j(E)|)\le|\lambda_j(E)|$. The sum of the absolute values of the diagonal entries of the Schur form is bounded by its trace norm, by pairing against a diagonal phase matrix. Applying this inequality to $T_z-I_P$ and $T_z^{-1}-I_P$ proves [\[eq:kick-diag-static-local-log\]](#eq:kick-diag-static-local-log){reference-type="eqref" reference="eq:kick-diag-static-local-log"}.

For the signed comparison fix $a>0$, put $r=e^{-a/N}$, and set $$\Delta_m=\operatorname{Tr}Q^m-\operatorname{Tr}S_0^m-\operatorname{Tr}A^m,
 \qquad \ell_N(\theta)=\log|\det T_{re^{i\theta}}|.$$ The determinant power series in the open disk gives $$\ell_N(\theta)=-\operatorname{Re}
           \sum_{m\ge1}\frac{r^m e^{im\theta}\Delta_m}{m}.$$ This real logarithm requires no branch or winding estimate. Even for complex $\Delta_m$, its positive Fourier coefficient of order $m$ is $-r^m\Delta_m/(2m)$. Put $$G_N(\theta)=\sum_{m\ge1}m\,w(m/N)r^{-m}e^{-im\theta}.$$ With normalized angular Haar measure, $\int\ell_NG_N=-\frac12\sum_m w(m/N)\Delta_m$. The function $h(t)=t w(t)e^{at}$ is compactly supported with finite second derivative measure. The sum of absolute second differences of $h(m/N)$ is at most $C/N$, by the triangular convolution formula and bounded overlap of its kernels. Two discrete summations by parts, and the trivial sum bound, give $$|G_N(\theta)|\le C\min\{N^2,|1-e^{i\theta}|^{-2}\}
                 \le \frac{C' N^2}{1+N^2\theta^2},
 \qquad -\pi\le\theta\le\pi .$$ Thus $\|G_N\|_{L^1}=O(N)$. For fixed $L$, on $|\theta|\le L/N$, [\[eq:kick-diag-static-local-log\]](#eq:kick-diag-static-local-log){reference-type="eqref" reference="eq:kick-diag-static-local-log"} bounds $N^{-2}\int|\ell_NG_N|$ by $o(1)$. Off this arc, [\[eq:kick-diag-static-global-log\]](#eq:kick-diag-static-global-log){reference-type="eqref" reference="eq:kick-diag-static-global-log"} bounds the normalized integral by $$C\int_{|u|>L}\frac{\log(2+|u|)}{1+u^2}\,du,$$ which tends to zero as $L\to\infty$. It follows that $N^{-2}\sum_m w(m/N)\Delta_m=o(1)$. The remaining term $\operatorname{Tr}A^m$ is at most $d\rho^m$ in absolute value, negligible on the fixed compact support away from zero. This proves [\[eq:kick-diag-unconditional-static-signed\]](#eq:kick-diag-unconditional-static-signed){reference-type="eqref" reference="eq:kick-diag-unconditional-static-signed"}.

For the positive comparison, $\ell(z)=\log|\det T_z|$ is harmonic on the open disk, since its determinant is holomorphic and nonzero there. A disk of radius $a_0/(4N)$ about $z_0=e^{-a/N}e^{i\theta}$, $a_0\le a\le a_1$, $|\theta|\le L/N$, lies inside a uniform region of [\[eq:kick-diag-static-local-log\]](#eq:kick-diag-static-local-log){reference-type="eqref" reference="eq:kick-diag-static-local-log"} for all large $N$. The interior harmonic gradient estimate (equivalently the derivative of the Poisson mean formula on that disk) yields $\|\nabla\ell(z_0)\|=o(N^2)$ uniformly. For a unitary $V$, $$\operatorname{Tr}K_V(re^{i\theta})
 =\dim V-2r\partial_r\log|\det(I-re^{i\theta}V)|.$$ The radial derivative of $\log|\det(I-zA)|$ is uniformly $O(d)=O(N)$, by $\|A\|\le\rho$. Applying these identities to [\[eq:kick-diag-static-det-factor\]](#eq:kick-diag-static-det-factor){reference-type="eqref" reference="eq:kick-diag-static-det-factor"}, the dimension difference is $d$; the determinant logarithm contributes $o(N^2)$. This proves [\[eq:kick-diag-unconditional-static-positive\]](#eq:kick-diag-unconditional-static-positive){reference-type="eqref" reference="eq:kick-diag-unconditional-static-positive"}.

The exact stationary graph correspondence identifies $\ker(Q-I)$ and $\ker(S_0-I)$, both of dimension $N-1$ for the literal simple Floquet spectrum. The original scalar contributes $O(1/N)$ to the signed comparison and $O(N)$ to the unnormalized microscopic Poisson trace. In particular, for the canonical squared tent weight, the normalized stationary contribution tends to $\int_0^\infty w(t)\,dt=8/3$. The complete canonical limit is therefore equivalent to the vanishing of the normalized weighted nonstationary trace of this unweighted static exterior unitary, without any assumed local count cap. The same transfer preserves the complete positive Abel trace to $o(N^2)$, even after identical stationary subtraction. Neither conclusion evaluates the actual nonstationary exterior trace.
