# Displacement caustics and sharp classical Schatten threshold for the literal zero-innovation mark

**Registry:** BGS-TRACE-1343.

# Displacement caustics and the zero-innovation marker {#sec:native-marker-caustic-summability}

The exact zero-innovation operator is a weighted permutation of the finite Weyl basis. Write its weights as $$k_N(v)=\operatorname{tr}_N(V_v^*K_NV_vK_N^*),\qquad
 K_N=\exp(iN\tau A_N).$$ In particular its unnormalized Schatten norms satisfy $\|J_N\|_{S_p}^p=\sum_{v\bmod N}|k_N(v)|^p$; every weight has modulus at most one. The fixed-label Egorov limit of the weights is, up to the fixed symplectic convention for the labels, $$k_\infty(v)=\int_{\mathbb T^2}e^{2\pi i v\cdot D(z)}\,dz,
 \qquad D(z)=\widetilde\kappa_\tau(z)-z.$$ Here $\kappa_\tau$ is the classical kick and the small real periodic displacement lift $D$ lies in a single displacement coordinate chart. Thus the limiting weights are Fourier coefficients of the positive displacement distribution, not arbitrary oscillatory coefficients.

::: theorem
[]{#thm:native-general-displacement-caustic label="thm:native-general-displacement-caustic"} Let $D:\mathbb T^2\to\mathbb R^2$ be a smooth periodic displacement with image in a displacement chart. Its pushforward of normalized area does not possess an $L^2$ density. If $g=\det D'$ is not identically zero, then $$\sum_{|v|_\infty\le R}|k_\infty(v)|^2\ge c_D\log R$$ for large $R$. Consequently fixed-label convergence rules out uniform Hilbert--Schmidt boundedness of the corresponding zero-innovation operators, even after removal of any fixed finite set of labels.
:::

::: proof
*Proof.* Periodicity and integration by parts give $\int g=0$. If $g\equiv0$, Sard's theorem makes the image null. Otherwise $g$ has both signs. A positive-measure transverse family of line segments joins a fixed positive neighborhood to a fixed negative one. Along each segment a connected positive interval terminates at a zero; the Lipschitz bound implies $g\le C$ times the distance to this endpoint. Tonelli therefore gives $\int_{g\ne0}|g|^{-1}=\infty$. The segments can be chosen in a narrow Euclidean strip in the covering plane, with at most fixed finite multiplicity on the torus. If an $L^2$ pushforward density $\rho$ existed, the area formula on the noncritical source would give $$\int \rho(y)^2dy
 \ \ge\ \int\left(\sum_{D(z)=y,\ g(z)\ne0}|g(z)|^{-1}\right)^2dy
 \ \ge\ \int_{g\ne0}|g(z)|^{-1}dz,$$ a contradiction. Any positive mass transported from the critical set is singular and already precludes that density. Fourier uniqueness and Plancherel imply $k_\infty\notin\ell^2$.

For the quantitative assertion use $F_R(t)=R^{-1}|\sum_{j=0}^{R-1}e^{2\pi ijt}|^2$, and let $L_R(y)=F_R(y_1)F_R(y_2)$. Its Fourier coefficients lie in $[0,1]$, with support in the frequency box of radius $R$. The exact positive identity is $$\sum_v\widehat L_R(v)|k_\infty(v)|^2
       =\iint L_R(D(z)-D(y))\,dz\,dy.$$ The kernel is at least $cR^2$ in the box of radius $c_0/R$. If $\delta=R^{-1/4}$ and $|g(z)|\ge\delta$, the ellipsoid $$h\in D'(z)^{-1}B(0,c_0/(2R))$$ has area $c/(R^2|g(z)|)$, radius $O(R^{-1}\delta^{-1})$, and Taylor error $O(R^{-2}\delta^{-2})=o(R^{-1})$. Hence the double integral is at least $c\int_{|g|\ge\delta}|g|^{-1}$. Along the same transverse segments, start with $g\ge c_1>0$ and integrate up to the first level $\delta$. The bound $|g'|\le C$ yields $$\int_0^{t_\delta}\frac{dt}{g(t)}
 \ge C^{-1}\int_0^{t_\delta}|(\log g)'|dt
 \ge C^{-1}\log(c_1/\delta).$$ This proves the logarithmic estimate. Fixed-label convergence and finite-band lower bounds imply divergence of the finite Hilbert--Schmidt norms, and removal of any fixed set leaves the divergent limiting series. ◻
:::

The same positive-kernel argument yields a useful anisotropic version.

::: proposition
[]{#prop:native-anisotropic-caustic-criterion label="prop:native-anisotropic-caustic-criterion"} In dimension $d$, suppose that for every sufficiently small $\delta>0$, a source subset of volume at least $c\delta^k$ is mapped by the displacement into a box of side lengths $C\delta^{r_i}$, where $r_i>0$ and $s=\sum_i r_i>2k$. Then $$\sum_{|v_i|\le C_0\delta^{-r_i}}|k_\infty(v)|^2
                \ge c_0\delta^{2k-s}.$$ In particular $k_\infty\notin\ell^p$ for $2\le p\le s/k$; for $2\le p<s/k$ its $p$-power sum on these boxes is at least $c_p\delta^{kp-s}$.
:::

::: proof
*Proof.* Choose product Fejér widths $R_i\asymp\delta^{-r_i}$ with sufficiently small fixed constants. On the product of the two source subsets the positive kernel is at least $c\delta^{-s}$, proving the lower bound. The frequency box has $O(\delta^{-s})$ labels. Hölder's inequality proves the $p$-power bound. If the coefficients belonged to $\ell^p$, removal of a fixed finite set followed by Hölder with arbitrarily small $\ell^p$ tail would instead give an $o(\delta^{-s(1-2/p)})$ squared sum; this is impossible in the stated range, including the endpoint. ◻
:::

::: theorem
[]{#thm:native-caustic-classical-critical-exponent label="thm:native-caustic-classical-critical-exponent"} For the original kick at $\tau=10^{-80}$, the limiting weights satisfy $$k_\infty\in\ell^p(\mathbb Z^2)\quad\Longleftrightarrow\quad p>3,
       \qquad 2\le p<\infty.$$ In particular the true finite zero-innovation operators are not uniformly bounded in $S_p$ for $p\le3$. This does not by itself assert a matching finite-$N$ upper bound for $p>3$.
:::

::: proof
*Proof.* In the ordinary physical convention the generator symbol is $$\begin{split}
 a(q,p)&=A(q)+B(q)\cos(2\pi p-\alpha_0),\\
 A(q)&=\cos(14\pi q)+\tfrac1{10}r(q)
        +\tfrac1{100}r(q)\sin(2\pi q)-\tfrac1{10},\\
 B(q)&=\tfrac1{100}r(q+1/2),\qquad
 r(q)=(1-\cos(14\pi q))(1+\cos(2\pi q)).
 \end{split}$$ The Hamiltonian vector field is $X=(a_p,-a_q)/(2\pi)$. The entire line $q=0$ is fixed because $A'(0)=B(0)=B'(0)=0$; there $DX$ has zero first row and zero second column, and hence square zero. Its variational matrix along the line is exactly $I+\tau DX$. In a fixed tubular neighborhood the displacement satisfies $$|D_q(q,p)|\le C_\tau q^2,\qquad |D_p(q,p)|\le C_\tau|q|.$$ The source strip $|q|\le bR^{-1/2}$, all $p$, therefore gives $\sum_{|k|\le R,\ |l|\le\sqrt R}|k_\infty(k,l)|^2
 \ge c_\tau\sqrt R$. This is Proposition [\[prop:native-anisotropic-caustic-criterion\]](#prop:native-anisotropic-caustic-criterion){reference-type="ref" reference="prop:native-anisotropic-caustic-criterion"} with $k=1$ and exponents $2,1$, proving the lower side including $p=3$. Fixed-label Fatou then excludes uniform finite $S_3$, and all smaller $p$.

For completeness the logarithmic general estimate has a direct nonzero determinant witness here. At $q=1/7,\ p=\alpha_0/(2\pi)$, set $L=14\pi$ and $c=\cos(2\pi/7)$. The mixed Hessian entry vanishes, $A''\le-.78L^2$, $B''=[-L^2(1-c)+2(2\pi)^2c]/100<1$, and $B=2(1-c)/100\ge16/4900$. Thus $\det DX>1$. The finite Fourier support of $a$ lies in $|k|+|l|\le10$ and has total absolute coefficient sum below 2, so $\|X\|_{C^2}\le M=10^8$. The variational integral equation gives $\|D\kappa_\tau-I-\tau DX\|\le 2M^2\tau^2$, hence $|\det D'-\tau^2\det DX|\le 100M^3\tau^3$. It is nonzero at this point at the literal coupling. The ordinary Weyl sine-commutator Egorov estimate over one fixed kick gives $$|k_N(v)-k_\infty(v)|\le C_\tau N^{-2}(1+|v|)^5,
                       \qquad |v|_\infty\le N/4.$$ Indeed the absolute third Fourier moment of the transported character is bounded by its $H^5$ norm, and trace aliases cost at most $C_\tau N^{-2}(1+|v|)^4$. The square-band $\ell^2$ error is $O_\tau(N^{-2}R^6)$. In particular the preceding anisotropic lower transfers to $R=N^\beta$ for every fixed $\beta<1/3$. The next theorem will strengthen this finite lower at the entire quantum scale.

To prove the upper side write $F(q)=\cos(7\pi q)\sin(\pi q)$, $B=F^2/25$. Its simple zeros occur at zero and the odd multiples of $1/14$. Every corresponding vertical line is flow-invariant: $X_q$ and its $q$-derivative vanish there, while $X_p=-A'(q)/(2\pi)$ is independent of $p$. Thus near any such $q_0$, with $x=q-q_0$, the exact displacement at time $t$ has the form $$(D_t)_q=x^2 f_t(q,p),\qquad (D_t)_p=d_{t,0}+x g_t(q,p),
  \qquad d_{t,0}=-tA'(q_0)/(2\pi),$$ where the functions are analytic. Its determinant is divisible by $x^2$, since it equals $$x^2\left[(2f_t+x\partial_q f_t)\partial_pg_t
               -\partial_p f_t(g_t+x\partial_qg_t)\right].$$ The normalized determinant $\det((D_t/t)')$ is therefore divisible by $F^2$, including its limit $\det DX$ at time zero.

This exact divisibility permits a uniform perturbation estimate after division. On the complex strip of width .02 the Fourier bound gives $\|X\|_\infty\le10^3$ and $\|DX\|_\infty\le10^6$. The short-time integral equation on the strip of width .01 gives $\|D_\tau/\tau-X\|_\infty\le10^{10}\tau$; both terms have norm at most $10^3$. Cauchy estimates on the strip of width .005 bound the first derivative difference by $10^{13}\tau$. Taking determinants there and applying Cauchy once more on the real torus gives $$\|\Delta\|_{C^4}\le10^{35}\tau,\qquad
 \Delta=\det((D_\tau/\tau)')-\det DX.$$ At each zero of $F$, $|F'(q_0)|\ge3$ and $\|F''\|_\infty<10^3$, so $|F(q)/x|\ge2$ for $|x|\le10^{-4}$. The divided difference is controlled there by $$\frac{\partial_p^j\Delta(q,p)}{x^2}
 =\int_0^1(1-t)\partial_q^2\partial_p^j
     \Delta(q_0+t x,p)\,dt,\qquad j\le2.$$ Outside these neighborhoods $|\sin\pi q|\ge2\cdot10^{-4}$ and $|\cos7\pi q|\ge14\cdot10^{-4}$, so $B^{-1}<10^{15}$. These estimates yield the uniform bound $$\left\|\frac{\det((D_\tau/\tau)')-\det DX}{B}\right\|_{C_p^2}
      \le10^{51}\tau<10^{-25}.
 \label{eq:native-caustic-divided-det-perturbation}$$ Here $C_p^2$ denotes the sup norm over the torus of derivatives with respect to $p$ of orders zero through two.

Put $\varphi=2\pi p-\alpha_0$, $c=\cos\varphi$. The explicit Hessian gives, also at the zeros by continuation, $$-\frac{\det DX}{B}=P(q,c)=a_0(q)+a_1(q)c+a_2(q)c^2,$$ where $$\begin{aligned}
 a_0&=\frac{(B')^2}{B}\ge0,\qquad a_1=A'',\\
 a_2&=B''-\frac{(B')^2}{B}
       =-\frac{8\pi^2}{100}(49\sin^2\pi q+\cos^27\pi q)\\
       &\le-c_B,\qquad c_B=.08.
\end{aligned}$$ The last bound follows by splitting at $\sin^2\pi q=1/400$; below it the distance to an integer is at most $1/40$. For $c^2\ge.9$ the identity $P_{\varphi\varphi}=a_0-P+a_2(2-3c^2)$ implies $P_{\varphi\varphi}\ge.7c_B-|P|$. For $c^2\le.9$ and $|P_\varphi|\le c_B/100$, $|cP_c|\le\sqrt{10}c_B/100$, hence $P_{\varphi\varphi}=-cP_c+2a_2\sin^2\varphi\le-.16c_B$. Thus the maximum of the absolute value and its first two $\varphi$ derivatives is everywhere at least $c_B/100$. By [\[eq:native-caustic-divided-det-perturbation\]](#eq:native-caustic-divided-det-perturbation){reference-type="eqref" reference="eq:native-caustic-divided-det-perturbation"}, the true smooth quotient $H=-\det D_\tau'/(\tau^2 B)$ retains a strictly positive uniform lower bound on the maximum of its absolute value and its first two physical $p$-derivatives. Its third $p$-derivative is bounded on the compact torus.

Partition the $p$-circle into sufficiently small fixed intervals so that one of those three quantities stays away from zero. If the value is bounded away from zero, a sufficiently small sublevel set is empty. If the derivative is bounded away from zero, monotonicity gives length $O(u)$ for the $u$-sublevel set. If the second derivative is bounded away from zero, split into the portion with derivative smaller than $\sqrt u$, of length $O(\sqrt u)$, and at most two remaining monotone portions, whose sublevel length is also $O(\sqrt u)$. All constants are uniform in $q$. Layer cake therefore gives $$\sup_q\int_0^1 |H(q,p)|^{-s}dp<\infty\quad(0<s<1/2).$$ The simple zeros of $F$ give $\int B^{-s}<\infty$; consequently $\int_{\mathbb T^2}|\det D_\tau'|^{-s}<\infty$ for $0<s<1/2$.

The actual analytic displacement has uniformly bounded regular multiplicity. This uses Bierstone and Milman's real-subanalytic fiber finiteness theorem (*Publ. Math. IHÉS* **67** (1988), Theorem 3.14, p. 21): a subanalytic map from a relatively compact domain has a locally uniform bound on the number of connected components of its fibers. Apply in finitely many relatively compact coordinate charts of the compact analytic torus, restricting the analytic graph to the regular set. Compactness of the image and discreteness of the regular fibers give a uniform finite bound $M$ on their cardinalities. The reciprocal determinant integrability shows that the critical set has area zero. The area formula therefore gives the absolutely continuous displacement density $\rho(y)=\sum_{D_\tau(z)=y}|\det D_\tau'(z)|^{-1}$ almost everywhere, and $$\int|\rho(y)|^rdy
       \le M^{r-1}\int|\det D_\tau'(z)|^{1-r}dz<\infty,
                                 \qquad1<r<3/2.$$ Hausdorff--Young proves the upper side for every $p>3$, completing the classical result. ◻
:::

::: theorem
[]{#thm:native-caustic-Planck-schatten-lower label="thm:native-caustic-Planck-schatten-lower"} For the original fixed literal kick, $$\sum_{v\bmod N}|k_N(v)|^p\ge c_{p,\tau}N^{(3-p)/2},
                              \qquad 2\le p<3.$$ In particular $\|J_N\|_{S_2}^2\ge c_\tau\sqrt N$. This last lower bound, with possibly decreased constant, survives deletion of the whole ordinary label ball of radius $N^\beta$ for every fixed $\beta<1/4$.
:::

::: proof
*Proof.* Expand the unitary kick in the centered finite Weyl basis, $$K_N=\sum_{u\bmod N}b_N(u)V_u,\qquad
 \sum_u |b_N(u)|^2=1 .$$ Orthogonality and the conjugation law give the exact probability identity $$k_N(v)=\sum_{u\bmod N}|b_N(u)|^2
                         e^{\pm2\pi i\sigma(u,v)/N}.
 \label{eq:native-caustic-Weyl-probability}$$ The symplectic orientation sign is irrelevant to the ensuing positive estimates.

Apply the one-kick ordinary center-Weyl eikonal and amplitude construction. It gives $$K_N=\operatorname{Op}_N(f_N)+O_{2,N}(N^{-1}),
 \qquad f_N=e^{iNS}B_0,$$ where the error is in normalized matrix Hilbert--Schmidt norm, $S$ is fixed periodic real analytic with $\|\nabla S\|_\infty<.001$, and $B_0$ is fixed smooth with $|B_0|\ge1/2$. Specifically the one-interval amplitude transport starts at 1, and its zeroth-order coefficient is bounded by $10^{15}\tau$; thus $\|B_0-1\|_\infty\le10^{40}\tau^2$ by integration along the smooth characteristics. The exact eikonal Hamiltonian is $h(z,\xi)=a(z+J\xi/(4\pi))$, starting with $\xi=0$. On the equilibrium line $q=0$ both derivatives of $h$ vanish, so the characteristic remains $(z,0)$ and its action increases by the constant $a(0,p)$. The short-time characteristic inversion therefore gives $S(0,p)=\tau a(0,p)$, $\nabla S(0,p)=0$. Writing $d(q)=\operatorname{dist}(q,\mathbb Z)$, smooth Taylor estimates, including differentiation in $p$ of the identities on the fixed line, imply $$|\partial_q S(q,p)|\le C_\tau d(q),\qquad
      |\partial_p S(q,p)|\le C_\tau d(q)^2.
 \label{eq:native-caustic-eikonal-flat-line}$$

Choose a Schwartz function $\chi$ with $\widehat\chi\in C_c^\infty([-1,1])$, $\chi(0)\ne0$, and form $\chi_N(q)=\sum_{j\in\mathbb Z}\chi(\sqrt N(q-j))$. Its Fourier coefficients are $N^{-1/2}\widehat\chi(k/\sqrt N)$, supported in $|k|\le\sqrt N$; the Fourier $\ell^1$ norm is bounded uniformly. Schwartz decay gives for fixed nonnegative integers $m,r$ $$\int_0^1 d(q)^{2m}|\partial_q^r\chi_N(q)|^2dq
       \le C_{m,r}N^{r-m-1/2}.$$ Indeed the pointwise bound is $C_LN^{r/2}(1+\sqrt N d(q))^{-L}$ for every fixed $L$. Moreover $|\chi_N|$ is bounded below in a strip of width $c/\sqrt N$ about zero.

Set $g_N=\chi_N f_N$. The lower amplitude bound gives $\|g_N\|_2^2\ge c_\tau N^{-1/2}$. The derivative estimates [\[eq:native-caustic-eikonal-flat-line\]](#eq:native-caustic-eikonal-flat-line){reference-type="eqref" reference="eq:native-caustic-eikonal-flat-line"} and the localization moments give $$\|\partial_qg_N\|_2^2\le C_\tau N^{1/2},\qquad
 \|\partial_pg_N\|_2^2\le C_\tau N^{-1/2}.$$ The phase derivative contributions are bounded respectively by $N^2\int d(q)^2|\chi_N|^2$ and $N^2\int d(q)^4|\chi_N|^2$. Hence Parseval places at least $c_\tau N^{-1/2}/2$ of the squared Fourier mass of $g_N$ in $|k|\le L\sqrt N,\ |l|\le L$ for sufficiently large fixed $L$. Multiplication by $\chi_N$ convolves only in $k$, with exact finite Fourier support. Young's inequality therefore yields $$\sum_{\substack{|k|\le(L+1)\sqrt N\\ |l|\le L}}
                   |\widehat f_N(k,l)|^2\ge c_\tau N^{-1/2}.
 \label{eq:native-caustic-localized-Fourier-mass}$$ This uses bandlimited localization; it does not require favorable interference between stationary contributions elsewhere.

In this box each ordinary centered Weyl coefficient of $\operatorname{Op}_N(f_N)$ agrees with the ordinary Fourier integral up to aliases of total magnitude $O_A(N^{-A})$ for each fixed $A$. For an alias $w=(k,l)+Nu$, $u\ne0$, one coordinate of $w$ has magnitude comparable to $N|u|_\infty$, whereas $\|\nabla S\|_\infty<.001$. Repeated nonstationary integration by parts in that coordinate gives $O_A((N|u|_\infty)^{-A})$; higher phase derivatives are $O(N)$, and periodicity cancels boundary terms. Any ordinary/raw alias signs have modulus one. The normalized Hilbert--Schmidt WKB error is an $O(N^{-1})$ coefficient $\ell^2$ error by exact Weyl orthogonality. Both errors are $o(N^{-1/4})$ on the displayed box. Therefore the true coefficient probability satisfies, with ${\cal B}_N=\{|k|\le(L+1)\sqrt N,\ |l|\le L\}$, $$\sum_{u\in{\cal B}_N}|b_N(u)|^2\ge c_\tau N^{-1/2}.$$

Choose $R=\lfloor c_0\sqrt N\rfloor$ and $T=\lfloor c_0N\rfloor$, with sufficiently small fixed $c_0>0$ ensuring both are below $N/2$. For $u,u'\in{\cal B}_N$, the product Fejér kernel is at least $cRT$: $$F_R((k-k')/N)F_T((l-l')/N)\ge cRT.$$ Use [\[eq:native-caustic-Weyl-probability\]](#eq:native-caustic-Weyl-probability){reference-type="eqref" reference="eq:native-caustic-Weyl-probability"}; the symplectic convention only permutes the dual label coordinates and signs. The exact Fourier identity for this positive kernel implies $$\begin{split}
 \sum_{\substack{|v_{\rm dual,1}|<R\\|v_{\rm dual,2}|<T}}
         |k_N(v)|^2
 &\ge\sum_{u,u'} |b_N(u)|^2 |b_N(u')|^2\,
       F_R((k-k')/N)F_T((l-l')/N)\\
 &\ge c_\tau RT/N\ \ge\ c_\tau\sqrt N .
 \end{split}$$ The first inequality uses the Fejér Fourier weights in $[0,1]$ and the fact that the frequency support does not wrap. The box has $O(N^{3/2})$ labels, so Hölder proves the $p$-power lower for $2\le p<3$. Deletion of a ball of radius $N^\beta$ removes at most $O(N^{2\beta})=o(\sqrt N)$ from the full squared sum because the individual weights are bounded by one. ◻
:::

The limiting classical law thus has a sharp summability threshold, while the finite quantum caustic produces at least a Planck-scale square-root growth of the squared Hilbert--Schmidt norm. Neither this obstruction nor the classical upper summability for $p>3$ is a lower bound on signed marker traces with intervening dynamics. A quantum upper bound at every $p>3$ requires independent uniform oscillatory estimates, including macroscopic modular shifts; it is not supplied by pointwise semiclassical convergence.

::: corollary
[]{#cor:native-caustic-quantum-critical-log label="cor:native-caustic-quantum-critical-log"} The lower in Theorem [\[thm:native-caustic-Planck-schatten-lower\]](#thm:native-caustic-Planck-schatten-lower){reference-type="ref" reference="thm:native-caustic-Planck-schatten-lower"} has the scale-uniform refinement $$\sum_{\substack{|v_{\rm dual,1}|\le c_0s\\
                    |v_{\rm dual,2}|\le c_0s^2}}
                         |k_N(v)|^2\ge c_\tau s,
                 \qquad s_0\le s\le\sqrt N ,$$ where $s_0$ is fixed and sufficiently large. Consequently $\|J_N\|_{S_3}^3\ge c_\tau\log N$. This critical lower remains valid after deletion of a whole ordinary label ball of radius $N^\beta$ for every fixed $\beta<1/4$.
:::

::: proof
*Proof.* Repeat the preceding localization at the intermediate scale $\chi_s(q)=\sum_j\chi(s(q-j))$. Its Fourier support has radius $s$, and its Fourier $\ell^1$ norm is uniformly bounded. Its derivative moments are now bounded by $C_{m,r}s^{2r-2m-1}$, and its modulus is bounded below in a strip of width $c/s$. With $g_{N,s}=\chi_s f_N$, equation [\[eq:native-caustic-eikonal-flat-line\]](#eq:native-caustic-eikonal-flat-line){reference-type="eqref" reference="eq:native-caustic-eikonal-flat-line"} gives $$\begin{aligned}
 \|g_{N,s}\|_2^2&\ge c_\tau/s,\\
 \|\partial_qg_{N,s}\|_2^2&\le C_\tau(s+N^2/s^3)\le C'_\tau N^2/s^3,\\
 \|\partial_pg_{N,s}\|_2^2&\le C_\tau(s^{-1}+N^2/s^5)
                                      \le C'_\tau N^2/s^5.
\end{aligned}$$ Parseval captures mass $c_\tau/s$ in the rectangle $|k|\le LN/s,\ |l|\le LN/s^2$, and after undoing the convolution the mass lower holds on the enlarged rectangle $|k|\le(L+1)N/s,\ |l|\le LN/s^2$, since $s\le N/s$. Choose the fixed $s_0$ large enough that this rectangle lies wholly in the centered Fourier box of radius $N/4$. Uniform integration by parts for noncentral aliases costs at most $O_A(N^{1-A})$ in its coefficient $\ell^2$ norm; the global WKB error is $O(N^{-1})$. Both errors are $o(s^{-1/2})$ uniformly for $s\le\sqrt N$. Thus the exact coefficient probability retains mass at least $c_\tau/s$ there. In the positive discrete Fejér identity [\[eq:native-caustic-Weyl-probability\]](#eq:native-caustic-Weyl-probability){reference-type="eqref" reference="eq:native-caustic-Weyl-probability"}, use widths $\lfloor c_0s\rfloor,\lfloor c_0s^2\rfloor$ dual to the two coefficient coordinates. The product kernel is bounded below by $c s^3$ on differences of this probability box divided by $N$, proving the scale-uniform bound.

For the endpoint use $s_j=2^j$, $j_0\le j\le J=\lfloor\tfrac12\log_2N\rfloor$, with fixed $j_0$ large enough. Let $C_j$ be the nested dual boxes in the statement and treat $C_{j_0}$ as the initial shell. Denote the squared sum on shell $C_i\setminus C_{i-1}$, or on the initial shell, by $A_i$, retaining only the labels not deleted, and set $a_i=2^{-i}A_i$. The cumulative bound just proved states $$\sum_{i=j_0}^j 2^{-(j-i)}a_i\ge c_\tau .$$ In the undeleted case this holds at all the scales. Deleting a ball of radius $N^\beta$ costs at most $CN^{2\beta}$ in the squared sum; thus the displayed inequality, with half its constant, still holds for every $j\ge\max(j_0,\lceil\log_2(2CN^{2\beta}/c_\tau)\rceil)$. Since $2\beta<1/2$, there are at least $c_\beta\log N$ such scales. Sum over them and exchange the finite sums. The geometric series bound implies $\sum_i a_i\ge c_\beta\log N$. Each shell has at most $C2^{3i}$ labels, including the initial shell. Its cubic power sum is therefore at least $A_i^{3/2}/\sqrt{C2^{3i}}\ge c a_i^{3/2}$ by Hölder. With $O(\log N)$ shells, Jensen yields $$\sum_i a_i^{3/2}
       \ge \frac{(\sum_i a_i)^{3/2}}{\sqrt{J-j_0+1}}
       \ge c_\beta\log N.$$ This proves the critical lower and its growing-deletion extension. ◻
:::
