# Global projective-period rigidity and a two-dimensional noncommuting odd-kick obstruction

**Stable claim:** BGS-TRACE-1164.

**Scope.** Independently audited at stated mathematical scope; not a new claim of the literal canonical limit.

## 1. General algebraic rigidity theorem

Let M∈U(N) and H=H* be matrices with algebraic complex entries. Put U(z)=exp(i z H) M, z∈C. Suppose a real nonzero algebraic λ0 exists such that U(λ0)^m is scalar for some positive integer m. Then U(z)^m is scalar for ALL complex z. Moreover U(λ) for real λ is projectively isospectral to M, i.e. multiset of eigenvalues changes only by scalar exp(iλ Tr(H)/N) for every λ. Conversely if all real U(λ) projectively isospectral to M and M has finite projective order, each U(λ) has finite projective order.

Proof. H has distinct real algebraic eigenvalues h_1,...,h_r; the spectral projection onto h_i equals prod_{j≠i}(H−h_j I)/(h_i−h_j), hence algebraic entries. U(z)=sum_i exp(i z h_i)E_i M. For any m each matrix entry of U(z)^m is a finite exponential polynomial sum_{alpha} c_alpha exp(i z alpha), with distinct real algebraic frequencies alpha (group the sums of h's) and algebraic coefficients c_alpha. The same is true of each off-diagonal entry and diagonal difference. At nonzero algebraic λ0, i λ0 alpha are distinct algebraic numbers. The classical Lindemann–Weierstrass theorem (distinct algebraic exponents have exponentials linearly independent over algebraic numbers) forces every coefficient of each off-diagonal entry and diagonal difference to vanish if those functions vanish at λ0. Thus all nonscalar coordinates vanish identically for all complex z, proving the scalar identity.

For real λ let V(λ)=exp(−iλ Tr(H)/N) U(λ), a unitary with constant determinant det M. Then V(λ)^m=c(λ)I where c continuous and c(λ)^N=(det M)^m fixed, hence c constant. Thus each V(λ) has spectrum among the fixed m-th roots of c; multiplicities are continuous integer functions, e.g. trace of polynomial spectral projectors on this finite set, and hence constant on R. At λ=0 V=M. This proves full projective isospectrality. Converse immediate. In particular, if M has finite projective order but one analytic nonscalar coefficient of U(z)^T (where T is M's exact projective order) is not identically zero, no nonzero algebraic λ can yield finite projective order at ANY clock. More generally any algebraic polynomial relation in entries of U(z)^m that holds at one nonzero algebraic parameter holds identically by the same exponential-polynomial argument; no such extra relation is assumed in the application.

Remark: the theorem imposes algebraicity on the coefficient in the exponent iλH, not a different convention exp(2pi i λH) with algebraic λ, for which the exponents need not be algebraic. Exact nonvanishing does not give any lower bound uniform in N.

## 2. Concrete 2D fixed odd kick and exact finite quantization

Set phase-space torus dimension 2 (one degree of freedom), N=q=7^n,
S=[[1,4],[4,17]], R=S^−1=[[17,−4],[−4,1]].
S symmetric SL(2,Z), trace18, hyperbolic, I modulo2. The characteristic discriminant 320≡5 (mod7) is nonsquare. Its field reduction is regular inert; direct powers show S^4=−I mod7, S^8=I mod7 and thus order D=8. Further
S^8−I mod49=[[28,35],[35,21]],
(S^8−I)/7 mod7=[[4,5],[5,3]],
with determinant −13≡1 mod7. Thus both p-adic Smith exponents of S^8−I equal1. For odd p, matrix LTE (factor the binomial series for exponents coprime to p, and for p use (I+X)^p−I=pXQ with Q≡I modp when X in pMat) gives both exponents of S^{8k}−I equal1+v_p(k). Hence exact modular order T=8·7^{n−1}. Let L=T/2. S^L mod7=−I and (S^L)^2=I modq. Since S^L−I invertible modq, factoring (S^L−I)(S^L+I)=0 gives S^L=−I modq.

On ℓ²(Z/qZ), use modular Weyl operators with labels z=(b,a),
W(z) psi(x)=exp(2pi i b(x+2^−1 a)/q)psi(x+a),
half inverse taken modulo q. They form orthonormal basis of End(H) for normalized HS inner product (trace of nonzero label zero by shift or characters), product
W(z)W(z')=e_q(omega(z,z')/2) W(z+z'),
omega(z,z')=a b'−b a'.
Symplectic permutation W(z)→W(S^T z)=W(S z) preserves cocycle and adjoints, defines inner unitary M with M^*W(z)M=W(Sz), unique up to phase. M algebraic entries can be ensured: linear equations W(z)M=M W(Sz) are over algebraic roots of unity; their complex solution space 1-D by Weyl irreducibility and unitary existence, so Gaussian elimination produces a nonzero algebraic matrix X. Since X is scalar multiple of a unitary, X*X=c I with positive algebraic c; divide by sqrt(c) algebraic. By exact Weyl action projective order M equals T. Its scalar M^T is algebraic, choose an algebraic T-th root scalar to normalize M^T=I. Physical Weyl operators with ordinary midpoint half instead of modular half differ by (-1)^{ab} on integer labels; S≡I mod2 preserves this, so this is standard zero-boundary torus quantization and phase normalization does not affect Egorov.

Let v=(1,0), H=(W(v)−W(−v))/(2i), diagonal with entries sin(2pi x/q), algebraic Hermitian. Define U_q(τ)=exp(i q τ H) M for real fixed τ. Classical map is shear following S,
F_τ(x,xi)=(x+4xi,4x+17xi+τ cos(2pi(x+4xi))) mod1,
because scalar potential V_τ(x)=τ sin(2pi x)/(2pi) has derivative τ cos(2pi x). Fixed-symbol Egorov: multiplication by exp(i qτ sin(2pi x/q)) is exp(2pi i q V_τ(x/q)); conjugating a physical Weyl shift acquires factor exp(2pi i q [V_τ((x+a)/q)−V_τ(x/q)]). Midpoint Taylor approximates q difference by a V_τ'((x+a/2)/q) with O_τ(|a|³/q²). Fourier expansion of position coefficient shows corresponding shear-quantized symbol uses exactly the midpoint; weighted l¹ convergence of smooth symbol Fourier coefficients gives operator norm O_{a_symbol,τ}(q^-2). M exact Egorov, hence combined U quantizes F_τ with same fixed-symbol error.

## 3. Genuine nonlinear Anosov and no invariant circle fibration

F_τ is symplectic as composition of S and symplectic shear. At all τ the point (x,xi)=(1/4,0) is fixed: S maps it to (1/4,1) and cosine there is zero. Derivative there has trace 18−8pi τ (the post-S shear lower-left derivative is −2pi τ). Thus for τ≠0 F_τ is not C¹-conjugate to any affine automorphism L of the torus: homology of such a conjugacy would force L similar to S because F_τ homotopic to S, hence trace18; chain rule at fixed point would force derivative similar to L, contradiction. Unlike the prior triangular class this is phase-space dimension two and has no invariant torus circle fibration: if a surjective submersion π:T²→S¹ with connected circle fibers were invariant under F_τ and the induced base map a homeomorphism, its nonzero primitive H1 covector ℓ would satisfy ℓS=±ℓ (degree of base map ±1), impossible for hyperbolic S. More generally exclude such invariant fibration with nonzero H1 covector. No assertion of absence of local stable/unstable foliations.

For sufficiently small fixed nonzero τ (e.g. τ=10^-80), F_τ is Anosov; explicit uniform cone proof follows. In a real orthonormal eigenbasis of symmetric S, denote eigenvalues Λ>17 and Λ^-1, coordinates (u,s). Every derivative is D=(I+hE_21)S in original coordinates where |h|≤2pi |τ|=:δ (orthonormal change preserves perturbation norm). Take δ≤1/50. For unstable cone |s|≤|u|, \|S(u,s)\|≤2Λ |u|, hence |u'|≥Λ(1−2δ)|u| and |s'|≤Λ(Λ^-2+2δ)|u|. Thus ratio ≤(Λ^-2+2δ)/(1−2δ)<1 and expansion in norm by at least Λ(1−2δ)/sqrt(2)>1. For stable cone |u|≤|s|, inverse derivative is S^-1(I−hE_21) at the antecedent basepoint. Input perturbation norm≤2δ|s|; then |s'|≥Λ(1−2δ)|s|, |u'|≤Λ^-1(1+2δ)|s|, yielding strict inverse cone invariance and expansion. To explicitly obtain invariant continuous unstable/stable lines, use projective slopes s/u on unstable cone, u/s in stable inverse cone. Since determinant=1, derivative of the fractional-linear slope map has absolute value equal to reciprocal square of the dominant-coordinate output for unit dominant-coordinate input. The above lower bounds give uniformly <1 slope Lipschitz constant. Iterating cones from past for unstable (future for stable with inverse map) yields nested cones of shrinking angular widths, unique invariant line at each point and continuous by uniform convergence. Lines are transverse by strict cone separation and satisfy uniform expansion/contraction. This proves Anosov. No smallness is needed for the algebraic no-revival theorem itself; only for this classical hyperbolicity check.

## 4. Ordered parity cancellation fails: exact second-order coefficient

Write λ=qτ and U(λ)=exp(iλ H)M. Let H_j=M^j H M^−j; then H_j=(W(v_j)−W(−v_j))/(2i), v_j=R^j v. From S^L=−I modq, H_{j+L}=−H_j. Products in actual order yield
U(λ)^T = A(λ) A(−λ), A(λ)=prod_{j=0}^{L−1} exp(iλ H_j),
because M^T=I. Crucially inverse A(λ)^−1 reverses factors; A(−λ) does NOT reverse factors. Taylor expand finite product:
A(λ)=I+iλ S_1−λ²(1/2 sum_j H_j²+sum_{i<j}H_iH_j)+O_q(λ³),
S_1=sum_j H_j. Multiply with A(−λ):
U(λ)^T=I−λ² C+O_q(λ³),
C=sum_{0≤i<j<L}[H_i,H_j].
C is anti-Hermitian and traceless. Commuting kick families give C=0 and exact cancellation, but this example has exact obstruction to even second-order return at every q.

We prove C≠0 without numerical approximations. The orbit v_j has exact period T: if R^k v=v modulo q, R^k fixes also Rv because it commutes with R; v,Rv linearly independent mod7 (their determinant unit), giving a basis modulo q and hence R^k=I modq. Also −v_j=v_{j+L}, so first half has exactly one representative per sign-pair. Let invariant quadratic Q(z)=omega(z,Rz)=4(b²+4ab−a²) over ring Z/qZ; R invariance follows symplecticity of R, Q(−z)=Q(z). Every signed orbit vector lies on Q(z)=4. Take v0=v=(1,0), v1=Rv=(17,−4), w=v0+v1=(18,−4), e=v0−v1=(−16,4). Then Q(w)=80, Q(e)=−64, omega(v0,v1)=4, omega(w,e)=−8, all units mod7 where applicable. The symmetric polar form of Q pairs w,e to zero because Q(v0)=Q(v1). Vectors w,e therefore form a basis modulo q (omega unit), and Q(s w+t e)=s² Q(w)+t² Q(e). If ANY signed orbit pair u,u' has u+u'=w modulo q, Q(u)=Q(u')=4, write u=s w+t e. Then Q(u)=Q(w−u) implies (2s−1)Q(w)=0, so s=1/2 modulo q. Next Q(u)=Q(v0) with v0=(w+e)/2 implies (t²−1/4)Q(e)=0, so t²=1/4. Since p odd, t−1/2 and t+1/2 differ by unit; one is unit mod p, the other must vanish modulo q. Thus u=v0 or v1 and u'=the other. This is exact uniqueness of the unordered pair, not merely a count modulo p.

The commutator of Weyl operators is
[W(u),W(v')]=(e_q(omega(u,v')/2)−e_q(−omega(u,v')/2))W(u+v').
In C the coefficient of W(w) receives exactly one signed unordered-pair contribution, from i=0,j=1, both plus signs, by the above uniqueness and no sign-duplication in the first half. As omega(v0,v1)=4 and half modular inverse gives 2, this coefficient is exactly
−1/4 (e_q(2)−e_q(−2))=−(i/2) sin(4pi/q),
nonzero for every q=7^n. w itself nonzero (primitive mod7), so C has nonscalar part. In particular normalized HS norm squared \|C\|_{HS,norm}²≥(1/4)sin²(4pi/q)>0. This lower bound refers to the Taylor coefficient, not the fixed-coupling trace defect.

Since normalized trace tr_q(C)=0 and U(λ)^T is unitary for real λ,
1−|tr_q U(λ)^T|² = \|U(λ)^T−tr_q(U(λ)^T) I\|_{HS,norm}²
= λ^4\|C\|_{HS,norm}²+O_q(λ^5)
as λ→0 for fixed q. This is a genuine strict local fourth-order trace defect even though first-order signed kick sum vanishes. By parity conjugation the trace is even in λ (M^L commutes M and negates H), so O_q(λ^6) also follows if desired from real analyticity. No uniform-in-q assertion on radius or remainder, no fixed-τ asymptotic bound.

## 5. Exact fixed algebraic coupling for all clocks

Use theorem section 1 with algebraic M, H at any fixed q. If U(λ0)^m scalar at any nonzero real algebraic λ0, then all complex λ satisfy U(λ)^m scalar; at λ=0, M^m scalar, so m=rT for integer r≥1. However U(λ)^{rT}=(U(λ)^T)^r=I−rλ²C+O_q(λ³), with nonzero nonscalar coefficient at W(w). Contradiction. Hence U(λ0) has no finite projective order at any positive clock. Equivalently not all eigenvalue ratios are roots of unity, since finitely many root orders would have common multiple. In particular cannot be projectively isospectral to M. For every fixed nonzero real algebraic τ (e.g. 10^-80), λ0=qτ remains nonzero algebraic at each q and result holds on the entire tower N=7^n. Also |tr_q U_q(τ)^m|<1 for every m>0, since equality in triangle inequality for unitary eigenphases means scalar revival. We do not infer any quantitative separation from 1 at a growing clock.

Even without algebraicity, for each fixed q the nontrivial W(w) coefficient of U(λ)^{rT} is analytic, zero set discrete on real line; clocks m not divisible T already have nonzero nonscalar coordinate at λ=0, so the union over clocks and q gives countably many exceptions. Thus exact scalar revival absent for all towers and all positive clocks outside at most countable union of real fixed τ (scale λ=qτ). But the algebraic statement provides an explicit nonzero fixed coupling, vastly stronger than genericity alone.

## 6. Primary literature and novelty boundary

- Classical Lindemann–Weierstrass theorem in distinct-algebraic-exponents / algebraic-coefficients form verified from Sever Angel Popescu, A simple and self-contained proof for the Lindemann-Weierstrass theorem, arXiv:2306.14352v2, https://arxiv.org/abs/2306.14352 (abstract explicitly states form used). Do not infer any modern quantitative Lindemann bound.
- Closely analogous use of exponential-polynomial rigidity in graph theory: F. Ballini and N. Deniskin, Vertex distinction with subgraph centrality: a proof of Estrada's conjecture and some generalizations, Linear Algebra Appl. 612 (2021) 334–344, DOI 10.1016/j.laa.2020.11.006; primary abstract https://arxiv.org/abs/2007.08956 and primary preprint https://arxiv.org/pdf/2007.08956. Shows equal exponential diagonal entries at nonzero algebraic parameter force graph cospectrality. This is an important precedent for the algebraic-exponential mechanism; not claim using LW for matrix relations itself is new.
- M. Degli Esposti, B. Winn, The quantum perturbed cat map and symmetry, J. Phys. A 38 (2005) 5895–5912, https://www.dm.unibo.it/fismat/pub/a5_26_005.pdf. Primary paper already discusses odd/shear perturbations and surviving arithmetic symmetries in subsets of dimensions; do not claim parity issues or perturbed maps new. Related papers by Keating on exact linear arithmetic spectra (Nonlinearity 4, 1991) are classical.
- Searches for exact finite projective period rigidity of algebraically kicked matrices and parity-paired noncommuting cat trace revival found no direct identical result in reviewed primary sources. This is not comprehensive priority certification. The candidate contribution is a precise algebraic rigidity lemma of independent use plus the all-level conic uniqueness proof of the nonzero second-order commutator, yielding exact absence of ANY finite quantum projective period in a genuine fixed nonlinear 2D Anosov example. Distinguish exact revival obstruction from asymptotic statistics, and do not conflate with the native BGS literal map or claim universal BGS solved.
## 7. Exact finite replay of the unique commutator contribution

Independently enumerated signed Weyl-orbit sum pairs for q=7,49,343,2401 (T=8,56,392,2744) by direct modular powers of R. At each q the orbit has exact full period and every half-period relation v_{j+L}=−v_j holds. For all i<j<L and all signs s,t∈{±1}, tested s v_i+t v_j=w mod q; exactly one contribution at every tower level: i=0,j=1,s=t=+1. Its omega=4, modular half=2, and sign coefficient −1/4 times e_q(2)−e_q(−2), as proved independently by invariant-conic uniqueness. This is an exact integer replay of the finite combinatorics, not verification based on tiny floating trace defects or a substitute for the all-n proof. No numerical estimate at a fixed nonzero τ is claimed.
