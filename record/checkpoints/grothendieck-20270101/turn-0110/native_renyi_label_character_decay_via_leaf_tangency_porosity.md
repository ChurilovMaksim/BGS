# Polynomial characteristic decay for the native Rényi derivative label probability

**Scope.** Strengthens the matched Rényi pressure label law \(p_r\) of `native_entropy_renyi_matched_annular_label_law.md` from a fixed characteristic gap to power smallness outside its natural radius r. It solves the earlier classical label-distribution flatness issue without a Lie convolution argument. It is not extraction of this law from genuine closed holonomies.

## 1. Statement

Use the actual native stable Stieltjes derivative ν, positive bandlimited Schwartz Φ_r, correlation exponent d₂<1, δ₂=1−d₂, and normalized symmetric label law

```math
p_r(k)=\frac{|\widehat\nu(k)|^2\widehat\Phi(rk)}
 {\langle\nu,\Phi_r*\nu\rangle}.
```

As in the pressure source, the denominator is \(\asymp r^{-\delta_2}\), the support is |k|≤C/r, and \(|\widehat u(k)|²\ge c r^{1+d_2}p_r(k)\) for k≠0. We prove that for some c₁>0, uniformly every torus translation x with |x|≥Cr,

```math
0\le \widehat p_r(x)\le C(r/|x|)^{c_1}.\tag{1}
```

Removing the k=0 atom changes the right side by at most O(r^{δ₂}), so the same power conclusion (with exponent decreased if necessary) holds for the absolute characteristic of that renormalized law. For \(r=N^{-\beta}\), \(1/2<\beta<1/(1+d_2)\), choose \(0<\zeta<\beta-1/2\). The finite residue characteristic is now polynomially small outside a centered box of label radius \(R=N^{1-\beta+\zeta}=o(\sqrt N)\), while the scalar intensity scale \(r^{1+d_2}\gg N^{-1}\). This satisfies the **classical weight/characteristic** side of the revised exact graph criterion.

## 2. Analytic transverse variations along the actual true stable leaves

Let m(z) be the true stable slope in the fixed real eigenbasis, as in the actual pointwise mixed theorem. Its C¹ regularity, uniformly bounded near-linear cone, and actual \(\widehat m(1,0),\widehat m(0,1)\ne0\) were proved there. We now use one additional regularity fact which follows from the same contraction: Dm is uniformly analytic **along each true stable plaque**, not claimed analytic in arbitrary transverse directions.

Indeed the stable inverse graph transform is \(m(z)=G_z(m(Fz))\), with analytic \(G_z(s)=(a(z)s-c(z))/(d(z)-b(z)s)\) on a uniform small slope neighborhood and \(|\partial_sG_z|\le\lambda^{-2}+O(\tau)\), \(\|DF(z)\|\le\lambda+O(\tau)\) in the adapted coordinate norm. A true stable plaque has a uniformly analytic local parameterization on a fixed smaller complex interval, with F^j contracting that complex plaque uniformly; this is the already used actual analytic leaf graph transform, justified by the analytic small perturbation of L. The slope along each such plaque is its actual tangent and hence analytic there. Shrinking the complex interval uniformly if needed, all analytic coefficients in

```math
 Dm(z)=\partial_z G_z(m(Fz))
 +\partial_sG_z(m(Fz))\,Dm(Fz)\,DF(z)
```

extend holomorphically along that plaque, and the product norm of the second factor and DF is bounded by a fixed θ<1 (the real bound is near λ^-1<1, extension is uniform on the smaller complex plaques). Iterating yields an analytic series with uniformly geometrically summable terms. On real plaques it equals the actual continuous derivative Dm by the C¹ graph-transform proof; this proves the claimed leafwise analyticity, with uniform complex bounds. The stable-geometry compactness also gives continuity of these holomorphic restrictions on smaller complex intervals from continuity on real plaques and uniform analytic bounds (or directly from the uniformly convergent series).

For any fixed unit physical translation direction v, \(v\cdot Dm\) cannot be identically zero on an open segment of any true stable plaque: actual analyticity continues it along that full leaf, which is dense by conjugacy to the linear irrational stable line; continuity then gives zero globally, contradicted by the two actual m Fourier modes. By changing from m to the ordinary affine stable graph slope M(z), a smooth strictly monotone change in the fixed cone, the same statement holds for \(v\cdot DM\).

Choose affine graph boxes with coordinate x transverse and y along the stable cone, so the stable graphs \(x=f_t(y)\) are labeled here by their *physical* intercept t on a fixed horizontal reference (not the Stieltjes h-coordinate). Since M is C¹, the ODE \(f'_t=M(f_t,y)\) gives C¹ dependence on t with \(0<c\le\partial_t f_t\le C\) on fixed smaller boxes. The variational equation

```math
(\partial_t f_t)'(y)=
 (\partial_x M)(f_t(y),y)\,\partial_t f_t(y)
```

and the uniform analytic bound on DM along each true plaque prove that \(\partial_t f_t(y)\) is uniformly analytic in y (exponential of the integral of a holomorphic coefficient). It is continuous in t in the uniform topology on smaller complex strips. Thus the stable leaf graphs are a C¹ family in t into holomorphic functions on smaller intervals, with the displayed derivative. This follows by the fundamental theorem of calculus on real t and continuation of the uniformly analytic derivative on smaller complex intervals; no higher transverse regularity is used.

## 3. Uniform finite type for shifted graph differences

For a torus shift x with representative (x_1,x_2) write \(\rho=\min(|x|,c_*)\) for any fixed sufficiently small positive c_* (the distinction from |x| is only a constant at macro shifts). Consider an original stable graph shifted by −x, locally written \(g(y)=f_t(y+x_2)-x_1\) in the compatible lifted coordinate system. Compare with a target true stable graph \(f_{t'}(y)\) in the same box. We need only pairs which come within \(C\rho\) of each other somewhere on a fixed smaller interval; all other pairs cannot contribute to the near-diagonal cross estimates. At small x these have \(|t'-t|\le C'\rho\) by bounded stable holonomy and graph slopes. At macro x the graph boxes may be different, but a finite uniformly controlled cover suffices at both the original and shifted positions.

The relevant normalized differences \((g-f_{t'})/\rho\) form a uniformly bounded precompact analytic family on fixed smaller complex intervals. For macro x away from zero this is immediate from the stable graph analyticity and compactness. No limit in this macro family is identically zero: two true stable graph segments coinciding after a nonzero torus translation would, by analytic continuation of the two stable leaves in their global lifted leaf parameters, give a translated true stable leaf equal to the other full leaf. The leaf is dense, so m would be invariant under that translation globally, contradicted by the fixed m Fourier modes. This remains true for subtracting any constant horizontal offset of size \(c\rho\), since the effective torus translation is still nonzero.

For x→0 let \(v=\lim x/|x|\), and take a convergent subsequence of \((t'-t)/|x|\) to σ. The C¹ transverse variation proved above yields the limiting normalized analytic function

```math
D_0(y)=v_2 f'_t(y)-v_1-\sigma\,\partial_t f_t(y).
```

If it were identically zero, differentiate along y and use both the graph ODE and its variational equation. We get
\(v_2(\partial_xM\,f'_t+\partial_yM)
=(v_2 f'_t-v_1)\partial_xM\), i.e. \(v\cdot DM=0\) along the true plaque, impossible by §2. Subtracting a constant of magnitude ≤c from D_0 replaces v_1 by v_1 plus that constant; with c<1/2 this direction remains nonzero, and the same contradiction applies. Thus the normalized analytic family, also after sufficiently small level subtraction, has no identically zero limit.

Standard elementary compactness consequences for analytic functions now give two constants M,C uniformly:
1. At every point of the smaller real interval some derivative of order ≤M of the normalized difference has magnitude ≥c>0. Otherwise a limit analytic function would have all derivatives zero at a limit point.
2. On any fixed interior real interval each small level \(|z|\le c\rho\) of \(g-f_{t'}\) has at most C real roots, counting multiplicity. Indeed an analytic family precompact holomorphically with no identically-zero limit has locally bounded zero counts on compact interior sets (choose small complex disks around the finitely many zeros of a subsequential limit and use Rouché, outside which the limit is separated from zero).

All chart margins, parameter families and constants are fixed. In the small-shift argument \(|t'-t|\le C\rho\) is guaranteed for near encounters; the normalization is not applied to unrelated distant plaques.

## 4. A quantitative small tangency fraction on every stable leaf

Fix t and shift x, and on any relevant small local interval let \(t'(y)\) be the physical reference intercept of the true stable plaque passing through \(g(y)\). The graph flow coordinates are C¹ with uniform invertibility in t; \(t'(y)\) is C¹. At each y_0 set \(D(y)=g(y)-f_{t'(y_0)}(y)\), so D(y_0)=0. On any interval I centered y_0 of sufficiently small radius L, the finite-type property for D/ρ from §3 implies

```math
\sup_I|D'|\ge c\rho L^{M-1},
```

and there is a subinterval J⊂I of length ≥cL on which \(|D'|\ge c\sup_I|D'|\). To justify both facts uniformly, Taylor expand D' about y_0 through degree M−1. Some polynomial coefficient has magnitude ≥cρ, because D(y_0)=0 and the finite nonzero derivative is of order 1..M. Norm equivalence for polynomials of fixed degree on the rescaled interval gives sup ≥cρ L^{M−1}; the analytic remainder is O(ρ L^M). A polynomial of fixed degree has a subinterval of fixed relative length where its modulus is at least a fixed fraction of its sup: e.g. use Markov's derivative bound on the rescaled interval and a point of maximum. Taking L uniformly small makes the remainder negligible in both statements.

Since D(y_0)=0, \(\sup_I|D|\le2L\sup_I|D'|\). Bounded inverse graph holonomy gives \(|t'(y)-t'(y_0)|\le C|D(y)|\). The y-graph slopes are uniformly Lipschitz in this reference parameter by §2. Consequently on J,

```math
|g'(y)-f'_{t'(y)}(y)|
 \ge |D'(y)|-C|D(y)|
 \ge c'\rho L^{M-1}
```

for uniformly small L. This is the actual slope mismatch between the original and shifted point, up to a smooth nonvanishing convention factor.

Thus the set with \(|m(z)-m(z-x)|\le\eta\rho\) along any such original stable plaque has a fixed-relative-length hole in every interval of size \(L\ge C\eta^{1/(M-1)}\); take M≥2 by inflation if needed. A simple finite subdivision argument gives a power leaf-length bound. Partition each interval into a fixed number q of equal children, with q so large that one complete child lies inside every such relative hole; that child contains no bad point. Iterate until the minimum scale. At most (q−1)^j children remain after j levels, so remaining length is ≤C((q−1)/q)^j. Therefore

```math
\operatorname{length}_{W^s}\{z:\ |m(z)-m(z-x)|\le\eta\rho\}
 \le C\eta^\gamma\tag{2}
```

on fixed local plaques, with some γ>0 uniform over t and x. A finite local subdivision handles all chart transitions. This argument avoids assuming differentiability of m in arbitrary directions beyond C¹.

## 5. Cross smoothing and characteristic power decay

Write \(B(r)=\langle\nu,\Phi_r*\nu\rangle\asymp r^{-\delta_2}\). The cross correlation \(C_x(r)=\langle\tau_x\nu,\Phi_r*\nu\rangle\) is nonnegative. Assume \(\rho=|x|\) is small (replace by fixed comparable c_* in the macro case). Restrict the original ν to the bad slope region of (2), obtaining ν_bad. The correlation energy of this restriction satisfies

```math
\langle\nu_{\rm bad},\Phi_r*\nu_{\rm bad}\rangle
 \le C\eta^\gamma r^{-\delta_2}+\text{rapidly negligible tails}.\tag{3}
```

Indeed in each graph box \(\nu=dt\,dy\) in structural transverse coordinates; the ν-mass of a physical a-ball about z is at most \(Ca\) times the conditional transverse μ_0^u-mass in reference radius Ca. This latter bound is independent of the y-coordinate along its fixed stable plaque, by uniform bounded holonomy. Integrate over its bad y-set of length ≤Cη^γ, then over t, and use the exact matched conditional correlation \(\int \mu_0^u(B(t,a))d\mu_0^u(t)\lesssim a^{d_2}\). The dyadic positive kernel estimate gives (3); restricting the inner measure to ν_bad can only lower this integral. For the polynomial scales η used below, all nonlocal kernel tails are negligible. Positive definiteness of Φ_r (nonnegative Fourier multiplier) and Cauchy–Schwarz bound the bad cross contribution by \(C\eta^{\gamma/2}r^{-\delta_2}\).

For the good region use dyadic ball-kernel envelopes at radius a. If \(a\le c\eta\rho\), then at nearby original/translated graph points in the good region the aligned graph derivative difference has magnitude ≥cηρ: replacing the nearby comparison point by the aligned one changes its m by O(a) from the global C¹ bound. For each candidate plaque pair the subset with \(|g-f_{t'}|\le Ca\) and this derivative bound has y-length ≤\(C a/(\eta\rho)\): one-dimensional coarea and the uniform level crossing count from §3 give exactly this bound even when the sign alternates. The second graph parameter must also be within O(a), so the product leaf length is ≤\(C a²/(\eta\rho)\). Dividing by a² for the ball kernel, then integrating the plausible transverse t,t' masses, gives \(C\eta^{-1}\rho^{d_2-1}\), since near pairs have transverse reference distance O(ρ) in the small-shift case and the matched conditional correlation (3 of the pressure note) applies. For macro shifts the uniform finite mass bound gives the same estimate with fixed ρ.

For dyadic radii \(a\ge c\eta\rho\) use the coarse cross bound \(C a^{-\delta_2}\): dominate their ball kernel by a fixed dilate of a positive definite nonnegative smooth scaling kernel and apply Cauchy–Schwarz and (4) of the pressure note. The envelope's rapid dyadic coefficient decay then gives a contribution at most \(C_M r^{-\delta_2}(r/(\eta\rho))^M\) when the ratio is small; chart and torus tails are treated as before. Dividing by B(r) yields

```math
0\le \frac{C_x(r)}{B(r)}
 \le C\left[\eta^{\gamma/2}
 +\eta^{-1}(r/\rho)^{\delta_2}
 +(r/(\eta\rho))^M\right].\tag{4}
```

Take \(\eta=(r/\rho)^{\delta_2/2}\) (for bounded ratios the trivial upper bound one suffices). Every term on the right is a positive power of r/ρ, since 0<δ₂<1. The characteristic identity from the pressure note now proves (1).

## 6. Quantum meaning and limitation

This improves the *classical* graph hypotheses all the way to polynomial characteristic smallness, and avoids any unproved Lie convolution transfer. The earlier entropy-derived derivative intensity (9 of the pressure note) provides the required weight w_N, while (1) provides η_N=N^-c and a box of radius R=o√N. The conditional exact clock-routed rank-two criterion from the earlier graph note can therefore use this law **if** it is realized as an actually observed broad additive covariance with the specified low-defect budgets. The true open connection generator has ordinary-Weyl HS approximation and retains fractional annular mass beyond √N, but this alone neither proves domination by the entire p_r law nor converts closed real Wilson rectangle invariance into the open connection observable. Full native Half / J₂ / BGS remain open.
