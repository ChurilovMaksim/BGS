# Native generic-clock conditional trace orthogonality and almost lossless winding information

**Registry:** BGS-TRACE-1910. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Native generic-clock information theorem.** For a full-density set of independently chosen macroscopic clock tuples, the entire Fourier-square distribution of the product of true compatible trace functions is asymptotically the pushforward of the independent actual periodic-root energy probabilities. Moreover that pushforward permits recovering all root labels with superpolynomially small error, despite arithmetic carrier intersections. Its Shannon entropy and typical information spectrum therefore have the sum of the actual physical area entropy rates. This rules out a low-complexity Fourier-support deannealing argument on such tuples, using actual rather than comparison amplitudes. We also obtain all degree-at-most-two-per-slot joint conditional trace orthogonality (including the nonconjugated second moment). None of these statements evaluates a single physical twist, the canonical pair scalar, or the full unmarked factorial trace sum.

## 1. Native inputs, generic carrier and exact preimages

Set \(L=S^{-1}\), \(\lambda=3+2\sqrt2\), \(H_*=\log\lambda\), \(G_m=\ker(L^m-I:\mathbb T^2\to\mathbb T^2)\), \(D_m=|G_m|=\lambda^m+\lambda^{-m}-2\). Keep the literal map at \(\tau=10^{-80}\), sufficiently large odd \(N\) (in particular the intended \(41^n\) tower). Use the actual invariant-character W6 rooted amplitude \(b_m\), with common harmless unit scalar fixed, in a fixed positive clock band \(a_0N\le m\le b_0N\), \(b_0\le5\). In what follows each amplitude f_j is the full b_m or its genuine least-period-m restriction, possibly conjugated and multiplied by any fixed character of its period group. All choices, dates and characters may depend on the clock tuple. Let \(\kappa=3\cdot10^{10}\tau<H_*\). The maintained inputs are
\[
 \|\widehat f_j\|_\infty\le N+C,\qquad
 W_j(0)=\|f_j\|_2^2=1+O(e^{-c m_j}),\qquad
 \|f_j\|_\infty\le C e^{-(H_* -\kappa)m_j/2},                 \tag{1}
\]
where \(W_j(v)=\sum_x |f_j(x+v)f_j(x)|\) and transforms are unnormalized. Full-root energy with exponential error is TRACE1249 §§1,7, exact pressure-zero modulus and periodic sum. For primitive restriction, the removed square mass is exponentially small: its absolute imprimitive total is O(1) (TRACE1132 and the literal primitive-log companion), and its maximum amplitude is exponentially small by (1). Character/conjugation changes preserve moduli. Alternatively the all-period exact ground/repeat estimate in actual_w6_factorial_lattice.md, §1, gives the same primitive exponential energy deletion. Use also the actual positive mixed-rational-order affinity theorem (TRACE1901/1904 input, from physical_arithmetic_radical_suppression_20261204.md §§1–2): for each \(D>0\) there exists \(\alpha_D>0\) such that uniformly on the fixed clock band,
\[
 \sum_{\substack{v\in G_m\setminus\{0\}\\
           \operatorname{ord}(v)\le\exp(\alpha_D N/\log(2N))}}
         W_m^{\rm full}(v)=O_D(N^{-D}).                         \tag{2}
\]
This is the actual absolute Hellinger overlap, also bounding every W_j. Finally for the nonconjugated quadratic moment use the independently maintained affine-normalizer result physical_affine_normalizer_partner_suppression_20261202.md, (1) with \(B=-I\) and its explicitly verified all-positive-period extension: uniformly in \(v\in G_m\),
\[
       \sum_{x\in G_m}|b_m(x)b_m(-x+v)|\le Ce^{-c m}.            \tag{3}
\]
This uses physical non-parity of the actual equilibrium, not independence of semiclassical phases.

Fix s,r≥1 and arbitrary monomial block columns \(C_j=(c_{ij}L^{t_{ij}})_i\) with bounded integer scalars \(|c_{ij}|\le C_0\), at least one nonzero entry per column, and arbitrary integer dates. No rank or basis requirement. Write \(M=\operatorname{lcm}_j m_j\), \(\Gamma=G_M^r\), \(X=\prod_j G_{m_j}\), \(A:X\to\Gamma\), \(Ax=\sum_j C_jx_j\), and \(A_j=C_jG_{m_j}\). The **generic clock set** is
\[
        \gcd(m_j,m_u)\le T_N:=N/(\log(2N))^2
                      \quad\text{for all }j\ne u.               \tag{4}
\]
Its complement contains at most \(O_s(N^{s-1}(\log(2N))^2)\) tuples for s≥2: for each pair the count is bounded by \(\sum_{d>T_N}\lfloor b_0N/d\rfloor^2\le C N^2/T_N\); all other clocks cost O(N^{s-2}). For s=1 there is no exception. For s≥3 and any fixed signed zero-sum hyperplane of the physical clocks, the count of exceptional tuples on that hyperplane is O(N^{s−2}(log(2N))²): choose the high-gcd pair, freely choose s−3 other periods, and solve the remaining period from its unit signed coefficient. Thus the generic set also has relative density one on every such hyperplane having Θ(N^{s−1}) admissible tuples. For s=2 the physical opposite-sign hyperplane forces equal periods and is **not** generic. We do not infer relative density for a lower-dimensional or degenerate band intersection. The extra logarithm in (4), compared with a fixed multiple of N/log N, ensures that the **same generic set** works for every fixed D in (2), although its onset and constants depend on D.

For every j let \(B_j=\sum_{u\ne j} A_u\) and \(K_j=C_j^{-1}(B_j)\subset G_{m_j}\). On an actual equality \(C_jx\in B_j\), apply \(\prod_{u\ne j}(L^{m_u}-I)\) to a row with nonzero coefficient \(cL^t\); it kills every other column image by commutation. On \(G_{m_j}\) replace the factors by the gcd annihilators using the integer polynomial Euclidean identities and remove \(L^t\). Thus
\[
 K_j\subset\ker\Big(c\prod_{u\ne j}(L^{\gcd(m_j,m_u)}-I):
                             \mathbb T^2\to\mathbb T^2\Big).
\]
The matrix is nondegenerate. Its determinant controls both kernel cardinality and the order of every element by the adjugate relation. Hence for generic clocks
\[
     |K_j|,\ \operatorname{ord}(v)\ (v\in K_j)\le
     C_0^2 \exp(H_*(s-1)T_N)=:\mathcal B_N=\exp(O(N/\log^2(2N))). \tag{5}
\]
Empty products are allowed (notably s=1). In particular (2) gives \(\sum_{v\in K_j\setminus0}W_j(v)=O_D(N^{-D})\) for every fixed D. The kernel \(K=\ker A\) satisfies \(K\subset\prod_j K_j\) because each zero-sum equality expresses one column in the sum of all the others. Every attainable offset fibre is an affine translate of K, so
\[
 |A^{-1}\{\eta\}|=|K|\le\prod_j |K_j|\le\mathcal B_N^s
          \quad(\eta\in\operatorname{im}A).                     \tag{6}
\]
No estimate depends on the enormous lcm ambient cardinality.

## 2. Joint first and both second moment conditional orthogonality

Let \(\gamma\) be exactly uniform on \(\widehat\Gamma\), and set \(Z_j(\gamma)=\widehat f_j(\gamma\circ C_j)\). Condition on the **entire** restriction of \(\gamma\) to \(B_j\). Every other slot's arbitrary function of its effective character is measurable for this conditioning. The pullback character on \(G_{m_j}\) is uniform on the extension fibre over one prescribed character \(\theta\) on \(K_j\). Indeed agreeing characters on \(A_j,B_j\) extend uniformly to their sum and then to Γ, and pullback includes annihilation of \(\ker C_j\). Thus normalized orthogonality on the extension coset says
\[
        \mathbb E\left(\overline{(\gamma\circ C_j)(u)}
                 \mid \gamma|_{B_j}\right)
           =1_{u\in K_j}\overline{\theta(u)}.                   \tag{7}
\]
In particular the conditional first moment is an exact sum over K_j and (1),(5) give
\[
       \left|\mathbb E(Z_j\mid\gamma|_{B_j})\right|\le Ce^{-cN}.\tag{8}
\]
Here and below the notation e^{-cN} allows a smaller positive c on the fixed band. By applying (7) to differences, the conditional balanced second moment equals the zero-displacement square sum plus the weighted autocorrelation over the nonzero elements of K_j. By (1),(2),(5),
\[
 \mathbb E(|Z_j|^2\mid\gamma|_{B_j})=1+O_D(N^{-D})               \tag{9}
\]
for every fixed D. More generally, for two allowed arrays f_j,g_j on the same carrier (with its chosen period),
\[
 \mathbb E(\widehat f_j(\gamma C_j)
              \overline{\widehat g_j(\gamma C_j)}
            \mid\gamma|_{B_j})
       =\sum_x f_j(x)\overline{g_j(x)}+O_D(N^{-D}).             \tag{10}
\]
Since both moduli are bounded by the same full-root modulus, the error is bounded by the same positive overlap (2). Fixed character shifts of either array are already permitted.

For the other second moment, apply (7) to sums. For any two allowed arrays f_j,g_j,
\[
 \begin{split}
 \left|\mathbb E(\widehat f_j(\gamma C_j)
                  \widehat g_j(\gamma C_j)\mid\gamma|_{B_j})\right|
    &\le\sum_{v\in K_j}\sum_x |f_j(x)g_j(v-x)|\\
    &\le C\mathcal B_N e^{-c m_j}=O(e^{-c'N}),                \tag{11}
 \end{split}
\]
by the actual parity-affine affinity (3), including v=0. Thus the actual full conditional first and second complex moments in the chosen W6 character gauge agree with those of a centered unit-variance circular variable to the stated errors. The conjugated first/second statements follow by conjugation. No Gaussian fourth or higher single-slot moment is asserted.

Equations (8)–(11) imply all joint mixed moments with total degree at most two in each slot: if any active slot has degree one or two of the same sign, its conditional mean is exponentially small; bound other factors by fixed powers of N and average. If all active slots have one factor of each sign, iteratively condition on outside-column restrictions and apply (9) or (10), removing one slot at a time. Errors remain O_D(N^{-D}) for every requested D by initially using a larger exponent in (2) to absorb any remaining polynomial sup factors (fixed s). Thus the balanced product of squared moduli has joint expectation 1+O_D(N^{-D}), and cross-correlation variants factor into their one-slot inner products plus such error. This is a joint orthogonality statement, **not** full independence or individual conditional higher moments of the trace functions. The actual Bloch return traces differ from our chosen W6 Fourier convention at most by gauge unit scalars; squared-modulus statements are scalar-gauge invariant, whereas (8),(10),(11) concern precisely the fixed character convention, not an arbitrary twist-dependent projective calibration.

## 3. Entire winding-square distribution and decoder

The product function
\[
       F(\gamma)=\prod_j Z_j(\gamma)
\]
has exact Fourier expansion indexed by offsets, with signs fixed by our use of the conjugate character in \(\widehat f\):
\[
 F(\gamma)=\sum_{\eta\in\operatorname{im}A}S_\eta\overline{\gamma(\eta)},
 \qquad
       S_\eta=\sum_{Ax=\eta}\prod_j f_j(x_j).                   \tag{12}
\]
This is the actual full coefficient vector of the product, not just selected offsets. All nonattained offsets have coefficient zero. Plancherel and (9) already give \(\sum_{\eta}|S_\eta|^2=1+O_D(N^{-D})\). Equation (6) also gives the uniform coefficient bound
\[
 |S_\eta|^2\le C\exp\left(-(H_* -\kappa)\sum_j m_j
                                      +O_s(N/\log^2(2N))\right).\tag{13}
\]
However we can do better than an energy and a supremum bound: the **entire distribution** is determined to vanishing total-variation error.

Normalize each root energy probability \(p_j(x)=|f_j(x)|^2/\|f_j\|_2^2\) and its amplitude \(a_j=f_j/\|f_j\|_2\). Let \(p(x)=\prod_j p_j(x_j)\) on X, \(a(x)=\prod_j a_j(x_j)\), \(q=A_*p\). This is an independent product only for the positive comparison of the actual energy distributions, not an assumption of independent physical trace phases. Define the unnormalized winding-energy law \(R_0(\eta)=|\sum_{Ax=\eta}a(x)|^2\), and let \(R=R_0/\sum_\eta R_0(\eta)\), which is precisely \(|S_\eta|^2/\sum_\eta|S_\eta|^2\). Put
\[
 \varepsilon_N=\sum_{v\in K\setminus0}\sum_{x\in X}
                         \sqrt{p(x)p(x+v)}.
\]
Using \(K\subset\prod_jK_j\), all summands nonnegative, the factorization of products and (1),(2),(5), we obtain
\[
 \varepsilon_N\le
 \prod_j\left(1+\sum_{v\in K_j\setminus0}
                        W_j(v)/\|f_j\|_2^2\right)-1
                =O_D(N^{-D})                                   \tag{14}
\]
for every fixed D. Crucially this is a bound on the **total absolute coherences over all fibres**, not on each one separately. By the exact square expansion,
\[
 \begin{split}
 \sum_\eta |R_0(\eta)-q(\eta)|
 &\le \sum_{x\ne y:\ Ax=Ay}|a(x)a(y)|=\varepsilon_N,\\
 \sum_\eta R_0(\eta)&=1+O(\varepsilon_N),\
 \boxed{\qquad \|R-q\|_{\ell^1}\le 2\varepsilon_N=O_D(N^{-D}).\qquad} \tag{15}
 \end{split}
\]
The normalization bound uses \(\|R-R_0\|_1=|1-\sum R_0|\). No incoherent approximation of an uncontrolled raw signed trace was used; all deviations in (15) are summed in absolute intensity and controlled by actual Hellinger defects. This is a new complete generic-clock winding intensity law.

For each nonempty fibre choose a maximizer \(d(\eta)\in A^{-1}\{\eta\}\) of p (deterministic tie rule). The map d is injective on the image (distinct offsets have disjoint fibres). It may depend on all actual root modulus data; no efficient computational decoder is asserted. For every other point x of a fibre with maximizing point y,
\[
       p(x)\le\sqrt{p(x)p(y)}.
\]
The pairs (x,y) and (y,x) both occur in (14) for distinct x,y. Summing gives
\[
      \Pr_{X\sim p}\{d(AX)\ne X\}
       =\sum_\eta(q(\eta)-p(d(\eta)))\le\varepsilon_N/2.       \tag{16}
\]
Thus even though many fibres can have large combinatorial cardinality, they contain at most one **probabilistically significant** root choice with superpolynomial total loss. This is near-lossless decoding of the full independent root tuple. Transport R by d to \(\widetilde R=d_*R\) on X. Since \(d_*q\) is the measure placing every fibre's entire mass at its maximizer, its L¹ distance from p is twice the error in (16); (15) then yields
\[
                   \|\widetilde R-p\|_1\le 3\varepsilon_N.     \tag{17}
\]
In particular all bounded statistics of the decoded actual Fourier-square law have the product-root energy expectations up to this uniform error, even if the bounded statistic or the maximizing decoder depends on the clock tuple and N. This is a structural intensity constraint going beyond the selected affine cancellation estimates.

## 4. Actual Shannon entropy and typical winding spectrum

Use natural logarithms and Shannon entropy \(\mathsf H(p)=-\sum p\log p\), zero terms interpreted as zero. The root product has support cardinal at most \(D_X=\prod_j D_{m_j}\le e^{H_*\sum_jm_j}=\exp(O(N))\). Because d is injective, \(\mathsf H(R)=\mathsf H(\widetilde R)\). The elementary finite-alphabet entropy continuity bound in terms of TV distance \(a\) is \(h_2(a)+a\log(D_X-1)\) (if \(D_X=1\) both entropies vanish). For completeness couple the two laws by matching their common mass, with probability a of mismatch. The conditional entropy of one variable given the other is bounded by the entropy of the mismatch indicator plus a times the log of the number D_X−1 of alternative labels. Both directions of the entropy chain rule give the stated bound. Apply it to (17) with arbitrary fixed powers in (14) enlarged to absorb the O(N) alphabet log. This proves
\[
        \mathsf H(R)=\sum_j\mathsf H(p_j)+O_D(N^{-D})
                                       \quad\text{for every }D>0.\tag{18}
\]
Using the product alphabet instead of the full lcm carrier is essential: we do not introduce a factor O(M). In particular (13) provides the min-entropy lower bound
\[
 \mathsf H_\infty(R)=-\log\max_\eta R(\eta)
       \ge (H_*-\kappa)\sum_jm_j-O_s(N/\log^2(2N)),
\]
where the actual energy normalization differs from 1 by superpolynomially small errors. Equation (18) gives the sharper Shannon answer rather than just a lower bound.

To evaluate the individual root entropies use the maintained exact all-period pressure formula of TRACE1249 §1 (2),(4). In the fixed linear structural coordinates there is a uniformly Hölder exact ground log modulus potential \(p_h\), \(h=(2\pi N)^{-1}\), with \(p_h-p_0=O(N^{-2})\) uniformly and
\[
 |b_m(x)|^2= e^{S_m p_h(x)}(1+O(e^{-cm})),\qquad P(p_h)=0.
\]
The real classical \(p_0\) has pressure zero and periodic sums equal the negative unstable log-Jacobian sums of the actual literal Anosov map, by the already established geometric identification in that source. Denote its equilibrium measure on the linear torus by \(\mu\) (the pushforward of physical area). The actual physical area entropy is
\[
       \chi=h_\mu(L)=h_{\mathrm{area}}(F_\tau)
                  =-\int p_0\,d\mu\in(0,H_*).
\]
Here the entropy equality is the maintained area-equilibrium and volume entropy formula FM-006, and the strict gap \(\chi<H_*\) is the already verified literal pressure gap (e.g. TRACE1307 and native_holonomy_subcritical_multiplicativity_and_critical_curvature.md, its physical pressure paragraph), not a newly inferred numerical perturbation. For the present entropy theorem positivity alone suffices.

Let \(q_m^{\rm cl}(x)=e^{S_mp_0(x)}/Z_m(p_0)\) on \(G_m\). The weighted periodic theorem (weighted_periodic_equidistribution.md, §§3,5,7 and the inverse-stability formulation restated in TRACE1249 §1) gives \(Z_m(p_0)=1+O(e^{-cm})\). Invariant periodic sums of p_0 equal the negative unstable log-multiplier sums; thus their expectations divided by m converge to \(\int p_0d\mu\) with exponential error by the geometric one-mark estimate for that unstable Hölder observable in the weighted periodic law. Equivalently a potential cohomology change integrates to zero against this invariant periodic law and against μ. Therefore
\[
       \mathsf H(q_m^{\rm cl})=-\mathbb E_{q_m^{\rm cl}}S_mp_0
                                      +\log Z_m(p_0)
                              =m\chi+O(me^{-cm}).
\]
For actual full-root normalized p_j, relative density to q_m^{cl} is \(1+O(m/N^2+e^{-cm})\) uniformly on the macroscopic band, by the pointwise ground formula. If the primitive restriction is used, first condition the classical law on least-period-m roots; the removed classical mass is exponentially small, either by its comparable actual full law and (1), or by the inherited repeat-energy estimate. Conditioning changes its entropy by at most O(me^{-c'm}) by the finite-alphabet coupling bound just proved. The remaining density comparison is unchanged in order. Since \(\max |\log q_m^{\rm cl}|\le Cm+C\) (likewise on its primitive restriction), the identity
\[
      \mathsf H(p_j)-\mathsf H(q)
           =-\sum_x (p_j-q)(x)\log q(x)
             -\sum_xp_j(x)\log(p_j(x)/q(x))
\]
for their common support q gives an error O(m²/N²+me^{-c'm}). This is O(1) on the fixed band. Thus the **actual winding Shannon entropy** is
\[
       \boxed{\quad \mathsf H(R)=\chi\sum_{j=1}^s m_j+O_s(1).\quad}\tag{19}
\]
All estimates are uniform for generic tuples and all specified monomial dates/coefficients. The project already quantifies the very small literal gap \(H_* -\chi\); (19) uses that true physical entropy, not H_* in its place or an approximation by constant root moduli.

The same structure gives the full fixed-fraction **typical information spectrum**. For each fixed \(\delta>0\), the classical periodic pressure perturbation estimate yields
\[
 q_m^{\rm cl}\left\{\left|-S_m p_0/m-\chi\right|>\delta\right\}
                                     \le C_\delta e^{-c_\delta m}.\tag{20}
\]
Indeed augment the potential by a small signed multiple of \(p_0-\int p_0d\mu\); its pressure is O(t²) near zero by the maintained analytic pressure derivative. The uniformly exponential periodic partition-sum estimate in a fixed smaller neighborhood follows from the same weighted-periodic source §3 and the geometric boundary correction §5 (weight ratios at most e^{O(|t|m)} absorb into the old exponential error; also used in TRACE1249 §1). Exponential Markov with sufficiently small t of either sign proves (20); no mixing of actual quantum phases is needed. By the bounded relative density comparison, (20) with adjusted fixed \(\delta\) holds for the information \(-\log p_j(x)/m_j\) under the true full/primitive energy probability p_j. Add the independent information contributions for product p(x) and use the union bound at fixed s, to conclude
\[
 p\left\{\left|-\log p(x)/m_\Sigma-\chi\right|>\delta\right\}
                                 \le C_{\delta,s}e^{-c_{\delta,s}N},
            \qquad m_\Sigma=\sum_jm_j.
\]
On zero probabilities the information value can be arbitrary since samples of that law never see them. To transport this to the actual law \(\widetilde R\), note that L¹ distance (17) bounds p-mass of the set where \(|\widetilde R(x)-p(x)|>p(x)/2\) by \(2\|\widetilde R-p\|_1\); its \(\widetilde R\)-mass is at most that plus the same L¹ distance. This covers possible new support points. Outside that set, the log-information values differ by at most a fixed constant on positive probability. Transport by the injective decoder, and absorb the fixed additive log error into the fixed \(\delta m_\Sigma\) tolerance for large N. We obtain, uniformly for generic clocks,
\[
   \boxed{\quad R\{\eta:\ | -\log R(\eta)/m_\Sigma-\chi|>\delta\}
                          =O_{\delta,D}(N^{-D})\quad (\text{all fixed }D).\quad} \tag{21}
\]
Here a zero-R point is again irrelevant. Although the classical information tails are exponential, the final asserted quantum Fourier-intensity probability is only superpolynomial owing to (14).

Consequently for any fixed sufficiently small \(\delta>0\) the typical set of offsets with R-mass \(1-O_{\delta,D}(N^{-D})\) has at most \(e^{(\chi+\delta)m_\Sigma}\) elements, each of mass at most \(e^{-(\chi-\delta)m_\Sigma}\) and at least \(e^{-(\chi+\delta)m_\Sigma}\). Every library of at most \(\exp((\chi-2\delta)m_\Sigma)\) arbitrarily chosen offsets, possibly data-dependent, has R-mass at most \(e^{-\delta m_\Sigma}+O_{\delta,D}(N^{-D})\). Equivalently for any fixed captured fraction in (0,1), the log minimal number of offsets divided by \(m_\Sigma\) tends to \(\chi\). By finite Plancherel, any trigonometric approximation of F on its full compatible common dual using at most this smaller library of actual distinct Fourier characters has squared L² error ≥(1−o(1)) times \(\mathbb E|F|²=1+o(1)\); the optimal L² coefficients for the specified support are the actual Fourier coefficients. This excludes every subexponential library. In particular a uniformly equicontinuous, uniformly bounded scalar interpolation on a fixed-dimensional common-twist torus would have uniform finite trigonometric approximations (convolution by a positive Fejér kernel, with error uniformly small by the modulus of continuity), incompatible with this conclusion in the Fourier-character convention of (12) **if** its restrictions realize that compatible product and the restricted torus characters are the corresponding dual characters. No claim is made for another twist-dependent phase gauge or for an interpolation with an exponentially deteriorating continuity modulus.

## 5. Scope for marked and unmarked physical amplitudes

The estimate concerns the entire actual Fourier coefficient array of a product of true W6 character traces at generic independent periods. It uses no rank condition, no root-orbit phase randomness and no additional averaging of the physical map. The information law holds for both full-root and genuine least-period primitive versions. On generic clocks primitive roots in distinct slots necessarily have different least periods for large N, hence already have different geometric orbits. All monomial dates and affine offsets are arbitrary. Evaluating Fourier coefficients (12) gives each exact marked sector of the signed singleton trace product; considering all coefficients together reveals its genuine exponential information content. In particular (15) transfers *every bounded test of winding intensity* to the corresponding actual independent positive root-energy pushforward, not just preselected masks.

This supplies a true structural obstruction to recovering the zero-character value by a small Fourier library, even when the marked affine scores separately vanish at their microscopic normalization. It is not a conclusion that \(F(1)\) is large or small: the positively controlled intensity is \(|S_\eta|^2\), whereas \(F(1)=\sum_\eta S_\eta\) depends on the relative phases of exponentially many coefficients. Neither common-dual orthogonality nor intensity entropy can give an almost-sure bound at a fixed physical twist: the compatible probability space itself changes with the clocks, and its designated point has exponentially small probability. No asserted statement relates these winding-information probabilities to Haar eigenangles, identifies all unmarked factorial diagrams with exact affine networks, or changes the literal fixed coupling. The full fixed-pin BGS target remains open.

**Dependency note.** The new steps are (12)–(18), the exact positive interference/decoder mechanism, and its all-order typical-information consequence. Maintained inputs are explicitly TRACE625/1249/1132 for actual full W6 caps, pressure-zero energy and imprimitive absolute bound; TRACE1901/1904's mixed-order affinity and character preimages; the all-period affine-normalizer suppression source for the same-sign second moments; weighted periodic stability/equidistribution and physical area entropy FM-006/TRACE1307 for (19)–(21). The proofs of finite group orthogonality, Hellinger aggregation, decoding and entropy continuity are given directly. No new external mathematical source is needed.
