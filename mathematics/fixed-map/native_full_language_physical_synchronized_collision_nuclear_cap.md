# Full-language synchronized physical collision: an aggregate nuclear saving beyond word entropy

Use the actual native finite unitary \(U_N\) and the uniform moving local-aperture nuclear construction. Choose a fixed finite collection of nonnegative smooth local aperture symbols \(\chi_a\), all with sufficiently small support diameters, with \(\sum_a\chi_a\le1\). Require a nonempty fixed open loss set \(W\) and \(\epsilon_0>0\) on which \(c(x)=\sum_a\chi_a(x)^2\le1-\epsilon_0\). For example take disjoint small Gevrey boxes with individual plateau-one inner boxes and a nonempty gap; more generally overlapping smooth symbols are allowed with the same sum and loss conditions. This condition permits genuine hard-confident local labels, rather than demanding that every label be strictly below one globally. Let \(A_a=\mathcal A_N(\chi_a)\) be the actual coherent effects and for every length-\(r\) alphabet word write
\[
        B_w=A_{a_r}U_N\cdots A_{a_1}U_N .
\]
All words are included, with no entropy restriction and no exclusion of high-complexity itineraries.

**Theorem.** For every fixed \(C_0<\infty\), there is a fixed \(\delta>0\) such that uniformly at integer \(\lceil\log_{5.5}N\rceil+b\le r\le C_0\log N\),
\[
                    \sum_{w\in\mathcal A^r}\|B_w\|_1^2
                                      =O(N^{1-\delta}).      \tag{1}
\]
Here \(b\) is a fixed offset. In particular for all comparable Heisenberg clocks \(m,n\), the actual full-language synchronized physical tensor trace is bounded in absolute value by the same quantity:
\[
 \left|\sum_{w\in\mathcal A^r}\operatorname{Tr}(B_wU_N^{m-r})
                       \overline{\operatorname{Tr}(B_wU_N^{n-r})}\right|
                      \le C N^{1-\delta}.                  \tag{2}
\]
At equal clocks this is a nonnegative sum of squared actual traces; summed in the canonical window with its \(N^{-2}\) normalization it is \(O(N^{-\delta})\). This is a true physical full-language collision estimate including every local word, not a triangle estimate of an exponentially large family by its sup word norm. It does **not** yet identify these quantum tensor insertions with the corresponding old TRACE-765 orbit event, and it does not prove a trace estimate for a square-normalized partition with no classical loss.

## 1. Aggregate Hilbert--Schmidt mass and actual positive escape

The coherent frame is an isometry, so positivity and \(\sum_a\chi_a\le1\) imply exactly \(0\le A_a\le I,\ \sum_a A_a\le I\), hence \(\sum_a A_a^2\le I\). Define the completely positive map
\[
                      Q_N(X)=\sum_a A_a U_N XU_N^* A_a.
\]
It is subunital, hence contracts operator norm on Hermitian inputs by order; it is subtrace-preserving on positive inputs because \(\sum_a U_N^*A_a^2U_N\le I\). Direct chronological expansion gives
\[
                 \sum_{|w|=r}\|B_w\|_{\rm HS}^2
                                 =\operatorname{Tr}Q_N^r(I).   \tag{3}
\]
This is the actual quantum instrument, without treating its different words as orthogonal.

We control (3) at a shorter fixed sub-Ehrenfest logarithmic duration and use positivity afterward. For the symbol \(b_s=\prod_{j=0}^{s-1} c\circ F^{-j}\) with \(b_0=1\), every fixed derivative/Wiener norm is \(O(e^{C s})\), using \(0\le c\le1\), the fixed smooth map and Leibniz (only a fixed number of factors differentiated). The exact one-step Egorov and coherent/Weyl comparison and ordinary symbol product bound of the original chronology theorem yield
\[
                 Q_N(\operatorname{Op}_N(b_s))
                  =\operatorname{Op}_N(b_{s+1})+O(N^{-1}e^{Cs})
\]
in operator norm: apply the actual conjugation by \(U_N\), whose principal symbol is the pullback by \(F^{-1}\), then each coherent left/right mark contributes \(\chi_a^2\). The Hermitian remainders telescope through the actual subunital map; thus \(Q_N^s(I)=\operatorname{Op}_N(b_s)+O(N^{-1}e^{C's})\). Normalized finite trace of \(\operatorname{Op}_N(b_s)\) differs from its area integral by at most \(N^{-M}e^{C_Ms}\) for a fixed sufficiently large Fourier moment, by finite ordinary Weyl orthogonality and the high-label tail (no aliased low label formula). Choose \(s=\lfloor c_0\log N\rfloor\) with fixed small positive \(c_0\) so these errors are polynomially small.

The classical area expectation of \(b_s\) is exponentially small. Indeed the pressure-zero mixing Markov code has a fixed cylinder whose image is inside \(W\). As in the positive marker escape proof, from any admissible prefix one can in a fixed bounded next block specify a bridge and that cylinder, with uniformly positive conditional Gibbs probability by bounded distortion and the primitive transition matrix. On such a visit one factor \(c\) is at most \(1-\epsilon_0\); all other factors are at most one. Iterating conditional expectation on disjoint complete blocks shows the expectation of the product is at most \(C(1-p_0\epsilon_0)^{\lfloor s/L\rfloor}\) for fixed \(p_0,L>0\). More explicitly the product is bounded by the product of \((1-\epsilon_0 1_{H_j})\) for the chosen cylinder hit event in each disjoint block, and each next factor has conditional expectation at most \(1-p_0\epsilon_0\) given all preceding blocks; iterate from the last conditional factor. Stationarity identifies backward and forward product expectations. This uses the actual invariant area and a fixed open loss, not an independence assumption for orbit visits.

It follows that \(\operatorname{Tr}Q_N^s(I)=O(N^{1-\delta_0})\) for a fixed \(\delta_0>0\). Since \(Q_N\) preserves positivity and is subtrace-preserving, (3) gives for every \(r\ge s\)
\[
                         \sum_w\|B_w\|_{\rm HS}^2
                                      \le C N^{1-\delta_0}.  \tag{4}
\]
No fixed-time Egorov statement was extrapolated across the actual long chronology.

## 2. Uniform joint derivatives at every fixed WKB order

The moving-aperture proof established joint endpoint regularity of the leading kernel and output-position derivatives of its finite correction coefficients. For the aggregate nuclear estimate we additionally need the same joint derivative bounds for each fixed number of correction orders. This follows directly from the global horizontal graph transform with the input momentum parameter \(\eta\), as we now specify.

Write \(g_i(q,\eta)\) for the graph slope function (the graph momentum, not its derivative), initially \(g_0(q,\eta)=\eta\), and the previous inverse position map \(q=\varphi_i(Q,\eta)\). Each step is the same actual near-linear canonical map with a possible affine integer recentering. At fixed \(Q\), differentiating the generating graph with respect to \(\eta\) yields
\[
       \partial_\eta g_{i+1}(Q,\eta)
        =\frac{\partial_\eta g_i(\varphi_i(Q,\eta),\eta)}
               {Q_q+Q_p\partial_q g_i},                   \tag{5}
\]
by determinant one, exactly as the first graph derivative formula. Also \(\partial_Q\varphi_i\) is the inverse of that same uniformly expanding denominator. To bound all mixed derivatives of a fixed total order \(d\ge2\), repeatedly differentiate the exact two graph relations. The coefficient of the highest old derivative is the determinant-one reciprocal denominator times pullback of its derivative tensor by the first derivative of \((Q,\eta)\mapsto(\varphi_i(Q,\eta),\eta)\): this follows from implicit differentiation, since the highest old variation enters the two equations linearly and solving for its graph-momentum variation is precisely the determinant-one factor in (5). In a derivative with \(a\) copies of \(\partial_Q\) and \(b\) copies of \(\partial_\eta\), total \(a+b=d\), the term with the same \(b\) input-momentum derivatives has coefficient \((Q_q+Q_p\partial_q g_i)^{-1-a}\), strictly contracting uniformly. Every other highest-order term has fewer than \(b\) input-momentum derivatives: a pullback \(\partial_Q\) is always \((\partial_Q\varphi_i)\partial_q\) and a pullback \(\partial_\eta\) is \(\partial_\eta+(\partial_\eta\varphi_i)\partial_q\). All lower-total-order terms have already bounded coefficients. Thus induction first on total order, then on the number \(b\) within that order, gives uniform bounds for all fixed joint derivatives of positive order of the graphs. The initial slope derivative (5) and the earlier global horizontal derivative bound start this induction. For the inverse position maps themselves, implicit differentiation using the same denominator gives bounded fixed mixed derivatives. Compositions of these maps with the common parameter \(\eta\) also have bounded fixed derivatives: add the next inverse map on the outside, so every highest-order derivative of the previous composition is multiplied by its uniformly contracting first position derivative, and all other terms use bounded lower derivatives. For first parameter derivatives this is simply the usual affine geometric recursion. This argument is unaffected by any integer deck recentering.

Consequently every fixed-order stationary-phase or pseudo-differential graph transport correction, obtained from the exact smooth real-\(h\) kernel amplitude and fixed coherent-symbol Fourier expansion, has uniformly bounded mixed coefficient derivatives and fixed differential order in the previous amplitude's position variable. Its support is the original transported support intersected with the next symbol support closure. If one keeps any fixed \(L\) correction orders, the resulting triangular recurrence is
\[
 a_{i+1,\ell}=T_i a_{i,\ell}+\sum_{j=1}^{\ell}L_{i,j}a_{i,\ell-j},\quad 0\le\ell\le L.
\]
The principal \(T_i\) is multiplication by a fixed-smooth half-density/aperture factor of sup norm at most \(q_*=5.5^{-1/2}\) after the first step, followed by its inverse position map. Products of such transports have joint \(C^d\) bounds \(C_d(1+i)^d q_*^i\) times the input derivative bound, by the product rule and the above composition bounds. Iterating the finite triangular recurrence gives \(\|a_{i,\ell}\|_{C^d(Q,\eta)}\le C_{d,L}(1+i)^{B_{d,L}}q_*^i\) for every fixed order. The fixed-order sampled remainder at each exact finite step is \(O(h^{L+1})\) in the normalized vector norm: the exact real-\(h\) amplitude admits this order, stationary Hessian is uniformly nonzero, and the same fixed smooth Fourier tails, local sampling and far-deck integration-by-parts estimates of the audited moving nuclear theorem apply. Summing errors through exact contractions gives \(O((1+r)h^{L+1})\) per actual finite momentum beam. All constants depend on the chosen finite orders but not on the word, duration within the specified logarithmic window, or input momentum. No arbitrarily high order is taken as a function of \(N\); we choose a large **fixed** order below.

## 3. Aggregate low-rank approximation without a word count loss

For each word either its retained WKB terminal coefficients are zero (impossible local trajectory), or choose a true support-closure reference trajectory as in the moving nuclear proof. The mixed generating phase separates into independent input/output phases and a residual whose fixed derivatives are \(O(5.5^{-(r-1)})\); hence the residual exponential at these durations has bounded fixed derivatives. All finite retained correction kernels share that same phase. After unitary row/column removal of the endpoint phases, they are compact joint endpoint symbols with fixed derivative bounds supplied by §2, multiplied by \(N^{-1/2}q_*^{r-1}\), with harmless polynomial factors in \(r\). The finite initial and final unitary endpoint factors from writing \(B_w\), rather than the version with no final unitary, do not change any norm or rank.

Truncate the separated two-dimensional ordinary Fourier series to \(|a|,|b|\le K\). Its rank is at most \(2K+1\) (the rows lie in the span of those Fourier characters); this is also true of the combined retained correction kernel since all orders have the same row/column phases. Each rank-one character has nuclear norm \(N\). Fixed-order integration by parts in the joint endpoint symbol, and the actual sampled remainder of §2 bounded in nuclear norm by \(N\) times the maximum column remainder, therefore produce a rank-\(2K+1\) matrix \(R_w\) with
\[
  \|B_w-R_w\|_1\le C_{D,L}(1+r)^{B_{D,L}}\sqrt N q_*^{r-1}K^{-D}
                                  + C_L(1+r)N^{-L}.       \tag{6}
\]
This holds for every fixed Fourier decay order \(D\) and WKB order \(L\), uniformly over all words. At \(r\ge\lceil\log_{5.5}N\rceil+b\), the square-root prefactor is bounded. The count of all words in the fixed upper logarithmic window is at most \(N^{C_0\log|\mathcal A|}\), a fixed polynomial even though their entropy per date is unrestricted. Choose \(K=\lfloor N^{\delta_0/4}\rfloor\), and then sufficiently large fixed \(D,L\) so that \(\sum_w\|B_w-R_w\|_1^2=o(1)\) by (6). The constants and finite expansion order are fixed before taking the limit. This uses the large derivative order to defeat the number of words, not an assumption that all word errors cancel.

Finally for each word,
\[
 \|B_w\|_1\le\|R_w\|_1+\|B_w-R_w\|_1
       \le\sqrt{2K+1}\,\|B_w\|_{\rm HS}
         +(1+\sqrt{2K+1})\|B_w-R_w\|_1.
\]
Square and sum, then use (4),(6). The result is \(O(KN^{1-\delta_0})+o(K)=O(N^{1-3\delta_0/4})\), proving (1). Equation (2) follows by trace duality against the actual unitary powers. This gives a synchronized physical squared-nuclear saving for all words, with no requirement that different word matrices be pairwise orthogonal.

## 4. Scope and remaining orbit/diagonal bridge

The loss condition is genuinely a condition on the physical aperture family, but is compatible with fixed plateau-one neighborhoods. It enters only the classical/instrument survival mass; no assumption of uniform strict overlap is used. Conversely a square-normalized full generating partition with \(\sum\chi_a^2=1\) everywhere has no such positive escape, so (4) does not follow there. The diagonal stationary channel or any exact trace-preserving normalized instrument is not altered by this theorem. The estimate concerns actual finite quantum collision words; it is not automatically a signed bound on the corresponding pair of explicit old TRACE-765 marked periodic sums. In particular the uncorrected tensor band's first-degree parity gives an operator error of order \(h\), whose dimension-\(N^2\) trace cost need not be \(o(N)\); a further globally controlled comparison is needed. The theorem does not evaluate arbitrary unmarked generic primitive interference or the canonical BGS plateau.
