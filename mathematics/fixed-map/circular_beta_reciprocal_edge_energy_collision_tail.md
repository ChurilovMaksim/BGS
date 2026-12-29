# Sharp collision tail of reciprocal edge energy in every circular beta ensemble

Companion to **Complete reciprocal symmetric-power energy of simple odd circular spectra**, §§1–4 (in particular its pointwise gap bound). This is an exact **finite-dimensional ensemble comparison**, not a prediction or a probability space for the literal fixed native unitary. The constants below may depend arbitrarily on the fixed dimension and on beta. We do not pass to a growing-dimension limit.

Let \(N\ge3\) be odd, \(\beta>0\), and give the labelled angles on the circle the density proportional to \(\prod_{i<j}|e^{it_i}-e^{it_j}|^\beta\) with respect to Lebesgue measure. This defines the circular beta ensemble; the case \(\beta=2\) is the Haar-unitary eigenangle law. Angles are simple almost surely. Order them cyclically; put \(a_i=|P'(e^{it_i})|^{-1}\), \(a_i=b_{i-1}+b_i\) with the unique positive cyclic edges of TRACE-2071, and \(E=\sum_i g_i b_i^2\), where \(g_i\) is the positively oriented angular gap following \(i\), in radians. All weights here are **unnormalized**. By the companion's Eq. (1), this is exactly the full weighted sum of squared symmetric-power characters divided by \(\pi\).

For \(2\le s\le N\) define
\[
  D_s=(s-1)(1+\beta s/2),\qquad H_s=2s-3,\qquad
  p_*=\min_{2\le s\le N}D_s/H_s,\qquad
  e=\#\{s:D_s/H_s=p_*\}-1.
\]
Then \(e\in\{0,1\}\), and, for all sufficiently large \(x\),
\[
 c_{N,\beta}\,x^{-p_*}(1+\log x)^e
 \ \le\ \mathbb P(E>x)\
 \le\ C_{N,\beta}\,x^{-p_*}(1+\log x)^e.                    \tag{A}
\]
In particular, for all real \(p\ge0\), \(\mathbb E E^p<\infty\) **if and only if** \(p<p_*\). At equality the truncated moment grows in order as \((\log x)^{e+1}\) for \(\mathbb E\min(E,x)^{p_*}\). For Haar \(U(N)\), every fixed odd \(N\ge3\) has **exact index \(8/3\)** with no logarithm, so even the third moment diverges although the second is finite. This determines orders, not a leading tail constant, and concerns neither the native \(E\) nor the ratio \(E/\sum a_i^2\).

Indeed direct subtraction gives
\[
 D_{s+1}/H_{s+1}-D_s/H_s=
   \frac{\beta s(s-2)-1}{(2s-3)(2s-1)} .
\]
Thus \(s=2\) is never minimizing (the increment at 2 is \(-1/3\)). Ties arise exactly for \(\beta=1/[s(s-2)]\), \(3\le s<N\), between **only** \(s,s+1\). If the unconstrained turning point lies beyond \(N\), only \(N\) minimizes. In particular every \(\beta>1/3\) has unique minimizing cluster size three, with index \(\beta+2/3\). For \(N=3\), three minimizes for every \(\beta>0\).

## Upper bound: two tagged endpoints and exact gap sectors

Write \(d_{uv}=|e^{it_u}-e^{it_v}|\). If \(g_i>\pi\), its midpoint is at angular distance at least \(g_i/2>\pi/2\) from *every* node. Hence \(|P(e^{ix_i})|\ge(\sqrt2)^N\); the deterministic companion's Eq. (10) gives \(b_i|P(e^{ix_i})|\le c_N\). These contributions to \(E\) are bounded by a constant depending on \(N\). For \(g_i\le\pi\), write \(u=i,v=i+1\). Since \(g_i\le(\pi/2)d_{uv}\) and \(b_i^2\le a_u a_v\),
\[
 g_i b_i^2\ \le\ (\pi/2)\, W_{uv},\qquad
 W_{uv}=d_{uv} a_u a_v
       =\prod_{\{i,j\}:\,\{i,j\}\cap\{u,v\}\ne\varnothing}d_{ij}^{-1}.       \tag{B}
\]
Each incident chord including \(uv\) appears exactly once in the last product. It suffices to bound the tail of each \(W_{uv}\) for two labelled points, without imposing adjacency, then take a finite union. No convexity assumption on \(p\) enters this argument; in particular the stated moment criterion also applies for \(0\le p<1\).

Partition into finitely many cyclic orders and choices of largest gap (ties may be broken by labels). Relabel the first point after that gap at 0 by rotation invariance: integrating out the common origin gives the constant rotation volume. Write \(\delta_1,\ldots,\delta_n\) for the remaining consecutive positive gaps, \(n=N-1\). The ordered coordinate Jacobian is one; the largest gap is \(2\pi-\sum\delta_i\ge2\pi/N\). Thus every angular difference between two of these ordered lifts is between 0 and \(2\pi-2\pi/N\). On that interval the chord is comparable, with fixed \(N\)-dependent constants, to the angular difference. Further subdivide into sectors
\(\delta_{\sigma(1)}\le\cdots\le\delta_{\sigma(n)}\). On each sector a chord between positions \(i<j\) is comparable to the maximum adjacent gap between them. Write
\[
 y_j=\delta_{\sigma(j)}/\delta_{\sigma(j+1)}\quad(j<n),\qquad
 y_n=\delta_{\sigma(n)}/(2\pi).
\]
The Jacobian on the full ordered simplex is \((2\pi)^n\prod_{j=1}^n y_j^{j-1}\), and all \(y_j\in(0,1]\). The original largest-gap constraints may be removed **after** domination by the positive monomials below, to bound the integrals on the full cube.

Join the positions separated by the \(j\) smallest adjacent gaps; the resulting path components are contiguous blocks. Let \(v_j\) be the total number of unordered pairs in common components, and \(h_j\) the number of such pairs incident to at least one of the marked endpoints \(u,v\). Set \(d_j=j+\beta v_j\). Because each pair contributes its largest intervening gap, it contributes \(y_j\) exactly when its endpoints are already in the same component at step \(j\). Including the geometric Jacobian, the probability density in the sector is therefore bounded above by \(C\prod y_j^{d_j-1}\), and \(W_{uv}\le C\prod y_j^{-h_j}\).

For a component of size \(s\ge2\) with \(t=0,1,2\) marks, its contribution to \(d_j\) is \(D_s\); to \(h_j\) it contributes \(0,s-1,2s-3\) respectively. Singletons contribute zero. A one-mark component has \(D_s/(s-1)=1+\beta s/2\ge1+\beta>p_*\), since the size-three two-mark index is \(\beta+2/3\). An unmarked nontrivial component always has positive \(D_s\). Therefore \(d_j-p_*h_j\ge0\) for every \(j\); equality holds **only** when exactly one nontrivial component exists, it contains both marks, and it has minimizing size \(s\), necessarily \(j=s-1\). There are at most \(e+1\) such indices in any sector. This also proves strict integrability for \(p<p_*\) directly by integrating the product of powers of the \(y_j\).

For clarity at the critical exponent, normalize each independent monomial factor on \((0,1)\) to the probability density \(d_j y^{d_j-1}\). If \(h_j>0\), \(y_j^{-h_j}\) then has the exact tail \(X^{-d_j/h_j}\) for \(X\ge1\); if \(h_j=0\) the factor is 1. Noncritical factors have finite joint \(p_*+\epsilon\) product moment for some \(\epsilon>0\) since the sector has only finitely many coordinates. The product of one critical factor has tail \(X^{-p_*}\); the product of two independent critical factors has exact tail \(X^{-p_*}(1+p_*\log X)\) for \(X\ge1\), by a one-dimensional integration (or adding two rate-\(p_*\) exponential logarithms). With no critical factors use Markov with \(p_*+\epsilon\). Otherwise condition on the product \(G\ge1\) of noncritical factors, split into \(G\le X\) and \(G>X\), and use \(\log(X/G)\le\log X\) and the bounded moments of \(G\). This gives \(O(X^{-p_*}(1+\log X)^e)\), including boundary, aliasing across the cut, and sectors on which no optimum cluster can form. Equation (B) and the finite union now prove the upper half of (A).

## Lower bound: isolated and nested physical collisions

For any prescribed \(3\le s\le N\), choose \(s\) consecutive angles with their \(s-1\) internal gaps in \([\rho,(1+\eta)\rho]\), where \(0<\eta<1/10\) is fixed. Integrate their first angle over a fixed short interval; keep all other points, if any, in fixed disjoint arcs at distance bounded below from the cluster and from each other. These are positive-measure configurations. For sufficiently small \(\rho\) their probability is comparable to
\(\rho^{s-1+\beta\binom{s}2}=\rho^{D_s}\): the \(s-1\) gap variables each have width \(\eta\rho\), and each of the internal chords is comparable to \(\rho\). Choose an interior node of the cluster, including its middle node if \(s=3\). Both adjacent gaps there have length comparable to \(\rho\), and \(a_i\asymp\rho^{-(s-1)}\). One of its two incident \(b\)'s is at least \(a_i/2\). Thus \(E\ge c\rho^{-(2s-3)}\). The construction includes \(s=N\) with a large complementary gap; no exterior node is required. Taking a scale proportional to \(x^{-1/H_s}\) with a sufficiently small fixed coefficient proves the lower bound \(c x^{-p_*}\) for any minimizing \(s\).

For a tie between \(s,s+1\) (so \(3\le s<N\)), put \(s\) consecutive angles at internal gap scale \(\sigma\rho\); place the next node at gap scale \(\rho\) after them. More precisely all inner adjacent gaps belong to \([\sigma\rho,(1+\eta)\sigma\rho]\), and the gap to the extra node lies in \([\rho,(1+\eta)\rho]\). Take \(\sigma,\rho\) sufficiently small independently and keep the remaining nodes and free center as above. The probability is comparable uniformly to
\[
 \rho^{D_{s+1}}\sigma^{D_s}.
\]
Indeed the \(s-1\) inner gap volumes, the single outer gap volume, the \(\binom{s}{2}\) inner chords, and the \(s\) additional chords of length comparable to \(\rho\) give exactly these powers. The chosen inner node has
\(a_i\asymp(\sigma\rho)^{-(s-1)}\rho^{-1}\), whence
\(E\ge c\,\sigma^{-H_s}\rho^{-H_{s+1}}\).
Use \(\sigma=2^{-i},\rho=2^{-j}\), \(i,j\) positive integers larger than a fixed constant. The boxes are pairwise disjoint: different \(j\) have disjoint outer-gap intervals, and at fixed \(j\) different \(i\) have disjoint inner-gap intervals. Choose the integer \(L=\lceil\log_2(x/c)\rceil+1\), and for each admissible \(j\) between a fixed constant and (say) \(L/(2H_{s+1})\), take \(i=\lceil(L-H_{s+1}j)/H_s\rceil\). There are \(\asymp L\) such choices, and \(L\le H_s i+H_{s+1}j<L+H_s\). Every chosen box has \(E>x\) and probability \(\asymp 2^{-p_*L}\), since \(D_s=p_*H_s\) and \(D_{s+1}=p_*H_{s+1}\). Summing gives the extra \(\log x\) required in (A). The tail integral \(p\int_0^\infty x^{p-1}\mathbb P(E>x)dx\) for \(p>0\) finishes the moment criterion and the truncated endpoint assertion. For \(p=0\) the moment equals 1.

Only the defining Vandermonde density and deterministic edge identities enter the proof. Neither this tail nor the reference mean and variance determine an asymptotic law of the unmarked native spectrum; in particular a divergent relative variance alone does not exclude concentration in probability.
