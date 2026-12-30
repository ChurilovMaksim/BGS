# One explicit geometric harmonic separates every W6 power temperature: the original absolute and squared pair populations are exponentially singular

Work with exactly FM001's ordinary midpoint Hamiltonian \(g\), \(S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\), \(G=S\Phi_g^\kappa\), \(\kappa=10^{-80}/(2\pi)>0\), \(H=\log(3+2\sqrt2)\), and its near-identity structural conjugacy \(\chi S=G\chi\). Write \(u\) for Haar on the bare torus, \(\pi=(\chi^{-1})_*dx\) for the actual area Gibbs measure in bare coordinates, \(\sigma=\pi*\check\pi\), and \(\widehat\pi(k)=\int e^{-2\pi i k\cdot z}\,d\pi(z)\). This is the \(t=1\) square-sector temperature of the pair-displacement theorem. For \(k=(7,0)\), at the *specified* physical parameter,
\[
 \left|\widehat\pi(k)+{441\pi^2\over5\sqrt2}\kappa\right|
       \le 10^{10}\kappa^{3/2},\qquad
 -630\kappa<\Re\widehat\pi(k)<-600\kappa,\qquad
 (600\kappa)^2<\widehat\sigma(k)<(630\kappa)^2 .                   \tag{1}
\]
In the constant in (1), the unadorned numerical \(\pi^2\) is the square of the circle constant. In particular
\[
        H-h(\pi)\ \ge\ (600\kappa)^2/2,\qquad
        H-h(\sigma)\ \ge\ (600\kappa)^4/2.                        \tag{2}
\]
These are effective **sufficient margins**, not assertions of optimality or of the exact entropy values. They are at the actual nonzero coupling, not just asymptotic perturbative coefficients with an unknown onset. The corresponding W6 sector observables concern the original unheated quantizer, not its eigenangle microscopic density.

**Prior art and what is new here.** The maintained [uniform all-frequency first response and peak-orbit theorem](physical_native_all_frequency_uniform_first_response_and_peak_orbit_20261208.md), used by TRACE1878 and TRACE1889, already proves the \(t=1\) coefficient in (1), with the *stronger* error \(10^{-129}\) at \(\tau=10^{-80}\), and identifies its full maximizing hyperbolic orbit. TRACE1910 already gives twist-shift covariance. TRACE1878's [entropy-costed toral character smoothing](entropy_costed_toral_character_smoothing.md) (2) already implies \(H-h(\nu)\ge|\widehat\nu(k)|^2/2\) here. We include §§1–3 as independent elementary checks and their direct pair consequences, not as first determinations of that harmonic, a new all-frequency area estimate or a new general Fourier–entropy inequality. The new conclusions (§§4–5) concern the actual **volume of all unsigned W6 pairs at any chosen power temperature**, not just the physical area endpoint: the same single explicit seventh cosine on the full displacement separates every two fixed temperatures from 0 to 1 with quantitatively different limiting means and exponentially small misclassification probability. In particular the *physical absolute* and *physical squared* pair laws on the same labels have exponentially small overlap.

## 1. Quantitative inverse conjugacy without differentiating it

Write \(\chi(x)=x+w(x)\) with the unique near-identity bounded periodic displacement. Let \({\cal L}w=w\circ S-Sw\), \(R(x)=S(\Phi_g^\kappa(x)-x)\). Then \({\cal L}w=R\circ({\rm id}+w)\). By FM001 (5),
\(\|X_g\|_\infty\le400,\ \mathrm {Lip}(X_g)\le3000\). The Euclidean projection norms on the two eigenspaces are \(<2\), \(\|S\|<7\) (the maximum singular value is \(<7\), e.g. column-sum/row-sum), \(\|S^{\pm j}\|\le\sqrt2\,\lambda^j<2\lambda^j\), \(\lambda=3+2\sqrt2\). The inverse Green formula, FM001 §3.1 or FM006 (11), is
\[
 ({\cal L}^{-1}f)_u=-\sum_{j\ge0}\lambda^{-j-1}P_u f(S^jx),
 \qquad
 ({\cal L}^{-1}f)_s=\sum_{j\ge1}\lambda^{-(j-1)}P_s f(S^{-j}x).
\]
Its uniform norm is bounded by \(2(1+\lambda)/(\lambda-1)<4\). The elementary flow integral gives \(\|R\|\le 2800\kappa\) and
\(\|R-\kappa S X_g\|\le 7\cdot3000\cdot400\,\kappa^2/2\). Set \(w_1={\cal L}^{-1}(SX_g)\). The preceding inverse implies
\[
 \|w\|_\infty\le 2\cdot10^4\kappa,\quad
 \|w-\kappa w_1\|_\infty\le
 4[7\cdot3000\cdot400/2+7\cdot3000\cdot2\cdot10^4]\kappa^2
       <2\cdot10^9\kappa^2 .                                     \tag{3}
\]
All bounds apply to periodic lifts and ordinary flat torus distances. By \(\min(800,3000r)\le\sqrt{800\cdot3000r}\), the \(1/2\)-Hölder seminorm of \(S X_g\) is \(<1.1\cdot10^4\). Applying the Green series using \(\|S^{\pm j}\|^{1/2}\le\sqrt2\,\lambda^{j/2}\) gives
\[
 [w_1]_{1/2}\le (1.1\cdot10^4)\,
     {2\sqrt2(\lambda^{-1}+\lambda^{1/2})\over 1-\lambda^{-1/2}}
           <2\cdot10^5 .                                          \tag{4}
\]
For \(v=\chi^{-1}-{\rm id}\) exactly \(v=-w\circ\chi^{-1}\). Thus \(\|v\|\le 2\cdot10^4\kappa\) and, by (3) and (4),
\[
 \|v+\kappa w_1\|_\infty
 \le 2\cdot10^9\kappa^2+2\cdot10^5\sqrt{2\cdot10^4}\,\kappa^{3/2}
 <4\cdot10^7\kappa^{3/2}.                                       \tag{5}
\]
No derivative in the spatial coordinates of \(\chi\) or \(\chi^{-1}\), and no absolute continuity of either map, is used.

## 2. An isolated true Fourier coefficient

In FM001 (1), \(\cos(14\pi q)\) contributes \(1/2\) to \(g_k\), \(r(q)/10\) contributes \(-1/20\). The \(\sin(2\pi q)\,r(q)\) term gives zero at \(k\): the \(\cos(12\pi q)\) and \(\cos(16\pi q)\) pieces have equal coefficients and opposite contributions there. The \(p\)-dependent and constant terms give zero. Thus \(g_k=9/20\), and all Fourier modes of \(g\) have vertical component of absolute value at most one. For every \(j\ne0\), the vertical component of \((S^\top)^j(7,0)\) has magnitude at least 28: the first forward/backward values are \(28,-28\), and its magnitude increases by the same positive-matrix recurrence in either direction. Thus only \(j=0\) contributes at \(k\) in the Green series. With \(J(k_1,k_2)=(k_2,-k_1)\), \((X_g)_k=2\pi i Jk\,g_k\) and
\[
 (w_1)_k=-P_u(X_g)_k,\quad
 P_u={1\over2}\begin{pmatrix}1&\sqrt2\\ 1/\sqrt2&1\end{pmatrix},
 \qquad k\cdot P_uJk=-49/\sqrt2 .
\]
Expanding \(\int e^{-2\pi ik\cdot(z+v(z))}\,dz\) to first order yields \(2\pi i\kappa\, k\cdot(w_1)_k=4\pi^2\kappa\, (k\cdot P_uJk) g_k\).
The error is at most \(2\pi |k|\,4\cdot10^7\kappa^{3/2}+(2\pi |k|\,2\cdot10^4\kappa)^2/2<10^{10}\kappa^{3/2}\) at \(\kappa<10^{-80}\). Since \(600+1<441\pi^2/(5\sqrt2)<630-1\), this proves (1), including the complex modulus bounds for \(\widehat\pi(k)\) required for \(\widehat\sigma(k)=|\widehat\pi(k)|^2\).

## 3. Dissociated harmonic pressure and literal sector selection

Put \(f(z)=\cos(2\pi k\cdot z)\). The vectors \(k_j=(S^\top)^j k,\ j\ge0\), are dissociated for coefficients \(0,\pm1\): project on an unstable left eigenvector of \(S^\top\) not orthogonal to \(k\), and the last nonzero \(\lambda^j\) dominates the sum of all earlier values since \(\lambda>2\). Thus by Haar orthogonality the integral of
\(\prod_{j<m}(\cosh(s)+\sinh(s) f(S^jz))\) equals \(\cosh(s)^m\). By the secant-line bound \(e^{s x}\le\cosh(s)+x\sinh(s)\) for \(-1\le x\le1\), valid for both signs of \(s\), it follows that
\(\int e^{s S_m f}\,du\le\cosh(s)^m\).

The exponential rate of this Haar integral equals \(P_S(s f)-H\): this is the Gibbs-cylinder comparison of FM006 §2 (the argument for (6) for the Hölder pair \(0,sf\) and the ordinary pressure normalization). More explicitly on a mixing Markov coding, the Gibbs cylinder mass for potential zero is comparable to \(e^{-Hm}\); distortion of \(S_m(s f)\) on each length-\(m\) cylinder is bounded independently of \(m\). The normalized \(s f\)-Gibbs cylinder masses sum to one, forcing the integral to be \(\asymp_s e^{m(P_S(sf)-H)}\). The zero-potential pushforward is bare Haar, not the physical area Gibbs measure. Therefore for every invariant probability \(\nu\),
\[
 H-h(\nu)\ge s\int f\,d\nu-\log\cosh s
      \ge s\int f\,d\nu-s^2/2
\]
for all real \(s\). Take \(s=\int f\,d\nu\) and use (1) with \(\nu=\pi,\sigma\) to get (2).

The \(t=1\) native pair mass \(q_{m,1}\) of (1) of the pair-displacement theorem tends weakly to \(\sigma\), so its true seventh cosine tends to the strictly positive interval of (1). For all full roots one can sharpen the weak error to \(O(m/N^2+e^{-cm})\): use the period-uniform pointwise amplitude comparison and the exponential classical area-weighted periodic theorem against the fixed Hölder function \(e^{-2\pi i k\cdot\chi^{-1}x}\); the difference between inverse unstable multiplier and \(|\det(I-DG^m)|^{-1}\) is relative \(O(e^{-cm})\). Its pushforward factor has squared Fourier coefficient. Removing proper roots and same-cycle partners costs another \(O(e^{-cm})\), as in the main theorem. No effective value for this last convergence constant or an actual numerical tower onset is asserted.

For the explicit set \(A_m=\{d:m^{-1} S_m f(d)\ge b\}\), \(b=10^5\kappa^2\), the true squared-sector pair law assigns probability \(1-O(e^{-cm})\), since the mean lies strictly above \(b\) and the Gibbs-factor deviation theorem applies. The selected bare *fraction* satisfies the effective rate bound
\[
 \limsup m^{-1}\log(|A_m|/|\Gamma_m|)\ \le\ -b^2/2 .
\]
Indeed the periodic-orbit pressure of the numerator tilt is \(P_S(s f)\), the denominator rate is \(H\), and the preceding pressure bound with \(s=b\) applies. It is not necessary to assert dissociation modulo each finite periodic group; Haar dissociation enters the pressure estimate before the periodic limit. Independently optimized translation estimators of subexponential diagonal cost put exponentially little mass there by (7) of the pair-displacement theorem. This does not control the remaining signed pair sum or select a microscopic eigenangle process.

**Sources and scope.** FM001 §1 (correct ordinary-midpoint symbol), §3 (5) and §3.1; FM006 §§2,4,5 (pressure cylinder comparison, Green inverse and support of the same symbol); the weighted periodic equidistribution source and the actual per-sector amplitude sources of TRACE651; the companion factor-entropy theorem, source 62f6057d. FM006 (5) already computes an asymptotic pressure curvature in a different potential; it explicitly does not certify its Taylor remainder at this fixed kick. We use a first-order inverse-conjugacy bound for a single bare Fourier coefficient and a sign-insensitive tensor-square diagnostic, not an asserted effective evaluation of FM006 (5).


## 4. The response on the whole temperature interval and a strictly monotone thermometer

Keep \(\tau=10^{-80}\) fixed, but write \(a\in[0,1]\) for Gibbs inverse temperature \(-a\phi\). Accordingly the literal positive pair law uses the two independent weights \(|\beta_{N,m}|^{2a}\); none of these powers changes the physical map. In particular the canonical magnitude and energy correspond to \(a=1/2\) and \(a=1\), while \(a=0\) is bare counting. Write \(z_a(\ell)=\int e^{-2\pi i\ell\cdot y}\,d\pi_a(y)\) and \(M(a)=|z_a(k)|^2\), \(k=(7,0)\).

The homoclinic density underlying the prior all-mode theorem also gives, uniformly in *all* \(\ell\ne0\) and \(0\le a\le1\), its same first response multiplied by \(a\) to error \(<10^{-129}\) at the literal kick. In that proof the density is \(\exp(G_\tau)\) where \(G_\tau\) is the bilateral potential difference under the fundamental translation. For the equilibrium of \(-a\phi\) the exact density is \(\exp(aG_\tau)\): apply the finite periodic translation proof in that source with potential multiplied by \(a\), then take its weak limit. The sum is absolutely Hölder-convergent; this is not exponentiating two singular measures. On the prior coupling disk \(R=10^{-19}\), \(|G_\tau|\le3\cdot10^{11}|\tau|\), uniformly in the torus variable. Multiplication by \(a\in[0,1]\) preserves the bound \(4\cdot10^{11}R\) on the radius-\(R\) sup norm of the density minus one. Its linear coefficient is now \(a B\), where the prior proof gives \(\|B\|_A<130000\). Invariance of \(\pi_a\) under \(S\) gives the same choice of an orbit representative with homoclinic character separation \(>.75\) and hence \(\sup_{\ell\ne0}|z_a(\ell)|<5.34\cdot10^{11}|\tau|\) by the exact density identity. Integrating \(aB\) against this law in place of Haar costs no more than \(130000\cdot5.34\cdot10^{11}|\tau|\). Therefore the uniform first-order error is bounded exactly as before by \(5.5\cdot10^{30}\tau^2<10^{-129}\). The reference uses the positive-character convention; take its conjugate throughout for ours. In particular, with the real \(L=-441\pi^2\kappa/(5\sqrt2)\),
\[
                  |z_a(k)-aL|<10^{-129}.                         \tag{6}
\]
The real-parameter error in (6) alone would **not** justify separating arbitrarily close temperatures by differentiation.

For strict monotonicity we give a separate analytic-in-temperature estimate at this fixed, tiny kick, only for the single smooth test \(e^{-2\pi i k\cdot y}\). The explicit mixing-code pressure disk of *physical_exact_tripling_pressure_sign.md*, “An explicit pressure disk in dimension six”, and the same additional seventh-character tilt bounds in *native_strict_Shannon_collision_gap_and_typical_aperture_rank.md* §1 imply that the function \(g(a)=z_a(k)\) on the real interval extends holomorphically to \(|a|\le R_A=10^{55}\), with \(|g(a)|\le 6\cdot10^{12}\). Here is the full parameter check. Embed one torus as the first of the three independent bare-coordinate factors of that source. Center the true potential at the constant \(H\), so the varying input is \(a(H-\phi)\) in the source eigenvector/coboundary gauge. On the two-sided Markov code the sup and centered-cylinder oscillation constant of \(H-\phi\) is at most \(10^{12}\tau\), at \(\theta_0^j=\lambda^{-j/4}\) for agreement on \([-j,j]\), from that authenticated fixed-map potential bound. The complex character test has sup one and centered variation constant below \(10^4\) by the *same* chord Lipschitz bound as the real cosine there (one input coordinate rather than its two-coordinate sum). For \(|a|\le 10^{55}\), and a complex tilt \(|v|\le10^{-14}\), the two constants of \(a(H-\phi)+v e^{-2\pi i k\cdot y}\) are at most \(10^{-13}+10^{-10}\). Future cohomology in the cited proof costs at most 100. The resulting common Hölder norm is therefore below \(10^{-5}\); the same Riesz contour, with resolvent norm \(<80\) for the unperturbed three-coordinate Markov chain, supplies a simple holomorphic pressure shift logarithm of modulus \(<.06\) on this bidisk, including a neighborhood of its boundary. Two inactive independent coordinates contribute only constants. For real \(a\), the derivative in \(v\) at zero is the equilibrium expectation, by the pressure derivative identity (separate real and imaginary parts/complex linearity). Cauchy in \(v\) gives the stated \(6\cdot10^{12}\) bound on the holomorphic extension \(g\). This only uses a complex spectral perturbation near Haar; it does not call a complex-temperature state a probability.

Since \(g(0)=0\), write \(c=g'(0)\) and \(g(a)=ca+r(a)\). Cauchy on the \(a\)-disk gives for \(0\le a\le1\)
\[
 |r(a)|\le 6.1\cdot10^{-98}a^2,\qquad
 |r'(a)|\le1.3\cdot10^{-97}a,\qquad |c-L|<6.2\cdot10^{-98},     \tag{7}
\]
the last inequality from (6) at \(a=1\). In particular \(|L|=97.9655\ldots\,10^{-80}\). Thus for \(0<a\le1\), differentiation of \(M(a)=g(a)\overline{g(a)}\) on the *real* axis yields the effective uniform bounds
\[
  1.8\cdot10^{-156}\,a < M'(a) < 2.1\cdot10^{-156}\,a .
                                                                    \tag{8}
\]
Indeed \(M'(a)/(2a)=\Re(\overline{g(a)/a}\,g'(a))\), and both complex factors differ from \(L\) by less than \(2\cdot10^{-97}\). This controls the interval all the way to arbitrarily small positive \(a\), beyond a comparison up to a fixed Taylor error. As a function of \(a^2\), \(M\) is therefore bi-Lipschitz on the full closed interval with slopes between \(9\cdot10^{-157}\) and \(1.05\cdot10^{-156}\).

## 5. Exponential separation of actual densities on equal unheated displacement labels

For each fixed \(0\le a\le1\), the previous conditioning lemma applies unchanged to the two-copy period potential \(-a[\phi(x)+\phi(y)]\). The actual \(2a\)-power amplitudes satisfy the required upper reweighting by the same uniform per-sector comparison. The fraction of improper roots and of equal cycles is exponentially small for every such fixed temperature: the maximal normalized one-root probability is \(e^{-(H-O(10^{-58})-o(1))m}\) by the sup period-potential bound, and the number of improper roots is \(O(m e^{Hm/2})\). Thus these conclusions hold before and after the genuine primitive-distinct restriction. For the *single* statistic
\[
 T_m(d)=m^{-1}\sum_{j=0}^{m-1}\cos(14\pi (S^j d)_1)
\]
we have \(q_{m,a}\{|T_m(d)-M(a)|>\epsilon\}\le C_{a,\epsilon}e^{-c_{a,\epsilon}m}\) for every fixed \(\epsilon>0\). For any two fixed temperatures \(a_2>a_1\ge0\), the positive midpoint distance is bounded below using (8):
\[
 M(a_2)-M(a_1)\ \ge\ 9\cdot10^{-157}(a_2^2-a_1^2).
\]
The deterministic midpoint threshold of these two means gives exponential two-sided discrimination, hence Hellinger affinity \(O(e^{-c m})\) and total variation \(1-O(e^{-cm})\). No uniform rate is asserted as the temperatures coalesce.

For the literal pair weights \(|\beta(x)\beta(y)|\) versus \(|\beta(x)\beta(y)|^2\), even the numerical midpoint is unnecessary: use \(T_m(d)\ge10^5\kappa^2\). By (6), the magnitude of the half-temperature seventh coefficient is \(<315.1\kappa\), with \(315.1^2<10^5\); the magnitude of the energy root coefficient is \(>600\kappa\). The former pair probability above this threshold and the latter below are both exponentially small. Both are distinguished from Haar by the still lower threshold \(5\cdot10^4\kappa^2\), since \(|z_{1/2}(k)|>299\kappa\). The entropy bound of TRACE1878 (2) applies with each \(z_a(k)\) or \(M(a)\), giving explicit positive deficits for every fixed \(a>0\). The first original raw *signed* trace, unchanged, is not being read off from any of these classifiers.

**Additional direct source boundaries.** The uniform area Fourier/peak result above is the exact earlier input at \(a=1\); TRACE1921 §1 already proves trivial translation stabilizer for every nonzero fixed temperature without first-response estimates. TRACE1889's collision/Shannon companion already uses the squared seventh harmonic in a different four-leg graph joining. The small-code perturbation disk and its test-tilt constants here are the earlier documented trace-formalism source and that TRACE1889 companion, not unquantified regularity of an arbitrary equilibrium. Our additions are the temperature-uniform first-jet comparison, strict temperature monotonicity at the literal kick, and the exponential two-way distinction of the true equal-clock displacement populations.
