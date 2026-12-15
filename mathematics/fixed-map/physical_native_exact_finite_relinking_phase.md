# Exact finite-track action and short-run compression for the physical map

**BGS-TRACE-780.** Consider the literal odd-dimensional, zero-character, fixed-strength quantization with classical map \(F\) and its actual prequantum convention from the [corrected physical trace](physical_native_corrected_prequantum_bridge.md). We study a **given genuine pair** of primitive period-\(m\) orbits \(x,y\), with an admitted forward relinking description described below. The result is exact at any allowed clock and any number of cuts. It does not assert that every primitive pair has such a description, integrate the weights over these pairs, or determine the signed form-factor residual.

## 1. Hypotheses, phase and two exact row forms

Index the incoming cut ports by \(i\), let \(c(i)\) be the next source port, and let \(\sigma\) be the permutation that joins source port \(i\) to port \(\sigma(i)\). In the reordered word, the jump at \(i\) is followed by source arc \(\sigma(i)\) of positive integral length; \(c\sigma\) is one target cycle. Assume the true target \(y\) follows the reordered reference at uniformly sufficiently small distance, with fixed close tracking and fixed rooted alignment. Each entire \(\sigma\)-cycle, including all its seam shadow points and leaf connectors, lies in a single contractible local product chart with one lift. These are local zero-winding cycles, not just small individual jumps with unspecified deck circulation.

For each such chart put \(j_C(u,s)=\int_0^u\int_0^s\rho_C(v,r)\,dr\,dv\), where \(u\) labels stable leaves, \(s\) labels unstable leaves, and \(\rho_C>0\) is the symplectic area density. Write \((u_i,s_i)\) for source port \(i\) and \((\widehat u_i,\widehat s_i)\) for the actual target at the jump \(i\to\sigma(i)\) in its common chart. The target label need not equal \(u_{\sigma(i)}\). Then
\[
 A_y-A_x=\sum_i\big[j_C(\widehat u_i,s_i)-j_C(\widehat u_{\sigma^{-1}(i)},s_i)\big]\pmod1.       \tag{1}
\]
With the dual path convention, the same action is
\[
 A_y-A_x=\sum_i\big[j_C(u_{\sigma(i)},\widehat s_i)-j_C(u_i,\widehat s_i)\big]\pmod1.             \tag{2}
\]
No replacement of the actual shadow by the nearby port, quadratic approximation, or error summed over nonswitch dates occurs.

### Exact connector argument

At each reference date \(t\), let \(P_t\) be the short path from the reordered reference \(r_t\) to \(y_t\), first along its unstable plaque, then stable. If \(L_F\) denotes the connection-preserving level-one lift and \({\rm PT}\) denotes transport, its exact covariance is
\[
 {\rm PT}(P_{t+1})^{-1} L_F(y_t){\rm PT}(P_t)
 ={\rm PT}(P_{t+1})^{-1}{\rm PT}(F P_t)L_F(r_t).
\]
At a nonswitch \(F r_t=r_{t+1}\) and \(F P_t=P_{t+1}\) as ordered local plaque paths, by invariance of the two foliations and uniqueness of their local intersection. Uniformly small tracking ensures the single-step transported paths stay in the local domains. Thus the connector there is exactly trivial. In the product of the remaining terms, every actual source edge occurs once, so its scalar product is the source holonomy. At a switch the path runs from port \(i\) to the true target and then back to port \(\sigma(i)\). These connector paths form the directed \(\sigma\)-cycles. Within each common lifted chart, gauge endpoints cancel around that cycle, with no suppressed deck term.

In chart coordinates the switch connector is
\[
 (u_i,s_i)\longrightarrow(\widehat u_i,s_i)
 \longrightarrow y\longrightarrow(\widehat u_i,s_{\sigma(i)})
 \longrightarrow(u_{\sigma(i)},s_{\sigma(i)}).
\]
The two middle legs join on one stable plaque. In the primitive
\(\big(\int_0^s\rho_C(u,r)\,dr\big)\,du\) they have zero integral. This is the \(-\rho_C\,du\wedge ds\) curvature convention used here; equivalently the integrals follow from Stokes on the chart rectangles, without transverse high differentiability. Expanding the other two segments gives the terms of (1) and the difference of the source-port primitive values. The latter telescopes on the cycle. Repeating the argument with stable-first comparison paths gives (2). For an isolated two-port switch with \(p_1=(0,0)\), \(p_2=(u,s)\), \(\widehat u_1\to u\), \(\widehat u_2\to0\), (1) gives \(-j_C(u,s)\), the [maintained directed sign](physical_native_separated_polygon_cycles.md). Equality of (1) and (2) is not time reversal.

## 2. Positive determinant weight at the actual shadow

On each source arc \(i\) from \(i\) to \(c(i)\), use a common product branch from its entrance chart to its exit chart, on which the coordinate map is \((f_i(u),g_i(s))\). It is required to contain the two observed tracks. Such strips can be taken between the close tracks using the [source-centered exact reciprocal chart evolution](physical_native_canonical_comparable_relinking.md), rebasing to the specified encounter charts on overlaps. When applying the interval manipulations in §3, impose a positive product-strip margin explicitly: every interval between the transported coordinates and the additional inverse-pulled endpoint must lie in the same branch, as must its iterated images through the specified run. If that strengthened interval condition is not established, (1)–(2) still apply to the admitted close track but §3 is not invoked.

The true target following source arc \(i\) starts after seam \(\sigma^{-1}(i)\), not at seam \(i\). Hence its outgoing and incoming label equations are
\[
 \widehat u_{c(i)}=f_i(\widehat u_{\sigma^{-1}(i)}),\qquad
 \widehat s_{c(i)}=g_i(\widehat s_{\sigma^{-1}(i)}).                       \tag{3}
\]
The unstable expansion on an arc is \(|f_i'(u)|\) times the output-to-input ratio of the unstable coordinate metric density. These ratios telescope on both cyclic paths because each switch uses the same encounter chart on both adjoining ends. Thus
\[
 \Lambda_x=\prod_i |f_i'(u_i)|,\qquad
 \Lambda_y=\prod_i |f_i'(\widehat u_{\sigma^{-1}(i)})|.                    \tag{4}
\]
The fixed physical map preserves the expanding-line orientation, so the positive orbital determinant factor on each shore is \(\sqrt{\Lambda}(1-\Lambda^{-1})\). The exact pair modulus of the corrected primitive orbital coefficients is therefore the inverse product of those factors. The purely imaginary vertical correction \(\exp((B_y-B_x)/N)\) stays separate and exact; it is not canceled or replaced by its modulus in a signed sum. No termwise equivalence with an implicit transfer weight is assumed.

## 3. Exact endpoint reduction of a stable row run

At fixed unstable/branch data use
\[
 R_i(s)=j_{C_i}(U_i^+,s)-j_{C_i}(U_i^-,s),\qquad
 U_i^+=\widehat u_i,\quad U_i^-=\widehat u_{\sigma^{-1}(i)}.
\]
Then (1) is the sum of those rows and \(R_i'(s)=\int_{U_i^-}^{U_i^+}\rho_i(u,s)\,du\). Across a retained source arc \(i\), \(s_{c(i)}=g_i(s_i)\), \(U_{c(i)}^+=f_i(U_i^-)\), and area preservation gives
\[
 \rho_{c(i)}(f_i(u),g_i(s))f_i'(u)g_i'(s)=\rho_i(u,s)
\]
on the validated strip. Using oriented integrals, pull back the derivative of \(R_{c(i)}(g_i(s))\) by this identity. Its positive endpoint becomes \(f_i^{-1}(U_{c(i)}^+)=U_i^-\), exactly the negative endpoint of \(R_i'(s)\). Therefore
\[
 \frac{d}{ds}\big[R_i(s)+R_{c(i)}(g_i(s))\big]
 =\int_{f_i^{-1}(U_{c(i)}^-)}^{U_i^+}\rho_i(u,s)\,du.                   \tag{5}
\]
For a contiguous run of such source arcs, all inner intervals telescope by the same pullback. The run is a single difference of two \(j\)-values in the initial chart, plus a constant independent of the free stable variable. That constant must be retained; it vanishes if all composed stable branches preserve the reference \(s=0\) and the intervals through that value stay in the branch. This eliminates the short-run **phase** exactly, including neighboring switches. It does not imply a continuous stable integral, a product Gibbs law at the cuts, suppression of unmatched dates or winding cycles, or the \(-4/3\) signed complement.

[Exact finite verification and scope](../../evidence/research/20261215_exact_finite_relinking_phase/README.md).

### Geometric scope beyond the fixed model

The connector and endpoint arguments are intrinsic to an area-preserving surface map with transversely crossing invariant plaques and a connection-preserving prequantum lift. They require the same admitted close tracking, common lifted chart per directed cycle, and product-branch interval conditions. The specific cat kick is needed for the surrounding trace representation, which is not extended by these geometric identities.
