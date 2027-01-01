# Axis-eliminated native mixed Ward kernel and exact hook anti-diagonal amplitude on physical clock lines

**Result (exact identity, not a native estimate).** The original canonical unmatched response can be written entirely in mixed marker coefficients, without imposing any false absolute or pointwise condition on low clock axes. After the exact double marker division, the bulk term becomes simply a difference of two TOTAL marker-degree anti-diagonals on L=N−1 and L=N+p−m−1, while seam/isolated terms are three explicit anti-diagonal moments. The actual source of these anti-diagonals is the complete native hook-character Gram, after rational matched renormalization. This identifies a minimal signed amplitude target at physical clocks/cutoff, complementary to the connected-power localization cb5ca110. The CUE strict interior connected Ward alone is insufficient even for deterministic unitary spectra (explicit clock example below). No genuine bound on native hook anti-diagonal amplitudes is established here.

## 1. Eliminate both axes using exact one-source identities

Use TRACE1212: Z_U exact neutral actual ratio, Z_match=R L_N exact primitive matched selection, E=(Z_U−Z_match)/R, support p≥max(a,b), E(x,1,S)=E(x,T,1)=0. Thus at each p its coefficient row/column sums vanish, and exactly

    E=Σ_(p≥1,a≥1,b≥1) e_(p,a,b) x^p (T^a−1)(S^b−1).

This reconstructs axis and constant coefficients from ALL mixed coefficients (including mixed a+b>N); no assumption that axes small or that mixed coefficients above admissible triangle can be dropped BEFORE reconstructing the axes. The original projection H_N on raw ratio means retain lower source a+b≤N then reconstruct reflected upper from strict lower, not applying reflection to already complete upper raw coefficients. For monomial x^p T^a S^b R, original unscaled represented mixed derivative M_m is TRACE1212 Eq(2), zero p>m, otherwise A=m−p≥0:

    M_m(p,a,b)=min(A,(N−a−b)_+)+ab[1_(a+b=N)+1_(p=m,a+b<N)].

Apply the exact centered rectangle in a,b from the mixed representation (subtract both axis terms and add constant). For c any integer define

    Λ_c(a,b)=(c−a−b)_+−(c−a)_+−(c−b)_+ + c_+
               =length([0,a] ∩ [c−b,c]) ≥0.

The last equality follows by intersecting the two intervals (zero if c<0; otherwise the graph of convolution of two interval indicators is the triangular positive-part difference). Since min(A,(N−L)_+)=(N−L)_+−(N−A−L)_+, the centered bulk rectangle is Λ_N−Λ_(N+p−m). The ab seam/isolated terms vanish on axes and remain unchanged. Consequently the ACTUAL normalized-unmatched unscaled clock is exactly

    K_un(m)=Σ_(p≤m,a,b≥1) e_(p,a,b) [Λ_N(a,b)−Λ_(N+p−m)(a,b)
                          +ab(1_(a+b=N)+1_(p=m,a+b<N))].     (1)

This is a signed formula in complete mixed coefficients alone; its kernel is a difference of positive triangular interval overlap kernels plus exact seam. For p≤m−N and p≤floor((N−1)/2), both Λ_N and Λ_(N+p−m) are zero (a+b≤2p<N and c≤0 respectively), seam/isolated absent, so exact low-shell null also visible termwise. Crucially mixed a+b>N can contribute via Λ_N even if raw high numerator term itself excluded, because its axis counterparts are needed by identities; comparing only strict interior marker coefficients is not sufficient.

## 2. Double marker quotient anti-diagonal identity

Since E=(1−T)(1−S) D formal, D clock-p marker degrees ≤p−1 each. Define for all integer L, with out-of-range coefficients zero,

    B_(p,L)= [x^p z^L] D(x,z,z) = Σ_(a+b=L) d_(p,a,b),
    H_(p,L)= [x^p z^L](D_T D_S D)|_(T=S=z) = Σ_(a+b=L) ab d_(p,a,b).

Apply forward differences Δ_aΔ_b to the monomial M_m of §1 instead of centered rectangle of E. Bulk min difference is 1_(a+b=N−1)−1_(a+b=N+p−m−1), because Δ_L²(c−L)_+=1_(L=c−1) exactly on integer L. For persistent seam term ab δ_(a+b=N), differences yield

    S_p = H_(p,N−2)+(N−1)B_(p,N−2)
                    −2H_(p,N−1)−(N−1)B_(p,N−1)+H_(p,N).

Indeed at L=N−2 only double shift lands on seam giving (a+1)(b+1)=ab+N−1; at L=N−1 two shifts with negative sign total 2ab+N−1; at L=N only original ab. For p=m the isolated plus seam combines ab 1_(L≤N). Its double difference is 1 when L≤N−2, −ab−(N−1) when L=N−1, ab when L=N, and zero otherwise. For p<m there is no isolated term. Consequently the exact clock response is

    K_un(m) = Σ_(p<m) [ B_(p,N−1)−B_(p,N+p−m−1)+S_p ]
                + Σ_(0≤L≤N−2) B_(m,L)
                    −H_(m,N−1)−(N−1)B_(m,N−1)+H_(m,N).      (2)

The p=m bulk difference cancels; no double counting equality seam. The sum over p≥1 as D_0=0. This is an explicit amplitude target: the two line-samples of first anti-diagonal, three fixed seam anti-diagonals, and one partial-degree cumulative at output p=m. No full bivariate coefficient table needed. Weighting m in canonical band and dividing by N² gives the missing signed J₂ correction (matched plateau already separately evaluated). Equations (1)–(2) are exact equivalent functions of the actual unmatched coefficients; not an asymptotic estimate.

## 3. Actual hook Gram content and self-inverse finite-difference Ward

For the original physical unitary write D_U(z)=Σ c_a z^a and 1/D_U(z)=Σ h_b z^b. One-shore ratio coefficient F_p(T) is Σ_(a≤min(p,N)) c_a h_(p−a) T^a, F_p(1)=0 for p≥1. Its marker quotient A_p(T)=F_p(T)/(1−T) has coefficients

    A_(p,j)=Σ_(a≤j)c_a h_(p−a)=(-1)^j s_(p−j,1^j)(U),
    0≤j≤min(p−1,N−1),                                      (3)

by exact Pieri hook expansion (same algebra as CUE Ward, without Haar orthogonality). Thus

    (Z_U−1)/[(1−T)(1−S)] = Σ_(p≥1) x^p A_p(T) conjugate(A_p)(S),
    D = [Σ x^p A_p(T) conjugate(A_p)(S) − A_match(x,T,S)]/R,
    A_match=(Z_match−1)/[(1−T)(1−S)].

The raw hook coefficient matrices are genuine positive-semidefinite rank-one Gram at each p, but the anti-diagonal sums with j+k fixed are signed complex correlations (real total), not positive diagonal energies. Nor is the R renormalized difference positive. On diagonal T=S=z, the exact inverse rational multiplier is particularly simple:

    R(x,z,z)^−1=(1−x)(1−xz²)/(1−xz)²
                 =1−(1−z)² x/(1−xz)².                      (4)

Therefore B_(p,L) of (2) is obtained from the hook anti-diagonal sums minus matched counterparts by an explicit signed second difference along clock/marker diagonal shifts: coefficient of x^u z^v in (4) is 1 at u=v=0, for u≥1 equals 2u at v=u and −u at v=u±1, zero elsewhere. This is a precise actual clock-coupled amplitude, not an unsigned hook-character energy. H_(p,L) additionally applies D_T D_S prior to diagonal specialization; known derivatives of R inverse supply the corresponding finite convolution if needed.

Let B^U_(p,L)=[z^L] A_p(z) conjugate(A_p)(z), no R division. The true Z_U diagonal coefficient for p≥1 is B^U_(p,L)−2B^U_(p,L−1)+B^U_(p,L−2). Original self-inverse numerator degree identity yields exactly Z_(p,L)=Z_(p+N−L,2N−L) (summing all a+b=L, both numerator sources reflected and swapped, no double count). Thus the raw hook anti-diagonal SECOND differences obey the exact reflection identity

    B^U_(p,L)−2B^U_(p,L−1)+B^U_(p,L−2)
      = B^U_(p+N−L,2N−L)−2B^U_(p+N−L,2N−L−1)
                                     +B^U_(p+N−L,2N−L−2),    (5)

with the obvious constant clock/marker contribution handled separately if p or reflected clock zero. This finite Ward relation couples physical clock and total marker degree, but unlike Haar orthogonality it supplies no size of the signed amplitudes B,H on the lines in (2). The native all-order connected expansion and exact seam-strip localization cb5ca110 can be used to organize precisely these sums, not infer their smallness. At present no native estimate of the required averaged hook anti-diagonal covariance is obtained from the positive Gram diagonal or unitarity alone.

## 4. General rigid-clock adverse: strict interior connected Ward does not suffice

For equally spaced N-point clock unitary, D_U(z)=1−c z^N. Its exact neutral ratio is

    Z_U=1+(1−T^N)(1−S^N) x^N/(1−x^N).

All strict interior mixed marker log coefficients [x^p T^a S^b] log Z_U with 0<a,b<N vanish identically, exactly the ideal Haar connected Ward values in that range (for a,b<p as relevant). But the canonical high period band contains no multiple of N, so every physical p_m there is zero and V_N=0, not8/3. Its mixed high-marker coefficients and axis consequences are not Haar. This is an arbitrary unitary counterexample (not the fixed literal toral operator), showing even exact strict interior connected Ward identities cannot substitute for the full signed kernel (1) or line amplitudes (2). It also explains why algebraic self-inverse and marker cancellations alone do not close J₂. The native actual signed control of these amplitudes remains the minimal missing input; none claimed here.
