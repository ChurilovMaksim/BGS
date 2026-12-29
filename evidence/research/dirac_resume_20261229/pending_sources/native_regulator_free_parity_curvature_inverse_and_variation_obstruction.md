# One unweighted parity curve recovers the actual spectrum, but its local convergence does not control pairs or the complete form factor

Fix the true zero-characteristic \(U_N\), \(\tau=10^{-80}\), \(N=41^n\). Let \(u_i\) be its cyclically increasing unfolded eigenangles on \(\mathbb R/N\mathbb Z\), with period-\(N\) lifts, and \(d_i=u_{i+1}-u_i\). For any \(N\)-point spectrum \(A\), define the one actual unmarked parity curve
\[
 P_A(L)=\frac1N\int_0^N(-1)^{C_{A,L}(x)}\,dx,\qquad
 C_{A,L}(x)=\#\{u_i(A)\in(x,x+L]\},\quad 0\le L\le N.                   \tag{1}
\]
No regulator, Euler marking, auxiliary data at a different coupling, probing of eigenvectors, or sample of an independently shifted clock appears.

**Exact physical local inversion.** For \(A=U_N\) and \(0<L<N\), in the sense of signed Radon measures,
\[
 \begin{split}
 P_A''&=\frac4N\sum_{i=1}^{N}\sum_{h=1}^{N-1}
                 (-1)^{h+1}\delta_{u_{i+h}-u_i},\\
 \tfrac14|P_A''|&=\frac1N\sum_{i=1}^{N}\sum_{h=1}^{N-1}
                              \delta_{u_{i+h}-u_i}.                       \end{split}\tag{2}
\]
Every displayed distance is distinct. Thus the variation of the distributional curvature of **one bounded unweighted observable** gives the *absolute actual ordered two-level separation measure*, already locally on any open length interval: there is no cancellation between individual atoms at the given physical pin. The atom signs additionally record odd/even directed rank. In particular with \(p_m=\operatorname{Tr}U_N^m\) and the canonical squared tent \(w\),
\[
 \begin{split}
 |p_m|^2&=N+\frac N4\int_{(0,N)}e^{2\pi i mL/N}\,d|P_A''|(L),\\
 V_N&=\frac1N\sum_{m\ge1}w(m/N)
 +\frac1{4N}\int_{(0,N)}
       \left(\sum_{m\ge1}w(m/N)\cos(2\pi mL/N)\right)d|P_A''|(L).
 \end{split}\tag{3}
\]
The atom at a seam, if one differentiates a globally extended curve, is deliberately excluded. No assumption on a limiting local law is used.

**Full unmarked rigidity against arbitrary competitors.** The restriction of \(P_A\) to \(0<L<R\), for any \(R>\max_i(d_i+d_{i+1})\) with \(R\le N\), determines the actual entire spectrum up to rotation and reflection, even among *arbitrary* \(N\)-point comparison spectra on the same circle counting multiplicity. For all sufficiently large native \(N\) one may take \(R=C N/\log(2N)\) with a fixed constant: the observed angular window thus tends to zero. First extract the positive support locations of the curvature on \((0,R)\), *including both signs*; those not expressible as a sum of two positive locations in this list are exactly the single gaps. Two recovered gaps are neighbors precisely along the observed sums joining them; the correct cycle is the one fixed by these pairs as specified in the proof. Only this one-variable function of one interval length is observed, not all cylinder probabilities.

**Instability with exact native short data.** Conversely fix *any* unfolded separation \(s_0>0\). There are deterministic nonnative simple comparison spectra \(A'_N\) such that, for a sufficiently small fixed \(c>0\), simultaneously
\[
 \begin{split}
 &\det A'_N=\det U_N,\qquad
   \operatorname{Tr}(A'_N)^m=\operatorname{Tr}U_N^m
              \quad(1\le m\le\lfloor c\log N\rfloor),\\
 &\sup_{0\le L\le R}|P_{A'_N}(L)-P_{U_N}(L)|
                \le C(1+R)N^{-1/4}(\log(2N))^{3/2}
                      \quad(0\le R\le N),\\
 &\tfrac14|P_{A'_N}''|((s_0-\varepsilon,s_0+\varepsilon))
                  \ge c_0 N^{1/2}
            \quad\text{for every fixed }0<\varepsilon<s_0
                       \text{ and all sufficiently large }N,\\
 &V_N(A'_N)\ge c_{s_0}N^{1/2}.
 \end{split}\tag{4}
\]
The readout difference bound over very large \(R\) is allowed to be larger than two. In fact all bounded finite-window joint counting tests of the two arrays agree up to \(o(1)\) on fixed interval families, uniformly in the chosen sets of integer outcomes. The arrays have the same possible subsequential *weak* stationary local limits. In particular if \(U_N\) has weak Sine statistics, so do these comparisons; their large unweighted pair excess occurs near a prescribed **positive** unfolded separation, not solely at coincident levels. The comparisons may use the **same actual eigenbasis** and retain all nonconstant projective phase monomials nonalgebraic. More generally one may preserve every polynomial nonvanishing on the actual secular coefficients/conjugates, at any finite list of levels over a prescribed countable coefficient field. One cannot infer variation convergence from local convergence of (1), even adding those exact low traces, determinant and arithmetic noncancellation of individual pair distances. This is not a failure of curvature convergence or universality for the physical Hamiltonian itself.

## 1. Curvature, absence of hidden cancellations and exact short-range reconstruction

For a simple odd spectrum take the real sign section \(f(x)\) which changes sign at every point with \(f(x+N)=-f(x)\). Its arbitrary initial sign cancels:
\(P_A(L)=N^{-1}\int_0^N f(x)f(x+L)\,dx\), exactly as in TRACE2262. Work on its ordinary periodic double circle of length \(2N\) to avoid any endpoint convention. The second derivative of this autocorrelation equals the negative autocorrelation of \(f'\), by periodic integration by parts in distributions. Its jumps are \(2e_i\) at \(u_i\), with \(e_i=\pm1\), \(e_{i+h}=(-1)^he_i\). Each directed pair repeats twice over the double circle with the same product; division by \(2N\) gives the first line of (2) on \((0,N)\). Equivalently, test this identity against a smooth compactly supported function there and sum the two finite jump measures. Near \(L=0\) the actual slope is \(-2\). For a nonsimple competing spectrum, only the distinct sites of **odd** multiplicity flip the sign, so its slope at zero is \(-2M/N\) where \(M\) is the number of such sites. Equality of (1) on an open right neighborhood of zero therefore already forces \(M=N\), hence a simple competitor.

Use the actual all-power projective independence, TRACE2217 (also TRACE1005 in its stated range): a nonconstant integer charge monomial in the actual \(\exp(2\pi i u_i/N)\) is never an algebraic number. In particular the \(N\) *gap lengths* \(d_i\) are linearly independent over \(\mathbb Q\) as real numbers. Indeed if \(\sum a_i d_i=0\) for integral \(a_i\), exponentiation gives a product with exponent vector \(a_{i-1}-a_i\) equal to one. The vector has sum zero, so independence forces it identically zero. Then all \(a_i\) are the same and their original sum is \(a_1 N\), forcing \(a_1=0\). The nonhomogeneous equation \(\sum d_i=N\) is no contradiction. Each oriented proper arc from one point to another is the sum of a distinct nonempty proper contiguous subset of these gaps. Rational independence shows that two different ordered pairs cannot have the same positive distance. Taking total variation in (2) is therefore legitimate. Formula (3) follows by adding the \(N\) diagonal pairs and using symmetry under \(L\mapsto N-L\).

Let \(\mathcal T\) be the support locations in \((0,R)\). Every nonsingleton native arc in \(\mathcal T\) splits at an interior point into two arcs in \(\mathcal T\). No singleton gap can so split, even into lengths of arcs elsewhere, by rational independence. Thus all \(N\) distinct native gaps are recovered. For two distinct recovered gaps \(d,e\), an observed location \(d+e<R\) occurs if and only if those two gaps are adjacent: equality of arc length sums implies equality of their integral indicator vectors. Every actual neighboring pair is visible because of the strict bound on \(R\). Consequently the graph constructed by adding every observed such edge is the \(N\)-cycle on the recovered gap labels. Traversing it fixes the cyclic order up to reversal and cyclic shift. Adding its lengths reconstructs the eigenangles up to rotation and reflection.

There is an extra logical point for an *arbitrary* competitor: it need not initially have distinct pair distances, so its signed atoms might cancel. After using the slope to establish simplicity, let \(\mathcal M\) be the positive additive monoid generated by the \(N\) recovered native gaps, together with zero. Every competing single gap below \(R\) belongs to \(\mathcal M\). Otherwise consider the smallest counterexample among its finitely many gap lengths. Any competing longer-rank arc of that particular length would split into smaller competing singleton gaps, all already in \(\mathcal M\); this is impossible. All contributions there are therefore positive singleton atoms; the atom cannot be hidden by curvature cancellation. The observed support is native and every native location is a sum of native gaps, a contradiction. Conversely each native singleton gap \(d\) is an observed location, so at least one competing arc has length \(d\). Its constituent single gaps are all below \(R\) and hence belong to \(\mathcal M\). Freeness of the native length generators makes this expression of \(d\) exactly the one singleton \(d\). Each of the \(N\) distinct native gaps must therefore occur as a singleton of the competitor; these exhaust its \(N\) gaps. It now also has distinct arc sums, and the same adjacent-pair argument determines its order. This step is essential: merely assuming no collisions for the reference curve would not alone rule out invisible comparisons.

Finally the actual arc discrepancy in unfolded count units is \(O(N/\log(2N))\) by TRACE113 and the short-trace Fejér/Jackson argument in TRACE2262. An open arc from a point to its second successor has exactly one interior level and length \(d_i+d_{i+1}\); by taking endpoint limits in the discrepancy bound, \(d_i+d_{i+1}\le1+O(N/\log(2N))\). Increasing the fixed constant gives the stated \(R<N\) eventually. There is no assertion that a dimension-independent compact observation range always contains the two longest neighboring gaps.

## 2. A comparison that is locally invisible to the true count law

Put \(k=\lfloor N^{3/4}\rfloor\), \(H=N^{1/8}\), and \(J=\lfloor c\log N\rfloor\) with \(c\) small enough that the native uniform short trace bound \(|p_m|\le C b^m\) of TRACE113 gives \(\max_{1\le m\le2J}|p_m|/N=O(N^{-1/2})\). In the unfolded circle choose a center \(y\) whose \(3H\)-neighborhood contains \(O(H)\) original points: average over \(y\), using exact total intensity. Remove all points in this neighborhood, then any additional original points until exactly \(2k\) have been removed. Insert \(k\) distinct points within \(N^{-3}\) unfolded distance of \(y\), and another \(k\) within that distance of \(y+s_0\); for large \(N\) this is inside the cleared neighborhood. A common angular rotation of magnitude \(\le\pi/N\) makes the determinant equal to its native value. It changes no common-origin law, difference, or trace magnitude, and contributes at most \(O(m/N)\) to the normalized complex moment at clock \(m\).

We detail restoration of the *complex* short traces because merely suppressing them or preserving their moduli is weaker. With current angles \(\theta_a\) in radians, use the vectors
\[
 b(t)=(1,\cos jt,\sin jt\,:\,1\le j\le J),\qquad
 h(t)=(t,\sin(jt)/j,-\cos(jt)/j\,:\,1\le j\le J),\quad h'=b
\]
where the displayed trigonometric pairs are interleaved in increasing \(j\). Set
\(T(v)=N^{-1}\sum_a h(\theta_a+b(\theta_a)\cdot v)\), choosing consistent lifts in its first coordinate. Its first derivative at zero is \(G=N^{-1}\sum b(\theta_a)b(\theta_a)^T\). The unrotated replacements change each normalized moment through \(2J\) by \(O(k/N)\); rotation does not change their modulus. Comparing trigonometric matrix entries to the Haar diagonal \(1,\tfrac12,\ldots,\tfrac12\) gives
\[
 \|G-G_{\rm Haar}\|\le C J(N^{-1/2}+k/N)=o(1),\qquad
 \sup_v\|T''(v)\|\le C J^{5/2}.
\]
The second bound uses \(\|b\|_\infty\le C\sqrt J\) and the Euclidean bound \(\sup_t|h''(t)|\le C J^{3/2}\). The target has the same first coordinate and the original real and imaginary \(j\)th moments divided by \(j\) in the remaining coordinates with the displayed signs. Its difference \(\Delta\) from \(T(0)\) satisfies \(|\Delta|\le C(k/N+\sqrt J/N)=O(k/N)\) because \(\sum_{j\ge1}j^{-2}<\infty\). On a ball of radius \(2\|G^{-1}\||\Delta|\) the fixed-inverse Newton map \(v\mapsto v-G^{-1}(T(v)-T(0)-\Delta)\) maps the ball into itself and is a contraction for large \(N\) (\(J^{5/2}k/N\to0\)). It therefore attains the exact target. The resulting circle diffeomorphism \(t\mapsto t+b(t)\cdot v\) has derivative \(1+O(J^{3/2}k/N)=1+O(\delta)\), \(\delta=J^{3/2}k/N=o(1)\), and is strictly increasing. This uses the genuine native Fourier prefix and is the standard finite-inverse mechanism behind TRACE632/1219, not a claim of a new Newton method. Its first coordinate preserves the already correct determinant.

The \(2k\) replacements change (1) by at most \(C R k/N\) for \(L\le R\), by bounding the probability that any deleted or inserted point hits the test window. The common rotation costs zero. For the smooth correction parameterize the target origin by the image of the source origin: its Jacobian differs from one by \(O(\delta)\), and the preimage of a test interval of length \(L\) then has length \(L+O(\delta L)\) with the same initial origin. A discrepant count requires a level in an \(O(\delta L)\)-wide neighborhood of the nominal terminal endpoint. Its mean is \(O(\delta L)\), solely by integrating a fixed set of levels over uniform translation. This proves the parity bound in (4). The same coupling bounds the probability of unequal count vectors for any fixed finite family of translated intervals: their starts as well as their ends move by \(O(\delta R)\) relative to the common origin when all their endpoints are in a fixed \([-R,R]\). The density change costs \(O(\delta)\). Uniform intensities ensure tightness of the point processes; equality up to \(o(1)\) of bounded count tests on fixed rational windows then gives the same weak subsequential laws (any stationary subsequential limit has no atom at deterministic endpoints by the uniform mean bound). The increasingly strong distortion on huge unfolded windows is not concealed by a claim of uniform local-law approximation at every scale.

The two corrected groups still have diameters \(o(1)\), their centers are separated by \(s_0+o(1)\), and every other point is at circular distance \(\ge H\) from the first center eventually, because the diffeomorphism has derivative \(1+O(\delta)\). Thus \(k^2\) distinct-label cross pairs lie inside any fixed positive test neighborhood of \(s_0\). Below we make all oriented distances distinct, so the exact curvature identity applies to the comparison as well.

## 3. Why the actual complete high band of the comparison has to be large

Fix a nonzero nonnegative smooth \(\psi\) compactly supported strictly inside \((5/4,7/4)\), where the true weight \(w\) is bounded below on this support. Use the genuine positive-clock packet
\[
 W_N(x)=N^{-1}\sum_m\psi(m/N)e^{2\pi i m x/N}.
\]
Poisson summation, or repeated finite differences, gives \(|W_N(x)|\le C_b(1+\operatorname{dist}(x,N\mathbb Z))^{-b}\) for each fixed \(b\). On bounded unfolded arguments this converges uniformly to \(W(x)=\int\psi(t)e^{2\pi itx}dt\). Since the argument is not constant on an interval of positive \(\psi\), \(|W(s_0)|<W(0)\) strictly for every prescribed \(s_0>0\). Center \(W_N\) at the first group's center \(y'\). The two groups contribute \(k(W(0)+W(s_0)+o(1))\), of modulus \(\ge c_{s_0} k\). All outside levels cost \(O_b(N H^{-b})=o(k)\), say \(b=8\). The coherent sum cannot be canceled by the surrounding unmodified spectrum even after exact short-trace restoration. Cauchy--Schwarz on the *true band* gives
\[
 \left|\sum_i W_N(u_i(A'_N)-y')\right|^2
 \le V_N(A'_N)\sum_m\frac{|\psi(m/N)|^2}{w(m/N)}
 \le C N V_N(A'_N),
\]
with zero-over-zero terms omitted. This proves the last bound in (4).

The corrected spectrum is simple. In its self-inversive secular coefficient space, fixing its determinant and first \(J\) complex traces fixes the two endpoint blocks and leaves the middle real/imaginary coefficient pairs as free coordinates for odd \(N\). Simple circle roots are relatively open there: disjoint inversion-invariant tiny neighborhoods each contain exactly one root after a small self-inversive perturbation, and it must be unitary. Choose such perturbations as small as needed (for instance all root shifts \(<N^{-5}\) unfolded) to retain every geometric and quantitative assertion above. For any prescribed countable base field enlarge it by conjugation and all actual constrained coefficient values at the countably many levels. Choose the free real coordinates in the respective open boxes to be jointly algebraically independent over the resulting countable field. Every finite multilevel polynomial in secular coefficients and conjugates nonzero at the actual spectra is a nonzero polynomial on the same product of affine constraint spaces, so it remains nonzero at these generic choices. This is the qualitative nonvanishing argument used in the paraorthogonal negative comparator, not equality of extra physical data. In particular include the algebraic numbers in the initial field. For each nonconstant charge vector and each nonzero algebraic target take the symmetric product of the charge-minus-target polynomial over all eigenvalue label permutations, clearing determinant powers. TRACE2217 makes this polynomial nonzero at the native pin; it stays nonzero here. Thus (2) also holds for the new arrays. Tiny root perturbations cannot affect the parity estimate since each moved level changes translated interval parity on at most twice its displacement divided by the circumference. One may use the original eigenbasis with any chosen assignment of these simple phases. Neither the actual kick-cat factorization, exact independent long phases, nor a uniform curvature variation bound is among the preserved inputs.

**Prior scope and boundary.** TRACE2262 established the unweighted parity/sign autocorrelation and a weak-Sine harmonic necessity; TRACE2217 supplies all-order native charge independence; TRACE1742 reconstructs algebraic comparison families from a physical ordered ratio by secular monodromy. Here one observes only a bounded common-origin interval curve at the literal pin, obtains the actual local pair measure by variation, and reconstructs against arbitrary competitors, including originally coincident or cancellation-prone ones. TRACE1180 separated weak Poisson from high-band moment behavior in synthetic arrays, TRACE1578 preserved true low traces and a weak microscopic law under a rare near-collision, and TRACE632/1219 already construct high/low canonical comparisons from a true Fourier prefix. The obstruction in (4) simultaneously shadows the *actual unknown local counting law*, restores its exact logarithmic prefix, forces variation blow-up at an arbitrarily prescribed **nonzero** separation, and quantitatively forces the full canonical energy to diverge without long-clock information on the native background. Equality in (2)--(3) is an exact native reduction, not an evaluation of \(V_N(U_N)\) or a derivation of the sine-kernel pair law from weak convergence of \(P_{U_N}\).
