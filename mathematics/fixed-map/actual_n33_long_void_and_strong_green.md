# Actual native length-6.5 voids and stronger radial separation at \(N=41^{33}\)

**Claim:** BGS-TRACE-1131.

**Finite only.** Use the exact literal \(U_N=e^{iN10^{-80}A_N}M_N\), zero characteristic at \(N_0=41^{33}\), \(T=5N/41\), unchanged TRACE-832 physical first-return floor
\(\Re(\bar\omega\,\operatorname{tr}_N U_N^T)>.96415\).
No new unitary run or dimension is assumed. The actual unfolded length-6.5 empty-window fraction is strictly greater than \(.03002814\); at length 2 it exceeds \(.57880863\) (prior guaranteed \(.5253\)). Haar CUE and Sine₂ mean length-6.5 voids are less than \(0.000010648\). The unweighted off-zero Green statistic is \(>1.566\) at radial parameter \(9/5\) (Haar-CUE mean \(<.405\)); at the old parameter 5 the improved native floor is \(>1.135\) (prior \(>.89\)). These are finite native spectral observables, not a full \(V_N\) or an infinite fixed-pin result.

## 1. Optimized overhang covering

Work on the unfolded circle of length N, let \(D=N/T=41/5\), and use the exact T fold centers from the demodulator \(\omega\). For each eigenphase let \(d\in[0,D/2]\) be its distance to its nearest center. The genuine total mean cosine deficit is \(\delta=N^{-1}\sum_j[1-\cos(2\pi d_j/D)]<.03585\). Fix \(a=7/20=.35\). For a forward window of length \(b\), a core interval of radius a at a center blocks a range of starts of length \(b+2a\). A point at distance d from that center adds at most \((d-a)_+\) to this blocked start measure, regardless of b (one may also cap at b). Taking circular unions of the core intervals and all the overhangs can only lower this summed coverage. The deterministic improved guard is
\[
 1-\cos(2\pi d/D)\ \ge\ \frac{39}{100}(d-a)_+
                       \qquad(0\le d\le D/2).                      \tag{1}
\]
To verify, let \(k=2\pi/D\), \(\lambda=39/100\), \(F(d)=1-\cos(kd)-\lambda(d-a)\). On \([a,D/4]\) the function is convex. Use the tangent at \(d_0=7/10\): alternating Taylor at \(kd_0=7\pi/41\) gives \(F(d_0)-\max_{[a,D/4]}|d-d_0|\,|F'(d_0)|>.00178\), with exact rational enclosures below. On \([D/4,D/2]\) it is concave, and both endpoint values are positive (respectively \(1-\lambda(D/4-a)\) and \(2-\lambda(D/2-a)\)). For \(d<a\) the assertion is automatic. This guard has no artificial cutoff at the original length 2.

Thus for **every** bounded window length b at this actual N, its sharp uniform-origin void law satisfies
\[
 H_N(b)\ \ge\ 1-\frac{b+7/10}{41/5}-\frac{100\,\delta}{39}.            \tag{2}
\]
At the certified finite \(\delta_0=717/20000\) this gives strict floors \(H_N(2)>61701/106600\) and \(H_N(13/2)>3201/106600\). The same formula is a conditional all-window witness at any other actual dimension where the full first-return floor is proved. In particular persistent demodulated \(\Re q_T>.96415\) would transfer this long-window witness to the corrected orbit determinant zero law by the microscopic \(o(1)\) coupling, and rule out weak Sine₂. The existing corrected-orbit matching constants are asymptotic; we do **not** substitute them as an explicit finite matching error at \(N_0\).

For Haar CUE of dimension \(N_0\) or Sine₂, the length-6.5 void event is contained in the intersection of three disjoint length-two void events. The determinantal Hadamard–Fischer inequality and TRACE-846's rigorously bounded length-two void \(p_2<.022\) give \(p_{6.5}<(.022)^3=0.000010648\), not a Poisson approximation. The infinite Sine₂ use follows by finite-rank approximation of its positive trace-class restriction to the union, with compressions and Fredholm determinants continuous in trace norm.

There is also a finite Haar **empirical fraction** tail: set \(M=\lfloor 2N/13\rfloor\) and cyclically tile with M disjoint length-6.5 windows of common uniform shift. If \(H_N(6.5)\ge.03\), the conditional probability of an empty fraction at least .015 in this tiling is at least \((.03-.015)/(1-.015)=3/197\), using its conditional mean and the upper bound 1. Under CUE disjoint empty flags \(Y_j\) have every joint positive moment at most \(p^{|S|}\), \(p=(.022)^3\), by the same Fischer inequality. Consequently \(\mathbb E 1000^{\sum_j Y_j}\le(1+999p)^M\). Chernoff with \(.015\log1000-999p>.092\) gives
\[
   \Pr_{\rm CUE}\{H_N(6.5)\ge.03\}<66e^{-.092\lfloor2N/13\rfloor}.
\]
This tail concerns the true Haar spectrum after integrating the auxiliary shift; it is not a stochastic claim about the native map.

## 2. Positive ordered-pair statistic with integer count strengthening

Use the original off-zero radial statistic from TRACE-846,
\[
 G_N(x)=N^{-2}\sum_{i\ne j}P_{e^{-x/N}}\!\left(2\pi(x_i-x_j)/N\right)
\]
where \(x_i\) are the unfolded nodes. The pair difference always uses its circular representative. The spectrum is simple in this dimension; no additional diagonal aliases are removed. Write \(d\ge0\) for the shortest unfolded pair distance. For \(N\ge100\), \(x\le5\),
\[
 N^{-1}P_{e^{-x/N}}(2\pi d/N)
   \ \ge\ \frac{2x}{x^2+x^4/N^2+4\pi^2d^2}.                       \tag{3}
\]
This is the same elementary positive hyperbolic/ordinary cosine inequality as in TRACE-846. For \(b=2,x=5\), the cubic \((2-d)(25+625/N^2+4\pi^2d^2)\) is \(<66\) on \([0,2]\): use \(A=401/16, B=1936/49\) in \((2-d)(A+Bd^2)\), its convex piece up to \(2/3\), and its concave tangent at \(23/20\). Thus (3) dominates \((5/33)(2-d)_+\). The count \(X_b\) in the sharp length-b window has exact \(\mathbb E X_b=b\) and
\[
 \mathbb E[X_b(X_b-1)]=N^{-1}\sum_{i\ne j}(b-d_{ij})_+.
\]
Use Cauchy on its support with (2) to get \(G_N(5)>1.13588950\).

For \(b=5/8,x=9/5\), a stronger inequality uses **integer** count sizes. For any integer \(t\ge1\),
\[
 X_b(X_b-1)\ \ge\ 2t X_b-t(t+1)\mathbf1_{\{X_b>0\}},
\]
because \((X_b-t)(X_b-t-1)\ge0\) for positive integer \(X_b\). For \(t=2\), (2) therefore gives \(\mathbb E[X_b(X_b-1)]\ge4b-6[(b+7/10)/D+100\delta/39]\). The cubic \((b-d)(x^2+x^4/N^2+4\pi^2d^2)\) is \(<9/4\) on \([0,b]\), by using \(B=1936/49\), \(A=x^2+x^4/10000\), its convex piece up to \(b/3\), and the concave tangent at \(1/3\). Consequently (3) dominates \((8/5)(5/8-d)_+\) and gives the actual finite \(G_N(9/5)>1.56631894\).

The Haar-CUE mean is bounded by \(1-2/x+2(1-e^{-x})/x^2\) as in TRACE-846, giving \(<.405\) at \(x=9/5\). The same finite variance proof there applies: positive determinantal block bound for four distinct labels, four shared-one-label patterns contributing at most \(4/N\), and two both-shared patterns contributing at most \(2\sup (N^{-1}P_{e^{-x/N}})/N\). At \(x=9/5\), \(N\ge100\), this is \(<6.25/N\). Chebyshev at the native threshold \(1.566\) yields \(<5/N_0\). This is a radial estimate, not the signed full canonical band.

## 3. Exact arithmetic replay

The following standalone Python script uses Fraction for bounds, and floating conversion solely for the post-check output. It replays the geometric, radial, and probability constants, not the independently certified physical return. Explicit failure exceptions are active under optimized mode. Both normal and `-OO` passed, checking tangent \(>.001783437\), the two exact void fractions above, CUE void \(<.000010648\), and Green floors \(1.135889508\) and \(1.566318949\).

The checked script is [the exact finite replay](../../computations/verification/verify_actual_n33_long_void_and_green.py). The displayed rational fractions and deliberately downward-rounded lower thresholds are checked with explicit failure exceptions under both Python execution modes.

No limiting zero process, infinite subsequence, or full \(V_N\) is inferred.
