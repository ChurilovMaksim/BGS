# Actual power-weighted root phase equidistribution and complex winding decoding

**Registry:** BGS-TRACE-1915. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Ninth-wave actual phase result.** The exact native W6 Wiener scalar graph implies exponential cancellation of every fixed nonzero genuine sector phase harmonic not just under the positive absolute half-density weights (the maintained TRACE625), but under the actual squared energy weights, uniform under all structural characters, and in fact under a broad full interval of real power weights including uniform root counting. Combining this with the generic-clock winding intensity decoder yields a **complex amplitude** decoder, and quantitative phase equidistribution of the actual winding coefficients under their own energy law, jointly with winding masks of controlled (even exponential) Fourier complexity. No claim is made for the unweighted coherent fixed-pin sum. The distinction between weighting a coefficient by its squared modulus and by its original modulus is essential.

## 1. Exact power weights from the real-Planck Wiener graph

Use the literal unchanged map at \(\tau=10^{-80}\), sufficiently large odd N (in particular \(41^n\)), the true finite period groups \(G_m\), \(H_*=\log(3+2\sqrt2)\), and the fixed macroscopic band \(0<a_0<b_0\le5\), \(a_0N\le m\le b_0N\). Write the actual rooted amplitude \(b_m(x)=w_m(x)\zeta_m(x)\), \(w_m=|b_m|\), \(\zeta_m\in\mathbb S^1\), in the exact W6 invariant-character convention including its winding action and common scalar phase. This section uses precisely BGS-TRACE-625, physical_native_exact_wiener_sector_harmonics.md, (W1)–(W6), not a classical substitute for the physical phase. Its real-Planck graph gives on \(G_m\) the exact nonvanishing formula
\[
 b_m(x)=c_{N,m}\lambda^{-m/2}e(N\mathcal S_{\rm wind}(x))
                   \exp A_{N,m}(x),\quad
 A_{N,m}=S_m a_{h_N}+\log(1+R_{N,m}),\quad |c_{N,m}|=1,
\]
where \(a_h=\log\gamma_{\sqrt h}\) with the actual branch at 1. The ordinary bare-torus Fourier Wiener norm is denoted \(\|\cdot\|_{\mathcal A}\). The graph bounds are **on the entire bare torus**
\[
 \|\gamma_{\sqrt h}-1\|_{\mathcal A}<.0002,\qquad
 \|R_{N,m}\|_{\mathcal A}\le .22^m.
\]
The algebra logarithm at 1 gives
\[
 \|a_h\|_{\mathcal A}\le -\log(1-.0002)<.000201,qquad
 \|\log(1+R_{N,m})\|_{\mathcal A}\le-\log(1-.22^m).
\]
Composition with \(L^j\) is isometric on the Wiener algebra, and taking real parts is contractive. Therefore, on the whole band at large N,
\[
      \|\operatorname{Re} A_{N,m}\|_{\mathcal A}
               \le .000201m-\log(1-.22^m)\le \omega m,
                  \qquad \omega=.00021.                     \tag{1}
\]
This includes the **full transverse correction**. The weight on the finite period group is the restriction of the strictly positive scalar extension
\[
  W_m(x)=e^{-H_*m/2}\exp(\operatorname{Re}A_{N,m}(x)).
\]
For every fixed real q its exact powers are defined by the real logarithm of this positive function, and
\[
 \|W_m^{q-1}\|_{\mathcal A}
       \le \exp[-(q-1)H_*m/2+\omega |q-1|m].                 \tag{2}
\]
There is no complex Planck parameter or unproved analytic structural conjugacy here. All these estimates are inherited from the real-base Wiener graph (whose pullback of a physical holomorphic-strip function is in Wiener by the actual small displacement norm).

The maintained W2 bound for a true nonzero physical phase harmonic h, all characters and every Fourier multiplier D is
\[
 \left|\sum_{x\in G_m} w_m(x)\zeta_m(x)^h D(x)\right|
      \le C |h|N e^{C'|h|}\|D\|_{\mathcal A}.                \tag{3}
\]
Here D can also be a function on G_m, with its finite Fourier norm: its characters extend to torus integer characters and the W2 inequality is uniform in each such character. The product norm for finite groups is the convolution algebra norm with probability-normalized Fourier coefficients. Restriction from the torus does not enlarge it. Apply (3) after multiplying by (2). For any real q and any finite-root multiplier D,
\[
 \left|\sum_{x\in G_m} w_m(x)^q\zeta_m(x)^h D(x)\right|
 \le C|h|N e^{C'|h|}
       e^{-(q-1)H_*m/2+\omega|q-1|m}\|D\|_{\mathcal A(G_m)}. \tag{4}
\]
In particular q=2 is already an **absolute** exponential bound, for |h|≤cN and masks with sufficiently small exponential Wiener cost. It is not a relative estimate relying on a huge half-density normalization.

Let \(Z_{q,m}=\sum_{x\in G_m}w_m(x)^q\), and \(p_{q,m}\) the probability proportional to these real positive weights. We have the same definitions using genuine primitive roots \(P_m\). By (1), every w_m lies between \(e^{-H_*m/2-\omega m}\) and \(e^{-H_*m/2+\omega m}\). Both groups have at least \(c e^{H_*m}\) labels, since \(|G_m\setminus P_m|\le O(m e^{H_*m/2})\) by the proper-divisor fixed-point count. Thus
\[
 Z_{q,m},\ Z_{q,m}^{\rm prim}\ge c e^{(1-q/2)H_*m-\omega|q|m}.
\]
The proportion at imprimitive roots, relative to either normalization, is at most \(C m e^{-(H_*/2-2\omega|q|)m}\). This uses the genuine lower modulus also for q<0. Dividing (4) and using this positive removal estimate gives, for full or primitive law,
\[
 \boxed{\ 
 |\mathbb E_{p_{q,m}}[\zeta_m^h D]|
 \le C\|D\|_{\mathcal A}\left[ |h|N
 e^{C'|h|-(H_*/2-\omega(|q|+|q-1|))m}
     +m e^{-(H_*/2-2\omega|q|)m}\right]. \ }                \tag{5}
\]
One may omit the second term for full roots. All constants are uniform for \(|q|\le1000\), and since \(H_*/2-2001\omega>.4\) there is a uniform positive exponential margin on that entire range. In particular q=0 (uniform counting), q=1 (TRACE625 original positive weight), q=2 (actual squared energy) and negative inverse-power weights all have angular cancellation, without any root count moment assumptions. Taking \(1\le |h|\le c_1N\) with sufficiently small fixed c_1 yields a uniform bound \(C e^{-c_2N}\|D\|_{\mathcal A}\). At q=2, \(Z_{2,m}=1+O(e^{-cm})\) and the analogous primitive normalization is likewise (TRACE1249 and imprimitive absolute bound), not just an exponential-order estimate. Conjugation of the amplitude or multiplication of its phase by a fixed structural character does not change the positive probability or the estimate (character powers are absorbed into D). No high-degree eigenphase uniformity is being asserted.

For example, for any character \(\xi\) of G_m the nonzero phase harmonics in \(\mathbb E_{p_{2,m}} \xi(x)\zeta(x)^h\) are exponentially small even when \(\xi\) has an exponentially large frequency. The same applies to a mask on any finite collection of dated root coordinates whose pulled-back Wiener norm is controlled. An ordinary smooth fixed test of a structural root has such control; fixed powers of L in separate arguments can be pulled back isometrically, so do not impose a time-span cost in this norm.

## 2. Generic-clock complex decoding, not just intensity

Retain the actual arbitrary fixed nonzero monomial block columns and generic clock condition \(\gcd(m_j,m_u)\le N/\log^2(2N)\) of BGS's generic-clock winding-information theorem (seventh-wave exact proof). Use the same notation X, A, kernel K, actual f_j (full or true primitive root, sign, fixed character), normalized amplitudes \(a_j=f_j/\|f_j\|_2\), product a(x) and independent positive root energy probability \(p(x)=|a(x)|^2\). No phase independence is assumed. The actual *entire* complex Fourier array of the compatible product is, after division by the product of the counting energies' square roots,
\[
       s_0(\eta)=\sum_{Ax=\eta} a(x),\qquad
       Z=\sum_\eta |s_0(\eta)|^2=1+O(\varepsilon_N),
       \quad s=s_0/\sqrt Z, \quad R=|s|^2.
\]
The inherited Hellinger theorem proves \(\varepsilon_N=\sum_{v\in K\setminus0}\sum_x |a(x+v)a(x)|=O_D(N^{-D})\) for all D. The maximum-p decoder \(d(\eta)\) of that theorem gives
\[
 \delta_N:=\sum_{x\ne d(Ax)}p(x)\le\varepsilon_N/2,\qquad
          \|d_*R-p\|_1\le3\varepsilon_N .
\]
Here the translated intensity distribution on X is close to the physically defined independent energy probability. We now compare the actual phases as well. On each attained offset let \(u(\eta)=a(d(\eta))\). The exact omitted-amplitude sum and its square expansion give
\[
 \begin{split}
 \|s_0-u\|_2^2
 &=\sum_\eta\left|\sum_{Ax=\eta,\ x\ne d(\eta)}a(x)\right|^2\\
 &\le\delta_N+\sum_{x\ne y:\ Ax=Ay}|a(x)a(y)|
       \le3\varepsilon_N/2 .
 \end{split}
\]
Consequently the **complex normalized Fourier array** is close in counting ℓ² to its single decoded native product amplitude:
\[
                 \boxed{\quad \|s-u\|_2\le C\sqrt{\varepsilon_N}
                                        =O_D(N^{-D}) .\quad}  \tag{6}
\]
The last form uses the inherited superpolynomial bound at twice the requested exponent. Normalizing \(s_0\) costs \(O(\varepsilon_N)\) in \(\ell^2\). This is a relative-energy amplitude statement; no assumption that individual phases already decorrelate is made, and no counting ℓ¹ closeness is inferred from (6).

Write \(z_s(\eta)=s(\eta)/|s(\eta)|\) and \(z_u(\eta)=u(\eta)/|u(\eta)|\) at nonzero entries, with arbitrary unit convention at zeros. For all complex numbers s,u,
\[
              |s|\,|z_s-z_u|\le 2|s-u|.
\]
For nonzero s,u this is the triangle inequality after inserting u; cases with a zero entry follow directly. Cauchy and \(\sum |s|^2=1\) now give
\[
        \mathbb E_R |z_s-z_u|\le2\|s-u\|_2 =O_D(N^{-D}),\quad
        \mathbb E_R |z_s^h-z_u^h|\le C|h|\sqrt{\varepsilon_N}. \tag{7}
\]
This expressly covers small or completely cancelled Fourier coefficients; no division by a possibly small coefficient appears in the weighted error. On decoded points of positive p, \(z_u=\prod_j \zeta_{f_j}(d_j(\eta))\), where \(\zeta_{f_j}=f_j/|f_j|\) is the individual actual physical phase including any permitted conjugation or character multiplier. On zero decoded p the phase convention is harmless by (17) of the generic theorem (its total R-mass is \(O(\varepsilon_N)\)).

## 3. Actual joint winding/phase character law

For arbitrary integers \(h_j\) with at least one nonzero entry, independent positive p_j give the exact factorization
\[
 \mathbb E_p\left[\xi(Ax)\prod_j\zeta_{f_j}(x_j)^{h_j}\right]
       =\prod_j\mathbb E_{p_j}
                  [\xi(C_j x_j)\zeta_{f_j}(x_j)^{h_j}]
\]
for every structural character \(\xi\) of the entire common carrier. If at least one charged slot satisfies \(1\le |h_j|\le c_1N\), that factor is exponentially small by (5) with q=2; every other factor is at most one regardless of its charge magnitude. Thus the product has modulus ≤C e^{-c_2N} uniformly for **all** such chars and multi-indices. For arbitrary multipliers D on \(\operatorname{im}A\) use their actual finite Fourier inversion (extension to the ambient carrier is possible, with no norm enlargement by choosing one extension per character). This bounds the expectation with D by \(Ce^{-c_2 N}\|D\|_{\mathcal A}\). The uncharged result is simply the actual positive pushforward q of the previous theorem.

Transport by d_*R using the exact uniform L¹ error: for every such charge vector,
\[
 \left|\mathbb E_R D(\eta)
          \prod_j\zeta_{f_j}(d_j(\eta))^{h_j}\right|
        \le C e^{-c_2N}\|D\|_{\mathcal A}
                   +3\varepsilon_N\|D\|_\infty .           \tag{8}
\]
There is no need to treat the decoder as a smooth function of the offset or analytically expand its phases or even choose canonical real action lifts. This is actual phase information in the decoded labels. For the **actual winding coefficient phase itself**, take \(h_j=h\) all j and use (7):
\[
 \boxed{\quad
 |\mathbb E_R[D(\eta)z_s(\eta)^h]|
       \le C e^{-c_2N}\|D\|_{\mathcal A}
             +C(\varepsilon_N+|h|\sqrt{\varepsilon_N})\|D\|_\infty,
       \quad 1\le |h|\le c_1N.\quad}                        \tag{9}
\]
Equivalently replace R by the raw intensity \(|S_\eta|^2\) of the unnormalized Fourier coefficient vector; its total mass is 1+O_D(N^{-D}) from the seventh-wave theorem, which only changes constants. This is a raw squared-amplitude-weighted signed estimate. It is **not** an estimate of \(\sum S_\eta D(\eta)\) or of the normalized original trace sum on an arbitrary unweighted mask.

In particular for any bounded mask with \(\|D\|_\infty\le1\) and \(\|D\|_{\mathcal A}\le e^{c' N}\) for fixed c'<c_2, (8)–(9) are O_D(N^{-D}) for every requested D, uniformly on generic clocks. For \(0\le D\le1\) such a mask, the actual **unnormalized energy angular mass** satisfies, uniformly over circle arcs I,
\[
  \left|\mathbb E_R[D(\eta)1_{\{z_s\in I\}}]
                   -\mathbb E_R[D(\eta)]|I|\right|=O(1/N).   \tag{10}
\]
Here |I| is normalized Haar length. For completeness use K=floor(c_1 N/3) and the positive Fejér peak F_K with degree K−1. For the unweighted phase law, the small nonzero Fourier moments up to degree K give every 1/K arc probability O(1/K), using the F_K positive peak of height ≳K. Thus the error in replacing an arc indicator by its convolution with the degree <2K quartic-tail positive Jackson kernel \(J_K=F_K^2/\int F_K^2\) is O(1/K) in R expectation, uniformly because the error decays as \((1+K\,\mathrm{dist}(\cdot,\partial I))^{-3}\). Multiplying by any D between 0 and 1 cannot increase this error. For the smoothed arc test, the constant term is |I| and at most O(K) other Fourier coefficients are bounded by one; each weighted phase expectation is superpolynomial by (9). This proves (10). A joint box version for the decoded s-angle vector follows identically by product smoothing and marginal bounds from (8), using O(K^s) terms at fixed s. If one seeks a conditional angular discrepancy after restricting to a mask of small energy, it is the error in (10) divided by that actual mask energy; no lower bound for arbitrary masks is assumed. The observable angles are geometric W6 coefficient phases, **not** the unweighted quantum eigenangles.

## 4. Broad approximate winding masks in the squared-amplitude law

The mask class in (9) includes genuine geometric approximate windows of arbitrary physical widths on the structural winding group, not only exact cosets. To make the complexity explicit, let \(n=2r\) (fixed), contain the actual finite image A in \((\mathbb Z/D\mathbb Z)^n/D\), where \(D=\prod_j|G_{m_j}|\) suffices because every root has coordinates in that denominator grid and all C_j are integer maps. Thus \(\log(2D)=O(N)\) independently of the huge lcm. A half-open coordinate interval in the representative cube has finite Wiener norm \(O(\log(2D))\) by the finite geometric-sum bound, uniformly in its length and endpoints. An arbitrary rectangle in the representative coordinates has norm \(O((\log(2D))^n)\); on the torus a wrapping rectangle splits into at most \(2^n\) such boxes. Restriction to the actual image can only decrease the norm by coalescing characters.

An arbitrary once-counted union of \(K_0\) axis-aligned torus rectangles on this common representative cube, at independently chosen real endpoints and widths, is the disjoint union of cells of the coordinate arrangement obtained by cutting each coordinate at all the finitely many endpoints. Retaining singleton endpoints according to the given conventions costs only O(K_0+1) atoms per coordinate. There are \(O_n((K_0+1)^n)\) disjoint product cells with membership constant on each. Hence its **exact** indicator norm is bounded by
\[
          C_n(K_0+1)^n (\log(2D))^n.                           \tag{11}
\]
No exponential Boolean inclusion–exclusion loss occurs. Arbitrary weighted functions on these cells with absolute value ≤1 have the same estimate, and one may allow nonnegative soft masks by integrating such exact selectors with total coefficient mass bounded by one. Precomposition of the ambient-grid mask with independently chosen but common L-dates on each of its r row coordinates is an automorphism of the ambient product grid, preserving its Wiener norm before restriction to the actual image; no separate row-date invariance of the image is presumed. If all dates agree, the diagonal L-action also preserves the image, by commutation. Thus the cells can describe such dated structural-coordinate observations. We do not assume one common date when it actually varies between separate rectangles: (11) applies in the same representative coordinate system, or one uses a separate exact disjoint decomposition or controlled Fourier norm.

Thus for any fixed K_0 or even \(K_0\le e^{c'N/n}\) with fixed \(c'<c_2\) and its slack absorbing the polynomial factor, (9)–(10) give simultaneous angular cancellation under the actual winding intensity for these geometric approximate masks. These masks can contain arbitrarily many, even an exponential number of actual windings, and can be macroscopic windows; the proof does not estimate their size or their energy as a prerequisite. It controls the **signed phase content** of that selected energy regardless of winding dimension or number of selected labels. This differs from a small-support exact offset theorem or a low-exponent coarse-coset condition. In particular actual complex coefficient phases cannot be responsible for a phase bias correlated with any such controlled approximate geometric mask under the energy law. Frequency phases and wide geometric masks are not restricted to a constant-sized library of exact offsets.

## Scope and limitation

The new physical Wiener use of (W4),(W6) with (W2) supplies (5) for energy and other real power weights; the generic-clock decoder supplies (6)–(7); together they yield (8)–(11) for actual winding-coefficient phase information including arbitrary high structural characters. Fixed phase branches and cancellations at zero coefficient are handled explicitly. Generic clocks have full density among independent tuples, and among nondegenerate signed zero-sum hyperplanes with s≥3 in the sense specified in the generic-clock theorem; the equal-period physical pair is **not** a generic tuple. The one-root phase-harmonic result (5) does hold at every clock on the band.

At the unweighted pin, the coherent sum depends on the \(\ell^1\)-scale of exponentially many Fourier coefficients. The exact complementary problem remains: to strengthen this intensity-weighted phase decorrelation to oscillatory cancellation after the reciprocal square-root weighting \(D\mapsto D/\sqrt R\) (or other actual phase summation), which is generally unbounded on the exponentially spread information spectrum. Equations (6)–(10) cannot justify that step. No full BGS result, no comparison generator, no independence of actual amplitudes or phase rewriting is asserted.

All harmonic, contour and Wiener analytic inputs are retained TRACE625 (W1–W6), and counting energy is TRACE1249/1132; generic intensity/decoder inputs are the exact seventh-wave theorem. The new algebra, complex-array error, phase transfer and approximate-mask costs are proved above. No new external mathematical source is needed.
