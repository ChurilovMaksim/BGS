# Arbitrary-calendar convex tube masks and signed winding deletion at fixed physical coupling

**Registry:** BGS-TRACE-1774. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**New fixed-physical-coupling extension of TRACE-1701–1703.** Use the actual literal \(U_N=e^{iN\tau A_N}M_N\), \(\tau=10^{-80}\), \(N=41^n\), canonical \(5N/4\le m\le7N/4\), the actual full character group and the marked rooted squared-trace coefficient \(A_\beta(k,a)\) of shadow-union.md. The new selector need not consist of rational templates, exact orbit templates, or templates with uniqueness or entrance-spacing conditions. All masks at a fixed calendar window are treated by an exact convex-cell decomposition on the finite winding grid, not by ordinary inclusion–exclusion with exponentially many intersections. This is a fixed \(\tau\) signed subtotal result for the **actual pin** (\(\chi_0=1,k=0\) included), not a conditional-to-pin reconstruction.

## 1. Statement

Use \(S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\), \(L=S^{-1}\), \(A=S^t\) and \(J(q,p)=(p,-q)\), so \(AJ=JL\). These signs agree with the winding convention; in the arbitrary-weyl-tubes.md convention the physical coordinate of \(NJb\) is \(b\). Let \(D_m=\ker(L^m-I:\mathbb T^2\to\mathbb T^2)\). Fix a common calendar origin \(j\in\mathbb Z/m\), an integer \(1\le H\le m-1\), and \(\rho=10^{-4}\). Suppose an arbitrary family of \(K\ge1\) templates is specified: \(b_{i,t}\in\mathbb T^2\), \(1\le i\le K,\ 0\le t\le H\), with no orbit condition or arithmetic bound, and allowed to depend on \(N,m\). Put
\[
 \Gamma_i=\{a\in D_m:\ d_\infty(L^{j+t}a,b_{i,t})\le\rho
                                      \ \text{for all }0\le t\le H\},
 \qquad
 \Gamma=\bigcup_{i=1}^K\Gamma_i.
\tag{1}
\]
Let \(B:D_m\to\mathbb C\) be any multiplier with finite Fourier Wiener norm \(\|B\|_{\mathcal A(D_m)}=\sum_{\chi}|\widehat B(\chi)|\). Then, uniformly in the chosen templates, calendar, Weyl mark k and full observed characteristic \(\chi_0\),
\[
 \boxed{
 \left|\sum_{a\in\Gamma\setminus\{0\}}
          B(a)A_\beta(k,a)\chi_0(a)\right|
 \le C\|B\|_{\mathcal A}N^2
       [K(H+1)+1]^3 (m+H+1)^{12}
       \big(e^{-cH/(\log N)^2}+m e^{-c_\tau N}\big).}
\tag{2}
\]
All constants are fixed for the actual native map, independent of \(K,H\), template entries and Fourier mask; onset may depend arbitrarily on the tiny fixed \(\tau\). If the RHS is larger than trivial bounds the estimate remains mathematically valid. In particular for each \(D,K_0>0\), if \(\|B\|_\mathcal A\le N^{K_0}\), \(H\ge C_{D,K_0}(\log N)^3\), and \(K\le\exp(c_0H/(\log N)^2)\) for sufficiently small absolute \(c_0>0\), then the left side is \(O_{D,K_0}(N^{-D})\). No disjointness of templates or overlap uniqueness is required. The exact union is once counted, with all selected actual Fourier phases. A mask consisting of arbitrary subsets with uncontrolled Wiener complexity is not covered.

The same-calendar condition is important: the proof uses a single change of variables by \(L^j\), a permutation of \(D_m\). It does not assert that a union over all unrelated calendar starts is controlled by summing signed subset bounds.

## 2. Arbitrary successful paths become ordinary convex polygons

Drop empty \(\Gamma_i\). For each nonempty one choose any \(a_i^\ast\in\Gamma_i\); this is a purely geometric witness, determined by the finite set (1), not a change of actual quantum data. Both the reference and every selected \(a\) are exact periodic bare orbits. At each date set
\(x_t=\operatorname{center}(L^{j+t}(a-a_i^\ast))\),
\(e_t=\operatorname{center}(b_{i,t}-L^{j+t}a_i^\ast)\). Then
\(\|x_t\|_\infty\le2\rho,\ \|e_t\|_\infty\le\rho\). The integer residual \(x_{t+1}-Lx_t\) has norm at most \(2\rho(1+\|L\|_\infty)\le16\rho<1\). Hence \(x_t=L^t x_0\) on the real cover without jumps. Since \(\|x_t-e_t\|_\infty\le3\rho<1/2\), the selection tests are precisely
\[
                  \|L^t x_0-e_t\|_\infty\le\rho,\quad 0\le t\le H.
\tag{3}
\]
Conversely these real inequalities imply \(\|L^t x_0\|_\infty\le2\rho\) at all dates including 0; modulo \(\mathbb Z^2\) they therefore recover exactly the torus selection, with no possible missed wraps. They are \(4(H+1)\) ordinary affine half-plane inequalities in dimension two. The arbitrary irregularity of \(b_{i,t}\) changes the thresholds only.

Set \(M=|D_m|=|\det(L^m-I)|\), so \(D_m\subset (\mathbb Z/M)^2/M\), and \(\log(2M)=O(m)\). Apply the common permutation \(a\mapsto L^ja\) before forming the masks. In integer grid coordinates \(X\in\{0,\ldots,M-1\}^2\), the centered coordinate \(Mx_0\) equals \(X-X_i^\ast+Mq\) for one of at most nine \(q\in\{-1,0,1\}^2\), where \(X_i^\ast\) represents \(M L^j a_i^\ast\). Include the centered square bounds; the initial \(2\rho\) condition is far from any centered tie. In each piece (3) becomes the restriction of a convex polygon in this common square. Its inequalities have integer coefficients: after multiplying by M, a real upper threshold is replaced by its floor, and a real lower threshold by its ceiling (equivalently negate and take floor). This preserves exactly the integer grid, even for an arbitrary irrational template. There are \(O(H+1)\) inequalities per piece. Their integer coefficients, including constants, are bounded by \(C M 7^{H+1}\) in absolute value, using \(\|L\|_\infty=7\). Thus the entire library is represented on the common physical grid by at most \(9K\) convex polygon pieces, bounded by \(P=O(K(H+1)+1)\) straight lines (include the common square boundary). Degenerate polygons of dimension zero or one are permitted.

## 3. Fourier Wiener cost of a complete arrangement, with no Boolean blowup

We give the elementary finite Fourier arguments explicitly. On \(G_M=(\mathbb Z/M)^2\) use the chosen representatives \(0,\ldots,M-1\). A half-plane test \(u_1X_1+u_2X_2\le b\) with integer coefficients (strict tests may be converted on the integer grid) has
\[
 \|{\bf1}_{u\cdot X\le b}\|_{\mathcal A(G_M)}
 \le C[\log(2M)]^2\log(2R),
 \quad R=2+2M(|u_1|+|u_2|).
\tag{4}
\]
When the test is nonconstant its threshold can be clipped to the actual range of the left side. Embed that range into a cyclic group of integer order at least twice its length and \(O(R)\). The desired integer interval indicator on that cyclic group has Fourier \(\ell^1\) norm \(O(\log(2R))\) by the geometric-sum formula (frequency j bounded by \(C/\min(j,R'-j)\), plus the constant term). Evaluate this Fourier expansion at the real integer linear form \(u\cdot X\). Each resulting plane wave is a product of two possibly nonintegral characters of the representative sets of modulus M. For \(\omega\in\mathbb R\), the discrete Fourier coefficients of \(e(\omega X_1)\) are normalized geometric sums, bounded by
\(\min(1,C/\operatorname{dist}(M\omega-k,M\mathbb Z))\). Summing over k gives \(C\log(2M)\) uniformly in \(\omega\). Hence the product wave has Fourier norm at most \(C\log^2(2M)\), proving (4) without pretending that representative maps into the larger cyclic group are homomorphisms. Constant tests cost at most one. A product of finitely many such tests has Wiener norm at most the product, by convolution.

The arrangement of the P lines in the square (coordinates \(0\le X_i\le M-1\)) has \(O((P+1)^2)\) cells, counting two-dimensional relatively open polygons, open edge segments, and point vertices. This standard elementary count follows by adding lines one at a time: the new line meets at most all previous lines at that many points and is therefore divided into at most \(P+1\) open segments, creating at most that many new cells and edge pieces. On each cell all signs with respect to the input lines are constant, including equality signs on lower-dimensional cells. Thus membership in each original polygon piece, and membership in the union, is constant throughout the cell. Keep exactly the cells whose grid points belong to the union; each such nonempty cell is contained in at least one original polygon piece and can be assigned a certificate i.

Each cell indicator has Wiener norm
\[
       \|{\bf1}_{C}\|_{\mathcal A(G_M)}
                  \le C(P+1)(m+H+1)^{12}.
\tag{5}
\]
Here is a direct proof with irrational-input issues excluded by the integer rounding above. Every vertex of the closed arrangement is a rational intersection of two independent input lines (including square boundaries). Cramer's rule gives homogeneous integer coordinates bounded by \(O((M7^{H+1})^2)\). Every spoke of a fan triangulation of a two-dimensional cell is a line through two such vertices; by their homogeneous cross product its integer line coefficients have bound \(O((M7^{H+1})^4)\). Remove redundant collinear vertices. Triangulate the convex closure by a fan from one vertex. The relatively open interior is the disjoint union of half-open triangles obtained by excluding all outer polygon edges and excluding one earlier internal spoke from each successive triangle. More precisely use the closed triangle \((v_0,v_i,v_{i+1})\), make the test strict on any polygon-boundary edge, and for \(i>1\) additionally on the \((v_0,v_i)\) spoke; consecutive triangles then share no point, the anchor and all outer boundary segments are excluded, and all interior points are covered. Each triangle is a product of at most three affine tests, weak or strict; there are \(O(P+1)\) triangles. A relatively open edge cell lies on its line (two inequalities) and between rational endpoints, defined by strict inequalities in a coordinate nonconstant along that line. A point cell is defined by two coordinate equalities (four tests). These tests can be written with bounded integer coefficients using the same homogeneous coordinates; strict tests on the integer grid have exact integer thresholds. For each of these tests (4) gives \(O((m+H+1)^3)\) since their coefficient bit length is \(O(m+H+1)\). This proves (5), using at most four factors even for the lower-dimensional cells. Restricting to the subgroup \(D_m\) cannot increase Wiener norm: restrict each ambient character and collect equal restricted characters. The permutation by \(L^j\) preserves the norm. Subtracting the origin if present costs at most one.

Thus \(\Gamma\setminus\{0\}\) has a **disjoint, once-counted** decomposition into \(O((P+1)^2)\) cells with \(\mathcal A(D_m)\) norm sum at most \(C(P+1)^3(m+H+1)^{12}\). The cells are not assumed disjoint in the original library; the exact arrangement is the reason no exponential inclusion–exclusion cost appears. No rationality of the original templates was needed.

## 4. Genuine winding coefficient lift and arbitrary hard-aperture compression

Fix a cell and its assigned certificate i. Every selected winding direction \(a\) has physical bare track within \(2\rho\) of the real exact reference \(L^{j+t}a_i^\ast\) throughout the whole H-window. Cut the **total raw net kick jump per date** in the real twisted End product at the common \(J_\mathrm{cut}=\lceil241\tau N\rceil\) of the winding source (TRACE-1701 §3, using the existing total-jump calculus there). Its uniform step error on the full actual characteristic group is \(\delta\le\exp(12\tau N-J_\mathrm{cut}/10)\le e^{-12\tau N}\), and cut factors have norm at most 1+δ. This cutoff is fixed for all cells, not multiplied by their number. The unprojected scalar trace has sup error at most \(N^2m\delta(1+\delta)^m\).

Specifically the exact lifted closed coefficient history of any selected \(a\) has physical finite Weyl labels
\[
 d_t(a)+\ell_t\pmod N,\qquad d_t(a)=\operatorname{round}(NJ a_t),
 \qquad |\ell_t|_*\le R_\mathrm{cut}=2(J_\mathrm{cut}+4).
\]
Here \(a_t\) are the centered lifts of \(L^ta\), \(|x|_*=\max(|x_1|,|x_2|/\sqrt2)\), and \(\ell_t\) is the periodic low variable of the exact winding calculation. These are precisely the conclusions of shadow-union.md §3: full Fourier-character orthogonality fixes the unique integer-lift endpoint; the centered translational correction makes the low variable periodic; stable/unstable propagation bounds it. The physical residue is the sum \(d_t(a)+\ell_t\), not the low variable alone. Truncation includes all modular carrier alias phases; no fractional physical Weyl is used.

Since \(R_\mathrm{cut}/N\le 483\tau\) eventually and the reference track is within \(2\rho\) of the selected bare track, every selected physical label lies within torus sup radius \(3\rho\) around the real reference \(L^t a_i^\ast\) in the physical displacement convention of arbitrary-weyl-tubes.md. Insert the actual coordinate projections onto those balls on one contiguous ordinary subinterval of the H-window avoiding the original terminal. A cyclic window can be split at the original terminal; take a piece of length at least \(H/3-O(1)\), which suffices after adjusting constants (short H is harmless). Every contributing cut monomial for every \(a\) in this cell survives these projections, so its selected Fourier coefficients equal those of the projected cut full function, with no per-direction error.

We recall the exact twist gauge proof because changing arbitrary template centers directly would not justify an equality of cut steps. Use the genuine real **reference orbit** \(r_t=NJ L^ta_i^\ast\bmod N\), with \(r_{t+1}-Ar_t\in N\mathbb Z^2\). For a retained ordinary integer Weyl residue choose its unique local representative \(r_t+p\) with real offset \(|p|_\infty\le3\rho N\). Then \(p'-Ap\) is integral at a step between retained endpoints. It is the modulo-N raw innovation, and its sup norm at most \((1+\|A\|_\infty)3\rho N\le0.0024N\); the raw innovation has bound \(\sqrt2 J_\mathrm{cut}\ll0.001N\). Both bounds ensure that the congruence is equality as an integer. In the exact translated characteristic chart of TRACE-1701 the raw innovation \(v_t\) carries the phase \(e(v_t\cdot s_t)\), \(s_{t-1}=Ss_t\). Thus on retained coordinates the multiplier is \(e(p'\cdot s_t)e(-p\cdot s_{t-1})\), which telescopes. All finite entries remain their genuine pinned cut entries, with the original Weyl signs. These real offsets are only labels of coordinates; no fractional Weyl is inserted. The endpoint Weyl mark is kept in its original physical terminal. This uses a reference with no bound whatsoever on its conductor; the exact orbit comes from nonemptiness of the arbitrary tube selector.

The remaining projected interval is precisely a compressed **true pinned one-copy adjoint** with masks in radius \(3\rho<1/1000\). TRACE-1703 (arbitrary-weyl-tubes.md) therefore bounds its traceless norm by \(C e^{-cH/(\log N)^2}\), after absorbing the fixed subinterval factor into c. No nonzero-center assumption is needed. The ordinary cut interval differs from this uncut compression by at most \(m\delta(1+\delta)^m\). All outside factors have norm at most 1+δ; the terminal Weyl has norm one.

All cut steps preserve the genuine scalar line and its orthogonal complement exactly: a raw commutator jump starting at or ending at zero ordinary residue has its sine factor zero; net-jump truncation retains the scalar identity's constant path, as in rational-shadow-extension.md §2. Hard projections commute with the scalar line; the twisted terminal Weyl adjoint fixes it. Thus the scalar part of the projected trace is a twist-independent number 0 or 1. We remove that number before bounding because the cell masks have explicitly been restricted to \(a\ne0\); it contributes none of the relevant Fourier coefficients. Taking ordinary trace on the true traceless sector, of dimension \(N^2-1\), the projected sup norm after scalar subtraction is bounded by
\[
             C N^2( e^{-cH/(\log N)^2}+m e^{-c_\tau N}),
\tag{6}
\]
using m∼N and absorbing \((1+\delta)^m\) into constants. The full unprojected cutoff error obeys the same second term. This is not a bound for unprojected trace, but a common compressed representation of the selected coefficient on its own cell.

## 5. Summation, precise asymptotic range, and entropy limitation

For each cell \(C\subset D_m\setminus\{0\}\), its selected Fourier coefficients are those of the compressed cut function on C. For any multiplier B and observed character \(\chi_0\), Fourier inversion gives the signed pairing bound \(\|B{\bf1}_C\|_{\mathcal A}\|F\|_\infty\le\|B\|_\mathcal A\|{\bf1}_C\|_\mathcal A\|F\|_\infty\), including the full unprojected cutoff error. Apply (6) and sum over the disjoint once-counted cells using §3. Since \(P=O(K(H+1)+1)\), this is exactly (2). The native constants may be decreased to absorb fixed factors; original scalar and terminal correctly retained in all masks.

If \(K\le e^{c_0H/(\log N)^2}\), choose \(3c_0<c\) with a fixed safety margin. For m∼N the polynomial costs including H, B and N² are at most a fixed power of N depending only on \(K_0\). Take \(H\ge C_{D,K_0}\log^3 N\) large enough for \(N^{-D}\) decay. The cutoff term still wins uniformly since \(H\le m\) and \(\log K=O(N/\log^2N)=o(\tau N)\) for the fixed positive \(\tau\). This proves the claimed arbitrary-library range.

This result does **not** solve the full winding sum. The exact geometry supplies its own limitation. Every nonempty arbitrary tube in (1) lies inside the ordinary two-ended tube about \(a_i^\ast\) of width \(2\rho\), with area \(O(\lambda^{-H})\) in the fundamental chart (stable extent O(1), unstable extent \(O(\lambda^{-H})\)). The even/odd mesh comparison in shadow-union.md §9 gives a mesh of denominator \(q\asymp\lambda^{m/2}\) in \(D_m\) of bounded index. Each narrow parallelogram has fixed perimeter, so its grid count is \(O(|D_m|(\lambda^{-H}+\lambda^{-m/2}))\), with the latter term from boundary squares. Hence for \(H=o(m)\) and these libraries the relative coverage is at most \(C K\lambda^{-H}\to0\) whenever \(\log K=o(H)\). The exact signed removal, though it treats exponentially many winding directions and arbitrary real template masks with overlaps, cannot cover a macroscopic fraction through this entropy budget.

An elementary nonnative information obstruction reinforces the boundary. On the finite character group let a synthetic positive function be \(F(\chi)=1-\eta/M+\eta{\bf1}_{\chi=1}\), \(M=|D_m|\), 0<η≤1 (or η growing moderately up to N²). Its zero Fourier coefficient is exactly 1 and every nonzero Fourier coefficient equals η/M, strictly exponentially small at Heisenberg m. It is an exact autocorrelation in the dual winding representation, since any nonnegative finite Fourier-side function is the squared modulus of its pointwise positive square root and inverse transform provides coefficients. Every mask with vanishing coverage above has signed nonzero subtotal bounded by η times that coverage (unit character signs, bounded B), yet the pinned value tends to \(1+\eta\) for fixed η, rather than one. This is explicitly **not** an alternative claim about the actual native amplitudes or dynamics. It shows that the entire family of such valid local signed deletion statements together with positivity and average normalization alone cannot determine a pinned value. A genuinely different cancellation or spectral mechanism for the complementary full-entropy winding mass is required.

## Verification boundary

Inherited inputs: actual native total-jump/lift/gauge in shadow-union.md (TRACE-1701) §3–4, real exact-orbit and scalar handling in rational-shadow-extension.md (TRACE-1702) §2, genuine uniform traceless escape under arbitrary radius-1/1000 Weyl masks in arbitrary-weyl-tubes.md (TRACE-1703), all at fixed \(\tau\). New steps are arbitrary-template nonempty-witness unwrapping, exact integer-grid convex arrangement and Fourier Wiener budget; no use of triangular weak Haar mixing or an unproved higher-copy positivity. The theorem would benefit from independent geometric replay for irrational templates approximated by exact rational thresholds, and a scoped arithmetic Lean gate for representative uniqueness and real-lift constraint constants. Not a complete formal proof of the previous native analytic gates.

## 6. Positive squared-sum deletion for arbitrary calendar choices

There is a separate useful conclusion with **no shared calendar**. Give each of K templates its own arbitrary \(j_i\in\mathbb Z/m\), and define its selected set as in (1) with \(j_i\). Then
\[
 \boxed{
 \sum_{a\in\bigcup_i\Gamma_i,\ a\ne0}
               |A_\beta(k,a)|^2
       \le C K N^4\big(e^{-2cH/(\log N)^2}
                         +m^2e^{-2c_\tau N}\big).}
\tag{7}
\]
Indeed the nonempty witness and physical projection argument of §4 applies separately to the whole selected set for each template, not just one cell (same reference for all directions in its tube). The actual selected cut coefficients of every nonzero direction each equal those of a single common compressed function after scalar subtraction. Parseval on the full finite character group bounds their total squared modulus, without multiplying by the number of directions, by the square of its sup norm from (6). The uncut error on the full group likewise has squared Fourier norm at most its squared sup norm; use \(|a+b|^2\le2(|a|^2+|b|^2)\). Sum over K using positivity, which is allowed even with arbitrary overlap and arbitrary calendar: no signed-subset inference is made. This is uniform in integer Weyl mark k, and hence remains true on averaging over all \(k\bmod N\) without any extra loss.

In the same growth window K≤exp(c' H/log²N) and H≥C_D log³ N this gives \(O_D(N^{-D})\) for the full selected squared Fourier mass. In particular removing any such family of modes changes the normalized squared variation of the rooted character distribution by this negligible amount, since Parseval is exact. This positive-mass result still does not imply a signed pinned subtotal for unions across different calendar origins; we retain their distinct scopes.
