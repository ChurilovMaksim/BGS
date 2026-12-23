# Same-sign sharp one-impulse primitive pairs dephase at the fixed pin

**Claim:** BGS-TRACE-1136.

## Statement and boundary

Use the original zero-character fixed map at \(\tau=10^{-80}\), odd \(N=41^n\), and the TRACE-765 actual corrected periodic-orbit coefficient
\[
 c_{N,m}(x)=a_m(x)\,e(NA_m(x))\,e^{B_m(x)/N},\qquad
 a_m(x)=|\det(I-DF^m(x))|^{-1/2},\qquad e(u)=e^{2\pi i u}.
\]
The common one-step unitary calibration is included in \(A_m\). \(B_m\) is purely imaginary on the actual cyclic fibre. Every factor is invariant under cyclic re-rooting. On the primitive-root set, replacing \(a_m\) by \(\Lambda_m^{-1/2}\) in this result changes the answer by exponentially small error.

Use the same literal one-impulse displacement, independently re-rooted Boolean pairs, and physical sharp seven-strip position labels of TRACE-801 (including its optional \(O(N^{-1})\) cut shifts). In bare coordinates \(G_m=\operatorname{Fix}L^m\) and
\[
 v_m=(I-L^m)^{-1}e_2\bmod\mathbb Z^2,\quad e_2=(0,1).
\]
The unrooted pair has a presentation \(x,\ x+L^{-i}v_m\); allow arbitrary independent target re-root \(L^{-s}\) and compare the sharp words at the witnessing alignment. Keep distinct primitive geometric orbits whose cyclic words are different, and demand exactly one differing symbol in the aligned words. Let \(\mathcal Q_{N,m}\) be the Boolean set, counted once even if there are multiple eligible witnesses. Then for the original canonical weight \(w\),
\[
 \boxed{
 N^{-2}\sum_m w(m/N)\sum_{(x,y)\in \mathcal Q_{N,m}}
       c_{N,m}(Hx)c_{N,m}(Hy)=O(N^{-\eta})=o(1)
 }\tag{1}
\]
for some fixed \(\eta>0\). Here \(H\) is the original bare-to-physical conjugacy. The same proof allows any bounded Boolean predicate in the observed above/below-cut discrepancy pattern, provided its value is unchanged by deleting all-zero outer sites; for repositioned roots carry the predicate with the pulse.

This is a **same-sign** sector of the square of the true corrected primitive sum. It is not the selected opposite-sign \(\overline c_x c_y\) sector of TRACE-801; there the nonzero global action harmonic used below vanishes. It gives no estimate of the complete square, no spatially arbitrary near-diagonal masks, and no advance to the unweighted \(\frac83\) limit. The current proof is for the explicit corrected, actual-phase coefficients, not a transfer of an arbitrary orbitwise error from those coefficients to older exact coherent \(\beta\).

## A. Quantitative \(C^{1,.9}\) graph construction at the same one-pulse offset

Use the adapted frame, constants, and characteristic bounds of the literal homoclinic calculation W4–W8 ([physical homoclinic weights](physical_homoclinic_weights.md)). Put \(\delta=10^9\tau\); the entries of \(DF\) and the inverse map in that frame are \(O(\delta)\)-close to the constant bare maps in the fixed \(C^2\) derivative norms used there, and first derivative norms are below 6. The unstable slope transformation is
\[
 {\cal G}v(x)=\frac{c(y)+d(y)v(y)}{a(y)+b(y)v(y)},\qquad y=F^{-1}x .
\]
Use the maximum of the sup norm, derivative sup norm, and derivative Hölder seminorm with exponent \(\alpha=.9\) (the same fixed adapted metrics as W5). To compare two graphs write their difference as
\[
 ({\cal G}v-{\cal G}w)(x)
  =(v-w)(F^{-1}x)\int_0^1
             [a(y)+b(y)(w(y)+t(v(y)-w(y)))]^{-2}dt.
\]
The formula follows from \(\det DF=1\). With the \(C^{1,\alpha}\) graph ball of radius \(10^9\delta\), the bracket multiplier differs from \(\lambda^{-2}\), in that very norm, by \(C\delta\); absolute derivative and Hölder estimates for products/reciprocals use denominator \(>5\), and all nonconstant entries and the second derivative of \(F^{-1}\) are \(O(\delta)\). Explicitly composition at the constant-map part has norm bounded by \(\max(1,6,6^{1+\alpha})+C\delta\): the highest derivative Hölder term is \(6^{1+\alpha}[D(v-w)]_\alpha\), and the other term is \(\|D(v-w)\|_\infty[DF^{-1}]_\alpha=O(\delta)\|D(v-w)\|_\infty\). The W5 elementary product estimates (using \([h]_{.9}\le C\|Dh\|_\infty\) for the bounded derivative coefficients on the fixed torus) give the same perturbative bound with the ample ceiling \(10^{25}\delta\). In particular \(\lambda^{-2}6^{1.9}<.89\) and the total Lipschitz bound is \(<.9\) at the literal pin. The forcing norm is \(<10^6\delta\) by the same coefficient estimates, so the ball is invariant. The inverse-time graph gives the stable case in interchanged eigencoordinates. This upgrade is bundle regularity, not \(C^1\) regularity of \(H\).

The W6 leaf graph on the bounded segment and its dependence on its center now lie in \(C^{1,\alpha}\): differentiate the fixed-interval ODE in endpoint and initial data and use the Hölder bound on the derivative of the slope field. The derivative in the scalar intersection equation remains separated from zero. Its implicit solution and \(\int_0^1 Q_s(x)\,ds\) are in the same class. It follows that the one-pulse leading action-difference lift can be written
\[
 B_0(q,p)=q+b_0(q,p),\qquad b_0\in C^{1,.9}(\mathbb T^2),
\]
and the exact homoclinic map \(\Psi=H\circ R_{v_\infty}\circ H^{-1}\) is \(C^{1,.9}\), where \(v_\infty=P_s e_2\bmod\mathbb Z^2\). Its Jacobian \(J_\Psi\) is positive and \(\sqrt{J_\Psi}\in C^{.9}\). These are the same W6–W8 equations for the literal offset, simply in the stated stronger Hölder norm. No uniform \(C^{1,.9}\) assertion about all time-conjugates or an arbitrary number of pulse offsets is used.

For the time-conjugated partner \(\Psi_t=F^t\Psi F^{-t}\), only a uniform **bi-Lipschitz** bound is needed. It follows without estimating \(DF^t\) by \(6^{|t|}\). The conjugacy description shows that \(\Psi\) preserves the stable and unstable foliations, hence its derivative maps their lines into the corresponding lines at the image. Along a normalized unstable line, the derivative of \(F^t\Psi F^{-t}\) has the multiplier of \(D\Psi\) times the ratio of \(J^u F^t\) on the paired starting points (with inverse-time formula when \(t<0\)); the stable line is analogous. After logs the ratio is a sum of Hölder differences along homoclinic mates and is bounded absolutely by \(C\sum_{j\in\mathbb Z} r^{c|j|}<\infty\), because the paired physical distance decays in both directions. The original bundle angle is uniformly separated from zero. This proves the claimed uniform norms for \(D\Psi_t\) and \(D\Psi_t^{-1}\), not uniform Hölder seminorms for those derivatives.

## B. Rooted same-sign reduction retains the \(2N\) action harmonic

Write \(X=Hx,\ Y=H(x+v_m)\), and let \(\rho_m(X)=a_m(X)^2\). The actual one-pulse identity (TRACE-801 §4, W7–W12 and exact phase calibration) gives, uniformly,
\[
 A_m(Y)-A_m(X)=B_0(X)+q_m^0+O(e^{-c m})\pmod1,\qquad
 \frac{a_m(Y)}{a_m(X)}=\sqrt{J_\Psi(X)}+O(e^{-c m}),
 \tag{2}
\]
where \(q_m^0\) is a real constant independent of \(X\). Polynomial-in-\(m\) factors in the original estimates are absorbed by decreasing \(c\), and the half-density ratio is not discarded. For the feedback, TRACE-847 §2 gives a real \(b_\infty\in C^\beta\) for some \(\beta>0\), with \(B_m(X)=i\sum_{t<m}b_\infty(F^t X)\) on every cyclic orbit, including the correct scalar sign. The function
\[
 b_{\rm dif}(X)=\sum_{t\in\mathbb Z}
 [b_\infty(F^t\Psi X)-b_\infty(F^t X)]
\]
is bounded and Hölder with some exponent \(\theta>0\): compare uniform geometric tail decay with the bound \(C e^{C|t|}d(X,X')^\beta\) for each finite difference and split at a small multiple of \(\log(1/d(X,X'))\). The finite pulse approximates the bilateral pulse exponentially for \(|t|\le m/2\), from formula (1) of TRACE-801 and the Hölder conjugacy; the same bilateral-tail split gives uniformly \(B_m(Y)-B_m(X)=i b_{\rm dif}(X)+O(e^{-cm})\). Thus the signed same-sign integrand equals, up to \(C\rho_m(X) N e^{-c m}\) and the common unit scalar \(e(Nq_m^0)\),
\[
 \rho_m(X)\,e(2N A_m(X))e^{2B_m(X)/N}\;F_N^{\circ}(X),\quad
 F_N^\circ=\sqrt{J_\Psi}\,e(N B_0)\,e^{i b_{\rm dif}/N}.
 \tag{3}
\]
The nonzero doubled harmonic in (3) is essential. The level \(2N\) lift is the tensor square including zero character/common scalar, and its coefficient parameter is \(c=4\), since \(4/(2N)=2/N\). In the opposite-sign pair the \(2N A_m\) term cancels, even though the same near-diagonal geometry, feedback localization and weight persist. No inverse claim or phase conjugation is used to infer a bound there.

## C. Central analytic mark with \(o(N^{-1})\) approximation

Set \(K=\lfloor N^{7/5}\rfloor\). Use a positive even product Jackson kernel (squared Fejér normalized, with Fourier support in \(|d_j|\le C K\)), whose averaged \(|u|^r\) is \(O(K^{-r})\) for every fixed \(r<3\). Smooth \(\sqrt{J_\Psi},b_0,b_{\rm dif}\) at this scale. The errors in uniform norm are respectively \(O(K^{-.9})\), \(O(K^{-1.9})\) and \(O(K^{-\theta})\); use evenness to cancel the first-order Taylor term of \(b_0\), and ordinary Hölder bound for the other two. Form
\[
 \widetilde F_N=(\sqrt{J_\Psi})_K\,e(N[q+(b_0)_K])\,
                         \exp(i(b_{\rm dif})_K/N).
\]
The total uniform error against \(F_N^\circ\) is at most \(C(K^{-.9}+NK^{-1.9}+N^{-1}K^{-\theta})=O(N^{-1-\eta_0})\) for some \(\eta_0>0\). This keeps the localized feedback to accuracy better than \(1/N\), rather than dropping it as \(O(1/N)\).

For a degree-\(CK\) trigonometric polynomial, the strip of size \(1/K\) inflates its supremum by at most a fixed constant (apply the polynomial maximum principle in each coordinate after multiplying by the appropriate monomial). Apply this also to the gradient of \((b_0)_K\), uniformly bounded on the real slice by convolution against the positive kernel. The imaginary part of \(q+(b_0)_K\) on that strip is \(O(1/K)\). Thus \(\widetilde F_N\) has bounded strip norm since \(N/K\to0\). Truncate its Fourier series at \(L=K(\log N)^2\), costing \(O(K^2 e^{-c(\log N)^2})\) in sup. Write \(F_N^{\rm an}\) for the resulting finite mark. Its error remains \(O(N^{-1-\eta_0})\).

On the exact real packet lift at level \(\ell=2N\), multiplication by \(e(d\cdot x)\) splits as a unitary guiding Weyl times the real normalized packet translation \(\exp(\ell^{-1/2}S_d)\). The latter has Hilbert operator norm at most \(\exp(C|d|/\sqrt\ell)\) in the fixed exponentially linear packet weight (the packet transform translates its center, with a unimodular factor; the ratio of such weights is bounded by the exponential of the translation length). The vertical variables are unchanged. Hence \(F_N^{\rm an}\) has multiplier norm \(\exp(O(N^{.9}\log^2N))\) times a polynomial, \(e^{o(N)}\). These growing degrees are justified by the exact displacement, not by using the fixed-mark analytic Fourier bound outside its scope.

## D. Sharp root-dependent one-discrepancy selector

Work first with the actual physical sharp cut position labels, including any prescribed \(O(N^{-1})\) native displacement of the cuts. Write \(d_t(Z)\in\{0,1\}\) for the difference between the labels of \(Z\) and \(\Psi_t(Z)\). For \(|t|\le J=\lfloor C_D\log N\rfloor\), replacing the exact period-\(m\) partner with the bilateral partner incurs only an exponentially thin boundary-strip cost by (2)'s homoclinic estimates, also after \(O(\log N)\) iterates. Outside this window the physical positions of the pair at time \(t\) differ by \(C r^{\eta\,\operatorname{dist}(t,m\mathbb Z)}\), where \(r=\lambda^{-1}\); any discrepancy forces the source into a corresponding strip about one of the cut lines. The \(\rho_m\)-mass of the event that there is any outer discrepancy is \(O(r^{\eta J}+m e^{-c m})\), by the norm-uniform weighted periodic equidistribution (EQ) and cyclicity. For clarity the uniform estimate for a strip of physical width \(s\) is \(C(s+e^{-c' m})\): dominate by a positive Lipschitz bump thickened by \(e^{-c_0m}\); its fixed Hölder norm grows like \(e^{C c_0m}\), absorbed by the weighted EQ exponential with \(c_0>0\) small. Thus \(C_D\) pays any fixed desired inverse power. The near-unit warp, a fixed finite collection of cuts, and the actual \(O(N^{-1})\) cut shifts do not change this argument.

For each central date approximate \(d_t\) by its positive Jackson convolution \(\widetilde d_t\) at degree \(O(K)\), retaining values in \([0,1]\). If \(d_t(Z)\ne d_t(Z-u)\), either the source position is within \(C|u|\) of a cut or the partner position is within \(C|u|\) of one; this uses the uniform bi-Lipschitz result of A. The area of either strip is \(O(|u|)\), also after pulling back by \(\Psi_t\), thanks to its uniformly bounded inverse Jacobian. Smooth enlarged-strip dominators with Hölder cost controlled by the same uniform Lipschitz constants. Applying the positive EQ estimate just described and then the first moment of Jackson gives, uniformly in \(t\),
\[
 \sum_X\rho_m(X)|d_t(X)-\widetilde d_t(X)|
     \le C(K^{-1}+e^{-c m}).
 \tag{4}
\]
This is **weighted \(L^1\)** under the actual period-\(m\) stability measure, not a sup approximation of a sharp cut.

Replace the exact sharp Boolean selection by its multilinear positive extension evaluated on \(\widetilde d_t(F^t X)\). For instance exactly one means the probability of exactly one success for independent Bernoulli bits with those parameters; the independence defines only a deterministic polynomial. Its error against the hard value is bounded by the sum of the parameterwise errors by coupling to the deterministic hard bits. Equation (4) and cyclicity give error \(O((\log N)/K)+O(N^{-D})=O(N^{-1-\eta_1})\) in the signed rooted sum, after bounded multiplication by (3). The polynomial expands into at most \(2^{2J+1}\) products of \(\widetilde d_t\) or \(1-\widetilde d_t\), using actual individual cyclic times (do not compose all marks with \(F^t\) into one symbol). Each multiplier has norm at most \(C K^2\exp(CK/\sqrt N)\), since every Fourier coefficient has modulus at most one. Combine the two finite marks into a single bounded-frequency polynomial if the central date coincides with \(F_N^{\rm an}\). The number of terms is polynomial in \(N\) and the total marked multiplier rate is \(\exp(O(N^{.9}\log^2 N+N^{.9}\log N))=e^{o(N)}\).

## E. Exact signed dephasing, cyclic counting and normalization

Apply the marked pressure-zero trace identity TRACE-1132/1133 at level \(2N\), scalar coefficient \(c=4\), to each actual product of the above finite Fourier multipliers. Its proof works for arbitrary cyclic dates with constants at most \(C\) per gap: one positive-length gap supplies trace norm \(O(N)\) and all gaps supply \(.6^{\mathrm{length}}\). The graph diagonal inserts the marks at just these dates, and removing the contracting vertical determinant has error \(O(.2^m)\prod\|f_i\|_\infty\) by the positive inverse-stability total mass \(O(1)\). Consequently the marked harmonic part of (3) is \(O(N .6^m e^{o(N)})\), exponentially small uniformly in the canonical \(m\asymp N\) shell. Combine B–D to obtain \(O(N^{-1-\eta})\) for one synchronized displacement at a specified pulse date.

For primitive and different-geometric-orbit exclusions, use the actual TRACE-801 coset counts: either shore imprimitive, or a repeated geometric orbit, occupies at most \(O(m\lambda^{m/2})\) possible source roots per fixed displacement and rooting; the paired stability modulus is \(O(5^{-m})\). If keeping precisely TRACE-801's exclusion of cyclic words equal at **any** alignment, its quarter-vertical displacement rigidity and same coset counting make that exclusion exponentially small as well. These bounds use only absolute stability, so apply unchanged to corrected \(a_m=a_{m,x}\) and the same-sign phase. Counting the Boolean set by summing witnesses changes the shell by at most a polynomial times \(\lambda^{m/2}5^{-m}\), as in TRACE-801: for two distinct witness alignments, \((L^{s'-s}-I)x=v_{m,j}-L^{s'-s}v_{m,i}\), with at most \(O(\lambda^{m/2})\) sources; same \(s\) forces same pulse. Exponentially small absolute errors absorb all polynomial rooting factors.

There are exactly \(m\) directed pulse dates and \(m\) independent target re-rootings; the trace, amplitude, holonomy and feedback factors are exactly invariant under re-rooting, and the sharp comparison is carried with the witnessing alignment. Thus the proof gives a raw bound \(m^2 O(N^{-1-\eta})\) per fixed \(m\), plus an exponential error. There are \(O(N)\) shell clocks and the canonical prefactor is \(N^{-2}\), resulting in (1). The total same-sign square would satisfy \(|p_N(m)^2|=|p_N(m)|^2\), but this estimate concerns only its one-impulse shear and does not apply to pairs outside that selected near-diagonal geometry.

The proof does not sum over a growing library of distinct multi-impulse offsets. The explicit smoothing errors here are only inverse powers per offset. A subexponential library can still overwhelm these errors. It would require an exact growing-history branch multiplier or a genuinely aggregate signed approximation theorem, neither supplied by the preceding estimates.
