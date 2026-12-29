# Superlinear angular harmonics and polynomial radial resolution for the true W6 phasor

Use the original odd zero-characteristic \(U_N\), literal coupling, true least-period \(m\) rooted phasors \(\beta\) and \(N<m<2N\). Write \(\theta=\arg(\beta)/(2\pi)\), \(R=(\log|\beta|,S_m f)\), \(g=(-\log J^u F/2,f)\), \(\mathbb P_\alpha\propto\exp(\alpha\cdot R)\), and let \(p,\mathcal Q,x_\alpha,\Sigma_\alpha\) be as in the two local companions. The physical vector \(f\) consists of fixed real trigonometric polynomials, with affinely spanning periodic \(g\)-means; \(d=\dim(g)\) is fixed. The genuine scalar modulus case always qualifies. The real tilts have \(q\in[-1/8,17/8]\) and the companion's fixed sufficiently small secondary tilts. There exists \(\eta>0\) fixed for these inputs such that with \(M=\lfloor N^{1+\eta}\rfloor\) and **any** nonnegative mean-one angular polynomial \(G\) of degree \(\le M\):
1. \(\mathbb E_\alpha G=1+O(e^{-c m})\); on every sharp angular arc \(I\) its unconditioned native probability differs from \(|I|\) by \(O(M^{-1})\).
2. The true multivariate **shrinking-window** central and local large-deviation laws (1)--(2) of the polynomial radial companion hold under \(\mathbb P_{\alpha,G}\), uniformly in \(G\), for \(m^{-\eta}\le\delta_m\le1\) (and \(\delta_m\to0\) where required for its simplified LD prefactor). For an LD box of positive volume with leading mass \(B_m\) as in its (2), and \(|y|\le C\sqrt m\), the actual joint probability on a sharp angular arc \(I\) equals
$$
 B_m[\,|I|+o(1)|I|+O(M^{-1})\,].                                    \tag{1}
$$
This remains sharp for \(|I|\gg N^{-1-\eta}\), including arcs *strictly smaller than* \(1/N\).
3. Uniformly for \(K_0\le |s|\le m^\eta\) in \(\mathbb R^d\), \(K_0>0\) fixed, and arbitrary sharp circle arcs \(I,A\),
$$
 \mathbb P_\alpha\{\theta\in I,\ s\cdot R\bmod1\in A\}
 = |I|\,|A|+
 O_{K_0}\!\left(m^{-\eta}|I|+M^{-1}(|A|+m^{-\eta})\right).          \tag{2}
$$
Thus the two true phases have a relative Haar product law on those rectangles with \(M|I|\to\infty\), \(m^\eta|A|\to\infty\), with no separate lower bound on their product. In (1) and (2) inserting \(e^{2\pi i\theta}\) replaces the principal \(|I|\) by \(\int_I e^{2\pi i v}dv\) with the same absolute error. At \(\alpha=(1,0)\), two opposite angular shores with widths \(\gg 1/M\), \(\le1/4\), and either of the simultaneous record selections in (1) or (2) therefore have the full actual ordered negative signed pair asymptotic: multiply the two leading one-shore positive **record** masses (\(B_m\), or \(|A|\) for (2) when \(m^\eta|A|\to\infty\)) by \(e^{2mp(1,0)}\sin(\pi|I_+|)\sin(\pi|I_-|)/\pi^2\). The signed amplitude per once-counted geometric orbit is \(m\beta\), so no independent phase drawing enters. None of these formulae establishes a prescribed \(K=N\) radial wrap, superlinearly high angular frequency of any asserted fixed exponent, quantum eigenphase statistics, or the complete signed plateau.

**Prior results and precise advance.** TRACE629, physical_native_dense_phase_all_polynomial_harmonics.md §1 (G1), together with (F2) of physical_native_dense_phase_sharp_information_exponent.md, already handles every fixed polynomial angular range \(1\le |k|\le N^A\) for the actual absolute root law and the indicated labelled encounter tests, at their stretched-exponential information scale. In particular superlinear angular *marginal* resolution at \(q=1\) is not new. TRACE629 §3 (G6)--(G7) already constructs the artificial \(K_0+zK_1+z^2R_s\) kernel path and uses reflection parity and Cauchy to extract \(O(h)\) finite-history differences in independent spatial slots. We use and credit that mechanism below. What is proved here is its uniform ordinary bare-Wiener graph approximation together with a quantitative shrinking physical strip and its use in an \(e^{-c m}\) **mixed** cap for simultaneously growing true radial frequencies, superlinear angular frequencies and the indicated family of real tilts, yielding relative joint local/LD and signed laws. This does not improve the arbitrary polynomial power already available for the earlier unweighted-by-secondary-observables angular range.

## 1. Uniform graph approximation including the true subprincipal phase

Let \(\mathcal A\) be the bare Fourier Wiener algebra, \(H_0L=FH_0\), \(h=1/(2\pi N)\), \(s_0=\sqrt h\). Distinguish the physical record frequency from this real Planck parameter. TRACE625 (W3)--(W5) gives for real small \(s_0\)
$$
 K_{s_0}=K_0+s_0K_1+s_0^2E_{s_0}
$$
as trace-class-operator-valued functions, with \(K_0,K_1,E_{s_0}\) uniformly bounded on a fixed **physical base** complex strip and in the bare Wiener algebra after composition with \(H_0\). The zero kernel pulled back is within \(10^{-8}\) of its reference \(K_{\rm G}\) in that algebra. Uniform strip bounds and Cauchy at a smaller width imply \(\|K_0(x)-K_{\rm G}\|<2\cdot10^{-8}\) on some smaller fixed physical complex strip as well: the real uniform bound follows from surjectivity of \(H_0\), and the fixed-strip norm gives a derivative bound. Reduce the width if needed. The exact reflection from gaussian_cocycle_and_modulus.md (8.1) gives \(PK_0P=K_0,\ PK_1P=-K_1\), also on the strip by analyticity; \(P\) denotes transverse reflection.

For each **fixed real** \(s_0\) introduce the holomorphic artificial kernel path
$$
 C(z)=K_0+zK_1+z^2 E_{s_0}.
$$
This path is not a complex Planck parameter. It equals the exact kernel at \(z=s_0\), and stays in the \(10^{-4}\) neighborhood of \(K_{\rm G}\) on some *fixed* disk \(|z|\le r_*\), in both the bare Wiener norm and the above smaller physical-strip supremum trace norm, uniformly in \(s_0\). The graph recurrence of TRACE625 §3 is an analytic rational map there: each scalar inverse is a convergent near-one Neumann series and the right graph has uniform contraction \(\rho<1\) (one may use a number slightly greater than .172). Iterate from the even constant vacuum section \(J\) times. Write \(\ell_J(z)\) and \(\ell_\infty(z)\) for the corresponding scalar near-one logarithms in the bare algebra. Uniform contraction and analyticity give
\(\sup_{|z|\le r_*}\|\ell_J(z)-\ell_\infty(z)\|_{\mathcal A}\le C\rho^J\), with \(r_*\) decreased once if needed. At zero **their first derivatives vanish separately**. Indeed those derivatives are unchanged on replacing \(C(z)\) by \(K_0+zK_1\), and on this linearized path \(C(-z)=PC(z)P\). The normalized right graph and each finite iterate transform by \(P\), since the initial vacuum and normalization functional are even. The scalar log is therefore even for each finite iterate and for the limit. No second derivative of an actual kernel with respect to \(h\) is asserted.

Let \(a_h\) be the exact bare log from TRACE625 and \(a_0\) its real limiting log. At \(z=s_0\) and at zero these are the two infinite-graph values. Cauchy's estimate on the disk, with the vanishing derivative applied to the analytic *difference* of the finite and infinite graph logs, gives
$$
 \left\|\frac{(a_h-a_0)-
       [\ell_J(s_0)-\ell_J(0)]}{h}\right\|_{\mathcal A}\le C\rho^J. \tag{3}
$$
In particular the real-slice imaginary part of that finite difference divided by \(h\) approximates \(\operatorname{Im}a_h/h\) with this same bound. Subtracting \(\ell_J(0)\) matters: no assumption that a finite zero-Planck approximation is pointwise real to accuracy \(o(h)\) is needed.

Both finite approximants are analytic **in physical coordinates**, quantitatively. Let \(D_F>1\) be a fixed bound on growth of imaginary displacement under one application of the analytic \(F^{-1}\) on a small physical strip. It exists since the real torus is preserved and its complex derivative is bounded there. On a tube of width \(r_J=cD_F^{-J-2}\), all \(J+1\) physical past evaluations stay in the fixed strip. Their graph iterations have exactly the same ball invariance there from the pointwise near-reference bound, uniformly in the artificial \(z\)-disk. The finite physical scalar logarithm is uniformly bounded there. Its \(z\)-derivative at zero vanishes by the same reflection identity, including complex physical base points. Cauchy gives \(|\ell_J^{\rm phys}(s_0,x)-\ell_J^{\rm phys}(0,x)|\le C h\) on this tube. Extend real or imaginary parts of real-slice holomorphic functions by the reflected sum or difference with \(\overline{v(\bar x)}\). We have consequently found two real physical analytic marks \(a_J,b_{h,J}\) bounded by a fixed constant on that tube, satisfying
$$
 \|a_0-a_J\circ H_0\|_{\mathcal A}+
 \|\operatorname{Im}a_h/h-b_{h,J}\circ H_0\|_{\mathcal A}
 \le C\rho^J.                                                       \tag{4}
$$
Take \(a_J=\operatorname{Re}\ell_J^{\rm phys}(0)\) and use (3) for the second choice. The physical-to-bare identification for the finite iterates uses the exact conjugacy at each real base date and is not an assertion that the conjugacy itself is analytic.

## 2. A coarse trace bound for a growing family of analytic marks

Fix \(B\ge2\) and choose \(J=O(\log B)\) so \(2B C\rho^J<.01\). The tube in (4) has width at least \(cB^{-a_*}\) for a fixed \(a_*>0\). A physical mark of the form
$$
 s(x)=p_j(x)\exp\{i[\xi a_J(x)+v\cdot f(x)+\zeta b_{h,J}(x)]\},
 \qquad |\xi|,|v|,|\zeta|\le B,
$$
has modulus one on the real slice and is bounded by a universal constant on a strip of width \(\delta_B\ge c B^{-A_*}\), for some fixed \(A_*\), independently of date, dimension and the digit phase \(p_j\). The \(p_j\)'s are the fixed analytic unit-modulus family realizing all deck characters in TRACE1521 §5. For the other functions use their uniform bounds on the preceding tube, reality and Cauchy: a further fixed factor \(1/(1+B)\) in width makes the imaginary part of the exponent \(O(1)\). Hence for every fixed \(l\) the Fourier moments satisfy
$$
 \sum_{n\in\mathbb Z^2}(1+|n|)^l|\widehat s(n)|
                 e^{C_0 |n|/\sqrt K}\le C_l\delta_B^{-2-l}
 \quad\text{if } C_0/\sqrt K\le c_0\delta_B,                        \tag{5}
$$
by Fourier contour shifts, with harmless fixed Euclidean/one-norm constants. This is a polynomial, not \(e^{CB}\), source of mark dependence.

For clarity, we need only an exponentially slack one-step bound, not a polynomial-in-time full marked product bound with growing constants. At every integer auxiliary level \(K\ge N\), denote the corrected lift by \(E_K\), its coefficient-zero transfer by \(E^{(0)}_K\), and put \(Y=\operatorname{Op}_K(s)\). In the equivalent packet norm of TRACE1521 §2, the central factor \(Y\otimes I\) has norm at most \(\|Y\|\), because all transverse projections and transverse powers in its defining squared norm commute with the guiding matrix. The bare full block \(U_K^{\rm aux}\otimes D_0\) has norm at most one (vacuum isometric and orthogonal to the inner block of norm \(\le1/3\)); the published near-bare estimate gives \(\|E^{(0)}_K\|_*\le1+10^{-20}\). The exact ordinary-half Weyl products in TRACE1521 §3 give
\(\|Y^*Y-I\|\le C K^{-1}(\sum|n||\widehat s(n)|)^2\le C K^{-1}\delta_B^{-6}\).
There is a fixed finite exponent \(L_*\) for which
$$
 \|M_s E_K-(Y\otimes I)E_K^{(0)}\|_*
          \le C K^{-1/2}\delta_B^{-L_*}.                            \tag{6}
$$
Indeed expand each exact marked displacement \(W_n\otimes e^{K^{-1/2}S_n}\) after the fixed \(E_K\) packet radius gain. TRACE1521 §3, particularly its derivation of the displayed \(A_t^0,A_t^1\) expansion, and TRACE765 §D give its first two finite Taylor remainder bounds with constants a fixed **polynomial in \(|n|\)** times \(e^{C_0 |n|/\sqrt K}\) across fixed positive radius gaps. The unmarked \(E_K=E_K^{(0)}+O(K^{-1/2})\) expansion also retains a fixed gain. Summing these bounds using (5) with their fixed polynomial degree and \(K^{-1}\le K^{-1/2}\) proves (6). No assertion of norm differentiability of a bare translation on one radius is used. Alternatively separate \(M_s(E_K-E_K^{(0)})\) and the differences of each composed displacement from its zero component across that reserved gain. The end-step trace norm is \(\|M_s E_K\|_{1,*}\le C K\delta_B^{-2}\) by the single-mode TRACE1521 §4 bound and (5).

Choose \(\epsilon>0\) sufficiently small **once** that for \(B=N^\epsilon\) both losses in (6) and in the displayed Weyl square tend to zero, and (5) holds uniformly for all \(K\ge N\). For example take \(\epsilon A_* \max\{L_*,6,1\}<1/8\) and \(\epsilon<1/4\), after enlarging \(A_*,L_*\) to be at least one. Then every such fully marked one-step has norm \(\le e^{.01}\) for large \(N\), so one trace-class endpoint and \(m-1\) other factors cost at most \(C K\delta_B^{-2}e^{.01m}\). As in the preceding multidimensional companion §A (7), this applies for both odd and even auxiliary \(K\): the tensor-power connection, ordinary-half guiding Weyls, parity and packet radius statements use TRACE1132 at arbitrary integer level, not a hypothetical even-dimensional raw modular physical operator. Dropping the vertical determinant has absolute error \(O(.2^m)e^{(h_*/2+10^{-6})m}\) since the marks have modulus one. The exact corrected-to-plane multiplier has bounded bare Wiener norm for \(m\le2K\), and each of its Fourier modes merely changes the deck character with the same uniform digit estimates. Thus the raw *plane* \(b_{K,m}\) marked sum, with any fixed-group character, costs at most \(C K N^{C'}e^{.01m}\). The trace need not actually grow exponentially; this weaker bound leaves a wide margin in the normalized application.

## 3. Separating the phase before bounding the replication multiplier

Write \(\mathscr A_{K,m}=S_m^0 a_{h_K}+\log(1+\mathscr R_{K,m})\) in bare coordinates, with \(\|\mathscr R_{K,m}\|_{\mathcal A}\le .22^m\) and \(\|\mathscr A_{K,m}-S_m^0a_0\|_{\mathcal A}\le C(m/K+.22^m)\); these are the exact inputs of TRACE625 (W4)--(W6). For \(k>0\), \(K=kN\), (W6) states that \(|\beta|e^{2\pi i k\theta}\) is \(b_{K,m}\) multiplied, up to a common unit scalar, by
$$
 \exp\{\operatorname{Re}\mathscr A_{N,m}
          -\mathscr A_{K,m}+i k\operatorname{Im}\mathscr A_{N,m}\}.    \tag{7}
$$
This *identity*, unlike the earlier bound \(e^{C|k|}\) on its entire norm, has no small-frequency hypothesis. The exact winding phase is a \(k\)-th tensor power, including the integer half-sign of the auxiliary dimension. For \(k<0\) conjugate this equality and the entire marked test with \(|k|\); this changes the signs of the appropriate unit phases only. There is no Weyl-label reduction of the charge \(k\) modulo the *original* dimension: \(K\) is the auxiliary **dimension** and the guiding Weyls there keep every alias with its ordinary-half phase. In particular \(\|Y^*Y-I\|\) above followed from the actual multiplication law, comparison to the symbol \(|s|^2=1\), and \(|e^{i\pi\omega(n,l)/K}-1|\le C|n||l|/K\), not from alias-free support.

With \(b=(b_1,b')\), we claim
$$
 \left|\mathbb E_\alpha e^{2\pi i k\theta+i b\cdot R}\right|
       \le C e^{-c' m}\quad
  \left(0<|k|\le N^{1+\epsilon},\quad |b|\le N^\epsilon\right) .       \tag{8}
$$
Constants are uniform in the indicated ranges. In (7) the first real/reference cancellation has Wiener cost \(O(1)\) in logarithmic units, because \(a_0\) is real and \(K\ge N\). The transverse logarithm inside the imaginary term costs \(O(|k|.22^m)=o(1)\). The remaining imaginary action at the original level is \(i k S_m^0\operatorname{Im}a_h\). Insert the actual physical mark from §2 with
\(\xi=b_1,v=b',\zeta=k h\), all bounded by \(B=N^\epsilon\), in the raw all-character estimate at level \(K\); incorporate the deck digit at each date. Formula (4) ensures its two leftover imaginary multipliers from \(a_0\) and \(\operatorname{Im}a_h/h\) have combined Wiener log-norm at most \(.01m\). The actual \(L=\log|\beta|=-m h_*/2+S_m^0a_0+O_{\mathcal A}(m/N+.22^m)\), so the remaining \(i b_1\) correction costs \(O(B)=o(m)\); the constant carrier phase costs nothing. Absolute Fourier summation of all remaining bare multipliers is allowed precisely because the raw marked bound was uniform over *all* deck characters.

The real factor \(\exp((q-1)L+h'\cdot S_m f)\), where \(h'\) now denotes the secondary real tilt in \(\alpha\), has Wiener cost
\(\exp[-(q-1)mh_*/2+m(.001|q-1|+.01)+O(1)]\) by the choice of \(\mathcal Q\) in the companion. The positive denominator is at least \(c\exp[m((1-q/2)h_*-.001|q|-.01)]\); imprimitive removal has normalized exponential loss by counting at most \(C m e^{mh_*/2}\) such roots with these real weights. Combining the at most \(.01m\) raw norm loss and \(.01m\) imaginary approximation loss, the real losses above and \(o(m)\), against \(mh_*/2\), leaves a fixed positive margin. Both \(K\le N^{2+\epsilon}\) and all strip prefactors are polynomial. This proves (8). No Planck-order per-step approximation was multiplied over exponentially many individual orbit amplitudes.

## 4. Local, wrapped and signed consequences

Decrease \(\eta>0\) so \(3\eta<\epsilon\) and it is strictly below the shrinkage and frequency exponent of the polynomial radial companion. Since \(|\widehat G(k)|\le1\), sum (8) over \(0<|k|\le M\) to obtain exponential closeness of the two normalized characteristic functions for \(\mathbb P_{\alpha,G}\) and \(\mathbb P_\alpha\), uniform on \(|b|\le N^\epsilon\), and their normalizing ratio at zero. The squared-Fejér argument of the preceding companions, or the circle discrepancy inequality, gives the unfiltered sharp angle error \(O(M^{-1})\).

For each fixed bandlimited Schwartz test of \((R-mx_\alpha-y)/\delta_m\), the Fourier support in unscaled coordinates is at most \(C_w m^\eta\le N^\epsilon\) eventually. The exponential closeness remains negligible after multiplying by any fixed power of \(m\), including the scaling in the local law and the polynomial band volume. Apply the genuine **unconditional** polynomial resolution theorem to obtain its shrinking law for these normalized angular tests. Its positive rescaled unit-cube majorant, smooth approximation and Jordan bracketing then give the hard-window law directly for \(\mathbb P_{\alpha,G}\), in every fixed dimension. For a fixed ballistic tilt use the exact true partition ratio and actual change of weight as before; no additive \(O(N^{-1})\) probability error is put on the exponentially rare event. This proves the claimed conditional local and LD formulae.

For (1), the angular law restricted to the true LD box integrates \(G\) to \(B_m(1+o(1))\), uniformly for every detector and every allowed translate in the central corridor. A centered degree-\(J\) Fejér kernel, \(J\asymp M\) and \(2J\le M\), is \(\gg J\) on its middle \(1/J\) interval. All intervals of that length consequently have event mass \(O(B_m/J)\). Replacing a sharp arc by its convolution with the normalized square of the Fejér kernel costs \(O(B_m/J)\) by the cubically decreasing distance-layer estimate. Dividing the smoothed detector by its mean \(|I|\) gives the uncensored main term and relative error of (1). The argument is valid also for tiny arcs without a lower bound when interpreted with the stated absolute error.

For (2), test the radial arc first under any angular detector. Up to \(j\le H=\lfloor m^\eta\rfloor\) harmonics, its radial vector \(2\pi j s\) belongs to the range of (8), and to the polynomial annulus proved for the unconditional law. The circle discrepancy estimate of that companion therefore gives
\(\mathbb P_{\alpha,G}(s\cdot R\bmod1\in A)=|A|+O_{K_0}(m^{-\eta})\) uniformly in \(G\). For the unnormalized angular measure restricted to this radial event the same holds upon integrating every such \(G\), since \(\mathbb E_\alpha G=1+O(e^{-c'm})\). Positivity and the centered Fejér kernel now bound its mass on each \(1/J\) angular interval by \(C(|A|+m^{-\eta})/J\). The squared kernel thus incurs \(O((|A|+m^{-\eta})/M)\) hard-arc error, even if \(|A|\) is so small that division by its probability would be illegitimate. Its smoothly convolved angular integral is \(|I|(|A|+O(m^{-\eta}))\), proving (2). Apply the same uniform bounds to every subarc and use Stieltjes integration by parts for the first angular harmonic. Opposite arcs have opposite phases of their first Haar Fourier integrals; the absolute product is \(\sin(\pi|I_+|)\sin(\pi|I_-|)/\pi^2\), comparable to \(|I_+||I_-|\) for the stated widths. Multiplying the two complete rooted complex amplitudes and using \(Z_{(1,0)}=(1+O(N^{-1}))e^{mp(1,0)}\) gives the signed assertion.

**Boundary of the result.** The extra positive exponent is existential and need not be numerically large. It comes from fixed finite graph contraction, the actual transverse parity and polynomial costs on shrinking *physical* analytic strips, not from an extrapolation of a fixed-band theorem by compactness. The true winding actions and all exact sign conventions are retained throughout. Numbering (W1)--(W6) refers to TRACE625; the marked finite-order packet expansions, raw Weyl products and weighted translation controls refer to TRACE1521 §§2--5 and its structural input TRACE765 §D, with even-level verification in TRACE1132. The connected temporal-rectangle nonlattice estimates for the purely radial frequencies were proved separately in the polynomial radial companion. No independent randomness of the two phases or actual quantum spectral law is assumed.
