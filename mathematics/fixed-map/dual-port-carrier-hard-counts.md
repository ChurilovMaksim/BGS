# Exact dual-port hard counts, carrier averaging, and their sharp pinned obstruction

**Registry:** BGS-TRACE-1827. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Scope.** The identities below hold for a finite unitary matrix with a strictly contractive first block. For the literal fixed-coupling tower take \(Q=\mathrm{Ad}\,U_N|_{I^\perp}\), \(P\) the traceless diagonal in the exact kick eigenbasis, \(n=N^2-1\), \(d=N-1\), \(N=41^j\), using the contraction from TRACE-1363 as in TRACE-1548. Only the identities and the common-uniform-carrier transfers concern the actual model. The sharp finite-field example is a *different* sequence of one-body unitaries, not a counterexample to native BGS. An adjoint phase process is not the one-body Sine₂ process. No pinned canonical limit is evaluated here.

## 1. Two complementary first-return matrices

Write \(P,R=I-P\) for the complementary orthogonal projections, of ranks \(d,n-d\). In the splitting \(P\oplus R\), let
\[
 Q=\begin{pmatrix}A&B\\ C&D\end{pmatrix},\qquad \|A\|<1,\qquad
 V(z)=zQ,\quad W(z)=zD+z^2 C(I-zA)^{-1}B .
\]
For \(|z|=1\) the exterior \(W(z)\) is exactly TRACE-1548's static exterior at carrier \(\overline z\). A unit-modulus eigenvector \(v\) of \(D\) reduces \(Q\): \(Q(0,v)=(0,Dv)\) by preservation of norms, then \(Q^*(0,v)=(0,\overline\lambda v)\) for \(Dv=\lambda v\). The span \(R_0\) of all such eigenvectors is a reducing unitary summand of \(D,Q\), with no coupling to \(P\); it occurs as \(z D|_{R_0}\) identically in both \(V,W\). Delete this summand in the following definition; write \(D_c=D|_{R\ominus R_0}, B_c,C_c\) for the remaining blocks. The spectral radius of finite \(D_c\) is strictly below one (its norm need not be), so
\[
 Y(w)=wA+w^2 B_c(I-wD_c)^{-1}C_c
\]
is analytic across the closed disk. \(W,Y\) are the usual complementary finite-dimensional first-return transfer functions. For real phases \(|z|=1\), each is unitary: e.g. if \(v=(I-zA)^{-1}zBy\), then \(zQ(v,y)=(v,W(z)y)\), so \(\|W(z)y\|=\|y\|\); interchange the blocks for \(Y\). The same graph argument identifies the central eigenspaces of \(V(z),W(z)\), including multiplicity.

For a unitary \(L\) let \(n_L(I)\) count its eigenphases in the indicated oriented interval \(I\) modulo \(2\pi\), with multiplicity. For real \(\alpha\), \(z=e^{-i\alpha}\), \(0<t<\pi\),
\[
\begin{aligned}
 n_{V(z)}((0,t])-n_{W(z)}((0,t])
     &= n_{Y(ze^{-it})}((-t,0]),\\
 n_{V(z)}([-t,0))-n_{W(z)}([-t,0))
     &= n_{Y(ze^{it})}([0,t)).
\end{aligned}                                                    \tag{1}
\]
Thus the full sharp-count error at a *fixed* carrier, including the formerly uncontrolled boundary, is itself an **exact eigenphase count on the \(d\)-dimensional complementary port**, at the far endpoint. Equality does not bound this count below \(d\) at a prescribed carrier.

**Proof.** Remove \(R_0\); it cancels on the left. Consider \(L(\theta,\phi)=(e^{-i\theta}P+e^{-i\phi}R)Q\) on the reduced space and initially \((\theta,\phi)=(\alpha,\alpha)\). Increase both coordinates to \(\alpha+t\). Along the diagonal the spectral crossings of 1 after the start through the end are exactly the eigenphases of \(V(z)\) in \((0,t]\), counted with multiplicity. Take instead the broken path: increase \(\phi\) alone, then \(\theta\) alone. On the first segment Schur elimination of the \(P\) block gives a bijection of \(\ker(I-L)\) with the eigenspace of \(W(z)\) at \(e^{i(\phi-\alpha)}\). On the second, with \(w=e^{-i(\alpha+t)}\) fixed, eliminating \(R\) gives a bijection with the eigenspace of \(Y(w)\) at \(e^{i(\theta-\alpha-t)}\). Both eliminations are valid even at endpoint coincidences.

For precision about crossings, along either segment the derivative is \(L'=-iSL\), where \(S=R\) or \(P\), respectively. At any crossing let \(E=\ker(I-L)\); the compression of \(S\) to \(E\) is positive definite since \(E\cap\ker S=0\). For \(S=R\) this follows from \(\|A\|<1\); for \(S=P\) it follows from the removal of \(R_0\). Thus every eigenphase crossing 1 moves clockwise through it. One elementary verification: in \(E\oplus E^\perp\), expand \(L(s+h)\) at a crossing \(s\). The diagonal \(E\) block is \(I-ih\,ESE+O(h^2)\); both off-diagonal blocks are \(O(h)\), and \(I-L|_{E^\perp}\) is invertible. Schur elimination for a nearby eigenvalue consequently leaves an \(O(h^2)\) correction to the \(E\) block. The near-1 eigenvalues are \(1-ih\nu+O(h^2)\) for eigenvalues \(\nu>0\) of \(ESE\) (use the normal-matrix resolvent of \(I-ih ESE\)); all cross in the same direction. There are finitely many crossing parameters by either segment's explicit Schur condition. Let \(S_0(L)\) denote the sum of principal arguments in \((0,2\pi]\). The difference of its endpoint values minus the continuous change of determinant phase is \(2\pi\) times the number of these clockwise crossings, with the starting point excluded and the ending point included. At a clockwise crossing the sum has a positive jump already at the point itself, exactly this endpoint convention. The continuous determinant phase change for either path is the same, since it is the integral of \(-d\,d\theta-\dim(R\ominus R_0)\,d\phi\). The diagonal and broken-path crossing counts therefore agree. On the broken path the middle corner is counted only by the first segment. This proves the first equality. The second follows by applying it to \(Q^*\) and conjugating the carrier: the two transfer functions for \(Q^*\) are \(W(\bar z)^*, Y(\bar w)^*\) with arguments \(z,w\), respectively. In particular the reflected interval is \([0,t)\), not \((0,t]\).

## 2. Exact isotropic carrier law and microscopic transfer

Let \(d\alpha/(2\pi)\) be Haar measure on a **single scalar carrier**, not on \(U(n)\). If \(F=W\) or \(Y\), \(F\) is analytic across the closed disk and \(F(0)=0\), hence \(\int F(e^{-i\alpha})^m\,d\alpha/(2\pi)=0\) as a matrix for all integers \(m>0\), by the mean-value property. Boundary unitarity gives the same assertion for negative powers. By uniqueness of Fourier coefficients of finite measures (test against vectors and approximate continuous functions by trigonometric polynomials), for every Borel arc \(J\),
\[
 \int E_{F(e^{-i\alpha})}(J)\frac{d\alpha}{2\pi}
         =\frac{|J|}{2\pi}I.
\]
The averaged spectral projection is an **operator identity** for every fixed port vector, not an independence statement. Write \(\Delta_\pm(\alpha,t)\) for the two nonnegative differences in (1). Translating \(\alpha\) by \(\pm t\) gives the sharp equality
\[
  \mathbb E_\alpha|\Delta_\pm(\alpha,t)|
      =\mathbb E_\alpha \Delta_\pm(\alpha,t)=\frac{d\,t}{2\pi}.    \tag{2}
\]
It also follows by subtracting the first intensities of \(V,W\) and using the pointwise interlacing in TRACE-1548; the complementary port gives the stronger pinned identity (1). In particular \(\Pr(\Delta_\pm\ge a)\le dt/(2\pi a)\) for \(a>0\).

For any fixed finite family of bounded intervals in the line coordinate \(u=M\arg\lambda\), compare the count vectors for \(V(e^{-i\alpha}),W(e^{-i\alpha})\) at the **same** uniform \(\alpha\). For sufficiently large \(M\), each interval is built from oriented intervals anchored at zero using their endpoints; central atoms cancel identically. Fixed endpoints may be switched almost surely since both processes have exactly zero mean mass at any fixed angle. By (2) and the union bound the vectors coincide with probability at least \(1-(d/(2\pi M))\sum |u|\), with the sum over the distinct required nonzero endpoints. No eigenvalue matching is asserted within a cell. In particular at the adjoint spacing \(M\asymp n=N^2-1\) the failure probability is \(O(1/N)\); for \(N=41^j\) and a single common carrier across all levels the failure probabilities are summable. By Borel–Cantelli each fixed rational interval eventually has exactly matching counts for almost every carrier, simultaneously for the countable rational grid (the eventual index may depend on the interval). For example \(M=n/(2\pi)\) yields unit unfolded first intensity for \(V\). At the physically different scale \(M=N\), (2) gives only \(O(1)\) mean discrepancy for a fixed microscopic radius, not convergence of unnormalized integer counts there.

More generally if \(f\) is continuous and compactly supported of bounded variation (complex allowed), with support inside \((-\pi M,\pi M)\), integrate the one-sided counting functions against \(df\). The central atom cancels and the outside boundary terms vanish:
\[
 \mathbb E_\alpha\left|\sum_{V} f(M\arg\lambda)-\sum_{W} f(M\arg\lambda)\right|
 \le \frac d{2\pi M}\int_{\mathbb R}|u|\,|df|(u).                \tag{3}
\]
For the adjoint scaling the point measures have uniformly bounded expected compact masses because both have the exact Haar first intensity in unscaled angle, of masses \(n,n-d\), respectively. Continuous nonnegative compact tests can therefore be uniformly approximated by compact piecewise linear tests, and \(|e^{-x}-e^{-y}|\le |x-y|\) for \(x,y\ge0\). Thus the Laplace functionals differ by \(o(1)\); the two laws are locally tight and have the same limits along every common convergent subsequence (if one converges, so does the other to the same law). \(W(e^{-i\alpha})\) depends on the carrier and is **not** a random translate of the single matrix \(W(1)\). No particular limiting process, fixed-carrier law, or one-body conclusion follows.

## 3. Sharp example inside true adjoint unitaries with diagonal port

Let \(q\ge5\) be an odd prime power, \(T=q+1\), and identify \(\mathbb F_q^2\) with \(\mathbb F_{q^2}\) as a vector space. Take a generator \(\gamma\) of its multiplicative group and put \(\beta=\gamma^{q-1}\), of order \(T\). For completeness, the multiplicative group of a finite field is cyclic: its exponent is attained by an element by multiplying the largest prime-power order components in the finite abelian group, and the polynomial of that degree \(X^{\mathrm{exp}}-1\) vanishes on the entire group, forcing exponent at least its cardinality. Multiplication \(g:v\mapsto\beta v\) has determinant \(\beta^{q+1}=1\) over \(\mathbb F_q\): its eigenvalues over \(\mathbb F_{q^2}\) are \(\beta,\beta^q\) since the minimal polynomial has degree two. Thus \(g\) preserves the alternating area form.

To show this is really an adjoint, use any nontrivial additive character \(\psi\) of \(\mathbb F_q\); for \(q=p^j\) one may take any nonzero \(\mathbb F_p\)-linear functional into \(\mathbb F_p\) followed by \(e^{2\pi i(\cdot)/p}\). On \(\ell^2(\mathbb F_q)\) let
\[
 [W_{a,b} f](s)=\psi(b(s+a/2))f(s+a).
\]
These form an orthogonal matrix basis by character sums and distinct shifts; the product \(W_{a,b}W_{c,e}=\psi((ae-bc)/2)W_{a+c,b+e}\), and \(W_{a,b}^*=W_{-a,-b}\). Hence \(W_v\mapsto W_{gv}\) extends to a unital complex-linear star-automorphism of \(\mathrm{Mat}_q\). It is conjugation by a unitary \(U\): if \(F_{ij}\) are the image matrix units, choose a unit vector in the range of \(F_{11}\) and put \(u_i=F_{i1}u_1\); these \(q\) vectors are orthonormal, and \(F_{ij}=|u_i\rangle\langle u_j|\). Thus \(Q=\mathrm{Ad}\,U|_{I^\perp}\) genuinely permutes the nonzero Weyl labels. The traceless diagonal \(P\) is the line \(L=\{(0,b): b\ne0\}\). Its first block \(PQP=0\), so the one-body transition is perfectly flat: for each standard basis projection \(p_i\), the diagonal of \(Up_iU^*\) is \(q^{-1}I\), or \(|U_{ji}|^2=1/q\).

Every nonzero orbit of \(g\) has length \(T\); there are \(q-1\) disjoint cycles. A cycle that meets \(L\) hits it exactly twice, at opposite vertices. Indeed, relative to a nonzero line element, a return requires \(\beta^j\in\mathbb F_q^\times\), hence \(\beta^{2j}=1\), giving precisely \(j=0,T/2\bmod T\). There are thus \((q-1)/2\) touched cycles and the same number untouched. On each touched cycle \(W(z)\) deletes the two nonadjacent diagonal vertices, weighting each bypass edge by \(z^2\) and each ordinary edge by \(z\). The resulting cycle has \(T-2=q-1\) vertices and total edge product \(z^T\). Untouched cycles appear identically in \(V,W\). The dual \(Y(w)\) on each touched cycle has the two diagonal vertices, each directed edge of length \(T/2\), so eigenvalues satisfy \(\lambda^2=w^T\). In particular the dual port provides an independent orientation check.

The same line argument gives \(P Q^h P=0\) whenever \(h\) is not divisible by \(T/2\): indeed \(g^h L\) is then a different line. Thus \(|(U^h)_{ij}|^2=1/q\) for **every** \(1\le h<T/2\), a linear-length exact mixing corridor. Moreover \(U\) has simple spectrum: each Weyl cycle contributes exactly one fixed vector of \(Q\), hence its full commutant has dimension \(1+(q-1)=q\), whereas for a unitary with multiplicities \(m_j\) it has dimension \(\sum m_j^2\ge\sum m_j=q\), with equality only at simplicity. Since \(Q^T=I\), \(U^T\) commutes with every matrix and is scalar. Its \(q\) distinct eigenvalues therefore comprise all but one of the \(T\)-th roots of a common scalar. For \(T\nmid m\), the complete root sum vanishes and hence \(|\mathrm{Tr}U^m|^2=1\). There is no multiple of \(T\) in \([5q/4,7q/4]\) when \(q\ge5\); the usual \(q^{-2}\)-normalized canonical statistic tends to zero for this comparator. This is not a statement about the literal native map or a claim that the comparator is projectively nonresonant.

At \(t=2\pi/q\), put \(a=\arg z\bmod 2\pi/T\) in \([0,2\pi/T)\). One touched closed cycle has eigenphases \(a+2\pi j/T\): their \((0,t]\) count is \(1+\mathbf1_{0<a\le 2\pi/(qT)}\). The static cycle has phases \(Ta/(T-2)+2\pi j/(T-2)\), so its count is \(\mathbf1_{0<a\le 2\pi(q-1)/(qT)}\); at \(a=0\) its single central eigenvalue is excluded. Thus for \(d=q-1\)
\[
 \Delta_+ \in\{0,d/2\},\qquad
 \Pr(\Delta_+=d/2)=2/q,\qquad
 \mathbb E\Delta_+=d/q.                                       \tag{4}
\]
The extreme event consists of \(a=0\), the interval \(0<a\le2\pi/(qT)\), and \(2\pi(q-1)/(qT)<a<2\pi/T\). In particular the deficit is \(d/2\) at the prescribed carrier \(1\) for every \(q\), and the elementary Markov bound from (2) is attained at threshold \(d/2\). One may take \(q=41^j\) **only as dimensions**: the finite-field position group is generally not \(\mathbb Z/(41^j)\) and neither the unitary nor its kick is the prescribed native one. This directly rules out turning the average sharp-count law into a general pinned \(o(d)\) conclusion merely from genuine adjoint structure, a traceless diagonal port, and perfect one-step flatness.

**Sources and relation to prior work.** [TRACE-1548](../fixed-map/native_quantitative_static_exterior_all_scales.md) gives Cayley compression, rank interlacing and uniform *radius-integrated* estimates; [TRACE-1557](../fixed-map/static_exterior_flat_polynomial_clock_obstruction.md) treats a flat-eigenvector obstruction under different hypotheses. J. Bourgain, F. A. Grünbaum, L. Velázquez and J. Wilkening, [Quantum recurrence of a subspace and operator-valued Schur functions](https://arxiv.org/abs/1302.7286), §§1–2, is background for first-return matrices, not a source for the claimed native application or this specific sharp example. The underlying nonsplit-torus Weil representation and its character multiplicities are classical; see S. Gurevich and R. Hadani, [primary paper, Proposition 1.3](https://web.ma.utexas.edu/users/hadani/selfReducibility.pdf#page=10). The proofs above are finite-dimensional; the sharp two-port deficit, rather than a new representation-theoretic construction or new general Schur theory, is what the example supplies.

**Verification boundary.** The separate exact replay constructs finite permutations, performs the two eliminations by walking to the next surviving vertex, evaluates rational phase counts on both sides including endpoint atoms, and checks Haar cell lengths. A small independent dense-matrix replay checks arbitrary noncommuting blocks without certifying a limiting theorem. The Lean file proves the elementary interval-cell classification and linear length bookkeeping, not spectral flow, Schur analyticity, or the native theorem.
