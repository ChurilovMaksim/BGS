# Maximal zero-prefix spectral calibration: four canonical clocks and a stable hard spacing obstruction

**Proposed BGS-TRACE-2021.** The trace/form-factor statements are universal on the explicitly stated class and the counterexamples are deterministic **passive unitaries**, not the prescribed nonlinear fixed kick. Use the actual project normalization \(w(t)=16(1-4|t-3/2|)_+^2\), \(V_N=N^{-2}\sum_{m\ge1}w(m/N)|\operatorname{Tr}U^m|^2\). Put \(N=2d+1\ge9\). The construction therefore includes every \(N=41^n\).

**Predecessors.** The project-local [October 20 self-inversive countermechanism, §§1--3](../spectral_research/proofs/research_continuation_2026_10_20/selfinverse_countermechanism.md) already discusses exact half-prefix plus determinant reconstruction and almost-half matching prefixes yielding disparate form factors and local statistics. It is an imported source-preserved text, not an independent certification of all its claims; we use no unverified estimate from it. The half-determinant Newton and reciprocal identities are classical; see Saraceno--Monastra, *Exact and semiclassical Husimi distributions of Quantum Map Eigenstates*, [author preprint](https://arxiv.org/pdf/nlin/0105006#page=2), §II, printed p.2, equations (4)--(7). Neither generic prefix nonidentifiability nor those identities are claimed as new. TRACE-2018 (4) supplies the separate one-state moment readout, and its 41-period motif companion already attains the exact target with a shorter zero prefix. The contributions here are the maximal **zero** prefix, exact four-clock canonical formula for its whole class, a calibrated simple determinant-one family with hard gap bounds, and an explicitly controlled near-flat class.

## 1. Exact universal canonical formula on the flat-prefix class

Let \(p_h=\operatorname{Tr}U^h\), \(Q(t)=\det(I-tU)=\sum_{j=0}^N c_jt^j\), \(c_0=1,\ \lambda=\det U\). Suppose
\[
                    p_1=\cdots=p_{d-1}=0,\qquad
                    \alpha=p_d/d=-c_d,\quad a=|\alpha|.
\]
There are no restrictions on \(a\) beyond those implicit in unitarity for this first assertion. Every such unitary satisfies exactly
\[
 \boxed{V_N=F_N(a):=8(1-6/N)^2(1+N^{-2})a^6+
        8(1-2/N)^2(9+N^{-2})a^2(1-a^2)^2.}                         \tag{1}
\]
Only the four clocks \(3d,3d+1,3d+2,3d+3\) can contribute inside the open support of the tent; some of their coefficients may also vanish. Thus this is a full value of the unselected scalar, not a sector subtotal.

**Proof.** From \(Q'/Q=-\sum_{m\ge1}p_m t^{m-1}\) as a formal power series, \(j c_j=-\sum_{h=1}^j p_h c_{j-h}\). The prefix sets \(c_1,\dots,c_{d-1}\) to zero. Complementation of the products of unit eigenvalues gives \(c_{N-j}=c_N\bar c_j,\ c_N=-\lambda\) for odd \(N\). Consequently
\[
 Q(t)=1-\alpha t^d+\lambda\bar\alpha t^{d+1}-\lambda t^{2d+1}
     =1-A(t)-C(t),\qquad A=\alpha t^d-\lambda\bar\alpha t^{d+1},
                       \quad C=\lambda t^{2d+1}.
\]
In the canonical band \(5N/4<m<7N/4\), \(A,C,A^2\) lie below the band and all terms of degree at least \(4d\) lie above it, since \(d\ge4\). In the formal equality \(-\log Q=\sum_{m\ge1}p_m t^m/m\), only \(AC+A^3/3\) contributes. Its four consecutive coefficients are
\[
 \frac{\alpha^3}{3},\quad
 \lambda\alpha(1-a^2),\quad
 -\lambda^2\bar\alpha(1-a^2),\quad
 -\frac{\lambda^3\bar\alpha^3}{3}.                                \tag{2}
\]
The two outer clocks divided by \(N\) are \(3/2\pm3/(2N)\) and the two inner clocks are \(3/2\pm1/(2N)\). After multiplying these coefficients by their respective \(m/N\), squaring moduli and using their **different** sampled weights \(16(1-6/N)^2\) and \(16(1-2/N)^2\), the two paired sums give (1).

If the zero prefix extends one clock further through \(d\), reciprocity gives \(Q(t)=1-\lambda t^N\), so the input is a rotation of the rigid unit clock. Thus \(d-1=(N-3)/2\) is the largest possible exact initial zero prefix of a non-clock unitary once a non-clock example at that length exists. More generally the prefix through \(d\) together with the determinant determines \(Q\), whether or not its entries vanish; that general reconstruction is prior work, not the new assertion.

## 2. Positive realization with fixed determinant, exact target, and hard gaps

For any prescribed \(|\lambda|=1\) and \(|\alpha|=a<1\), this \(Q\) is the determinant of a simple unitary with determinant \(\lambda\). Write
\[
 Q(t)=(1-\alpha t^d)(1-B(t)),\qquad
 B(t)=\lambda t^{d+1}\frac{t^d-\bar\alpha}{1-\alpha t^d}.          \tag{3}
\]
There is no denominator zero on the closed unit disk. For \(t=e^{i\theta}\), \(B(t)\) has modulus one and its continuous unwrapped phase has derivative
\[
 H'(\theta)=d+1+d\,\frac{1-a^2}{|e^{id\theta}-\bar\alpha|^2},
 \qquad
 \frac{N+a}{1+a}\le H'(\theta)\le\frac{N-a}{1-a}.                \tag{4}
\]
Indeed for \(b_z(w)=(w-z)/(1-\bar z w)\) the derivative of \(\arg b_z(e^{iu})\) is the real number \(e^{iu} b_z'(e^{iu})/b_z(e^{iu})=(1-|z|^2)/|e^{iu}-z|^2\). This factor winds once (one zero and no poles in the disk); \(B\) therefore winds \(d+1+d=N\) times. There are exactly \(N\) simple roots of \(B=1\) on the circle. Their inverse phases are the eigenvalues of the diagonal unitary with determinant polynomial \(Q\), normalization \(Q(0)=1\) fixing the scalar. Reciprocal orientation does not change the circular gap multiset.

Between consecutive roots the unwrapped argument of \(B\) advances exactly \(2\pi\), so every unfolded cyclic gap \(g\) obeys
\[
          \frac{N(1-a)}{N-a}\ \le\ g\ \le\ \frac{N(1+a)}{N+a}.       \tag{5}
\]
Let \(\lambda=1\) and \(\alpha=a\) be real. \(F_N(0)=0\), whereas for \(N\ge9\) its second summand alone at \(a=1/3\) is at least \(8(7/9)^2(8/9)^2>8/3\). The function \(F_N\) is strictly increasing on \([0,1/3]\), since \(a^6\) is strictly increasing there and the derivative of \(a^2(1-a^2)^2\) is \(2a(1-a^2)(1-3a^2)\ge0\). There is a unique \(a_N\in(0,1/3)\) on this interval with
\[
                         V_N(U_N(a_N))=8/3.                        \tag{6}
\]
This holds in every odd dimension \(N\ge9\), without an asymptotic approximation to the weight. The parameter is algebraic by (1), and the corresponding unitary eigenvalues are algebraic by (3). Moreover \(a_N\to a_\infty\), the unique solution in \((0,1/3)\) of \(8a^6+72a^2(1-a^2)^2=8/3\), by uniform convergence on that interval and uniqueness. The parameter may vary with dimension; unlike the TRACE-2018 motif construction we do not claim one \(a\) gives exact finite target values in every dimension.

This simple determinant-one family has the maximal flat prefix but is not a cyclic rotation of the unit clock since \(p_d=da_N\ne0\). By (5) its smallest unfolded gap is strictly larger than \(2/3\) and its largest is smaller than \(4/3\). In particular the probability of two points in an interval of length \(1/2\) is exactly zero at every uniform origin in every dimension. For unit-intensity Sine\(_2\), the expected number of ordered distinct pairs there is \(\int_{[0,1/2]^2}(1-|\sin(\pi(x-y))/(\pi(x-y))|^2)\,dx\,dy>0\); thus its probability of at least two points is strictly positive. Interval counts are continuous at configurations with atom-free boundary, which the sine process has almost surely. Therefore the constructed common-origin laws cannot even have a subsequence converging weakly to Sine\(_2\). This is a hard local spacing obstruction besides exactness of the canonical statistic. By TRACE-2018 (4) they also agree with the rigid clock on all Haar mixed one-state polynomial probes with total absolute clock budget \(<d\), and up to superpolynomial error under the specified fixed-degree native pulse; such long-prefix matching still does not identify their microscopic law.

## 3. Two uniform stability results near flatness

Here the passive unitary may have nonzero earlier traces. Put \(\varepsilon=\sum_{j=1}^{d-1}|c_j|\) and \(\alpha=-c_d\), which is no longer necessarily \(p_d/d\). Form \(Q_0\) from \(\alpha,\lambda\) by the sparse formula in §1. Then
\[
                    \|Q-Q_0\|_{\ell^1(\text{coefficients})}
                    \le2\varepsilon                                             \tag{7}
\]
by unit-circle reciprocity, irrespective of how those early coefficients were generated.

First, if \(a=|\alpha|\le A<\infty\), there are constants \(C_A,\varepsilon_A>0\) independent of dimension such that \(0\le\varepsilon\le\varepsilon_A\) implies \(|V_N-F_N(a)|\le C_A\varepsilon\). To show this, truncate formal series above \(K=\lfloor7N/4\rfloor\) and use the sum of absolute coefficients as a submultiplicative norm in \(\mathbb C[t]/(t^{K+1})\). Writing \(Q_0=1-D,\ D=A(t)+C(t)\) as in §1, the least possible degree of \(D\) is \(d\) and \(4d>K\) for \(d\ge4\). Thus \(\|Q_0^{-1}\|\le\sum_{j=0}^3(2A+1)^j=:L_A\) in the truncated algebra, regardless of roots off the circle of the reference polynomial. For \(2\varepsilon L_A\le1/2\), \(\|\log(Q/Q_0)\|\le4\varepsilon L_A\) by the log series. Hence the differences between all canonical-band coefficients \(p_m/m\) and the four-clock reference vector have summed absolute value at most \(4\varepsilon L_A\). The reference vector has \(\ell^1\) norm bounded in terms of \(A\) only, \(|m/N|\le7/4\) there, and \(0\le w\le16\). Expanding the quadratic statistic by the triangle inequality gives the claimed absolute bound. A sufficient condition for small \(\varepsilon\) is \(\sum_{h=1}^{d-1}|p_h|/h=o(1)\), since the first coefficients of \(\exp(-\sum_{h<d}p_h t^h/h)\) through degree \(d-1\) coincide with those of \(Q\), giving \(\varepsilon\le\exp(\sum_{h<d}|p_h|/h)-1\). This is sufficient, not necessary, and is not known for the actual propagator.

Second, assume the strict subunit condition \(a\le A<1\), and \(0<\varepsilon<(1-A)/4\). There is a one-to-one pairing of the true eigenangles with the sparse reference eigenangles in (3) under which every unfolded displacement is at most \((1+A)\delta/(2\pi)\), where
\[
                     \delta=2\arcsin(2\varepsilon/(1-A)).
\]
Indeed \(|Q-Q_0|\le2\varepsilon\) on the unit circle. Use (4) for \(Q_0\). On the two boundaries \(B(e^{i\theta})=e^{\pm i\delta}\) adjacent to each of its \(N\) roots,
\(|Q_0|\ge (1-A)2\sin(\delta/2)=4\varepsilon\). The \(N\) corresponding arcs are pairwise disjoint since \(\delta<\pi\). Both polynomials have the same unit reciprocal coefficient \(c_N=-\lambda\). For any \(\omega^2=c_N\), \(\bar\omega e^{-iN\theta/2}Q(e^{i\theta})\) and the analogous function for \(Q_0\) are real, by reciprocity. The signs for each polynomial agree at the two respective endpoints with those of \(Q_0\). The latter are opposite across its unique simple root on the arc, so \(Q\) has at least one root there. Degree \(N\) implies exactly one root, hence simple, per arc. By the lower derivative bound in (4), the angular distance from the reference root to either endpoint is at most \(\delta(1+A)/(N+A)\), proving the unfolded bound. At \(\varepsilon=0\) use the identical polynomials directly. Thus if \(\varepsilon\to0\) and \(a\le A<1\) along a sequence, all true gaps are \(\ge1-A-o(1)\); the sine local limit is impossible on that subsequence. This conclusion needs control of essentially half the secular coefficients in a **total absolute** norm, not merely pointwise normalized decay, a short trace bound, or an exact scalar plateau.

## 4. Scalar calibration forces spacing exclusion for the entire near-flat class

This consequence is not restricted to the specially constructed \(a_N\). For **every** maximally zero-prefix unitary with \(N\ge41\) and \(V_N\le3\), the modulus \(a=|c_d|\) is \(<9/10\). Indeed if \(a\ge9/10\), the positive first term of (1) is at least \(8(35/41)^2(9/10)^6>151/50>3\). Formula (3) then applies to *this given determinant polynomial*, so its spectrum is simple and all its unfolded gaps exceed \(1/10\) by (5). In particular this holds on the entire exact \(8/3\) level set, not just for the chosen branch.

More generally, for **any** sequence of unitaries at growing odd \(N\) with \(\varepsilon_N=\sum_{j<d,\,j\ge1}|c_j|\to0\) and \(L=\limsup V_N<8\),
\[
             \liminf_N \min_{\text{all cyclic gaps}}g
                    \ \ge\ 1-(L/8)^{1/6}>0 .                       \tag{8}
\]
The necessary a priori bound on the central coefficient is automatic, not a further hypothesis: Newton's identity at \(d\) and \(|p_h|\le N\) give \(a\le (N/d)(1+\varepsilon_N)\). Hence the first stability result applies with some fixed \(A\). Since \(F_N(a)=V_N+o(1)\), its positive first term gives \(\limsup a\le(L/8)^{1/6}<1\). Choose any \(A\) strictly between that limit superior and one and apply the second stability result to give vanishing unfolded root displacements; (5) for the corresponding sparse reference gives (8). This excludes Sine\(_2\) by the same positive-pair test in a sufficiently short interval.

For a concrete dimension-uniform version, if \(N\ge41,\ V_N\le3,\ \varepsilon\le10^{-9}\), then **every unfolded gap is \(>9/100\)**. Indeed the automatic bound gives \(a<3\). At \(A=3\), \(L_A=400\), and the (2) reference vector has \(\ell^1\) norm at most \(2\cdot 3^3/3+2\cdot3\cdot8=66\). The truncated-log comparison bounds its band error by \(1600\varepsilon\) in \(\ell^1\). As \(w(m/N)(m/N)^2\le49\), this gives
\[
 |V_N-F_N(a)|\le 49\bigl(132\cdot1600\varepsilon+
                                (1600\varepsilon)^2\bigr)<1/50.
\]
The bound at \(9/10\) above forces \(a<9/10\). Now use \(A=9/10\) in the root bracketing result; for \(u=20\varepsilon\le1/2\), \(\arcsin u\le2u\), so \(\delta\le80\varepsilon\) and each unfolded displacement is at most \(80\varepsilon\). The minimum gap is greater than \(1/10-160\varepsilon>9/100\). No constant is optimized.

Consequently, if a particular family, including the literal pinned family, has both the canonical limit \(8/3\) *and* weak Sine\(_2\), it must have \(\sum_{j=1}^{d-1}|c_j|>10^{-9}\) for all sufficiently large \(N\) in the odd subsequence under consideration. Otherwise there would be a subsequence with the preceding hard gap at \(V_N\le3\), contrary to strictly positive sine pair occurrence in a window of width \(1/20\). This is a falsifiable necessary condition on actual secular data, not an assertion that the native family meets it, nor a sufficiency claim for any positive lower bound on that mass.

**Boundary.** The crafted and stable classes do not satisfy, nor are they claimed to satisfy, all physical hypotheses on the literal map; indeed the original registered algebraic nonvanishing excludes its exact zero prefix on the 41 tower. No value or sign is assigned to the native \(V_N-8/3\). The theorem shows exactly which flat-prefix and target-scalar evidence can coexist with hard microscopic exclusion, while identifying the separate, much stronger coefficient input needed for the near-flat conclusion.
