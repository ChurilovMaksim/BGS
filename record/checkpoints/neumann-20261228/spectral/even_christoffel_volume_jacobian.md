# Exact even reciprocal-angle Jacobian, universal lower bound and independent-angle pushforward

Companion to the complete even inverse theorem (candidate source SHA-256 f21a1778d9acacc78235156b3edc4af8f1f1d8b1d52239510a76980004f88125); no new external analytic import.

Let N=2m and retain the anchored angles, common parity Toeplitz moment matrix T, normalized reciprocal amplitudes A, sign ε_j=(-1)^j and alternating angular gap sum σ of that result. For each parity choose one reference label (e.g. 1,2). For each remaining label in that parity put L_j=log(A_j/A_ref). Together, (L,σ) are global coordinates on the image of the specified open amplitude polytope in the two parity log charts, times (0,2π). In these coordinates the exact positive volume Jacobian is

    |det ∂(L,σ)/∂(t₂,…,t_N)| = ((m−1)!)² tr(T⁻¹) ≥ m ((m−1)!)².       (J)

Equality holds precisely for the interlacing union of two regular m-clocks (arbitrary relative phase), including the vacuous two singleton clocks m=1. The factor tr(T⁻¹) is generally not constant. In particular for N=4, if either parity comprises two non-antipodal nodes, equality is strict, whereas equality holds for all interlacing rectangles. The lower bound is for the volume determinant, not for the smallest singular value and not a uniform global Lipschitz inverse.

Proof. For m≥2 collect the cosine and sine rows of frequencies 1 through m−1 in the column C(t); C′=R C with constant invertible block-diagonal generator, |det R|=((m−1)!)². Let W have columns ε_j A_j C(t_j). Write h=δt, v=δlog A and ρ_j=ε_j A_j. Differentiating the nonzero moment equations gives Wv+RWh=0. Here W1=0. The zero-mode row ρ is independent of the N−2 nonzero rows: a linear dependence would be a nonzero trigonometric polynomial of degree ≤m−1 vanishing at N distinct angles, impossible by the consecutive-band Vandermonde minor. Thus W has rank N−2 and ker W is spanned by 1 and a vector b normalized by ρb=1. As K(t)=v_m(t)*T⁻¹v_m(t) interpolates 1/(2A_j) and has Fourier constant tr(T⁻¹), annihilation of the nonconstant rows gives

    εb = 2 Σ ρ_j b_j K(t_j)=2 tr(T⁻¹).

In the left side v=J δL, where J first sets the reference log entry in each parity to zero, then subtracts the appropriate normalized parity mean from every entry of that parity. Thus u_o J=u_e J=0 for u_o,j=2 A_j 1_odd(j), u_e,j=2 A_j 1_even(j). The full change x↦(x_j−x_ref on the two parity blocks, u_o x,u_e x) has absolute determinant one: within each parity, adding the appropriate linear combination of difference rows to the weighted mean row replaces it by the reference-coordinate row because the normalized weights sum to one. Hence |det WJ|=|det[W;u_o;u_e]|. This is nonzero: on the kernel basis (1,b), the last two rows have determinant u_e b−u_o b=2ρb=2.

On the right use also the anchoring row a=e₁ᵀ and the alternating row ε=dσ. Since a1=1 and ε1=0, their two-by-two determinant on (1,b) is εb=2 tr(T⁻¹). Taking the ratio of these augmented determinants (extend the same kernel basis by any complement) gives

    |det[W;a;ε]| / |det[W;u_o;u_e]| = tr(T⁻¹).

The moment differential, together with the anchoring and σ rows, now proves (J); moving a row, selecting t₁=0 or reversing the ordering only changes signs. For m=1 the formula reads 1=1. Finally tr(T)=m, so the positive eigenvalues give tr(T⁻¹)≥m by Cauchy, with equality only if T=I. Then each parity Vandermonde matrix weighted by √(2A_j) is unitary: diagonal norms force all A_j=1/(2m), and vanishing pairwise Dirichlet kernels imply that all pairwise ratios within a parity are nontrivial m-th roots of unity. Conversely the two rotated interlacing regular clocks have uniform weights and T=I.

Reference law. If N points are iid Haar on the circle, root at a preselected original label, rotate it to zero and order the others. Then (L,σ) has density

    (N−1)! / [(2π)^(N−1) ((m−1)!)² tr(T⁻¹)]

on the exact global coordinate image, with respect to dL dσ and T evaluated at the inverse configuration. This contrasts with the odd-dimensional constant full log-volume Jacobian of TRACE-2072. No independence of L and σ is inferred, and iid angles are an auxiliary comparator only. The alternating phase σ alone is distributed as 2π times a Beta(m,m) variable, by the elementary uniform gap simplex and slicing its two parity sums. Conditional on σ, the two ordered gap groups are independent uniform simplexes of their respective totals (a gap-coordinate fact, not an assertion about L). These yield independent normalization checks on (J).
