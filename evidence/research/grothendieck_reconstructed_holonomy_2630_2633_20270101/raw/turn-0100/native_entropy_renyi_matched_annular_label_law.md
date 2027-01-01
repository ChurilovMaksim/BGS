# Matched Rényi pressure scale and a native high-label probability with a fixed characteristic gap

**Scope.** This strengthens the entropy fractional annulus theorem by replacing the one-sided typical-dimension growth with a matched correlation (Rényi-2) scale. It constructs a normalized *classical* high-label probability dominated by the actual scalar displacement Fourier weights, with polynomial mass at a beyond-√N radius and a uniform characteristic gap outside the corresponding small disk. It does not claim that genuine pulse operators provide this additive probability as an observed covariance, nor that its characteristic is already small enough for the final graph criterion.

## 1. Conditional correlation exponent from a stopped Gibbs partition

Let F be the literal smooth area-preserving Anosov map, H its topological entropy, μ* its maximal-entropy measure, and \(\phi=\log J^uF\) in the actual adapted metric (positive, Hölder). Let \(\mathcal P(t)=P(t\phi)\). There is a unique \(d_2>0\) defined by

```math
\mathcal P(d_2)=2H .
```

Since \(\mathcal P(0)=H,\mathcal P'(0)=\chi_*\), convexity gives \(d_2\le H/\chi_*=d<1\). Positivity of φ gives existence/uniqueness. Put \(\delta_2=1-d_2>0\).

We use the usual Markov coding and Gibbs cylinder rule already maintained in the project for the actual Anosov map (see TRACE1303 geometric Gibbs pressure and bounded distortion, and the weighted Markov boundary counting proofs). Here are the details of the additional stopping-cylinder calculation. On a local full unstable plaque within a proper small Markov rectangle, future cylinders \(I_w\) of length n partition the plaque up to endpoints, with

```math
|I_w|\asymp e^{-S_n\phi(z_w)},\qquad \mu_0^u(I_w)\asymp e^{-Hn},
\qquad m_{d_2}^u(I_w)\asymp
 e^{d_2 S_n\phi(z_w)-2Hn}.\tag{1}
```

The first is bounded unstable leaf distortion and the Markov property: the F^n image covers a full terminal plaque of uniformly bounded positive length (stable transverse holonomy compares all terminal plaque lengths). The second is the Gibbs law for potential zero, equivalently μ*=h^{-1}_*Leb, so its transverse coordinate is the linear h-coordinate. The third is a conditional Gibbs probability for potential \(d_2\phi\) on the same future plaque. No absolute continuity between the two equilibrium measures is assumed. To obtain such a probability for a given infinite past, condition finite Gibbs cylinders on its last M past symbols and pass to a weak subsequential limit on the compact allowed future shift. The usual Gibbs ratio formula gives (1) with constants independent of M and the chosen future word: changing the future changes the contribution of the past Birkhoff sum by a bounded geometric Hölder distortion. The limit therefore gives the same uniform future-cylinder bounds for any such past; for μ*, the actual conditional on almost every plaque is given by the same finite-past conditioning (and the conjugacy Lebesgue description also provides it directly). The proper graph charts may be restricted to full smaller cylinders to avoid boundary endpoints; finite coding multiplicity and endpoints cause no mass contribution to these nonatomic one-dimensional conditionals.

Stop at the first cylinder with physical length ≤r. Uniform expansion and the ratio of terminal plaque lengths imply every stopped interval has length between c r and r. Stopping times are uniformly O(log1/r), and these intervals form a disjoint partition of the plaque up to zero-mass endpoints. Equation (1) shows

```math
\sum_{I\ {\rm stopped}}\mu_0^u(I)^2
 \asymp r^{d_2}\sum_{I\ {\rm stopped}}m_{d_2}^u(I)
 \asymp r^{d_2}.\tag{2}
```

For any fixed subinterval containing a complete future cylinder the same lower bound holds with an interval-dependent positive constant by conditioning on that cylinder and then stopping its refinements. The uniform upper bound follows from the entire plaque calculation. Since stopped intervals have lengths comparable to r, a ball of radius r intersects only O(1) such intervals, and each interval lies in the r-ball of every point in it. Cauchy–Schwarz for adjacent interval masses and (2) give the matched conditional correlation integral

```math
\int \mu_0^u(B(t,r))\,d\mu_0^u(t)\asymp r^{d_2}.\tag{3}
```

For restrictions to a fixed smaller positive subinterval one uses a contained cylinder for the lower bound. Stable holonomy between uniformly transverse reference transversals is bi-Lipschitz in one dimension (the usual bounded-Jacobian absolute continuity), so (3) and its uniform upper extension hold on the transverse coordinates used in the stable Stieltjes graph charts.

## 2. Matched two-dimensional derivative energy

Recall the exact global positive directional derivative \(\nu=\ell(v_0)dz+\partial_{v_0}u\) of the native scalar \(u=\ell(h-Id)\) with ℓ annihilating the stable linear direction, and fixed transverse v₀. In a stable graph box x=f_t(y), \(\nu=dt dy\), with t the structural transverse coordinate. Use the same nonnegative bandlimited Schwartz Φ_r with nonnegative Fourier multiplier \(\widehat\Phi(rk)\in[0,1]\) as in the actual entropy annulus theorem.

For z=(f_t(y),y) in a smaller local box, uniform bounded stable holonomy and the uniform graph slopes show that the ν-mass of a small ball of radius r is at most \(Cr\) times the conditional transverse μ_0^u-mass of a reference interval of radius Cr about t; a matching lower bound with sufficiently small radius factors holds in an interior product box. Integrating against ν's t and y coordinates and using (3) yields

```math
B_{\rm tot}(r)=\langle\nu,\Phi_r*\nu\rangle\asymp r^{d_2-1}=r^{-\delta_2}.\tag{4}
```

The upper bound is obtained by a finite graph cover and dyadic Schwartz tails. The lower bound is obtained already within any fixed nonempty smaller graph box by restricting to a contained transverse cylinder, a fixed interior y-interval and the part of Φ_r strictly positive near zero. In fact if \(\nu_g\) is ν restricted to such an interior product subbox, then

```math
\langle\nu,\Phi_r*\nu_g\rangle\ge c_g r^{-\delta_2},\qquad
\langle\nu_g,\Phi_r*\nu_g\rangle\le C r^{-\delta_2}.\tag{5}
```

There is no typical-dimension epsilon loss here: the correlation dimension exponent comes from the exact tilted-pressure stop count, not a pointwise good set.

## 3. Uniform characteristic gap using the actual shifted stable slope

Use the verified actual C¹ stable tangent slope m and its finite nonzero Fourier coefficients at (1,0),(0,1) from the pointwise mixed-displacement theorem. For each small nonzero shift x, choose a fixed smaller box where the original and x-shifted stable slopes differ with constant sign by ≥c|x|. For a macro x away from zero choose a box with a uniform positive gap by nontranslation symmetry. There are finitely many such boxes covering the shift direction and macro parameters. Fix ν_g for each as in (5).

The cross-plaque proof in the pointwise theorem applies with a useful improvement: do not bound the plausible transverse t'-mass at each individual t by a typical exponent. Instead integrate the full transverse correlation mass in (3). For \(r\ll |x|\) the two plaque graph difference has signed derivative ≥c|x| throughout the close band. Two product leaf parameters at distance r must occupy total length O(r²/|x|), as proved before. The translated plausible reference coordinates are within O(|x|) of the original ones. Integrating their t,t' mass by (3) gives ≤C |x|^{d_2}; multiplying the per-pair bound \(C/|x|\) after smoothing gives \(C|x|^{-\delta_2}\). For dyadic ball radius a≥c|x| use the same local correlation mass at radius Ca, so the estimate remains true after the Schwartz sum. For macro x the per-pair constant angle bound gives O(1). Uniformly:

```math
|\langle\tau_x\nu,\Phi_r*\nu_g\rangle|
 \le C |x|^{-\delta_2},\qquad |x|\ge C_1 r,\tag{6}
```

where |x| is torus distance and constants at macro distances are absorbed. This integrates over the entire fixed positive box, no pointwise exact-dimensional bound is assumed.

Choose a sufficiently large fixed C₂ depending on the literal map so that \(|x|\ge C_2r\) makes the RHS of (6) at most half the lower bound in (5). The real phase-difference pairing satisfies

```math
\Re\sum_k\widehat\nu(k)\overline{\widehat{\nu_g}(k)}
 \widehat\Phi(rk)(1-e(k\cdot x))
 \ge c\,r^{-\delta_2}.
```

The sign convention on translation can switch x to −x and gives the same norm bound. Weighted Cauchy–Schwarz and (5) imply

```math
\sum_k|\widehat\nu(k)|²\widehat\Phi(rk)|1-e(k\cdot x)|²
 \ge c r^{-\delta_2}\qquad(|x|\ge C_2r).\tag{7}
```

Define the normalized positive raw label law \(p_r(k)=B_{\rm tot}(r)^{-1}|\widehat\nu(k)|²\widehat\Phi(rk)\). It is symmetric and supported |k|≤C/r. Its ordinary characteristic has the special nonnegative representation

```math
\widehat p_r(x)=\frac{\langle\tau_x\nu,\Phi_r*\nu\rangle}{B_{\rm tot}(r)}
 \in[0,1],
\qquad
\widehat p_r(x)\le 1-c_0\quad(|x|\ge C_2r).\tag{8}
```

Positivity of ν and Φ_r is essential to the lower sign. The upper deficit follows by expanding the squared phase multiplier in (7) and using the upper bound in (4). The atom at k=0 has weight O(r^{δ_2}); it can be removed and the rest renormalized, and the absolute characteristic bound outside the disk remains ≤1-c₀/2 for small r.

For k≠0 the derivative identity \(\widehat\nu(k)=2π i (k\cdot v_0)\widehat u(k)\) gives on this support \(|\widehat\nu(k)|²\le C r^{-2}|\widehat u(k)|²\). Thus the actual scalar Fourier weights dominate this probability law:

```math
|\widehat u(k)|²\ge c\,r^{1+d_2}p_r(k)\quad(k\ne0).\tag{9}
```

Take r=N^-β with \(1/2<β<1/(1+d_2)\). The support radius exceeds √N, its physical weight scale \(w_N=r^{1+d_2}\) exceeds N^-1 polynomially, and the large-character disk in finite position labels has radius O(Nr)=o(√N). The fixed characteristic gap and annular weight are now matched, rather than a lower bound divided by an uncontrolled larger total intensity.

## 4. Remaining distinctions

This result does not yet prove the absolute characteristic decays to zero outside that radius; it gives a fixed gap. A quantitative small-character refinement may be sought by splitting cross smoothing into near-tangent and transverse parts and controlling the former by a small leaf-length correlation fraction; the needed uniform tangency sublevel / crossing count at x→0 has not been used or proved here. Nor does an arbitrary convolution of p translate into additive Lie energy: the exact Weyl Lie bracket has a symplectic sine multiplier. Any such transfer needs separate controls.

Most importantly (9) is classical displacement intensity. The actual *open stable connection* ordinary-Weyl approximation can preserve its annular mass but near-invariance under true *closed* integer pulses does not by itself give additive connection energy. The exact clock-routed finite graph criterion is conditional on such genuine observation, with the specified low-defect and characteristic smallness budgets. No actual marginal F₂=o(N), uncompressed Half, J₂ closure, or weak Sine₂ is claimed.
