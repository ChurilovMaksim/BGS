# Geometric cluster capacity and sharp small-deficiency laws for the physical positive determinant pin

Fix \(0<a<b\), a unitary with \(N\ge2\) eigenlevels \(y_1,\ldots,y_N\) on the circle of unfolded length \(N\), multiplicities allowed, and a single uniform common origin \(x\). Write \(d_N\) for shortest distance. At the physical two *interior* radii of TRACE-2436/2446 the exact positive mark is
\[
 Z_N(x)=e^{-\sum_j Q_N(x-y_j)},\qquad
 Q_N(t)=\log\frac{\sinh^2((b+a)/(2N))+\sin^2(\pi t/N)}
                    {\sinh^2((b-a)/(2N))+\sin^2(\pi t/N)}.
\tag{1}
\]
Uniformly for \(|t|\le N/2\),
\(c_{a,b}/(1+t^2)\le Q_N(t)\le C_{a,b}/(1+t^2)\).
Indeed the difference of the two squared hyperbolic sines is
\(\sinh(b/N)\sinh(a/N)\asymp_{a,b}N^{-2}\); use the two-sided chord bounds on the sine and \(v/(1+v)\le\log(1+v)\le v\). Moreover \(Q_N(t)\sim ab/(\pi^2t^2)\) uniformly whenever \(|t|\to\infty\), \(|t|=o(N)\).

## 1. Positive physical variance equals geometric cluster capacity up to uniform constants

For any partition of **all** eigenlabels into nonempty groups put each group into a circular arc \(I_\nu\) (zero length and the full circumference are permitted), let \(\ell_\nu=|I_\nu|\) and \(n_\nu\) be its number of assigned labels. Define the finite geometric capacity
\[
 {\cal C}(Y)=\inf\sum_\nu(\ell_\nu+\sqrt{n_\nu}).
\]
The cost is unchanged up to absolute constants if the arcs are required to be disjoint apart from endpoints. There are constants depending only on the indicated fixed radii such that for every dimension and configuration
\[
 \mathbb E(1-Z_N)\ \asymp_{a,b}\ \frac{{\cal C}(Y)}N
 \ \asymp_{a,b}\
 \frac1N\left|\left\{x:\ \sum_j\frac1{1+d_N(x,y_j)^2}>1/2\right\}\right|.
\tag{2}
\]
This is an unconditioned two-sided estimate for the actual finite one-sided pin deficit (the ANOVA variance in its previously registered convention); it is not merely the observation that the pin has the same weak limits as positive ratios.

For the upper bound split the sum in (1) into the groups and use \(1-e^{-\sum s_\nu}\le\sum_\nu(1-e^{-s_\nu})\). A group of mass \(n\) on an arc of length \(\ell\) costs at most \(\ell\) inside its arc and at most
\(2\int_0^\infty\min(1,C_{a,b} n/(1+t^2))\,dt=O_{a,b}(\sqrt n)\) outside, since every level is at least the distance to the arc away. Take the infimum. Conversely form the indicated open superlevel set \(T\). By (1), \(1-Z_N\ge c_{a,b}'>0\) throughout \(T\). Every eigenlevel and its fixed-radius neighborhood (radius \(1/2\) suffices) lie in \(T\). If \(T\) is not the whole circle, take each of its components containing labels, let \(\ell\) be its length, \(n\) its number of labels. At its endpoint the potential is \(1/2\) by continuity, but the \(n\) levels in the component contribute at least \(n/(1+\ell^2)\); hence \(n\le(1+\ell^2)/2\) and \(\ell\ge1\). Therefore \(\ell+\sqrt n\le2\ell\). The closures of these finitely many label-carrying components are a disjoint-interior cover of cost \(O(|T|)\); if \(T\) is the whole circle take it as the single arc (cost \(N+\sqrt N\)). This proves all three comparisons. In particular \(\mathbb E Z_N\to1\) iff all the actual labels can be covered at cost \(o(N)\), an explicit geometry of total loss for this bounded detector.

## 2. A sharp upper-pin bridge from the actual close-pair population

For \(0<L<N/4\) and each label define \(B_j=\#\{i:d_N(y_i,y_j)\le2L\}\) and the true positive pair population \(\overline B=N^{-1}\sum_j B_j\), including the diagonal. Then
\[
 \mathbb E(1-Z_N)\ \ge\
 \frac1N\sum_j\frac1{B_j}\int_{-L}^L(1-e^{-B_j Q_N(t)})\,dt
 \ \ge\ \frac1{\overline B}\int_{-L}^L(1-e^{-\overline B Q_N(t)})\,dt.
\tag{3}
\]
No maximal population, determinantal repulsion or second-moment UI is assumed. To prove the first inequality discard contributions from \(|x-y_j|>L\). The function \(g(t)=1-e^{-t}\) is concave, increasing and vanishes at zero. At each \(x\), Jensen with \(n_x\) retained labels yields \(g(\sum Q)\ge \sum_j g(n_xQ_j)/n_x\) (empty sum is zero). Here \(n_x\le B_j\) for each participating \(j\), and \(g(vQ)/v=\int_0^Qe^{-vs}\,ds\) is nonincreasing and convex in \(v>0\). Integrate in \(x\) and use Jensen with the label mean to get (3). An analogous first bound with any common local population upper envelope \(B\ge n_x\) holds for \(g_\gamma(t)=(1-e^{-t})^\gamma,\ 0<\gamma\le1\), by concavity and padding with zeros. The second Jensen in (3) is asserted only for \(\gamma=1\).

Write \(D\) for anchored counting discrepancy on the phase circle (one-sided limits at ties). Every interval of unfolded length \(\ell\) has at most \(\ell+2ND\) and at least \(\ell-2ND\) labels, with endpoint conventions handled by one-sided limits. Put \(M=\max(2,2ND)\). If \(M\to\infty\), \(M=o(N)\), then for every \(1/2<\gamma\le1\)
\[
 \liminf \sqrt M\,\mathbb E[(1-Z_N)^\gamma]
 \ \ge\ C_\gamma(a,b):=\int_{\mathbb R}
      (1-e^{-ab/(\pi^2 t^2)})^\gamma\,dt .
\tag{4}
\]
At the endpoint,
\[
 \liminf\frac{\sqrt M}{\log M}\mathbb E[(1-Z_N)^{1/2}]
 \ \ge\ \sqrt{ab}/\pi.
\tag{5}
\]
In particular \(C_1=2\sqrt{ab/\pi}\) (integrate by parts or use the Gaussian integral). For (4), set \(L=M/\log M,\ B=M+2L\) in the concavity bound \(B^{-1}\int_{-L}^L g_\gamma(BQ_N(t))\,dt\). Rescale \(t=\sqrt B\,u\) and use Fatou and (1). For (5) restrict to \(\sqrt M\log M\le |t|\le M/\log M\). There \(BQ_N(t)=o(1)\) uniformly and \(B\sim M\); (1) gives \(g_{1/2}(BQ_N(t))=(1+o(1))\sqrt{Bab}/(\pi |t|)\). The two symmetric integrals of \(1/|t|\) total \((1+o(1))\log M\). The condition \(L<N/4\) holds eventually.

## 3. All moment orders, physical shifts and the native all-odd rate

For every \(\gamma>0\), uniformly whenever \(M=o(N)\), including bounded \(M\) after adjusting fixed constants, there is the lower bound
\[
 \mathbb E[(1-Z_N)^\gamma]\ \gtrsim_{a,b,\gamma}\
 \begin{cases}
 M^{-\gamma},&0<\gamma<1/2,\\
 M^{-1/2}\log(2+M),&\gamma=1/2,\\
 M^{-1/2},&\gamma>1/2.
 \end{cases}
\tag{6}
\]
Indeed an interval centered at any \(x\) of length \(2M\), once \(2M<N/2\), has at least \(M\) labels. Thus the potential of (2) is at least \(c/M\) pointwise, proving the first case (and bounded \(M\)). To cover \(\gamma>1\), in the label-bearing components of \(T\) use the two bounds \(n\le(1+\ell^2)/2\), \(n\le\ell+M\) from the endpoint and discrepancy. For \(\ell\le\sqrt M\) the former gives \(n\le C\ell\sqrt M\); for \(\ell>\sqrt M\) the latter gives the same. Sum over components to get \(|T|\ge cN/\sqrt M\). On \(T\) every positive power of \(1-Z_N\) has a fixed positive lower bound. If \(T\) is the whole circle this conclusion is immediate. The missing endpoint and intermediate range follow from (4)-(5), or directly with constants by the same truncated integration.

A finite list of fixed unfolded translates \(x+s_i\), possibly with different fixed interior radial pairs, gives pointwise comparable \(1-Z_{N,i}(x+s_i)\): the profiles in (1) are all comparable to \(1/(1+d_N^2)\), their translates by fixed distances still are, and \(1-e^{-u}\asymp\min(1,u)\). Hence \(\mathbb E\prod_i(1-Z_{N,i}(x+s_i))^{\gamma_i}\asymp\mathbb E[(1-Z_N)^{\sum\gamma_i}]\) for nonnegative exponents of fixed positive sum. This is **not** a lower bound for arbitrary signed combinations of Ward tests.

For the literal original odd-dimensional fixed coupling, TRACE-113 and Erdős--Turán as in the cyclic block companion give \(D\ll1/\log N\). In (6) one may replace \(M\) by \(C N/\log N\) for all large \(N\) (the functions on the right are eventually nonincreasing). In particular there is an actual unheated upper bound
\(\mathbb E Z_N\le1-c_{a,b}\sqrt{\log N/N}\); if the real discrepancy is small (4) gives the stronger sharp coefficient bound. This is below 1 at a proved quantitative rate, **not** an \(N\)-independent positive separation from 1 or the one-sided sine upper \(\mathcal M(a,b)\).

## 4. Sharpness including leading constants for the full native-style exponential prefix envelope

On \(N=41^n\) take \(G\mid N\) such that \(G\asymp\log N\) and \(G\log\beta\ge\log N\) for any specified \(\beta>1\), e.g. the next 41-power above \(\log N/\log\beta\). Let \(s=N/G\) and repeat each point of the centered \(G\)-clock \((j+1/2)/G\) exactly \(s\) times. Then \(D=1/(2G)\), \(M=s\). Every positive trace below \(G\) (indeed every trace with \(G\nmid m\)) vanishes, and \(|p_m|\le\beta^m\) holds for every \(m\). These are comparison spectra, not the native map or matches of its actual low traces. The positive ratio is exactly \(e^{-sQ_s(sv)}\) under one common origin inducing a uniform turn \(v\in[-1/2,1/2]\) on the smaller clock; this is the polynomial identity for a complete set of \(G\)-roots before taking the \(s\)-th power. Let \(\mu_\gamma=\int_{-1/2}^{1/2}(1-e^{-sQ_s(sv)})^\gamma dv\). For \(\gamma>1/2\),
\[
 \sqrt s\,\mu_\gamma\longrightarrow C_\gamma(a,b).
\]
Set \(v=t/\sqrt s\); the integrand tends to \((1-e^{-ab/(\pi^2t^2)})^\gamma\) for fixed \(t\ne0\) and is bounded on the expanding range by \(C\min(1,|t|^{-2\gamma})\) using (1) and \(1-e^{-x}\le\min(1,x)\). For \(0<\gamma<1/2\),
\[
 s^\gamma\mu_\gamma\longrightarrow
 (ab)^\gamma\int_{-1/2}^{1/2}|\sin\pi v|^{-2\gamma}\,dv,
\]
by pointwise convergence off zero and the integrable majorant \(C|\sin\pi v|^{-2\gamma}\) from the sine expression in (1).

At \(\gamma=1/2\), \(\sqrt s\,\mu_{1/2}/\log s\to\sqrt{ab}/\pi\). For a direct two-sided bound split into the core \(|v|\le(\log s)/\sqrt s\), the intermediate range up to \(1/\log s\), and the rest. On the core, after rescaling, the integral times \(\sqrt s\) is \(O(1+\log\log s)\) by the same \(\min(1,C/|t|)\) majorant; on the exterior the same order follows by integrating \(C/|\sin\pi v|\). On the intermediate range the rescaled integrand \(\sqrt{s}(1-e^{-sQ_s(sv)})^{1/2}\) is \((1+o(1))\sqrt{ab}/(\pi|v|)\) uniformly. Both sides together give the stated limit. Thus (4)-(5) have optimal leading constants and (6) optimal exponents. The other fixed-shift positive mixed powers share the three orders by the preceding pointwise comparison.

If simple spectra are required, split each repeated level by the same \(s\) distinct centered offsets of magnitude at most \(e^{-N}\) in turns. The \(G\)-root symmetry and the exponential trace envelope persist exactly, \(D=1/(2G)+O(e^{-N})\), and every integral above changes negligibly on the stated scales. Indeed the derivative of the logarithm of each pin factor in turns is \(O_{a,b}(N)\) by (1), so the entire pin changes by \(O_{a,b}(N^2e^{-N})\) uniformly; positive powers on \([0,1]\) are Lipschitz or Hölder with exponent \(\min(1,\gamma)\). Splits can have zero sum to preserve the centered comparator's determinant. The results describe nontrivial actual bounds and a precise limit of what the existing uniform short-time envelope alone can force, not an actual counterexample to BGS.
