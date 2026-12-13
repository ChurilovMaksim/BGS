# Spatial law of any macroscopic unmarked trace, and the critical two-component mixture

Registry: **BGS-TRACE-657**. Independently checked internally; no external refereeing.
12 December 2026. Scoped project proof. Original pinned physical map, fixed literal coupling, true zero boundary, odd N, m comparable with N. R = raw_synchronized_analytic; D = raw_synchronized_diagonal; C = raw_synchronized_critical. Let p_m=Tr U_N^m and μ=H^{-1}_* area on bare labels. For a fixed bare Wiener function g and an arbitrary fixed bare two-label Wiener test D0, define
$
 A_m(g)=\sum_X\beta(HX)g(X),\qquad
 T_0(D_0)=\sum_{X,Y}\beta(HX)\overline{\beta(HY)}D_0(X,Y).
$
The raw unmarked winding measures obey, uniformly in the chosen compact Heisenberg band,
$
 A_m(g)=p_m\int g\,d\mu+o(N),\qquad
 T_0(D_0)=|p_m|^2\int D_0\,d(\mu\otimes\mu)+o(N^2).
 \tag{M1}
$
Both statements are uniform for compact families in the relevant Wiener norm. These are signed weak asymptotic statements at dimension scale, not bounded total-variation assertions.

Combining (M1) with C1 for the cosine distance and the exact critical kernel
(K_2(s)=2[1-(1+s)e^{-s}]/s^2) continued to one at zero, gives the original fully marked two-component limit:
$
 \sum_{X,Y}\beta(HX)\overline{\beta(HY)}
     D_0(X,Y)K_2(S(X,Y))
 = \int D_0(X,X)\,d\mu(X)+\frac{2|p_m|^2}{m^2}\int D_0\,d(\mu\otimes\mu)+o(1).
 \tag{M2}
$
For distinct primitive orbits omit the diagonal term. This is at zero relative offset for general D0. It holds at any relative offset for D0=1 by rotation of one periodic root. In particular every fixed test of **zero product-area mean** has the pointwise critical diagonal law without any assumption about macroscopic trace peaks. A concrete test with diagonal value one is (D_0(X,Y)=1-V_0(HX,HY)). Its product-area mean is zero, and it is not a positive test. Equivalently, if m/N→r>0 and |p_m/N|²→γ along a subsequence, any critical paired weak limit against Wiener tests is the diagonal probability plus (2γ/r²) times product area. This does not bound γ at a specified clock.

## M3. Commuting trace is spatially flat at dimension scale
For a fixed smooth physical symbol G of zero area mean let Q_N(G) be its Weyl or frame quantization on the actual zero-comb space. Then
$
 \sup_{m\in\mathbb Z}|\operatorname{Tr}(U_N^m Q_N(G))|
                \le C_G N/(\log N)^{1/2}.                    \tag{M3}
$
For each j let Q_j=U_N^{-j}Q_N(G)U_N^j (Heisenberg orientation matches C4). On the normalized trace Hilbert space, the Gram matrix of Q_0,...,Q_{b-1}, (b=\lfloor c\log N\rfloor) with c sufficiently small, has bounded row sum. For d=|j−k|≤b−1, apply the one-step commutator integration and C8-norm Egorov argument in C2 to G itself; its proof applies to any fixed smooth G by the same weighted absolutely convergent Fourier series. Thus conjugation is operator-norm equal to quantization of (G\circ F^d), up to (O_G(N^{-1/2})), over this short interval. The normalized trace pairing with the fixed Q_N(G) is the corresponding area correlation up to another (O_G(N^{-1/2})). To see the pairing uniformly, multiply the two Fourier series: the nonalias zero mode gives the integral (the Weyl phase there is one), the Gaussian corrections are (O_G(N^{-1} C_1^d)), and terms with total frequency in nonzero (N\mathbb Z^2) cost (O_G(N^{-4}C_1^d)) by the Fourier tails. Decrease c so all errors are (O_G(N^{-1/2})). Stationary mixing yields correlation bounded by (C_Ge^{-c' d}), also for complex G by conjugate pairing. Hence row sums and the Gram norm are bounded independently of b,N.

By cyclicity, each (N^{-1}\operatorname{Tr}(U_N^m Q_j)) equals (N^{-1}\operatorname{Tr}(U_N^m Q_N(G))), since U_N^m commutes with the conjugating powers. The normalized Hilbert–Schmidt norm of (U_N^{-m}) is one, so Bessel via the Gram norm gives (b |N^{-1}\operatorname{Tr}(U_N^mQ_N(G))|^2\le C_G), proving (M3) for all m. A constant symbol is exactly the identity and contributes its mean times p_m. This argument assumes no growth relationship between m and N in the matrix trace estimate.

## M4. Transfer to actual winding coefficients
First take a fixed physical test at finitely many fixed integer dates (g(X)=\prod_j g_j(F^j HX)), with physical trigonometric polynomials (g_j). After a common cyclic shift all chosen dates are in a fixed finite window; this only composes g with the corresponding power and does not change A_m(g) or its area mean. The one-root version of D6–D7 (all other scalar masks one, no defect sites) shows that the sum of (\beta g) equals the trace of the actual finite comb insertions up to (O(N\sqrt h)). More explicitly expand the difference with at least one local insertion defect. Each such defect is (O(\sqrt h)) in trace-class Wiener norm by R7–R8, whereas all other fixed probe kernels are bounded in that norm. The normalized transverse arcs between these fixed slots are bounded uniformly by the moving leading-line contraction and gap in R10, even before closing the trace, exactly as in D7. Thus after factoring the exact unmodified coefficient, the residual bare Wiener coefficient costs (O(\sqrt h)), and the one-root transport bound R4 gives the raw (O(N\sqrt h)) error. This step does not compare the defect to total absolute orbital mass.

On the true zero fibre, the m-step trace with the fixed windows equals (\operatorname{Tr}(U_N^m Q_N(G)) +O(Nh)), (G(z)=\prod_j g_j(F^j z)): move the finite-window probes back to the common input using fixed-time Egorov, and use the exact Fourier Weyl multiplication rule with (O(h)) product errors on fixed smooth symbols. All operator products have bounded norm and no remaining long conjugation is differentiated. The trace error costs N in operator norm. The common scalar normalization between the fibre and beta is the same at all inserts, and it cancels in the identity with p_m (equivalently, choose the zero-comb convention with physical p_m from the start). Apply (M3) to the centered G to prove (M1) for a finite window, with explicit (O_g(N/\sqrt{\log N})) additive error.

The bare Wiener closure of such finite-window tests is the full bare Wiener algebra by D4: the equation (u\circ L-Lu=f\circ H) for (H=\mathrm{id}+u, F=L+f) and convergent stable/unstable geometric inverse express u in the closed algebra generated by physical orbit characters. The one-root R4 bound and (|p_m|\le N) transfer uniform finite approximation to general fixed g; compact-family uniformity follows by a finite net. To obtain the pair statement first take a simple tensor (D_0=g\otimes f), factor the sum as (A_m(g)\overline{A_m(\bar f)}), and use the one-root formula. Finite tensor Fourier sums are dense in the joint Wiener norm, and R4's raw (N^2) bound plus unitary (N^2) cap make the error (o(N^2)). The restriction from all pairs to distinct primitive changes the unweighted subtotal by (O(N)\|D_0\|_{\mathcal A}) from C3 (one-root slices against bounded imprimitive mass and absolute rotations). Hence it does not change the dimension-scale formula. Substituting into C1 proves (M2).

The proof uses no randomness in the physical spectrum, averaging of m, or replacement of the actual periodic amplitudes by a positive measure. Terms involving real phase and matching arithmetic remain open for the unweighted form factor at the CUE scale.
