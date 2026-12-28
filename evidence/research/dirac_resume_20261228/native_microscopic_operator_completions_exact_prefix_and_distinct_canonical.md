# Two microscopic operator completions of the exact native short prefix and determinant with different canonical energies

**Companion candidate to TRACE-2061.** On the same sufficiently large odd-dimensional literal \(U_N=e^{iN10^{-80}A_N}M_N\), let \(V_N(U)=N^{-2}\sum_{m\ge1} w(m/N)|\operatorname{Tr}U^m|^2\), \(w(t)=16(1-4|t-3/2|)_+^2\). There exist two **simple** unitary completions \(U_N^{\rm peak},U_N^{\rm jitter}\) simultaneously diagonalizable with the original \(U_N\), with the original determinant and an entire logarithmic prefix of its scalar traces **exactly** preserved, such that
\[
 \begin{split}
 \|U_N^{\rm peak}-U_N\|&=O(1/N),&
      \liminf_N V_N(U_N^{\rm peak})&\ge16,\\
 \|U_N^{\rm jitter}-U_N\|&=O(\log N/N),&
      V_N(U_N^{\rm jitter})&\longrightarrow 8/3 .
 \end{split}                                                         \tag{1}
\]
All fixed-degree balanced exact one-axis and weighted/mixed-tape character gaps of TRACE-2049, TRACE-2053, TRACE-2058 and TRACE-2059 persist on both completions with dimension-independent positive gaps on the same permutation complements. Every complete exact-calendar correlation of TRACE-2057 is therefore preserved **individually up to exponentially small absolute error** on a Heisenberg band, even though the full canonical sums of the two completions differ by a positive constant. The perturbations of (1) are both \(o(N^{-1/2})\), so the quantitative calendar square-energy continuity at that precision, when applied as in TRACE-2061, still does not determine the coherent full signed value. The constructions preserve an actual common eigenbasis and do not follow from a macroscopic spectral replacement.

This is an information/stability obstruction, not a second quantization of the literal map: the microscopic phase changes are chosen to fit its exact data and are not asserted to preserve its exact principal action, exact long-time propagator, or fixed-symbol Egorov error of order smaller than the perturbation. In particular (1) proves neither the literal native plateau 8/3 nor its failure. It proves that even power-small near-native operator perturbations, exact short traces, determinant, and the newly proved uniform gaps do not suffice individually or together to determine the missing coherent canonical value.

## 1. Empirically centered low-moment nonlinear fitting

Use the stronger actual trace prefix TRACE-651 (L1), with positive fixed \(P,a,b\), \(P\) the literal half-density pressure. In this proof set
\[
  L=\left\lfloor\tfrac12(1/P+a)\log N\right\rfloor,\qquad
  |\tau_k|=N^{-1}|\operatorname{Tr}U_N^k|\le C N^{-b}
                          \quad(1\le |k|\le 2L).                  \tag{2}
\]
The doubled prefix is needed for the off-diagonal entries of the moment-fit derivative. Write the actual eigenvalues as \(e^{i\theta_i}\), counting multiplicity in a chosen actual eigenbasis (no simplicity is needed for the construction). In either completion first obtain base angles \(\theta_i^0\) with determinant already corrected to the actual determinant, and with
\[
  \max_{1\le |k|\le2L}|\tau_k^0|=\eta_N=o(L^{-1}),\qquad
  y_k=\frac{\tau_k-\tau_k^0}{ik},\quad
  \|y\|_1=O((\log N)^{5/2}N^{-3/2}),                               \tag{3}
\]
where \(\tau_k^0=N^{-1}\sum_i e^{ik\theta_i^0}\). We give such bases below. The following fitting argument is entirely empirical, not a linearization at an artificially uniform grid.

For \(u=(u_1,\ldots,u_L)\in\mathbb C^L\) put \(b_u(\theta)=\sum_j(u_j e^{-ij\theta}+\bar u_j e^{ij\theta})\) and subtract its exact empirical mean:
\[
         \varphi_u(\theta)=b_u(\theta)-N^{-1}\sum_i b_u(\theta_i^0).
\]
This is real, \(\|\varphi_u\|_\infty\le4\|u\|_1\), \(\|\varphi_u'\|_\infty\le2L\|u\|_1\), and \(\sum_i\varphi_u(\theta_i^0)=0\) exactly. Define
\[
 F_k(u)=(ikN)^{-1}\sum_i e^{ik\theta_i^0}
                       (e^{ik\varphi_u(\theta_i^0)}-1),\qquad1\le k\le L.
\]
Its linearization is \((I+B)u\) as a real-linear map on complex coordinates. Indeed the unsusbtracted linear term is \(\sum_j u_j\tau_{k-j}^0+\bar u_j\tau_{k+j}^0\), and subtracting the empirical mean adds \(-\tau_k^0\sum_j(u_j\tau_{-j}^0+\bar u_j\tau_j^0)\). Here \(\tau_0^0=1\); all other indices used are nonzero of modulus at most \(2L\). Thus \(\|B\|_{1\to1}\le2L\eta_N(1+\eta_N)=o(1)\). The nonlinear remainder \(R(u)=F(u)-(I+B)u\) vanishes at zero and, on \(\|u\|_1,\|v\|_1\le r\), satisfies
\[
      \|R(u)-R(v)\|_1\le C L^2 r\|u-v\|_1 .                       \tag{4}
\]
Indeed differentiate the scalar residual \((e^{ikt}-1-ikt)/(ik)\) with respect to the real variable t; its derivative is \(e^{ikt}-1\), bounded by \(k|t|\). Apply the mean value integral and the uniform sup and difference bounds for \(\varphi_u\), and sum k. There is no unknown nonlinear Jacobian condition.

Choose \(r\) to be twice the upper bound in (3) for \(\|y\|_1\), increasing its fixed constant if needed. Since \(L^2r=o(1)\), the real Picard contraction \(u=y-Bu-R(u)\) maps that closed ball into itself and has a fixed point there. The common spectral diffeomorphism \(T(\theta)=\theta+\varphi_u(\theta)\) is orientation preserving and fits the entire native prefix \(1\le |k|\le L\) exactly; it does not change the determinant by empirical centering. Its quantitative bounds are
\[
       \|T-\mathrm{id}\|_\infty=O((\log N)^{5/2}N^{-3/2}),\qquad
       D_N:=\|T'-1\|_\infty=O((\log N)^{7/2}N^{-3/2}).              \tag{5}
\]
In particular \(N\|T-\mathrm{id}\|_\infty=o(1)\) and \(ND_N=o(1)\). Simplicity of the base spectrum, when arranged, is preserved. This fit is also compatible with choosing the exact native eigenbasis on both sides, since the argument acts only on its eigenvalues. No constraint that the original phases be near a uniform clock has been imposed.

## 2. Simultaneous high-probability estimates for the short moment defects

Let the initially perturbed angles be \(\theta_i+h_i\) for independent real shifts \(h_i\) of mean zero and absolute bound \(H_N\). We use \(H_N=O(\log N/N)\) in the jitter case and \(H_N=O(1/N)\) for rounding; independence holds before correcting the determinant. Rotate the whole period by \(-\bar h_N\), \(\bar h_N=N^{-1}\sum_i h_i\), to preserve the determinant exactly (the sum of the actual real angular shifts is now zero). With probability tending to one, simultaneously for \(1\le k\le L\),
\[
 \frac{|\tau_k^0-\tau_k|}{k}
      \le C\big(k H_N^2+ H_N\sqrt{\log N/N}\big).                 \tag{6}
\]
Here is a direct proof. The independent bounded complex increments \(e^{ik\theta_i}(e^{ikh_i}-1)\) have absolute bound \(kH_N\) and means of absolute value at most \(k^2 H_N^2/2\), by the Taylor remainder and \(E h_i=0\). Hoeffding on the real and imaginary parts bounds their empirical fluctuations by \(C kH_N\sqrt{\log N/N}\), except with probability at most \(4N^{-3}\) upon choosing a suitable absolute C. The same estimate for \(\bar h_N\) without k controls the normalized trace change under the common determinant-correcting rotation by \(k|\bar h_N|\). Union over \(L=O(\log N)\) proves (6). A deterministic additional shift of size \(O(N^{-3})\) on each angle and its determinant rotation, used to ensure simplicity in rounding below, adds only \(O(N^{-3})\) to (6). All estimates are uniform in the actual initial eigenangles. The short defect bound summed over k is \(O(L^2 H_N^2+L H_N\sqrt{\log N/N})\), which implies the second part of (3) at both indicated H_N. The first part follows deterministically from (2) and the bounded displacement \(O(H_N)\) of the rotated base angles, since \(|\tau_k^0-\tau_k|\le C|k|H_N\) for \(|k|\le2L\). Thus the empirical Jacobian retains its small error at the exact doubled native prefix, not merely at the fitted target frequencies.

## 3. Resonant rounding: order-\(N^{-1}\) change and energy at least 16

Take \(M=\lfloor3N/2\rfloor\), a clock strictly within the canonical band for large N. For each actual angular label independently, choose its two adjacent grid points of the circle with spacing \(2\pi/M\); if it lies on the grid, keep that point. On a real lift of the containing short interval choose either adjacent point with the barycentric probabilities making the mean of the real angular shift zero. This also applies across the seam by use of the adjacent lifts. Thus all shifts have \(H_N\le2\pi/M\), and every unrotated output phase is an exact M-th root of unity before any further fitting. Select a deterministic realization of the high-probability short-moment event of §2. To guarantee distinct eigenangles even if multiple labels rounded to the same grid point, first add distinct offsets \(\delta_i=i N^{-3}/(N+1)\), \(1\le i\le N\); these cannot create coincidences between different M-grid points and distinguish all coincident ones. Correct the determinant by subtracting the mean of the total real shifts, as in §2. Apply the empirical-centered fit of §1.

The final fitted simple period has the actual prefix and determinant. Its maximum angular movement from the original angles is \(O(1/N)\), since the common mean correction is at most the initial shift bound plus \(O(N^{-3})\) and the additional fit is o(1/N). Assign these phases to their original eigenvectors. By the spectral theorem the resulting operator norm difference is at most the maximum angular movement, hence \(O(1/N)\). At clock M before rotation every rounded phase contributes one. The common rotation contributes one overall unit scalar. Since \(M\max_i(|\delta_i|+\|\varphi_u\|_\infty)=o(1)\), the normalized final trace at this clock has modulus \(1-o(1)\). Its single positive contribution to the canonical energy is therefore \(w(M/N)(1-o(1))=16-o(1)\). This proves the first assertion of (1) with no assumption on the unknown original energy or its spectral noncrowding. We do not assert that the other clocks in the rounded model have negligible energy.

## 4. Logarithmic unfolded jitter: energy tends to the canonical plateau but with no Sine-two claim

Independently for each label i, take \(q=\lceil C_0\log N\rceil\) iid uniforms on \([-1/2,1/2]\) and let \(\xi_i\) be their sum; use the real angular shift \(h_i=(2\pi/N)\xi_i\). The bound is \(H_N\le\pi q/N=O(\log N/N)\), and the shifts have mean zero. Their scalar characteristic function in unfolded frequency is
\[
  \phi_N(t)=E e^{2\pi i t\xi_i}=\left(\frac{\sin\pi t}{\pi t}\right)^q.
\]
For every canonical clock \(m\) and every sum of two such clocks, \(m/N\in[5/4,7/4]\), \((m+n)/N\in[5/2,7/2]\), so \(|\phi_N|\le\delta_N=N^{-3}\) on both fixed ranges for sufficiently large fixed \(C_0\). On \(|t|\le1/2\), the elementary sinc bound \(|\sin(\pi t)/(\pi t)|\le e^{-c t^2}\) holds for a fixed \(c>0\) (the continuous log-ratio is negative off zero and has a strictly negative quadratic coefficient there). Hence \(|\phi_N(t)|^2\le e^{-c q t^2}\) on this latter range, after reducing c. No distributional limit of the original phases is assumed.

Let \(V^{\rm raw}\) be the canonical energy of the independently shifted phases before any deterministic fit. Expanding the single-body trace square and using independence gives the exact mean identity
\[
 E V^{\rm raw}=\frac1N\sum_m w(m/N)(1-|\phi_N(m/N)|^2)
   +\frac1{N^2}\sum_m w(m/N)|\phi_N(m/N)|^2|\operatorname{Tr}U_N^m|^2.
\]
The integral of w is \(8/3\). The last term, and the difference in the first term from its unmarked contact value \(N^{-1}\sum_m w\), are \(O(N\delta_N^2)=o(1)\) by plain unitarity. Thus the mean tends to \(8/3\), irrespective of the literal original energy.

More strongly the variance tends to zero, uniformly in the initial deterministic angles. Set \(X_{ij,m}=e^{im(\theta_i-\theta_j)} e^{2\pi i (m/N)(\xi_i-\xi_j)}\) for \(i\ne j\); the diagonal contribution to each raw trace square is deterministic. Its covariance sum for Var \(V^{\rm raw}\) uses \(X_{ij,m}\) against \(\overline{X_{uv,n}}\), with the factor \(N^{-4}w(m/N)w(n/N)\). If the two ordered pairs have disjoint labels the covariance is zero. If they share exactly one label, the two distinct singleton label factors each have expectation at most \(\delta_N\), so the absolute covariance is at most \(2\delta_N^2\) (the joint expectation and the product of means each obey this bound). There are \(O(N^3)\) such quadruples for each clock pair and \(O(N^2)\) clock pairs with bounded weights, for a total variance bound \(O(N\delta_N^2)\). If their label sets coincide, then either their orientations agree, whose joint expectation has modulus \(|\phi_N((m-n)/N)|^2\), or are reversed, whose joint expectation is bounded by \(\delta_N^2\) using \((m+n)/N\). The product of means in both cases costs at most \(\delta_N^4\). There are at most \(2N^2\) such pairs of ordered label pairs. The only nonsmall term sums over same-orientation clock pairs, and the Gaussian bound above gives
\[
       \sum_{m,n\text{ in band}} |\phi_N((m-n)/N)|^2
                         \le C N(1+N/\sqrt q).
\]
This follows by fixing m and comparing the sum of \(e^{-c q (m-n)^2/N^2}\) with its elementary Gaussian integral; the clock-difference range is at most \(N/2\). Therefore
\[
           \operatorname{Var} V^{\rm raw}
             \le C(q^{-1/2}+N^{-1}+N\delta_N^2)\longrightarrow0 .     \tag{7}
\]
This calculation allows arbitrarily crowded original phases. No independence of the *trace clocks* is assumed; only the label perturbations are independent.

Chebyshev together with the high-probability event of §2 allows a deterministic choice of a jitter realization whose canonical energy tends to \(8/3\) and whose short prefix defects meet (3). For example take a deterministic error tolerance tending slowly to zero relative to the square root of the explicit variance bound and the mean error; the intersection probability tends to one. The independent continuous label shifts give a simple period almost surely. The subsequent common rotation preserves its energy (trace moduli are unchanged) and matches the actual determinant exactly. Apply the fit of §1 to restore all actual short traces, preserving determinant and simplicity. While its maximum angular change is o(1/N), we still need control of the **entire** canonical energy after fitting, since merely telescoping high trace powers would lose too much. We give that stronger estimate next, without any count assumption on the jittered spectrum.

Use the even periodic kernel in unfolded coordinates
\[
 K_N(x)=N^{-1}\sum_m w(m/N)\cos(2\pi mx/N),\qquad
 V_N=N^{-1}\sum_{i,j}K_N(x_i-x_j).                                  \tag{8}
\]
For all N,
\[
        |K_N(x)|+|K_N'(x)|\le C/(1+|x|_N^2).                       \tag{9}
\]
For K_N this is the usual two discrete-difference bound; for its derivative the Fourier weight is the fixed compactly supported \(2\pi t w(t)\) with the sine in place of cosine. Both functions w(t), t w(t) are continuous, piecewise smooth, with derivative of bounded total variation. For either such weight \(u\) the sampled sequence \(u(m/N)\) has sum of absolute second differences at most \(N^{-1}\operatorname{TV}(u')\): write each difference as an integral over one step of adjacent derivatives and sum their absolute differences under the integral. The Fourier sum is hence bounded by \(C N^{-1}|1-e(x/N)|^{-2}\), while its trivial bound is \(O(N)\). Division by N and \(|1-e(x/N)|\ge4|x|_N/N\) give (9).

A circle map of the form in (5), transferred to unfolded coordinates, changes the directed length of any arc by a relative factor between \(1-D_N\) and \(1+D_N\). For a pair take its centered signed lift of shortest circular distance \(d\). The image of this same directed arc has lift \(d'\) with \(|d'-d|\le D_N|d|\). Along the real segment between them the centered circular distance is at least \((1-D_N)|d|\): if the arc crosses the antipodal seam this follows from \(|d|\le N/2\) and the bound on its transformed directed length. Apply the mean value integral using the periodic kernel derivative bound (9) to get
\[
        |K_N(d')-K_N(d)|\le C\frac{D_N|d|}{1+|d|^2}\le C D_N.
\]
This also covers coincident pairs and all labels regardless of clustering. Summing over the N² pairs in (8) costs just \(C N D_N=o(1)\) by (5). Thus the fit preserves the chosen jitter energy limit exactly, without requiring bounded pair counts, local simplicities of the original angles or a CUE law. Its total operator perturbation is at most \(H_N+|\bar h_N|+\|\varphi_u\|_\infty=O(\log N/N)\) in the actual common eigenbasis. This proves the other assertion of (1). The value 8/3 produced here is solely the high-band independent-jitter calibration; no conclusion of Sine-two or of a full factorial CUE law for this comparator is made.

## 5. Stable exact-block gaps and the distinction between local correlations and full sums

For each fixed tensor degree, replacing the passive matrix by either completion changes the balanced tensor step \(Q_N=(\operatorname{Ad} U_N)^{\otimes k}\) in operator norm by at most \(2k\|\widetilde U_N-U_N\|\), by unitary telescoping. The fixed one-axis and arbitrary fixed weighted/signed exact character projections are defined by the same Weyl translations, **independent of the passive matrix**. Their stated matching invariant span is likewise the exact corresponding permutation span for every passive unitary and is preserved by both steps. It follows directly from the actual uniform constant gaps in TRACE-2049, TRACE-2053, TRACE-2058, TRACE-2059 that for all large N each comparator has the same exact-character block bound on that complement with, for example, the enlarged constant \((1+\theta_k)/2<1\) (in weighted/mixed cases use the appropriate fixed degree, class and constant). This uses a true operator-norm comparison, not semiclassical replacement of a character projector or any growing weight. Every fixed-time matrix polynomial and any fixed smooth-symbol Egorov comparison with o(1) accuracy also retains its limit by telescoping; even times \(O(\log N)\) give o(1) operator discrepancy here. The exact error of actual physical Egorov at a finer precision, or its full winding/action identities, need not survive and are not asserted to.

Apply the exact single-body signed history autocorrelation identity TRACE-2057 (14)--(15) to each comparator, using the rank N one-axis block and the same invariant contribution at the zero offset. These identities are finite for every unitary with the same phase-projection basis; their uniform bound follows from the persisted gap. At every full offset calendar d and every fixed positive Heisenberg band the correlations of the literal matrix and each comparator (also the two comparators against each other as two arrays of calendar values) therefore differ by at most \(C N\theta_*^m\) for a fixed \(\theta_*<1\). The analogous fixed-degree balanced and mixed/weighted exact-calendar restricted products enjoy the same stable gap bounds on their unchanged invariant complement; this does not assert an identical broad-history expansion for each signed geometry. But by TRACE-2057 (13),(19), the full complete single-body signed calendar sums of the two completions have canonical liminf difference at least \(16-8/3>0\). Exponentially precise values of all individual complete offset correlations, even with exact short native scalar traces and determinant, cannot force the correct total when the entire calendar family is coherently summed. Since both perturbations are \(o(N^{-1/2})\), the additional square-energy continuity conclusion of TRACE-2061 also applies in its own stated scope: summing absolute squared errors, unlike evaluating the full scalar coherent sum, is compatible with this discrepancy.

This separates a new genuinely stable component of the deterministic program from its missing phase-sensitive part. The scalar projector gaps are properties of a fixed literal matrix, not assumptions of an ensemble; nevertheless their operator-norm stability makes them insufficient on their own at microscopic spectral resolution. The unpowered native pin requires a dynamical phase constraint sensitive to the complete coherent sum even under the near-microscopic operator changes in (1). This obstruction does not rule out a proof using the exact literal Hamiltonian, exact numerical action, or additional sharper phase-level information. No alternative passive operator here is claimed to quantize that literal Hamiltonian, and no implication for the unknown geometric -4/3 residue is drawn.
