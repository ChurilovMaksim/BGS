# Actual local Planck phase-frame bridge: physical ordinary midpoint, true stable chart, terminal chirp intertwining and signed corrected root recovery

**Native companion to 0cc3268a and the exact flat raw 2dc311dd identity.** This removes the integral-coordinate restriction for the *local Planck leading phase*: in an arbitrary actual frozen stable/unstable symplectic frame, ordinary finite Weyl quantization of localized Schwartz tests converges to the continuum Weyl kernel, right/left quantum interchange induces the continuum symplectic Fourier parity on the relative symbol, and the actual leading terminal chirp intertwines this parity with the true four-corner full-action reflection. In particular a half-action-gauged positive Schwartz local frame has the correct leading native marks on both orientations. Exact signed physical root recovery is for the complete corrected two-terminal mark from the actual finite graph, with quantitative operator comparison; the leading local scalar relation below is not substituted into an exponential signed root sum. Broad non-Planck contact scales/history-dependent K and scalar orientation closure remain open.

## 1. Ordinary physical Planck localization and exact sampled continuum kernel

Set h=N^-1/2 in this proof (physical Planck width, not the prequantum 1/N). For fixed Schwartz f on R^(2d), d=1 or 2, and center c (same physical center on each copy when d=2), periodize f((x−c)/h) on the d-copy torus. Denote the finite physical ordinary Weyl quantization by Y_N(f). Its integer Fourier coefficients are

    h^(2d) exp(-2πi k·c) fhat(hk).

We can first take c=0; simultaneous ordinary Weyl translations handle exact coherent-grid centers by conjugation, and a center within O(N^-1) of such a grid point just shifts the scaled Schwartz kernel by O(h). For d=2 the simultaneous translation commutes with Swap. All Schwartz bounds below are uniform for these small scaled shifts.

For d=1 write principal position indices j,k∈Z_N and let

    K_f(X,Y)=∫_R f((X+Y)/2,P) exp(2πi (X−Y)P) dP

be the standard continuum Weyl kernel with the displayed normalization. The ordinary W_(a,b) matrix has row j, column j+a mod N and character exp(2πi b(j+a/2)/N) with the actual INTEGER a. Insert the exact Fourier coefficients of the periodized f and Poisson-sum b. The result is the exact convergent sampled-periodization identity

    [Y_N(f)]_(j,k)= h Σ_(r,s∈Z) K_f(hj+r/h,hk+s/h).              (1)

Indeed a=k−j+tN, so physical midpoint in scaled coordinates is h(j+a/2); Poisson aliases in b shift that midpoint by u/h. The kernel arguments become hj+u/h and hk+(t+u)/h, a bijective reindexing (r,s)=(u,t+u). This proof uses the actual ordinary midpoint; replacing it by raw modular 2^-1 would produce parity image terms and is not done. Since K_f is Schwartz jointly, all terms except r=s=0 on the principal grid are negligible to any prescribed fixed power in ordinary HS norm; choose fixed Schwartz seminorm order large enough for the finite grid and lattice sums. Principal boundary indices are distance ≳1/h from the local origin, so the same estimate includes them. For d=2 the analogous identity has prefactor h² and independent lattices in both position variables, obtained by applying the same Poisson calculation in each Fourier coordinate, without requiring a product f.

In particular ||Y_N(f)||_HS→||f||_2 by (1), Riemann summation and continuum Weyl Parseval. Also

    ||Y_N(f)||_1=O_f(1)                                        (2)

uniformly N for d=1,2. One proof: partition the Schwartz kernel into pairs of fixed unit cubes in X,Y with smooth local cutoffs, then expand each localized function into its ordinary two-variable periodic Fourier series on a larger cube. Fixed sufficiently high derivative seminorms give absolutely summable coefficients over cubes and Fourier frequencies by integration by parts and Schwartz decay, so K_f is an absolutely summable sum of separable compactly supported functions. Each sampled/periodized factor h^{d/2} u(hj+r/h) summed over r has uniformly bounded finite ℓ² norm; translate cube location changes neither bound nor the lattice covering constant. This gives (2) by nuclear triangle. The same argument applies uniformly under any fixed Schwartz family with bounded sufficiently high seminorms, including its fixed metaplectic transforms used below.

For d=2, let the continuum kernel right-swap its two output COLUMN variables, or left-swap its ROW variables. Since (1) is exact and the image sum factors by each coordinate, these permutations commute with periodized sampling exactly. Therefore

    Y_N(f) Swap=Y_N(R_R f),   Swap Y_N(f)=Y_N(R_L f)              (3)

at common center, where R_R,R_L are the continuum symbol transforms of right/left interchange. Equivalently a harmless o(1) norm version can be obtained by discarding image tails before reindexing. No fixed nonintegral stable line is being mapped to a finite modular coordinate here.

## 2. Continuum relative coordinates and arbitrary frozen symplectic frame

In any real symplectic frame E with columns the actual true unstable and stable axes at c (rescaled determinant one), put x_a=c+h E(u_a,s_a), a=1,2. The associated real linear coordinate pullback on continuum Weyl symbols is exact metaplectic covariance; for the swap transform one can also see it directly since the underlying symplectic Fourier phase is invariant under E. Set center/relative coordinates

    q_c=(u1+u2)/2,  p_c=s1+s2,
    q_r=u2−u1,     p_r=(s2−s1)/2.

This is symplectic and quantum interchange is parity on relative Hilbert coordinates, identity on center. As in 2dc311dd, but now in continuum with the exact Weyl kernel normalization of §1, right/left multiplication by this parity gives the relative symbol transforms

    R_R f(q,p)=2∫ f(x,y) exp(4πi(qy−xp)) dxdy,
    R_L f(q,p)=2∫ f(x,y) exp(−4πi(qy−xp)) dxdy.                (4)

The factor 2 is the real midpoint Jacobian (and gives a unitary Fourier transform); this is not the finite raw modular sum with its different sampling prefactor. Coordinates (q,p) here solely mean relative (q_r,p_r), center variables are spectators. Formula (4) follows directly from K_f(j,−k) or K_f(−j,k) and the inverse Fourier transform, exactly as the finite proof.

Let D_c be the frozen leading true terminal multiplier on one-copy continuum physical Fourier variables ξ,

    D_c f=F^-1[ exp(−πi ξ^T K(c)ξ) fhat(ξ)],
    K(c)=sym(P_s(c)J).

By Half c089dbcc and e3fa1560 this is the actual leading ordinary terminal chirp tensor. In E coordinates K0=[[0,−1/2],[-1/2,0]], so multiplier exp(πi a b). For the two copies the product factors into center and relative transforms as in the modular algebra of 2dc311dd; on the relative variables denote the factor D. Its continuum convolution kernels are

    D f(q,p)=2∫ exp(−4πi(q−x)(p−y)) f(x,y) dxdy,
    D^-1 f(q,p)=2∫ exp(+4πi(q−x)(p−y)) f(x,y) dxdy.

Integrals here mean the standard oscillatory Fourier kernel (e.g. Schwartz regularization). The exact same cancellation of xy phases as in 2dc311dd yields

    D R_R D^-1 f(q,p)=exp(−4πi qp) f(q,−p),
    D R_L D^-1 f(q,p)=exp(−4πi qp) f(−q,p).                  (5)

For verification, composition R_R D^-1 integrates x with exp(4πi x (y−p−v)), giving δ(y−p−v)/2 and kernel 2 exp[4πi(qp+qv−up)]; subsequent D composition gives two delta factors 1/2, resulting exp(−4πi qp) and reflection q=u,p=−v. Left case analogous. All maps unitary on continuum L² and preserve Schwartz. The center chirp commutes with relative parity, so (5) holds for the full product D_c⊗D_c in arbitrary real symplectic E, not just integer E. No global torus canonical coordinate change is claimed.

## 3. Actual physical local four-corner limit and leading phase frame

In the true leaf chart of cecf2e24, stable and unstable foliations are C¹ with uniform angles/differentials, and the chart is locally normalized to the frame E at c. On fixed compact scaled coordinates the two rectangle corners, after scaling by h, differ from the linear-coordinate swapped corners by o(1), uniformly c by actual continuous tangent regularity. Physical area density tends to its determinant-one value 1, so for original points c+hE(u1,s1),c+hE(u2,s2),

    N j(x1,x2) = (u2−u1)(s2−s1)+o(1)=2q_r p_r+o(1).

The genuine half-density Jacobian tends to 1, and the fixed feedback difference divided by N is negligible. Hence the actual four-corner half-density involution on scaled localized smooth scalar marks converges uniformly on compact coordinates to the right/left full-action reflections of (5). This uses the genuine oriented physical chart and phase sign of cecf2e24, not a phase-averaged approximation. The half-action phase converges to χ_c=exp(−2πi q_r p_r), exactly the gauge conjugating the bare reflection.

Thus for any fixed local Schwartz b, choose quantum symbol probe

    f=(D_c⊗D_c)^-1 (χ_c b).

It is Schwartz (chirp multiplication and metaplectic factors preserve Schwartz). Its leading native terminal physical scalar mark is χ_c b, while its right/left quantum swapped probe R_R f or R_L f has leading mark χ_c b∘T_R or χ_c b∘T_L, by (5) with center factor. This is the required phase-balanced local pair, at the actual frozen stable frame.

For clarity that these really are leading *native* marks, the corrected terminal ratio on any actual ordinary root, under the small k/N continuation of TRACE1524 and Half two-separated-terminal factorization, has leading factor

    e(k1·x1+k2·x2)
      exp(−πi ξ1^T K(x1)ξ1−πi ξ2^T K(x2)ξ2), ξ_a=h k_a,

uniformly bounded ξ, with O(h) finite-order error on fixed ξ compacts and exponentially small long-separation interaction. With h⁴ fhat(hk1,h k2)exp(−2πi(k1+k2)·c) coefficients and x_a=c+h X_a, the Riemann sum converges on fixed scaled compact X_a to (D_c⊗D_c)f(X1,X2). Indeed K(x_a)→K(c) uniformly and the Fourier tails are controlled by Schwartz decay and the uniformly bounded real modulus of translated/ordinary half-density ratios for |k|/N small; truncate any fixed large scaled Fourier radius first. The same statement holds for independent source roots using the single-cut ratios and for the corrected two-cut target, including swapped quantum probes from (3).

This local assertion concerns the complete corrected marker's leading pointwise profile (and L² on fixed scaled boxes); it does NOT replace the corrected marker by this profile inside an unrestricted exponentially large signed root sum.

## 4. Actual signed root recovery for these entangled local Planck probes

Use the joint reconstruction 0cc3268a. For each d=2 Schwartz probe Y_N(f), including its swapped pair and the half-gauged f above, (2) makes its trace norm O(1). Hence the exact translated two-root/one-target matrix readout error relative to native quantum trace is O(N^-1/2) for the target; independent source T_m⊗T_n has O(N^-1) operator error relative to U^m⊗U^n, so its corresponding trace error O(N^-1). These are genuine whole signed estimates, not per-root errors. To use the common ordinary-root target support rather than retain the translated graph coefficient sum, truncate each actual ordinary Fourier label at |k|≤N^γ with fixed 1/2<γ<1. The quantum and graph trace tail is smaller than any designated fixed power by Schwartz decay in hk and uniform O(N) marked trace bound at fixed number of pure guiding insertions (TRACE766). On retained labels the actual relative translation v=Jk/N→0; Half's exact two-cut continuation gives a bijection from ordinary roots, and the full coefficient ratio including its finite interaction, phase, amplitude and vertical feedback. Define the corrected scalar marker by this exact finite Fourier sum of the actual ratios, NOT by its Taylor leading chirp or a globally periodized flat rectangle action. This gives the actual signed ordinary-root representation to the same error above, and justifies the local leading limit of §3. The independent source case similarly uses the exact single-cut continuations. Literal W6 replacement is subject to the known separate O(1) marked trace error budget; this statement is in the corrected ordinary-root convention of 0cc3268a, with no silent upgrade.

The continuum D_c and half-phase multiplications are L²-unitary, so on the local scaled Schwartz Hilbert frame they preserve tightness exactly, with geometric leading R conjugation. The exact finite-grid phase-twisted full coherent cross-kernel frame of 0cc3268a separately has exact quantum tightness and complete signed Parseval cross law. The local statement here supplies its physically correct stable-chart leading model for suitable localized probes, not a uniform symbol convergence for arbitrary full-HS frame elements.

## 5. Precise remaining issue

We have obtained a local ordinary-midpoint physical Planck intertwining and signed corrected recovery for actual entangled half-gauged test probes, in arbitrary actual frozen stable frame, avoiding the flat integral-coordinate restriction. The physical scalar first-entry mark of the original full distinct cubic is not a fixed Schwartz Planck probe: its contact radius is inverse iterated logarithmic and its phase/history depends on the full split-root operation. A signed localization of that original K-marked cross product to such Planck frame probes, or a full nonlinear chart/intertwining theorem at broad contact scale with marked recovery and actual scalar frame resolution, remains missing. Complete phase frame orientation cancellation in 0cc3268a is not scalar skew cancellation. No J₂/Sine₂ claim is made.
