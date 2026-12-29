# A winding transition for the true W6 path: theta bridges, free motion and microscopic tie-down

Use the original zero-characteristic odd map, literal fixed coupling, primitive rooted W6 orbit coefficient \(\beta\), \(N<m<2N\), \(\theta=\arg(\beta)/(2\pi)\), \(R=(\log|\beta|,S_m f)\), \(g=(-\log J^u F/2,f)\), and \(\mathbb P_\alpha\propto e^{\alpha\cdot R}\) as in the superlinear angular/polynomial joint companion. The dimension \(d\) is fixed; the secondary physical observables \(f\) are fixed real trigonometric polynomials; the periodic means of \(g\) affinely span \(\mathbb R^d\), including the scalar genuine modulus case. Use the same compact real tilt range and the small surrounding open pressure neighborhood of that companion. At the real tilt \(\beta_0\) put \(x=\nabla p(\beta_0)\), \(\Sigma=\nabla^2p(\beta_0)>0\), and linearly interpolate the actual centered orbit path
\[
 Y_m(j/m)=(S_jg-jx)/\sqrt m .
\]
There is a fixed \(\eta>0\) for which the following results hold, with \(M=\lfloor N^{1+\eta}\rfloor,\ H=\lfloor m^\eta\rfloor\). Throughout, independently restrict the *true* angle to any moving arc \(I_m\) with \(M|I_m|\to\infty\), or use any nonnegative mean-one trigonometric angle detector of degree \(\le M\) (in particular, no restriction). All path convergence is in the uniform topology.

**1. Unwrapped tie-down.** Take \(\beta_0=\alpha+t\) as in the local-deviation theorem, a fixed bounded positive-volume Jordan set \(J\subset\mathbb R^d\), \(m^{-\eta}\le\delta_m\to0\), and \(y_m/\sqrt m\to v\). Under the true \(\alpha\)-law on \(R-mx\in y_m+\delta_mJ\),
\[
 \left(Y_m,\frac{R-mx-y_m}{\delta_m}\right)
   \ \Longrightarrow\ \big(B_\Sigma^0(s)+sv,\ U_J\big).              \tag{1}
\]
Here \(U_J\) is uniform volume on \(J\), independent of the bridge; the bridge component has covariance \((\min(s,t')-st')\Sigma\). In particular this is a functional law at an actual possibly ballistic deviation with *shrinking unscaled* terminal resolution, not just an endpoint local limit.

**2. Wrapped transition.** Now take \(\beta_0=\alpha\). For real \(b_m\in\mathbb R^d\), \(|b_m|\le m^\eta\), let
\[
 W_m=b_m\cdot(R-mx)\pmod1 .
\]
Centering is optional: translate the selected arc by the known \(b_m\cdot mx\) to use the uncentered true record. Restrict \(W_m\) to an arc \(A_m\) with \(H|A_m|\to\infty\).
* If \(\sqrt m\,|b_m|\to\infty\), the conditional path tends to **free** Brownian motion \(B_\Sigma\), even if \(b_m\to0\). The rescaled positions in the two sharp arcs are independent uniforms on \([0,1]\), independent of the limiting path. For a full circle fix any origin for this coordinate; for a smooth angular detector only the radial relative-position conclusion is asserted.
* If \(\sqrt m\,b_m\to l\ne0\) and \(A_m\) shrinks to \(u\in\mathbb T\), the path tends instead to a **theta mixture of projected Gaussian bridges**. With \(a=\Sigma l,\ \sigma^2=l^T\Sigma l\), pick \(n\in\mathbb Z\) with weights
\[
 \frac{\exp[-(u+n)^2/(2\sigma^2)]}
 {\sum_{j\in\mathbb Z}\exp[-(u+j)^2/(2\sigma^2)]}.
                                                                    \tag{2}
\]
For this formula take any real lift of \(u\); changing it only relabels \(n\). Given \(n\), the path is Gaussian with mean \(s a(u+n)/\sigma^2\) and covariance
\[
 K(s,t')=\min(s,t')\Sigma-st'aa^T/\sigma^2 .                        \tag{3}
\]
The two within-arc relative positions (where sharp arcs are used) are independent uniforms, independent of this mixed path. On a nonshrinking arc tending to \(A\) in endpoints and length, the limiting result is \( (B_\Sigma,l\cdot B_\Sigma(1)\bmod1)\) conditioned on \(l\cdot B_\Sigma(1)\bmod1\in A\): the within-radial-arc distribution need not be uniform. The relative sharp-angle coordinate is still independent uniform. For \(\sqrt m\,|b_m|\to0\) no off-center thin-cell law is claimed.
The ordinary free motion, the critical winding bridge, and the unwrapped pinned bridge are different laws of one *deterministic true orbit counting experiment*. They are not independent-noise replacements or statements about Sine statistics.

## 1. Characteristic tests for a time-inhomogeneous periodic word

Let \(\ell_j/m\to\rho_j>0\) be a fixed finite partition, \(\sum_j\ell_j=m\), and let \(v_j\in\mathbb R^d\). Denote the centered sums on these successive blocks by \(D_j\). As proved in the earlier actual microcanonical functional bridge, the bare vector \(\widetilde g=(-h_*/2+a_0,f\circ H_0)\) lies in the ordinary Wiener algebra, has the **same full periodic sums** as the physical \(g\), and has all its segment sums within a fixed deterministic constant of the physical ones (bounded Hölder Livšic coboundary). A one-sided future representative \(g^+\) on the mixing finite Markov coding has the same properties. One may use the bare marks for the all-character angular argument and the one-sided marks for the classical transfer argument. These changes do not replace an unscaled absolute record by a bound on a one-segment approximation. The actual *full* record differs from the classical one by \(O(N^{-1})\) in its first coordinate only; positive normalized weights are pointwise \(1+O(N^{-1})\) relative, by the genuine W6 companion.

Here and below reduce \(\eta\) so \(3\eta\) is smaller than the positive mixed-cap exponent and so \(\eta<\min(1/4,1/(8D))\) for the polynomial radial transfer exponent \(D\). At every nonzero angular mode \(0<|k|\le M\) and terminal frequency \(|z|\le C m^{2\eta}\), the mixed estimate (8) of the superlinear companion still holds after multiplying the marked orbit by \(\exp(i\sum_j v_j\cdot D_j/\sqrt m)\) with **bare** blocks. Its extra ordinary-Wiener cost is at most \(\exp(C_v\sqrt m)\) by the isometry of pullback under the bare toral automorphism. More generally the positive weight \(\exp(rD)\) of one centered bare coordinate block of any length \(\ell\le m\) costs at most \(\exp(C_g|r|\ell)\); choose \(r_0>0\) so \(|r|\le r_0\) consumes less than half the fixed exponential margin. All these estimates retain \(O(e^{-c m})\) after summing the polynomially many angular modes and any polynomially many endpoint modes. No comparable Wiener property is assumed for an arbitrary one-sided coboundary.

For zero angular mode start with the classical Gibbs weights and \(g^+\)-blocks. Its normalized centered periodic characteristic at terminal frequency \(z\) and block arguments \(v_j/\sqrt m\) is denoted by \(Q_m(z;v)\). On a fixed small ball, the time-inhomogeneous periodic-transfer calculation of the preceding bridge gives a leading product of eigenvalues at \(z_j=z+v_j/\sqrt m\), with coefficient \(1+O_v(m^{-1/2})\), and error \(O(e^{-cm})\). Indeed in the chronological rank-one product the seam coefficient is
\(\nu_{z_1}(h_{z_k}^{[r]})\prod_{j=2}^k\nu_{z_j}(h_{z_{j-1}})\):
the rank-one eigenfunctions have a Hölder exponent reserve, their length-\(r\) cylinder interpolants converge exponentially in the weaker norm, and all neighboring \(z_j\)'s differ by \(O_v(m^{-1/2})\). Here eigenvalues are normalized by their real pressure and the deterministic linear phase is centered. It follows that
\[
 |Q_m(z;v)|\le C_v(e^{-cm|z|^2}+e^{-cm}),\qquad
 Q_m(w/\sqrt m;v)\to
    \exp\!\left[-\tfrac12\sum_j\rho_j(w+v_j)^T\Sigma(w+v_j)\right]. \tag{4}
\]
The near-zero Gaussian domination uses \(\sum_j\ell_j |z_j|^2\ge m|z|^2/2-C_v\).
Off the small ball and up to \(C m^{2\eta}\) the bound is instead
\[
 |Q_m(z;v)|\le C_v\exp[-c_v m/(2+|z|)^D].                          \tag{5}
\]
For this last assertion take the actual polynomial Ruelle bound of the radial companion (7) for each block at \(z_j\); the scaled Hölder norms with factors \(1+|z_j|\) are uniformly equivalent. Sum the product on representatives of cylinders of length \(r=\lfloor\epsilon m/(2+|z|)^D\rfloor\). Their total norm is at most \(C(k_*/\vartheta)^r\), while the absolute periodic-word distortion relative to the positive periodic partition is \(O((1+|z|)\vartheta^r)\), from agreement of the word and its continuation for \(m+r\) places. Choose \(\epsilon>0\) small. Compact subannuli use the nonlattice gap; the positive masses of imprimitive, boundary, and exceptional codings are exponentially small as in the local companion. These arguments prove (4)--(5) for the actual classical *primitive geometric* periodic characteristic, not just an invariant open system.

## 2. Unwrapped and wrapped finite-dimensional laws

For a fixed Schwartz test \(w\) with smooth compactly supported Fourier transform, invert its rescaling \(w((S_mg-mx-y_m)/\delta_m)\). Formula (5) kills all frequencies outside the small ball up to \(C_w/\delta_m\), even after multiplying the integral by \(m^{d/2}\). On the small ball use \(z=h/\sqrt m\) in (4). With \(\bar v=\sum_j\rho_jv_j\), the normalized limit is
\[
 \frac{m^{d/2}}{\delta_m^d}
  \mathbb E_{\beta_0}\!\left[
    w((R-mx-y_m)/\delta_m)e^{i\sum_j v_j\cdot D_j/\sqrt m}\right]
 \ \longrightarrow\
 \gamma_\Sigma(v)\int w\
 e^{\,i\bar v\cdot v}
 \exp[-(\sum_j\rho_j v_j^T\Sigma v_j-\bar v^T\Sigma\bar v)/2].     \tag{6}
\]
On the right the unindexed \(v\) is the terminal limit \(y_m/\sqrt m\). This follows by shifting the Gaussian Fourier integral by \(\bar v\). The positive classical bound \(C\delta_m^d m^{-d/2}\) on every cube of side \(\delta_m\) controls all local suprema of the rescaled Schwartz function and its derivatives by summation. The pointwise weight error, endpoint displacement \(O(1/(N\delta_m))\) in rescaled coordinates and block-phase changes \(O(m^{-1/2})\) therefore give \(o(1)\) in (6) after the normalization, also in high fixed dimension. The all-character estimate above transfers this to the true nonnegative angular detectors using bare path blocks first; their positive cube bound then transfers bare blocks to the physical ones. Smooth approximation in the sum of local supremum norms, followed by inner/outer Jordan bracketing as in the radial companion, extends (6) to a hard \(J\) and bounded continuous within-\(J\) tests. Exact change to the actual tilt \(\alpha\) multiplies the integrand on the selected set by an endpoint-independent positive prefactor times \(1+O_{t,J}(\delta_m)\). After normalization this proves the factorization in (1) at finitely many times, uniformly over detectors. In particular no \(O(N^{-1})\) *absolute probability* error was put on a ballistic event.

For a wrapped selection write \(P\) for any nonnegative mean-one circle polynomial of degree at most \(H\), \(G\) for its angular analogue of degree at most \(M\). Their Fourier coefficients have modulus at most one. For each radial mode \(j\), use \(z=2\pi j b_m\); remove all nonzero angular modes by the mixed estimate with bare block tests. In the zero angular coefficient, replacing the true record, weights and bare prefix marks by the classical one-sided ones costs
\[
 C_v[(1+|j b_m|)/N+m^{-1/2}]
\]
per mode; the errors summed to \(H\) are \(o(1)\). The physical-to-bare path change itself can instead be charged once against the positive \(GP\) mass, shown bounded by the same argument with all \(v_j=0\). The deterministic centering is the same at every step.

If \(\sqrt m\,b_m\to l\ne0\), set
\[
 K_{\mathbf v,l}(u)=\sum_{n\in\mathbb Z} e^{-2\pi i n u}
     \exp[-\tfrac12\sum_j\rho_j(v_j+2\pi n l)^T\Sigma(v_j+2\pi n l)] .
                                                                    \tag{7}
\]
For \(\mathbf v=0\) this is the strictly positive, unit-integral wrapped Gaussian density (2), normalized by \(1/\sqrt{2\pi\sigma^2}\) before periodic summation. The Fourier series of all these kernels converge absolutely and uniformly by Gaussian decay. Uniformly in \(G,P\),
\[
 \mathbb E_\alpha[G(\theta)P(W_m)e^{i\sum_j v_j\cdot D_j/\sqrt m}]
    =\int_{\mathbb T}P(u)K_{\mathbf v,l}(u)\,du+o(1).                \tag{8}
\]
Indeed each fixed mode converges by (4). The remaining low-band classical modes are at most \(C_v e^{-c n^2m|b_m|^2}+C_v e^{-cm}\), a summable Gaussian tail since \(\liminf_m\sqrt m|b_m|>0\); higher modes obey (5), exponentially small after summing up to \(H\). Thus the sum of errors versus the coefficients in (7) tends to zero, independently of \(P\). If \(\sqrt m\,|b_m|\to\infty\), the same proof removes *every* nonzero mode by the low-band Gaussian sum and (5), and (8) holds with
\(K_{\mathbf v,\infty}\equiv\exp[-\sum_j\rho_j v_j^T\Sigma v_j/2]\), the characteristic function of the free increments. This range includes \(b_m\to0\) with \(\sqrt m|b_m|\to\infty\), as well as polynomially increasing record frequencies.

The coefficients of (7) are exactly the joint characteristic tests of the increments of \(B_\Sigma\) and the circle harmonics of \(l\cdot B_\Sigma(1)\). Equivalently disintegrate over the ordinary scalar normal endpoint \(l\cdot B_\Sigma(1)\), of variance \(\sigma^2\). Its conditional joint Gaussian law at endpoint \(u+n\) has mean and covariance (3), by subtracting \(s a(l\cdot B_\Sigma(1))/\sigma^2\) from \(B_\Sigma(s)\); the remaining process is independent of that endpoint. Its pooled Gaussian density over integer translates gives (2). This explains why conditioning on a single scalar projection does **not** pin every terminal direction if \(d>1\).

## 3. Sharp two-coordinate selection

Equation (8) implies the following absolute statement for every bounded finite-dimensional characteristic test \(F=e^{i\sum v_j\cdot D_j/\sqrt m}\) and every pair of arcs, including arcs too small for a relative claim:
\[
 \mathbb E_\alpha[{\bf1}_{I}(\theta){\bf1}_A(W_m)F]
  = |I|\int_A K_{\mathbf v}(u)\,du +o(1)|I||A|
       +O_v((|A|+H^{-1})/M+|I|/H).                                 \tag{9}
\]
Here \(K_{\mathbf v}\) is the appropriate kernel in (8); its limit and the \(o(1)\) refer to the chosen critical or supercritical sequence. To verify the hard errors, a nonnegative circle polynomial majorizing any interval \(E\) of integral at most \(C(|E|+1/L)\) is obtained by convolving the interval enlarged by \(1/L\) with a positive degree-\(L\) Fejér kernel and dividing by its mass in \([-1/L,1/L]\). This mass is uniformly bounded below. The positive case of (8) therefore bounds every rectangle by \(C(|I|+1/M)(|A|+1/H)\); it also bounds any normalized angular detector times a radial interval by \(C(|A|+1/H)\). Replace both interval indicators by their convolution with normalized squared Fejér kernels of respective bandwidths \(M,H\) (take original Fejér kernels of half those degrees). The absolute smoothing error for the first coordinate in the original sharp radial event is \(O((|A|+1/H)/M)\), by summing cubically decreasing shells of width \(1/M\) near each angular endpoint. For the second coordinate the smoothed positive angular test has integral \(|I|\), giving \(O(|I|/H)\) by the radial shells. The boundedness of \(F\) makes the same estimates valid with it inserted. Apply (8) to the normalized smoothly convolved tests. Convolution on the right of (8) changes the continuous limiting \(K_{\mathbf v}\) in supremum norm by \(o(1)\), and hence its arc integral by \(o(1)|A|\). This proves (9). With only \(G\), skip the angular error. The positive denominator in (9) is comparable to \(|I||A|\) under the two separate width hypotheses since \(K_{\mathbf 0}>0\) on the whole circle. Relative subarcs of fixed positive fractions obey the same limits. This proves within-arc and path finite-dimensional assertions, including the distinction between shrinking and nonshrinking critical radial arcs. For (1), the corresponding one-angular-coordinate shell proof uses (6) and the positive scaled end-event bound, just as in the preceding bridge, and gives cost \(O(\delta_m^d m^{-d/2}/M)\) under \(\beta_0\) before exact change of tilt.

## 4. Tightness without loss of a thin-cell mass

The previous bounded-error geometric cut only preserves a *fixed* terminal cube. It can erase a shrinking one. We prove instead a long complementary-block Fourier bound. For \(1\le\ell\le m/2\), let \(D\) be any centered single-coordinate sum on a consecutive segment with this length, in one-sided coordinates for the moment. For \(|r|\le r_0\) there is a uniform constant such that for every \(z\) in the preceding frequency range,
\[
 \left|\mathbb E_{\beta_0}^{\rm cl}
       [e^{rD+i z\cdot(S_mg-mx)}]\right|
 \le C e^{C\ell r^2}
 \begin{cases}
 e^{-cm|z|^2}+e^{-cm},& |z|\le c_0,\\
 \exp[-c m/(2+|z|)^{D_*}],& c_0\le|z|\le C_0m^{2\eta}.
 \end{cases}                                                       \tag{10}
\]
Here \(D_*=D_{\rm radial}\) is the fixed exponent of (5), unrelated to the segment sum \(D\).

Here are details, since (10) is needed with no extra polynomial prefactor in the small-frequency peak. Re-root at the real-tilted segment boundary. Divide the two chronological transfer blocks by their real pressures: the long block has parameter \(\beta_0\), length \(m-\ell\), and the other has parameter \(\beta_0+r e_i\), length \(\ell\). The factor extracted relative to the normalized original Gibbs weights and centering is at most
\(\exp(\ell[p(\beta_0+r e_i)-p(\beta_0)-r x_i])\le\exp(C\ell r^2)\).
Use the unconjugated-by-Perron-function transfer, divided by its real leading eigenvalue, in the chronological product: its powers are conjugate by bounded positive Hölder multiplication to the unital ones, with uniform constants on the slightly enlarged compact tilt set. Thus the short block at any length has bounded scaled Hölder operator norm by the radial companion's Lasota--Yorke inequality and sup norm contraction in the unital gauge. The positive real piecewise periodic partition, after both pressure divisions, is bounded by a constant: in the one-sided coding sum cylinder weights of the two allowed subwords, compare each by uniform real bounded distortion with its Gibbs cylinder mass times its corresponding exponential pressure, and then sum over all two subwords. The positive piecewise boundary and proper-repetition errors are exponentially small even after normalization: they were already exponentially small at \(\beta_0\), and bounded real marks and changes of pressure cost \(e^{C r_0m}\); decrease \(r_0\) once.

For \(|z|\le c_0\) insert the normalized long block as a leading rank-one plus \(O(\rho^{m-\ell})\), acting *after* the short block in the representative-cylinder trace. With \(h_z,\nu_z\) from the long block the leading seam factor is now
\(\nu_z(T_{\rm short}^{\ell}h_z^{[k]})\), bounded uniformly by the preceding short-block estimate and the exponent reserve on \(h_z\); it need not tend to one. With cylinder length \(k=\lfloor\epsilon m\rfloor\) the nonleading sum and the periodic-word distortion are exponentially small, as in §1. The modulus of the long leading eigenvalue contributes \(e^{-c(m-\ell)|z|^2}\). In the high band just apply (7) of the radial companion to the long block, keep the short block bounded in the scaled norm, and use \(k=\lfloor\epsilon m/(2+|z|)^{D_*}\rfloor\) as in (5). This proves (10) uniformly even for \(\ell=1\) and arbitrary allowed start date. Invariance of the positive full-period record under cyclic changes of root justifies the cut at the specified date.

Invert a nonnegative bandlimited Schwartz majorant of a cube of side \(\delta_m\), at arbitrary translate. Its Fourier transform is \(O(\delta_m^d)\), supported in \(|z|\le C/\delta_m\). Integrating (10) gives
\[
 \mathbb E_{\beta_0}^{\rm cl}[e^{rD}{\bf1}_{y+\delta_m[0,1]^d}
                  (S_mg-mx)]
      \le C\delta_m^d m^{-d/2} e^{C\ell r^2}.                        \tag{11}
\]
The true positive weights and the \(O(N^{-1})=o(\delta_m)\) full-record displacement transfer this bound by a finite union of enlarged cubes. Bounded-ratio positive comparisons replace the one-sided segment by the bare or physical one. To add the angular detector, first majorize the true cube by a rescaled positive bandlimited Schwartz test. Its zero angular mode obeys (11) by summing rescaled cube suprema; all its nonzero modes are exponentially small after the bare \(e^{rD}\) switch of §1. This proves (11) for any \(G\). A sharp angular arc has the additional factor \(C(|I|+1/M)\) by its positive polynomial majorant. Normalize by (6) and the angular width, and use the exact true positive tilt on \(y_m+\delta_mJ\), where variation of its remaining endpoint factor is bounded. A finite cover of \(J\) by rescaled unit cubes suffices. This gives
\(\mathbb E[e^{rD_{\rm phys}}\mid \hbox{unwrapped selections}]\le C e^{C\ell r^2}\).

For the wrapped selections the parallel estimate is
\[
 \mathbb E_\alpha[e^{rD_{\rm phys}}G(\theta)P(W_m)]\le C e^{C\ell r^2}.
                                                                    \tag{12}
\]
To see this first use the bounded positive prefix-cohomology comparison to replace the physical segment by the bare one; expand \(G,P\) and remove all nonzero angular harmonics with the real bare marks. What remains before expanding its radial harmonics is **positive**, \(e^{rD_{\rm bare}}P(W_m)\), so bound the segment by \(C e^{rD^+}\) there. This avoids making an additive complex coboundary replacement at microscopic probability. Expand \(P\); actual positive \(\alpha\)-weights and true terminal coordinate can now be swapped for classical values in each mode with error \(C(1+|j b_m|)e^{C\ell r^2}/N\), since the unconditional positive real marked expectation obeys (10) at zero. Sum these errors, the Gaussian small-band bound in (10), and the high-band bound: \(\sum_{j\ge1}e^{-c m j^2|b_m|^2}\le C\) as \(\liminf \sqrt m|b_m|>0\). This proves (12), also for negative \(r\). On the one-sided symbolic coding where there are multiple codings of a boundary point, either take the upper sum over all its codings in the positive comparison before the radial expansion (the exceptional positive marked mass is exponentially small), or remove the boundary first and restore it using the same positive bound. By the positive interval majorants the numerator for sharp \(I,A\) costs at most \(C e^{C\ell r^2}(|I|+1/M)(|A|+1/H)\); (9) divides out both small factors with separate width conditions. The resulting conditional moment bound is the same as for the unwrapped event.

Finally Markov's inequality at both signs of \(r\), optimized up to \(r_0\), gives the conditional tail
\(C\exp[-c\min(a^2/\ell,a)]\) for \(|D_{\rm phys}|>a\), hence a fourth moment at most \(C\ell^2\). Segments longer than \(m/2\) split into at most three. For interpolation increments on intervals of length \(\Delta\ge1/m\) this yields \(C\Delta^2\) on the normalized fourth moment; for smaller intervals use the deterministic slope \(C\sqrt m\) and \(m^2\Delta^4\le\Delta^2\). Kolmogorov tightness on continuous paths combined with (6)--(9) proves both functional convergence statements and the asserted joint laws. No division of unconditional tightness by a vanishing event probability occurs.

**Provenance and boundary.** TRACE2235 and TRACE2242 provide earlier true wrapped-level-two/trajectory large and moderate deviations. The earlier unwrapped functional bridge treats a fixed-width terminal test, and the polynomial joint companion gives terminal shrinking-window and superlinear angular/radial rectangle laws without the trajectory. The new conclusions here are the functional *critical winding transition*, its explicit integer-mixture law and the microscopic joint tightness from the time-inhomogeneous long-block estimate (10). The mixed angular bound uses the superlinear companion with its explicit acknowledgment of TRACE629; the radial polynomial Ruelle estimate is the connected-temporal-rectangle companion. These results concern true positive counts of primitive periodic roots and can be evaluated on their continuous cyclic path quotients, but do not evaluate the complete native signed orbit sum, give the Heisenberg plateau, or reach a radial multiplier \(b_m=N\).
