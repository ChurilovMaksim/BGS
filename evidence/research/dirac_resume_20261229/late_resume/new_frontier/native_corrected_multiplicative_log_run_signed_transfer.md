# Actual corrected multiplicative chronological marks: polynomially small signed Heisenberg graph traces

**Theorem.** This uses the native corrected lift of TRACE-765, the central-label polarization of TRACE-766, and the actual local quantum aperture trace-norm theorem. It does not identify a sharp run indicator in the original W6 coefficients.

Let the native fixed point \(p\) and fixed smooth nonnegative local aperture \(\chi\le1\), equal to 1 near \(p\), be those of the chronological aperture theorem. Let \(A_N\) be its exact coherent aperture, \(U_N\) the unchanged physical propagator. Write \(h=N^{-1}\), \(\lambda=\lambda_p\), \(D\) for the normalized transverse bare dilation together with the bare contraction of the TRACE-765 fibre. Choose \(\delta=1/100\), \(K=\lfloor N^\delta\rfloor\), and \(R=L N^\delta\), where \(L\) is a sufficiently large fixed constant. Set \(\eta=\sqrt h R\). The fibre coordinates \(P_{j,a,k}\) of TRACE-765 are now expressed as \(P_{j,a,k}=R^j\widetilde P_{j,a,k}\), \(j=1,2\). This is a linear change of coordinates, not a change of unmarked dynamics or its cyclic scalar correction. Let \(E_N\) be the actual corrected lift realized on these scaled fibre spaces.

Write \(A_{N,K}=\sum_{|d|_\infty\le K} c_{N,d}W_d\), where \(c_{N,d}\) are the exact coherent-aperture Fourier coefficients (the smooth \(\chi\) coefficients times its coherent scalar multiplier). The ordinary-half Weyl convention is the same as TRACE-765. Fixed smoothness gives, for every fixed \(B\),
\[
 \|A_{N,K}-A_N\|=O_B(N^{-B}),\qquad
 \sum_d |c_{N,d}|(1+|d|)^j\le C_j.                    \tag{1}
\]
All Fourier sums in the actual auxiliary mark below are truncated, rather than relying on unsupported analytic continuation of a compactly supported smooth aperture.

## 1. A corrected multiplicative Fourier mark without horizontal translation

Use the TRACE-765 formal marginal \(W_j\), \(W_0=R_y\delta_y\), \(R_y(z)=e^{-iyz^2/2}\), with the coefficient normalization \(P_{2,0,0}=0\). For a real integer Fourier label \(d\), form
\[
 \widehat W_j=\sum_{a=0}^j \frac{S_d^a}{a!}W_{j-a},\quad j=1,2,
 \qquad c_d(y,P)=[z^0\delta_y] R_y^{-1}\widehat W_2.       \tag{2}
\]
Define the finite vertical map \(M_d^{\rm vert}\) by keeping \(y\) unchanged, assigning the order-one coefficients from \(\widehat W_1\), and assigning the order-two coefficients from \(\widehat W_2-c_dW_0\). It is well-defined: the transverse displacement generator only acts on \(z\), raises polynomial degree by at most one, preserves the prescribed degree/order ranges, and changes parity. It leaves the order-one vacuum zero. The actual mark is multiplication by \(e(d\cdot x)\) on sections, pushforward of the vertical density by \(M_d^{\rm vert}\), and multiplication of its scalar by \(\exp(-hc_d)\) evaluated on the input fibre. In particular its **base action is identity**, in contrast to the central raw Weyl mark (TRACE-766) which translates the base by \(-hJd\).

The exact horizontal split of this mark is \(W_d\otimes\exp(\sqrt h S_d)\). Its low-order vacuum coefficients after applying the corrected vertical update are precisely the new \(W_j\): at order two the scalar subtracts \(c_dW_0\). To see the marginal assertion even in the presence of vertical derivative distributions, integrate over all the added \(P\) coordinates first. The update preserves \(y\), so this integration commutes with the pushforward; the order-two scalar factor multiplies only the leading density supported at the current fibre. The order-three marginal has odd transverse parity, even though its coefficient is not tracked, since the mark has even-in-\(\sqrt h\) scalar correction and the transverse displacement reverses the order-one parity. Thus the marked vacuum is exactly 1 through degree three on a scalar chronological path with fixed labels. The recursive kick proof of TRACE-765 applies between these marks; the new \(P\) entries are exactly its required initial marginal coefficients. The scalar term may be complex and is not discarded.

Let \(\mathcal M_{N,d}\) denote this combined actual mark and \(T_N=\sum_{|d|_\infty\le K}c_{N,d}\mathcal M_{N,d}E_N\). This is a sum of true base-identity marked transfers followed in composition by the same native one step. The label dependence of its added fibre dynamics is essential.

## 2. Uniform scaled spaces and one-step operator control

Here are the quantitative details which permit a growing number of marks. On the fixed radius-2 polydisc in \(y,\widetilde P\), each scaled vertical formula (2) differs from identity by a polynomial bounded, with its first derivatives, by
\[
 C(|d|/R+|d|^2/R^2),\qquad |c_d|\le C R^2.             \tag{3}
\]
Indeed a contribution from \(W_{j-a}\) has exactly at most degree \(a\) in the label, and after rescaling its coefficient is multiplied by \(R^{-a}\). Multiplication by \(S_d\) on the gauge \(R_y\) has coefficients linear in label and bounded polynomial in \(y,z,\partial_z\). The new order-two constant has terms from \(W_0,W_1\) only, since the previous constant was zero. Derivative estimates follow from the same finite polynomials. Choose \(L\) so large that these shifts and derivatives for all truncated labels are less than \(10^{-3}\) on the radius-1.5 polydisc; the numerical choice is independent of \(N\). The bare normalized vertical step still contracts by at least \(\lambda_{\rm bare}^{-1}<.172\). After the actual kick its map is inside radius .2 and derivative norm at most .2, exactly as in TRACE-765. The corrected mark then produces a vertical map inside radius .201 with derivative norm at most .201; we use .22 throughout. No Fourier-branch fixed point is lost.

For clarity, the scaled kick bounds from TRACE-765 are uniform in \(R\): its order-\(j\) field is linear in \(P_j\) and lower-order entries, since the displayed recurrence is linear in the marginal coefficients and the velocity \(v(y)\) is independent of them. Scaling only introduces powers \(R^{-a}\le1\) on lower-order-to-higher-order terms. Bare contraction multipliers are unchanged. The feedback polynomial \(b/R^2\) is bounded by the same uniform weighted coefficient ceiling, since its terms have order at most two and are linear in the coefficient entries. In the actual generator replace \(\sqrt h\) by \(\eta/R\), and \(h b\) by \(\eta^2 (b/R^2)\). All the centered real displacement, Gaussian Schur, and vertical weighted-shift estimates of TRACE-765 §D therefore retain the displayed ceilings (or fixed factors from the same coordinate basis); the kick is still bounded by \(10^{44}\tau\) in its one-step comparison to the bare normalized transfer. The whole one-step kick Taylor expansion to order three in \(\eta\), retaining the actual physical guiding matrices, has uniform coefficient bounds and uniform \(O(\eta^4)\) remainders across any of the fixed positive radius gaps used there. The real-domain proof uses the actual analytic lift with the scaled coordinates and is unchanged: the small scaled field maps a polydisc strictly inside the next polydisc; the horizontal shift covariance is unchanged. For the zero model and the finite-order hierarchy the same diagonal dilation and bounded polynomial degree shift proof applies.

For the mark, displacement size is bounded by \(C|\eta||d|/R\). The real packet translation kernel and its finite Taylor remainder are bounded across each fixed positive radius gap by the polynomial-Gaussian kernel in TRACE-765, uniformly for these labels (replace each label factor by \(|d|/R\)). The fibre pushforward is analytic by (3). On the dual analytic Hardy coefficient spaces, composition by a map within \(\epsilon\) of identity differs from identity by \(O(\epsilon)\) across a fixed positive radius gap: by Cauchy, the test gradient on the smaller disc is at most a gap-dependent constant times its Hardy norm on a larger disc; integrate on the segment joining the two images, then sum the coefficient bound on a still smaller disc. This also supplies its uniform operator bound. The scalar multiplier \(e^{-\eta^2 c_d/R^2}\) and its Taylor remainder have uniform bounds across the same gaps. In particular, if a mark follows a bare-smoothed or kicked-smoothed vector, its degree-zero operator differs from \(W_d\otimes I\) on the output space by at most \(C(|d|/R+|d|^2/R^2)\) times the incoming smoothing norm. This proof uses neither a standalone boundedness assertion for an arbitrary analytic composition on a fixed Hardy radius nor exponentiation of full real displacement on holomorphic oscillator space.

Write \(\mathcal E(\zeta)\), \(\mathcal T(\zeta)\) for the operator coefficient polynomials to degree three, respectively of one unmarked step and one marked step (truncate the product by total degree). They are actual bounded polynomials on the same packet space \(H_0\), and
\[
 \|E_N-\mathcal E(\eta)\|+\|T_N-\mathcal T(\eta)\|
 \le C\eta^4.                                             \tag{4}
\]
The proof allocates a fixed number of positive gaps to the fixed-degree coefficient products and integral remainders. There is ample gain from the bare before both real small kick and mark: e.g. start with the TRACE-765 gain from radius -.02 to .02, use .001 for the true kick and reserve a fixed .005 for a mark and its polynomial test estimates. For (4) no number of gaps grows with duration. The same allocation retains a positive gain on the actual \(E_N,T_N\), giving trace norm \(O(N)\) by two Hardy/packet inclusions. From (1),(3) the summed degree-zero mark error after smoothing is \(O(R^{-1})\), not \(\sum |c_{N,d}|\) times a fixed error.

## 3. Adapted norm and uniform logarithmic compression

Let \(P_0=JC\) be the bare vacuum projection on the transverse and vertical factors. The exact bare power bound of TRACE-765 is \(\|D^n-P_0\|\le10^{12}\lambda_{\rm bare}^{-n}\). Give this tensor product the equivalent Hilbert norm
\[
 |v|_*^2=\|P_0v\|^2+\sum_{j\ge0} (.3)^{-2j}
                     \|D^j(I-P_0)v\|^2.                 \tag{5}
\]
Equivalence constants are absolute (conservatively \(10^{15}\)); the upper bound follows from \(\lambda_{\rm bare}^{-1}<.172<.3\), the lower from the \(j=0\) term, and all central guiding matrices have exactly their ordinary operator bound after tensoring. The vacuum is orthogonal to its complement in this norm, and \(D\) has norm at most 1, with complement norm at most .3. Consequently, in (5), the actual and degree-zero \(E_N\) differ from \(U_N\otimes D\) by a uniformly tiny perturbation (\(10^{44}\tau\) times the fixed norm equivalence, still <\(10^{-15}\)). The degree-zero \(T_N\) differs from \(A_{N,K}U_N\otimes D\) by that same tiny kick perturbation times \(\|A_{N,K}\|\), plus \(O(R^{-1})\). This uses the summed Fourier degree-zero estimate above rather than bounding the norm by the Fourier Wiener norm to the power of duration.

Fix \(\gamma=10^{-3}\). By (1),(4), the uniform polynomial coefficient bounds, and the tiny perturbations just noted, there exists a fixed \(\zeta_0>0\) such that, for all sufficiently large \(N\) and \(|\zeta|\le\zeta_0\),
\[
 |\mathcal E(\zeta)|_*\le1+\gamma,\qquad
 |\mathcal T(\zeta)|_*\le1+\gamma,                         \tag{6}
\]
and the same bounds hold for the real actual \(E_N,T_N\). Shrinking the fixed radius if necessary, the exact annular projectors \(\Pi(\zeta)\) of \(\mathcal E(\zeta)\), and the actual projector \(\Pi\) of \(E_N\), satisfy uniform resolvent and projector bounds and are close to \(P_0\) (say within \(10^{-3}\)). Indeed in (5) the bare unitary band and .3 complement give the fixed contour resolvent directly by Neumann; the uniform perturbation on both contours is small. Actual projector error relative to \(\Pi(\eta)\) is \(O(\eta^4)\). With \(Q=I-\Pi\), it follows directly by expanding around \(P_0\) and its orthogonal complement that
\[
                       |QT_NQ|_*\le .4 .                 \tag{7}
\]
For example the difference from \((I-P_0)(A_{N,K}U_N\otimes D)(I-P_0)\) is bounded by the one-step norm perturbation plus twice the projection error times the uniformly bounded operator and projector norms. This is a genuine bound on the actual compressed inner operation, not a spectral-radius assumption.

By the scalar path vacuum identity of §1, the coefficient through degree three of every fixed vacuum word of unmarked and corrected Fourier marked steps is exactly its physical central word at zero degree and is zero at degrees 1,2,3. This follows by the noncommuting central label polarization of TRACE-765/766: expand the finitely many labels of each marked step and the kick scalar controls. For each fixed label/control string, central guiding product is identical for every allocation of transverse degree; the normalized vertical recurrence gives the cancellation. The scaled parameters give the same coefficient identity, since replacing \(\sqrt h\) by \(\zeta/R\) only multiplies an entire degree by \(R^{-j}\). Extend the coefficient identity from exterior resolvent power series to the two annular contours just as in TRACE-766 (one variable at a time). This proves, for each fixed integer \(s\), the identity through degree three for
\[
                  C\Pi(\zeta)\mathcal T(\zeta)^s\Pi(\zeta)J
\]
with zero-degree \((A_{N,K}U_N)^s\). The statement is coefficientwise finite, not a uniform assertion about fixed-time Dyson expansions. To obtain growing-time control, instead use (6) on the fixed complex disc and Cauchy: the degree-four and higher remainder at \(\eta\) is at most \(C\eta^4(1+\gamma)^s\). The real one-step error (4) then telescopes to at most \(Cs\eta^4(1+\gamma)^s\); projectors cost the same. Likewise \(C\Pi J=I+O(\eta^4)\) and \(CE_N\Pi J=U_N+O(\eta^4)\). With the uniformly conditioned identification \(\Phi=C|_{\operatorname{ran}\Pi}\), we obtain
\[
 \left\|\Phi\Pi T_N^s\Pi\Phi^{-1}-(A_{N,K}U_N)^s\right\|
       \le C(1+s)\eta^4(1+\gamma)^s.                     \tag{8}
\]
The power \(\eta^4=L^4N^{-2+4\delta}\) is enough; no arbitrary-order corrected lift is invoked. Also \(\|E_N^m\|\le C\) uniformly for \(0\le m\le2N\), by its outer identification error \(O(\eta^4)\), the unitary physical band and its inner fixed contour. These bounds are in equivalent norms uniformly in \(N\).

## 4. Actual suppression and full lifted power decay

Put \(t_N=\lceil2\log_\lambda N\rceil+b\), where a fixed integer offset is harmless. By the actual long chronology theorem, \(\|(A_NU_N)^s\|\le C N^{-1/2}\) for \(t_N\le s\le3t_N\) (unitary endpoints do not alter the cyclic chronology product norm; later factors contract). By (1), the same follows for \(A_{N,K}\) on this window by direct telescoping. The error in (8) on \(0\le s\le3t_N\) is \(o(N^{-1/2})\), since \(4\delta=.04\), \(\gamma=.001\), and \(\lambda>5\). Hence in the full scaled space
\[
             \|\Pi T_N^s\Pi\|_*\le C N^{-1/2},
                         \qquad t_N\le s\le3t_N.          \tag{9}
\]
To control the entire operator, one must not simply replace its complementary blocks by outer ones. Use the exact first/last crossing formulas, e.g.
\[
 QT^s\Pi=\sum_{j=0}^{s-1}(QTQ)^j QT\Pi\,\Pi T^{s-j-1}\Pi,
\]
\[
 \Pi T^sQ=\sum_{j=0}^{s-1}\Pi T^{s-j-1}\Pi\,\Pi TQ(QTQ)^j,
\]
and
\[
 QT^sQ=(QTQ)^s+\sum_{i,j\ge0,\ i+j\le s-2}(QTQ)^i QT\Pi
                  \,\Pi T^{s-i-j-2}\Pi\,\Pi TQ(QTQ)^j.
\]
They partition a word by its first and last visit to the outer sector, or follow by the block recurrence. At \(s=3t_N+2\), use (8),(9) also with these fixed +2 endpoints. Each term either has an outer interval of length at least \(t_N\), or one of its complementary intervals of length at least \(t_N\). In the latter case (7) costs \(.4^{t_N}\), while the remaining block norms are at most \(C(1+\gamma)^{3t_N+2}\); in the former case use (9), with other blocks contractive by (7). Thus the number \(O(t_N^2)\) of terms gives
\[
                   \|T_N^{3t_N+2}\|_*\le C N^{-1/3}.      \tag{10}
\]
Indeed \(.4^{t_N}\le C N^{-2\log(2.5)/\log\lambda}\), with \(\lambda<6\), and the loss from (6) is less than \(N^{.004}\). Now any prescribed \(A_*>0\) follows by a fixed number of complete blocks (10); a residual shorter block costs at most \((1+\gamma)^{3t_N+2}\), and this is absorbed by one extra full block. In particular for every \(A_*>0\) there is \(C_{A_*}\) such that
\[
   |\operatorname{Tr}(T_N^r E_N^{m-r})|=O(N^{-A_*}),
   \quad C_{A_*}\log N\le r\le m-1,
   \quad 5N/4\le m\le7N/4.                               \tag{11}
\]
Use one nuclear unmarked factor \(\|E_N\|_1=O(N)\), the uniformly bounded remaining unmarked power from §3, and enough complete marked blocks. This is a global signed bound, not an exponentially large sum of pointwise semiclassical errors.

## 5. Canonical doubled logarithmic marked block

In addition to the arbitrary-power long-duration statement, at the shorter duration \(r=t_N=\lceil2\log_\lambda N\rceil+b\) the *corrected-branch* trace already obeys
\[
                    |\operatorname{Tr}(T_N^{t_N}E_N^{m-t_N})|
                                   =O(N^{-1/2}).              \tag{11a}
\]
To see this, the unmarked long return is exactly block-diagonal with respect to the unmarked \(\Pi,Q\). The two mixed trace blocks vanish by cyclicity and \(\Pi Q=0\), and the all-inner term is exponentially small by the inner fixed-contour nuclear estimate \(\|Q E_N^{m-t_N}\|_1\le CN2^{-(m-t_N)+1}\), multiplied by the polynomial bound on \(\|T_N^{t_N}\|\) from (6). In the outer finite band (8) costs at most \(CN(1+t_N)\eta^4(1+\gamma)^{t_N}=o(N^{-1/2})\) in trace norm, since \(\eta^4=L^4N^{-2+.04}\). The actual chronological nuclear norm \(\|(A_NU_N)^{t_N}\|_1=O(N^{-1/2})\) is the double-logarithmic theorem; (1) permits the truncated coefficient matrix replacement with error smaller than any inverse power, even in trace norm. The outer long-return norm is bounded by the conditioned physical comparison. This proves (11a). It concerns precisely the new branch-corrected mark with its scalar correction retained, not the original uncorrected smooth product.

## 6. Exact corrected smooth graph observable

For definiteness restrict \(r\le C_0\log N\) for a fixed sufficiently large \(C_0\); (11) has no such restriction but this is the intended run scale. Expand exactly the finite Fourier label word \(\mathbf d=(d_1,\ldots,d_r)\) in the marked block. For each original fixed point \(F^m x=x\), follow the unchanged base periodic orbit and the unique cyclic lifted fibre with the corrected marks (2) at the (r) indicated successive dates. Existence and uniqueness follow from the .22 contraction per combined marked step and .2 unmarked step in the same fixed polydisc. Let \(B_x(\mathbf d)\) be the accumulated original kick feedback on that fibre, let \(C_x(\mathbf d)=\sum_j c_{d_j}(y_j,P_j)\) evaluated before the marks, and let \(R_{x,\mathbf d}\) denote the cyclic vertical map. Write \(x_j\) for the base date at which the mark is applied (after its associated physical \(F\) step). TRACE-765 §G's horizontal heat regularization applies to these branch transfers: the base mark is multiplication by an analytic mode and has no translation, the vertical map is analytic and strictly contracting after its associated step, and the finite Fourier branch lies on the same common Hermite core. At fixed \(N,m,r\) every sum is finite. The common-core real realization is for the combined branch \(\mathcal M_{N,d}E_N\), whose vertical map sends a slightly enlarged unit disc strictly inside radius .22, so the real vertical matrix coefficients are exponentially summable as in TRACE-765 §G. No standalone fixed-radius boundedness of the raw vertical mark is needed. Thus the actual graph trace is exactly
\[
 \sum_{\mathbf d}\prod_{j=1}^r c_{N,d_j}
  \sum_{F^m x=x} \frac{a_{m,x}(N)\sqrt{\Lambda_x}
      \exp\{h[B_x(\mathbf d)-C_x(\mathbf d)]\}
       \prod_{j=1}^r e(d_j\cdot x_j)}
      {|\det(I-DF^m(x))|\det(I-DR_{x,\mathbf d})}.        \tag{12}
\]
The metaplectic scalar/action phase \(a_{m,x}\) is precisely the unmarked original one: no marked base twist was introduced. The expanding multiplier \(\Lambda_x\) is likewise unchanged, since the mark keeps \(y\) fixed, so the exact Riccati lift follows the same base orbit. No additional vertical Jacobian arises from density pushforward other than the displayed graph determinant. The norm of the cyclic fibre derivative is bounded by \(.22^m\); the absolute corrected scalar is bounded by \(\exp(C hR^2(m+r))=\exp(O(N^{2\delta}))\), using the scaled bounds. This coarse bound suffices: after dropping the extra factor \([(1-\Lambda_x^{-1})\det(I-DR_{x,\mathbf d})]^{-1}\), the absolute discarded sum is at most
\[
 C\left(\sum_d|c_{N,d}|\right)^r e^{C N^{2\delta}}
                      (.22\lambda_{\rm bare}/\sqrt{5})^m.
\]
The fixed point count is \(<\lambda_{\rm bare}^m\), \(\Lambda_x\ge5^m\); the ratio estimate uses the fixed finite fibre dimension. Since \(.22\lambda_{\rm bare}/\sqrt5<.58\), and \(r=O(\log N)\), this is exponentially small. Combining (11),(12) gives the corrected smooth signed sum with the standard stationary denominator:
\[
 \boxed{\displaystyle
  \sum_{F^m x=x}\frac{a_{m,x}(N)}{\sqrt{|\det(I-DF^m(x))|}}
  \sum_{\mathbf d}\prod_{j=1}^r c_{N,d_j}e(d_j\cdot x_j)
       \exp\{h[B_x(\mathbf d)-C_x(\mathbf d)]\}
        = O(N^{-A_*}).}                                   \tag{13}
\]
The duration constant depends on \(A_*\) and the fixed aperture, and all clocks in (11) are uniform. At \(r=t_N\), the identical corrected branch graph sum in (13) is instead \(O(N^{-1/2})\) by (11a) and the same exponentially small discarded determinant bound. The exact marked trace counts rooted fixed points once each; it is not multiplied by an unmarked primitive period. Its signed completion includes all primitive/repeat roots and all retained Fourier labels.

## 7. Scope and the open bridge

Equation (13) is a new corrected multiplicative smooth occupancy observable of the *actual* periodic orbit system with a true fixed-point aperture, not a separate shifted-map or random-ensemble trace. But it is **not** the bare scalar product \(\prod_j\chi(x_j)\) multiplying the old TRACE-765/true W6 corrected weight. The mark modifies the finite feedback fibre, and its additional scalar \(c_d\), with all chronological branch dependencies, must be retained. Moreover the truncated coherent Fourier mark is not a sharp run-start indicator; the actual smooth chronological quantum product cannot be replaced by the isotropic quantization of a collapsed classical strip. No termwise \(O(h)\) error permits removal of these distinctions over exponentially many roots. Even if a sharp run-root sum were proved equal to (13), converting its rooted mark multiplicity to an unmarked geometric primitive sum requires the exact run count and a factor comparable to \(m\) for a single unique mark. No statement about all omitted complementary orbit sectors, canonical \(J_2\), \(V_N\to8/3\), or full Sine2 follows here.
