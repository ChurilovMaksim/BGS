# Exact coherent self-smoothing gives O(1/N) phase-weighted classical long Planck occupation

**Native strengthening of** b25d8838 (phase-weighted long classical occupation O(logN/N) and exact quantum drift residual). Keep the actual doubled torus ~F=F×F, true normalized Gaussian coherent grid and exact positive cell-integrated quantization A_N of that source. Let 0≤a_N(x,y)≤1 be a fixed-profile positive smooth relative Planck aperture at width δ=N^-1/2, supported at dist(x,y)≤Cδ, with Lipschitz norm polynomial in N; or use its fixed decaying Gaussian-shell extension. For every H∈[AN,BN] with 0<A<B fixed, define the classical visit count Z_H=Σ_{d=1}^H a_N∘~F^d. Then

    ||A_N(Z_H/H)||_op ≤ C_{A,B}/N.                         (1)

This removes the logarithmic loss of b25d8838 in the actual **phase-weighted classical** long-time operator. It holds for every doubled quantum vector, including the actual v_m=N^-1/2 vec(U_N^m) and its centered component. The mechanism is exact positive coherent self-smoothing by the finite frame, not a bulk sup bound or high moments. It needs only the already verified two-ended classical leaf overlap and fixed Gibbs exponential mixing. It does NOT approximate the true long quantum Fejér operator or prove the centered quantum drift-defect bound; identity Choi obstruction remains as in b25d8838. No native scalar J2 conclusion.

## 1. Exact self-smoothing of every coherent probability density

Use one-copy grid G_c, c∈X_N=(Z/N)^2 in physical mesh, exact N^-1 Σ_c |G_c><G_c|=I. The actual unsqueezed periodized Gaussian overlap satisfies

    K(c,p)=|<G_c,G_p>| ≤ C exp(−cN dist(c,p)^2)

with the uniform nearest-image bound (TRACE958 and `native_colored_planck_uniform_noncentral_regularizer.md`, FM013; the exponentially small further images are absorbed by reducing c). Consequently Σ_p K(c,p)≤C N uniformly. On the doubled grid write H_z=G_c⊗bar G_d, z=(c,d), and K_2(z,w)=|<H_z,H_w>|=K(c,p)K(d,q) for w=(p,q). Its tight frame is N^-2 Σ_w |H_w><H_w|=I, and Σ_w K_2(z,w)≤C N².

For any normalized doubled vector v, f_z=<H_z,v>, let ρ_v(z)=N² |f_z|², extended piecewise constant on the equal product grid cells. Its area integral is one by exact frame. Expand f_z through the exact frame and apply weighted Cauchy with K_2:

    |f_z|² ≤ N^-4 (Σ_w K_2(z,w))(Σ_w K_2(z,w)|f_w|²),
    hence ρ_v(z) ≤ C N^-2 Σ_w K_2(z,w) ρ_v(w).             (2)

This is a deterministic Gaussian self-smoothing majorant for the genuine coherent density of **any** v; no control of its derivatives or distribution is assumed. The second line follows from the first and Σ K_2=O(N²), with no asymptotic replacement of the quantum density. It is not a claim ρ_v equals its Gaussian convolution.

Let b_{p,q,N}(x,y)=b_{p,N}(x)b_{q,N}(y) be normalized smooth periodized positive Gaussian product centered at the indicated physical grid points, width comparable to δ, with sufficiently broad fixed Gaussian constant. Their masses are exactly one. For x,y in cell z=(c,d), dist(x,p)≤dist(c,p)+C/N and similarly y; hence

    N² K_2(z,w) ≤ C b_{p,q,N}(x,y)

by reducing the Gaussian exponent once. Multiply (2) by nonnegative measurable f on each cell and integrate:

    <v,A_N(f)v> =∫ ρ_v(z) f(z)dz
      ≤ C Σ_w [N^-4 ρ_v(w)] ∫ b_{p,q,N}(x,y) f(x,y)dxdy
      ≤ C sup_{p,q} ∫ b_{p,q,N} f.                        (3)

The bracket weights sum to one. This uses exactly b25d8838's cell integral A_N(f)=N² ∫ f |H_z><H_z|, not evaluating an oscillatory long-orbit symbol at grid points. Constants are uniform in v,N. Positivity then bounds the operator norm of A_N(f) by the final expression. This sharper inequality exploits local uncertainty of the coherent frame instead of only the density bound ρ_v≤N².

## 2. Uniform initial Gaussian average of classical visit count

We claim

    sup_{p,q} ∫ b_{p,q,N}(x,y) Z_H(x,y) dxdy ≤ C_B          (4)

for all H≤BN, by a simple short/long split. The b's normalized smooth densities have polynomial Hölder norms uniform in centers; for example one factor sup O(N), first derivative O(N^{3/2}), hence product C¹ norm O(N^{5/2}). The fixed doubled classical system has exponential correlation decay for Hölder observables, with constants independent of N, from the audited fixed product Gibbs positive transfer gap. We use only ordinary two-observable mixing here, not any growing-order cylinder mixing.

For early dates 1≤d≤D_N=floor(C_mix logN), fix x arbitrarily and first integrate y. The already verified rectangular two-ended unstable leaf estimate 20873fd1 §1 (and the q=2 case of b25d8838) states for any centers q,z and small radii ε_1,ε_2,

    Area{dist(y,q)≤ε_1, dist(F^d y,z)≤ε_2}
          ≤ C(ε_1² ε_2 + ε_1 ε_2 λ_*^-d).                  (5)

This is the actual physical estimate with constants independent of d and z. A normalized periodized Gaussian b_{q,N}(y) is bounded by the positive dyadic envelope

    C δ^-2 Σ_{j≥0} e^{-c4^j} 1_{dist(y,q)≤2^jδ}.

For the compact target a_N, set z=F^d x in (5), ε_2=Cδ, ε_1=2^jδ. For terms with ε_1 in the allowed fixed small geometry, the factor δ^-2 times their area is ≤C(4^j δ+2^j λ_*^-d). Weighted shell summation is finite. Terms with ε_1 outside that geometry have e^-c4^j≤e^-c'/δ² and their total is superpolynomially small by the trivial probability-one bound (including δ^-2). Thus uniformly in q,x and d≥1,

    ∫ b_{q,N}(y) a_N(F^d x,F^d y)dy ≤ C(δ+λ_*^-d)+O(N^-M)

for any fixed M. The same holds for a Gaussian target: apply (5) with ε_2=2^lδ and weights e^-c4^l, obtaining C(4^j 2^l δ+2^{j+l}λ_*^-d); double shell sums finite; large-radius tails again negligible. These target bounds use only the actual support or positive Gaussian envelope, no smooth approximation in the early part. Integrating x against its normalized b_{p,N} does not change the estimate. Sum these early dates: δ D_N=o(1), λ_*^-d summable, negligible tails. Hence their total contribution O(1), uniformly over all p,q and H, even when H<D_N.

For d>D_N use the fixed product Gibbs exponential mixing directly with the ordinary smooth input density b_{p,q,N} and actual aperture a_N. Its mean is ≤Cδ² by the physical volume of a relative ball (or Gaussian envelope); the initial density mean is one. Their Hölder seminorms are polynomial in N, uniformly centers. Thus

    ∫ b_{p,q,N} (a_N∘~F^d) ≤ C/N + C N^{C_1} ρ^d,
    0<ρ<1 fixed.

Choose fixed C_mix large enough that the sum of errors for d>D_N is o(1); this is still the ordinary classical mixing theorem at arbitrarily large d, with no derivative of F^d applied to the input densities. Sum the first term over at most BN dates to get O_B(1). This proves (4), for both compact and Gaussian apertures, uniformly in initial product centers. Notice that (4) is a local **initial resolution scale** average, not a supremum of the classical occupation at a point; it is consistent with the previously proved rare recurring pair pointwise lower obstruction 581adf07.

## 3. Sharp classical phase-weighted bound and actual quantum non-conclusion

Apply (3) with f=Z_H/H and (4). Since H≥AN, the positive operator norm is O_{A,B}(1/N), proving (1). The 1/N scale is sharp in its order whenever the aperture has mean comparable to δ²: A_N is unital and preserves normalized trace against doubled area (each H_z unit, dimension N²), so tr_{N²} A_N(Z_H/H)=∫a_N≈1/N, a lower bound for its norm. This lower bound does not require any quantum vector to attain it except the elementary trace average.

For the actual invariant centered vector v_{m,c}=v_m−q_m e0 in the normalized doubled convention of b25d8838 (||v_{m,c}||≤1), keep the exact classical memory

    b_H=Σ_{d=0}^{H−1}(1−d/H) a_N∘~F^d,
    b_H∘~F−b_H=−a_N+Z_H/H.

Writing Q=Ad U in the consistent orientation, invariance gives the exact defect identity

    <v_{m,c},A_N(a_N)v_{m,c}>
       = <v_{m,c},A_N(Z_H/H)v_{m,c}>
         + <v_{m,c},(Q^-1 A_N(b_H)Q−A_N(b_H∘~F))v_{m,c}>.

The first term is now O(1/N) by (1), and the positivity majorization of broad relative aperture over the centered full Gaussian Weyl mask from b25d8838 Eq.(7) still applies. Thus a bound on the actual **centered phase-weighted one-step long-memory defect** of O(1/N) would give the natural pointwise centered Weyl energy B_m=O(1) (or its weighted clock average from a corresponding average defect bound). No such defect bound is proved here. The exact invariant identity Choi has nonvanishing initial relative aperture yet tiny classical long average, so a uniform-in-invariant-state defect bound is false without additional structure; mere centering does not estimate it. The stronger classical result eliminates the preceding logarithmic loss completely, but it does not identify a classical orbit average with the genuine long quantum response and supplies no actual positive exceptional-mode value.
