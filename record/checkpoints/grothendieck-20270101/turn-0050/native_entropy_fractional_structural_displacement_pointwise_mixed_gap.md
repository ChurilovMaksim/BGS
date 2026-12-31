# A uniform pointwise fractional mixed-displacement gap from entropy and shifted stable slopes

**Scope.** This strengthens the directional annulus companion from averaged to **pointwise** mixed translations of the actual structural displacement. It uses actual finite native tangent-field Fourier modes to handle arbitrarily imbalanced shifts. The conclusion is a scalar physical phase-symbol gap, not a quantum collective graph gap or a direct Half proof.

## 1. Statement

Use the notation of `native_entropy_fractional_structural_displacement_directional_annulus.md`: literal map F=LΦτ at τ=10^-80, hF=Lh, u=ℓ(h−Id) where ℓ annihilates the stable linear direction; μ*=h^{-1}_*Leb, positive exponent χ*, H=log λ, d=H/χ*<1, δ=1−d>0. The entropy deficit and actual nonstraight stable plaques are the same fixed native inputs as in that proof. There are fixed constants c>0 and α<2 such that for every x,y∈T²,

```math
\boxed{\|\Delta_x\Delta_y u\|_{L^2(\mathbb T^2)}^2
 \ge c\,\min(\operatorname{dist}(x,0),\operatorname{dist}(y,0))^\alpha.}\tag{1}
```

All shifts are modulo the physical torus. One may take α=2−δ/2 by lowering c and choosing the auxiliary exponents below. This is stronger near balanced small translations than a smooth symbol estimate of order four. It has no claimed uniformity as τ→0. It is an actual pointwise physical symbol; translating it into a finite-dimensional positive additive Weyl operator lower rank bound remains a separate problem.

## 2. New native slope transversality at every nontrivial translation

Write the actual stable line in the fixed real eigenbasis \((e_s,e_u)\) of L as span\((e_s+m(z)e_u)\). The stable graph slope m is periodic, O(τ), and C¹. For completeness use the exact graph transform over fixed F: if DF in this basis has entries a,b,c,d_1 and the target stable slope at Fz is s, its inverse graph slope is

```math
G_z(s)=\frac{a s-c}{d_1-b s}.
```

On a fixed small slope interval it preserves the interval, has derivative in s bounded by λ^-2+O(τ), and \|DF\| in the adapted coordinate norm is ≤λ+O(τ). Iterate m_{n+1}(z)=G_z(m_n(Fz)) starting at zero. The slopes converge uniformly geometrically. The differentiated recursion gives a uniform derivative bound because \((λ^{-2}+O(τ))(\lambda+O(τ))<1\). Comparing consecutive differentiated recursions, their difference is at most that same contraction factor times the previous derivative difference plus a bounded constant times the geometrically decaying slope difference; the G_z derivatives are smooth and uniformly bounded in this fixed interval. Thus the derivatives converge uniformly and m is C¹. This proof asserts no C¹ regularity of h.

In this basis write \(DF(z)=\operatorname{diag}(\lambda^{-1},\lambda)(I+\tau A(z)+O(\tau^2))\), \(A\) the matrix of \(DX_g\). The exact slope recursion gives

```math
m(z)=\lambda^{-2}m(Fz)-\tau A_{21}(z)+O(\tau^2),
\qquad
m(z)=\tau m_1(z)+O(\tau^2),\quad
m_1(z)=-\sum_{j\ge0}\lambda^{-2j}A_{21}(L^jz).\tag{2}
```

The second remainder follows by summing the first uniformly and replacing F^j z by L^j z in the A term: the lift distance ≤Cτ λ^j and Lipschitz A give summed error ≤Cτ² Σ λ^-j. These literal constants can conservatively be bounded by 10^30 before τ²: the finite symbol bounds on X_g and its derivatives through fixed order three, the adapted-coordinate change and geometric sums cost far less (see the companion native rail coefficient proof). In particular this remainder is small compared even with 10^-5 τ in the literal model.

The `(2,1)` entry of DX_g in this basis has Fourier coefficient at k equal to a fixed nonzero constant times \((k\cdot e_s)^2\widehat g(k)\), by the Hamiltonian Hessian formula and the symplectic covector annihilating e_s. Both k=(1,0) and k=(0,1) have actual nonzero g coefficients (respectively real part 1/20, and phase of modulus 1/200), and each orbit under \(L^{\mathsf T}\) meets the finite support of g only at that k; this is the already checked orbit-isolation in the rail proof. Their leading coefficients in (2) are nonzero and of magnitude >10^-5 (fixed normalized eigenvectors, direct bounds on the displayed nonzero constants). Thus

```math
\widehat m(1,0)\ne0,\qquad \widehat m(0,1)\ne0.\tag{3}
```

For any nonzero torus translation \(\zeta\), (3) implies \(m(\cdot)-m(\cdot-\zeta)\) is not identically zero. For any unit direction v, (3) and C¹ regularity give \(v\cdot\nabla m\) not identically zero. For small nonzero \(\zeta\), choose a box where the directional derivative of m along \(\zeta/|\zeta|\) is separated from zero; by uniform continuity of the derivative, \(m(z)-m(z-\zeta)\) has constant sign and magnitude ≥c|\zeta| throughout a smaller box. For translations in a compact set away from zero choose a box with a constant positive gap instead. These can be selected from a finite library by compactness, including a finite cover of the direction circle and a compact region of torus translations away from zero.

We also need an additional independently specified direction v to be uniformly transverse to the original stable line on the chosen box. In each open mismatch box, the actual stable slope takes at least three distinct values: no open region has constant stable slope, since that would produce a straight local analytic stable segment, ruled out by the literal nonstraight-plaque theorem. Shrink around three such points; any single direction v excludes at most one by near tangency. Taking finite subcovers gives uniform constants and finitely many boxes for every pair (direction v, small shift direction or macro shift parameter). Select in each smaller box a fixed good measure ν_g as in the annulus proof, away from chart boundaries. The gap persists for translated parameter \(\zeta+e\) whenever \(|e|\le c_0|\zeta|\) in the small regime (by C¹ Lipschitz m), or \(|e|\le c_0\) in the macro regime. All constants depend on the literal map but are fixed before the small scales.

## 3. Shared good measures and cross-plaque smoothing

Recall the actual positive derivative measure \(\nu=\ell(v_0)dz+\partial_{v_0}u\), for the fixed transverse v₀. In stable graph coordinates x=f_t(y), it is exactly \(dt\,dy\), where t=ℓh labels stable plaques. For each of the finitely many chosen boxes let ν_g≤ν be its good restriction. The earlier conditional dimension d and bounded stable holonomy give:
- total mass of ν_g is positive;
- its support is coverable at scale a by \(C a^{-1-d-\varepsilon}\) balls;
- for \(z\in{\rm supp}\nu_g\), \(\nu(B(z,a))\le C a^{1+d-\varepsilon}\);
- full transverse t-mass of stable plaques meeting a physical reference-transversal interval of radius a about a good center is \(\le C a^{d-\varepsilon}\).

The exponent ε is fixed arbitrarily small. Let Φ_r be the nonnegative bandlimited Schwartz smoothing kernel of the annulus proof (\(\widehat\Phi(rk)\in[0,1]\), supported \(|k|\le C/r\)). As there,

```math
B=\langle\nu,\Phi_r*\nu_g\rangle\ge c r^{-δ+\varepsilon},\qquad
B_g=\langle\nu_g,\Phi_r*\nu_g\rangle\le C r^{-δ-\varepsilon}.\tag{4}
```

Suppose the box chosen for ν_g has the constant-sign slope gap for \(\zeta\) from §2. For \(r\ll|\zeta|\) small, the cross-translate pairing satisfies

```math
|\langle\tau_\zeta\nu,\Phi_r*\nu_g\rangle|
 \le C |\zeta|^{-δ-\varepsilon}.\tag{5}
```

For macro ζ away from zero the right side is a fixed C. Here \(\tau_\zeta\nu\) is the measure translated by ζ; Fourier signs can be reversed by replacing ζ with −ζ and choosing the corresponding mismatch box. The construction in §2 in fact also gives the needed gap for both ±ζ for small ζ. For macro ζ with a chosen sign we will use a one-sided complex high-pass pairing below, so simultaneous gaps at ±ζ are not required.

Proof of (5). First bound the ball kernel \(a^{-2}1_{|\cdot|\le a}\), a sufficiently small fixed multiple of |ζ|. Parametrize an original good stable plaque and a translated stable plaque by their common transverse affine chart y-coordinate. Their x-graph difference at aligned y-coordinates has derivative of fixed sign and magnitude ≥c|ζ| whenever the difference is at most C a. Indeed the compared physical points differ by ζ+O(a), the slope gap from §2 persists there, and conversion from m to graph slope is a smooth strictly monotone change in the fixed cone. Therefore the y-set of graph difference at most Ca has length \(O(a/|\zeta|)\): a differentiable function whose derivative has the same strictly positive sign throughout that band can cross the band at most once on its full local interval (the negative case is identical). The two y-coordinates of points within distance a must be aligned to within O(a), so the total product y-length is \(O(a^2/|\zeta|)\). The ball kernel then integrates to \(O(1/|\zeta|)\) per plaque pair. Fixed interior supports and larger local graph boxes ensure each such parameter interval is available; equivalently use finitely many smaller graph boxes.

For an original good t, a potentially intersecting translated plaque comes from reference coordinate within O(|ζ|+a) of its own original reference coordinate: project nearby points to the common reference by bounded stable holonomy and Lipschitz stable graphs. Thus the t'-mass of all plausible translated plaques is ≤C |ζ|^{d−ε}. Integrate the per-pair estimate against the finite t-mass of good plaques. This gives C |ζ|^{d−1−ε}. If a is comparable to or exceeds |ζ| while still local, a ball around z−ζ is contained in a constant-multiple a-ball around the original good center z, whose ν-mass is ≤C a^{1+d−ε}. Dividing by a² gives \(C a^{-δ-\varepsilon}\le C'|\zeta|^{-δ-\varepsilon}\). Finally decompose Φ_r into rapidly weighted dyadic ball kernels (as in the annulus proof), and bound the nonlocal tails by the total mass times the crude r^-2 bound with arbitrarily high decay. This gives (5). For macro ζ use instead the uniform nonzero slope gap at shifted box, the finite total t'-mass of relevant plaques, and the same dyadic argument. No regularity of h is used.

## 4. Discrete low-phase masks and a uniform comb bound

Let χ∈C_c^\infty(R) be real even, 0≤χ≤1, equal to one on [−1,1], supported in [−2,2]. For R>5 set \(\Xi_R(t)=\sum_{j\in\mathbb Z}\chi(R(t-j))\), a real even 1-periodic cutoff valued in [0,1]. It equals one if dist(t,Z)≤1/R. For direction shift x define the signed translated comb \(C_{R,x}=\sum_{n\in\mathbb Z} R^{-1}\widehat\chi(n/R)\tau_{nx}\), acting on periodic functions/measures. The total absolute coefficient sum is ≤C uniformly and the Fourier multiplier is Ξ_R(k·x).

Suppose x has length at least r and is transverse in the chosen good box. For shifts of lengths r≤|x|,|y|≤B_0, with B_0 small and both directions transverse in that same box, we have

```math
|\langle C_{R,x}\nu,\Phi_r*\nu_g\rangle|,
\quad
|\langle C_{R,x}C_{R,y}\nu,\Phi_r*\nu_g\rangle|
 \ \le C(Rr)^{-1}(R B_0)^{d-\varepsilon}+o(r^A)\tag{6}
```

whenever R and B_0 are fixed powers of r with RB_0→0 polynomially. Here A may be any fixed positive number by choosing a sufficiently high kernel tail decay order. The single-comb bound applies with B_0=|x|.

Full elementary comb estimate: write Φ_r as a sum of dyadic ball envelopes at a=2^j r with rapidly decaying weights. Decompose the absolute coefficients of the x-comb into dyadic index sets |n|≤2^l R, each coefficient bounded by \(C_M R^{-1}2^{-Ml}\); analogously for the y-comb. Condition on the second comb index. The union of a-balls at x-spaced centers traverses a line uniformly transverse to the stable graphs, so a fixed stable plaque can intersect balls for at most \(\,C(1+a/|x|)\,\) indices. One direct proof is to project each center to that plaque's reference transversal along local stable plaques: the projection along a uniformly transverse line is monotone and bi-Lipschitz by bounded stable holonomy and local cone geometry. The projection of an intersecting a-ball has reference radius O(a), giving the count. The y-length in each ball is ≤Ca. Thus integrating the ball kernel and the per-index comb weight along that plaque gives at most \(C(Ra)^{-1}(1+a/|x|)\le C/(Rr)\). Every potentially intersecting plaque lies within reference coordinate radius \(C(a+2^lR|x|+2^m R|y|)\) about the original good center. Its total t-mass is bounded by the \(d-\varepsilon\) power of that radius. Since a≥r, B_0≥r, R>1, the radius is ≤C 2^{j+l+m} RB_0. The second comb absolute mass is uniformly bounded; summing the rapid dyadic decay proves (6) in the local case. If any scale leaves the fixed box margin, a dyadic scale factor is polynomially large in r^-1 since r,RB_0 tend polynomially to zero. The Schwartz tails then dominate the crude global r^-2 bound to any prescribed polynomial order. This also handles torus periodization.

## 5. Pointwise lower bounds: comparable and imbalanced shifts

Let \(r=\min(|x|,|y|)\) using centered representatives, and assume 0<r≪1. Interchange x,y when needed so |x|=r. Put γ_b=δ/16, κ_0=γ_b δ/8, γ_u=κ_0/4. Fix a positive ε so small that

```math
\varepsilon<\min(d/4,\gamma_u\delta/16,\kappa_0\delta/16).
```

The announced α=2−δ/2 is greater than both exponents \(1+d+3\varepsilon+4\gamma_b\) and \(1+d+3\varepsilon+2\gamma_u\).

**Comparable regime:** r≤|x|,|y|≤r^{1−κ_0}. Choose the annulus proof's good box transverse to both directions, and take R=r^-γ_b. The correction bound (6) with B_0=r^{1−κ_0} is

```math
C r^{-\delta-\varepsilon-\kappa_0(d-\varepsilon)+\gamma_b(\delta+\varepsilon)}
 =o(r^{-\delta+\varepsilon}),
```

because γ_b(δ+ε)>κ_0(d−ε)+2ε, by the chosen exponents. So expansion of \((1-\Xi_R(k\cdot x))(1-\Xi_R(k\cdot y))\) shows that the original positive dual Fourier pairing B restricted by this nonnegative multiplier is still ≥c r^-δ+ε, using (4) and (6). Weighted Cauchy–Schwarz exactly as in the annulus proof yields derivative Fourier mass ≥c r^-δ+3ε on \(|k|\le C/r\) with both modular distances dist(k·x,Z), dist(k·y,Z)>1/R. Dividing by \(C/r^2\) through the derivative identity gives displacement mass ≥c r^{1+d+3ε} there. The two squared phase differences are each ≥c R^-2. By Parseval the pointwise squared mixed increment is ≥c r^{1+d+3ε+4γ_b}.

**Imbalanced regime:** \(|x|=r\), \(|y|\ge r^{1-\kappa_0}\). Choose the good box for x-transversality and y-slope-gap as in §2 and set R=r^-γ_u. The single x-comb bound with B_0=r is \(C r^{-\delta-\varepsilon+\gamma_u(\delta+\varepsilon)}=o(r^{-\delta+\varepsilon})\). The cross pairing (5) with shift y is \(O(|y|^{-\delta-\varepsilon})=o(r^{-\delta+\varepsilon})\) in the small y regime, because κ_0(δ+ε)>2ε. It is O(1) in the macro regime. The translated-comb cross term is also o(r^-δ+ε): for |nx|≤c_0|y| the slope gap persists for y+nx and (5) holds uniformly with |y+nx| comparable to |y|. The total absolute comb mass is O(1). The remaining indices satisfy \(|n|/R\ge c r^{-(\kappa_0-\gamma_u)}\) (or a yet larger threshold for macro y), hence their arbitrary power tail controls even the crude r^-2 convolution bound.

For the macro case only one sign of y's mismatch need be available, so use directly the **complex** multiplier \(1-e^{2\pi i k\cdot y}\) with sign chosen to correspond to that shifted measure. The exact dual pairing with

```math
\widehat\Phi(rk)\,[1-\Xi_R(k\cdot x)] [1-e^{2\pi i k\cdot y}]
```

has real part ≥c r^-δ+ε, expanding the three negligible corrections just established (the opposite Fourier sign convention simply chooses −y as the mismatch parameter and gives the same squared increment). Weighted Cauchy–Schwarz putting the one complex phase factor on the ν side gives

```math
\sum_{\substack{|k|\le C/r\\ \operatorname{dist}(k\cdot x,\mathbb Z)>1/R}}
 |\widehat\nu(k)|^2\,|1-e^{2\pi i k\cdot y}|^2
 \ge c r^{-\delta+3\varepsilon},
```

since the other Cauchy factor is at most B_g from (4). Dividing by \(C/r^2\) and multiplying the x squared phase lower bound c R^-2 proves pointwise mixed energy ≥c r^{1+d+3ε+2γ_u}.

Both exponents are strictly below the asserted α=2−δ/2. For shifts with r bounded below, the same lower bound up to a constant follows from the actual finite Fourier two-pair separation proved in the rail note: the only zeros of the translated scalar mixed increment are x=0 or y=0, because the two multisets \(\{z,z+x+y\}\) and \(\{z+x,z+y\}\) coincide only there on the torus. The energy is continuous, so its minimum on r≥r₀ is positive. For x=0 or y=0 (1) is trivial. This completes the stated classical pointwise theorem.

## 6. Quantum boundary

For the total-zero additive Weyl commutator graph, the classical product phase symbol associated with weights |û(k)|² is exactly this mixed-increment squared norm, up to the fixed symplectic quarter-turn. Its loss now has the pointwise scalar lower bound \(c\min(|x|,|\xi|)^\alpha\), α<2. At \(|x|,|\xi|\gtrsim N^{-\beta}\) with \(1/2<\beta<1/\alpha\), this scalar bound is \(\gg N^{-1}\). However the positive finite graph is the noncommuting sum of products \((I-\Re M_k)(I-\Re S_k)\), not ordinary scalar multiplication. A scalar lower symbol with Planck-scale localization does not alone give a spectral-rank lower bound, and the actual additive structural covariance has not yet been extracted from the pulse law. In particular this proof does not claim F₂=o(N), actual Half deletion, J₂ closure, or weak Sine₂.
