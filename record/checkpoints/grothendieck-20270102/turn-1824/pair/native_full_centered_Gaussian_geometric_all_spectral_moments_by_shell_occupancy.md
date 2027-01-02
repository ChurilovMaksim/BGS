# Actual all moments of full centered Gaussian geometric covariance through annular occupancy

**Native strengthening of** b7a5a781 (bounded full Gaussian cotangent law), 97977cbe (actual centered second moment), d437e6cf (uniform compact-away operator cap) and 31839797 (full macroscopic identity mode). For the exact full Gaussian native Planck mark library let D_c=P D_g P, R_c=P(ll*−D_g)P, P=I−e0e0*. Uniformly at proportional clocks, for every fixed positive integer p,

    N^-1 Tr D_c^p → M_p,
    N^-1 Tr (R_c)_-^p → M_p,
    M_p=∫ w(ξ) S_w(x,ξ)^{p−1} dx dξ,                        (1)

with the true cotangent sums and explicit determinant integrals of b7a5a781. The actual higher-moment UI missing from bounded-test laws is established here. This concerns the *centered geometric comparator spectrum and negative signed covariance spectrum*, not the unmarked identity or positive exceptional l component. No universal microscopic eigenphase statistic is inferred.

## 1. Polynomial shell occupancy and a uniformly controlled Gaussian chirp extension

Let h=N^-1/2, R_*=√N. Use the same exact finite coherent Gaussian cutoff |k|≤K_N R_*, K_N=C√logN, with C fixed sufficiently large as in c23b0ddc and 97977cbe. The discarded synthesis HS tails of the Gaussian weights, including all fixed polynomial correction factors and exact graph terminal remainder, can be made O(N^-D) for any specified fixed D by choosing C large. In this fixed-p argument choose D as large as needed. On the exact positive root library, restoring/discarding the entire finite-grid tail after m cyclic sums and proper-period correction is therefore negligible in HS and trace norm to any required polynomial precision (positive Gram ideal norm), as in those sources. The remaining dimension is O(N logN).

Fix 0<δ<1/2, say δ=1/10. Partition centered Fourier indices into a lowest block 0<|k|<N^δ, and dyadic annular shells E_j with R_j=2^j R_*, R_j≳N^δ, R_j≤C K_N R_*, each of rank O(R_j²); the possibly incomplete bottom and top shells obey the same upper bounds. The index j ranges over O(logN) labels on the negative side and O(loglogN) on the positive side. Let p_j(D/R_j)=S_j be fixed smooth scaled nonnegative annular majorants of the hard shells, of uniformly fixed shape. Their operator norm and all seminorms in scaled ξ are uniform; p_j can use one fixed profile at each scale. TRACE1105 §§2–3 proves, uniformly for R∈[c N^δ,C√(N logN)] (inside its polynomial R≤N^{2/3−η} corridor), classical cotangent occupation

    ||Σ_{u=0}^{H−1} T_u p(D/R) T_{-u}||op≤C_δ,
    H=floor(c_δ logN).

This is the actual fixed cone no-wrap bound and torus Gårding estimate there. For any fixed B, extend to t≤B logN by splitting into a fixed number of consecutive conjugated positive blocks. No new long-time Egorov is needed. The bound is uniform across the above entire family of R, by the explicit choice c_δ and uniform scaled profile. A hard cutoff is dominated by the smooth one, not directly differentiated.

Write the global leading unit-modulus chirp symbol a(x,ξ)=exp(−iπ ξ^T Q(x)ξ), where true Q is uniformly C¹ in x. For all retained Fourier labels choose a periodic ξ-extension on a box of side L_N=C'K_N, real phase multiplying by a smooth cutoff in ξ/K_N equal to one on the retained region and zero near the box boundary. Its modulus stays exactly one. In period-1 variable ζ=ξ/L_N, each fixed derivative in ζ, and its x-gradient, has bound polynomial in K_N: differentiate the real quadratic phase with its smooth cutoff, then the unit-modulus exponential. This is valid for C¹_x, no higher physical derivatives are required. The Fourier coefficients a_ell(x) of the ζ-periodic extension therefore have weighted summable C¹ norms (with any fixed finite polynomial weight in ell) bounded by K_N^C=polylog N, by integration by parts in ζ. Define the full synthesis A_h via the exact series Σ_ell a_ell(x) T_{h ell/L_N}. The same multiplication/translation estimates as 2f799d37 give

    ||A_h A_h^*−I||op+||A_h^*A_h−I||op≤h polylog N,
    ||[A_h,p(D/R)]||op≤R^-1 polylog N.                      (2)

For the first bound, move physical multiplication through translations at cost ≤(h/L_N)|ell| times C¹ norm; main symbol |a|²=1 gives identity in BOTH orders. For the second, translations commute exactly and the smooth fixed-scale Fourier multiplier kernel first absolute moment is O(R^-1), with multiplication commutator controlled by C¹_x; sum coefficients. Thus A_h uniformly bounded in op and

    A_h p(D/R) A_h^* ≤ p(D/R)+O_op((h+R^-1)polylog N)

as an upper quadratic inequality between Hermitian operators. In our polynomial range the error times logN tends to zero uniformly. The extension's box is allowed to grow because every fixed derivative cost was tracked polylogarithmically; no assertion of a fixed compact-support bound uniform on arbitrary ξ is made.

## 2. Positive row bound for each actual Gaussian weighted shell

Let B_j be the actual common-halo corrected area synthesis restricted to E_j, with centered k=0 absent. Its leading part is B_j^0=A_h diag(exp(−π|hk|²/2)) E_j. Set b_j=1 for j≤0 and b_j=e^{-c_0 4^j} for j>0, decreasing fixed c_0 as needed. Then (B_j^0)(B_j^0)^*≤C b_j² A_h S_j A_h^* by diagonal shell weights and the smooth cutoff majorant. The finite Taylor halo correction terms each have form h^u M_{b_{uν,L,m}(x)} A_h diag((hk)^ν exp(−π|hk|²/2)) E_j, for fixed finitely many u≥1,ν, with uniformly bounded physical coefficient functions in sup norm. Their op contribution is O(h b_j), since Gaussian absorbs the fixed polynomial on the shell and A_h has bounded norm from (2). Therefore

    B_j B_j^* ≤ C b_j² [S_j+O_op((h+R_j^-1)polylog N)I].    (3)

All constants uniform over m, j in the stated corridor and N; the Hermitian error on the right may have either sign as a difference, and the inequality means upper quadratic bound with its positive norm envelope. By §1 and the O(logN) block splitting,

    ||Σ_{u=0}^t T_u B_j B_j^* T_{-u}||op≤C_B b_j²,
    0≤t≤B logN.                                            (4)

Use the exact positive row factorization of d437 §1,

    ||B_j^* J_t(T) B_j||op ≤ ||Σ_{u=0}^t T_u B_j B_j^* T_{-u}||op,
    J_t(T)=(t+1)^−1(Σ_{u=0}^t T_u)^*(Σ_{u=0}^t T_u).

For D=floor(C_mix logN), the same gives

    ||B_j^* [2J_{2D−1}(T)−J_{D−1}(T)] B_j||op ≤ C b_j².    (5)

The actual fixed square or shell weight is not assumed to be spectrally concentrated in the classical graph without verification: (2) exactly tracks its chirp and (3) the true finite corrected coefficients. There is also no use of semiclassical Planck Egorov at t∼N.

## 3. Uniform full comparator decomposition, including middle mean mode

Work first with the positive *full cyclic* stability-weighted Gaussian Gram, centered by P to remove identity; call it H_N≥0. It counts every cyclic lag d=0,...,m−1, including the extra copies on proper periods. Actual D_c is bounded above in Loewner order by (1+o(1))H_N by the same-orbit grouping: each proper-period orbit gets extra positive copies in H_N and actual weights relative to positive stability weights are 1+O_B(N^-1)+exp tail. This is the same positive comparison in 20873 and 97977. An upper bound for moments needs no subtractive estimate of improper copies.

On the retained mark grid write H_N exactly up to an error E_N as

    H_N = B^* V_D(T) B + M_N + E_N,
    V_D(T)=2J_{2D−1}(T)−J_{D−1}(T),                         (6)

where B is the full centered actual halo area synthesis, M_N≥0 rank ≤1 with Tr M_N=o(1), and ||E_N||op≤N^-1/2 polylog N+O(N^-J) for arbitrarily large fixed J in the polynomial truncation/remainder terms. To verify (6) use the exact taper coefficients from d437: 1 for |d|≤D and 0 beyond 2D with intermediate values in [0,1]. For middle cyclic offsets D<d<m−D, the actual two-window periodic Gibbs rate with D=C_mix logN makes each halo matrix its area mean μ_c μ_c^* plus arbitrarily small polynomial entry errors. Here μ_c=Pμ satisfies ||μ_c||=o(h) by 31839797. The discarded weights 1−taper are nonnegative, so their accumulated mean matrix M_N has coefficient at most m and trace m o(h²)=o(1); this is its own rank-one error and is not folded into the quantitative op bound of E_N. For the retained offsets |d|≤2D, including actual chosen cyclic lift, transfer each halo Gram to area by the ordinary one-point periodic theorem (T), with polynomial physical Hölder seminorms and exponentially small errors. The matrix has O(N logN) rows, and O(logN) such offsets; all dimension powers are absorbed. For the actual full periodic mark restoration use the checked synthesis HS O(N^-3/2 polylog N)+O(N^-J) per library of 97977 §3, and uniformly bounded other synthesis factor (positive normalized root measure); each cross Gram error is at most that order in HS by ideal-norm inequality, summing O(N) offsets gives the stated N^-1/2 polylog N. Gaussian cutoff/alias tails can be made arbitrarily smaller, as noted in §1. This verifies (6) with constants independent of the shell. No entrywise estimate of the signed rank-one l is used.

The full centered H_N also has ||H_N||op=O(logN)+o(1): each of O(logN) early/late halo shift Gram has op bounded by the uniform ordinary Gaussian synthesis (periodic or area), middle projected mean rankone o(1), and errors as above. This is also the direct centered refinement of 31839797, where projection removes all e0 cross terms. In particular for the lowest block E_lo, rank O(N^{2δ}), one has ||E_lo H_N E_lo||op=O(logN). For any other shell E_j, (5)–(6) imply

    ||E_j H_N E_j||_{S_p}
       ≤[rank(E_j)]^{1/p}(C b_j²+||E_N||op)
          + Tr(E_j M_N E_j),                              (7)

for every fixed p≥1 by triangle, since the rank-one positive middle block Schatten-p norm equals its trace. This bound retains the mean term separately even if its smallness has no quantitative power rate.

## 4. All centered Schatten moment bounds and convergence

For any positive finite matrix A and orthogonal partition of identity into E_j, write A^{1/2}=Σ_j A^{1/2}E_j. Schatten-2p triangle gives

    ||A||_{S_p}^{1/2} ≤ Σ_j ||E_j A E_j||_{S_p}^{1/2}.        (8)

Take A=H_N, divide (8) by N^{1/(2p)}, insert (7) and the lowest block bound. The principal summands for ordinary shells are bounded by

    C_p Σ_j (R_j²/N)^{1/(2p)} b_j
      ≤ C_p (Σ_{j≤0}2^{j/p}+Σ_{j>0}2^{j/p}e^{-c_0 4^j})<∞.

The lowest block contributes at most C N^{(2δ−1)/(2p)}sqrt(logN)=o(1). The total E_N term is ≤sqrt(||E_N||op) times Σ_j(rank(E_j)/N)^{1/(2p)}, at most polylog times N^-1/4, hence o(1). For M_N the sum sqrt(Tr E_j M_N E_j) is ≤sqrt(#shells ·Tr M_N), so divided by N^{1/(2p)} it tends to zero (even a bounded trace would suffice). Consequently

    N^-1 Tr H_N^p ≤ C_p.

By positive order D_c≤(1+o(1))H_N and eigenvalue monotonicity the same normalized bound holds for every fixed p for the actual centered D_c. Removed Gaussian tails restore these estimates: their positive Gram trace-norm perturbation is as small polynomially as needed and the same finite full Gaussian centered op bound O(logN) controls the trace-power telescope (or use Schatten triangle). Thus no finite cutoff is silently retained in the result. For each p, the p+1 bound gives uniform normalized p-th tail moment control. The full bounded-test cotangent law b7a5a781 and moment integrability there now imply actual p-th moment convergence by bounded smooth truncation. For R_c=(Pl)(Pl)^*−D_c, negative spectral magnitudes interlace and are bounded termwise by those of D_c, hence the same p+1 tail bound holds with no dependence on l. Bounded signed spectral law yields the identical actual negative moment limit. This proves (1).

The key gain over rectangular HS p2 alone is the **uniform operator occupancy on each annular shell**, followed by positive Schatten factorization. It avoids needing a uniform Gaussian op cap near zero, and it treats the possibly N-dependent center mean vector as its own positive rank-one term. The unmarked identity's macroscopic eigenvalue is deliberately removed before all shell estimates; otherwise the p>1 moments diverge. No signed positive exceptional amplitude, canonical scalar form factor or actual Sine₂ law is evaluated.
