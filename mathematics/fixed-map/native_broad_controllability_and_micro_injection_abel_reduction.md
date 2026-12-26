# Actual broad Green controllability and microscopic outgoing-density Abel reduction

**Registry:** BGS-TRACE-1446.

# Quantitative exterior occupation in the broad one-copy Green split

Use the literal normalized Hilbert--Schmidt adjoint $Q=\operatorname{Ad}U_N$ at $N=41^n$, $\tau=10^{-80}$, and its exactly reducing scalar projection $P_{\rm sc}$. On $I^\perp$ put $P=P_G^{(1)}-P_{\rm sc}$, $R=I-P_G^{(1)}$, with the exact ordinary hard broad Green aperture of TRACE-1317. In the reducing orthogonal split write $$Q|_{I^\perp}=\begin{pmatrix}A&B\\ C&D\end{pmatrix}.$$ The broad Green true power theorem, with the polynomial-weight improvement of TRACE-1322, gives $\|A^{T_N}\|\le\tfrac12$ for $T_N=\lceil C_T\log N\rceil$ with a sufficiently large fixed $C_T$.

::: theorem
[]{#thm:native-broad-controllability-exterior-leakage label="thm:native-broad-controllability-exterior-leakage"} For every $|\zeta|=1$ and every centered matrix $v$, set $d=\|(Q-\zeta)v\|_{2,N}$. Then $$\|Rv\|_{2,N}^2\ge
 \frac{(\|v\|_{2,N}-2T_Nd)_+^2}{4T_N+1}.                    \tag{1}$$ In particular, every normalized eigenoperator in the actual centered adjoint space has exterior squared mass at least $1/(4T_N+1)$, including the centered exact stationary modes. On the whole centered spectral arc of chord radius $1/(4T_N)$ about any $\zeta$, the exterior mass has quadratic-form lower bound $1/[4(4T_N+1)]$. This includes each fixed Planck-scale arc.

For every nonnegative real spectral function $f$ on the finite spectrum of $Q$, $$\operatorname{Tr}f(Q)-f(1)\le
              (4T_N+1)\operatorname{Tr}(R f(Q)),            \tag{2}$$ with ordinary Hilbert-space trace. In particular, for $r=e^{-a/N}$, $a>0$ fixed, and $K_Q(w)=2\Re(I-wQ)^{-1}-I$, $$N^{-2}\operatorname{Tr} K_Q(r\bar\zeta)
 \le(4T_N+1)N^{-2}\operatorname{Tr}[R K_Q(r\bar\zeta)]
                +O_a(N^{-1})                              \tag{3}$$ uniformly in $|\zeta|=1$. For each actual unitary power, including Heisenberg clocks, $$\|R U_N^m\|_{2,N}^2\ge
    \frac{1-|\operatorname{tr}_N U_N^m|^2}{4T_N+1}.        \tag{4}$$
:::

::: proof
*Proof.* Exact row unitarity on the centered block gives $AA^*+BB^*=I_P$. Its finite controllability identity, for $T=T_N$, is $$\sum_{j=0}^{T-1}A^jBB^*(A^*)^j=I_P-A^T(A^*)^T\preceq I_P .$$ Here superscripts $T$ denote powers. Hence the row operator $[B,AB,\ldots,A^{T-1}B]$ acting on $T$ orthogonal copies of the exterior space has norm at most one. This is the exact row-energy identity underlying the delay estimates of TRACE-1322; here it controls injection directly for arbitrary full near-eigenvectors.

Write $x=Pv$, $y=Rv$, $e=(Q-\zeta)v$. Repeated solution of $Ax+By=\zeta x+Pe$ gives $$x=\zeta^{-T}A^Tx+
 \sum_{j=0}^{T-1}\zeta^{-j-1}A^jBy
 -\sum_{j=0}^{T-1}\zeta^{-j-1}A^jPe .$$ The first sum has norm at most $\sqrt T\,\|y\|$ by the row operator and the repeated exterior input. The last sum has norm at most $T d$ by contractivity. Thus $\tfrac12\|x\|\le\sqrt T\|y\|+Td$, and the Euclidean two-vector triangle, since $x\perp y$, gives $$\|v\|\le\sqrt{(2\sqrt T\|y\|+2Td)^2+\|y\|^2}
 \le\sqrt{4T+1}\,\|y\|+2Td.$$ This proves (1), without any normality claim for $A$. On the indicated spectral arc, $d\le\|v\|/(4T)$, giving the uniform arc bound.

To prove (2), sum (1) over an orthonormal eigenbasis of the full actual unitary $Q$, extracting its one scalar vector. The latter contributes $f(1)$ on the left and has zero exterior mass. All other eigenvectors, including any remaining with eigenvalue one, have the asserted exterior bound. Positivity of $f$ permits summation; no commutation of $R$ with $Q$ is needed. For (3) use the nonnegative multiplier $(1-r^2)/|1-r\bar\zeta\lambda|^2$. Its scalar contribution is at most $(1+r)/(1-r)=O_a(N)$ uniformly in $\zeta$; division by $N^2$ finishes the claim.

Finally $v_m=U_N^m-(\operatorname{tr}_N U_N^m)I$ lies in $I^\perp$, is exactly $Q$-stationary, and has squared normalized Hilbert--Schmidt norm $1-|\operatorname{tr}_N U_N^m|^2$. The exterior projection kills the scalar, proving (4). ◻
:::

The square-root injection estimate strengthens a naive termwise residual bound, and (2)--(3) compare the full positive spectral mass to an actual exterior-weighted trace. The exterior detector itself has not been bounded at the Planck scale; it has large rank. There is no asserted signed canonical upper bound or evaluation of the full unmarked limit. The result allows arbitrarily late scalar recurrences and weak diagonal joinings with sufficiently slowly vanishing exterior mass.

## Exterior injection of the centered coherent Abel detector

Let $G_N$ be the exact diagonal Gaussian coherent chord detector of the preceding positive-Abel reduction, $\operatorname{Tr}G_N=N$, $0\le G_N\le I$, with scalar weight one at $k=0$. Use the same broad split $P,R,A,B,C,D$ as above. Define $G=P G_N P$ on the retained centered inside space, and use $z=r\bar\zeta$, $r=e^{-a/N}$, $|\zeta|=1$, $a>0$ fixed. Let $$H(z)=(I-zA)^{-1},\quad Y(z)=(I-zQ|_{I^\perp})^{-1},
 \quad \delta=1-r^2,\qquad L_z=C H(z)G H(z)^* C^* .$$ The positive matrix $L_z$ is on the actual exterior, not the whole exterior projection $R$.

::: theorem
[]{#thm:native-coherent-dark-exterior-injection label="thm:native-coherent-dark-exterior-injection"} In the above notation, extending $G$ and $L_z$ by zero to the full adjoint space, one has $$\left|\sqrt{\operatorname{Tr}(G K_Q(z))}
 -r\sqrt{\operatorname{Tr}(L_z K_Q(z))}\right|
       \le \sqrt\delta\,\|H(z)G^{1/2}\|_{\rm HS}=O_a(T_N).
                                                               \tag{5}$$ Here $\|\cdot\|_{\rm HS}$ is the ordinary, unnormalized Hilbert--Schmidt norm of an operator on the doubled space. Moreover, uniformly in $|\zeta|=1$, $$\operatorname{Tr}L_z
    \le \operatorname{Tr}G+O(\tau)+o(1)\le N+O(\tau)+o(1),
 \qquad
 \operatorname{Tr}L_z=N+O_a(T_N^2+1),\qquad
 \|L_z\|\le 4T_N .                                         \tag{6}$$ The injection $H(z)$ may be truncated after $K=\lceil C_b T_N\log N\rceil$ terms with an error $O(N^{-b})$ in the final $L_z K_Q(z)$ trace for any prescribed fixed $b>0$, by increasing $C_b$. Consequently the centered coherent Planck detector has an $O(N)$ bound if and only if its transferred exterior injection has an $O(N)$ bound. Either sufficient bound would give the full positive Abel estimate $O(N^2)$ by the exact coherent-detector reduction. No such bound on the exterior injection is established here.
:::

::: proof
*Proof.* The fixed-width broad aperture has radius proportional to $\tau N$, independently of $N$ after fixing the literal $\tau>0$. The exact Gaussian periodization estimate from the detector theorem gives $0\le G_N-P_{\rm sc}-G\le C e^{-c_\tau N} I$ on the exterior, with $c_\tau>0$. Indeed all labels outside the fixed broad aperture have $|k|\ge c\tau N$ in the centered physical chart. The scalar is extracted exactly. Thus the centered detector trace differs from $\operatorname{Tr}G K_Q(z)$ by an exponentially small quantity: the positive full Poisson trace is at most $N^2(1+r)/(1-r)=O_a(N^3)$. Similarly $\operatorname{Tr}G=N-1+O(N^2e^{-c_\tau N})$. These statements are asymptotic at the original fixed $\tau$, not uniform as $\tau$ tends to zero.

Exact block multiplication gives $$(I-zQ|_{I^\perp})\binom{H(z)}0=\binom{I_P}{-z C H(z)} ,
 \qquad
 Y(z)P=\binom{H(z)}0+zY(z)R C H(z).$$ For the full centered unitary, $K_Q(z)=\delta Y(z)^*Y(z)$ on $I^\perp$. Multiplying the last identity by $G^{1/2}$, taking the reverse triangle inequality of Hilbert--Schmidt norms and multiplying by $\sqrt\delta$ proves (5). In particular the exterior term is exactly $\sqrt{\operatorname{Tr}(L_z K_Q(z))}$; no comparison of nonnormal resolvent blocks has been substituted. The broad power bound gives $\|H(z)\|\le 2T_N$, independent of the angle and $r\le1$. With $\delta=O_a(N^{-1})$, $\operatorname{Tr}G\le N$, the root error is $O_a(T_N)$.

For the trace budget, $C^*C=I_P-A^*A$ by exact centered column unitarity. The positive identity $$H^*(I-r^2 A^*A)H=H+H^*-I_P$$ follows by multiplying on the left by $I-\bar z A^*$ and on the right by $I-zA$. Hence $$\operatorname{Tr}L_z=
 \operatorname{Tr}\bigl(G(H+H^*-I_P)\bigr)
 -\delta\operatorname{Tr}(G H^* A^*A H).                    \tag{7}$$ The last term is nonnegative and at most $O_a(T_N^2)$ by the resolvent norm and $\operatorname{Tr}G\le N$.

The first term in (7) is $\operatorname{Tr}G+O(\tau)+o(1)$, uniformly $|z|\le1$. We spell out the precise use of the existing TRACE-1322 closed-history estimate. Its cut weighted absolute column proof bounds the sum of *absolute* closed paths of length $m$ from nonzero inside starting labels by $C\tau m\rho^{m-1}$, since each such path has a marked nonzero total jump and the adapted similarity weights cancel around each closed path. Multiplying each path by the originating diagonal entry of $G$, in $[0,1]$, cannot increase that positive bound. The true-minus-cut trace error after the same diagonal similarity is bounded by $d_{\rm in}m\epsilon_N\rho_1^{m-1}$ with $d_{\rm in}\le N^2$ and $\epsilon_N$ arbitrarily inverse-power in $N$, as in TRACE-1322: the diagonal weight $G$ commutes with that similarity and has maximum entry at most one, so the diagonal sum incurs at most the same dimension factor. It follows that $$|\operatorname{Tr}G A^m|
 \le C\tau m\rho^{m-1}+d_{\rm in}m\epsilon_N\rho_1^{m-1}.$$ Absolute summation and the power expansion of $H$ therefore prove the asserted first-term bound in (7), without a sign assumption on individual returns. This proves both trace assertions in (6).

For completeness, column unitarity also telescopes exactly: $\sum_{j<T}(A^*)^j C^*C A^j=I-(A^*)^T A^T\preceq I$. Thus every block of $T$ terms of $C H(z)=\sum_{j\ge0}z^j C A^j$ has norm at most $\sqrt T\, 2^{-b}$ for block index $b$, by Cauchy--Schwarz on its $T$ term outputs and $\|A^{bT}\|\le2^{-b}$. Summing over $b$ gives $\|C H(z)\|\le2\sqrt T$, and $0\le G\le I$ proves $\|L_z\|\le4T$.

Finally $\|H-H_K\|\le 2T\,2^{-\lfloor K/T\rfloor}$ for $H_K=\sum_{j=0}^{K-1}z^j A^j$. Expanding the difference of $C H G H^*C^*$ and its truncated counterpart bounds its trace norm by $C N T^2\,2^{-\lfloor K/T\rfloor}$. Since $\|K_Q(z)\|\le(1+r)/(1-r)=O_a(N)$, the claimed trace tolerance follows. Equation (5) and $T_N=O(\log N)=o(\sqrt N)$ prove the stated equivalence of $O(N)$ bounds. ◻
:::

The injection density $L_z$ contains a true outgoing broad-Green boundary channel from a microscopic Gaussian chord family, with total trace asymptotic to $N$ and only logarithmic stable memory. Its positive Poisson trace, rather than that of the entire large exterior space, is now the remaining sufficient detector problem. The normalized true canonical signed form factor is still open; no estimate for that exterior channel's microscopic spectral overlap is inferred merely from its trace budget.

#### Static exterior injection in a microscopic angular window. {#par:native-static-exterior-injection}

Define the single positive exterior matrix $$F_1=C H(1)G^{1/2},\qquad L_1=F_1 F_1^* .$$ It does not depend on the spectral angle or on the fixed Planck radial parameter. The trace identity above at $|z|=1$ gives $\operatorname{Tr}L_1=N-1+O(\tau)+o(1)$, and the column-energy bound gives $\|L_1\|\leq4T_N$.

Fix $a,b>0$ independently of $N$. For $z=r\bar\zeta$, $r=e^{-a/N}$, and $|\arg\zeta|\leq b/N$, put $F_z=C H(z)G^{1/2}$. Then, uniformly in this microscopic angular window, $$\|F_z-F_1\|_{\rm HS}=O_{a,b}(T_N^{3/2}/\sqrt N),
 \qquad
 \|L_z-L_1\|_1=O_{a,b}(T_N^{3/2}),                        \tag{8}$$ where the Hilbert--Schmidt and trace norms in (8) are ordinary operator norms of the indicated Schatten classes on the doubled spaces. More importantly the positive weighted comparison has the stronger form $$\left|\sqrt{\operatorname{Tr}(L_zK_Q(z))}
      -\sqrt{\operatorname{Tr}(L_1K_Q(z))}\right|
   \leq O_{a,b}(T_N^{3/2})=o(\sqrt N).                     \tag{9}$$

Indeed differentiate the convergent series for $CH(z)$: $$(CH)'(z)=\sum_{j\geq1}jz^{j-1}CA^j .$$ On each block $b'T_N\leq j<(b'+1)T_N$, the exact finite column-energy identity bounds the norm of the sum by the Euclidean norm of the coefficients times $\|A^{b'T_N}\|$. For $|z|\leq1$, this is at most $C(b'+1)T_N^{3/2}2^{-b'}$; the $j=0$ term is omitted. Summing over $b'$ gives a uniform $O(T_N^{3/2})$ derivative bound. Integration on the straight segment in the closed disk between $1$ and $z$, where $|z-1|\leq C_{a,b}/N$, then proves the first estimate in (8), using $\operatorname{Tr}G\leq N$. To prove the second, factor the difference $F_z F_z^*-F_1 F_1^*$ into two terms and use $$\|L_z-L_1\|_1
 \leq(\|F_z\|_{\rm HS}+\|F_1\|_{\rm HS})\|F_z-F_1\|_{\rm HS},$$ with $\|F_z\|_{\rm HS}^2=\operatorname{Tr}L_z\leq N+O(\tau)+o(1)$ and its boundary counterpart. The reverse triangle inequality applied to $\|K_Q(z)^{1/2}F_z\|_{\rm HS}$, together with $\|K_Q(z)\|\leq C_aN$, proves (9).

Combining (9) with (5), a sharp $O(N)$ estimate for $\operatorname{Tr}(L_1 K_Q(z))$ is equivalent to the sharp inside detector estimate throughout this fixed microscopic angular window. In fact it suffices to check the static detector at zero angle for this window: for every unit $\lambda$ and $|t|\leq b/N$, $$|1-r\lambda|\leq |1-re^{it}\lambda|+r|1-e^{it}|
                 \leq C_{a,b}|1-re^{it}\lambda|,$$ since $|1-re^{it}\lambda|\geq1-r$. The scalar Poisson formula and spectral calculus therefore give $K_Q(re^{it})\preceq C_{a,b}^2 K_Q(r)$. The static injection removes the dependence of the detector on the queried microscopic angle, but neither (8) nor (9) supplies a bound on its spectral response at zero.

#### Fixed-hole injection equivalent to the entire positive Planck estimate. {#par:native-fixed-hole-injection}

The same transfer works for a genuine fixed ordinary physical chord hole $B_{r_0,N}$ of radius $r_0>0$, strictly contained in the fixed broad Green aperture, with its scalar removed: $$G_{r_0}=B_{r_0,N}-P_{\rm sc}\preceq P,\qquad
 d_{r_0}=\operatorname{rank}B_{r_0,N}.$$ For fixed $r_0$ the centered physical lattice count satisfies $d_{r_0}=c_{r_0}N^2+o(N^2)$, with $c_{r_0}>0$ the area of the fixed ordinary chord hole in the physical difference torus (the exact adapted linear relabeling, if used, is fixed). This is the ordinary Riemann lattice count for the fixed ball or adapted ball, whose boundary has area zero. We have $\operatorname{Tr}G_{r_0}=d_{r_0}-1$.

Use the same $H(z)$, $Y(z)$ and $T_N=O(\log N)$ as above, and set $$F_{z,r_0}=C H(z)G_{r_0}^{1/2},\quad
 L_{z,r_0}=F_{z,r_0}F_{z,r_0}^*,\quad
 L_{1,r_0}=F_{1,r_0}F_{1,r_0}^*.$$ For $z=r\bar\zeta$, $r=e^{-a/N}$, $a>0$ fixed, the exact block identity used in (5), now multiplied by $G_{r_0}^{1/2}$, gives $$\left|\sqrt{\operatorname{Tr}(G_{r_0}K_Q(z))}
 -r\sqrt{\operatorname{Tr}(L_{z,r_0}K_Q(z))}\right|
      \le \sqrt{1-r^2}\,\|H(z)G_{r_0}^{1/2}\|_{\rm HS}
      =O_{a,r_0}(T_N\sqrt N)=o(N).                         \tag{10}$$ There is no Gaussian-tail approximation in this fixed-hole case. The closed weighted trace argument from TRACE-1322 applies to the exact diagonal projection $G_{r_0}$ just as to the Gaussian weights: its diagonal entries are in $[0,1]$ and commute with the diagonal similarity of that proof. Hence the same trace identity (7) and the column-energy operator bound yield $$\begin{split}
 \operatorname{Tr}L_{z,r_0}
   &\le d_{r_0}-1+O(\tau)+o(1),\\
 \operatorname{Tr}L_{z,r_0}
   &=d_{r_0}-1+O_{a,r_0}(T_N^2N+1),\\
 \operatorname{Tr}L_{1,r_0}
   &=d_{r_0}-1+O(\tau)+o(1),\\
 \|L_{z,r_0}\|,\ \|L_{1,r_0}\|&\le4T_N .
 \end{split}                                               \tag{11}$$ The correction in the second line comes from $(1-r^2)\operatorname{Tr}(G_{r_0}H^*A^*AH)$, bounded by $O((1-r^2)T_N^2d_{r_0})=O(T_N^2N)$. At the boundary point $z=1$ this correction vanishes exactly. In particular both positive injection densities have trace asymptotic to $c_{r_0}N^2$.

For a fixed microscopic angular window $|\arg\zeta|\le b/N$, the same blockwise differentiated column-energy series as in the static Gaussian corollary gives $\|(C H)'(z)\|\le C T_N^{3/2}$ for $|z|\le1$. It follows that $$\|F_{z,r_0}-F_{1,r_0}\|_{\rm HS}
 \le C_{a,b}|z-1|T_N^{3/2}\sqrt{d_{r_0}}
 =O_{a,b,r_0}(T_N^{3/2})$$ and consequently, by the positive Poisson square-root comparison, $$\begin{aligned}
 \left|\sqrt{\operatorname{Tr}(L_{z,r_0}K_Q(z))}
 -\sqrt{\operatorname{Tr}(L_{1,r_0}K_Q(z))}\right|
 &\le \|K_Q(z)\|^{1/2}\|F_{z,r_0}-F_{1,r_0}\|_{\rm HS}\\
 &=O_{a,b,r_0}(T_N^{3/2}\sqrt N)=o(N).
\end{aligned}\tag{12}$$ As before this fixed detector also has an arbitrary inverse-power accurate finite logarithmic-memory construction, since $\operatorname{Tr}G_{r_0}=O(N^2)$ costs only one additional power of $N$ in the truncation estimate.

At the actual pin angle zero, the positive fixed-hole partition bound proved above gives $$\operatorname{Tr}K_Q(r)=O(N^2)
 \quad\Longleftrightarrow\quad
 \operatorname{Tr}(B_{r_0,N}K_Q(r))=O(N^2).$$ The exact scalar contribution to the detector on the right is $P_r(0)=O_a(N)$, so removing it does not change this criterion. Equations (10)--(12) consequently give the stronger explicit static boundary equivalence $$\boxed{\quad
 \operatorname{Tr}K_Q(r)=O(N^2)
 \quad\Longleftrightarrow\quad
 \operatorname{Tr}(L_{1,r_0}K_Q(r))=O(N^2).
 \quad}                                                   \tag{13}$$ A bound for this latter static detector at angle zero also controls the same fixed microscopic angular window, by the scalar Poisson comparison in the previous corollary. Unlike the Gaussian $O(N)$ sufficient criterion, the fixed-hole criterion is equivalent to bounded full positive mass, not a stronger microscopic participation assumption.

Importantly, no extra stationary inverse-participation condition arises for this detector. For any exact centered stationary vector $v=x\oplus y$ of $Q$, with $x=Pv$, $y=Rv$, the stationary equation for $Q^*$ is $A^*x+C^*y=x$, so $x=H(1)^*C^*y$. Thus $$\langle v,G_{r_0}v\rangle
   =\|G_{r_0}^{1/2}H(1)^*C^*y\|^2
   =\langle v,L_{1,r_0}v\rangle.$$ Summing over the centered exact stationary sector gives equality of its injection and hole traces. For the original simple Floquet spectrum on the $41$-tower (FM-008) this sector has dimension $N-1$. Hence its entire positive Poisson contribution to the static injection is at most $(N-1)P_r(0)=O_a(N^2)$. The sole remaining bound in (13) concerns the genuine nonstationary gap eigenvectors, including arbitrarily small distinct eigenphase gaps. No such bound is established here; (13) is an exact equivalence of positive detector problems and not a solution of the signed canonical limit.
