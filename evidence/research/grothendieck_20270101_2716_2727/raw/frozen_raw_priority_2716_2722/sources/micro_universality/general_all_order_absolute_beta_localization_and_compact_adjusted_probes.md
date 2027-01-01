# Complete fixed-order absolute Beta localization and compact adjusted probes for cyclic rank-one reflection

**General estimate, not a native evaluation.** Use the exact central cyclic Jacobi rank-one transform of covariance `general_central_Jacobi_reflection_beta_duality_for_neutral_ratios.md`, source SHA256 1dbd52d901b5b2f8adafe531351421a92b2b0aca196fc322b82bd07ea8c0c2a2, especially its full mixed-ratio Dirichlet formula (12), and the one-ratio primitive from `general_uniform_absolute_beta_localization_for_reflected_positive_ratio.md` SHAb32d6a70e7a4f026ea09287ebd978ea333495fb190d4f2807e3fbc44ab5d075e. The same monotone scalar primitive yields uniform absolute integration for EVERY fixed product of bounded aligned positive microscopic determinant ratios, even different centers, on arbitrary old spectra. Large scaled Beta tails vanish after one common-root average if the old weak limit is nonempty almost surely, and all adjusted probe roots on retained compact scaled Beta domains stay in a compact nonzero-height microscopic region. No count UI or Vandermonde conditioning is assumed. The actual old signed determinant-ratio hierarchy on that region still has to be evaluated; no native Sine₂ is asserted.

## 1. Scope and uniform Poisson comparability

Consider m fixed aligned positive ratios with old prefactor Q_0=∏_(j=1)^m e^{−(b_j−a_j)} |P_U(u_j)/P_U(z_j)|²≤1, where z_j=exp[−b_j/N+i(θ+x_j/N)], u_j=exp[−a_j/N+i(θ+x_j/N)], 0<a_j<b_j fixed, x_j fixed bounded real centers, and θ one common root. Reflected products expand into finitely many subsets of analytic and conjugate branches in (12), with k analytic, s conjugate and r=k+s≥1; the empty subset is Q_0 itself. Repeated old nodes are allowed. Denominators of selected branches are among z_j or their conjugate partners ζ_j=bar z_j. Write P_{i,α} for the positive Poisson factors (1−|z_{α}|²)/|1−z_{α}p_i|² for the corresponding old eigenvalue p_i∈U(1); conjugate branches use the same factor. Every numerator difference d_{α i} in (12) satisfies |d_{α i}|≤C P_{i,α}, by the same partial fraction estimate as the one-ratio source.

For all finite N≥3, old angles and common roots, all P_{i,α} are mutually comparable with uniform constants depending only on the fixed probes. Indeed |1−z_{α}p_i|² is comparable to N^−2+dist(θ+arg p_i+x_α/N, 2πZ)^2 and 1−|z_{α}|² comparable to 1/N (fix all positive finite heights). Bounded shifts of x_α by O(1) thus change neither expression by more than fixed constants; the angular distance is Lipschitz and the N^−2 term absorbs the shift. It follows that for ANY convex combination P_i^ω=Σ_α ω_α P_{i,α} with ω in the standard (r−1)-simplex,

    |d_{α i}| ≤ C P_i^ω.                                      (1)

Also on the event of at least K old labels at unfolded distance ≤R from the common root, each such P_i^ω≥c_(R,probes) N for every ω.

## 2. Absolute Dirichlet integrand controlled radially by a single scalar primitive

Combine the r selected Dirichlet coordinates B_1,…,B_k,C_1,…,C_s into l_α≥0. Each side sum ≤1. Put

    S=Σ_α l_α/2, A=1−S, ω_α=l_α/(2S) when S>0,
    L_ω(S)=Σ_i log(1+(S/A)P_i^ω),
    F_i^ω=(SP_i^ω/A)/(1+SP_i^ω/A), H_ω=Σ_i F_i^ω.

For fixed ω, the radial range lies in [0,S_max(ω)]⊂[0,1] because both side sums must be ≤1. All following inequalities apply for interior S∈(0,1). Since the real part of each resolvent equals (P_{i,α}−1)/2,

    Re D_i=A+SP_i^ω, |D_i|≥A+SP_i^ω.

By arithmetic–geometric mean, the two Dirichlet residual weights (1−ΣB)^((N−1)/2)(1−ΣC)^((N−1)/2) are ≤A^(N−1) (if one side is empty its sum is zero). Thus product weight times |F|=weight times ∏|D_i|^−1 is ≤ A^−1 exp[−L_ω(S)]. The exact derivative identities from the one-ratio source are retained for each fixed ω:

    0≤H_ω≤L_ω,     L'_ω(S)=H_ω/(S A).                        (2)

For a block R of any partition of the r selected marks in covariance (12), put d=|R|≥1. By (1) and the denominator bound its absolute rational mark sum (including factorial (d−1)!) is at most

    C_d S^−d Σ_i (F_i^ω)^d ≤ C_d (H_ω/S)^d.                   (3)

The second inequality uses nonnegativity: Σ_i f_i^d ≤(Σ_i f_i)^d for every integer d≥1. Multiplying over all blocks of the partition, the sum of their sizes is exactly r; then summing the fixed finite number of partitions shows the entire complex bracket is bounded by C_r H_ω^r/S^r. No assumption of cancellation or same-index independence has been made. The positive unreflected prefactor Q_0≤1 can only decrease this absolute bound.

In coordinates l_α=2Sω_α, with ω_r=1−Σ_(α<r) ω_α, the ordinary Lebesgue measure dl_1…dl_r is 2^r S^(r−1)dS dω_1…dω_(r−1); for r=1 direction space is a single point with unit volume. This follows directly by pulling out (2S) from each of the r−1 directional columns in the Jacobian and summing the remaining row components Σω=1. The actual radial interval may terminate before1, but enlarging the positive bound to S∈[0,1] is harmless. Combining (2),(3), the full absolute selected term in (12), after radial integration for any fixed direction, is at most

    C_r ∫_0^1 H_ω(S)^r/(S A) exp[−L_ω(S)] dS
      = C_r ∫_0^1 H_ω(S)^(r−1) L'_ω(S) exp[−L_ω(S)] dS
      ≤ C_r ∫_0^∞ l^(r−1)e^−l dl = C_r (r−1)!.             (4)

The direction simplex has finite volume independent of N, so the entire absolute term is uniformly bounded. For the radial tail S≥T/N (zero if T/N≥1), the bound in (4) is instead

    C_r ∫_(L_ω(T/N))^∞ l^(r−1)e^−l dl.                      (5)

If a direction has S_max(ω)<T/N its actual contribution is zero. Since all P_i^ω>0, L_ω is increasing from0 to∞ and the substitutions are valid for every old finite spectrum. Sum over the at most 2^(2m) selected subsets to obtain the uniform absolute bound for the complete fixed hierarchy; the completely empty subset has no beta tail.

On the local event of at least K old labels within R of the common root, L_ω(T/N)≥K log(1+c_RT) uniformly in ω for N>2T. The incomplete Gamma integral in (5) equals e^(−l_0) times a fixed polynomial of degree r−1 in its lower endpoint l_0 (for integer r, use repeated integration by parts), and is decreasing in l_0. Thus the tail there is O((1+log(1+T))^(r−1)(1+c_RT)^−K). On the complementary event use (4). If the old common-origin weak law is nonempty a.s., first take K=1 and R large, then N→∞ and T→∞ at that fixed R, and finally R→∞. As in the preceding one-ratio source, finite intensity of the stationary weak limit ensures fixed endpoints have zero mass and the local count event probabilities converge. In component-density-positive laws every fixed K is available. The retained set S≤T/N implies every l_α≤2T/N. Conversely the excluded domain with any l_α>2T/N lies in the same tail. No square counts or inverse spectral gap regularity enter.

## 3. The actual adjusted roots stay in a compact microscopic probe domain

On the retained set S≤T/N, all coordinates are O_T(1/N); for N>4T each side sum<1. Use the exact Laurent numerator R(a) of covariance §6,

    R(a)= ∏_j (1−z_j a) ∏_l (1−ζ_l/a) ·
          [1+Σ_j B_j z_j a/(1−z_j a)+Σ_l C_l ζ_l/a/(1−ζ_l/a)].

Here j,l run over selected branches, z_j have their common center e^(iθ) times bounded microscopic shifts, and ζ_l the conjugate center e^(−iθ) times bounded microscopic shifts. This gives a polynomial a^s R(a) of degree exactly r=k+s on the retained set: its constant term is ∏_l (−ζ_l) times (1−Σ C), nonzero; its highest term is ∏_j(−z_j) times (1−Σ B), also nonzero. Empty-side cases use the empty product1 in the same formulas. There are exactly s roots inside the unit circle by the argument principle already established in covariance §6, and k outside.

Let r_max be the maximum modulus among the original selected denominator radii (strictly less than1). On the open annulus r_max<|a|<r_max^−1, every |z_j a|<1 and every |ζ_l/a|<1, so the real parts of both kinds of resolvents are strictly greater than −1/2. Their nonnegative weights sum≤2. The combined bracket in R has strictly positive real part; original denominator factors are nonzero there too. Hence the adjusted denominator radii (the interior roots themselves and inverses of exterior roots in the factorization) all have modulus ≤r_max. Thus their heights are bounded below by the MINIMUM original positive microscopic height, not merely nonzero.

Moreover all r roots are within O_(T,probes)(1/N) of a_0=e^(−iθ), the common original spectral angle. All original poles z_j^-1, ζ_l are themselves within C_0/N of a_0. For any a outside |a−a_0|≤R'/N with R'>2C_0 and N large, z_j bounded away from0 and

    |z_j a/(1−z_j a)| ≤ 1+C N/(R'−C_0),
    |ζ_l/a /(1−ζ_l/a)| = |ζ_l/(a−ζ_l)| ≤ C N/(R'−C_0).

These inequalities follow from the exact identity z_j a/(1−z_j a)=−1+(1−z_j a)^−1 and distances to the original poles. The second extends at a=0 by continuity although a^s clears its Laurent denominator. The sum of the coordinates is at most 2T/N. Choosing R' sufficiently large in terms of T and the probes makes the weighted resolvent sum strictly <1/2 uniformly in this outer region for large N. None of the original poles lies there either. Thus a^s R(a) has no roots outside the R'/N disk except potentially a=0, already excluded by its exact constant term. This is a true polynomial root estimate, with no numerical inversion condition or root-spacing assumption. Since the roots are near a_0 and outside the forbidden annulus, resulting adjusted arguments and heights in unfolded coordinates range over one fixed compact domain away from the real line. Repeated adjusted roots are permitted; covariance's rational formulas and analytic limits handle them without dividing by small root gaps.

On compact retained domains, the derivatives themselves have the correct microscopic powers before integration, just as in the one-ratio argument. The full positive product Q_0 contains at least one aligned factor and therefore Q_0≤exp[−c N^−1 Σ_i P_{i,α_0}] for a fixed original probe α_0. By comparability this controls N^−1Σ P_i^ω uniformly in ω, while A≥1/2 and each mark factor contributes at most C N times a power of this smoothed field. Integrated over r coordinates of size O(1/N) these powers cancel, so no additional UI of high microscopic derivatives is needed to justify compact-domain integration of already controlled actual signed probe tests. This is a uniform boundedness statement; it does not assert convergence of signed ratio phases from old unmarked local laws when canonical PV gauge escape remains possible.

**Open native step.** The exact beta localization plus residue factorization is now uniform for the COMPLETE hierarchy, without using the non-Hermitian exterior negative-mass criterion (which finite CUE adverse diagnostics suggest far too stringent). The literal native reflected-output problem is evaluation of its actual old shifted signed ratio and rational derivative hierarchy on bounded microscopic probe regions, with one common root only. No such native signed estimate or proof of nonempty/unit-density components has been supplied by this argument. Neither global macro convergence, nor small-degree eigenvector conditions, nor the known native short trace prefix imply the remaining tests. This is an exact stable finite representation, not a conclusion of weak Sine₂ or J₂.
