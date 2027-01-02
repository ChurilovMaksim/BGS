# Actual two separated terminal Weyl phases: relative Wiener localization and multiplicative magnetic factorization

**Native scope.** Fixed literal physical map F=L+g_τ, original odd N, actual corrected ordinary marked-root convention of TRACE766/1496/1524, and the independent-date algebra A'_M of TRACE1517/372b4edc. For two terminal ordinary Weyl insertions at well separated cyclic dates, their genuine nonlinear action and stability/feedback ratios factor relative to the original unmarked root into the product of the two single-terminal ratios, with an exponentially small interaction in the **independent-date Wiener norm**. This includes the mixed relative displacement, vertical graph, scalar rates and full magnetic ribbon phases; the leading true chirps are evaluated at the two distinct actual cut points. No long-time Egorov is used. It is the phase/amplitude part of a potential signed two-terminal history transfer, not by itself a signed estimate of products with arbitrary chronological histories, a replacement of the physical splice phase by a flat swap, or BGS universality.

## 1. Exact two-mark rooted graph and matched convention

At each cyclic date j=0,...,M−1 take independent formal torus coordinates X_j, with weighted algebra norm ||f||_ρ=Σ_multi-k |f_multi-k| exp(ρ Σ_j |k_j|_1), 0<ρ≤.01. All constants below are uniform for these smaller strips by the coefficient estimates of TRACE1517. Physical evaluation on any actual ordinary root X_j=F^j x is contractive; no analytic extension of the global structural conjugacy is used.

Take two distinct output cut dates c_1,c_2 and their cyclic distance D. For ordinary physical Fourier labels k_α set v_α=J k_α/N. TRACE766 §1's guiding section formula has forward base displacement −v_α at its marked edge (from c_α−1 to c_α). The exact ordinary root-relative displacement recurrence in A'_M is

    w_(j+1)−Lw_j = G_j(w_j)−Σ_(α=1,2) v_α 1_(j=c_α−1),
    G_j(w)=g_τ(X_j+w)−g_τ(X_j).                            (1)

It is cyclic, with small complex parameters v_α and the fixed small algebra ball of 372b4edc. The actual horizontal flow coefficient-sum norm gives ||DG_j||≤10^-20 throughout this ball, and uniformly bounded fixed higher derivatives by smaller-strip analyticity/Picard. The bare cyclic Green inverse has ℓ¹ and sup norm≤3; hence (1) is a contraction for |v_1|+|v_2|≤v_* with v_*>0 fixed small. Evaluate the solution on each ordinary rooted deck label x: continuation is precisely its two-marked root in the same lifted deck convention, because the relative equation solves its exact closure. The marked base is homotopic to L^M with the same cone indices and fixed point count by TRACE766 §2; equivalently the global deck stationary-coordinate uniqueness of TRACE766 §4 identifies one branch per quotient deck label. Thus this correspondence is bijective between the full ordinary M-root set and the full two-marked graph root set. There is no orbit multiplicity factor, no assumption of primitive shifted roots, and no restriction to a selected set of ordinary roots. For cuts 0,d, the physical word in standard right-to-left convention is W_(k1) U^(M−d) W_(k2) U^d. The total physical clock is M.

**Sign convention.** The index k here is the physical Fourier index of TRACE766, whose exact section formula W_k^♯u(x)=exp(iπk·x)u(x+Jk/N) gives W_k^♯W_l^♯=exp(−iπ k^TJ l/N)W_(k+l)^♯ on unwrapped labels. The matrix shift/modulation order (a,b) in 69c2c70e §1 has the opposite orientation of this index pair; either sign law there is exact once its own convention is kept. The physical negative cocycle in this section thus corresponds to its negative-unstable ordered branch at a common frozen cut, not silently to the positive-stable branch. All formulas here continue TRACE1524's single terminal phase e(k·X_c)exp(iπ k·w_c−2πiN ribbon), with e(t)=exp(2πit). Raw marks would add their stated scalar parity factors; we use ordinary marks only. The two cuts do not coincide, so no additional adjacent-Weyl product cocycle is inserted.

## 2. Weighted relative Green localization and the two-impulse interaction

Write w^0=0, w^1,w^2 for the solutions with the corresponding single impulse, and w^{12} for both. The bare Green inverse has the stronger pointwise cyclic kernel bound C λ^−dist(j,l+1) for a forcing at edge l, by splitting into the positive expanding and contracting line eigencomponents and summing their geometric forward/backward periodizations; the denominators are bounded by (1−λ^-M)^-1. Thus for any fixed sufficiently small η>0, the weighted date norm Σ_j exp(η dist(j,c))||v_j||_ρ has a uniform Green bound C_η, by triangle inequality for cyclic distance and summation of exp(−(logλ−η)distance). Choose η (e.g. a smaller fixed number below log 2) with C_η 10^-20<1/2. Applying the contraction in this norm to each single mark gives

    ||w^α_j||_ρ≤C|v_α| exp(−η dist(j,c_α)),
    Σ_j||w^α_j||_ρ≤C|v_α|.                               (2)

No growing root-coordinate analytic tube is invoked. The same norm bounds on the sum of sources follow from the unweighted ℓ¹ contraction for w^{12}.

Define Δw=w^{12}−w^1−w^2. Subtract the three equations (1): the local nonlinear forcing is

    G_j(w^1+w^2+Δw)−G_j(w^1+w^2)
        +G_j(w^1+w^2)−G_j(w^1)−G_j(w^2).

The first bracket costs 10^-20||Δw_j||, and the second ≤C||w^1_j||||w^2_j|| by the ordinary two-variable integral of D²G_j in the Banach algebra (G_j(0)=0). For cyclic distances d_α(j)=dist(j,c_α), d_1+d_2≥D and Σ exp(−η d_1/2)≤C. Consequently Σ_j exp(−η(d_1+d_2))≤C exp(−η D/2). Applying the ℓ¹ Green inverse and absorbing the linear term yields

    Σ_j ||Δw_j||_ρ ≤ C |v_1 v_2| exp(−cD).                (3)

Here |v_1 v_2| denotes product of component norms. In particular at cut c_α the effect of the other mark in w^{12}−w^α is at most C|v_β| exp(−cD) (plus the smaller interaction in (3)). All statements extend to small complex v_α by the same contraction, and the solutions are holomorphic, either from the uniform Picard iteration or Banach implicit function theorem. This is stronger than pointwise Hessian separation alone: it is a relative full-date Wiener bound independent of M.

## 3. Vertical graph, scalar rate sums and half-density interaction

For each choice 0,1,2,12 let ξ^choice_j be the actual finite cyclic vertical graph of TRACE765/1517, evaluated along base X_j+w^choice_j. Its exact one-step analytic graph map R(X,w,ξ) has fibre derivative norm <.2 and fixed bounded base increment derivatives, in the same A'_M coefficient-sum norm (372b4edc §2). Marks act trivially on the vertical coordinates. The relative increments η^α_j=ξ^α_j−ξ^0_j satisfy a fibre-forced contraction

    ||η^α_(j+1)||≤.2||η^α_j||+C||w^α_j||.

After lowering η in (2) if necessary, the weighted date geometric sum gives ||η^α_j||≤C|v_α|exp(−η' dist(j,c_α)), including the harmless one-date shift. Subtracting the four cyclic graph equations gives interaction Δη=ξ^{12}−ξ^1−ξ^2+ξ^0, with fibre term .2||Δη||, base term C||Δw||, and local second-order product C(||w^1||+||η^1||)(||w^2||+||η^2||). This follows by the same integral mixed difference of the finite analytic map, with no division by any scalar mark. Summing and absorbing yields Σ||Δη||≤C|v_1v_2|e^-cD. The integrated scalar rates a_j,b_j are fixed analytic local functions of these base and graph inputs; the exact four-term mixed difference therefore has summed norm bounded by the same C|v_1v_2|e^-cD. The single relative rate sums are O(|v_α|), as in 372.

Write Λ_choice=λ^M exp(2Σ a_j^choice), feedback B_choice=Σ b_j^choice, and exact ordinary amplitude A_choice=Λ_choice^-1/2 (1−Λ_choice^-1)^-1 exp(B_choice/N). The uniform rates give ||Λ_choice^-1||≤.2^M before evaluation, so the determinant factor's logarithm uses its actual convergent Neumann series in A'_M. The logarithm of the amplitude ratio relative to A_0 is

    L_choice=−Σ(a^choice−a^0)−log(1−Λ_choice^-1)+log(1−Λ_0^-1)
              +(B_choice−B_0)/N.

Its mixed interaction satisfies

    ||L_12−L_1−L_2||_ρ≤C |v_1v_2| exp(−cD).               (4)

Indeed the first and feedback terms were just bounded. The determinant term as a function of Σ(a−a^0) is −log(1−Λ_0^-1 exp(−2Σ(a−a^0))); its first and second derivatives are O(.2^M) in the small ball. Its four-term difference costs O(.2^M (|v_1v_2|+|v_1v_2|e^-cD)), bounded as in (4) because D≤M/2. All quantities are ratios of the actual corrected ordinary stationary factors, omitting only the same exponentially contracting vertical determinant omitted in TRACE1496/766. There is no additional factor depending on the number of periodic components (here every marked word is rooted on one cyclic M-clock).

## 4. Exact local magnetic comparisons and mixed ribbon phase

Use the sign conventions of TRACE1524/372b4edc §3 at each marked edge. For any one of the relative arrays w, define b_j(t)=F(X_j+t w_j)−F(X_j) in A'_M (fixed periodic Fourier ODE), and C_j(w)=(1/2)∫_0^1 σ(b_j(t),∂_t b_j(t))dt. The relative connector comparison consists of transporting the straight segment from X_j to X_j+w_j by F and replacing its image by the straight segment from X_(j+1) to X_(j+1)+b_j(1) in the same local lift. Its signed ribbon area is C_j(w). On an unmarked edge, w_(j+1)=b_j(1), so this is the whole local connector phase. On marked edge c_α−1, w_c=b_(c−1)(1)−v_α: in addition to that same ribbon, the comparison closes the magnetic translation with the local triangle between b_(c−1)(1), w_c and 0, and the prescribed actual translation lift. This is exactly the single-terminal magnetic triangle calculation of TRACE1524, with date 0 replaced by c_α. It contributes e(k_α·X_c) exp(iπ k_α·w_c). There is no assumption that the other forcing vanishes in w at this cut; the triangle formula is local to this one edge. Multiplying all connector phases telescopes the intermediate gauge factors; the original bare deck increments are unchanged by the small relative continuation and the ordinary mark's own deck covariance is that of TRACE766 §1. The two cuts are distinct, so there is no coincident-mark multiplication scalar. Hence on the actual root the full magnetic ratio is exactly

    ∏_(α=1,2) e(k_α·X_(c_α))
       × exp[iπ Σ_(α=1,2) k_α·w^{12}_(c_α)−2πiN Σ_j C_j(w^{12})].       (5)

The identical single expression, summing just its own cut term and same complete ribbon, holds with w^α. This derivation uses the true magnetic triangle and actual root coordinates at each cut, not Weyl matrix labels with opposite cocycle, a bare linear phase or a reconstruction of missing deck signs.

The actual derivative's full linear self-wedge cancels in A'_M, as in c089dbcc §1: b_j(t)=t DF(X_j)w+O(||w||²), b'_j(t)=DF(X_j)w+O(||w||²); hence C_j(w)=O(||w||³), including small complex w. Analyticity on a fixed ball yields ||D² C_j(w)||≤C||w|| and ||DC_j(w)||≤C||w||² on a smaller ball, uniformly j. Subtracting the ribbons for the two single impulses from the joint ribbon by mixed difference and (3) therefore gives

    ||Σ_j[C_j(w^{12})−C_j(w^1)−C_j(w^2)]||_ρ
              ≤ C (|v_1|+|v_2|)|v_1v_2| exp(−cD).        (6)

For the magnetic triangle terms in (5), (2)–(3) bound the cross-cut effect by

    Σ_α |k_α| ||w^{12}_(c_α)−w^α_(c_α)||_ρ
                   ≤ C N |v_1v_2| exp(−cD),              (7)

using |k_α|≈N|v_α| in the fixed norm and small v_*. This latter term generally contains a nonzero exponentially small cross Hessian; it is not replaced by zero identically. TRACE766 §4 also gives the corresponding real action cross Hessian by its direct stationary generating-function envelope estimate.

## 5. Multiplicative phase/amplitude statement and Planck chirps at distinct physical cuts

For each single mark define the noncharacter relative factor

    E_α(X)=exp[L_α +iπ k_α·w^α_(c_α)−2πiN Σ_j C_j(w^α)].

It is an actual unital A'_M function, the exact single translated/ordinary ratio after removal of e(k_α X_c). The two-mark coefficient continuing the rooted unmarked β_M(x) therefore satisfies on every actual branch

    c_{M,k1,k2,x12}=β_M(x) e(k1·X_c1+k2·X_c2)
                         E_1(X) E_2(X) [1+R_12(X)],
    ||R_12||_ρ ≤ C (1+N)|v_1v_2| e^-cD
                       exp[C (1+N)|v_1v_2| e^-cD].         (8)

Indeed its logarithmic interaction is (4), (6), and (7); exponentiation in the unital algebra gives the displayed difference. All complex functions in this formula refer to the branch continuation with v near zero; the bare torus characters are evaluated only for actual integer k. This bound holds irrespective of the primitive status of the underlying ordinary root and uniformly for all total clocks with two separated cuts.

For Planck scaling ε=N^-1/2, ξ_α=k_α/√N and v_α=ε J ξ_α, the prefactor in (8) is at most C |ξ_1 ξ_2|e^-cD. In particular for |ξ_α|≤C√logN and D≥C_B logN, the interaction is O(N^-B) in A'_M for any fixed B by increasing C_B. On separated proportional cuts it is exponentially small. This is a signed-transfer-ready analytic norm, NOT an instruction to multiply the exponential unsigned root count by that small error; unless the decay exponent also dominates the unsigned entropy, use the actual signed marked-word transfer for the interaction.

Each E_α independently has exactly the single-cut Taylor expansion from c089dbcc §§1–2 after cyclic relabeling to that cut. Define S_{M,c}(X)=D_v w_c(0) for the single forcing at c. Its A'_M difference from the bare constant (L^M−I)^-1 is uniformly tiny, by the same Green resolvent estimate. The exact leading factor is exp(iπ ξ^T S_{M,c}(X)J ξ). As in c089dbcc the remaining exponent is holomorphic in ε on a disk c/(1+|ξ|)^3 (the single ribbon starts cubically), and vanishes at ε=0. Thus for each fixed truncation order J_0 it has polynomial corrections in ξ of degree≤3j at order ε^j and uniform Wiener remainder bounded by C[ε(1+|ξ|)^3]^(J_0+1), multiplied by the same tiny-near-bare leading Gaussian Wiener budget. Product expansion of E_1E_2 gives the corresponding joint two-terminal corrections; (8) accounts for their exponentially small long-separation interaction. These are geometric mark corrections only; chronologically inserted scalar-history derivatives must additionally be paid in the signed transfer.

On an actual ordinary root, differentiating the single terminal relative closure gives S_{M,c}=(DF^M(X_c)−I)^-1=−P_s(X_c)+O(exp[−(H−δ_τ)M]). Therefore the physical leading factors on actual root coordinates are

    exp(−iπ ξ_1^T K(X_c1)ξ_1) exp(−iπ ξ_2^T K(X_c2)ξ_2),
    K(x)=sym(P_s(x)J).                                    (9)

The two tensors in (9) are not generally equal. Their exact cotangent transport is K(F^d x)=DF^d(x)K(x)DF^d(x)^T, so their phase forms agree on covectors only after the actual inverse-transpose transport, not for arbitrary equal Fourier indices at different cuts. The long-projection replacement error exp[−(H−δ_τ)M] can be paid absolutely on the ordinary half-density library (growth exp[(H+δ_τ)M/2]) for the real-argument fixed polynomial corrections and Gaussian-screened regime of c089dbcc; or retain S in the analytic signed transfer and replace only afterward. It is not claimed that the true stable field itself is an analytic A'_M function of arbitrary independent date variables.

The matched physical label convention in §1 makes clear that the local Weyl cocycle times a same-base chirp yields the negative-unstable ordered rank-one phase of 69c2c70e, while switching matrix label order reverses it. The continuous quadratic split Fourier transform of that source uses the true frozen K and hence agrees with the product of two single-cut chirps only at a common frozen base (or under actual appropriate cotangent transport). A nonlinear chart area j(x,y) and true different-cut tensors cannot be set equal by fiat. In particular the opposite split phase is not the flat twirl automatically. The complete signed two-terminal history transfer must include actual selected scalar marks and their Taylor biases independently, and an evaluation of the resulting seam operator is still required. No same-M skew cancellation, mixed-loop stationarity or BGS universality follows from the present relative geometric theorem alone.
