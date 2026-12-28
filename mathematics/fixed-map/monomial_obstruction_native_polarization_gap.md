# A genuine-moment obstruction and native exclusion of primitive-polarization collision tensors

**Registry:** BGS-TRACE-1849. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Obstruction from exact moment operators.** A subcubic rank bound, exact one-copy Haar averaging, small operator-Schmidt coefficients and the absence of exact unit eigenvalues outside Haar do not by themselves imply decay of the complementary trace at Heisenberg time. We give an explicit genuine moment model demonstrating this, then prove why its surviving direction fails the two *actual* native anchor tests, uniformly on a growing family of torus polarizations. The comparison ensemble is not the native deterministic map. The native conclusion is a positive gap on the specified family of templates, **not** a gap on all vectors in their span or on all entangled four-leg vectors.

## 1. An exact unitary-moment counterexample to the abstract implication

Write \(H=\mathbb C^N\), \(N\ge3\), and regard \(\mathcal K=\mathrm{End}(H^{\otimes2})\) as an ordinary Hilbert–Schmidt space. Let \(S(x\otimes y)=y\otimes x\), and let \(\Pi\) be the Haar second-moment projector onto \(\mathrm{span}\{I,S\}\). In the coordinate basis \(e_j\) put \(R=\sum_j|e_je_j\rangle\langle e_je_j|\). For the group of monomial unitaries (arbitrary diagonal phases and permutations) the second-moment twirl is the orthogonal projector onto exactly \(\mathrm{span}\{I,S,R\}\). Indeed, diagonal phases force the upper and lower ordered pairs of a nonzero matrix coefficient to have the same unordered multiset. The simultaneous permutations are transitive on equal-index pairs, ordered distinct pairs with the direct alignment, and ordered distinct pairs with the swapped alignment, separately. These give three independent parameters and the displayed spanning set. Its one-copy twirl equals the ordinary Haar depolarizing map by the same phase and transitivity argument.

Since \(R\) is symmetric with trace \(N\), its Haar projection is \(\Pi R=(I+S)/(N+1)\). Equivalently, test separately against \(I,S\) using \(\operatorname{Tr} R=\operatorname{Tr} SR=N\). Thus
\[
 X=\frac{R-(I+S)/(N+1)}{\sqrt{N(N-1)/(N+1)}}\in\Pi^\perp,\quad
          \|X\|_{\rm HS}=1.
\]
Every simultaneous Weyl conjugation fixes \(X\) because all ordinary Weyl unitaries are monomial. It has *exact zero physical total Weyl label*, hence it lies within the genuine ordinary broad aperture. The four one-leg reduced states of the unit Hilbert vector \(\mathrm{vec}(X)\) are \(I/N\): each commutes with the irreducible monomial action or its conjugate. To compute the Schmidt data in \(\mathrm{End}(H)\mid\mathrm{End}(H)\), use the matrix-unit basis. Before normalization the coefficient matrix of \(X\) is
\[
      P_{\rm diag}-\frac{|v\rangle\langle v|+T}{N+1},
      \qquad v=\mathrm{vec}(I),\quad T(E_{ij})=E_{ji}.
\]
It is zero on \(v\), \(N/(N+1)\) on the traceless diagonal, and \(\mp1/(N+1)\) on the symmetric/antisymmetric off-diagonal spaces. Consequently the Schmidt rank is \(N^2-1\) and its largest normalized squared coefficient is \(N/(N^2-1)\).

Choose an ensemble by sampling a monomial Haar unitary with probability \(1-\varepsilon_N\), and a full Haar unitary with probability \(\varepsilon_N\). Its exact positive random-unitary second moment on \(\mathcal K\) is
\[
          M_N=\Pi+(1-\varepsilon_N)|X\rangle\langle X|.
\]
It still has exact one-copy Haar moment, and rank three at every positive power. Its range lies at total zero; cutting to the ordinary broad aperture changes nothing. It also has the usual unitary dilation: embed constant vectors into square-integrable functions on the sampling space, act by the pointwise collective unitary, and compress to constants. This is not a representation as the *specified deterministic native single-fibre step*. With \(\varepsilon_N=e^{-N}\), the complementary eigenvalue is strictly less than one at every level but \((1-\varepsilon_N)^{\lfloor N\rfloor}\to1\); the complementary signed trace does not disappear at Heisenberg time. This refutes the proposed abstract inference even with genuine second moments, physical total-zero support, and the indicated strong Schmidt delocalization of every exceptional complementary mode.

## 2. Two quantitative tests in a fixed basis

If \(U\) is any one-body unitary and \(Q_U=\operatorname{Ad}(U\otimes U)\), then in the preparation basis for \(X\)
\[
 \langle X,Q_U X\rangle_{\rm HS}
   =\frac{\sum_{a,b}|U_{ab}|^4-2N/(N+1)}{N(N-1)/(N+1)}.          \tag{1}
\]
Indeed \(\langle R,Q_U R\rangle=\sum|U_{ab}|^4\) and \(Q_U\) fixes its Haar projection. In the native position basis the actual plane-comb fixed-power estimate gives \(\max|U_{ab}|\le C/\sqrt N\), so \(\sum |U_{ab}|^4\le C^2\); (1) is \(O(N^{-1})\). Thus even after minimizing over an arbitrary unit phase \(\zeta\), \(\|Q_U X-\zeta X\|^2\ge2-O(N^{-1})\). Since \(PX=X\), testing against the unit vector \(X\) gives \(\|(P Q_U P-\zeta I)X\|^2\ge|\langle X,Q_U X\rangle-\zeta|^2\ge1-O(N^{-1})\). This argument retains the last sharp projector. This argument uses the actual position basis, not an arbitrary rotated one.

In any other orthonormal basis the same formula holds with the changed matrix entries. For clarity, if \(M=(|U_{ab}|^2)\), Birkhoff's convex decomposition into permutation matrices gives a permutation \(\sigma\) with \(\sum_a M_{a,\sigma(a)}\ge\sum M_{ab}^2\) by averaging the pairing with \(M\). Choosing phases at the matched entries constructs a monomial \(V\) in that basis with
\[
      N^{-1}\|U-V\|_{\rm HS}^2
             \le2\bigl(1-N^{-1}\sum_{a,b}|U_{ab}|^4\bigr).
\]
Thus a nearly fixed collision template for several generators would force approximate monomial structure in one **common** preparation basis. This elementary criterion alone does not exclude arbitrary \(N\)-dependent bases.

## 3. Native primitive holonomies: the continuum polarization test

Let \(gF=L g\) be the fixed near-identity physical-to-linear structural conjugacy and \(m\) physical Haar area on the two-torus. Write \(f_v(x)=e(v\cdot g(x))\), \(e(t)=\exp(2\pi i t)\), \(v_1=(7,0),v_2=(0,1)\). Let \(R_{v,N}\) be the actual balanced four-leg holonomy action in the convention of TRACE-1318, with signed endpoints \(s=(+,-,+,-)\). Its fixed-winding character theorem gives, in operator norm for each of these fixed \(v\), the native positive anti-Wick approximation with symbol \(\prod_i f_v(x_i)^{s_i}\) and \(o(1)\) error. This assertion is about the original physical coordinates and fixed values of \(v\).

For each primitive \(w\in\mathbb Z^2\), let \(H_w=\{tw:t\in\mathbb T\}\) with its normalized Haar probability \(\nu_w\). Use any integral symplectic polarization \(S_w\) with \(S_w(0,1)=w\), and its finite metaplectic image of the original position basis. Equivalently this is the eigenline basis of the cyclic ordinary Weyl group tangent to \(w\), up to signs, ordering and phases that do not change the collision projector. Denote by \(X_{w,N}\) the above normalized Haar-subtracted template in this basis. Then, for every fixed \(0<\beta<1\), there exists a positive \(c\) such that at every sufficiently large tower level
\[
   \inf_{\substack{w\ {\rm primitive}\\0<|w|\le N^\beta}}
   \ \sum_{j=1}^2\ \min_{|\zeta|=1}
       \|(R_{v_j,N}-\zeta I)X_{w,N}\|^2\ \ge c.                    \tag{2}
\]
The lower constant is not numerically evaluated. A change to a fixed equivalent Euclidean norm on integer directions does not affect the result. The onset may depend on \(\beta\).

Here is the classical functional behind (2). Write
\[
 K_v(w)=\int_{\mathbb T^2\times H_w^2}
       f_v(x)\overline{f_v(x+y)}\,
       \overline{f_v(x+z)}f_v(x+y+z)\,dm(x)\,d\nu_w(y)\,d\nu_w(z).
\]
The four arguments have the same transverse coordinate and signed sum zero. A relabeling of the two negative endpoints puts them in the stated sign order. The integral has absolute value at most one. If both \(K_{v_1}(w),K_{v_2}(w)\) had modulus one, each of the two continuous unit-modulus integrands would be constant on the full support, hence identically one by taking \(y=0\). For all \(x,t,t'\), the additive parallelogram of \(g\) on the \(w\)-fiber then lies in the finite kernel of both characters, \(\{(j/7,0):0\le j<7\}\). The parameter domain is connected and the parallelogram vanishes at \(t=0\), so it vanishes everywhere on the torus. Taking \(y=tw,z=t'w\) at fixed \(x\) shows that the map \(t\mapsto g(x+tw)-g(x)\) is a continuous homomorphism from the circle to the two-torus. Its integer slope equals \(w\) by homotopy invariance of the induced map on fundamental groups. Thus \(g(x+tw)=g(x)+tw\). In particular \(\mu=g_*m\) is invariant under translation by \(H_w\). Since \(\mu\) is also invariant under \(L\), it is invariant under the circle in direction \(Lw\). These rational directions are independent: the native cat has irrational eigendirections. The two circles generate the whole torus, forcing \(\mu\) to be Haar. This contradicts the actual TRACE-1307 collision bound \(D_2<2\): independent Haar structural centers have Haar signed total and collision dimension exactly two.

The gap in this classical argument is uniform over all primitive integer directions. If \(|w|\to\infty\), their circle measures converge weakly to full torus Haar measure; the nonzero annihilating Fourier lattice is \(\mathbb Z w^\perp\), of shortest length \(|w|\). Hence \(K_v(w)\) converges to the same full-torus parallelogram integral with \(y,z\) independent Haar. If both limiting moduli were one, the preceding parallelogram argument for every \(y,z\in\mathbb T^2\) would make \(g\) a translation of a continuous group homomorphism; homotopy to the identity makes that linear part the identity. Again \(\mu\) would be Haar. The remaining bounded primitive directions form a finite set and have already been excluded individually. In particular \(\inf_w\sum_j(1-|K_{v_j}(w)|)>0\).

## 4. Uniform finite-to-classical comparison of the actual pure preparations

The unnormalized collision \(R_w\) has Hilbert–Schmidt norm \(\sqrt N\), whereas \(\|\Pi R_w\|^2=2N/(N+1)\). Thus \(X_{w,N}\) is \(O(N^{-1/2})\) in Hilbert norm from \(\mathrm{vec}(R_w)/\sqrt N\), uniformly in the basis. In the original position and signed incoming conventions, the latter state is exactly the four-party vector
\[
                      N^{-1/2}\sum_{j\bmod N}|j,j,j,j\rangle ,
\]
where the two negative legs are conjugate Hilbert spaces, not independently resampled centers.

For completeness, its ordinary anti-Wick expectations tend to the probability on the torus of tuples with all positions equal, and momenta satisfying \(p_1-p_2+p_3-p_4=0\); the common position and three free momenta have Haar law. Check a physical Fourier harmonic \(\prod_i e(a_i q_i+b_i p_i)\). The four finite Weyl factors translate their respective position indices by \(s_i b_i\), and their modulations all have indices \(a_i\); for a conjugate leg this is the conjugate of the opposite physical harmonic. Nonzero overlap requires all \(s_i b_i\) equal modulo \(N\), and summation over the input \(j\) then requires \(\sum_i a_i=0\bmod N\). On these integer equalities the symmetric Weyl phases multiply to one since the shifts are common and the modulation indices sum to zero. This is precisely the Fourier indicator of the above Haar constraint. For otherwise fixed modes that fail it, the finite sum is zero for large \(N\). The actual positive tensor anti-Wick harmonic differs from the Weyl product by the ordinary initial Gaussian scalar tending to one for each fixed mode. No long-time packet theorem is used.

In the \(S_w\) polarization, apply exact metaplectic Weyl covariance: a fixed physical test label becomes \((a_i',b_i')=S_w^{T}(a_i,b_i)\) in polar coordinates (the usual equivalent Weyl symplectic relabeling gives the same covector statement). Any common affine chart translation contributes a character in the original labels and cancels on the surviving modes, because \(\sum_i(a_i',b_i')=0\). The ordinary sign convention at odd \(N\) has the same property: relative to the symmetric residue Weyls the phase correction under an integral symplectic matrix is a sign character in the label. Indeed modulo two the mixed term in the change of \(a b\) has zero coefficient since the determinant is one, and squared integer entries reduce to linear terms. This character cancels on the same zero total. One may alternatively choose the cyclic Weyl eigenline basis directly; rephasing or ordering the basis vectors cannot affect \(R_w\).

Choose a completion with \(\|S_w\|\le C(1+|w|)\). Indeed, starting from any integral column \(u\) with \(\det(u,w)=1\), add an integral multiple of \(w\) to make its component along \(w\) at most \(|w|/2\) in absolute value; its perpendicular component has length \(1/|w|\). For \(|w|\le N^\beta\) and original Fourier labels in a fixed box, every transformed label and every sum or difference just tested is \(O(N^\beta)=o(N)\) uniformly. Therefore the finite congruences are exactly the integer equalities for all sufficiently large \(N\). The initial anti-Wick damping acts on the *original fixed test modes* before any covariance calculation, not on the possibly large transformed labels. Hence for any fixed physical trigonometric polynomial the expectation converges uniformly in this range to the integral on the transformed continuous constraint. Its four positions are equivalently \(x,x+y,x+y+z,x+z\) for independent \(x\sim m,\ y,z\sim\nu_w\), with the indicated signs. For any fixed continuous physical symbol, approximate uniformly by a fixed trigonometric polynomial first. Both the positive anti-Wick expectation and the continuous probability integral have norm one as functionals, so their approximation error is uniform in \(w,N\). Neither derivatives of \(g\) nor polynomial-frequency Egorov are required.

Apply this to the two actual fixed holonomy symbols, include the Haar subtraction and the operator-norm holonomy approximation. Uniformly for the stated directions, \(\langle X_{w,N},R_{v,N}X_{w,N}\rangle=K_v(w)+o(1)\). Finally for a unit vector and a unitary the squared distance to its closest phase image is \(2-2|\langle X,RX\rangle|\). The uniform classical separation gives (2). In particular, if a true common near-mode had norm distance \(o(1)\) to any member of this family (up to an overall scalar phase), it would contradict (2), by the triangle inequality for the two bounded test unitaries.

## Scope, previous results and what remains

TRACE-1307 (strict physical collision dimension), TRACE-1318 (two fixed native holonomy symbol approximants), the standard native odd-torus Weyl frames/covariance of TRACE-1312 and the canonical position plane-comb bound used in TRACE-433 are the physical inputs. TRACE-455 excludes exact coordinate monomial symmetries; TRACE-1557 concerns a static comparison of different spectra; TRACE-1812 allows other genuinely nonpair near-joining constructions. None is claimed disproved. The elementary comparator is a diagnostic of insufficient premises, not a purported counterexample satisfying all native hypotheses.

The result does not treat arbitrary changing one-body bases, all high-Schmidt states, linear combinations of many polarization templates, or all classical joinings. In particular the elementary Haar fact that only two permutation tensors are *universally invariant under all \(U(N)\)* does not impose Haar invariance under the specific native generators. Proving a rate for those remaining directions, or signed cancellation of their true contributions, still requires a new native argument.
