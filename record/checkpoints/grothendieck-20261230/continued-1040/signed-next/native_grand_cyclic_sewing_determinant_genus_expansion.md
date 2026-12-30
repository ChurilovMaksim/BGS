# Actual all-order balanced physical sewing: a normalized grand-canonical determinant and even-genus expansion

**Model and dependence.** Take the *physical* geometric-adjacency monitored block of TRACE2335 §§1–2 on the literal tower. It is not the unchanged corrected infinite-dimensional lifted graph monitor. Write `Q=U_N⊗conj(U_N)`, `M=Σ_{a∼b} A_a⊗conj(A_b)`, and `H=(MQ)^r` with the complete coherent partition specified there. Let Π project orthogonally onto the normalized scalar identity in the doubled space of dimension N². For each B the bound in that proof gives ||H−Π||op=O_B(N^−B) for r=ceil(C_B(log N)^5) (the contractive soft traceless block decays like exp(−c r/log^4 N); superpolynomial localization errors cost r). Put δ=||H−Π||₁≤N²||H−Π||op. All constants in the final bounds are fixed before N varies.

**Uniform disjoint calendars.** Let k≥1; disjoint equal-length monitored blocks on the first and second shores have a fixed cyclic first successor σ, any cyclic second successor τ, and nonnegative intervening gap lengths g_i,h_i. The physical marked trace C is Tr(H^⊗k W), where W is the product of the shore permutations and gap unitaries. For p_d=Tr(U_N^d) (p_0=N), let
$$
 C^0=N^{-k}\prod_{c\in {\rm cyc}(\sigma^{-1}\tau)} p_{\sum_{i\in c}(g_i-h_i)} .
$$
This is exactly the same contraction with Π in every slot: in an eigenbasis of U the normalized Bell projector identifies both input indices and both output indices of each block, and gluing leaves one free eigenvalue index per displayed cycle. For every k simultaneously,
$$
 |C-C^0|\le (1+\delta)^k-1.                                    \tag{1}
$$
In fact expand the tensor product of Π+(H−Π) over nonempty subsets of slots, use multiplicativity of the nuclear norm, ||Π||₁=1 and ||W||op=1. The proof works for arbitrary contractive W, with no accumulation of a factor N² per *unchanged* block. Thus k≤N^A costs only a polynomial for arbitrarily large fixed A. Any signed average of such calendars with polynomial total variation has the same arbitrary-power accuracy (choose B larger). Replacing a family by its leading scalar without that proviso is not justified. For unrestricted boundary contractions the need for the product bound is genuine: H=diag(1,ε,…,ε), Π=diag(1,0,…,0), W=I attains (1). This is an abstract sharpness example, not a physical single-cycle counterexample.

**Grand-canonical formula.** Fix 0≤ρ,η<1, |x|≤ρ, |y|≤η, arbitrary functions of N. Normalize over all (k−1)! second successors and both independent geometric *gap* laws (anchored first block on each shore):
$$
 S_k={[(1-\rho)(1-\eta)]^k\over(k-1)!}
       \sum_{\tau\text{ a }k\text{-cycle}}\sum_{g,h\ge0}
       x^{\sum g_i}y^{\sum h_i} C_{\sigma,\tau}(g,h).
$$
The gap exponents do not include the fixed kr monitored dates. These are normalized marked calendars on the actual same physical map, not a union of events or a randomization of U. The absolute weights sum to at most one. Define
$$
 v_j={(1-\rho)(1-\eta)\over(1-xz_j)(1-y\bar z_j)},\quad
 V=\operatorname{diag}(v_j),\quad m_d=N^{-1}\operatorname{Tr}V^d,\quad z_j\in\operatorname{spec}U_N.
$$
Every |v_j|≤1. For fixed A,D, choose r as above so that, uniformly for **all** |t|≤1−N^−A, all ρ,η,x,y as above,
$$
 \sum_{k\ge1}t^{k-1}S_k
 = {d\over dt}\int_0^1
 {\det(I+t u V/N)\over\det(I-t(1-u)V/N)}\,du
       +O_{A,D}(N^{-D}).                                      \tag{2}
$$
The actual order sum is absolutely convergent at these points. To see the quantitative error, replace C by C⁰ in each term. The orderwise error is bounded by (1); for s=|t| with s(1+δ)<1 its absolute grand sum is at most
$$
 {\delta\over(1-s)[1-s(1+\delta)]}.
$$
Increasing B gives (2). All cyclic orders and all k, without an unproved exchange of a fixed-k limit and an infinite sum, are included. Equal-clock selection uses ρ=η, x=ρe^{iθ}, y=ρe^{-iθ}, and normalized integration over θ. The fixed kr lengths cancel in the equality of clocks. Uniform errors pass through that integral. At ρ=0 set both gaps identically zero, as the continuous convention 0⁰=1.

**Exact algebra of the scalar determinant.** Summing the independent gaps around a cycle produces Tr V^{|c|}, independently over cycles. The balanced-scalar sewing theorem's Frobenius class-sum argument gives the *exact*, finite, scalar normalized coefficient
$$
 S_k^0=N^{-k}\sum_{b=0}^{k-1}
        {s_{(k-b,1^b)}(v)\over {k-1\choose b}} .
$$
It is algebraic, not the physical fixed-order asymptotic remainder. The normalization (k−1)! cancels the class size. Indeed the full-cycle central class average paired against σ^{-1} in an irreducible has character squared divided by degree: only hooks survive and their degree is the binomial in the display. This is the classical symmetric-group calculation, not a new character theorem. Use 1/binom(k−1,b)=k∫₀¹ u^b(1−u)^{k−1−b}du. Write H₀(X)=∏(1−Xv_j)^−1 and E₀(Y)=∏(1+Yv_j). The hook identity is
$$
 H_0(X)E_0(Y)-1=(X+Y)\sum_{a\ge1,b\ge0}s_{(a,1^b)}(v)X^{a-1}Y^b.
$$
For an elementary coefficient proof, pairs comprising a weak row of a letters and a strictly increasing list of b letters have weight h_a e_b. When both are nonempty, compare the two first letters: if the row first is strictly smaller, put the entire list below it in the first column, making the hook (a,1^b); otherwise put the list first above the row as the row's new leftmost box, leaving the remaining list below, making (a+1,1^{b−1}). Ties belong to the second case. These two weight-preserving bijections invert by reading the corresponding hook. Empty rows/lists supply the boundary coefficients. Set X=t(1−u)/N, Y=tu/N. Comparing coefficients and differentiating the elementary integrals gives precisely (2) with the scalar coefficients, before any large-N approximation. The determinant product is analytic for |t|<N and the scalar series is its Taylor series there (N≥3); no convergence beyond the smaller *physical* domain is asserted.

**Even expansion to every fixed order.** More is true than the determinant formula. For any fixed integer G≥0, uniformly on the same physical domain, with sufficiently large fixed r constant, the grand sum is
$$
 {d\over dt}\left[e^{t m_1}\sum_{g=0}^G N^{-2g}P_{2g}(t)\right]+O_{A,G}(N^{-2G-2}),              \tag{3}
$$
where P_j is the coefficient of h^j after expanding
$$
 \int_0^1\exp\left(\sum_{d\ge2}{h^{d-1} t^d m_d\over d}
                  [(1-u)^d+(-1)^{d-1}u^d]\right)du .
$$
In particular P₀=1, all odd P_j=0, and
$$
 P_2(t)=t^3m_3/6+t^4m_2^2/24 .
$$
To justify uniform analytic remainders, freeze the finite-N moments m_d (|m_d|≤1), extend h as an independent complex variable on |h|≤1/5, and take |t|≤2. The exponent after the linear term converges absolutely and uniformly by a geometric majorant, so its integral and derivative are analytic and uniformly bounded on smaller polydisks. At h=1/N the expansion is the logarithmic series for the exact determinant ratio. Reflection u↦1−u has the same effect as h↦−h on the exponent, annihilating the odd coefficients *after* integration, for arbitrary complex weights. Cauchy bounds in both variables thus give (3) and its stated differentiated remainder; finitely many small N do not enter the asymptotic statement. The two displayed coefficients follow from ∫[(1−u)^3+u^3]du=1/2 and ∫(1−2u)^2du=1/3.

**Sharp scope.** Even-genus language here names the powers N^{-2g} of this normalized scalar calendar expansion, consistent with the classical cyclic permutation count, not a genus theorem for the unrestricted orbit sum. At x=y=ρ=η=0, m_d=1 and the leading response is e^t, independent of the physical eigenvalue distribution. At other weights, the actual v_j read the unknown physical spectrum; (2) is not evidence that it is Sine₂. The uniform replacement acts on the finite *physical* adjacency block. It does not replace the error of the original uncorrected infinite-dimensional lift by a superpolynomial one; nor does it cover overlapping dates, uncontrolled inclusion-exclusion weights, or the bare unmarked trace. BGS-TRACE-005 and BGS-BGS-001 remain open.

