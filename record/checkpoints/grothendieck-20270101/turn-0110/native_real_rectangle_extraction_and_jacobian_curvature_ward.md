# True real rectangle extraction and the distributional structural Jacobian curvature Ward

**Scope.** Gives an exact three-integer-loop identity for arbitrary projected real rectangles, a genuine finite-dimensional connection curvature distribution, and its weak semiclassical structural Jacobian limit. The classical full curvature is the singular maximal-entropy pullback measure minus area, not simply the linear divergence. Quantitative mesoscopic real rectangle evaluation and broad quantum curvature weight extraction remain open.

## 1. Exact real rectangle from the multiplicativity defect of three integer windings

In the actual scalar-free base chart y, write b=s_b−u_b, c=s_c−u_c by stable/unstable linear decomposition. Use the genuine relative S,T transports from the prior sources and exact lifts/deck covariance. Put \(S_b(y)=S(y+s_b,y)\), \(T_b(y)=T(y+u_b,y)\), \(H_b(y)=S_b(y)G_bT_b(y)^*\). Then

```math
\boxed{H_c(y)^*H_{b+c}(y)H_b(y)^*
 =\mathrm{phase}\,
 T(y+u_c,y)S(y+s_b+u_c,y+u_c)
 T(y+s_b+u_c,y+s_b)^*S(y+s_b,y)^*.}\tag{1}
```

This follows exactly by splitting \(S_{b+c}=S_c S_b(y+s_c)\) and \(T_{b+c}=T_b T_c(y+u_b)\) via same-leaf composition, and writing \(G_{b+c}=\mathrm{phase}\,G_cG_b\). Cancel S_c and T_b in the left product, and conjugate the two remaining shifted transports by \(G_c^*,G_b\) respectively. Since s_c−c=u_c and u_b+b=s_b, this gives the displayed bases. The right side is the real Wilson rectangle \(W_y(s_b,u_c)\) with independent stable and unstable projected sides. The large unwanted sides s_c,u_b have canceled *exactly*, not merely in estimates. Known projective phases disappear in adjoint/tensor channels. This is a direct refinement/explanation of the prior shifted-winding product formula, not a claim that arbitrary ordinary translations are observable.

Each projected integer lattice along a quadratic irrational eigenline is dense with polynomial approximation budget. Thus any prescribed stable and unstable real sides of polynomial size, with polynomial accuracy, can be obtained independently by b,c of polynomial size (choose the other integer coordinate large by the usual continued-fraction/quadratic irrational net). Same-leaf endpoint Lipschitz and all-base finite-size Hölder estimates for transported factors, as already established, allow approximation of the rectangle by these winding products to any desired fixed inverse power by increasing the label budget; the other two large components were removed before estimating. For example for size ≤N^C and target error N^-D, the approximate sides need only inverse-polynomial precision by the known relative base modulus, and the quadratic-irrational projected net supplies this. Therefore a near-invariance estimate uniform over the polynomial integer closed-loop library gives, with a factor three in the unitary telescope and the chosen negligible approximation error, the same near-invariance for these genuine real rectangles in the same fiber. No separate open S or T invariance follows.

## 2. Distributional full classical curvature is exactly the structural Jacobian measure

Use oriented symplectic physical coordinates (s,u) along the linear stable/unstable axes, with constant area normalization. Write \(h=(h_s,h_u)\), \(v=h-Id=(v_s,v_u)\). Both h-components are locally BV: h_u is constant on true stable plaques and monotone on a transverse direction, h_s similarly with unstable plaques. Their distributional gradients on each local graph chart are finite Stieltjes measures with bounded continuous slope coefficients. The affine subtraction v is periodic BV and continuous. This follows directly by one-dimensional Stieltjes differentiation along graph slices; transverse derivatives are finite measures because graph slopes are uniformly bounded. Thus all products of a continuous h-component with a derivative measure below are canonical.

Define the distributional planar Jacobian by

```math
J h=\partial_s(h_s\partial_u h_u)-\partial_u(h_s\partial_s h_u).
```

It is independent of the oriented local affine chart. In graph coordinates (x,y) with x transverse to stable leaves, y along them, let x=f_t(y), t=h_u. With the consistent fixed orientation, \(\partial_xh_u=\nu\) is the positive derivative measure \(dt\,dy\) on the graph, and \(\partial_yh_u=-f_t'(y)\nu\). The latter follows either by distributional differentiation of the graph Stieltjes parametrization or by integration by parts of the subgraph strips (h_u constant along each stable graph). Directly for compact test f, in a positively oriented (x,y) chart,

```math
\langle J h,f\rangle
=-\int h_s(\partial_x f)\,d(\partial_yh_u)
 +\int h_s(\partial_y f)\,d(\partial_xh_u)
=\int dt\,dy\,h_s(f_t(y),y)\frac{d}{dy}f(f_t(y),y).
```

Now integrate by parts on the true stable plaque in its y-coordinate. h_s restricted to that plaque is continuous strictly monotone (h sends the plaque to linear stable); it has its ordinary Stieltjes measure, so the last integral equals the integral of f against \(dt\,d h_s\) with the orientation sign. In (x,y) ordered as transverse/leaf, if the coordinate orientation is opposite to the original (h_s,h_u) orientation, this sign is exactly reversed on converting the Jacobian to oriented physical area. Therefore

```math
\boxed{J h=\mu_*=h^{-1}_*(dz)}\tag{2}
```

as a positive measure in the original oriented physical coordinates. Equivalently test in any true product box and change the two monotone h-coordinates separately; the resulting area is exactly the product \(dh_s\,dh_u\), so positivity/orientation do not depend on coordinate choices. The local statement patches globally. No ordinary a.e. determinant identity for a merely Hölder h is asserted. This is its distributional Jacobian, and it includes the singular measure.

Bilinearity of the displayed divergence definition gives

```math
J(h-Id)=J h-\partial_s h_s-\partial_u h_u+1,
\qquad \operatorname{div}v+Jv=J h-1.\tag{3}
```

Thus the two positive transverse Stieltjes measures entering the linear divergence need not simply add in the **full** curvature: their linear contribution cancels exactly against the bilinear distributional determinant, leaving the full pullback measure minus area.

In the actual physical modulation-first Weyl convention \(W(a,b)\psi(j)=e_N(a(j+b/2))\psi(j+b)\), physical Fourier labels have the ordinary product phase \(\exp(-\pi i\sigma(k,l)/N)\). The input translation generator has \(\ell_{e_s}=-2\pi u,\ \ell_{e_u}=2\pi s\). Thus the principal stable/unstable connection components described below are \(a_s=-2\pi v_u,\ a_u=2\pi v_s\). The corresponding classical scaled curvature is

```math
\frac1{2\pi}\big(\partial_s a_u-\partial_u a_s+
 (2\pi)^{-1}\{a_s,a_u\}_{\rm dist}\big)
 =\operatorname{div}v+Jv=\mu_*-dz,\tag{4}
```

where the bracket is the distributional bilinear planar Jacobian of the indicated continuous BV components and the Poisson convention is \(\{f,g\}=\partial_s f\partial_u g-\partial_u f\partial_s g\). An opposite simultaneous Weyl/translation orientation reverses the signed convention consistently. The physical sign in (4) agrees with the loop orientation (1).

## 3. Full singular Rényi curvature mass

Let \(d_2\) be the matched conditional correlation exponent from the pressure source `native_entropy_renyi_matched_annular_label_law.md`. Its counterpart on true stable plaques is the same: for an area-preserving surface map, log unstable expansion of the inverse is the original unstable log Jacobian composed with the inverse plus a bounded angle coboundary (determinant one and the stable/unstable angle formula). The pressure equation therefore gives the same d₂. Both conditional μ* laws have correlation integral comparable to r^{d₂}.

The physical true product chart between a fixed reference local unstable plaque and stable plaque is bi-Lipschitz: separately each leaf holonomy has bounded Jacobians in one dimension, hence Lipschitz in both directions; the joint upper bound follows by two-coordinate moves, and the inverse bound follows by the uniformly transverse cone estimate for the connecting local product point and the reverse holonomies. In these coordinates μ* is exactly the product of the two structural-coordinate conditional measures, since h maps the box to a linear product rectangle. It follows using comparable balls and rectangles that its full two-dimensional correlation integral satisfies

```math
\int\mu_*(B(z,r))\,d\mu_*(z)\asymp r^{2d_2},\qquad
\langle\mu_*,\Phi_r*\mu_*\rangle\asymp r^{-2\delta_2}.\tag{5}
```

Upper use a finite graph cover and dyadic tails, lower already in any fixed smaller product rectangle with positive conditional masses. This also follows from the stopping-cylinder counts on the two reference axes separately. The signed measure \(\mu_*-dz\) has Fourier coefficients of μ* at k≠0 and zero at k=0, so its same smoothed squared Fourier norm diverges as \(r^{-2\delta_2}\). In particular there is a fixed annular scale factor C large enough so

```math
\sum_{cK\le|k|\le CK}|\widehat{\mu_*}(k)|²\ge c' K^{2\delta_2},\qquad K\to\infty .
```

Choose the low cutoff small enough using the upper estimate at C'K of (5), and the main upper cutoff by the bandlimited kernel in (5). This is genuine all-scale singular Jacobian mass, not merely nonabsolute continuity. It is not a quantum curvature lower at growing scales.

## 4. Actual quantum curvature distribution and its relationship to true rectangles

Let \(\mathcal A_s(y)=i\partial_t S(y+t e_s,y)|_0\) and \(\mathcal A_u(y)=i\partial_t T(y+t e_u,y)|_0\), the actual bounded selfadjoint discounted input generators. The prior derivative source proves the stable principal \(a_s(z+y/N)=\ell_{e_s}(h(z+y/N)-(z+y/N))\); the unstable version follows identically with negative contracting dates and e_u. One direct principal check is to differentiate the telescoped classical relative map \(T_{-L^{\pm j}y/N}F^{\pm j}T_{y/N}\) along the contracting eigenline: the initial affine generator minus the final contracted one pulled back by F^{±j}; the latter converges to the corresponding linear coordinate of h by the conjugacy. Thus both connection principal signs are the same in their own translation conventions. Their actual ordinary-Weyl normalized-HS approximations through a smooth truncation \(J=.6\log_\lambda N\) have error O(N^-.6+o) uniformly physical base \(a=y/N\), by the already credited TRACE1303 weighted exact sine Egorov (see the stable connection source for formulas).

Define in the physical base variable a the scaled actual curvature distribution

```math
\mathcal C_N(a)=\frac1{2\pi}\left[
 \partial_{a_s}\mathcal A_u(Na)-\partial_{a_u}\mathcal A_s(Na)
 -iN[\mathcal A_s(Na),\mathcal A_u(Na)]\right].\tag{6}
```

The cross derivatives here are distributional, not pointwise differentiability claims. The sign of the commutator is fixed by the actual order \(W=T_u(y)S_s(y+u)T_u(y+s)^*S_s(y)^*\) from (1). For a smooth connection direct multiplication gives \(W-I=isu(\partial_{y_s}\mathcal A_u-\partial_{y_u}\mathcal A_s-i[\mathcal A_s,\mathcal A_u])+o(su)\).

Even for the actual continuous connections the same identity holds **as a weak infinitesimal rectangle limit for each fixed N** on taking s=u=t→0. Here is a justification avoiding transverse derivatives. Along each own leaf, the exact transport obeys the bounded continuous generator ODE, from same-leaf composition and its derivative at zero. Expanding its ordered exponential to second order gives the first-order integral of the generator, the second-order term \(-t² A(y)^2/2\), and o(t²) uniformly locally (by uniform continuity and boundedness for fixed N). Opposite sides have their second-order square terms cancel up to o(t²). Multiplying all four factors, the group commutator contribution is \(t²[\mathcal A_s,\mathcal A_u]+o(t²)\). The remaining first-order integral differences in the two base directions are precisely forward averaged finite differences. After integration against a smooth compact base test, dividing by t² gives their distributional curl by ordinary difference-quotient integration by parts. Multiplication by N when passing from winding base y to physical a gives (6). The same weak limit uses the principal logarithm: for fixed N the rectangle is \(I+o(t)\) uniformly locally by continuity, so \((W-I)^2/t²=o(1)\). Thus no unwarranted transverse smoothness assumption enters this weak Stokes identity. It is not a uniform N-dependent mesoscopic approximation.

Exact deck covariance of \(\mathcal A_s,\mathcal A_u\) in the physical base shift \(a\mapsto a+b/N\) shows that each raw a-Fourier coefficient with label k is a scalar times the corresponding ordinary Weyl \(W_{\bar k}\) (fixed symplectic relabel/unit alias phases as in the actual chart). This is simply diagonalization of ordinary Weyl conjugation by the integer deck. Their commutator coefficients are therefore exact Weyl sine convolutions, with raw a-Fourier orthogonality retained even when physical residues coincide.

## 5. Fixed-frequency weak quantum Jacobian Ward

For every fixed integer k, test (6) by \(e(-k\cdot a)\) times the centered ordinary Weyl test \(W_k^*\), with the consistent relabel. The normalized physical trace and Haar base Fourier coefficient converge to

```math
\widehat{\mu_*}(k)-1_{k=0}.\tag{7}
```

For linear derivatives this follows by base integration by parts and the ordinary-HS approximation of the two connections. For the commutator part, write the connections \(A_N=A_J+E_A,B_N=B_J+E_B\), with truncated ordinary symbols \(A_J,B_J\) and uniform normalized HS errors \(\epsilon_N=O(N^{-.6+o(1)})\). Cyclic trace bounds a single error against a fixed Weyl test by \(\|E_A\|_2\|[B_N,W_k]\|_2\) (and the analogous second term). The actual test commutator is ≤\(C(|k|/N)^b+O(\epsilon_N)\) via the ordinary symbol translation identity and global classical Hölder exponent b near one for its truncated symbols; equivalently the directly proved base modulus of the actual connection gives the same bound. The cross-error term is also bounded by \(2\epsilon_N^2\) against a unitary test. Thus after multiplying by N the errors are o(1). The uniform analytic fixed-support sine commutator and the smooth truncations yield the classical bracket on fixed output k: a raw contributing pair has l+m=k, so \(\sigma(l,m)=\sigma(l,k)\) is linear in l for fixed k. Cut high raw frequencies at \(N^{.61}\), whose omitted tails in the truncated smooth symbols are superpolynomial by fixed arbitrarily high Sobolev bounds. The scaled sine difference is \(O(N^{-2}|l|^3|k|^3)=o(1)\) on that support; Cauchy with the bounded symbol L² norms controls its whole convolution at fixed k. The limiting classical bracket coefficient is well-defined and equals the distributional bracket in (4): since \(u_s,u_u\) are continuous Hölder b>1/2 and BV, their smooth mollifications converge uniformly and their derivative measures converge weakly with bounded variation, so the divergence-of-product definition converges; alternatively use the absolutely convergent fixed-k Fourier sum \( \sum_l \sigma(l,k)\widehat a_s(l)\widehat a_u(k-l)\) by H^t regularity for some t>1/2. For the actual truncations, convergence in such H^t with t<b follows by interpolation of uniform Hölder (or the known discounted derivative estimates) and uniform convergence, or use smooth low-frequency mollification after the distributional formula. Combining (4) and the finite convention signs proves (7).

The per-coefficient commutator approximation errors can be made polynomially small for some growing k in the actual-vs-truncated Moyal expression, but the **classical** sine-to-Poisson replacement just justified at fixed k cannot be applied without new bounds at |k|≫√N. In that case high-high terms have \(\sigma(l,k)/N\) not small. No quantitative classical Jacobian annulus recovery in the actual quantum curvature is claimed by (7).

## 6. Boundary for the actual pulse criterion

Equation (1) supplies genuine real rectangles as tests under the true integer holonomy family; equation (6) identifies their weak infinitesimal curvature with the scaled connection expression; equations (2)–(5) show the limiting classical signed curvature is the singular maximal-entropy Jacobian measure with nontrivial matched Fourier mass. The order of limits in the actual weak Ward (7) is fixed k / infinitesimal rectangle at each N, then N→∞. To derive a full positive rank estimate for true half-clock survivors one needs actual mesoscopic rectangles at a quantitative aspect ratio, or an exact additive marker extracted from them, not the weak fixed-probe Ward alone. In particular a near-invariance bound \(\epsilon_N\) for each true rectangle cannot be divided by t² at arbitrarily small t without a controlled derivative/finite difference budget. The non-Abelian commutator term is essential: dropping it changes the classical limit from the Jacobian to the linear divergence, and the two singular transverse measures in the latter need not represent the full curvature by themselves. This result preserves that distinction.
