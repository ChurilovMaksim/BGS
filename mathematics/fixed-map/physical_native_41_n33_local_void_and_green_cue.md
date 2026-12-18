# Finite spectral separation by empty windows and the original off-zero Green statistic

**Claim ID:** BGS-TRACE-846. **Status:** scoped project proof with independent internal audit and exact rational guards. Both numerical comparisons concern the literal finite dimension; no native simulation was performed. Put \(N=41^n\), \(T=5N/41\), \(D=N/T=41/5\). The unitary is the original zero-character fixed-strength \(U_N=e^{iN10^{-80}A_N}M_N\). The only quantitative native input is [BGS-TRACE-832](physical_native_41_n33_grouped_first_return.md): at the literal \(N_0=41^{33}\), \(M_{N_0}^T=\omega I\) and \(\operatorname{Re}(\overline\omega\,N_0^{-1}\operatorname{Tr}U_{N_0}^T)>.96415\). No asymptotic version is assumed. The proof below needs only some unit \(\omega\) attaining the indicated lower bound at each dimension.

Write the eigenphases as \(\theta_j\in\mathbb R/\mathbb Z\), and unfold to \(x_j=N\theta_j\) on a circle of circumference \(N\). For a uniform circular origin \(s\) let \(X(s)=\#\{j:x_j\in[s,s+2)\}\), and define \(H_N=\mathbb P_s(X=0)\). For \(x>0\) put \(r=e^{-x/N}\) and
\[
 G_N(x)=\frac{1}{N^2}\sum_{i\ne j}\frac{1-r^2}{|1-r e^{2\pi i(\theta_i-\theta_j)}|^2}.
\]
This is the physical, unweighted off-zero Poisson trace of \(\operatorname{Ad} U_N\), not any high projection of it: [BGS-FM-008](frozen_algebraic_spectral_simplicity.md) gives simple spectrum at every \(41^n\), so omitting \(i=j\) removes all the angle-zero modes. At \(N_0\),
\[
 \begin{array}{c|c|c|c}
 \text{observable}&\text{native lower bound}&\text{Haar-CUE mean upper bound}&
 \mathbb P_{\rm CUE}(\text{observable}\ge\text{native value})\\ \hline
 H_N & .5253 & .022 & <20(.3)^{(N_0-1)/2}\ \text{and }<.34/N_0\\
 G_N(5)& .89 & .68 & <110/N_0
 \end{array}
\]
The two comparisons use the same observables and normalization on both spectra. The CUE probabilities are individual finite-law tails, not claims about repeated native trials or simultaneous selected tests.

**1. From the first return to empty windows.** Define \(\delta=1-\operatorname{Re}(\overline\omega\,N^{-1}\operatorname{Tr}U_N^T)\). Put \(T\) centers at \(c_j=N\arg(\omega)/(2\pi T)+jD\) modulo \(N\) and trim to distance \(a=3/4\) about each. If an eigenphase is at distance \(d\in[0,D/2]\) from its nearest center, its contribution to \(N\delta\) is \(1-\cos(2\pi d/D)\). The trim about \(c_j\) already blocks starts in \([c_j-a-2,c_j+a]\). An outlying point \(c_j\pm d\) can add at most \(\min(2,(d-a)_+)\) length beyond that interval: its blocked starts are the interval of length \(2\) ending at the point, and only the overhang is new. Passing to the circle and taking the union over other trims can only decrease this overhang.

For \(a\le d\le D/2\),
\[
 1-\cos(2\pi d/D)\ \ge\ \tfrac34\min(2,d-a).                 \tag{1}
\]
For a reproducible check, put \(k=2\pi/D\), \(F(d)=1-\cos(kd)-\tfrac34(d-a)\). This is convex on \([a,D/4]\) and concave on \([D/4,11/4]\). Directed Taylor bounds at \(d_0=7/4\) give \(F(d_0)>.014\), \(|F'(d_0)|<.006\): with \(3.14159<\pi<3.14160\), use cosine upper degree \(4\) and sine lower/upper degrees \(7/9\) at \(35\pi/82\), giving \(\cos<.236\) and \(.972<\sin<.975\). On the convex interval every \(d\) lies within \(1\) of \(d_0\), so its tangent is positive. At \(d=11/4\) the cosine upper degree \(8\) at \(55\pi/82\) gives \(\cos<-.51\), hence \(F>.01\). The concave interval is bounded below by the minimum at its endpoints. Beyond \(11/4\) the right-hand side of (1) is constant and the left is increasing. Consequently the blocked fraction is at most \((2a+2)/D+(4/3)\delta\), and
\[
 H_N\ \ge\ \frac{47}{82}-\frac43\delta .                      \tag{2}
\]
At \(N_0\), \(\delta<.03585\), so (2) gives \(H_N>.5253\).

**2. The length-two void probability in true CUE and Sine₂.** The Weyl eigenangle density of Haar \(U(N)\), for ordered-tuple labels made exchangeable, is the squared Vandermonde divided by \(N!\) in normalized circular measure. Expanding this determinant of orthonormal monomials and integrating unused variables gives the ordered factorial densities \(\rho_k=\det[K_N(\theta_i,\theta_j)]_{i,j=1}^k\), with \(K_N(\theta,\phi)=\sum_{m=0}^{N-1}e^{2\pi i m(\theta-\phi)}\). Thus \(\rho_k\le N^k\) by the Gram matrix bound. In unfolded units the projection has intensity \(1\); its kernel modulus at separation \(t\) is \(|\sin(\pi t)/(N\sin(\pi t/N))|\), at least \(|\sin(\pi t)/(\pi t)|\). The density-one Sine₂ projection has exactly the latter modulus. For either projection compressed to a length-two interval \(A\), the void probability is \(\det(I-K_A)\) by the determinantal inclusion–exclusion expansion. The compression is a positive trace-class contraction with trace \(2\).

Let \(c=(22/7)^2\) and \(P(t)=1-ct^2/6+c^2t^4/120-c^3t^6/5040\). For \(0\le t\le9/10\), the alternating sine Taylor bound gives \(\sin(\pi t)/(\pi t)\ge P(t)>0\): the polynomial in \(ct^2\) decreases, and \(P(9/10)=101248838561/1029428750000>0\). Therefore
\[
 \operatorname{Tr}K_A^2\ge\int_0^{9/10}2(2-t)P(t)^2\,dt
 =\frac{15006799577735611328090511657}{9643484317071718750000000000}>\frac{31}{20}.
\]
If a compressed eigenvalue equals \(1\), the void determinant is zero. Otherwise the probability measure assigning mass \(\lambda_j/2\) to each eigenvalue \(\lambda_j\) gives by Jensen \(\operatorname{Tr}K_A^m\ge 2(31/40)^{m-1}\) for \(m\ge1\). Summing the nonnegative logarithmic series yields
\[
 p=\det(I-K_A)\le (9/40)^{80/31}<.022,
\]
where the final inequality is \(9^{80}500^{31}<11^{31}40^{80}\).

For CUE, \(p=\mathbb E H_N\) by translation invariance. Void indicators of disjoint arcs have nonpositive covariance: Hadamard–Fischer applied to the two support blocks of the positive matrix \(I-K_{A\cup B}\) bounds its determinant by \(\det(I-K_A)\det(I-K_B)\); restrict to the finite spans of monomial restrictions on each arc, with identity on the complement. Overlapping arcs have covariance at most \(p(1-p)\) by Cauchy, and overlap for fraction \(4/N\) of the origin pairs. Thus \(\operatorname{Var}_{\rm CUE}(H_N)\le 4(.022)(.978)/N\). Chebyshev at the native lower bound gives probability \(<.34/N_0\).

For the stronger exponential tail, let \(M=(N-1)/2\) (the dimension is odd) and choose a common uniform circular shift \(s\) of the \(M\) disjoint length-two windows \([s+2j,s+2j+2)\), \(0\le j<M\). If \(Y\) is their empty fraction for a given spectrum, then \(\mathbb E_s[Y\mid U]=H_N(U)\), since each start is uniform. As \(0\le Y\le1\), \(H_N\ge.5253\) implies \(\mathbb P_s(Y\ge1/2\mid U)\ge2(.5253)-1=.0506\). Under Haar CUE, for each fixed \(s\) any specified \(k\) windows are jointly empty with probability at most \(p^k\), by the same Hadamard–Fischer inequality applied successively to the disjoint support blocks. Thus a union bound over subsets with \(k=\lceil M/2\rceil\) gives \(\mathbb P_{\rm CUE}(Y\ge1/2\mid s)\le\binom{M}{k}p^k\le(2\sqrt p)^M<(.3)^M\). Integrate in \(s\) and use the conditional lower bound to obtain
\[
 \mathbb P_{\rm CUE}(H_N\ge H_{\rm native})
 \le\mathbb P_{\rm CUE}(H_N\ge .5253)
 <20(.3)^{(N-1)/2}.
\]
The two rational guards are \(4(.022)<.09\) and \(20(.0506)>1\). This law is for the Haar spectrum itself after integrating the auxiliary shift, not for sampling only a fixed grid of windows.

**3. The off-zero Green statistic.** Put \(d_{ij}=N\|\theta_i-\theta_j\|_{\mathbb R/\mathbb Z}\). At \(x=5\), the normalized summand \(p_{N,5}(d)=N^{-1}P_{e^{-5/N}}(2\pi d/N)\) satisfies
\[
 p_{N,5}(d)=\frac{N^{-1}\sinh(5/N)}{\cosh(5/N)-\cos(2\pi d/N)}
 \ge \frac{10}{25+625/N^2+4\pi^2d^2}
 \ge \frac{5}{36}(2-d)_+,\qquad N\ge100 .
\]
Here \(P_r(\alpha)=(1-r^2)/|1-r e^{i\alpha}|^2\). The first inequality uses \(\sinh u\ge u\), \(\cosh u-1\le(u^2+u^4)/2\) on \(0\le u\le .05\), and \(1-\cos v\le v^2/2\). For the second, on the four intervals \([0,.5],[.5,.75],[.75,1],[1,2]\) bound \(2-d\) by \(2,3/2,5/4,1\) and \((2-d)d^2\) by \(3/8,45/64,1,32/27\), respectively. With \(\pi<22/7\) and \(625/N^2\le1/16\) all four denominator products are \(<72\). For \(d>2\) the triangular bound is trivial.

Each eigenphase belongs to the length-two moving window for a fraction \(2/N\) of origins, so \(\mathbb E_s X=2\). Two eigenphases with shortest unfolded separation \(d_{ij}\) belong simultaneously for a fraction \((2-d_{ij})_+/N\) of origins, since \(N>4\). Cauchy on \(\{X>0\}\) then gives
\[
 G_N(5)\ge \frac{5}{36}\mathbb E_s[X(X-1)]
 \ge \frac{5}{36}\bigl(4/(1-H_N)-2\bigr).                     \tag{3}
\]
The native bound \(H_N>.5253\) makes the right-hand side \(>.89\).

In exact finite CUE, integrating \(\rho_2=N^2-|K_N|^2\) against the \(m\)-th difference character gives \(\mathbb E|\operatorname{Tr}U^m|^2=\min(m,N)\) for \(m\ge1\): the coefficient of \(|K_N|^2\) is \((N-m)_+\), and the \(N\) diagonal terms are added. Subtract these diagonals in the absolutely convergent Poisson series and sum \(\sum_{m\ge1}r^m\min(m,N)=r(1-r^N)/(1-r)^2\):
\[
 \mathbb E_{\rm CUE}G_N(x)=1-\frac1N\coth\frac{x}{2N}
       +\frac{1-e^{-x}}{2N^2\sinh^2(x/(2N))}
 \le 1-\frac2x+\frac{2(1-e^{-x})}{x^2}.
\]
The upper bound follows from \(\coth y\ge1/y\), \(\sinh y\ge y\); this right-hand side is also the large-\(N\) CUE limit at fixed \(x\). At \(x=5\) it is \(<.68\).

For the radial tail, in circular probability measure let \(F_N(\theta)=N^{-1}P_{e^{-5/N}}(2\pi\theta)\). Then \(\int F_N=1/N\) and \(0\le F_N\le 2/5+1/N\le .41\), using \(\coth y\le1+1/y\). In the second moment of \(N^{-1}\sum_{i\ne j}F_N(\theta_i-\theta_j)\), the four-distinct-label integral is bounded by the squared mean: partition the positive \(4\times4\) kernel matrix into the two pair blocks and use Hadamard–Fischer. With one shared label, four patterns have \(\rho_3\le N^3\) and each two-kernel integral equals \((1/N)^2\) by integrating out the two unshared labels. They contribute at most \(4/N\) after normalization. With two shared labels, the two patterns have \(\rho_2\le N^2\) and \(\int F_N^2\le .41/N\); they cost at most \(.82/N\). Thus \(\operatorname{Var}_{\rm CUE}(G_N(5))\le4.82/N\). The native–CUE mean separation \(>.21\) gives \(4.82/(.21^2N_0)<110/N_0\).

**4. Exactly conditional consequences.** If the demodulated real first-return floor \(.587\) holds on an unbounded actual \(41\)-power subsequence, (2) gives \(H_N\ge 47/82-(4/3)(.413)>.0225\), incompatible with the density-one Sine₂ void probability \(<.022\). Under uniform recentering this is a bounded local weak-convergence test: the limiting process almost surely has no points at either endpoint, because its intensity is locally Lebesgue. This floor is specific to the displayed void observable; [BGS-TRACE-389](optimal_bounded_trace_revival_witness.md) already supplies a more general bounded local witness for recurrent normalized traces and must not be presented as a new implication here. If instead the floor \(.886\) holds, (2) gives \(H_N>.4211\) and (3) gives \(\liminf G_N(5)>.681\), ruling out matching that one radial CUE value. The radial conclusion is not a conclusion for the original signed canonical band. Persistence of either floor, an unconditional tower limit, and the unmarked BGS sign remain open.

[Exact rational replay](../../computations/verification/replay_bgs_native_n33_local_void_and_green_exact.py) checks the arithmetic thresholds and CUE tail constants using only the Python standard library. It does not recompute the certified first return, check the analytic proof automatically, or test a new native dimension.
