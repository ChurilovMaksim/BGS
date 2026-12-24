# Fixed-window signed distinct-orbit pair tail between two super-Heisenberg Jackson scales

**Claim:** BGS-TRACE-1153.

**Main conclusion.** For the actual literal fixed map at \(\tau=10^{-80}\), zero character on \(N=41^n\), keep any two **fixed** unfolded intervals \(I_i=[A_i,B_i]\), \(I_j=[A_j,B_j]\). Let \(H\asymp\log N\), choose integers \(N^2/H\ll K_0<K_1\ll N^2\), and use the exact finite Jackson multiplier specified below. In the complete quadratic orbit expansion of the pair covariance with this multiplier, the signed *distinct-geometric-orbit* contribution at scale \(K_1\) minus that at \(K_0\) is
\[
 -\Gamma_{ij}\log(K_1/K_0)+o(1),\qquad
 \Gamma_{ij}=\frac1{2\pi^2}\sum_v s_i(v)s_j(v).
\tag{A}
\]
Here \(s_i(A_i)=-1,\ s_i(B_i)=1\) and zero at other endpoints, with degenerate intervals identically zero; distinct endpoint locations across the two intervals are identified in the sum. This holds (i) in the exact literal W6 orbit expansion, including its imprimitive shores and exact same-geometric subtraction, and (ii) in the explicit TRACE-765 **forward** corrected primitive-only expansion, also after deleting the checked logarithmic primitive insertion library. No symmetrized reciprocal observable is needed for (ii). The nature of the two expansions is not conflated. The whole (unsubtracted) pair covariance increment itself is \(o(1)\). This is an evaluated **full signed pair increment**, not an evaluation of either fixed smoothing pair statistic separately, not a result about an externally randomized preparation, and not a new unconditional canonical \(V_N\) limit.

Examples. If \(I_i=I_j\) has any fixed positive length, \(\Gamma_{ii}=1/\pi^2\). If two intervals share just one endpoint and extend in opposite directions from it, \(\Gamma_{ij}=-1/(2\pi^2)\). With \(K_\nu=\lfloor N^2/H^{\alpha_\nu}\rfloor\) and \(0<\alpha_1<\alpha_0<1\), the logarithm in (A) is \((\alpha_0-\alpha_1)\log H+o(1)\), yielding an explicit signed \(\log\log N\) term. One can take \(K_0\sim N^2\log H/H\), \(K_1\sim N^2/\log H\), obtaining coefficient one on \(\log H\) and the exactly also tracked subtraction \(2\log\log H\). These are **fixed** intervals; this result does not shrink the test's endpoints or assume their centered counts tend to zero. The earlier shrinking-window endpoint cancellation evaluated different increments of different observables; here only the spectral smoothing scale varies and all mixed endpoint covariances of the fixed-window counts are allowed.

## 1. Exact definitions and physical full-pair control

Work with reflected physical eigenangles in unfolded units of period \(N\), consistent with TRACE-1128/1130, and a common uniform root \(x\). The spectral law and the formulas below are invariant under simultaneous reflection. Use \(q_m=N^{-1}\operatorname{Tr}U_N^m\). For an interval \(I_i\), write \(f_i=1_{I_i}\), \(L_i=|I_i|\), \(\widehat f_{i,+}(t)=\int_{I_i}e^{2\pi i t u}\,du\). The ordinary periodic Jackson kernel is the squared degree-\(K\) Fejér normalized to mean one; its coefficient is
\[
 c_{K,m}=(t_K*t_K)_m\big/\sum_\ell t_{K,\ell}^2,\qquad
 t_{K,m}=(1-|m|/(K+1))_+,\qquad c_{K,0}=1 .
\]
Thus \(c_{K,m}=c_{K,-m}\), \(0\le c_{K,m}\le1\), \(c_{K,m}=0\) for \(|m|>2K\). The centered smoothed count is
\[
 X^U_{i,K}(x)=2\Re \sum_{m\ge1} c_{K,m}q_m\widehat f_{i,+}(m/N)e^{2\pi i m x/N}.
\]
The true centered sharp count \(X_i\), and each of its angular Jackson smoothings \(X^U_{i,K}\), have sup norm \(O_i(N/H)\) by the native short trace Fejér cap (TRACE-113 and 1130). The unfolded Jackson first displacement moment is \(O(N/K)\). Translation of a BV compact test has integrated norm at most its variation times the displacement; summing over N exactly uniform labels and dividing by period N gives
\[
 \|X^U_{i,K}-X_i\|_1\le C_i N/K,\qquad
 \|X^U_{i,K}-X_i\|_2^2\le C_i N^2/(H K).
\tag{1}
\]
These estimates also hold for the projected corrected zero angles, since their short-scale cap transfers by the checked uniform angle matching. Consequently the full physical pair product changes by \(O_{i,j}(N^2/(HK_0))=o(1)\) in \(L^1(dx/N)\) between the two K scales. No square integrability bound uniform in N is assumed.

The expectation of their product is the usual exact positive/complex mixed Fourier covariance
\[
 T^U_{K,ij}=2\Re\sum_{m\ge1}\frac{c_{K,m}^2}{N^2}
     \widehat f_{i,+}(m/N)\overline{\widehat f_{j,+}(m/N)}
                  |\operatorname{Tr}U_N^m|^2.
\tag{2}
\]
For an orbit expansion with rooted amplitude \(\beta_m(x)\), its same-geometric-orbit diagonal in (2) is obtained by replacing \(|\operatorname{Tr}U_N^m|^2\) by \(\sum_{F^m x=x}d(x)|\beta_m(x)|^2\), where \(d(x)\) is the geometric least period. This counts all root choices on every repeated orbit as well as on the primitive ones. In the exact W6 expansion this is the original physical same-geometric diagonal, not an asymptotic replacement of the full trace. In the corrected primitive-only expansion the sum runs solely over \(d(x)=m\), with the corrected WKB scalar/feedback; this is a different explicitly known on-orbit coefficient. The signed distinct contribution is by definition the complete remaining off-diagonal covariance in the same expansion, with no phase mask.

## 2. Diagonal asymptotics and the exact endpoint coefficient

For the corrected primitive diagonal, the classical stability-weighted equidistribution bound and elementary exponential repeat subtraction give \(m+O(m\theta^m)\) for fixed \(\theta<1\). In the literal full W6 the exact diagonal is
\[
 m+O(m\theta^m)+O(m^2N^{-2}e^{C m/N^2}+N^{-1}m^3b^m),\qquad b<1
\]
by the checked W6 equation (A) in \(\texttt{physical\_micro\_logdet\_covariance\_signed\_protected\_20261204.md}\). Multiplying by the interval factors in (2) costs \(O_{i,j}(\min(N^{-2},m^{-2}))\) per m; thus the error after summing through \(2K_1\) is \(O_{i,j}(K_1/N^2+N^{-2})=o(1)\) in the literal expansion, and \(O_{i,j}(N^{-2})\) in the corrected primitive one. For the selected corrected library in the broad range, the deleted same-target diagonal is exponentially small: each selected geometric target amplitude is \(O(\Lambda_\eta^{-1/2}5^{-d})\), the total absolute selected geometric amplitude is \(O(W_R)\), and \(d\gg N^{3/5}\); count all m rooted rotations in the above squared diagonal. Hence the same \(m\)-diagonal suffices on the corrected remainder too.

For each positive m,
\[
 \frac{\widehat f_{i,+}(m/N)}N=
        \frac1{2\pi i m}\sum_v s_i(v)e^{2\pi i mv/N}.
\]
Accordingly, substituting m in the diagonal of (2) gives
\[
 \frac1{2\pi^2}\sum_{v,w}s_i(v)s_j(w)
     \sum_{m\ge1}\frac{c_{K,m}^2}{m}\cos(2\pi m(v-w)/N).
\tag{3}
\]
For \(\delta=v-w=0\) the inner sum is \(\log K+C_J+o(1)\), with a common constant independent of K. Indeed write \(n=K+1,\ t_{K,m}=T(m/n)\), \(T(t)=(1-|t|)_+\). Uniform Riemann sums of the bounded compact Lipschitz translates give \(c_{K,m}=C(m/n)+O(1/n)\), \(C=(T*T)/\int T^2\), with support \([-2,2]\), \(C(0)=1\) and Lipschitz. Subtract the ordinary harmonic sum to n; the leftover Riemann sums converge to \(\int_0^2[C(u)^2-1_{u\le1}]du/u\), which is bounded at zero and piecewise continuous. The sum of the \(O(1/n)\) errors against \(1/m\) is \(O(\log n/n)\).

For fixed \(\delta\ne0\) the inner sum is instead
\[
 -\log|1-e^{2\pi i\delta/N}|+O_\delta(N/K).
\]
To see this take \(b_m=(1-c_{K,m}^2)/m\). The normalized tent convolution gives \(\|\Delta^2 c_{K,\cdot}\|_\infty\le C/K^2\) and evenness forces \(|c_{K,1}-1|\le C/K^2\). For \(1\le m\le 2K+1\) this gives \(1-c_{K,m}^2\le C(m/K)^2\) and consecutive difference \(O((m+1)/K^2)\) when \(m\le2K+1\), using zero extension beyond the actual bandwidth. Consequently \(b_1+\sum_{m\ge1}|\Delta b_m|\le C/K\), including the exact \(1/m\) tail. One summation by parts bounds \(|\sum_m b_m e^{2\pi i m\delta/N}|\le C/(K|1-e^{2\pi i\delta/N}|)\), and the ordinary cosine-log series gives the displayed formula. Thus all unequal endpoints cancel to \(o(1)\) between the K scales while the equal endpoints give exactly \(\Gamma_{ij}\log(K_1/K_0)+o(1)\).

The error in (3) from any fixed band \(m\le C_0N\) in the **difference** is \(o(1)\), since the taper difference is \(O((m/K_0)^2)\). The full physical or forward corrected pair increments also have \(o(1)\) contribution from this range: their normalized unweighted trace coefficients are \(O(1)\) there and so the absolute contribution is \(O(N^3/K_0^2)=o(1)\). This explicitly forbids reading (A) as information at \(m\asymp N\); its logarithm comes from the intervening super-Heisenberg heights and both cutoffs vanish beyond \(2K_1\).

## 3. Forward corrected increment: the band-pass radial comparison

This step justifies (ii) at the level of the **original single-shore corrected Fourier polynomial**, not the reciprocal-adjoint hybrid needed for a single sharp pair comparison. Write \(\lambda_a(B_N)=r_a e^{i\vartheta_a}\) and \(\zeta_a=-N\log r_a=O(N^{-1})\) as in TRACE-1130. Let \(W_{i,K}\) be the centered projected-zero angular-only Jackson count, \(Y_{i,K}\) the same with \(\operatorname{Tr}B_N^m\) supplying its forward radial weights, and \(R_{i,K}=Y_{i,K}-W_{i,K}\). Each product field has sup \(O_i(N/H)\): for \(W\) this is the actual capped sharp count, and for \(Y\) the \(k_{K,\zeta}\) convolution with each compact BV test has bounded local sup and quadratic tail \(O_i(N/(K\,d^2))\), by the kernel bounds in the sharp symmetric bridge (they also hold for each individual shore). Sum fixed unfolded shells under the same projected-angle cap. The single-scale radial argument of TRACE-1130 gives \(\|R_{i,K}\|_2=o(1)\) uniformly over the present K; specifically the local error is \(O_i(\sqrt{K/(N^2H)})\) and the spatial tail \(O_i(H^{-1})\). By (1), the angular scale difference is \(o(1)\) in \(L^2\), and so is \(Y_{i,K_1}-Y_{i,K_0}\).

The improvement for the radial **difference** is
\[
 \|R_{i,K_1}-R_{i,K_0}\|_1
 \le C_i(1+\log(K_1/K_0))/N .
\tag{4}
\]
For the proof use \(k_{K,a}(u)=N^{-1}\sum_m c_{K,m}e^{-a|m|/N}e^{2\pi imu/N}\) and the periodic Hilbert transform with multiplier \(-i\,\mathrm{sgn}(m)\). The differentiated kernel is \(\partial_a k=-\mathcal H\partial_u k/(2\pi)\). At fixed \(a\), \(|a|\le C/N\), the Fourier sequence of \(\mathcal H(k_{K_1,a}-k_{K_0,a})\), before the \(1/N\) Fourier normalization, has support \(|m|\le2K_1\), uniformly bounded magnitude, first-difference \(\ell^1\) norm \(O(1)\) and second-difference \(\ell^1\) norm \(O(1/K_0)\). Indeed each tent convolution has these first and second difference bounds by distributing differences to the tent factors. The radial exponential is uniformly bounded, has first difference \(O(N^{-2})\) and second \(O(N^{-4})\) away from zero, where its one cusp is \(O(N^{-2})\); since \(K_i\le N^2\), the product bounds follow. At the sign multiplier's zero cusp, \(c_{K_1,0}-c_{K_0,0}=0\) and its nearest coefficients are \(O(K_0^{-2})\) by evenness and the second-difference bound; thus the sign multiplication does not damage either bound. Summation by parts on the unfolded circle yields the pointwise minimum
\[
  C\min(K_1/N,\ d(u,N\mathbb Z)^{-1},\
             N/(K_0\,d(u,N\mathbb Z)^2)).
\]
Integrating the three ranges with dividing distances \(N/K_1,N/K_0\) yields \(L^1(du)\) norm \(O(1+\log(K_1/K_0))\) for that Hilbert kernel. Move \(\partial_u\) onto the BV test as a finite signed measure and integrate \(a\) from 0 to \(\zeta_a\) (either sign), each of length \(O(1/N)\). Summing the pointwise per-label root \(L^1(du)\) errors and dividing by root circle length N proves (4).

Expand \(Y_iY_j-W_iW_j=R_i Y_j+W_i R_j\) at both scales. Terms with \(R_{*,K_1}-R_{*,K_0}\) cost \(O((1+\log(K_1/K_0))/H)=o(1)\) by (4) and the uniform sup. Terms with a scale difference in \(W\) or \(Y\) times an individual \(R\) cost \(o(1)\) by Cauchy and the preceding \(L^2\) bounds. Thus the **difference of whole pair products** in the forward corrected B model and the corresponding angular-projected model is \(o(1)\) additively in \(L^1\). By (1) the angular model increment itself is \(o(1)\), so the forward radial one is too. We do not infer each individual one-sided sharp pair comparison from (4); the logarithmic gain uses the difference of scales.

Replacing \(\operatorname{Tr}B^m\) by the primitive corrected coefficients in each polynomial costs \(O_i(N^{-\delta})\) in sup by the established short/long split and signed repeat suppression. Multiplying by the uniformly bounded \(L^1\) norm of the other field costs \(o(1)\): the projected sharp \(L^1\) is bounded by the intensity, and the per-scale radial \(L^2\) difference is \(o(1)\). The absolute library deletion of Sections 1–3 of the full-radial shoreline theorem additionally changes each pair product by \(o(1)\) in \(L^1\), by its stronger \(L^2\) estimate and the native \(O(\sqrt{N/H})\) field norm. This completes the proof that the full forward corrected primitive or remaining covariance increment is \(o(1)\) without a reciprocal shore or bounded variance. Subtract (3) from this full increment to give (A) in that expansion. In the original literal W6 expansion the full physical covariance control already followed from (1), so no radial step is used there.
