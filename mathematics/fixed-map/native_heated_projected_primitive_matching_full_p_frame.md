# Complete W6 Schur-projected matched evaluation for the actual fixed-time heated multi-ratio frame

**Native scope.** Literal zero-character U_N at τ=10^-80, on odd dimensions admitted by the actual W6 primitive formulas (in particular N=41^n). Inherit the full finite projected matched Gaussian-transfer theorem `native_full_finite_schur_projected_w6_matched_gaussian_transfer.md` and the exact fixed-microscopic heat p-frame `full_ratio_one_shore_cauchy_frame_and_gauged_heat_control.md`. We extend the native formal matched evaluation to every heat-damped one-shore function and all complementary paired subsets in the full p-frame, including exterior reciprocal numerator candidates. No physical random marker or independent heat is substituted. The complete exact projected matched part equals the stationary finite CUE positive multi-ratio reference +o(1) at all bounded microscopic heat times. The actual signed unmatched complement remains open; this is not a native weak Sine₂ or J₂ solution.

## 1. Heat-damped finite Schur sources

Fix p and denominator parameters A_i=e^{−H_i/N+i s_i/N}, H_i>0 fixed. Let a p-element candidate list c=(c_1,...,c_p) be any of the lists in the p-frame (interior C_j or reciprocal 1/bar C_j), including generic fixed shifted probes. More generally the estimates hold whenever |A_i|≤e^{−H_*/N}, |c_i|≤e^{C_*/N} and A_i,c_i=1+O(1/N) with fixed constants. Distinct p-frame poles/candidates are assumed where its exact γ coefficients are invoked, not for individual source estimates. Put

 F_c(t,z)=P_t [∏ D_U(c_i z)/∏ D_U(A_i z)](U_N).

The Schur Cauchy expansion at finite matrix size gives formally in each homogeneous z degree

 F_c(t,z)=Σ_{ℓ(λ)≤N} s_λ(A−c) e^{−t κ_λ/(2N)} s_λ(p(U_N)) z^{|λ|},
 κ_λ=Σ_{j=1}^N λ_j(λ_j+N+1−2j).                         (1)

Indeed s_λ(U) is the polynomial irreducible character, eigenfunction of the normalized group heat with Casimir κ_λ; this is the usual radial Weyl alternant/Casimir identity also used in the existing finite circular heat character formulas. The formula is compatible with E B_t=e^{-t/2}I since κ_(1)=N. It holds for reciprocal numerators outside the circle as a Taylor expansion of the rational determinant ratio with poles only from A_i, so there is no restriction from the numerator. For any fixed N the original integrand is uniformly analytic on a slightly enlarged center disk determined by max |A_i|<1; applying the finite heat contraction to the coefficient expansion is legitimate there on smaller compact circles, or simply coefficientwise. The positive degree character κ_λ is nonnegative; e.g. write λ as sum of nonnegative decreasing parts and evaluate the linear weighted term by column lengths k: Σ_{j≤k}(N+1−2j)=k(N−k)≥0.

Define the formal Hall source

 v_c=Σ_λ s_λ(A−c)s_λ(p),  f_c=P_N v_c,
 f_{c,t}=e^{−t C/(2N)} f_c,                              (2)

where P_N is the Schur length≤N projection, and C is diagonal in the Schur basis with eigenvalue κ_λ. When exterior c appear, v_c itself need not have finite Hall norm: only the graded formal series and its finite length projection are used. The rank support ℋ_p consists of partitions of Durfee/Frobenius rank ≤p. The hook matrix of the p-minus-p virtual alphabet has rank at most p by the existing finite-rank virtual hook identity (purely algebraic, no interior restriction); thus all source vectors and their projections/heat-damped versions lie in ℋ_p. We now show precisely the bounded Hall/source properties needed by the previous W6 matching proof, despite the exterior candidates.

## 2. Uniform projected Hall norm, degree tails and low annihilation with exterior c

Let H(u)=∏(1−c_i u)/(1−A_i u), E(v)=1/H(−v), and K_{ab} the hook coefficients of (H(u)E(v)−1)/(u+v). For a single pair, the hook quotient is (A_i−c_i)/[(1−A_i u)(1+c_i v)]. Telescope H(u)E(v)−1 into single-pair differences times the preceding H_j(u)E_j(v) factors, as in the earlier projected theorem. Each H_i has constant 1 and positive-index coefficients of absolute size ≤C/N e^{−H_* (j−1)/N}, each E_i constant 1 and positive-index coefficients ≤C/N e^{C_* (j−1)/N}. Choose 0<γ<H_* and Γ>C_*, so those power series have uniformly bounded weighted ℓ¹ norms at respective weights e^{γ j/N} and e^{−Γ j/N}. The single hook quotient has weighted coefficient sup ≤C/N at these two weights. Convolving with the finitely many preceding H,E factors proves

                       |K_{ab}|≤(C/N)e^{−γ a/N}e^{Γ b/N},  a,b≥0.       (3)

No near-collision denominator or unprojected Cauchy norm is needed. The sign of numerator heights affects only the allowed leg-growth factor; finite Schur length caps it. For projected legs b≤N−1, or even b≤2N, the squared HS sum of this restricted hook matrix is bounded uniformly. Giambelli/Cauchy–Binet (the same leg ensemble as in the earlier projected proof) gives

 ||f_c||Hall²=Σ_{ℓλ≤N}|s_λ(A−c)|²=det(I+K_N^* K_N)≤C.                 (4)

The determinant here is the positive finite leg Gram normalization (not the original characteristic determinant). The same bound holds for the projection at length ≤2N. By inserting common radial factor e^{δ/N} into both A_i,c_i with δ>0 sufficiently small, still |A_i|≤e^{−H_*/2N}, estimate (3) remains true with possibly changed fixed Γ. Homogeneity then gives uniform exponential weighted degree norm

 Σ_{ℓλ≤N} e^{2δ|λ|/N}|s_λ(A−c)|²≤C.                                   (5)

It persists after heat damping because multipliers ≤1. In particular every dyadic degree tail h>D has Hall norm ≤C e^{−δ D/N} for f_c and f_{c,t}. This is the replacement for the unavailable unprojected Hall norm of v_c at exterior c.

For m≤L=C_0 log N, annihilator a_m=∂_{x_m}, x_m=p_m/√m, has the standard bounded-rank estimates of the previous projected theorem on ℋ_p: uniform op norm C_p, and Σ_{m≤L}||a_m u||²≤ C_p log(2L)||u||²; also the same single-operator bound for the matrix of absolute values follows by that proof's row/column and cross-pair arguments (no sign cancellation was required). Removing a rim hook never increases length or Durfee rank. Formal coherence gives a_m v_c=[Σ(A_i^m−c_i^m)/√m]v_c, so P_N a_m v_c has norm ≤C √m/N by (4) and microscopic coefficients. Coherence is a homogeneous formal identity; no claim that v_c has Hall norm is needed. The correction P_N a_m(1−P_N)v_c can involve only length N+1,...,N+m. In this length window the source's Hall squared norm is O(m/N): by the same leg-occupation union bound as in the earlier proof, apply (3) restricted to legs ≤N+m−1 (uniform normalization), and sum O(1/N) squared-column bounds over b=N,...,N+m−1. The actual crossing annihilator P_N a_m(1−P_N) has norm ≤√(p/m) on this boundary by the previous exact row-count argument. Therefore

                  ||a_m f_c||Hall≤C(√m/N+N^-1/2),  m≤C_0 log N.        (6)

This works as well after any total-degree cutoff: projection commutes with the degree shift of a_m (using the shifted cutoff on output), and does not increase norm.

## 3. Heat commutator at short annihilator clocks

Take t=b/N with 0≤b≤b_1 fixed, and D= floor(N^{3/2}). On partitions of degree≤D and length≤N, the Casimir difference under removing any rim hook of size m is bounded by C m(N+D). To check, κ_λ=Σ_{boxes (i,j)∈λ} [N+2(j−i)] (sum over each row); removing a rim hook removes exactly those m box contributions, each of absolute size at most N+2D+2N. Hence the real heat multipliers on every such nonzero a_m matrix entry differ by ≤ C_b m(N+D)/N²≤C_b m/√N, using positive exponents and |e^-x−e^-y|≤|x−y| for x,y≥0. The entrywise absolute matrix of a_m has the uniform ℋ_p op bound from §2. Multiplying its entries by numbers bounded in modulus by this difference gives operator norm at most C_p times that scalar bound (apply the absolute matrix to the vector of absolute coefficient magnitudes). This controls the heat–annihilator commutator without falsely assuming heat eigenvalue depends only on total degree.

Let g=P_{≤D} f_{c,t}, the actual heat-damped degree cutoff. Since heat, length and degree projections all commute, (6) and the commutator give uniformly

           ||a_m g||Hall≤C_b(√m/N+(1+m)/√N),  m≤L=C_0 log N,             (7)

and Σ_{m≤L}||a_m g||²=O(L³/N). The first term is kept only for comparison with the undamped estimate. The exact factorial occupation tilt identity from the prior projected theorem, iterating the general bounded-rank annihilator bound after the first low derivative, implies for each fixed η>0

 Σ_{k:Σ_{m≤L} k_m>0} e^{ηΣ_{m≤L}k_m}|[normalized monomial k]g|²
       ≤ O(L³/N)(2L)^{C_{p,η}}=o(1).                                  (8)

In addition ||g||Hall≤C and g∈ℋ_p. These properties hold for finite linear combinations of finitely many such source lists with the same p bound, since ℋ_p is a linear subspace and all derivative/norm estimates follow by the triangle inequality. All constants are uniform b in its fixed compact nonnegative interval.

## 4. Native W6 formal marked evaluation of each heated source and its paired inner products

Use exactly the actual W6 full primitive monodromy coefficients P_m^prim(ξ) from TRACE1208 and its reviewed projected matched theorem, with formal independent unit circle primitive markers only as a selecting device. In normalized powers x_m=p_m/√m their first-lap random variables X_m, correlated repeat variables Y_m, variance estimates, subGaussian estimates, and high-clock monomial factorial moment estimates are unchanged by heat damping of the *source*. No independent marker is inserted in actual heat dynamics. We can apply the full previous Gaussian-Hall/repeat proof to g from §3, rather than to the undamped interior coherent source:

- For no low occupation, the actual W6 first-lap marked monomial second moments agree with Gaussian Hall moments uniformly up to D=N^{3/2}, by the previous theorem's variance and no-collision estimates. Diagonality across weighted normalized monomials follows from independent circular first-lap markers, as in that proof.
- For low nonempty occupation, use its exact monomial upper bound ≤C(1+C)^{Σ_{m≤L}k_m} and replace the old low-occupation bound with (8). This gives ||g(X)||²₂=||g||²Hall+o(1).
- Correlated repeats: use the prior arbitrary bounded-rank evaluation bounds (15),(16), which require only rank and total degree, not source coherence or temperature. In its full Taylor estimate (17), if any low derivative occurs, commute it first and use (7) for maximum m≤L, giving O(L/√N) rather than the old O(N^-1/2). Subsequent derivatives use its uniform single annihilator norm. If all derivatives have m>L, use its high-clock repeat exponential tail directly. Choose the stated q_0 near2 so the polynomial prefactor is ≤N^{1/4}; the new bound is C N^{1/4}(L/√N+e^{-cL})=o(1), so the entire correlated repeat correction in L² is still negligible. There is no assumption of independence between X and Y.
- Dyadic infinite-degree tail: the prior arbitrary bounded-rank marked evaluation estimate (19) applies to each dyadic block of f_{c,t}. The heat-damped exponential Hall degree bound (5) gives norm ≤C e^{-δ D'/N} at block D'<h≤2D'. Multiplying by its factor (2+D')^{C_p}e^{C D'/N²}, summing from D=N^{3/2}, gives o(1) exactly as before. This establishes convergence of the full marked function in L² and controls its infinite tail, despite exterior numerator candidates and without presupposing pointwise Euler product convergence.

Thus uniformly 0≤b≤b_1,

           E_markers |f_{c,t}(P^prim(ξ))|² = ||f_{c,t}||²Hall+o(1).        (9)

The left side uses the Hilbert L² sum of degree components evaluated in actual W6 primitive markers, not an uncontrolled analytic continuation. The proof applies to finite linear combinations of these heated source vectors, as noted in §3; polarization gives for any two fixed lists c,d (possibly distinct reciprocal/interior assignments) the cross identity

 E_markers [f_{c,t}(P^prim(ξ)) overline{f_{d,t}(P^prim(ξ))}]
       = ⟨f_{c,t},f_{d,t}⟩Hall+o(1)
       = Σ_{ℓλ≤N} s_λ(A−c) overline{s_λ(A−d)} e^{−t κ_λ/N}+o(1).        (10)

Cross homogeneous degrees are orthogonal under common marker rotation ξ_γ→e^{i d_γ θ}ξ_γ, so this is precisely the complete same-primitive multiplicity selected cross sum in the common total-degree pairing. The right side equals the exact Haar average of the two one-shore heat means F_c(t,z) overline(F_d(t,z)), by finite Schur character orthogonality; dependence on common |z|=1 drops out in that average. This does not equate any actual common-root cross pairing to the marker pairing. At markers all one, each finite homogeneous coefficient is identical to actual heat mean coefficient by W6 exact primitive trace identity and (1).

## 5. Complete p-frame matched hierarchy and the remaining actual signed complement

The exact full heated positive multi-ratio frame expresses the physical expectation as Σ_I γ_{N,I}∫ F_I(U_N,z) overline(F_{K(I^c)}(U_N,z)) dz, with finitely many p-subsets of the 2p candidate list, same denominator poles, and coefficients bounded for each fixed generic parameter set. Define its projected matched part by replacing each complete paired degree sum by the full same-primitive multiplicity cross sum (10). This is a linear combination of cross matched terms, not necessarily nonnegative term by term. Uniform errors in (10), finite p and bounded γ show that this entire matched part differs by o(1) from the exact Haar average of the full p-frame expression, namely

 Σ_I γ_{N,I} ⟨f_{I,t},f_{K(I^c),t}⟩Hall
          = E_Haar P_t [original positive multi-ratio](U)
          = E_Haar [original positive multi-ratio](U),                    (11)

by the exact p-frame identity at every Haar U and stationarity of normalized circular heat. The right is the complete stationary finite CUE reference, tending to the maintained positive-ratio Sine₂ reference. Thus the **full fixed-time heated projected matched hierarchy** is exactly evaluated asymptotically by genuine native W6 monodromy estimates and finite Hall/heat structure, including all reciprocal candidate subsets and fixed bounded time mixtures. No claim is made that physical common-origin pairing is independent primitive pairing; the signed difference is still the actual open task. The result extends the previous t=0 projected matched theorem to the complete heated p-frame. It does not derive actual mixed compact static Gaussian contour convergence or J₂.

For fixed co-centered probes with overlapping heights as in p-frame §3, the physical one-shore F_I are uniformly bounded on a slightly enlarged common-origin disk, so the physical paired degree tails beyond BN are O(e^{-cB}) by Parseval/Cauchy–Schwarz. The marked paired degree tails are likewise O(e^{-cB}) in limsup by applying (9) to the slightly enlarged source A,c (still admissible: denominator interior, numerator possibly exterior) and using homogeneity and bounded enlarged projected Hall norm (5). Thus in that co-centered domain the remaining *actual* signed heated projected unmatched correction needs only bounded total-degree windows, exactly as in the original t=0 theorem. For distinct close shifts the p-frame's gauged functions have controlled Fourier tails, but that is not the same as an unweighted degree tail for these ungauged individual F_I; we do not conflate the two. The matched evaluation (11) applies there nevertheless. No assertion about full weak criterion follows from co-centered probes alone.

**Attribution and trust.** Classical Schur/Hall characters, Casimir heat diagonalization, hook and occupation identities are standard. This companion relies explicitly on prior independently reviewed native W6 first-lap/repeat/variance and arbitrary bounded-rank marker comparison lemmas, plus the independently audited exact p-frame. New estimates are exterior-candidate finite-leg source bound, heated commutator at low clocks while retaining finite Schur length projection, and the full paired heated matched reduction to Haar stationarity. The original signed unmatched central native interference is still not estimated. The finite controls below only verify algebra and bounded finite examples, not the underlying semiclassical W6 estimates or convergence of actual spectra.
