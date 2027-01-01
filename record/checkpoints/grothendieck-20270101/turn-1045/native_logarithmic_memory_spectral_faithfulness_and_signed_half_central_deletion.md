# Actual logarithmic renewal memory, spectral faithfulness, and exponentially small signed central dwell/occupancy in the sharp Half

**Scope and exact provenance.** Main `fa83288b1f7bf56c3998f97c3a9764f74e6e8ffb`. BGS-publications exact pin `2ea30e24d7c2795061d1abf4c785f4fce9c734a5`, article 07e `papers/15b-logarithmic-transients-holonomy/paper-arxiv.zip`, fetched Git blob `f2faa139b249b9338b90c704531238b08365f2ee`, archive SHA256 `d8b208f913a4ca8f9d40e98dd51b70eb761c8cafadd2175496212c5ce5c66959`. Exact TeX `sections/02-operators.tex`, `sections/03-weighted-contraction.tex`, `sections/08-signed-renewal.tex`, Theorems 3.1 and 9.1. The article's one-copy weighted contraction/renewal are checked below against existing TRACE1322/1317; do not re-register the already stronger weighted contraction as new. New is a quantitative **signed Half central slice** memory and occupancy extension, improved occupancy in the complete unmarked second trace, and zero matching of the actual exterior short-memory polynomial. Outside-dense coherent aggregate, full Half, J₂ and Sine₂ remain OPEN. No independent legs, noise, smoothing, randomized twists or absolute path sums are substituted for exact signed powers.

## 1. Audit of 07e, exact native weighted source and one-copy logarithmic memory

The article uses ordinary Weyls in modulation-first integer labels and bare exact Fourier route by \(S^T\). Its literal Fourier coefficients (including half-shifted mixed term and phase \(e^{i\alpha}=(-3+4i)/5\)) are the same fixed map as TRACE1317's true adjoint. The norm \(|l|_*\) is the sum of absolute coefficients in the eigenbasis (1,±√2), equal to \(\max(|l_1|,|l_2|/\sqrt2)\) with this scaling; other prescribed adapted norm conventions differ only by a fixed factor. Both article and registry use exact ordinary centered Weyl-coordinate projections, not positive anti-Wick aperture or shrinking coupling. The article radius 2048τN is within the no-wrap condition \(\sqrt2(7R+J_N)<N\) with \(J_N=\lceil240\tau N\rceil\); all radii used below are at most a fixed multiple, <10^6τN after norm conversion, and the same condition holds. The lifted sine-generator path expansion uses the exact ordinary sign even before modular reduction; final retained congruence with this cutoff is literal integer equality, so no sign or multiplicity is silently discarded.

TRACE1322 `native_uniform_broad_trace_delay_and_static_microscopic_pencil.md`, §Polynomial-weight improvement: in the same no-wrap chart for **every** ordinary nonscalar coordinate cutoff of adapted radius P_R bounded by C_GτN (C_G≤10^6), the dyadic weight (stable type 2^{4(k+1)}, unstable type 2^{-4(k+1)}) gives the stronger actual bound \(\|WA W^{-1}\|\le1/7\) for sufficiently large N, cond(W)≤C(1+R)^8. Indeed the source has weighted cut norm <1/8 by at most twelve admitted block neighbors, ratio ≤2^-8, physical block compression norm ≤1+δ, disallowed absolute row/column ≤.01 and exponentially small alias-tail error after polynomial similarity. This is stronger than article Thm3.1's 1/4; its hypothesis accepts the article broad aperture and actual TRACE1317 block \(A=(P_G^{(1)}-P_{sc})Q(P_G^{(1)}-P_{sc})\). This is an exact registered proof source, not a numerical weight. The text of TRACE1317's Schur renewal still uses its older O(log²N(1+loglogN)^3) norm-mixing block, so article Thm9.1 is an immediate sharpening by the already registered TRACE1322 power bound. Preserve this dependency rather than claiming new weighted theorem.

For clarity, let T be any finite contraction on dimension ≤N^M, let P be reducing only for an additional symmetry involution S if present, and split T as [A B; C D]. Suppose \(\|WA W^{-1}\|\le\theta<1\) and cond(W)≤C N^p. Write \(F(z)=I-zD-z^2 C(I-zA)^{-1}B\), and its short-memory polynomial \(F_K(z)=I-zD-\sum_{k<K}z^{k+2}CA^kB\). For \(\rho=e^{-1/N}\), \(|z|≤\rho\),

    ||F_K−F||≤C N^p θ^K,     ||F^-1||≤(1−ρ)^−1≤CN.

The second bound is exact Schur inverse as the outside compression of full contraction resolvent. For K large, F_K invertible on this disk, and the analytic determinant logarithm difference, normalized zero at z=0, equals \(\operatorname{Tr}\log(I+F^{-1}(F_K-F))\); its modulus ≤C N^{p+1+M} θ^K. Cauchy followed by multiplication by m on any compact positive m/N band costs ≤C N. The pure-inside trace is ≤N^M θ^m by algebraic eigenvalues (similarity, multiplicities). Therefore

\[
 \operatorname{Tr}T^m=-m[z^m]\log\det F_K(z)+O(N^{-D_*}),\qquad
 K=\left\lceil\frac{(D_*+p+M+3)\log N}{|\log\theta|}\right\rceil .
\]

One additional fixed exponent margin accommodates constants. If S commutes with T,P, restrict separately to S=±, apply the same bound to their inside blocks (ordinary power bound C N^p θ^k persists on a reducing subspace, even if W does not commute S), and subtract the two logdet terms. The Schur coefficient labels exactly the completed inside visits of at most K consecutive inside dates between outside dates: the exterior-origin expansion is weighted by m/j for j outside dates, since there are j possible distinguished outside dates in each original length-m labelled cycle. This exact cyclic counting holds also for periodic words; no probabilistic path law. For the native full one-copy adjoint Q remove its exact reducing scalar first, so M=2,p=8,θ=1/7. This gives article formula with sharper \(K=\lceil(D_*+13)\log N/\log7\rceil\), restoring scalar 1. It is the explicit combination of established TRACE1317+1322 and publication 07e, not a new algebraic gap. It gives arbitrary inverse-power error of the actual full signed sum, including all fragmented histories. The same coefficient identity within a signed split is available for any fixed physical cutoff to which the weighted theorem applies.

## 2. New fixed-radius root matching for the actual unmarked one-copy exterior polynomial

For the actual traceless unitary Q (dimension d≤N²−1) the logarithmic-memory polynomial is also spectrally faithful. For every fixed desired exponent D>0 choose a fixed \(1<r_*<7\) (e.g. r_*=2) and

    K=ceil((D+14) log N / log(7/r_*)).

The roots of \(\det F_K(z)\) in \(|z|≤r_*\), counted algebraically, are **exactly d roots**, and can be bijectively matched with the reciprocals of actual nonscalar adjoint eigenvalues at distance O(N^-D). All other polynomial roots have modulus >r_*. No simple spectrum, root conditioning, or bound on individual spacings is assumed. The polynomial may have degree >d; extraneous roots are asserted only outside this fixed larger circle. Thus local spectral gap-angle counting of the true Q at arbitrary inverse polynomial precision may be replaced by roots of an exact logarithmic-memory exterior operator polynomial; the outside spectral statistics are still not evaluated.

Proof. The inner inverse series is analytic on |z|≤r_* and its tail obeys \(\|F_K(z)-F(z)\|≤C_{r_*} N^8(r_*/7)^K\). The exact determinant identity \(\det(I-zQ)=\det(I-zA)\det F(z)\) holds there; first factor never vanishes since spec A≤1/7. Hence exact zeros of F are the reciprocal adjoint eigenvalues on the unit circle, with all algebraic multiplicities. At every z not an exact root, the exterior block inverse satisfies (unitary normality)

    ||F(z)^−1||≤dist(z, spec(Q)^−1)^−1.

Choose a radius δ_N between N^(-D-3) and 2 N^(-D-3), avoiding the finitely many disk tangency values, and form the union of open δ_N-discs centered at the exact roots (duplicate roots counted only when counting multiplicity). For all large N this union lies strictly inside |z|<r_*. At the boundary of each connected component, and everywhere outside this union in |z|≤r_*, the above distance is at least δ_N. The relative perturbation ||F^-1(F_K−F)||≤C δ_N^-1 N^8 (r_*/7)^K <1/2 there. Hence the homotopy F+u(F_K−F), 0≤u≤1, is invertible on all these boundaries. The analytic argument principle preserves the zero count of determinants in each component (piecewise circular boundary, include holes; any boundary intersection can be regularized by a small generic radius). It also excludes all zeros outside the union within |z|≤r_*. A connected union of at most d discs has diameter ≤2dδ_N by an overlapping-disc chain, so matching its equal-multiplicity multisets arbitrarily costs ≤2N²δ_N=O(N^-D). This proves the claim uniformly. For actual local angular counts, radial projection of those roots then displaces phases by O(N^-D); multiplicities retained and reciprocal conversion harmless. On choosing D>1 any fixed microscopic Lipschitz sum normalized by N costs ≤O(N^{2-D}) (D>2 makes this vanish even without UI). Unlike nonnormal contraction K, full Q is unitary so the distance resolvent is legitimate. No application of that distance bound is made to Half K.

## 3. Actual S-symmetric central inside slice of the sharp Half

Now fix the literal tower and static Half transfer of TRACE1974: Q=Ad U_N, V=Q⊗Q on two **traceless** adjoint tapes, difference projector P_diff retaining both tapes' ordinary centered Weyl labels (d₁,d₂) with d₂−d₁∈G mod N, G the actual adapted broad Green symmetric aperture of radius 4096τN (norm convention of TRACE1972/1974). The true K=P_diff V P_diff and tape swap S commute. Its signed trace t_h=Tr(S K^h) is exactly the proper-Half retained signed distinct primitive contribution up to the established tiny error. Use same scalar/mixed flag subtraction as TRACE1974; all individual retained labels are therefore nonscalar.

Inside I is the **S-symmetric central subset** of this same sharp difference aperture, retaining tuples for which **at least one label** lies in the centered ordinary broad norm ball of radius R0=2048τN, with that norm converted consistently with G. Because their residue difference is in G, the other label then lies in the centered ball of radius R1=R0+R_G (fixed norm-conversion factors if needed). The ordinary representatives are unique and literal equality holds after choosing them: a sum of two labels of total adapted norm R1 lies in the injective no-wrap representative ball, and any other representative differs by N times a nonzero lattice vector of length ≥Nℓ_*. This uses the genuine hard difference mask; no assertion if the difference lies in an arbitrary non-centered coset. Thus I≤P_1(R1)⊗I_2 where the P_1 aperture is nonscalar and R1<C_G τN with C_G≤10^6. The same inclusion holds for second tape. All projectors here are diagonal exact coordinate projections.

Let T=K, split (within ran P_diff) into I and its outside O=ran P_diff\ominus I, T=[A B; C D]. Its inside compression A is exactly P_I (Q⊗Q) P_I. Use W=W_1⊗I on the **enlarged** first-tape ball, with the TRACE1322 one-copy weight W_1. It commutes P_I and the first nonscalar aperture. Hence

    W A W^-1 = P_I[(W_1 A_1 W_1^-1)⊗Q]P_I|_I,
    A_1=P_1 Q P_1,
    ||W A W^-1||≤1/7, cond(W|_I)≤C N^8.

This is a genuine true two-tape signed central slice bound despite the unsolved **full broad difference** gap: the small common central coordinate ball is crucial. It does NOT control the outside where both labels can be large while their difference remains tiny. One may choose any allowed R0 with R0+R_G in the weighted chart. S commutes this new inside projection because the condition is symmetric. Applying §1 with M=4,p=8,θ=1/7 and T_±=K_± gives

    t_h = −h [z^h]( log det F_{K,+}(z) − log det F_{K,−}(z)) + O(N^-D*),
    F_{K,±}=I−zD_±−Σ_{k<K} z^{k+2} C_± A_±^k B_±,
    K=ceil((D*+15) log N/log7), h~N.

Thus remove, at arbitrary inverse power, all actual sharp Half paths spending **even one** consecutive central dwell longer than logarithmic K (and the all-central nonscalar trace). Every other step retains the actual sharp P_diff. This differs from a priori microscopic relative-difference dephasing (which leaves coherent central motion) and from the unsigned survivor rank argument; it keeps the signed seam exactly. Summing with the literal bounded canonical tent cost O(N) clocks preserves o(1) Half normalization. No parity-respecting weight is required: inside power norms already hold on either reducing parity. Outside-dense/short-excursion signed contribution remains unresolved.

## 4. New exponential signed high-inside occupancy deletion (both models)

The weighted operator norm, rather than only unweighted log-time power mixing, improves TRACE1322's prior occupancy threshold from O(m/(logN loglogN)) exterior dates with exp(−c m/logN) cost to **O(m/logN)** exterior dates with exp(−c m) signed cost. It also applies directly to the new true sharp Half central I above.

For any such finite contraction split, consider the exact inside first-return operator \(F(w)=A+w B(I-wD)^{-1}C\) analytic for |w|<1. Set \(r_N=N^{-9}\) (p=8). On |w|≤r_N, since ||B||,||C||,||D||≤1,

    ||W F(w) W^-1||≤1/7 + cond(W) |w|/(1−|w|)≤1/4

for sufficiently large N. If S commutes T,P_I, then S commutes the inside return F(w) on its range, so all eigenvalues of its ± restrictions have modulus≤1/4 by the full weighted similarity. For every integer l≥1,

    |Tr(S F(w)^l)| ≤ N^M 4^(-l),

with no operator-norm estimate on W S W^-1 needed (ordinary algebraic trace powers in parity blocks). For the one-copy case take S=I.

Let a_{h,j} denote the complete signed sum of exact labelled binary histories of the h-clock power with j outside dates (parity signed if S present). For j<h the inside-origin cyclic block expansion gives exactly

    a_{h,j}= h/(h−j) [w^j] Tr(S F(w)^(h−j)).

Each factor is either A, using one inside date, or an excursion to outside through C, arbitrary consecutive outside D times, and return B, with one w power per outside date. Counting distinguished inside dates by h rotations versus h−j choices recovers the above coefficient including all periodic labelled paths with correct multiplicity; S commutes all full block projections and maps, so signed cyclic trace is unchanged under a rotation even between different block spaces. This is the exact marked determinant/cyclic identity used in TRACE1322, now applied to the weighted small-w estimate itself.

Cauchy on |w|=r_N gives

    |a_{h,j}| ≤ h/(h−j) N^M N^{9j} 4^(-(h−j)).

For j≤c_0 h/log N with fixed sufficiently small c_0 (for example c_0=log4/40), j/h→0 and the logarithm of this bound is ≤−c_1 h+O(M log N+log h). Thus the signed entire union of histories with exterior occupancy ≤floor(c_0 h/log N) has absolute sum of its signed occupancy coefficients O(N^{M+1}e^(−c_1 h)), uniformly h~N. This is **not** a bound on the sum of absolute individual microscopic path amplitudes. For the exact one-copy adjoint after scalar deletion this sharpens TRACE1322; for the exact Half split it deletes every extensively central trajectory with very few exterior dates even if fragmented into short visits, preserving arbitrary sharp relative difference masks. Other signed unmatched classes remain open.

**Attribution/nonclaims.** TRACE1317's exact Schur renewal, TRACE1322's stronger weighted power and marked occupancy identity, TRACE1972/1974's exact Half difference aperture and signed periodic seam, plus elementary finite-dimensional determinant identity and normal unitary resolvent. Publication 07e Thm9.1 is the explicit logistical shorter-memory result and has been checked against exact main. §2 spectral root matching, §3 actual Half central slice and §4 exponential occupancy sharpening are new consequences, not a re-claim of the weighted proof. No asymptotic local BGS law, full static Half estimate, or signed J₂ evaluation is established.

## 5. Exact padded linear-companion removal after the controlled memory cutoff

The new general signed history-padding filtration of the root (publication 20e extension `general_signed_time_dependent_padding_filtration_exact_trace.md`) has a direct linear-register analogue for the actual exterior polynomial here. For fixed true short-memory coefficients M_1=D, M_j=C A^{j-2}B for 2≤j≤K+1, the exterior companion on (H_out)^{⊕(K+1)} sends (v₀,v₁,…,v_K) to (Σ_{j=1}^{K+1}M_j v_{j-1},v₀,…,v_{K-1}). It has the usual exact reciprocal determinant root relation, including algebraic multiplicities of nonzero eigenvalues. If artificially stored depth L>K is used with all extra coefficients zero, the map dropping the oldest L−K vector coordinates intertwines the padded companion with the above minimal stored register (true minimal memory may itself be smaller if additional coefficients vanish). More precisely, kernel K_j of dropping the oldest j coordinates consists of vectors supported only on those j coordinates; one padded gate sends K_j into K_{j−1} since the leading row does not read them and the shift moves them one step farther toward deletion. This identity holds for time-dependent short-memory coefficients with the same upper cutoff. Any inserted boundary that preserves every K_j gives exact quotient signed chronological trace, characteristic polynomial factor z^{dim H_out (L−K)}, nonzero Jordan blocks, and nilpotence index on the pad ≤ceil((L−K)/m), by the root's invariant filtration argument; no commuting boundary is needed. Specifically actual S_out acts identically on every stored vector and preserves every suffix kernel, so this exact signed zero-padding removal holds for the actual truncated Half exterior recurrence. This deletes only coefficients already identically zero by the controlled truncation or genuine exact padding. It is not a way to delete true nonzero CA^kB terms for free, nor an additional estimate of the exterior aggregate.
