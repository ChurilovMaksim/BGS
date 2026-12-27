# Rank-free all fixed-order coarse-coset cancellation with exact primitive distinctness

**Registry:** BGS-TRACE-1905. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Prospective checkpoint companion of the fine-gcd rank-free marked-network deletion and TRACE1900.** Retain all exact native W6, sign, fixed-clock-band and bounded monomial block assumptions of `fine_gcd_all_order_native_marked_network_cancellation.md`, with any fixed s,r≥1, every column nonzero, no rank or basis requirement. Use its fine clock threshold \(T_N=\gamma N/\log(2N)\), sufficiently small fixed γ. Let I be the isolated slots in the graph linking periods with gcd >T_N. For each clock tuple choose any deterministic \(F\subset I\) (hidden slots), subject to **if I is nonempty, at least one member of I remains visible**; if I is empty, F is empty. With \(\Gamma=G_M^r\), \(M=\operatorname{lcm}_j m_j\), set
\[
        K_F=\sum_{\ell\in F}C_\ell G_{m_\ell}\subset\Gamma.
\]
For every chosen affine coset η+K_F, let \(S_{K_F}(\eta)\) be the actual signed sum of \(\prod_j f_{m_j}(x_j)\) on \(Cx\in\eta+K_F\), including all hidden amplitudes as ordinary W6 factors. Then
\[
 N^{-s}\sum_{\mathbf m}|S_{K_F}(\eta_{\mathbf m})|
 =O_{r,s,a_0,b_0,C_0}\!\left(N^{-1}(\log(2N))^{2s-2}\right).
\]
The same bound holds for every exact primitive geometric orbit partition stratum, including all-distinct. Arbitrary further fixed affine homomorphism equalities are permitted by first Fourier-inverting their indicators, fixing and later averaging the extra dual variables. No bound here for a union of arbitrary chosen coarse cosets, all hidden unrestricted slots, approximate physical path balances, or the full unmarked factorial trace sum. This is a fixed-order continuation checkpoint until independently reviewed.

## 1. Quotient localization without any basis

Fourier inversion of a subgroup coset uses precisely the **probability** average over \(K_F^\perp\le\widehat\Gamma\), with the modulus-one affine multiplier, so any sup bounds on factors are valid without a cardinality factor. If there are no isolated slots then F empty, and the rank-free fine-clock theorem applies unchanged. Otherwise retain a visible isolated slot j. Choose one nonzero row coefficient \(cL^t\) of j. In the corresponding affine equation with unknown k∈K_F, multiply by all other original period annihilators \(\prod_{u\ne j}(L^{m_u}-I)\). It kills all other original roots and every coordinate of k, since the hidden images commute with L and all hidden slots lie among u≠j. Remove L^t and substitute gcd factors on G_{m_j} via the integer polynomial identity. The resulting affine fiber of a nonsingular integer matrix has cardinal at most
\[
       C_0^2\exp\left(H\sum_{u\ne j}\gcd(m_u,m_j)\right)
           \le C_0^2 e^{H(s-1)T_N}=\exp(o(N)).
\]
Restricting that visible root amplitude to its fiber changes no term of the score. Its true modulus ceiling now yields L1 (hence Fourier sup) O(e^{-cN}) uniformly. All other transform suprema are O(N), even when their characters are quotient-restricted. Normalized sum over all such tuples remains exponentially small. No two-basis inequality, intersection-index cost, or conditional independence is needed in this isolated case. The no-isolate case already has the desired rate.

An isolated slot has no other slot with its own period, as equality would give gcd≥a_0N>T_N. Thus both hidden slots and the retained visible isolate are singletons in every feasible actual primitive orbit partition; distinct restriction cannot collide them with any other slot. Use finite equality-partition expansion. All other fused amplitude L1 bounds are O(1) or exponentially smaller (ordinary Cauchy and pointwise W6 bound) and their polynomially many reroot shifts are harmless. Apply the same visible isolate fiber localization before fusion: the quotient Fourier integral still has one exponentially improved singleton supremum, all remaining factors at most polynomial. This proves exponentially small deletion for all isolated-tuple primitive equality strata. Again when no isolate F empty use the rank-free primitive distinct theorem.

## 2. Quotient fused-pair stability (additional constituent)

For completeness the independent quotient-pushforward mechanism from TRACE1900 also retains its exponential margin at this fine threshold without any basis. For a merged two-slot primitive orbit with period m and fixed reroot lag, denote its fused column homomorphism by \(P:G_m\to\Gamma\). The hidden slots cannot be in this orbit group. Let \(\bar P:G_m\to\Gamma/K_F\) be its quotient map. Exact elementary group counting gives
\[
                   |\ker\bar P|=|\ker P|\,|K_F\cap\operatorname{im}P|.
\]
For any intersection element choose one representing hidden tuple and one fused variable. For each hidden slot ℓ, select a nonzero row monomial and multiply the equality by every other original period annihilator (including that of the fused pair's m). All other images are killed, including P(G_m), since its two monomials commute with L. Remove the hidden L-date and replace all factors by gcd factors on G_{m_ℓ}. Its representing root is one of at most \(C_0^2\exp(H(s-1)T_N)\) possible labels. Counting all hidden tuples yields
\[
             |K_F\cap\operatorname{im}P|\le C_0^{2|F|}\exp(H|F|(s-1)T_N)=e^{O(N/\log N)}.
\]
No injectivity of the representing tuples is presumed. If the fused column is nonzero as a map on G_m, one nonzero row has the previously established shortest-lag determinant ≤C e^{Hm/2}, hence \(|\ker P|\le C e^{Hm/2}\). Uniform quotient character pullback to G_m has image the annihilator of ker\(\bar P\), exactly uniformly distributed, so ordinary Plancherel/Cauchy on that image gives, for its fused amplitude g,
\[
    \mathbb E_{K_F^\perp}|\widehat g(\gamma\circ P)|
    \le \sqrt{|\ker\bar P|}\,\|g\|_2
    \le C\exp\big(Hm/4+O(N/\log N)-(H-\kappa)m/2\big)=O(e^{-cN}).
\]
The same holds after any fixed character translation. This additional margin control is consistent with the shorter isolated-slot proof above. If P is actually zero on G_m, the unique collapsed-lag mechanism of the rank-free theorem remains the only genuinely zero monomial pair column; we do not presume a nonzero column cannot get partly collapsed in the quotient, but the explicit kernel bound precludes total collapse for large m in this nonzero-pair case. All estimates retain arbitrary offsets and do not require quotient basis images.

## 3. Exponentially many actual fine offsets

For the original coarse coset without extra affine equations (or when extra equations do not restrict the varying hidden variables), whenever F is nonempty and the selected coset has one feasible visible assignment, holding its visible roots fixed allows the hidden variables to vary freely. With arbitrary extra equations the same upper bound for the signed score holds, but no exponential accessibility count is asserted. One hidden nonzero column has a nonzero row monomial cL^t, which is an endomorphism with kernel size at most c². Thus the image of the entire hidden G_m has size at least |G_m|/c²≥C exp(Ha_0N), providing exponentially many different accessible exact offset vectors in that coset. If primitive roots are prescribed, replace |G_m| by the true primitive count, which is |G_m|−O(m exp(Hm/2)) by the union of proper divisor fixed sets; the same exponential lower bound holds. Hidden periods differ from each other and every visible period by isolation, so varying hidden primitive roots preserves all required distinctness. These are genuinely distinct feasible fine offsets, not many copies of one offset. This claim is about accessibility, not any lower bound for signed amplitude offsets or their sum. If there is no feasible visible assignment, the selected coset score vanishes and no accessibility is asserted.

The result extends rank-free marked network deletion to these genuine large coarse partition sectors and their exact primitive distinct strata. It does not show that the full unmarked products lie in a small set of such cosets; the required visible-isolate condition prevents silently making all original constraints vacuous.
