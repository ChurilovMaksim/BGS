# Exact weighted scalar parity reduction to relative microscopic pair counts

**Companion to BGS-TRACE-1785.** Exact scalar kernel, Stieltjes and determinant phase companion prerequisite; §4 selected-before-smoothing requires probability or uniformly bounded-TV weights, explicit original/revision receipts archived. No scalar cancellation.

**Trace-sensitive route, not a proof of cancellation.** At the literal physical coupling on the \(41\)-power tower let \(U=B(0)\), \(U_y=B(y)\) for the actual half point \(y=(1/2,0)\), fixed by the native base cat. The exact odd-winding residual after the previously proved signed rational/arbitrary-word/old-blank deletions has ordinary trace exactly the half-character intensity difference divided by two, up to \(O_D(N^{-D})\) at each canonical clock. The operator obstruction shows the natural signed odd operator need not be norm-small. The scalar mechanism below depends solely on a **signed difference** of microscopic pair-gap counts or a relative determinant phase, not on small operator norm or on positive tightness of either half-character spectrum separately. It supplies explicit exact targets and an unconditional harmless-tail reduction; the needed relative scalar estimate is not established by the current inputs.

## 1. Exact continuous kernel for the discrete squared-tent time test

Use the original canonical weight
\[
  w(s)=16(1-4|s-3/2|)_+^2,\qquad
  V_N(U)=N^{-2}\sum_{m\ge1} w(m/N)|\operatorname{Tr}U^m|^2 .
\]
Write eigenphases of U and \(U_y\) as \(\theta_j,\phi_j\) modulo 1 with repetitions, and define the even finite signed difference measure \(\nu_N\) on the centered microscopic circle of length N by
\[
 \nu_N=\frac1N\left[
       \sum_{j,k}\delta_{N[\theta_j-\theta_k]_{\rm cent}}-
       \sum_{j,k}\delta_{N[\phi_j-\phi_k]_{\rm cent}}\right].
\]
Its total mass is exactly zero and its total variation at most \(2N\). At the antipodal centered endpoint there is a harmless asymmetric representative choice; all kernels used are even or N-periodic and the pushforward by absolute value is unambiguous. No assumption of simple spectrum, common diagonal rank, or any microscopic counting bound is needed.

Set
\[
 f_N(x)=\frac1N\sum_{m\in\mathbb Z} w(m/N)e^{2\pi i m x/N}.
\]
It is N-periodic; only the positive canonical band contributes. The exact finite character trace identity yields
\[
  V_N(U)-V_N(U_y)=\int f_N(x)\,d\nu_N(x).
\]
Since \(\nu_N\) is even on the microscopic circle, the real part is sufficient.

The continuous Fourier transform with the same positive sign is explicit. Write \(s=3/2+u\) and integrate the quadratic on \(0\le u\le1/4\) twice by parts, using the zero boundary value and derivative at \(1/4\). This gives
\[
 \widehat w_+(x)=e^{3\pi i x}K(x),\qquad
 K(x)=\begin{cases}
  \dfrac{64}{\pi^2 x^2}
       \left(1-\dfrac{\sin(\pi x/2)}{\pi x/2}\right),&x\ne0,\\[6pt]
       8/3,&x=0 .
 \end{cases}
\]
For example, the direct cosine integral is \(32\int_0^{1/4}(1-4u)^2\cos(2\pi x u)\,du=256/(2\pi x)^2-1024\sin(2\pi x/4)/(2\pi x)^3\). The limit at zero is the actual area of w. Let \(g(x)=K(x)\cos(3\pi x)\). Both \(\widehat w_+\) and g decay \(O((1+x^2)^{-1})\), and \(|g'(x)|\le C(1+x^2)^{-1}\) as well (near zero analytic cancellation of the removable singularity; outside a fixed interval differentiate the explicit formula). The factor \(1-\sin u/u\ge0\), but g is signed; neither g nor the spectral difference is replaced by a positive measure.

The discrete kernel is **exactly** its absolutely convergent periodization:
\[
 f_N(x)=\sum_{l\in\mathbb Z}\widehat w_+(x+lN).
\]
For completeness, this follows by computing the Fourier coefficient of the N-periodic right side against \(e^{-2\pi i m x/N}\) over one period: absolute integrability allows joining all intervals, and Fourier inversion of the compact continuous w gives \(w(m/N)/N\). The RHS is continuous by uniform tail convergence and agrees with the finite Fourier polynomial on every coefficient, so equality follows. On the centered interval \([-N/2,N/2]\), all l≠0 tails sum to \(O(N^{-2})\), uniformly; hence their integrated contribution against \(\nu_N\) is \(O(N^{-1})\) even though its variation grows. A first-order Riemann sum error alone would not have sufficed at that normalization. We obtain the exact controlled reduction
\[
             V_N(U)-V_N(U_y)=\int g(x)d\nu_N(x)+O(N^{-1}).       \tag{1}
\]

## 2. A signed local cumulative criterion without individual positive tightness

Let \(C_N(r)=\nu_N([-r,r])\) on \(0\le r\le N/2\), including the exact atom at zero in each half-character gap distribution. If eigenvalue-1 multiplicities in both adjoints agree, this atom cancels, but the formulas below need no such assumption. By \(\|\nu_N\|_{\rm TV}\le2N\), for any \(1\ll R_N<N/2\) the discarded far tail in (1) is bounded by \(C N/R_N^2\). On the inner interval use the pushforward of \(\nu_N\) by |x|; finite Stieltjes integration (or the elementary identity \(g(x)=g(R_N)-\int_x^{R_N}g'(r)dr\) and interchange of finite sums) gives
\[
 \int_{[-R_N,R_N]} g(x)d\nu_N(x)
   =g(R_N) C_N(R_N)-\int_0^{R_N}g'(r)C_N(r)dr.
\]
At r=0 this correctly includes any point mass (there is no missing subtraction of \(g(0)C_N(0)\)). Thus
\[
 \boxed{\quad V_N(U)-V_N(U_y)
       =-\int_0^{R_N}g'(r)C_N(r)dr
           +O(N/R_N^2+N^{-1}). \quad}                         \tag{2}
\]
Choose for example \(R_N=N^{1/2+\eta}\) for any fixed \(0<\eta<1/2\). This is an unconditional o(1) removal of the far signed tail with actual finite normalized traces; no microscopic positive tightness is required for it. It does *not* isolate a fixed or logarithmic microscopic radius; without additional pair-count control the trivial total mass genuinely costs \(N\) in the tail bound.

One concrete **sufficient trace-sensitive mechanism** for the weighted signed parity cancellation is therefore
\[
         \int_0^{R_N}\frac{|C_N(r)|}{1+r^2}\,dr\longrightarrow0. \tag{3}
\]
Here \(C_N\) compares only the two actual half-character pair counts, not either count separately. They may both be large and have a small difference. This is different from positive tightness, and an operator-norm lower of the odd parity matrix places no constraint on it (even two unitarily conjugate but norm-separated operator powers have exactly equal scalar spectral pair traces). The exact weaker criterion is convergence to zero of the single oscillatory integral in (2), allowing further sign cancellations. For the actual pinned canonical odd winding complement with any of the proved whole signed deletion unions, its weighted scalar value is \(\frac12(V_N(U)-V_N(U_y))+o(1)\), by exact half-character inversion and the uniform signed error summed over O(N) clocks with total normalization \(N^{-2}\). Thus (2)–(3) apply precisely to that remaining actual scalar parity obstruction.

## 3. Equivalent relative determinant-phase test and its limitation

A second exact, trace-sensitive version uses a fixed radial \(a>0\). Put \(Q=\mathrm{Ad}(U)\), \(H=\mathfrak D_y^*\mathrm{Ad}(U_y)\mathfrak D_y\) as in the actual half operator lift. Their ordinary traces of powers are real. Define the analytic log ratio on the open unit disk with branch zero at the origin,
\[
   \Lambda_N(z)=\log\det(I-zQ)-\log\det(I-zH)
      =-\sum_{m\ge1}\frac{z^m}{m}
             (\operatorname{Tr}Q^m-\operatorname{Tr}H^m).
\]
The series is absolute inside the disk; no determinant zeros occur there and no choice of projective spectral phase of U is relevant. Let \(r_N=e^{-a/N}\) and
\[
  h_{a,N}(x)=\frac1N\sum_{m\ge1}
         w(m/N)e^{a m/N}\cos(2\pi m x/N).
\]
Both functions evaluated on \(z=r_N e^{2\pi i x/N}\) are N-periodic in x. Orthogonality of sine modes over one period gives the exact identity
\[
 \boxed{\quad
 V_N(U)-V_N(U_y)
   =\frac1{\pi N}\int_{-N/2}^{N/2}
          \Im\Lambda_N(r_Ne^{2\pi i x/N})\,h_{a,N}'(x)\,dx .
 \quad}                                                       \tag{4}
\]
Indeed \(\Im\Lambda_N=-\sum r_N^m\Delta t_m\sin(2\pi m x/N)/m\), \(h'=-\sum(2\pi m/N^2) w(m/N)r_N^{-m}\sin(2\pi m x/N)\), and a matching sine product integrates to N/2. Their product integral is exactly \((\pi/N)\sum w(m/N)\Delta t_m\). The stationary terms cancel if multiplicities agree; no arbitrary scalar branch can change (4), since it was fixed analytically at zero. Also any identical additive constant phase in the integrand would vanish against the derivative of this periodic test.

The same discrete summation-by-parts or Poisson argument for the compact function \(s\mapsto2\pi s\,w(s)e^{as}\) shows
\(|h_{a,N}'(x)|\le C_a/(1+x^2)\) for centered \(|x|\le N/2\), uniformly N (its continuous transform decays x^-2 by its finite second derivative measure, and aliases contribute \(O(N^{-2})\)). Therefore a sufficient alternative scalar cancellation mechanism is
\[
       \frac1N\int_{-N/2}^{N/2}
          \frac{|\Im\Lambda_N(r_Ne^{2\pi i x/N})|}{1+x^2}\,dx
                                     \longrightarrow0.         \tag{5}
\]
This test is of a **relative determinant phase**, not of the trace norm of a difference of resolvents; large common poles or operator-valued coherent discrepancies need not enlarge it. It is an exact weighted phase mechanism with an absolute coefficient/normalization, not a presumed statistical independence of windings. In particular known whole-operator obstruction does not rule out (5). But trivial individual determinant phase bounds are only \(O(N^2)\), since each \(\log(1-z e^{i\theta})\) has bounded imaginary part at |z|<1 and each adjoint has N² eigenvalues. Those bounds inserted in (5) permit O(N) and prove no cancellation. Existing unweighted joint holonomy/gauge estimates and the signed shadow deletion do not give a new bound on this relative determinant **phase** or on the relative count \(C_N\) in (3). Obtaining one of those genuinely signed scalar estimates remains an additional analytic problem.

## 4. Why coarse characteristic smoothing cannot substitute for (3) or (5)

The current Fourier deletion and individual winding coefficient bounds do yield an actual **smoothed** parity cancellation, but this operation is insufficient for the pin. At canonical clocks choose any normalized character weight whose Fourier ℓ¹ norm is ≤\(\exp(c' m/\log^2 N)\) with \(c'\) sufficiently small relative to the all-character uniform individual bound (TRACE1700/all-character Gram). Convolve the true squared-trace field by that weight. Apart from its zero Fourier coefficient (1+o(1) by the existing unmarked mean law), all its other contributions are \(O(N^C e^{-c''m/\log^2N})\). Thus the smoothed fields at zero and the half characteristic are both 1+o(1) uniformly in m, so their smoothed scalar canonical parity difference tends to zero. This statement remains true if one first removes the already controlled signed selectors and the convolution uses a normalized probability weight (or uniformly bounded total-variation weights), because their complete signed deletion error is uniform inverse-power small on the character field. No selected-before-smoothing assertion for arbitrary signed weights with large total variation follows from the Fourier ℓ¹ bound alone. However the same smoothing yields a **total normalized canonical energy** \(N^{-2}\sum_m w(m/N)(1+o(1))=O(1/N)\), not the desired \(8/3\). The phase-coherent residual removed by that smoothing is exactly what must be handled at the actual pin. There is no proof that these smoothed fields approximate the pointwise intensity at either pin, and no positive Fourier or mere norm argument can supply that without contradicting the already known scale separation/data comparators. In particular smoothing the parity difference is not a trace-sensitive substitute for (3) or (5).

**Summary of what is genuinely established:** exact scalar kernel and alias removal; unconditional \(R_N/\sqrt N\to\infty\) far-tail deletion; signed relative gap and determinant-phase sufficient criteria that are not contradicted by operator lower; and a precise failure of the available coarse characteristic averaging to evaluate the canonical pin. The missing relative signed estimates are explicit. No weighted scalar parity cancellation at the true literal fixed kick and no BGS limit is claimed.
