# Independent analytic audit — stationary continuous Hermitian DPP magnetic normal form

Verdict: **PASS (mathematical statement and proof outline)**, including the full \(\mathbb R^d\) magnetic extension and \(d=1\) Fourier-symbol corollary; this is not a proof that actual BGS weak limits are determinantal. Independent derivation below also covers zeros of the kernel and no spectral regularity beyond continuity. This receipt will bind the final manuscript source SHA after it is frozen.

## Principal minors, support graph and continuous phase

If stationarity is given only for the process, for each fixed translation \(t\) equality of the factorial correlation densities holds a.e.; the determinants are continuous in every vertex, so equality holds everywhere. The 1- and 2-point minors imply constant diagonal and \(|K(x+t,y+t)|=|K(x,y)|\) on all \(x,y\). In particular all translated kernels have the identical support graph. Since \(K(0,0)=1\), continuity and translation-invariant modulus imply one *uniform* radius \(r>0\) of nonzero edges for \(|x-y|<r\), hence the support graph is connected by finite steps along straight paths.

For a chordless simple cycle of length \(n\ge3\), the determinant on its vertices has exactly (i) fixed-point/transposition terms, the latter using only \(|K(x,y)|^2\), and (ii) the two oriented full cyclic permutations. Subcycle permutations of length \(3\le k<n\) would require a chord. The sum of the two remaining terms is \(2(-1)^{n-1}\Re H_t\), where \(H_t\) is the cyclic product of all translated directed edges. Its real part and nonzero modulus are constant. \(H_t/|H_t|\) is continuous on connected \(\mathbb R^d\) and takes values among at most two complex numbers, so it equals its value at \(0\). This step is essential: equality of Hermitian minors for *two arbitrary* kernels does not by itself fix oriented cycle phases.

Define \(q_t(x,y)=K(x+t,y+t)/K(x,y)\) wherever the denominator is nonzero. Then the preceding argument gives exact product 1 around every chordless cycle. Length 1 and 2 follow from diagonal invariance and \(q_t(y,x)=\overline{q_t(x,y)}=q_t(x,y)^{-1}\). A non-simple closed path splits at a repeated vertex. A simple cycle with a chord splits into two smaller cycles, with the two inserted opposite directed chord ratios multiplying to 1. Induction therefore gives product 1 around **every** finite closed path, with no bound on length required. Put \(u_t(x)\) equal to the product along a path from \(x\) to \(0\), so \(q_t(x,y)=u_t(x)\overline{u_t(y)}\), \(u_t(0)=1\), and path independence is exact. Joint continuity: for any \(x_0\) choose a fixed path from \(x_0\) to \(0\); near \(x_0\), \(u_t(x)=q_t(x,x_0)u_t(x_0)\) with uniform nonzero denominator. Thus no global continuous choice of paths is assumed.

## Continuous multiplier and exact gauge

The translated edge ratios satisfy \(q_{s+t}(x,y)=q_s(x+t,y+t)q_t(x,y)\). Uniqueness of the normalized potential on the connected graph gives

\[
 u_{s+t}(x)=u_s(x+t)u_t(x)/u_s(t),\quad m(s,t)=u_s(t).
\]

Hence \(m(s,t)m(s+t,r)=m(s,t+r)m(t,r)\), with \(m=1\) along either axis. The continuous map \(m:\mathbb R^{2d}\to U(1)\) has a continuous real lift \(f\) with \(f(0,0)=0\), because its domain is simply connected. The axes lifts are identically zero by connectedness; the additive cocycle defect is a continuous map from \(\mathbb R^{3d}\) into \(2\pi\mathbb Z\) and vanishes at the origin. So \(f\) is an exact normalized real cocycle. In the central extension with multiplication \((a,s)(b,t)=(a+b+f(s,t),s+t)\), every commutator is central and its real coordinate is \(f(s,t)-f(t,s)\), independent of the lifts. The elementary commutator identities when commutators are central make this difference additive in each variable. Continuity makes it real-bilinear. Set \(B(s,t)=(f(s,t)-f(t,s))/2\); it is real alternating bilinear, and \(F=f-B\) is a continuous normalized symmetric real cocycle.

For completeness the 1D smoothing handles a general normalized continuous real cocycle \(F\) on \(\mathbb R\), without even needing an independent symmetry step. Let \(g(s)=\int_0^1 F(s,z)\,dz\), with \(\delta g(s,t)=g(s)+g(t)-g(s+t)\). Integrating the cocycle identity in its third variable gives

\[
 h(s,t)=F(s,t)-\delta g(s,t)=\int_t^{t+1} F(s,z)\,dz-g(s).
\]

It is differentiable in \(t\), with continuous derivative, and remains a normalized cocycle. Differentiate its cocycle identity in the third variable at 0: for \(d(s)=\partial_2h(s,0)\), \(\partial_2 h(s,t)=d(s+t)-d(t)\). With \(D(s)=\int_0^s d(z)\,dz\), including negative \(s\), the fundamental theorem of calculus yields \(h(s,t)=D(s+t)-D(s)-D(t)=-\delta D(s,t)\). Thus \(F=\delta(g-D)\).

For general \(\mathbb R^d\), restrict the symmetric cocycle \(F\) to each coordinate axis, obtain \(F_j=\delta b_j\) from the 1D smoothing, and use the commutative central extension of \(F\). The axis maps \(r\mapsto(-b_j(r),r e_j)\) are continuous homomorphisms. Their product in this commutative extension is a continuous homomorphic section \(s\mapsto(-b(s),s)\), so \(F=\delta b\) exactly. In particular \(f=B+\delta b\).

Let \(c(s)=e^{ib(s)}\) and \(v_s(x)=u_s(x)/c(s)\). Then

\[
 v_s(x+t)v_t(x)=e^{iB(s,t)}v_{s+t}(x).
\]

Putting \(w(x)=v_x(0)\), evaluation at \(x=0\) in the preceding identity gives \(v_s(t)=e^{iB(s,t)} w(s+t)/w(t)\). The unitary gauge \(\widetilde K(x,y)=\overline{w(x)}K(x,y)w(y)\) consequently satisfies

\[
 \widetilde K(x+t,y+t)=e^{iB(t,x-y)}\widetilde K(x,y),\qquad
 \widetilde K(x,y)=e^{iB(y,x)}\kappa(x-y),\quad \kappa(z)=\widetilde K(z,0).
\]

The second formula follows with \(t=-y\) and holds also for zero entries. Conversely any continuous Hermitian DPP kernel of this magnetic form has all determinants unchanged under translation: the translated entry is multiplied by \(e^{iB(t,x)}e^{-iB(t,y)}\), a diagonal unitary similarity. Factorial correlations determine a DPP law since Hadamard gives \(0\le \rho_n\le1\). This also checks the magnetic sign. One must retain the proviso that this is a DPP kernel (positive contraction); arbitrary \(\kappa,B\) need not define a process.

In \(d=1\) every real alternating bilinear \(B\) vanishes, and one obtains a continuous convolution kernel. Conversely higher dimensions really require the magnetic factor: along the rectangle \(0,s,s+t,t\) the normalized cyclic product is \(e^{-2iB(s,t)}\) when both side differences have nonzero \(\kappa\), whereas every Hermitian convolution kernel has cyclic product of phase 1 there, since opposite edge differences pair as conjugates. For \(B\ne0\) arbitrarily small sides with nontrivial phase exist. This is invariant under ordinary pointwise unitary gauge, so no gauge can turn such a magnetic kernel into convolution.

## Fourier symbol on the line, without assuming the global operator axiom

If the DPP kernel was defined only by continuous Hermitian factorial correlations, every finite principal minor is nonnegative a.e. and hence everywhere by continuity. The Hermitian principal-minor criterion then gives positive definiteness of all finite vertex matrices. On a compact interval the corresponding positive integral operator is trace class with trace equal to the interval length (continuous positive kernel Mercer expansion). Fredholm expansion and Hadamard's inequality give \(\det(I+tK_I)=\mathbb E[(1+t)^{N_I}]\) for \(-1<t<0\). A local eigenvalue \(\lambda>1\) would force a zero at \(t=-1/\lambda\in(-1,0)\), impossible since this expectation is strictly positive. Thus every local compression is a positive contraction. Unitary gauge preserves these properties.

With \(d=1\), Bochner on \(\kappa\) gives a positive finite probability measure \(\mu\) with \(\kappa(z)=\int e^{2\pi i z\xi}\,d\mu(\xi)\). The local contraction bound yields \(\int |\hat f|^2d\mu\le\|f\|_2^2\) for compactly supported smooth \(f\). By cutoff convergence in \(L^1\cap L^2\) and finiteness of \(\mu\) this holds for all Schwartz \(f\), hence for \(g=\hat f\) arbitrary Schwartz. Testing squared compactly supported smooth functions (approximate indicators using regularity) gives \(\mu\le\) Lebesgue measure. Its density therefore obeys \(0\le\varphi\le1\), \(\int\varphi=1\). This precisely meets the full (not just projection) hypotheses of the independent cubic-Ward rigidity theorem. The new normal form does not establish that the actual unmeasured BGS process has a continuous Hermitian DPP weak limit.

## Primary-source attribution checked independently

- Marco Stevens, *Equivalent symmetric kernels of determinantal point processes*, arXiv:1905.08162v2 (26 June 2019), [primary PDF](https://arxiv.org/pdf/1905.08162). Theorem 1.5 (printed/PDF p.2) is for symmetric, not general Hermitian, kernels. Proposition 4.1 (pp.5–6) uses precisely chord-splitting and the chordless determinant expansion (two oriented cycles plus 1/2-cycles). Section 5 p.7 constructs the potential via path products. Our additional continuous-translation argument is needed to upgrade fixed real parts to exact oriented unit phases in the Hermitian case.
- Trond Digernes and V. S. Varadarajan, *Models for the irreducible representation of a Heisenberg group*, arXiv:math/0409299v2 (23 September 2004), [primary PDF](https://arxiv.org/pdf/math/0409299), Lemma 3(1)–(3), printed/PDF p.6: continuous symmetric multipliers are coboundaries; the multiplier class on a 2-regular lcsc abelian group has a unique alternating bicharacter. Lemma 2, same page, gives the bicharacter square root. The elementary smoothing proof above is independent of that general multiplier theorem, but credit the classical mechanism.
- Michael Baake, Holger Kösters, Robert V. Moody, *Diffraction theory of point processes: systems with clumping and repulsion*, arXiv:1405.4255, [primary PDF](https://arxiv.org/pdf/1405.4255), Theorem 3.1 p.6 (continuous positive kernel DPP criterion), Remark 3.3 p.6 (stationarity fixes modulus, not literal kernel; Ginibre), Remark 3.6 p.7 (Fourier probability density bounded by 1 for convolution kernels), Example 3.13 (Ginibre). The normal form is compatible with their explicit distinction.
- Alexander Soshnikov, *Determinantal random point fields*, Russian Math. Surveys 55(5) (2000), 923–975, DOI 10.1070/RM2000v055n05ABEH000321, [author's primary PDF](https://www.math.ucdavis.edu/~soshniko/stati/umn.pdf), p.956 immediately after Eq. (3.2): the text asserts literal equivalence of stationary law and convolution kernel. Literal necessity for an arbitrary representing kernel is false even on the line (multiply a convolution kernel by a nonlinear pointwise gauge); in \(d\ge2\) replacement with a convolution representative also fails for magnetic examples. The present theorem supplies the precise continuous-Hermitian gauge formulation on the line rather than claiming the unsupported literal assertion; no novelty priority is claimed.
- Harry Sapranidis Mantelos, *A Structural Characterization of Determinantally Equivalent Functions*, arXiv:2604.03934, [primary PDF](https://arxiv.org/pdf/2604.03934), abstract: general determinantally equivalent functions need not be gauge/transposition-equivalent; their result uses a separate 2x2 determinant condition. The connected continuous family of translations in our argument supplies a different condition and does not assume this classification.

Scope is an algebraic/analytic structural theorem about a class of stationary laws. It eliminates a separate convolution *assumption* once continuous Hermitian determinantal structure is already known. Continuity cannot be silently removed; the quantile cubic rigidity is now decisive in this conditional class, but no actual native upper cubic cap, determinantal structure, J2, or BGS Sine2 conclusion is established here.
