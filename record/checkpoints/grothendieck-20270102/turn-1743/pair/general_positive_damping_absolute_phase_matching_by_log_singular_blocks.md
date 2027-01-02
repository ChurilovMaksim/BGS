# Rate-free total microscopic displacement under weak aperture time averaging

A strengthening of General's 7821c68d theorem, independently audited there. In exactly its setting let U be unitary on dimension N, 0≤C≤I, r=Tr C→∞, a=r/N, D=e^{-sC/r} or D=I−(1−e^{-s/r})C for fixed s>0, K=DU. Assume only

    σ=a^{-1}||T^{-1}Σ_{j=1}^T U^{-j}CU^j−aI||_{2,N}→0,
    NT/r²→0.                                                (1)

Write γ=−log det D=s+O_s(r^-1), ρ=e^{-γ/N}, and ε=σ+NT/r²+1/r. There exists a permutation matching the eigenvalues of K with those of e^{-s/N}U with unnormalized total complex displacement o(1), with **no** additional rate ε log(N/r)→0. In fact the radial label-averaged squared micro-depth deviation is O_s(ε²+r^-2). Hence the full fixed positive-at-zero scalar normalized Blaschke functions transfer in common-origin boundary H² under (1) alone. This is a general absolute spectral stability theorem, not an evaluation of the native BGS covariance. The native hard/soft aperture hypotheses are among its applications; no local Gram premise or additional eigenvalue separation is used.

## 1. Short-block power and logarithmic singular-value estimates

For unnormalized HS norm, direct first-order product expansion on a complete T-block gives

    ||K^T−ρ^T U^T||_HS ≤ C_s (T/√N) ε.                      (2)

Indeed D=I−sC/r+O_op(r^-2); each conjugated factor D_j has deviation O_s(1/r), and the sum of all expansion terms of order≥2 is O_s(T²/r²) in operator norm (T/r=o1 by (1)). The linear sum is −(s/r)Σ C_j. Subtract the scalar block ρ^T=1−γT/N+O_s(T²/N²), using ||Σ C_j−TaI||_HS=√N Ta σ and |γ−s|≤C_s/r, to obtain (2). The reversed/origin-shifted average is unitarily conjugate to the one in (1). The complete-block estimate contains no incomplete-block term.

Let l(A) denote the vector of real logarithms of singular values of an invertible matrix A, in decreasing order, and l°(A)=l(A)−N^-1(log|det A|)1. The minimum singular value of K^T is at least e^{-sT/r}=1-o1. Singular-value Hoffman–Wielandt/Mirsky for K^T and ρ^T U^T, followed by the scalar log Lipschitz bound, gives

    ||l°(K^T)||_{ℓ²} ≤ C_s (T/√N) ε.                       (3)

Also ||l°(K)||₂≤||log s(D)||₂≤s/√r. For the exponential this is immediate from Tr C²≤r; for the affine D use convexity of −log to bound its scalar value at eigenvalue c∈[0,1] by the chord (s/r)c. Subtracting the vector mean can only reduce ℓ² norm. Similarly ||K−ρU||_HS≤C_s/√r, since |1−ρ|√N=O_s(1/√N) and ||D−I||_HS≤s/√r.

## 2. Log-majorized complete and incomplete blocks: no growing inverse

For invertible A,B the standard exterior-power norm inequalities give l(AB)≺l(A)+l(B) in decreasing order, with equality of total sums since determinants multiply. Subtract exact means: l°(AB)≺l°(A)+l°(B). Convex square and Minkowski thus give the exact inequality

    ||l°(AB)||₂ ≤ ||l°(A)||₂+||l°(B)||₂.                    (4)

No pointwise log or singular-vector alignment assertion is made. For m=kT+q, 0≤q<T, applying (4) to the genuine blocks K^T and q copies of K yields

    ||l°(K^m)||₂ ≤ C_s[(m/√N) ε+q/√r].                   (5)

Both K and ρU are contractions, so a separate ordinary product telescope using (2) for full blocks and ||K−ρU||_HS≤C_s/√r for the remainder gives

    ||K^m−ρ^m U^m||_HS ≤ C_s[(m/√N) ε+q/√r].              (6)

The bound holds for every m. Neither uses e^{mM/N} or an inverse-power estimate, even when m≫r.

## 3. Exact determinant-centered Schur energy

Choose a single Schur basis v_j of K, Λ_m diagonal with entries λ_j(K)^m, and V diagonal unitary in the same basis with entries e^{i arg λ_j}. Because D is positive definite, K invertible; because ||K||≤1, all logs of singular values and eigenvalue moduli of K^m are ≤0. Put c=m logρ, x=l(K^m), y_j=log|λ_j(K)^m|. Exact determinant identities imply Σ x_j=Σ y_j=Nc. Then the strictly upper Schur energy satisfies

    ||K^m−Λ_m||_HS² = Σ e^{2x_j}−Σ e^{2y_j}
       ≤ Σ [e^{2x_j}−e^{2c}−2e^{2c}(x_j−c)]
       ≤ 2 Σ (x_j−c)².                                     (7)

The first inequality uses Jensen for y and the exact linear cancellation for x; the second uses the bound 4 for the second derivative of e^{2t} on (−∞,0]. This is why the positive contraction hypothesis matters; no log-singular tail or inverse growth remains. Insert (5). By triangle with (6), and phase rounding columnwise against the vectors ρ^m U^m v_j and λ_j^m v_j,

    ρ^m||U^m−V^m||_HS ≤2||ρ^m U^m−Λ_m||_HS
       ≤C_s[(m/√N) ε+q/√r].                               (8)

Thus for every fixed M>1, on 1≤m≤MN one has ||U^m−V^m||_HS²≤C_{s,M}(m² ε²/N+q²/r), using ρ^{-m}≤C_{s,M}. For m<T, q=m. For m≥T, q<T. Summation gives

    Σ_{1≤m≤MN} m^-2||U^m−V^m||_HS²
       ≤ C_{s,M}(ε² + T/r),

with M absorbed into the fixed constant: the first term costs M ε², early remainder T/r, late remainder T²/r Σ_{m≥T}m^-2=O(T/r). By (1), T/r≤NT/r²→0. Remaining m>MN cost O(1/M) by the unitary trivial cap 4N. Therefore the full weighted sum tends to zero, with NO log(N/r) loss.

## 4. Absolute eigenvalue matching and radial variance

In arbitrary U eigenbasis u_i, let p_ij=|<u_i,v_j>|², a bistochastic matrix. The exact Fourier sum is

    Σ_m m^-2||U^m−V^m||_HS²
       = Σ_ij p_ij (π δ_ij−δ_ij²/2),

where δ_ij∈[0,π] is shortest angular distance of the two eigenphases. Since the summand ≥(π/2)δ, Birkhoff decomposition chooses a permutation with total angle displacement o(1). For radial depths Y_j=−N log|λ_j(K)|, log eigenvalue majorization applied to K^T gives

    N^-1Σ_j (Y_j−γ)² ≤ (N/T²)||l°(K^T)||₂²≤C_s ε²,

by (3). This uses the same exterior-power inequalities, now comparing spectral radius to norm, and exact determinant equality. By Cauchy, the radial absolute total error to e^{-s/N} is at most N^-1Σ|Y_j−s|=O_s(ε+r^-1). Combine angular and radial gives the claimed absolute complex matching. The elementary previous dimension-free H² transfer via total matched zero displacement (4cfec81f, Wick 7db80233 also credited) applies: every eigenvalue modulus of K lies in [e^{-s/r},1], and boundary zeros may be interpreted as canceled constant factors by fixed-N radial approximation. Thus unbalanced cross widths and common-origin normalized absolute phases transfer, with no phase gauge ambiguity.

The new mechanism is the multiplicative log-singular block inequality (4) plus determinant-centered global Taylor estimate (7), replacing inverse powers and the logarithmic loss of 7821c68d. The underlying spectral majorization and H² theorem are standard/prior, not original claims of priority. No actual fixed native mixed-phase value, clock deficit, or universality follows solely from this transfer.
