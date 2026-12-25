# Actual exterior marking, stationary absorption and microscopic weak-mark localization

**Registry:** BGS-TRACE-1323.

### Exterior occupation and exact absorption of the stationary modes

Use the literal zero-twist degree-one adjoint $Q=\operatorname{Ad}U_N$, reducing the scalar and acting on the traceless matrix Hilbert space $\mathcal H'$. Write $P=P_G^{(1)}-P_{\rm sc}$, $R=I-P_G^{(1)}$ for its inner and outer ordinary hard-aperture projections, respectively. In the actual complex marking $$T(w)=(R+wP)Q|_{\mathcal H'},\qquad
 \operatorname{Tr}T(w)^m=\sum_{j=0}^m b_{m,j}w^j,$$ the coefficient $b_{m,j}$ is the complete signed contribution of the cyclic histories with precisely $j$ inner dates.

**Exterior-rank theorem.** There is a fixed $\delta>0$ such that for any fixed $0<a<b<1$, uniformly on $|w|\le1-N^{-a}$, the number of algebraic eigenvalues of $T(w)$ of modulus at least $1-N^{-b}$ is $O(N^{2-\delta})$. For any fixed $\beta>0$ with $2\beta+a<1$ and $m\asymp N$, the number of singular values of $T(w)^m$ at least $N^{-\beta}$ has the same bound. Consequently its nuclear norm is $O(N^{2-\delta})$, and it admits an operator-norm approximation of arbitrary inverse-power accuracy by a matrix of rank $O(N^{2-\delta})$. There is a sufficiently small $c>0$ such that the complete exterior-heavy signed union satisfies $$\left|\sum_{0\le j\le cN^a\log N} b_{m,j}\right|
                        \le C N^{2-\delta/2},\qquad m\asymp N .
 \label{eq:exterior-marked-occupation}$$ This is a polynomial saving from the full trace dimension, not a bound $o(N)$ per clock. In particular the estimate on its canonical normalized weighted sum is $O(N^{1-\delta/2})$, not a vanishing bound.

#### Actual coherent entrance and the exterior survivor count.

Choose two nonempty open product-phase-space holes $\mathcal O_1\Subset\mathcal O_2$, both contained with a fixed buffer in the strict physical interior of the broad aperture. There is a sufficiently small fixed $c_1>0$ such that for $h=\lfloor c_1\log N\rfloor$, every fixed $A>0$, and signed integers $|j|\le h$, the actual coherent product packet satisfies $$\|(I-P_G^{(1)})Q^j\psi_Z\|^2\le C_A N^{-A},
       \qquad F^{\times2,j}Z\in\mathcal O_2.
 \label{eq:exterior-marked-packet}$$ This is the complementary application of the arbitrary-moment adaptive cap estimate. Indeed choose $c_1\log\Lambda<1/4$ for a common derivative bound $\Lambda$ of both classical time directions. The product of the moving cap Lipschitz factors is at most $(\Lambda+C N^{-\nu})^{|j|}$, and arbitrarily high moments, with $\nu>0$ sufficiently small after fixing the moment order, bound leakage outside a buffered product neighborhood by any inverse power. A smooth ordinary-total multiplier which equals one outside the aperture and zero on the buffered neighborhood dominates $I-P_G^{(1)}$ in the exact commuting ordinary Weyl functional calculus. All finite inverse anti-Wick heat corrections vanish on that neighborhood, and the arbitrary inverse-power remainder together with positive tensor Husimi localization gives [\[eq:exterior-marked-packet\]](#eq:exterior-marked-packet){reference-type="eqref" reference="eq:exterior-marked-packet"}. This uses only the short uniform logarithmic corridor, not global long-time Egorov.

The area-product Gibbs coding is stationary and has the established uniform relative exponential mixing for separated past and future cylinders. A fixed finite cylinder event of positive probability $p$ has its whole image in $\mathcal O_1$: choose a sufficiently small cylinder around an interior point, using continuity, shrinking diameters and full support. Product mixing follows from the relative mixing inequality for rectangles and sums thereof. Sample this event at a fixed spacing $L$ larger than twice its cylinder radius and a sufficiently large fixed mixing gap. Its conditional probability at the next sample, given all past exclusions, is at least $p/2$. Thus the classical mass of avoiding $\mathcal O_1$ through dates $0,\ldots,h$ is at most $(1-p/2)^{\lfloor h/L\rfloor}$. Coupling coherent grid centers to their equal-area cells changes all these orbit points by at most $C\Lambda^h/N=o(1)$. The fixed buffer therefore implies that the fraction of grid centers avoiding $\mathcal O_2$ at all signed dates through $h$ is $O(N^{-\delta})$ for some fixed $\delta>0$.

Let $E$ be a traceless orthogonal projection of rank $M$. We claim that $$\sum_{|j|\le h}\|P Q^jE\|_{\rm HS}^2=o(M)
                 \quad\Longrightarrow\quad M=O(N^{2-\delta}).
 \label{eq:exterior-marked-escape-rank}$$ Here $\|\cdot\|_{\rm HS}$ is the ordinary unnormalized Hilbert--Schmidt norm. Indeed the exact frame has $N^4$ centers with individual weight $N^{-2}$, and $M=N^{-2}\sum_Z\|E\psi_Z\|^2$. At an entering center select one entrance date and split $E\psi_Z=E Q^{-j}(P_G^{(1)}+I-P_G^{(1)})Q^j\psi_Z$. After squaring, bound the first sum by extending each positive frame sum at a given date to the full frame; it is at most $2\sum_{|j|\le h}\|P Q^j E\|_{\rm HS}^2$, since the scalar is invariant and $E$ is traceless. The second sum is $O_A(N^{2-A})$ by [\[eq:exterior-marked-packet\]](#eq:exterior-marked-packet){reference-type="eqref" reference="eq:exterior-marked-packet"}. Remaining centers contribute at most $C N^{2-\delta}$ by the survivor fraction and the unit packet norm. Taking $A>\delta$ proves the claim.

#### True complex-mark loss and rank estimates.

For every traceless $x$, unitarity and the orthogonal split give $$\begin{aligned}
 \ell_w(x)&=\|x\|^2-\|T(w)x\|^2
                         =(1-|w|^2)\|PQx\|^2,\notag\\
 \|Qx-T(w)x\|^2&\le\frac{4\ell_w(x)}{1-|w|^2},
 &\|P T(w)x\|^2&\le\frac{\ell_w(x)}{1-|w|^2}.
 \label{eq:exterior-marked-loss}
\end{aligned}$$ These estimates apply to arbitrary phases of $w$. On the full algebraic spectral subspace of modulus at least $1-N^{-b}$, of dimension $M$ with range projection $E$, the invariant orthonormal Schur basis shows that the summed one-step loss is at most $2MN^{-b}$. The true one-step leakage under $Q$ from $E$ is at most $8MN^{-b}/(1-|w|^2)$ in squared Hilbert--Schmidt norm by [\[eq:exterior-marked-loss\]](#eq:exterior-marked-loss){reference-type="eqref" reference="eq:exterior-marked-loss"}. The backwards leakage has the same norm, by equality of the compressed Hilbert--Schmidt norms of $Q$ and $Q^*$. Also $T_E=T(w)|_{\operatorname{ran}E}$ is a contraction, with positive $I_E-T_ET_E^*$ of trace at most $2MN^{-b}$. Thus $$\|PE\|_{\rm HS}^2\le\|P T(w)E\|_{\rm HS}^2+2MN^{-b}
                   \le C MN^{-b}/(1-|w|^2).$$ Successive true unitary telescopes yield $$\sum_{|j|\le h}\|P Q^jE\|_{\rm HS}^2
                    \le C M h^3 N^{-b}/(1-|w|^2)=o(M),$$ because $b>a$. Apply [\[eq:exterior-marked-escape-rank\]](#eq:exterior-marked-escape-rank){reference-type="eqref" reference="eq:exterior-marked-escape-rank"}.

For singular values, let $J$ be an isometry onto the complete right singular subspace of $T(w)^m$ of singular values at least $s=N^{-\beta}$, and let $M$ be its rank. Then $F_t=T(w)^tJ$, $G_t=F_t^*F_t$ obey $s^2I\le G_t\le I$, and $G_t$ decreases in Loewner order with total trace loss at most $M$. Partition the middle-half dates into disjoint blocks of length $2h+2$; some block has total trace loss at most $CMh/m$. At its central date $t_0$, right-precondition every column by $G_{t_0}^{-1/2}$, so that $X=F_{t_0}G_{t_0}^{-1/2}$ is an exact isometry. The trace loss and residual energies amplify by at most $s^{-2}$. Use the signed true $Q$ telescope to compare $Q^jX$ and $F_{t_0+j}G_{t_0}^{-1/2}$; its squared error is at most $|j|$ times the intervening residual energy. The second bound on $P T(w)x$ in [\[eq:exterior-marked-loss\]](#eq:exterior-marked-loss){reference-type="eqref" reference="eq:exterior-marked-loss"} controls the latter vector's projected mass using the preceding date loss. All these dates belong to the selected block. Summing gives $$\sum_{|j|\le h}\|P Q^jX\|_{\rm HS}^2
       \le \frac{CMh^3}{s^2m(1-|w|^2)}=o(M)$$ when $2\beta+a<1$. Equation [\[eq:exterior-marked-escape-rank\]](#eq:exterior-marked-escape-rank){reference-type="eqref" reference="eq:exterior-marked-escape-rank"} for $E=XX^*$ proves the singular count. Split a Heisenberg clock into $q$ comparable blocks for any fixed $q$. The singular-product inequality $\sigma_{u+v-1}(AB)\le\sigma_u(A)\sigma_v(B)$ gives at most $O(q N^{2-\delta})$ singular values above $N^{-q\beta}$. With $q$ sufficiently large, the remainder is arbitrarily inverse-power small even in trace norm, proving the claimed nuclear and operator approximations.

#### The signed sum.

On the circle $r=1-N^{-a}$, the preceding trace norm (or algebraic count with $b<1$) gives $\sup_{|w|=r}|\operatorname{Tr}T(w)^m|\le CN^{2-\delta}$. For $K=\lfloor cN^a\log N\rfloor$, exact Cauchy extraction is $$\sum_{j=0}^{K}b_{m,j}
 =\frac1{2\pi}\int_0^{2\pi}
    \operatorname{Tr}T(re^{i\theta})^m
                  \sum_{j=0}^{K}r^{-j}e^{-ij\theta}\,d\theta .$$ The kernel has $L^1$ norm $\le C r^{-K}\log(K+2)$ by Abel summation: the sum of absolute successive weight increments and the last weight is at most $2r^{-K}$, and ordinary Dirichlet sums of length at most $K+1$ have $L^1$ norm $O(\log(K+2))$ by their elementary $\min(K+1,C/|\theta|)$ bound on the principal circle. Use $r^{-K}\le N^{2c}$ and $0<c<\delta/8$ to obtain [\[eq:exterior-marked-occupation\]](#eq:exterior-marked-occupation){reference-type="eqref" reference="eq:exterior-marked-occupation"}.

**Exact peripheral theorem.** For every $|w|<1$, the only possible unit-circle eigenvalue of $T(w)$ is one. Its semisimple multiplicity is $$M_{\rm per}(N)=\dim\bigl(\ker P_G^{(1)}\cap\ker(Q-I)\bigr)
                  =O\left(\frac{N\log\log N}{\log N}\right).
 \label{eq:exterior-marked-peripheral}$$ The contribution of these exact peripheral eigenvalues to the normalized canonical sum is therefore $O(\log\log N/\log N)$. At $w=1$, by contrast, the traceless stationary multiplicity is exactly $N-1$. All but $O(N\log\log N/\log N)$ of its first-order inward radial velocities under real marking below one are bounded below by a fixed positive constant. This last perturbation assertion is at fixed $N$, without a uniform-in-$N$ neighborhood.

Indeed the unit eigenvector identity $T(w)x=\lambda x$, $|\lambda|=1$, makes [\[eq:exterior-marked-loss\]](#eq:exterior-marked-loss){reference-type="eqref" reference="eq:exterior-marked-loss"} vanish. Hence $PQx=0$, $Qx=\lambda x$ and $P_G^{(1)}x=0$, with converse immediate. Each nonstationary Floquet gap phase is simple by the exact balanced charge distinction, and every such eigenline has nonzero projection onto the same fixed algebraic noncommuting ordinary Weyl detector by native two-transitive monodromy. This detector lies in the broad aperture for sufficiently large $N$. Thus no nonstationary eigenline can lie in its kernel. Unit-circle eigenvalues of a contraction are semisimple, since a nontrivial Jordan block would give unbounded powers.

Let $\Pi$ project onto the full stationary matrix subspace, diagonal in the actual simple Floquet eigenbasis. Choose fixed nonzero smooth $0\le c(u)\le1$ supported inside the physical aperture and set $c_0=\int c>0$. Exact commuting Weyl calculus gives $0\le C_N=c(\hat u)\le P_G^{(1)}$. In the orthonormal diagonal matrix basis the stationary compression is, exactly, $$K_N=\Pi C_N\Pi=c_0 I_N+\sum_{v\in\mathbb Z^2\setminus\{0\}}
       \widehat c(v)L_{v,N},\qquad
 (L_{v,N})_{ij}=|\langle i,W_v^{\rm ord} j\rangle|^2.
 \label{eq:exterior-marked-stationary}$$ The ordinary axes may be fixed-reflected in the physical total convention. Every $L_{v,N}$ is doubly stochastic and has operator norm at most one. The full Fourier series is absolutely convergent, including ordinary Weyl aliases.

For $0<|v|\le N^{a_*}$ in the established spectral-row corridor, ordinary Weyl harmonics are centered, of operator norm one, and have derivative scale $1+|v|$. The high-moment spectral-row estimate applied to singleton gap arcs gives $$\frac1N\|L_{v,N}\|_{\rm HS}^2
 \le\frac1N\sum_i\max_j|\langle i,W_v^{\rm ord}j\rangle|^2
 \le C\frac{(1+\log(1+|v|))\log\log N}{\log N}
            +Ce^{-c'\log N/\log\log N}.$$ The first inequality is the unit row squared-sum bound. The smooth Fourier coefficients of $c$ are summable with the weight $(1+\log(1+|v|))^{1/2}$; beyond $N^{a_*}$ their tail decays at every inverse power and $\|L_{v,N}\|_{\rm HS}\le\sqrt N$. Triangle in Hilbert--Schmidt norm in [\[eq:exterior-marked-stationary\]](#eq:exterior-marked-stationary){reference-type="eqref" reference="eq:exterior-marked-stationary"} therefore yields $$\|K_N-c_0 I_N\|_{\rm HS}^2
                         \le C N\log\log N/\log N.
 \label{eq:exterior-marked-stationary-hs}$$ Every kernel vector of $P_G^{(1)}|_{\operatorname{ran}\Pi}$ is a kernel vector of positive $K_N$; spectral counting proves [\[eq:exterior-marked-peripheral\]](#eq:exterior-marked-peripheral){reference-type="eqref" reference="eq:exterior-marked-peripheral"}. It also proves that all but the same order of eigenvalues of $K_N$ are at least $c_0/2$.

For the radial statement use the analytic family $T(1-\varepsilon)=Q-\varepsilon P Q$. At each fixed $N$, a sufficiently small contour about one encloses precisely its isolated semisimple traceless stationary eigenvalue. The analytic spectral projection identifies the perturbed range with the original stationary range via the nearby projection restriction. The reduced matrix is $I-\varepsilon\Pi'P\Pi'+O_N(\varepsilon^2)$, $\Pi'=\Pi-P_{\rm sc}$: derivatives of the moving basis cancel because $Q$ is identity on that range and reduces its complement. The eigenvalues of the reduced $(I-T)/\varepsilon$ thus converge as a multiset to those of the Hermitian compression $\Pi'P\Pi'$. On this range the latter dominates the compression of $C_N$, so [\[eq:exterior-marked-stationary-hs\]](#eq:exterior-marked-stationary-hs){reference-type="eqref" reference="eq:exterior-marked-stationary-hs"} and minmax lower-bound all but the stated number by $c_0/2$. A branch with slope $\mu$ satisfies $|\lambda(1-\varepsilon)|=1-\varepsilon\mu+o_N(\varepsilon)$ for positive real $\varepsilon\downarrow0$. The fixed-size isolation used here supplies no uniform scale for close nonstationary phases.

These statements concern the polynomial exterior-rank reduction and the exact peripheral sector. Control of the near-unit nonperipheral exterior resonances and the remaining signed occupations at the original canonical scale is still required.

### Microscopic localization under weak exterior marking and the static absorption form

Consider again the literal zero-twist one-copy marked contraction $$T(w)=(R+wP)Q|_{\mathcal H'},\qquad
              w=1-s,\quad 0<s<\tfrac12 ,$$ with real $w$. Let $E$ be its full generalized invariant subspace for any selected eigenvalues satisfying $|z_i|\ge1-\epsilon$, $0<\epsilon\le s$, and let $M=\dim E$. Write $x_i$ for an orthonormal Schur basis of $E$, $\zeta_i=z_i/|z_i|$.

**Weak-mark localization theorem.** The exact true-unitary residual and inside mass obey $$\sum_i\|(Q-\zeta_i)x_i\|^2\le C s\epsilon M,
              \qquad \|PE\|_{\rm HS}^2\le C(\epsilon/s)M .
 \label{eq:weak-mark-schur-residual}$$ Here and below a subspace may also denote its orthogonal range projection, and Hilbert--Schmidt norms are ordinary. Suppose additionally all selected phases satisfy $|\arg z_i|\le\omega$. For $0<\xi<1/10$, put $$D_N^{\rm nz}(\xi)=\#\{(i,j):i\ne j,                      |\theta_i-\theta_j|_{\mathbb T}\le\xi\},$$ the actual directed nonstationary Floquet gap count. Then $$M\le D_N^{\rm nz}(\xi)+ C\frac{N\log\log N}{\log N}
   +CM\left(\frac{\epsilon}{s}
              +\frac{s\epsilon+\omega^2}{\xi^2}\right).
 \label{eq:weak-mark-microscopic-count}$$ In particular if $s\asymp N^{-1}$, $\epsilon=o(N^{-1})$, $\omega=o(N^{-1})$, choose $\xi=\delta_N/N$ with $\delta_N\to0$ and $\delta_N\gg\sqrt{N\epsilon}+N\omega$. This yields $$M\le(1+o(1))\left(D_N^{\rm nz}(\delta_N/N)
                    +C N\log\log N/\log N\right).
 \label{eq:weak-mark-shrinking-window}$$ It is actual microscopic localization of the nearly undamped exterior resonances, without the usual much larger square-root radial broadening. The remaining nonstationary gap count is not evaluated. If that count is $o(N)$, the sector in [\[eq:weak-mark-shrinking-window\]](#eq:weak-mark-shrinking-window){reference-type="eqref" reference="eq:weak-mark-shrinking-window"} has $o(N)$ algebraic multiplicity and its normalized canonical weighted trace contribution is $o(1)$, since all the contraction's eigenvalues have modulus at most one.

#### A triangular inverse-adjoint bound.

The exact real mark has $$\begin{aligned}
 \ell_w(x)&=\|x\|^2-\|T(w)x\|^2=(1-w^2)\|PQx\|^2,\\
 \|(Q-T(w))x\|^2&=\frac{s}{2-s}\ell_w(x).
\end{aligned}$$ In contrast with a full complex marking circle, the second coefficient is $O(s)$. Moreover the minimum singular value of $T(w)$, and hence of its invariant invertible restriction $T_E$, is at least $w$. In the Schur basis let $T_E=\Lambda+\mathcal N$, with $\Lambda=\operatorname{diag}(z_i)$ and $\mathcal N$ strictly upper triangular. The positive defect $H_E=I_E-T_E T_E^*$ has $0\le H_E\le(1-w^2)I_E$ and $\operatorname{Tr}H_E=M-\|T_E\|_{\rm HS}^2\le2M\epsilon$. By the exact identity $$T_E^{-1}-T_E^*=T_E^{-1}H_E ,$$ its left side has strict lower triangle precisely $-\mathcal N^*$. Therefore $$\|\mathcal N\|_{\rm HS}^2
     \le w^{-2}\operatorname{Tr}H_E^2
     \le w^{-2}(1-w^2)\operatorname{Tr}H_E
     \le C s\epsilon M.$$ The actual squared residual $Qx_i-T(w)x_i$ summed over the columns is also at most $C s\epsilon M$ by the real loss identity. Finally $\sum_i|z_i-\zeta_i|^2\le M\epsilon^2\le Ms\epsilon$. Triangle in the column Hilbert--Schmidt space yields the first estimate of [\[eq:weak-mark-schur-residual\]](#eq:weak-mark-schur-residual){reference-type="eqref" reference="eq:weak-mark-schur-residual"}. Since $P T(w)E=w PQE$, right multiplication by $T_E^{-1}$ on $E$ also gives $$\|PE\|_{\rm HS}^2\le w^{-2}\|P T(w)E\|_{\rm HS}^2
                            \le 2M\epsilon/(1-w^2).$$ This establishes the second estimate without eigenvector condition numbers or an assumption of normality.

#### Actual stationary exclusion in a microscopic window.

Let $\Pi_\xi$ be the true unitary spectral projection of $Q|_{\mathcal H'}$ onto $|\arg z|\le\xi$. The spectral theorem, comparability of chord and circular phase distances, and [\[eq:weak-mark-schur-residual\]](#eq:weak-mark-schur-residual){reference-type="eqref" reference="eq:weak-mark-schur-residual"} give $$\operatorname{Tr}(E(I-\Pi_\xi))
   \le C\xi^{-2}\sum_i\|(Q-I)x_i\|^2
   \le CM(s\epsilon+\omega^2)/\xi^2.$$ The traceless stationary dimension is $N-1$, and its nonstationary complement in $\operatorname{ran}\Pi_\xi$ has dimension $D_N^{\rm nz}(\xi)$.

Use the fixed positive smooth inner ordinary-total multiplier $C_N\le P_G^{(1)}$ from the exact peripheral theorem. Its full stationary compression satisfies $\|\Pi_{\rm stat}C_N\Pi_{\rm stat}-c_0 I_N\|_{\rm HS}^2
 \le CN\log\log N/\log N$, with $c_0>0$. Consequently there is a stationary traceless subspace of dimension at least $N-1-CN\log\log N/\log N$ on which its quadratic form is at least $c_0/2$. By minmax, compressing to the entire near-gap space $K_\xi=\Pi_\xi C_N\Pi_\xi$, the spectral projection $P_{\rm lo}$ for eigenvalues below $c_0/4$ has rank at most $D_N^{\rm nz}(\xi)+CN\log\log N/\log N$. Its complementary projection within $\Pi_\xi$ is $P_{\rm hi}$. Positivity gives $$\begin{aligned}
 \operatorname{Tr}(E P_{\rm hi})&\le(4/c_0)\operatorname{Tr}(E K_\xi),\\
 \operatorname{Tr}(E K_\xi)
   &=\| C_N^{1/2}\Pi_\xi E\|_{\rm HS}^2\\
   &\le2\|PE\|_{\rm HS}^2+2\|(I-\Pi_\xi)E\|_{\rm HS}^2 .
\end{aligned}$$ We used the scalar orthogonality of $E$ and $C_N\le P_G^{(1)}$. Add the exact trace decomposition of $M$ across $P_{\rm lo},P_{\rm hi},I-\Pi_\xi$. The two preceding bounds give [\[eq:weak-mark-microscopic-count\]](#eq:weak-mark-microscopic-count){reference-type="eqref" reference="eq:weak-mark-microscopic-count"}, and the stated choices give [\[eq:weak-mark-shrinking-window\]](#eq:weak-mark-shrinking-window){reference-type="eqref" reference="eq:weak-mark-shrinking-window"}. No spectral occupancy assumption is used.

**Dissipative static microscopic pencil.** In the actual unmarked split $Q|_{\mathcal H'}=(A,B;C,D)$, retain the established broad scattering notation $$X(z)=(z-A)^{-1}B,\quad S(z)=D+CX(z),\quad
 V(t)=e^{-it}S(e^{it}),\quad S_0=S(1),\quad Y(t)=S_0^*V(t).$$ Let $G_0=I+X(1)^*X(1)$, let $P_+$ remove the $-1$ eigenspace of $S_0$, and let $$H_0=i(I-S_0)(I+S_0)^{-1}
 \quad\text{on }\operatorname{ran}P_+,
 \qquad G_+=P_+G_0P_+\ge I,\qquad
 H_{\rm eff}=2G_+^{-1/2}H_0G_+^{-1/2}$$ be the exact unmarked static operators. Write $T_N$ for the certified true hard contraction time (the dyadic estimate permits $T_N=O(\log N)$). Use the equivalent real attenuation $w=e^{-s}$, $0\le s\le L/N$, and complex microscopic angle $|t|\le L/N$, $z=e^{it}$, with $L$ fixed.

The actual marked matrix is $(wA,wB;C,D)$. Since the inside resolvent is invertible here, its exact Schur eigenvalue equation for an exterior vector $y$ is $$S(z/w)y=zy .$$ As $z/w=e^{i(t-is)}$, this is $V(t-is)y=w y$. Introduce $y'=Y(t-is)y$, an invertible near-identity change of exterior coordinates, giving $S_0 y'=U_w(t)y'$, where $U_w(t)=e^{-s}Y(t-is)^{-1}$. This change is essential: the two exterior matrices do not need to commute. The Cayley denominator of $U_w(t)$ is invertible, so the same exact algebra as in the unmarked pencil gives the kernel equation $$F(t,s)v=0,\qquad
 F(t,s)=2G_+^{-1/2}
   \left(H_0-P_+i(I-U_w(t))(I+U_w(t))^{-1}P_+\right)
                            G_+^{-1/2}.
 \label{eq:weak-mark-cayley-exact}$$ Indeed at a root $v_0=(I+U_w)y'\in P_+$; conversely the compressed Cayley relation reconstructs $y'$ using the invertible denominator and implies $(I+S_0)y'=v_0$ also on the minus-one subspace, where both sides are zero. Rescale by $v=G_+^{1/2}v_0$. These are exact kernel isomorphisms, also for complex $t$. No equality of nonnormal algebraic and geometric multiplicities follows.

#### Complex derivative estimate and the damping sign.

The exact row-energy identity $\sum_{n\ge0}A^nBB^*(A^*)^n=I$ and $\|A^{kT_N}\|\le2^{-k}$ extend the previously proved resolvent derivative bounds to $|\operatorname{Im}t|\le2L/N$. In the $k$-th $T_N$-block the extra coefficient factor is at most $e^{(k+1)T_N|\operatorname{Im}t|}$; summing against $2^{-k}$ gives $\|\partial_t^q X(e^{it})\|\le C_qT_N^{q+1/2}$ there. The holomorphic reflection $X^\sharp(t)=X(e^{i\bar t})^*$, defined by the adjoint series, continues the exact boundary identity to $$V'(t)=-iV(t)\bigl(I+X^\sharp(t)X(e^{it})\bigr).$$ Its generator's $q$-th derivative is $O(T_N^{q+1})$. Integrating the equation along a short complex line segment from zero gives $\|V(t)\|\le e^{CT_N|t|}$, and differentiation yields $Y^{(q)}(t)=O_{\rm op}(T_N^q)$ for $q\ge1$. In particular $$\begin{aligned}
 Y(t-is)&=I-i(t-is)G_0+O_{\rm op}(T_N^2(|t|+s)^2),\\
 U_w(t)&=I+itG_0+s(G_0-I)+O_{\rm op}(T_N^2(|t|+s)^2).
\end{aligned}$$ Inserting the Cayley transform of the second expansion in [\[eq:weak-mark-cayley-exact\]](#eq:weak-mark-cayley-exact){reference-type="eqref" reference="eq:weak-mark-cayley-exact"}, we obtain $$\boxed{\;
 F(t,s)=H_{\rm eff}-tI+i s K_{\rm abs}
                 +O_{\rm op}(T_N^2(|t|+s)^2),\qquad
 K_{\rm abs}=I-G_+^{-1},\quad 0\le K_{\rm abs}\le I .\;}
 \label{eq:weak-mark-static-absorption}$$ The same estimates give the quadratic two-variable Taylor pencil with cubic remainder $O_{\rm op}(T_N^3(|t|+s)^3)$. Unlike the self-adjoint unmarked real-angle equation, there is no nonnormal labelled-root squeeze.

If $t$ is an actual marked root and $v$ a unit exact null vector, its Rayleigh identity gives $$\big|\operatorname{Im}t-s\langle v,K_{\rm abs}v\rangle\big|
   +\big|\operatorname{Re}t-\langle v,H_{\rm eff}v\rangle\big|
                             \le C_L T_N^2/N^2 .$$ Here $\operatorname{Im}t=-\log|z|\ge0$ for a contraction. Since $K_{\rm abs}^2\le K_{\rm abs}$, at $s\asymp N^{-1}$ with radial deficit $\operatorname{Im}t=o(N^{-1})$, absorption expectation tends to zero and $\|(H_{\rm eff}-\operatorname{Re}t)v\|=o(N^{-1})$ follows from [\[eq:weak-mark-static-absorption\]](#eq:weak-mark-static-absorption){reference-type="eqref" reference="eq:weak-mark-static-absorption"}. Thus even individual nearly undamped roots are microscopic near-vectors of the genuine static Hermitian operator with vanishing absorption. Algebraic counting instead uses the independent quantitative estimate [\[eq:weak-mark-microscopic-count\]](#eq:weak-mark-microscopic-count){reference-type="eqref" reference="eq:weak-mark-microscopic-count"}.

Finally this positive form has an exact stationary meaning. For a stationary traceless $Q$-vector $(x,y)$, $x=X(1)y$, $S_0y=y$ and $y\in P_+$. The map to $v=G_+^{1/2}y\in\ker H_{\rm eff}$ identifies the entire stationary range isometrically with the zero-angle kernel: $\|v\|^2=\|x\|^2+\|y\|^2$. Its absorption satisfies $$\langle v,K_{\rm abs}v\rangle
              =\langle y,(G_+-I)y\rangle=\|x\|^2 .$$ Hence the compression of $K_{\rm abs}$ to that kernel is unitarily equivalent to the true stationary compression of $P$, with the same sublinear exceptional count of low absorption. Neither the positive absorption form nor the sharper microscopic Schur localization evaluates the residual nonstationary density or the complete signed canonical limit.
