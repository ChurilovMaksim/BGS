# Targeted downstream impact of TRACE203 and TRACE229 corrections

Inspected registry and canonical sources, relevant original N7/N8b packets. No downstream proved conclusion in the requested ID list was found to rely on either specific false assertion (weighted-Lidskii pure exponential inference in TRACE203, and non-isotropic sign at q²|h in TRACE229).

## TRACE203 correction
- TRACE204: uses finite additive-character inversion and quadratic Gauss completion (TRACE212), not spectral expansion.
- TRACE215: uses Cauchy contour powers and trace norm of B L^m on actual lifted operators, no weighted-Lidskii inference.
- TRACE216: exact finite automaton identities, no spectral expansion.
- TRACE221: exact decomposition on four common rank-one automaton sectors read out by scalar coefficients, converting the marked trace to actual unweighted sector traces; cycle origin contributes 1/3 from exact symmetry, so Lidskii can be used in those true trace-class sectors. This is a valid additional structure, not the false general assertion. Coefficient cancellation independent of Jordan problem.
- TRACE222: factorwise antiunitary and reflection identities only; exact traces transform by conjugation.
- TRACE223: count/disc/rest certificates for actual operators; no spectral marked trace inference.
- TRACE226: blockwise marked trace retained, bounds via Cauchy+trace norm rather than spectral sum.
- TRACE266: periodic product identity uses only exact transfer word expansion and periodic twist, not weighted spectral sum. **Separate wording gap:** registry explicitly calls p-step operator a finite H²-Galerkin operator and claims exact Zhat; finite Galerkin/truncation cannot give exact full-alphabet Zhat, even though 3p vs p product identity is exact for the *same* projected model. Repair using full lifted vertex−edge transfer: Zhat_{3p}=c_3p Σ_F a_F Tr(J_F Π_F^3) with F the relevant V/E family/sector/block, Π_F=p-step exact twisted product (TRACE197 and 221/226), and finite Galerkin numerical approximation separately. TRACE288's actual full-family sum has precisely this form and follows directly; no bound depends on finite Galerkin equality. No new solver or status upgrade needed, but source 266 should be clarified.

## TRACE229 signed nonisotropic error at q²|h
- TRACE237: explicitly prime q||h (one missing label); formula correct.
- TRACE245 and TRACE286: use absolute weight bounds / sums of |W|, unaffected by sign.
- TRACE288: W(y) carried as general coefficient from exact class identity; no sign evaluation required.
- TRACE292: explicitly q||h, isotropic weights (q−2)/q², correct.
- TRACE293: explicitly q||h, missing-label sign reversal W(-rho)=conj W(rho), correct; at q²|h full sum real −1/q², same conjugation relation still holds.
- TRACE296: assumes h_p squarefree and uses magnitude unit beta weight; unaffected.
- TRACE313: arithmetic orbit lemmas independent of weights. Weight-amplification A_c in original N8b §3 uses squarefree-type isotropic expression Π_{r|c}(r−2)/r² and assumes I(c)∈[1,1.2]. This is a separate scope gap at prime powers, not propagation of the nonisotropic sign error. Exact isotropic weight for fully isotropic Nβ≡0 mod c is n_c/c² = c^-1 Π_{r^a||c, saturated in h_m}(1−2/r) Π_{unsaturated}(1−1/r). At c|h_p with h_p squarefree, gcd(h_p,K_p)=1, factors saturated and N8b expression/ratio valid. For prime powers must replace by valuation-correct formula; at proper divisor with partially included power use unsaturated correction. No known actual non-squarefree h_p at large prime p claimed; do not infer squarefreeness from lack of examples. The original N8b referee explicitly did not rederive I(c)∈[1,1.2]. Independent weight identity remains exact using general product.
- TRACE314: uses per-level Dev_d≥−n_d|Z_rho|²/d², trace-norm Cauchy and positive isotropic family driver F_m; not nonisotropic signed complete sum. The driver lower bound at composite h_p uses isotropic weight; ensure prime-power correction above when invoking general composite case. In particular exact n_c/c²≥(1/c) Π_{r|c}(1−2/r), and for c=h_p this lower bound suffices for a uniform positive driver constant via q≥2p+1 and ω(h_p)=O(p/log p), without assuming squarefree. The sign error does not invalidate bound. Original N7 v2 two-term threshold 339 separately reviewed by historical referee; not a new rerun in this impact note.
