# Floquet-compatible whole-bundle sections, simultaneous ultra-narrow covariant windows and weak native curvature

Retain the actual map, literal coupling, true dual Bloch bundle, fixed balanced tensor representation and notation of the whole-bundle long-leaf theorem b1ea4272eff96bedb6b7e6035d00d87cf4cfafe5c2836b99eb1c2d0343f027db. In particular (1) there is the **actual** broad-box common-target mean-square defect $\epsilon$ for the unit vectors $X,Y$, $L=c_B R$, $\delta$ is its line smoothing resolution, and $Z=Z^\delta$ is the continuous section constructed there. Write $\eta$ for the right side of its (3), absorbing fixed constants. Thus $\|Z\|_{L^2}^2\ge1-C(\epsilon+\delta^2)$ and $\|Z(b)\|\le1$.

The following improves the compatibility of this same section without selecting a new input at any fibre.

**Theorem 1 (physical Floquet compatibility).** If for some $|\zeta|=1$ the original target $Y$ has native fixed-fibre defect
$$q_Y=\|\mathscr R(V_0)Y-\zeta Y\|,$$
then
$$
 \|\mathscr R(V_b)Z(b)-\zeta Z(Bb)\|_{L^2(db)}
             \le C(\sqrt\epsilon+\delta+q_Y).                       \tag{1a}
$$
The identical conclusion follows from the original source defect $q_X=\|\mathscr R(V_0)X-\zeta X\|$ alone. No common-eigenbasis approximation or simultaneous clock independence is required. If both have the same phase, one may therefore use $\min(q_X,q_Y)$. If working with rank-$d$ normalized projections or the rank-one ray projections from b1ea4272 §5, apply this conclusion in the indicated balanced adjoint representation and round to the same actual rank; the additional rounding error is $O(\sqrt\epsilon+\delta)$, with no dimension or rank factor. In the ray version a phase defect of the original ray representative gives an invariant (phase $+1$) ray-projection defect at most twice that norm error.

**Theorem 2 (simultaneous covariant spectral windows).** On the actual $L^2$ space of sections there are two strongly continuous unitary one-parameter groups $\mathcal G_s(t),\mathcal G_u(t)$ and an actual unitary Floquet section operator $\mathcal Q$ with self-adjoint generators $A_s,A_u$ defined by $\mathcal G_i(t)=e^{itA_i}$. They obey the exact dilation identities
$$
 \mathcal Q\mathcal G_s(t)\mathcal Q^{-1}=\mathcal G_s(\lambda^{-1}t),
 \qquad
 \mathcal Q\mathcal G_u(t)\mathcal Q^{-1}=\mathcal G_u(\lambda t).        \tag{2a}
$$
Put $q=\|\mathcal Q Z-\zeta Z\|$; (1a) bounds q by the original broad defect and the actual one-sided Floquet defect. For every integer $j\ge0$, let $r_j=(\lambda^j T)^{-1}$. Then
$$
 \max_{i=s,u}\|(I-1_{[-r_j,r_j]}(A_i))Z\|
   \le c_*^{-1}(\eta+2j q),\qquad
 c_*=\sqrt{2(1-\sin1)}>0.                                             \tag{2b}
$$
Without any Floquet premise, $j=0$ holds. On the near-critical polynomial family of b1ea4272, the simultaneous windows $r_0$ are already $o(N^{-1})$. If $q\to0$, taking $j=\lfloor q^{-1/2}\rfloor$ (for positive q) yields still small defect and much narrower windows; for inverse-power q these widths are superpolynomially small. If $q=0$, the exact spectral scaling forces invariance under both full real transports. For normalized nonzero $Z$ the product of the two indicated spectral projections has norm at least $1-C(\eta+2j q)/\|Z\|$ on any common invariant subbundle containing Z. This is an existence of common near-concentration, not commutation of the two projections or classification of their intersection.

**Theorem 3 (genuine weak curvature test with no transverse differentiability assumption).** Let $Z$ have distance at most $\omega$ in norm to each of its two spectral projections on $[-r,r]$ as in (2b), and $\|Z\|\le1$. For every $M\ge2$ there is an intrinsically smooth section $W$ in local fractional Weyl charts satisfying
$$
 \|W-Z\|\le C\bigl(\omega+(r+\tau)/M\bigr),\qquad
 \max_i\|A_i W\|\le C\bigl(r+M\omega+M^{-1}\log(2M)\bigr).            \tag{3a}
$$
Thus when $\omega\to0$ and $r\to0$, choose $M\asymp\omega^{-1/2}$ to obtain a genuine small covariant Dirichlet energy. The curvature in the distributional sense satisfies, for every smooth test section $\phi$,
$$
 |\langle\phi,[A_s,A_u]W\rangle|
 \le C\bigl(r+M\omega+M^{-1}\log(2M)\bigr)
           (\|A_s\phi\|+\|A_u\phi\|).                                 \tag{3b}
$$
The distribution here is the true oriented small-rectangle limit of the two native leaf transports, proved below. Neither pointwise differentiability of a transverse holonomy field nor a nonzero lower bound of this curvature on the high-rank balanced complement is assumed.

## 1. Covariance of the same conditional line section

Use all definitions of b1ea4272 §§1–2. Let $\delta'=C_B\delta$ with a fixed constant sufficiently large that the image under B of the short $\delta$-box is contained in the $\delta'$-box. If necessary use a larger fixed analogous constant for $B^{-1}$. For large N the larger resolution still satisfies the occupation hypotheses. Construct $Z^{\delta'}$ from the **same** real line intervals and original X,Y. The conditional measures of the small square are dominated pointwise by a fixed constant times the corresponding large-square measures: the kernel factor is at most $(\delta'/\delta)^2$ and both occupation denominators are uniformly bounded between $1/2$ and 2. The fibre vectors $A_i(a,b)$ of b1ea4272(6) use exactly the same short real differences on this overlap; they do not depend on the smoothing width. Applying the large-resolution integrated conditional variance estimate (10) of that result and Jensen gives
$$
 \|Z^\delta-Z^{\delta'}\|_{L^2}\le C(\sqrt\epsilon+\delta),
 \qquad
 \int db\,E_{p_i^\delta}\|A_i(a,b)-Z^\delta(b)\|^2
       \le C(\epsilon+\delta^2).                                    \tag{4}
$$
The first bound also follows by comparing each small conditional mean to $Z^{\delta'}$ and averaging the two means. No derivative of the long original transport is taken.

Use first the stable line and the forward map. Exact same-leaf covariance from TRACE1253 is
$$
 V_{z_s(a)} S_a(0)= S_{\lambda^{-1}a}(0)V_0 .
$$
For each accepted small offset $x=b-z_s(a)$, the actual one-step comparison of TRACE1253(2)–(3) implies
$$
 \|\mathscr R(V_b T_x)-\mathscr R(T_{Bx}V_{z_s(a)})\|\le C|x|.
$$
The target of both sides is the actual fibre at Bb; all products use unwrapped fractional shifts and their balanced scalar cancellation. Consequently
$$
 \|\mathscr R(V_b)A_s(a,b)-\zeta A_s(\lambda^{-1}a,Bb)\|
     \le C\delta+q_Y .                                              \tag{5}
$$
Here the second vector is well-defined using the larger short-offset support. The change of variable $a'=\lambda^{-1}a$ puts the original interval into a fixed-factor subinterval of itself; its pushed conditional density is at most $\lambda C_B^2 d_s^{\delta'}(Bb)/d_s^\delta(b)$ times the large-resolution conditional density at Bb. This ratio is uniformly bounded. It follows directly since the Jacobian is $\lambda$, every accepted offset becomes $Bx$, and the two normalizing divisors are $2L d_i$. Integrating (5) with this conditional measure, then using (4) and the large-resolution conditional variance bound, gives
$$
 \begin{split}
 \|\mathscr R(V_b)Z^\delta(b)-\zeta Z^\delta(Bb)\|_{L^2}
 &\le C(\sqrt\epsilon+\delta)+q_Y\\
 &\quad + C\left(\int db\,E_{p_s^{\delta'}(\cdot\mid Bb)}
        \|A_s(a',Bb)-Z^{\delta'}(Bb)\|^2\right)^{1/2}\\
 &\le C(\sqrt\epsilon+\delta+q_Y),
 \end{split}
$$
where Haar measure is unchanged by B. If instead X is the near-phase input, use the inverse physical time and the unstable line, which is contracted by $B^{-1}$. Its input inverse-phase defect equals $q_X$ by unitarity. Inverting the resulting norm comparison and changing the base variable via B gives exactly the forward statement with $\zeta$. The same rank rounding formula (14) of b1ea4272 and two triangle inequalities cost no rank factor. An arbitrary projective input is handled by its rank-one ray projection exactly as in that source. This proves Theorem 1.

## 2. Actual leaf translation groups and spectral concentration

For $H_s(t,b)=S_t(b)$, $H_u(t,b)=U_t(b)$ define on the actual Hilbert bundle section space
$$
 (\mathcal G_i(t)f)(b)=\mathscr R(H_i(t,b-tv_i))f(b-tv_i),\quad
 (\mathcal Q f)(b)=\mathscr R(V_{B^{-1}b})f(B^{-1}b).
$$
They are unitary by Haar preservation, true fibre isometries, and the exact inverse maps. Same-leaf composition gives the one-parameter group property. Strong continuity is immediate on continuous sections from the local intrinsic short-holonomy continuity; continuous sections are dense in the L² sections (use a finite smooth chart partition), and unitarity extends continuity to all L² vectors. Their generators are therefore self-adjoint by the unitary-group spectral theorem. The exact leaf covariance of TRACE1253 proves (2a), with the negative/positive dilation signs as displayed. The error bound (3) of b1ea4272 is precisely $\sup_{|t|\le T}\|(\mathcal G_i(t)-I)Z\|\le\eta$.

Iterating the unitary phase defect gives $\|\mathcal Q^{\pm j}Z-\zeta^{\pm j}Z\|\le j q$ by a unitary telescope. For the unstable group use $\mathcal G_u(t)=\mathcal Q^j\mathcal G_u(\lambda^{-j}t)\mathcal Q^{-j}$, and for the stable use the inverse conjugation. Thus, for both groups,
$$
 \sup_{|t|\le\lambda^j T}\|(\mathcal G_i(t)-I)Z\|\le\eta+2j q.         \tag{6}
$$
For any self-adjoint A with spectral measure $\mu_Z$, integrating the squared norm over $[-H,H]$ gives exactly
$$
 {1\over 2H}\int_{-H}^{H}\|(e^{itA}-I)Z\|^2dt
 =2\int\left(1-{\sin(Ha)\over Ha}\right)d\mu_Z(a).
$$
For $|Ha|\ge1$, the normalized sinc is at most $\sin1$: on $[1,2]$ it decreases (differentiate $\sin x/x$), and for $x\ge2$ its upper bound is $1/2$; use its evenness. Taking $H=\lambda^j T$ proves (2b). If q is zero, exact phase covariance makes the spectral measure invariant under multiplication by $\lambda$ or $\lambda^{-1}$ by (2a). A finite measure invariant under a nontrivial dilation has all mass at 0, by the disjoint annuli argument outside 0. This proves exact invariance in that case, not merely a bound on a possibly nonzero generator tail. For projections $P_s,P_u$ the inequality $\|P_s P_u Z-Z\|\le\|(I-P_s)Z\|+\|(I-P_u)Z\|$ proves the stated product norm bound. All representations restrict to a common invariant subbundle if the data do; no assertion that the ray-projection itself lies in the full higher-degree Haar complement is needed.

## 3. Bounded actual connection terms and legitimate smoothing

The flat fractional transports give a strongly continuous commuting unitary representation of the additive plane on sections,
$$
 (\mathcal F(x)f)(b)=\mathscr R(T_x)f(b-x).
$$
Indeed their product scalar is killed **exactly** by the balanced representation, even for integer deck increments. This is a representation on the actual nontrivial physical bundle, not an assumed periodic global matrix chart. Put $\mathcal F(tv_i)=e^{itD_i}$; both $D_i$ are self-adjoint and their groups commute. In any local fractional chart they are just $i$ times the directional derivative with this backward-translation convention. The actual groups differ infinitesimally by bounded Hermitian multiplication:
$$
 A_i=D_i+K_i(b),\qquad \|K_i\|_\infty\le C\tau.                      \tag{7}
$$
To justify (7), in the corresponding stable or inverse-time orientation use the exact normalized one-sided relative product $P_j(y+tv_i)^*P_j(y)$ from b1ea4272 §3. Its appended factors have first derivative in t of norm at most $C\tau\lambda^{-j}$, uniformly in all real y and t, by the Duhamel first derivative and the contraction of the specified eigendirection; the fixed conjugators $P_j(y)$ are independent of t. The infinite product therefore has a uniformly convergent first derivative in a bounded t interval, because the factors are unitary, their tails converge uniformly and their derivative bounds are summable. Restoring fractional translations and taking the fixed tensor action retains the derivative and the fixed degree multiple in its bound. In particular $G_i(t)=M_{R_i(t,b)}\mathcal F(tv_i)$ where $R_i(t,b)=\mathscr R(H_i(t,b-tv_i)T_{-tv_i})$ at fibre b has derivative at zero $iK_i(b)$. The coefficient is continuous in b by uniform convergence and Hermitian by unitarity. On the domain of $D_i$ this derivative identity makes the strong generator equal to $D_i+K_i$; the bounded Hermitian perturbation of a self-adjoint generator is self-adjoint on that domain (or use the standard resolvent Neumann argument at large imaginary spectral parameter and self-adjointness). Uniqueness of the self-adjoint generator gives (7).

The true mixed base modulus (11) of b1ea4272 also gives, upon dividing by $|t|$ and passing to this uniform derivative, the intrinsic estimate
$$
 \|K_i(b+x)-\mathscr R(T_x)K_i(b)\mathscr R(T_x)^*\|
     \le C |x|\log(2/|x|)                                           \tag{8}
$$
for short real x (increase C to absorb the constant term). The products translating the relative $R_i$ back to their own source/target fibres introduce only balanced-vanishing scalar products. Thus the estimate uses no derivative of K in the transverse direction, and in particular does not claim that such a derivative is bounded.

Let $\chi$ be a nonnegative smooth compactly supported real function on $[-1,1]$ of integral one. Smooth by
$$
 J_{M,i}=\int M\chi(M t)\mathcal F(tv_i)\,dt,\qquad J_M=J_{M,s}J_{M,u}.
$$
Both are contractions, commute with the flat groups and each other; differentiation under their convolution gives $\|D_i J_{M,i}\|\le CM$ and all fixed higher directional derivative bounds. The products give intrinsic smoothness in local charts. From (8) and the support of the convolution, $\|[K_i,J_M]\|\le C M^{-1}\log(2M)$. This follows by comparing multiplication before/after each short flat translation and telescoping the two normalized convolutions.

Let $Z_i=1_{[-r,r]}(A_i) Z$. Then $\|Z_i-Z\|\le\omega$, $\|A_i Z_i\|\le r$ and $\|D_i Z_i\|\le r+C\tau$ by (7). Thus
$$
 \|(I-J_{M,i})Z\|\le2\omega+C(r+\tau)/M
$$
by the one-dimensional flat derivative bound on $Z_i$ and the contraction. Summing the two differences gives the approximation assertion for $W=J_M Z$. Because $D_i$ commutes with the smoothing, 
$$
 \begin{split}
 \|A_i J_M Z\|
 &\le \|J_M A_i Z_i\|+\|[K_i,J_M]Z_i\|
               +\|A_i J_M(Z-Z_i)\|\\
 &\le r+C M^{-1}\log(2M)+C(M+\tau)\omega .
 \end{split}
$$
This proves (3a), with all constants independent of rank and dimension. If $\omega=0$, M can be taken arbitrarily large; the displayed formulas themselves suffice.

## 4. Weak curvature and the true rectangle limit

In each local fractional chart $D_i=i\partial_{v_i}$, so for a smooth W the commutator is well-defined as a distribution:
$$
 [A_s,A_u]W=\bigl(i\partial_{v_s}K_u-i\partial_{v_u}K_s+[K_s,K_u]\bigr)W .
$$
The directional derivatives are **distributional**, with multiplication by the smooth W; this identity is obtained by expanding the two first-order operators in the distributional sense, the derivative terms of W cancel, and chart transformations are the actual fractional ones. Equivalently for smooth $\phi$, its weak form is
$$
 \langle\phi,[A_s,A_u]W\rangle
     =\langle A_s\phi,A_u W\rangle-\langle A_u\phi,A_s W\rangle,
$$
with the convention linear in the second variable. This follows by integration by parts for the commuting flat derivatives and Hermitian K; all terms are L² or distributions tested against smooth sections. Cauchy–Schwarz and (3a) give (3b).

For clarity this distribution is physically the weak limit of a closed real rectangle. Let $G_i=\mathcal G_i(h)$. For smooth $\phi,W$ (in each generator domain),
$$
 \lim_{h\to0}h^{-2}\langle\phi,(G_sG_u-G_uG_s)W\rangle
          =-\langle\phi,[A_s,A_u]W\rangle .
$$
Indeed expand as $(G_s-I)(G_u-I)-(G_u-I)(G_s-I)$ and pass to the first derivatives of W and the adjoint groups on $\phi$; no second derivative domain is needed. To close the rectangle multiply this difference on the right by $G_s^{-1}G_u^{-1}$. Its effect replacing W by $G_s^{-1}G_u^{-1}W$ before division by $h^2$ tends weakly to zero: the difference of these input vectors is $O(|h|)$ by their first generator norms, and the group-product difference has operator norm $O(h^2\log(2/|h|))$. For this latter bound write $G_i=M_{R_i(h,b)}\mathcal F(hv_i)$. The relative multipliers have $\|R_i-I\|\le C|h|$ by the summable true relative product and their covariant variation under the other short flat shift is $O(h^2\log(2/|h|))$ by the exact mixed estimate (11) of b1ea4272. Flat shifts commute; the remaining commutator of the two near-identity multipliers is $O(h^2)$. These prove the bound. Therefore
$$
 \lim_{h\to0}h^{-2}\langle\phi,
       (\mathcal G_s(h)\mathcal G_u(h)\mathcal G_s(-h)\mathcal G_u(-h)-I)W\rangle
        =-\langle\phi,[A_s,A_u]W\rangle .
$$
The operator inside parentheses returns to the same physical base point and is the actual native stable/unstable rectangle, not a phase-averaged surrogate. This argument uses only true same-leaf composition, local first derivatives and the proved mixed modulus; it does not differentiate the log-Lipschitz transverse field.

**Scope.** These conclusions are genuine whole-bundle, true Floquet and covariant-generator constraints on an actual near-extremal broad holonomy residual, including its high-rank/projective branches. The ultra-narrow simultaneous windows and weak curvature constraint do not yet bound their common mass on the nonpairing complement. Even the bare map has commuting flat generators with a large zero total Weyl-charge sector. A quantitative **joint** coercivity estimate of the actual nonzero-coupling connection on that surviving sector is a new remaining problem. No fixed-pin canonical BGS/Sine2 value, full balanced gap, or positive curvature bound is asserted. Direct scientific input: b1ea4272 and TRACE1253 §§1–2,6.
