# Actual Half forces an entire plateau of signed escape-plus-delay at exactly zero angle

Use the actual static 41-power double-tape compression K=PVP, V=Ad U_N⊗Ad U_N, on P of the two-traceless sector, its commuting swap S (eigenvalues ±1), and t_h=Tr(SK^h) throughout. Let d_S=Tr S=N²−1. For a fixed 0<a<b let 0≤W_N(h)≤M with support a≤h/N≤b; the native Half weight is W_N(h)=16(1−4|2h/N−3/2|)₊², a=5/8,b=7/8. Put D_N=N⁻²∑W_N Re t_h. This note does not prove D_N→0 for the literal map. It replaces a scan over rectangular eigenvalue boxes or over scattering angles by **one prescribed scalar response** at the true phase +1. It also supplies a sharp limitation at radial depths below N⁻².

For s>0 set r=exp(−s/N), R_r=(I−rK)⁻¹ on the marked input space, and

    Z_N(s)=N⁻² (Re Tr[S(I+rK)R_r]−d_S).

**Theorem.** Suppose liminf D_N≥η>0 on a subsequence. For each fixed k≥0, each C>0 and any 0<s_N≤C with N s_N^{k+1}→∞, uniformly throughout s∈[s_N,C] on that subsequence,

    liminf inf_{s_N≤s≤C} (−1)^k Z_N^{(k)}(s) ≥ 2η a^k exp(−bC)/M.     (1)

In particular at *any one* chosen depth 1−r with N⁻²≪1−r≤C'/N, including r=exp[−1/(N log N)], the signed difference of the following two true observable channels must exceed d_S by a positive multiple of N²:

    Re Tr[S(I+rK)R_r] = (1−r²) Tr[S R_r*R_r]
                         + r² Tr[S R_r* J*V*(I−P)VJ R_r].             (2)

Here J includes the physical marked input space into the full two-traceless space; terms are signed parity differences of squared Hilbert-Schmidt norms (internal residence and actual external escape). The dc level d_S must be subtracted: it is present even at K=0. The left side of (2) also equals ∑_{λ,+}(1−r²|λ|²)/|1−rλ|² minus the corresponding sum in parity −, with algebraic multiplicity, including unit eigenvalues. No moving angular root, resolvent norm estimate, whole-frame design, choice of per-eigenvalue phases, or semisimplicity away from the boundary is needed. If at a selected permitted r_N that signed response is ≤d_S+o(N²), the actual canonical **proper-Half** vanishes. No conclusion about other contributions of the full signed J₂ is asserted.

**Proof.** The finite-compatible-root square plus the sharp cyclic integer fold of TRACE1972/1974 gives uniformly Re t_h≥−1−o(1) on 1≤h≤N³. Specifically the center is zero for k=2, all h; (nonprimitive) twisted-orbit integer selection equals the static seam cut by the h-independent no-wrap aperture estimate, and telescoping the actual one-step unitary error costs ≤C N⁶(2h) ε_N(1+ε_N)^{2h} with ε_N=2^{-ceil(64τN)}. See §1 of `native_half_scattering_phase_excess_on_every_microscopic_arc.md`. No large-time primitive-trimming estimate is claimed outside the original canonical band. For h>N³ use |t_h|≤N⁴. Zero-angle resolvent on the open disk gives an absolutely convergent power series:

    (−1)^k Z_N^{(k)}(s)=2 N⁻²∑_{h≥1} (h/N)^k exp(−s h/N) Re t_h.

On the chosen band the nonnegative weight above is ≥a^k e^(−bC). Add 1+o(1) to Re t_h for all h≤N³ before comparing it with that constant times W_N/M; the cost of the pedestal after normalization is O_{C,k}(1/(N s_N^{k+1})). One elementary uniform bound is to integrate the unimodal g(t)=t^k exp(−s t) on [0,∞): N⁻¹∑g(h/N)≤∫g+2‖g‖∞/N≤C_{C,k}s^{−k−1}. For very long h>N³, N s_N^{k+1}→∞ implies eventually s_N≥1/N, so exp(−s_N h/(2N))≤exp(−N/2); the complementary half of the same exponential bounds the entire remaining polynomial moment by O_{C,k}(N^{k+2}), absorbed by the exponential and the trivial dimension bound. This proves (1); Re t_h≥−1−o(1) on the literal band also ensures D_N≥−O(N⁻¹), as needed for the sufficient condition. For (2) the exact congruence R_r*[(I−r^2 K*K)]R_r = Re[(I+rK)R_r] follows by multiplication. Split I−r²K*K=(1−r²)I+r²J*V*(I−P)VJ and use [S,K]=[S,K*]=0. Schur triangular trace gives the eigenvalue version without any change of norm or loss due to nonnormality.

**Why the radial threshold cannot be removed by moment positivity alone.** For every N let K₊ include N copies of exp(−1/N) and K₋ one copy of 1; add any zero eigenvalues to fix dimension imbalance d_S=N²−1 if desired. All are contractions of polynomial dimension; t_h=N exp(−h/N)−1 and 1+t_h>0 for **all** h≥1. For the canonical W, D_N→∫_{5/8}^{7/8} w(2u) exp(−u)du>0. Nevertheless

    Z_N(s)=2N⁻¹/[exp((s+1)/N)−1] − 2N⁻²/[exp(s/N)−1].

Thus Z_N(c/N)→2−2/c, and Z_N(s_N)→−∞ if N s_N→0. For every fixed derivative order k, at s_N~c N^{-1/(k+1)} the two terms in (−1)^k Z_N^{(k)} tend to 2k! and −2k!/c^{k+1}: this follows by the Riemann sum (s/N)∑(s h/N)^k exp(−s h/N)→k! as s/N→0. For c<1 the sign reverses despite the genuine positive-band excess of the example. This is a sharp **abstract** countermodel for each order, not a physical negative eigenvalue claim. If uniform constraints on the actual unit spectrum eliminate the obstruction, that would be additional information not provided by the signed moment pedestal. No interchange of s→0 and N→∞ is made.

**References and distinct scope.** Main `93a887efd5f107cd0821a77f5b110bd7ad9651b8`, `mathematics/fixed-map/native_proper_period_displacement_exact_cyclic_difference_fold.md` (integer fold and telescoping), `native_prime_power_unique_center_and_signed_static_difference_seam.md` (center and parity subtraction), plus the two same-wave companions for the earlier unsigned-count distinction, exact literal weight and boundary-angle scattering measure. Formula (1) is for one positive spectral observable using its *radial derivatives at a fixed angle*, not the fitted Taylor coefficients of an angular phase primitive. Neither CI, independent gate checking, nor a physical limit is replaced by this reduction.
