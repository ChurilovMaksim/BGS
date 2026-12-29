# Unchanged TRACE-765 corrected periodic weights: arbitrary-power signed deletion by a fixed smooth chronological occupancy mark

Inherit the original fixed-strength native quantum map, its smooth actual classical map \(F\), the exact corrected prequantum transfer \(E_N\) of TRACE-765 and its **unchanged** periodic scalar \(B_{m,x}\) (including the original once-per-\(N\) action calibration). Let \(p\) be an actual fixed point, \(\lambda=\lambda_p\in(5,6)\) its multiplier. Work with the sufficiently small fixed neighborhood of \(p\) on which the actual long chronological quantum aperture theorem holds.

**Theorem.** There is a fixed real compactly supported smooth aperture \(0\le\chi\le1\), equal to one on a fixed neighborhood of \(p\), supported within the preceding neighborhood, for which the following holds. Define the actual unmarked, corrected periodic weight and rooted chronology
\[
 \beta_{m,x}(N)=\frac{a_{m,x}(N)\exp(B_{m,x}/N)}
                       {\sqrt{|\det(I-DF^m(x))|}},\quad
 \mathcal S_{N,m,r}(\chi)=\sum_{F^m x=x}\beta_{m,x}(N)
                                      \prod_{j=0}^{r-1}\chi(F^j x).
\]
For every fixed \(A_*>0\), there exists \(C_{A_*}\) such that uniformly at integer clocks
\[
  5N/4\le m\le7N/4,\qquad C_{A_*}\log N\le r\le m-1,
       \qquad \mathcal S_{N,m,r}(\chi)=O(N^{-A_*}).         \tag{1}
\]
The same conclusion holds for any fixed sufficiently local aperture satisfying the Gevrey Fourier condition (2) below and the hypotheses of the actual quantum aperture theorem. It uses no shifted base orbit, no change of the TRACE-765 periodic feedback, no averaging of the pinned quantum operator and no branch-dependent mark correction. The result is a genuinely signed, globally summed Heisenberg-time periodic estimate for the explicit TRACE-765 corrected orbit representation; no pointwise equality to the separate implicit W6 graph scalar is asserted. It is not a sharp indicator or a complete signed complement theorem.

## 1. Fixed smooth aperture and an extremely accurate finite Fourier realization

Choose the aperture to satisfy
\[
                  |\widehat\chi(d)|\le C e^{-c|d|^{9/10}}.
                                                                   \tag{2}
\]
For completeness this is possible with a fixed plateau inside a sufficiently small Euclidean coordinate rectangle in the lifted native neighborhood. The elementary function \(f(t)=e^{-t^{-9}}\) for \(t>0\), zero otherwise, has derivative bounds \(C^{k+1}(k!)^{10/9}\) on a bounded interval: on a complex circle of radius \(c_0t\), choose \(c_0\) so that \(\operatorname{Re}(z^{-9})\ge c_1t^{-9}\), use Cauchy, and maximize \(t^{-k}e^{-c_1t^{-9}}\). This maximum is at most \(C^k k^{k/9}\), which is at most \(C_2^k(k!)^{1/9}\). These estimates also show smooth flat extension at zero. Products \(f(t)f(1-t)\) and rescalings give fixed nonnegative supported Gevrey kernels; convolution of a normalized such kernel with an interval indicator gives a plateau equal to one and values between zero and one. Leibniz and the convolution derivative bound retain the stated Gevrey order. Take the product in the two original physical coordinates and periodize the small supported patch. Integrate by parts in the larger coordinate frequency and optimize the integer derivative order \(k\) proportional to \(|d|^{9/10}\) to obtain (2).

Set \(h=1/N,\epsilon=\sqrt h\), and truncate only for the intermediate operator realization:
\[
      \chi_N(x)=\sum_{|d|_\infty\le N^2}\widehat\chi(d)e(d\cdot x),
      \quad B_N=\sum_{|d|_\infty\le N^2}\widehat\chi(d)W_d .
                                                                 \tag{3}
\]
The ordinary-half integer Weyl representatives are the exact ones of TRACE-765, even for these labels extending past the modular box; their finite matrices are unitary. By (2), \(\|\chi_N-\chi\|_\infty\le C e^{-c'N^{9/5}}\). Also the actual coherent aperture \(A_N=\mathcal A_N(\chi)\) satisfies
\[
                \|B_N-A_N\|=O(h),\qquad \|B_N\|\le1+Ch.         \tag{4}
\]
Indeed the fixed-symbol coherent comparison in the chronological aperture theorem uses the exact low integer-label scalar and the unitary high-label tail, and holds for this fixed smooth \(\chi\). The additional truncation tail is exponentially small. No low-label multiplier formula is asserted for an aliased label.

## 2. Uncorrected base-identity mark on the original exact lift

Let \(\mathcal M_N\) be multiplication by the trigonometric polynomial \(\chi_N(x)\) on the original prequantum sections, acting as **identity** on the full TRACE-765 contracting fibre. Define \(T_N=\mathcal M_N E_N\). In contrast to central Weyl insertions (TRACE-766), this is exactly a base-value mark, not a translating cut. By the exact split of TRACE-765 §B, its label component is \(W_d\otimes e^{\epsilon S_d}\), acting trivially on the vertical variables. No feedback or normalization specific to a mark is introduced.

Use the unchanged real packet Hilbert spaces \(H_\delta\) and positive-radius gaps of TRACE-765. For the real transverse displacement \(e^{u S_d}\), packet covariance gives exactly a phase-space translation of the packet transform by a fixed linear vector of size at most \(C|u||d|\), up to a unit-modulus factor. Each function \(\langle q\rangle,\langle p\rangle\) is 1-Lipschitz, so the ratio of the exponential weights is bounded by \(\exp(C|u||d|)\). This proves the **same-space** operator estimate, not merely a small-displacement assertion,
\[
                 \|e^{u S_d}\|_{H_\delta\to H_\delta}
                           \le e^{C|u||d|}.                   \tag{5}
\]
The vertical factor is unchanged. For every fixed positive gap, \(\|S_d^k\|_{H_{\delta_2}\to H_{\delta_1}}\le C_k|d|^k\) for \(k=1,2\), using the polynomial-Gaussian matrix elements of TRACE-765 §D, or its Taylor estimate with the label factors restored. The real integral Taylor remainder, combined with (5), gives
\[
 \|e^{\epsilon S_d}-I-\epsilon S_d\|_{H_{\delta_2}\to H_{\delta_1}}
                       \le C h |d|^2 e^{C\epsilon |d|}.       \tag{6}
\]
No complex-time full displacement is used. Because for all labels in (3)
\[
 \epsilon |d|^{1/10}\le C N^{-1/2} (N^2)^{1/10}=O(N^{-3/10}),
\]
the factor \(e^{C\epsilon|d|}\) is absorbed by half the Gevrey exponent (2) for sufficiently large \(N\), uniformly even at frequencies far beyond the finite guiding label box. Therefore every fixed Fourier moment with this extra exponential factor is summable uniformly. Equations (5),(6) give uniform boundedness of the actual \(\mathcal M_N\) on each fixed packet radius and the fixed-gap expansion
\[
 \mathcal M_N=M_0+\epsilon M_1+O(h),\quad
 M_0=B_N\otimes I,\quad M_1=\sum_{|d|_\infty\le N^2}
                        \widehat\chi(d) W_d\otimes S_d.       \tag{7}
\]
Here \(M_1\) is only used across a fixed positive gap. The real packet space is the true one, not a holomorphic oscillator space.

Write \(\mathcal E(\zeta)=E_0+\zeta E_1\) for the first two coefficient operators of TRACE-765; \(E_N=\mathcal E(\epsilon)+O(h)\), with its higher-order comparison to the physical band still available unchanged. Define the bounded polynomial
\[
             \mathcal T(\zeta)=M_0E_0+\zeta(M_1E_0+M_0E_1).
\]
The positive radius gain of the bare step before the small kick leaves a fixed positive gap also after one first-order coefficient. This is exactly the radius-gap Taylor construction in TRACE-765 §D; here it is needed only for a fixed number of factors at one step. Thus composing (7) across a spare gap yields
\[
                       \|T_N-\mathcal T(\epsilon)\|=O(h)       \tag{8}
\]
on \(H_0\). All polynomial coefficients are uniformly bounded. Actual \(T_N\) is nuclear because \(E_N\) is nuclear and (5),(2) bound the actual mark uniformly; no standalone assertion of compactness for multiplication is used.

## 3. Uniform outer compression for logarithmically many dates: only parity is needed

Use the equivalent Hilbert norm on the guiding/transverse space constructed from the bare vacuum projection \(P_0=JC\) and normalized bare transverse/vertical operator \(D\):
\[
 |v|_*^2=\|P_0v\|^2+\sum_{j\ge0}(.3)^{-2j}
                                  \|D^j(I-P_0)v\|^2.         \tag{9}
\]
The exact TRACE-765 bound \(\|D^j-P_0\|\le10^{12}\lambda_{\rm bare}^{-j}\) with \(\lambda_{\rm bare}^{-1}<.172\) shows equivalence with fixed constants, conservatively \(10^{15}\). The vacuum and its complement are orthogonal; \(D\) has norm at most one and complement norm at most .3 here. Every guiding matrix tensored with identity has exactly its ordinary operator bound in this tensor norm. TRACE-765's actual and coefficient-zero kick perturbations from \(U_N\otimes D\) are below \(10^{44}\tau\) in the original norm, still far below \(10^{-15}\) after equivalence. By (4), the constant term \(M_0E_0\) is correspondingly close to \(B_N U_N\otimes D\). Also actual \(T_N\) differs from this constant term by \(O(\epsilon)\) from (7),(8).

Fix \(\gamma=.001\). By uniform coefficient bounds, choose a fixed complex disk \(|\zeta|\le\zeta_0\) on which both polynomials and the actual operators for sufficiently large \(N\) have adapted norm at most \(1+\gamma\). This uses the ordinary near-contraction (4), not the Fourier Wiener norm of the mark. On this disk the annular Riesz projectors \(\Pi(\zeta)\) of \(\mathcal E(\zeta)\) have uniformly bounded norms and can be taken within \(10^{-3}\) of \(P_0\): the bare band is unitary and the complement has norm .3, so use direct contour Neumann estimates on \(|w|=1/2,2\) and shrink the disk. The actual projector \(\Pi\) of original \(E_N\) obeys the same closeness and differs from \(\Pi(\epsilon)\) by \(O(h)\). Put \(Q_N=I-\Pi\). Expanding the actual compressed mark around the bare complement gives
\[
                        |Q_N T_N Q_N|_*\le .4 .             \tag{10}
\]
Indeed the bare complement norm is at most \(.3\|B_N\|\), and the difference is bounded by the small projection errors and the one-step norm perturbation, with the uniformly bounded projector/operator norms. This is an actual operator contraction, not a conjectured resonance gap.

The coefficient-zero ordered vacuum identity for arbitrary central matrices is exactly TRACE-766 §1: thus the degree-zero coefficient of
\[
                 C\Pi(\zeta)\mathcal T(\zeta)^s\Pi(\zeta)J
\]
is \((B_N U_N)^s\), by the resolvent-power series and the two annular contours, for each fixed integer \(s\). The coefficient of degree one vanishes for a simpler reason than the corrected mark construction: let \(\mathscr P\) be transverse parity \(z\mapsto-z\). It preserves the packet norms, fixes the vacuum, and conjugates \(S_d\) to \(-S_d\), while every vertical map is unaffected. In TRACE-765's generator each coefficient of degree \(j\) has transverse parity \((-1)^j\): the displacement has degree \(j\), the residual quadratic term degree \(j+2\), and the feedback carries an even power. Bare dilation commutes with parity. Therefore \(\mathscr P E_0\mathscr P=E_0\) and \(\mathscr P E_1\mathscr P=-E_1\); the same is true of the constant and linear terms of \(\mathcal T\) by (7). It follows by contour calculus that \(\mathscr P\Pi(\zeta)\mathscr P=\Pi(-\zeta)\), so the displayed vacuum word is even in \(\zeta\). No marked second-order scalar is needed. The fixed-degree contour identity is not extrapolated directly to growing times.

Instead use the uniform product bound \(C(1+\gamma)^s\) on the fixed complex disk; Cauchy bounds the degree-two and higher remainder at \(\zeta=\epsilon\) by \(Ch(1+\gamma)^s\). Telescope the actual one-step errors (8) and the projectors, obtaining a further \(C(1+s)h(1+\gamma)^s\). The unchanged outer-band identification \(\Phi=C|_{\operatorname{ran}\Pi}\) of TRACE-765 uses \(C\Pi J=I+O(h^2)\); its two directions are uniformly bounded. Consequently
\[
 \|\Phi\Pi T_N^s\Pi\Phi^{-1}-(B_NU_N)^s\|
                            \le C(1+s)h(1+\gamma)^s.       \tag{11}
\]
In particular the error in this **operator-norm** comparison is \(o(N^{-1/2})\) throughout any fixed additive perturbation of \(s\le 6\log_\lambda N\). For this conclusion a first-degree parity cancellation suffices. It would be insufficient to telescope a separate per-root semiclassical amplitude correction.

## 4. Actual logarithmic block contraction and arbitrary powers

Let \(t_N=\lceil2\log_\lambda N\rceil\). By (4) and the actual long chronological aperture bound, uniformly at \(t_N\le s\le3t_N+2\),
\[
 \|(B_NU_N)^s\|\le\|(A_NU_N)^s\|+C s h(1+Ch)^s
                                          =O(N^{-1/2}).       \tag{12}
\]
The first term uses the true chronology norm at the double logarithmic duration, and contraction thereafter; unitary endpoints do not alter the norm. From (11),(12), the actual band compression \(\Pi T_N^s\Pi\) has adapted norm \(O(N^{-1/2})\) in this window. This alone does not bound the full marked transfer.

Write \(T=T_N, Q=Q_N\). The exact first/last crossing formulas are
\[
 \begin{split}
 QT^s\Pi&=\sum_{j=0}^{s-1}(QTQ)^j QT\Pi\,\Pi T^{s-j-1}\Pi,\\
 \Pi T^sQ&=\sum_{j=0}^{s-1}\Pi T^{s-j-1}\Pi\,\Pi TQ(QTQ)^j,\\
 QT^sQ&=(QTQ)^s+\sum_{i,j\ge0,\ i+j\le s-2}(QTQ)^i QT\Pi
                      \Pi T^{s-i-j-2}\Pi\,\Pi TQ(QTQ)^j.
 \end{split}                                                     \tag{13}
\]
The zero power in a complementary block means its identity on that sector. These are valid noncommutative operator identities, partitioning sector words by first and last outer visit. The convolution identities yield a useful sharper bound than simply counting crossing terms. For all \(0\le k\le3t_N+2\), use the actual long chronology theorem (and contraction at shorter durations), (4),(11), to obtain
\[
 \|\Pi T_N^k\Pi\|_*\le C\left[\min\{1,\sqrt N\lambda^{-k/2}\}
              +(1+k)h(1+\gamma)^k\right].                  \tag{14}
\]
To verify the first term for the longer window, the actual long theorem gives \(\sqrt N\lambda^{-(k-1)/2}+(1+k)^Bq_*^{k-1}+(1+k)/N^2\), where \(q_*=1/\sqrt{5.5}\). On this window \((q_*\sqrt\lambda)^k\le C N^{6\log(\sqrt{6/5.5})/\log5}\le C N^{.17}\), so the second term is bounded by the first for large \(N\); the last term is absorbed by the second term in (14). At short durations contraction gives 1; the coherent/Weyl comparison telescopes with error \(O(kh(1+Ch)^k)\), included in the second term. Fixed integer offsets and the conditioned identification cost only fixed constants.

Since \(q=.4<\lambda^{-1/2}\) uniformly for \(\lambda\in(5,6)\), exponential convolution of the first term in (14) against one or two sequences \(q^j\) preserves the majorant \(C\sqrt N\lambda^{-s/2}\): factor out this majorant and sum the convergent geometric series in \(q\sqrt\lambda<1\). Convolution of its bounded majorant 1 also stays bounded. The second term is increasing with argument and is convolved against summable \(q^j\), so retains its form. The direct complementary term \(q^s\) is bounded by both first majorants. Applying (13) yields, uniformly on the same window,
\[
 \|T_N^s\|_*\le C\left[\min\{1,\sqrt N\lambda^{-s/2}\}
                   +(1+s)h(1+\gamma)^s\right].            \tag{15}
\]
This is an actual full lifted-power estimate. In particular \(\|T_N^{t_N}\|_*\le C N^{-1/2}\) and \(\sup_{0\le s<t_N}\|T_N^s\|_*\le C\). Multiplying complete blocks and one residual proves
\[
             \|T_N^r\|_*\le C\,(C N^{-1/2})^{\lfloor r/t_N\rfloor}.
                                                                  \tag{16}
\]
For every prescribed inverse polynomial precision one needs only a fixed number of complete logarithmic blocks. Original \(E_N\) has uniformly bounded powers up to \(2N\) because its unmarked outer band is similar with uniformly bounded identification to \(U_N+O(N^{-2})\), and its inner fixed contour decays (TRACE-765). Using \(\|E_N\|_1=O(N)\) and one unmarked step gives, in particular,
\[
 \left|\operatorname{Tr}(T_N^rE_N^{m-r})\right|
       \le C N\,(C N^{-1/2})^{\lfloor r/t_N\rfloor},      \tag{17}
\]
for the indicated Heisenberg clocks and \(r\le m-1\). Thus the signed amplitude is \(O(N^{-1})\) already at all durations \(r\ge4t_N\) (about eight times the logarithmic scale), and arbitrary inverse powers follow by increasing that fixed multiple. No spectral normality assumption on the auxiliary transfer was made.

## 5. Exact flat trace, unchanged corrected orbit weight, and removal of the Fourier truncation

The actual word \(T_N^r E_N^{m-r}\) is the original corrected transfer on the unchanged base graph with multiplication by the scalar product of \(\chi_N\) at the marked dates. Its vertical dynamics and feedback are identically original. At fixed \(N,m,r\), the horizontal Mehler heat regularization of TRACE-765 §G applies without modification: multiplication by the finite trigonometric polynomial is smooth and bounded in the real-section realization, and by (5),(2) bounded in the packet realization. Its identity on the vertical factor preserves all the common-core and analytic moment summability properties; the whole word includes nuclear unmarked steps. Thus the exact graph trace is
\[
 \sum_{F^m x=x} \frac{a_{m,x}(N)\sqrt{\Lambda_x}
            e^{B_{m,x}/N}}{|\det(I-DF^m(x))|\det(I-D\mathcal R_x^{(m)})}
                           \prod_{j=0}^{r-1}\chi_N(F^j x).       \tag{18}
\]
Depending on where a cyclic word starts, its dates may initially be a cyclic shift of those displayed; the bijection \(x\mapsto F^k x\) among fixed points, together with the cyclic action, expanding multiplier, feedback and determinant invariance, gives exactly (18). There are no translations of \(F\), no marked scalar phases, no added mark-dependent fibre variables. All real-root multiplicities are the usual ones. The old feedback is purely imaginary on the real periodic fibre (TRACE-765 §J), so its exponential has modulus one. The exact fixed point count is less than \(\lambda_{\rm bare}^m\), the expanding multiplier at least \(5^m\), the vertical determinant correction \(1+O(.2^m)\), and \(\|\chi_N\|_\infty\le1+O(e^{-cN^{9/5}})\). Dropping the extra vertical/geometric factor costs only \(O(.54^m)\) in absolute sum, exactly the TRACE-765 computation multiplied by \((1+O(e^{-cN^{9/5}}))^r\le2\). The resulting weight is precisely \(\beta_{m,x}(N)\).

Finally, no unsupported uniform approximation over exponentially many roots is needed for removal of the Fourier cutoff: (2),(3) give a **superexponentially** small uniform error, and
\[
 \left|\prod_{j=0}^{r-1}\chi_N(F^j x)-\prod_{j=0}^{r-1}\chi(F^j x)\right|
               \le C r e^{-cN^{9/5}}(1+Ce^{-cN^{9/5}})^r.
\]
Multiplying by the absolute corrected orbit-weight sum, bounded by \(C(\lambda_{\rm bare}/\sqrt5)^m\), is still superexponentially small since \(m,r=O(N)\). This proves (1) with the fixed, compactly supported \(\chi\) itself, not a dimension-dependent smoothed symbol. The Fourier cutoff \(N^2\) is solely a proof device; low-frequency truncation would not permit this argument.

## 6. Consequence at the canonical scale and precise limit

For the actual corrected rooted scalar trace \(P_N(m)=\sum_{F^m x=x}\beta_{m,x}(N)\), TRACE-765 and the canonical variance cap give \(N^{-2}\sum_m w(m/N)|P_N(m)|^2=O(N/\log N)\). If one deletes this exact **smooth rooted chronology** with multiplicity factor \(b_{N,m}\) bounded by a fixed power of \(N\), (1) implies that the weighted trace energy changes by \(o(1)\) for a sufficiently large fixed logarithmic run-duration constant: use the triangle/Cauchy--Schwarz inequality with \(N^{-2}\sum_m w|b\mathcal S|^2=O(N^{2\deg b-2A_*-1})\). This allows polynomial root-normalization factors as an algebraic matter; it does not assert that a sharp unique primitive run has that normalization.

In particular the explicit bound \(O(N^{-1})\) at \(r\ge4t_N\) already permits a factor \(O(N)\) in the root-scaled amplitude with \(o(1)\) canonical weighted energy change: the marked energy is \(O(N^{-1})\), and its cross term with the native cap is \(O((\log N)^{-1/2})\).

For a fixed number of disjoint chronological blocks of the same aperture, the exact graph trace argument extends verbatim when there is at least one unmarked date. One block of duration at least the stated \(C_{A_*}\log N\) suffices for arbitrary-power suppression: (16) gives uniform boundedness of every other marked block power, unmarked powers at these clocks are uniformly bounded, and one unmarked nuclear step gives the same factor \(O(N)\). The finite product of fixed bounded factors changes no inverse-power exponent. The graph trace has the product of \(\chi\) over the union of the specified dates, with the same rooted multiplier; the Gevrey tail argument uses only that their total number is at most \(m\).

An immediate exact smooth-start consequence is that multiplying the anchored product by \(1-\chi(F^{-1}x)\) changes its sum to \(\mathcal S_{N,m,r}-\mathcal S_{N,m,r+1}\), using cyclic relabeling; marking both preceding and following dates outside in this smooth sense gives the second difference \(\mathcal S_{N,m,r}-2\mathcal S_{N,m,r+1}+\mathcal S_{N,m,r+2}\), whenever the durations remain within the stated range. These are also arbitrarily small signed sums. A true run indicator \(1_U\), a run-start indicator recording the preceding date outside \(U\), and the union of all primitive runs are not the fixed Gevrey smooth mark treated here. No uniform superexponential approximation of a discontinuous box indicator by this construction is available, nor is there a signed continuity estimate that would justify such a substitution at Heisenberg time. The trace is an anchored smooth root observable; it does not yet evaluate the entire signed run sector or the unrestricted cross-source orbit interactions. In particular (1) is compatible with every currently open value of the original canonical signed complement; it does not prove \(V_N\to8/3\), refute it, or prove full Sine2.
