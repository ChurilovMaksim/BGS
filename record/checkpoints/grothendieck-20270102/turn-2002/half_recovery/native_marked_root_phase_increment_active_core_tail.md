# Active-core Wiener dependence of the actual one-grid marked-root phase increment

**Scope.** This verifies the localized independent-date dependence needed for the real-phase functional calculus 19fbf38c, for the actual small additional impulse in already translated root coordinates, conditional only on using the established exact physical ribbon increment and the correct ordinary/raw deck folding. It is not a new periodicity proof at modular seams, not a signed word estimate in a shrinking strip, and not a signed scalar cancellation.

## 1. Freeze exterior dates in the actual relative Green problem

Use the cyclic independent-date algebra A'_M at fixed small strip ρ of TRACE766/1517, and its actual near-bare horizontal relative equation. Let c be the one additional mark date from k→k+e, where centered guiding label k may be anywhere on the full real bounded translation grid, and the difference forcing v=Je/N has |v|=O(N^-1). Work directly in the old marked-root coordinates X (the old forcings, including any other fixed marked cuts, cancel from the relative displacement equation). For the exact new marked roots, after the appropriate lifted deck equation has been selected, the relative equation is

    w_(t+1)−L w_t = g_τ(X_t+w_t)−g_τ(X_t)−v 1_(t+1=c).

The actual cyclic Green inverse and tiny analytic derivative give ||w_t||_ρ≤C|v|η^dist(t,c) and Σ||w_t||_ρ≤C|v|, with fixed η<1. The proof is precisely the relative graph weighted-date contraction of b336ba34/f94 (never compose a large individual root carrier into A'). Let C_R be radius R around the finite set of marked dates, including c. Let X^0 be the independent-date array with X_t unchanged on C_R and replaced by fixed real constants elsewhere, and let w^0 be the solution of the same additional-impulse equation based at X^0. Substitution of real constants is contractive in the independent-date Fourier norm. Both solutions obey the same localized tail.

Write Δ=w−w^0. Its relative equation has one Lipschitz-in-Δ nonlinearity of norm O(τ)||Δ_t||, plus an exterior forcing:

    g_τ(X_t+w_t^0)−g_τ(X_t)−g_τ(X_t^0+w_t^0)+g_τ(X_t^0),

identically zero on C_R, bounded by Cτ||w_t^0|| outside. This uses the fixed complex-strip derivative bound and real exterior freezing; no small difference between X and X^0 is assumed outside. Summing exterior bounds gives O(|v|e^-cR), and the cyclic ℓ¹ Green inverse/contraction yields

    Σ_t ||w_t−w_t^0||_ρ ≤ C|v|e^-cR.                         (1)

This controls dependence on exterior independent variables in A', stronger than pointwise decay merely on actual root coordinates.

## 2. Contracting auxiliary graphs and summed relative observables

The same argument covers the stable/unstable cone slope and vertical attracting section increments of the real corrected graph, using their actual fixed strict contraction constants. For clarity write an auxiliary cyclic contraction z_(t+1)=F_t(X_t,z_t), with uniform norm Lipschitz κ<1 in z and uniform fixed analytic bounds of F, including derivatives in X. For the unshifted section z(X) and exterior-frozen section z(X^0), the recursion difference on C_R has no external forcing, and uniformly bounded forcing outside. Its Green solution yields

    ||z_t(X)−z_t(X^0)||≤C κ^dist(t,C_R^c)

for t in C_R, and C outside; reverse-time contracted slopes use the reverse recursion with the same bound. The relative increment δz arising from additional w solves a contractive equation with forcing O(||w_t||), hence is bounded by C|v|η_1^dist(t,c) for fixed η_1<1 (choose a slightly enlarged rate to absorb convolution). To compare δz with δz^0, subtract relative recursions using integrated derivatives. The difference source is bounded by C||w−w^0|| + C( ||w_t^0||+||δz_t^0|| )·||z_t−z_t^0|| on C_R; outside add the same relative-size bound without needing X−X^0 small. The product of an impulse-centered exponential and an exterior-distance exponential has summed norm O(|v|e^-c'R), since dist(t,c)+dist(t,C_R^c)≥R−O(1) inside; outside is the already summable tail. Together with (1), contractive ℓ¹ Green inversion proves Σ||δz−δz^0||=O(|v|e^-c'R). This is the actual auxiliary graph mechanism, not a general claim for arbitrary rate functions of a long trajectory.

Any summed relative observable built from those uniformly analytic local maps, vanishing when all relative increments vanish, has full A' norm O(|v|). Its difference under exterior freezing is O(|v|e^-c'R): integrate its fixed first derivatives in relative variables and use the same product estimate for differences of unshifted auxiliary sections. The exact connector ribbon integral of TRACE766/b336 is such a local analytic relative observable (the real bare linear part is treated exactly; small increments remain in its fixed strip); summed half-rate and feedback differences are likewise covered. Scalar cyclic determinant endpoint corrections are exponentially small in M, and if needed their relative finite differences obey the same localization by the analytic rate representation. This paragraph concerns relative action and rates only; it does not place the large phase e^{2πiN⋅action} itself in a Wiener norm.

## 3. Application to the physical phase increment

In the exact ordinary magnetic ribbon formula (with the verified deck continuation for the chosen label step), divide the new branch coefficient by the old one in the old translated root variables. The pure phase logarithm of this relative increment consists of:

* the integer-character phase of the added unit Weyl mark at its cut;
* scalar ordinary/raw cocycle or deck terms independent of the base variables;
* the sum of actual connector ribbon differences times N;
* the magnetic midpoint terms with old/new bounded-real guiding labels (sizes O(N)) paired with the additional relative displacement at the marked dates, and the bounded additional unit label terms.

These are precisely the separated pieces of the true TRACE766/1524 connection telescope; the old large phases are not inserted into A'. The actual full-grid geometry must be used for a label step wrapping across a centered representative: ordinary W_(a+N,b)=(-1)^b W_(a,b) and W_(a,b+N)=(-1)^a W_(a,b), so in a continuing lift the small step may have an exact scalar parity adjustment on folding. Such an adjustment has no independent-date dependence. The exact wrapped root bijection and magnetic/deck scalar still must be authenticated in the chosen convention; no false periodicity from a local lift is assumed here.

Remove the integer base character and scalar angle from the phase increment log. The remaining real-on-real periodic function f(X) has bounded fixed-strip A' norm: summed ribbon terms cost N·O(|v|)=O(1), old magnetic terms cost O(N||w_c||)=O(1), and the additional unit terms smaller. Bounds (1)–(2) give

    ||f(X)−f(X^0)||_ρ≤C e^-c'R.

The factor N is exactly paid by the unit-step v=O(N^-1); no dependence on proportional clock length occurs. Since f(X^0) depends only on C_R and the exterior Fourier projection P_R is contractive,

    ||(1−P_R) f||_ρ ≤ 2 ||f(X)−f(X^0)||_ρ ≤ C e^-c'R.      (2)

This verifies the hypothesis (1) of 19fbf38c for such true phase increments once their exact wrapped label-step representation is fixed. Multiple boundedly many unit steps at separated cuts have the same estimate by superposition of localized forced equations (or one step at a time in each correctly shifted coordinate system). Thus polylog contact filters and analytic guards of the functional calculus can be applied without paying a fixed-strip norm of a large individual guiding phase. This conclusion still requires the separate signed shrinking-strip word recurrence and actual transported history finite differences to iterate discrete divergence. In particular it does not identify a complete contact-framed scalar with the original independently localized scalar cubic, and does not evaluate the exceptional r=0 coefficient or BGS universality.
