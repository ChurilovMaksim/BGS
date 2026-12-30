# Exact reciprocal two-height heat law, universal symmetric cone, and one bounded scalar detector for the full rooted spectral law

Let $U$ be a fixed unitary, $p_m=\mathrm{Tr}\,U^m$, and $P_t$ normalized circular unitary heat, $\mathbb E B_t=e^{-t/2}I$. For $A,B>0,\ T\ge0$, set
\[
 S_N(A,B;T,U)=\sum_{m\ge1}e^{-Am/N}P_{T+B/m}|p_m|^2(U),\quad
 d_{A,N}=4\sinh^2(A/(2N)),\quad H_N(A)=(1-e^{-A})/d_{A,N}. \tag{1}
\]
It is the full positive squared trace *before* taking the Brownian expectation, at deliberately marked clock-dependent times. The initial matrix may be the literal native one; no identification of these heat times with the original unheated propagator is made.

## 1. Off-diagonal reciprocity and classification of universal positive mixtures

For all $N\ge1$ and all $U$ the exact reciprocity is
\[
 S_N(A,B;T,U)+S_N(B,A;T,U)=H_N(A)+H_N(B). \tag{2}
\]
Indeed in the exact two-hole expansion from the preceding reciprocal-clock theorem, a nonconstant character occurs only at positive clocks $M>n$ with opposite signs and common Casimir $Mn/N$. Its first-sum coefficient, up to orientation, is $e^{-TMn/N}(e^{-(AM+Bn)/N}-e^{-(An+BM)/N})$. Interchanging $A,B$ negates it. Haar extraction and uniform convergence prove (2), and also the standard positivity cap $0\le S_N(A,B;T,U)\le H_N(A)+H_N(B)$. This is an exact heat family, not a compact-band unheated CUE estimate.

Fix a compact rectangle contained in $(0,\infty)^2$ and a finite positive measure $\sigma$ there, independent of dimension. For an unbounded sequence $N_j$ (in particular the original odd tower), the following are equivalent:
* for every $j$ sufficiently large and every $U\in U(N_j)$, $\int S_{N_j}(A,B;T,U)\,d\sigma$ is its Haar value;
* $\sigma$ is invariant under interchanging its two coordinates.
Here $T\ge0$ is any fixed finite shift. The sufficiency is (2). For necessity, let $L(x,y)=\int e^{-Ax-By}d\sigma(A,B)$. The exact coefficient test for each edge gives $L(M/N,n/N)=L(n/N,M/N)$. Edges are exactly those with positive clocks, $1\le M-n\le N-1$ and $M+n\ge N+1$: writing $d=M-n$, the two holes $i,i+d$ exist iff $\max(0,N-n-d)\le i\le\min(n-1,N-1-d)$, equivalent to these stated conditions. Thus along every unbounded dimension sequence the available pairs are dense in the open region $x>y>0,\ x-y<1,\ x+y>1$ by ordinary rounding within its strict margins. Compact support makes $L$ an entire function of its two complex variables (dominated Taylor expansions). The antisymmetrization vanishes on an open real rectangle in that region, hence identically by applying one-variable analytic uniqueness first in one and then the other coordinate. All mixed moments of $\sigma$ and its transpose agree by differentiation at the origin. Polynomials are dense on the containing compact square, so the measures coincide. The same proof holds for finite real signed $\sigma$ of compact positive support. Positivity identifies the allowed cone when filters are genuine positive mixtures. The condition concerns universality on the whole group, not just pointwise equality on an individual native start. A dimension-dependent mixing law need not satisfy this tower argument.

## 2. Bounded unheated representation of the off-diagonal defect

For the remainder take odd dimensions, sufficient for the native family. Let $\mathcal B_{B/2,N}$ be the genuine characteristic-polynomial Blaschke product at radius $e^{-B/(2N)}$, and $b_k$ its squared Taylor coefficients. Put $L_N(A,B)=\sum_k e^{-Ak/N}b_k$, initially evaluated at the unchanged $U$. The full fixed-height Green numerator relation in the preceding reciprocal-clock theorem gives exactly
\[
 S_N(A,B;0,U)=\frac{L_N(A,B)-e^{-B}}{d_{B,N}}+\frac{1-L_N(A,B)}{d_{A,N}}. \tag{3}
\]
To see this, multiply its eighth equation $P_{B/m}|p_m|^2=b_m/d_{B,N}+\sum_k\min(m,k)b_k$ by $x^m$, $x=e^{-A/N}$, and sum over $m\ge1$. The first sum subtracts exactly $b_0=e^{-B}$; the second uses $\sum_{m\ge1}x^m\min(m,k)=(1-x^k)/d_{A,N}$. Positive Tonelli is legitimate even with repeated eigenvalues. At $T>0$ the same holds with $P_T L_N$ by the heat semigroup. At $A=B$ the coefficient of $L_N$ is zero, giving the on-shell universal constant, not an identification theorem.

Writing $D(z)=\det(I-zU)$ gives the exact symmetric detector
\[
 L_N(A,B)=e^{-\min(A,B)}
 \int_{|z|=1}\left|\frac{D(e^{-|A-B|/(2N)}z)}
                            {D(e^{-(A+B)/(2N)}z)}\right|^2 |dz|/(2\pi). \tag{4}
\]
Indeed Parseval gives the angular mean of $|\mathcal B_{B/2,N}(e^{-A/(2N)}z)|^2$. For one eigenvalue the numerator factor is $|e^{-A/(2N)}z-e^{-B/(2N)}\bar u|^2$, which equals $e^{-\min(A,B)/N}|1-e^{-|A-B|/(2N)}zu|^2$ since $|zu|=1$. The denominator has the sum of heights. This proves (4), symmetric exactly, and yields (2) independently for odd dimensions.

Fix ONE $A>B>0$ for the rest. Write $l=(A-B)/2,\ h=(A+B)/2,\ h-l=B$, and $c_v(x)=2v/(v^2+4\pi^2x^2)$, of mass one. With $X$ the one uniform angular origin in turns, let $\Xi_N$ be the original spectrum unfolded at $X$ and periodically extended to the line with intensity one. Set
\[
 f(x)=\int_l^h c_v(x)\,dv=\log[(h^2+4\pi^2x^2)/(l^2+4\pi^2x^2)],\quad
 J_\Xi(s)=\int f(y+s)\,\Xi(dy),\quad Y_\Xi(s)=e^{-J_\Xi(s)}. \tag{5}
\]
Then precisely $L_N(A,B)=\mathbb E_X Y_{\Xi_N}(0)$, using $z=e(-X)$. In detail the periodization of $c_v$ on circumference $N$ has Fourier multipliers $N^{-1}e^{-v|m|/N}$. Integrate the constant mode $1$ over $[l,h]$ to obtain $B$ and integrate each nonzero mode to obtain in $J$ the term $2\operatorname{Re}\sum_{m\ge1}(e^{-lm/N}-e^{-hm/N})p_m z^m/m$. This yields exactly the logarithm in (4), with the negative sign in (5). Absolute convergence holds since $l>0$. In particular the detector is bounded by one; it uses only the genuine initial spectrum and no averaging over its eigenphases other than the original common origin. For any stationary limiting counting process of intensity at most one, (5) is a continuous field almost surely since $f(y+s)$ is dominated on compact $s$ by $C/(1+y^2)$. Along weak rooted convergence the expected products of finitely many $Y$ at shifts converge: truncate smoothly at large spatial radius, use bounded continuous Laplace tests, and remove the cutoffs by the uniform mean Cauchy tail. No count-square UI is needed.

## 3. One scalar per positive replica characterizes the entire weak law

Let $\Xi$ be any stationary locally finite target counting process of intensity $\le1$. For any finite rational shift list and positive integer multiplicities $k_j$ with odd sum $K$, form the deterministic positive block sum $W_N=\bigoplus_j(e^{2\pi i s_j/N}U_N)^{\oplus k_j}$ of odd size $D=KN$. The shifted copies share their **entire** spectrum, not independent samples. Use the single scalar
\[
 D^{-2} S_D(KA,KB;0,W_N).
\]
Its aspect ratio and original determinant radii are fixed; the multiplication by $K$ compensates for using dimension $D$. Then the full original common-origin point-process laws converge weakly to $\Xi$ if and only if for every such replica this scalar converges to the explicit number
\[
 \frac1{K^2}\left[(B^{-2}-A^{-2})\mathbb E\prod_j Y_\Xi(s_j)^{k_j}
             + A^{-2}-e^{-KB}B^{-2}\right]. \tag{6}
\]
For Sine$_2$ the expectation uses one common Sine configuration, equivalently its ordinary determinantal Laplace functional with potential $\sum_j k_j f(\cdot+s_j)$; it is not the Haar value for the whole replica. Formula (6) requires just one scalar weighted sum of positive trace squares per replica, not its complete clock profile, time averaging, signed or fractional powers, or control of arbitrarily long windows. Replication is a deterministic spectral probe, not a claim that the enlarged matrix is a native dynamical map.

Indeed by determinant multiplication the integrand in (4) for $W_N$ is exactly $\prod_j Y_{\Xi_N}(s_j)^{k_j}$ before averaging over the same origin. Here $d_{KA,D}=d_{A,N}$ and $d_{KB,D}=d_{B,N}$, so (3) after normalization by $D^2$ has the nonzero detector coefficient tending to $(B^{-2}-A^{-2})/K^2$. Together with (5) this proves necessity. For sufficiency, uniform exact first intensity ensures tightness. For any limiting rooted process $\Xi'$, (6) and the nonzero coefficient imply equality of every such odd-degree joint moment of $Y_{\Xi'}$ and $Y_\Xi$, discarding unused coordinates by taking a sublist. On $[0,1]^d$ these moments and mass one identify every joint law. For an even positive-degree monomial pick one positive index $i$, take out one factor $y_i$, and approximate it uniformly by polynomials in $y_i^2$ (approximate $\sqrt{x}$ on $[0,1]$). The remaining monomial has odd total degree, so all terms of the approximation are known. Usual uniform polynomial approximation then identifies the two vector laws. Since $Y>0$ almost surely, $-\log Y=J$ is determined as well; rational shifts determine the entire continuous-field law.

For explicit single-detector inversion, smooth the known field with $c_w$, $w>0$. The Cauchy convolution semigroup gives
\[
 H_w(s)=(c_w*J)(s)=\int_l^h R_{w+v}(s)\,dv,\qquad
 R_b(s)=\int c_b(y+s)\Xi(dy).
\]
Nonnegativity and finite intensity justify these integrals and make $H_w$ at fixed arguments measurable from the known field by truncated integration. For every fixed finite list of arguments, continuity in the positive radial variable follows by the common integrable envelope. Differentiate the displayed interval integral to get $\partial_w H_w=R_{w+h}-R_{w+l}$; derivatives are measurable by countable difference quotients. For $u=w+l$ telescope:
\[
 R_u(s)=R_{u+mB}(s)-\sum_{j=0}^{m-1}\partial_w H_{w+jB}(s).
\]
In this expression $\partial_w H_{w+jB}$ means the derivative in its radial argument evaluated there. One can replace the first term by $B^{-1}H_{w+mB}(s)$ with an $L^1$ error tending to zero. Indeed $\|\partial_b c_b\|_{L^1}\le C/b$ by scaling and elementary differentiation, so the bound is at most $C B/(u+mB)$ times the intensity by averaging over the width-$B$ radial interval. The two processes therefore have equal laws of their $R_u$ fields at every fixed $u>l$, jointly at rational spatial arguments. The known single Cauchy-width inversion of TRACE2419 (§2: semigroup to larger widths, analytic continuation to all smaller widths, then the $L^1$ approximate identity) gives equality of the original point-process laws. Thus every subsequential limit is $\Xi$.

This is a full reversible observable theorem, not a claim that the native scalar tests already match (6). In particular even (2) simultaneously for every $A,B,T$ holds for a rigid clock and a clustered matrix, and cannot be treated as unheated BGS. The linked computations and bounded formal kernels validate finite constituents only.

