# Single broad physical port: stronger Planck scattering mass and uniform nonlinear terminal-output aperture bound

**Actual stronger quadratic frame result; no scalar BGS conclusion.** This improves956d5d6b's Planck mass rate and extends it to structured adaptive apertures after the actual bounded nonlinear terminal Fourier-integral frame. The stronger rate uses the Gaussian rank-one covariance, not the nonzero Weyl trace cap; the latter remains relevant to individual unnormalized marked-word purification. All directions are physical broad-port preparations, not spectral perturbations of U.

## 1. Exact full rank-one Gaussian matrix covariance

Use the same fixed smooth physical AW aperture of positive integral, or any positive aperture with a>=c>0, ||P||op bounded. One reference Gaussian x_0 with covariance C=P/(aN) has trace-one covariance, lambda=||C||op=O(1/N). Prepare the single normalized v_0=x_0/||x_0|| and all translated ports x_c=W_c x_0, v_c=W_c v_0, covariance C_c=W_c C W_c*. For each signed clock m let the unnormalized scattering matrix X_(c,m)=U^m x_c x_c*, and normalized matrix X^0_(c,m)=U^m v_c v_c*. Identify them via the exact normalized Weyl Fourier transform with scattering vectors F̃_(c,m)(k)=<x_c,W_k U^m x_c>/sqrt(N), F_(c,m)(k)=<v_c,W_k U^m v_c>/sqrt(N); possible fixed convention conjugations are unitary coordinate changes. We use ordinary unnormalized matrix HS norm, and ||X^0||HS=1.

The exact Gaussian Wick covariance of vec(xx*) is

    E vec(xx*) vec(xx*)* = vec(C_c) vec(C_c)* + conjugate(C_c) tensor C_c.

Indeed in indices E[x_i conjugate(x_j) conjugate(x_l) x_h]=C_(ij) C_(hl)+C_(il) C_(hj). Left-multiplication by U^m is unitary on matrix HS. Consequently the mean vector's FULL squared norm is

    ||E X_(c,m)||HS²=Tr C_c² <=lambda=O(1/N),

and the centered covariance has op norm <=lambda²=O(1/N²), exactly independently of m,c. Thus for ANY deterministic bounded operator A on this HS space (or between it and another finite output space),

    E ||A X_(c,m)||² <= ||A||op² Tr C² + lambda² ||A||HS².       (1)

Here ||A||HS is the ordinary operator Frobenius norm on the Hilbert spaces, not a symbol norm. In particular for rank <=R and ||A||op<=C_A the expectation is O(C_A²(1/N+R/N²)), uniformly all signed clocks. This is a true full covariance statement; it does not rely on an individual nonzero Weyl mean estimate or confuse the mean vector with the scalar p_m.

Normalization error is exactly ||X^0-X||HS=|1-S|, S=||x_0||². Its expected square is Tr C², so (1) also bounds the normalized expectation up to constants of the same order.

## 2. Arbitrary adaptive coordinate Planck aperture at rate O(log N/N)

The elementary uniform Gaussian quadratic fluctuation proof of956d5d6b §2 gives, on one event of probability >=1-N^-D for any fixed polynomial clock corridor |m|<=N^B and all centers, labels simultaneously,

    sup_(c,k,m) |<x_c,W_k U^m x_c>-E<x_c,W_k U^m x_c>|
                                            <= C sqrt(log N/N),
    |S-1| <= C sqrt(log N/N).

The normalized fluctuation from the unnormalized mean has the same bound up to constants. Divide by sqrt(N) to obtain the normalized Weyl-coordinate centered fluctuation <=C sqrt(log N)/N. The complete mean vector has total squared mass O(1/N) by section 1. Hence on that event, for EVERY subset S' of Weyl labels (possibly adaptive using the very same port, clock, center, root), |S'|<=D_0 N,

    sum_(k in S') |F_(c,m)(k)|² <= C_(D0) log N/N.               (2)

The event covers all subsets pointwise; no combinatorial union over subsets. Since ||F||=1 the expectation also has this rate up to N^-D. This improves the earlier 1/log N bound for adaptive Planck scattering mass itself. The actual TRACE1506 trace cap is still needed for the distinct conclusion about individual *unnormalized* q_(k,m) purifying to scalar leakage; no conflict of normalizations.

## 3. Uniform concentration after bounded deterministic operators

We now prove a structured aperture version for arbitrary deterministic operators A_(N,j) with ||A||op<=C_A and ||A||HS²<=C R_N, where R_N>=1 and the family has at most N^b members, fixed b (or has an operator-norm N^-1 net of that size with controlled net operators). It may depend on the deterministic U, clock, physical center, full native terminal charts and N; it cannot itself depend on the sampled Gaussian except by selecting among this family.

Write X=U^m xx*, x=C_c^1/2 g in complex standard Gaussian coordinates. On the set ||x||<=2, the real function g->||A X|| is Lipschitz with constant <=4 C_A sqrt(lambda): indeed

    ||xx* - yy*||HS <= (||x||+||y||)||x-y||,

and left U^m preserves HS norm. Extend it to the whole real Gaussian coordinate space with that Lipschitz constant by the McShane infimum extension, clipping to [0,4C_A], which preserves equality on the set. The norm event ||x||>2 has probability exp(-cN) by the same Gaussian quadratic mgf as956d5d6b (and second/fourth moments of S are uniformly bounded). Thus the extension's expectation is <=C sqrt(1/N+R_N/N²)+O(exp(-c'N)) by (1).

For explicit dimension-free concentration, a real L-Lipschitz function F of a standard real Gaussian g satisfies E exp(t(F-E F))<=exp(C t² L²). One elementary proof uses Jensen to introduce an independent h, then writes F(g)-F(h) as the integral of the derivative along the Gaussian rotation g cos theta+h sin theta, theta in [0,pi/2]. At every theta the rotation derivative is an independent standard Gaussian, and has Gaussian mgf bounded by exp(t² L²/2) for the corresponding directional derivative. Jensen over the finite theta interval bounds the full integral mgf by exp(C t² L²). Lipschitz a.e. derivatives follow by smooth Lipschitz approximation, or first prove for smoothed functions and pass by Gaussian dominated convergence. This gives tail 2 exp(-c r²/L²). Complex standard Gaussians differ only by a fixed real variance factor.

Apply this with L=O(N^-1/2), deviation C sqrt(log N/N), then union over N^b deterministic operators, N² physical centers and O(N^B) signed clocks (same underlying reference g, no independence needed). Normalize using the common norm bound as before. On one event of probability >=1-N^-D,

    sup_(j,c,|m|<=N^B) ||A_(N,j) X^0_(c,m)||²
                               <= C [R_N/N² + log N/N].         (3)

An operator-norm N^-1 net is sufficient since the input has norm one; add the approximation error before squaring. If A is specified in Weyl coordinates simply conjugate by the exact unitary coordinate transform. The same proof covers a family indexed additionally by m,c as long as the total number/net size is polynomial. Since the operator bound and input norm are deterministic, the bad event contributes O(N^-D) to expected squared mass. An operator selected adaptively from the family, even using root data and the same sampled port, therefore obeys (3).

## 4. Actual bounded nonlinear terminal frame output patches

Apply section 3 to the actual macro terminal Fourier-integral synthesis A_N^(chart) on the finite normalized Weyl/physical sample Hilbert spaces, using its already established uniform operator bound (e108d114 full macro near-unitarity / 13a6 local column construction, recovered theorem4cafaba9 for the shrinking swap). This conclusion only uses the bounded upper norm, not inverse completeness, and is valid for any one of the maintained finite chart cutoffs. Let Pi_D project the output physical grid onto a disk/box of radius C N^-1/2, or any fixed smooth cutoff supported in such a disk. These grids have O(N²) points at spacing comparable to N^-1; their local disk rank is O(N). Thus

    ||Pi_D A_N^(chart)||op <= C,
    ||Pi_D A_N^(chart)||HS² <= C rank(Pi_D) <= C N.

A polynomial family suffices for ALL disk centers (including adaptive ones): use the N^-1-spaced physical grid centers with a fixed harmless enlargement of the radius; any physical disk of the stated size lies inside one of these. For hard projection this enlargement gives mass domination, for a smooth cutoff use its support. Finite chart choices and finitely many copies preserve the polynomial family size. If other chart parameter dependence is required, the same statement applies when a verified polynomial operator-norm net exists; this is not presumed for an exponentially large independent family.

Equation (3) with R_N=O(N) yields, simultaneously over these physical terminal Planck output patches, all centers and all polynomially bounded signed clocks of one actual normalized broad port,

    ||Pi_D A_N^(chart) F_(c,m)||² <= C log N/N,                  (4)

with probability >=1-N^-D. In particular a patch may be selected adaptively using the same port or actual relative stationary-root data, provided it is an output physical Planck disk in one of the admitted deterministic terminal frames. This is an actual microlocal optical scattering mass suppression AFTER the nonlinear terminal synthesis, not merely pointwise Weyl label suppression. It is independent of the earlier long signed orbit pairing and requires no microscopic count UI.

Scope is essential: (4) bounds a positive Hilbert scattering norm associated with one physical rank-one matrix and a bounded terminal aperture. It cannot be summed over arbitrary exponentially many signed root terms without a genuine contraction/budget, nor does it evaluate the covariance of two independently singled-out scalar identity marks. Complete stationary sewing preserves the full optical frame, whose complementary mass is order one, so only a localized actual port norm can be controlled this way. The scalar skew, optical stationarity balance and BGS/J2 remain open.
