# Actual homoclinic periodization cancels the first-order tails: a doubled exponential error in the winding phase

**Native candidate; independent review required.** Let S be the exact forward bare cat, λ=3+2√2, H0=log λ. In TRACE1250 use the original fixed physical coupling, actual full W6 phases and complete finite rooted group G_d. Let physical conjugacy from bare to actual map be K (avoid confusion with H0); actual product charts have C^{1,.995} regularity and K has leaf-coordinate Hölder exponent β>1−10^-7 as in bb7a/806af14a. Put α=.99. For integer n, write a(n)=−P_s n mod Z² and a_d(n)=(S^d−I)^−1 n. Define actual finite/infinite action differences as TRACE1250:

    Δ_d f(z)=Σ_{j=0}^{d−1}[f(S^j(z+a_d(n)))−f(S^j z)],
    C_f(z,a(n))=Σ_{j∈Z}[f(S^j(z+a(n)))−f(S^j z)],   z∈G_d.

For the **literal stationary potential Vτ** H1–H2, we prove the sharper bound

    |Δ_d Vτ(z)−C_Vτ(z,a(n))| ≤ C d(1+|n|)^{2α} λ^(−α d).               (1)

The result holds for every integer d≥1 and winding n, with constants dependent on the fixed map. Compared with the old λ^(−αd/2) truncation, this is a genuine doubled exponential rate for the finite-to-infinite physical action. It follows from exact periodicization and mixed leaf differences, not from improving the separate one-tail estimate. In particular at d≈2log_λ N the level-N exponent error is O(polylog N N^(-.98+1.98c)) for windings |n|≤N^c with fixed c<.49. This does NOT establish any corresponding finite weighted grid quadrature against the exact Haar phase or an unweighted zero pin bound. Those remain genuinely separate issues. The result below gives the exact remaining quadrature at this improved precision.

## 1. Mixed rectangular regularity of the actual action

A small bare rectangle through any z in the two linear eigenleaf directions maps by K to a true local product rectangle through Kz. Its stable profile depends only on the bare stable label and its unstable profile only on the bare unstable label: K carries each whole stable or unstable leaf into the corresponding physical leaf, and intersections are unique on the bounded cover. In a true product chart Ψ the local expression therefore has form

    K(z+u e_u+s e_s)=Ψ(f_z(u),g_z(s)).                                  (2)

No differentiability of K is asserted; the two one-variable functions are uniformly C^β on that chart, by true chart inverse Lipschitz bounds and the original Hölder K. The physical chart Ψ is C^{1,.995} (bb7a §1). If F is a uniformly C^{1,.995} function of two blocks U,V, its rectangular difference obeys

    |Δ_U Δ_V F| ≤ C min(|ΔU| |ΔV|^.995, |ΔV| |ΔU|^.995)
                 ≤ C (|ΔU| |ΔV|)^.995                                  (3)

on bounded sets: integrate its U-derivative difference along U, or its V-derivative difference along V, using the other coordinate's Hölder bound. Combining separate Hölder maps in (2) with (3) gives C(|u||s|)^α, since .995β>.99.

Verify the needed actual functions rather than applying a generic mixed claim to all Hölder potentials. In exact_homoclinic_potential H1, the uniquely bounded stationary corrections u(z),u(Sz) are the q-coordinate displacements of the genuine structural conjugacy K at z,Sz. Indeed the equivariant near-identity physical orbit of K(z) is a bounded real correction to the same bare orbit, solves the actual generating-function stationary equation, and hence is the unique bounded stationary solution L8; uniqueness also fixes the appropriate lifted coordinate. The real potential H1 is

 Vτ(q,p)=Rτ(q+u(z),3q+4p+u(Sz))−(3/4)u(z)^2+(1/4)u(z)u(Sz).

Locally u(z)=physical q(Kz)−q(z) and u(Sz)=physical q(K(Sz))−(3q+4p). The latter physical endpoint is obtained from Kz by the smooth actual one-step map and a fixed compatible lift. Thus Vτ in a chosen product chart is a C^{1,.995} function of the two separate blocks (u,f_z(u)) and (s,g_z(s)). Rτ has the actual C² smoothness on the real cover, uniformly in these bounded coordinate neighborhoods; integer gluing in H1 maintains periodicity. The quadratic displacement terms are smooth functions of the same four coordinates. Consequently Vτ is uniformly Hölder and has mixed differences

    |Vτ(z+u e_u+s e_s)−Vτ(z+u e_u)−Vτ(z+s e_s)+Vτ(z)|
                     ≤ C (|u| |s|)^α.                                  (4)

This also extends to arbitrary real u,s: if both magnitudes are bounded below by the fixed local chart radius use boundedness; if only one is large use the uniform directional Hölder bound for the other uniformly over basepoint; if both small use (2)–(3). The same proof gives (4) for the actual physical inverse-unstable log potential pulled back to the bare labels: the physical tangent field is C^{1,.995}, the one-step map smooth, its positive multiplier bounded away from zero. By the Livšic identification TRACE1249, the p0 potential differs from this physical log potential by a Hölder coboundary; the latter contributes precisely zero to both periodic differences Δ_d and full homoclinic sums C_f, by telescope and summable tails. No corresponding mixed smoothness of arbitrary p_h or θ_h is required.

## 2. Exact periodization and cancellation

Choose homoclinic representatives

    b_j = −λ^(−j) P_s n for j≥0;  b_j=λ^j P_u n for j<0.

They represent S^j a(n); the two expressions at a given date differ by the integer S^j n, and we consistently use the decaying one on each half-line. For every j=0,...,d−1 the exactly summed real vector is

    Σ_(k∈Z) b_(j+kd)
      = −λ^(−j) P_s n/(1−λ^-d) + λ^(j−d) P_u n/(1−λ^-d)
      = S^j a_d(n).                                                      (5)

So the two half-lines periodize to one stable and one unstable displacement s_j,u_j, with |s_j||u_j|≤C |n|² λ^-d. Since z∈G_d, all basepoints S^(j+kd) z equal S^j z mod Z². Regroup the absolutely summable infinite difference by j, then by the stable and unstable groups of (5). The difference between the finite increment with s_j+u_j and the sum of its two separate increments is bounded by (4), producing C |n|^(2α) λ^(-αd) for EACH date. Within the all-stable group the sum differs from its first term by a vector ≤C|n| λ^(-j-d). By ordinary C^α and the geometric sum of the individually omitted increments, the difference between the single stable increment and the complete sum of stable increments is ≤C |n|^α λ^(-α(j+d)). The all-unstable group identically has leading term b_(j-d), remainder ≤C |n| λ^(j-2d), error ≤C |n|^α λ^(-α(2d-j)). These are *already* exponentially smaller than the original first-order half-clock errors; there is no cutoff of the actual action. Sum over j: the mixed contribution is C d |n|^(2α) λ^(-αd); the within-group sums are C |n|^α λ^(-αd). This proves (1) including n=0 trivially, and the same for the inverse-unstable potential.

## 3. Complete physical autocorrelation versus the same weighted finite grid of the infinite action

Retain exact p_h, θ_h of TRACE1250, h=(2πN)^-1. Their sup estimates are ||p_h−p0||∞≤Ch², ||θ_h||∞≤Ch, with a uniform positive Hölder exponent on bare labels (TRACE1249 and true W6 ground estimates). For the small remainder p_h−p0, the finite sum difference costs Ch² d. In its infinite sum take first C(log(3N)+log(2+|n|)) dates in absolute chronology, then use its uniform Hölder tail to get arbitrary N^-2 accuracy by increasing C. Thus its whole difference costs O(h²(d+log N+log(2+|n|))). Similarly θ_h costs O(h(d+log N+log(2+|n|))) (its phase is not multiplied by N). The p0 coboundary part cancels as above, and the improvement (1) applies to its physical cohomologous representative. The finite bare refinement Q_d(a_d(n))−Q∞(n) is exactly the scalar of TRACE1250 (2), of modulus modulo one bounded by C |n|² λ^-d. We may actually keep that entire scalar as a prefactor e(N (Q_d−Q∞)), rather than bound it by its smallness.

Let π_d,h be the genuine positive periodic Gibbs law on G_d (weights exp(S_d p_h)/Z_d,h). Let A_n(z) be exactly the full infinite-homoclinic integrand of TRACE1250 (4) applied to 1, i.e. e(N[Q∞(n)+ω(z,n)+C_Vτ]) exp(i C_θh) exp(C_ph/2). Its genuine infinite equilibrium integral is zero at every n≠0 by the exact Haar theorem. Define

    E(d,N,R)= C [ N d (1+R)^(2α) λ^(-α d)
             + (d+log(3N)+log(2+R))/N + e^(-c d) ].                     (6)

When E=o(1), (1) and the preceding estimates give the uniform comparison for |n|≤R

    C_(N,d)(a_d(n))/H_(2,N,d)
         = e(N[Q_d(a_d(n))−Q∞(n)]) ∫ A_n(z) dπ_d,h(z) + O(E(d,N,R)).    (7)

There is no polynomial R prefactor from the real exponential. To see this use relative error: the finite phase and modulus factor of TRACE1250 (5) differ after removal of the exact bare scalar by a multiplicative factor exp(O(E)), so the absolute error is ≤CE times exp(Δ_d p_h/2). Its integral under the finite law is ≤1 by Cauchy–Schwarz and the PERMUTATION z↦z+a_d(n). The exact W6 relative remainder also costs e^-cd by the same Cauchy bound. Normalization by C(0)=Z_d,h(1+O(e^-cd)) preserves this. Equivalently one can bound the bare scalar by N R² λ^-d if it is desired to remove it; the absolute autocorrelation never needs this loss.

At d/L→2, L=log_λ N, and R=N^c for fixed c<.49, (6) tends to zero with a positive power, up to logarithms. More generally the first term of E is small as soon as α d H0 > log N + 2α log(1+R) with a fixed proportional margin. This is a substantial precision gain over the separate-tail physical phase bound in TRACE1250. It is not a new decay estimate of C_(N,d): the infinite integrand in (7) is still averaged against π_d,h, NOT the Haar-phase equilibrium ν_h. In particular at D_d≈N² the physical grid spacing ≈N^-1 is of the same order as the bare carrier frequency N; replacing ∫ A_n dπ_d,h by ∫ A_n dν_h=0 requires a new signed lattice quadrature or other genuine mechanism. Ordinary weak convergence or a fixed-Hölder quadrature estimate is not sufficient. For the zero-pin energy at d≈2L, a Fejér peak based only on uniform small Fourier errors for |n|≤N^c (c<.49) would also yield at best |Tr|²≤D_d O(N^-2c)≈N^(2−2c), larger than N. So (7) neither forces the critical marked trace to be o(√N) nor supplies the missing full BGS result.
