# Single-root projective rigidity at the literal algebraic pin

**Registry:** BGS-TRACE-1741. Scoped analytic result; independent mathematical review and finite certificates; mandatory exact-head checks remain pending.

**New scoped corollary of native toric irreducibility.** No effective eigenangle separation or BGS asymptotic law is asserted. The key distinction from TRACE-1097 is that one shared eigenvalue (even up to an arbitrary nonzero algebraic scalar) suffices; equality of the entire powered characteristic polynomial is not assumed.

Fix a literal \(N=41^n\) in the native toric wall-certificate scope of TRACE-826/1097, with actual algebraic Hermitian \(A=A_N\), bare algebraic unitary \(M=M_N\), and \(U(s)=e^{isA}M\). Let \(A'\) be *any* algebraic-entry Hermitian matrix of the same size, \(M'\) any algebraic-entry unitary, and \(V(s)=e^{isA'}M'\). Suppose \(s_0\ne0\) is real algebraic, and for some eigenvalues \(\lambda\in\operatorname{spec}U(s_0)\), \(\mu\in\operatorname{spec}V(s_0)\),
\[
                         \mu=\omega\lambda,\qquad
                   0\ne\omega\in\overline{\mathbb Q}.
\tag{1}
\]
Then \(\operatorname{spec}V(s)=\omega\,\operatorname{spec}U(s)\) with multiplicity for **every** auxiliary \(s\) (complex as well as real). In particular \(\operatorname{Tr}M'=\omega\operatorname{Tr}M\). If the bare operators coincide, then \(\omega=1\), because the native Gauss trace has modulus one, and their full analytic one-step spectra coincide. Thus the same-bare single-shared-root hypothesis determines the generator multiset and trace projector weights by the later part of TRACE-1097.

## Proof

Take a joint rational basis of the span of eigenvalues of \(A,A'\), scaled to clear all rational denominators. Write their distinct eigenvalues \(\nu_i\cdot b,\nu'_j\cdot b\) with integral multi-indices. Their spectral projectors are algebraic by the finite spectral interpolation formula. On the common algebraic torus define
\[
 {\cal U}(X)=\Big(\sum_i X^{\nu_i}P_i\Big)M,\qquad
 {\cal V}(X)=\Big(\sum_j X^{\nu'_j}P'_j\Big)M'.
\]
The two monic degree \(N\) secular polynomials of \({\cal U}(X)\) and \(\omega^{-1}{\cal V}(X)\) have Laurent-polynomial coefficients over \(\overline{\mathbb Q}\). At the specialization \(X_k=e^{is_0 b_k}\), equation (1) says that their resultant vanishes. These \(X_k\) are algebraically independent over \(\overline{\mathbb Q}\): evaluation of a nonzero Laurent polynomial would be a nontrivial algebraic linear relation between exponentials of distinct algebraic numbers, contrary to [Lindemann–Weierstrass](https://arxiv.org/abs/2306.14352). Hence the resultant vanishes identically as a Laurent polynomial.

Use the actual toric irreducibility assertion of [TRACE-1097, final paragraph after the power-lift proof](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/algebraic_power_characteristic_rigidity.md): the original secular polynomial is irreducible over the complex rational function field of any such joint phase torus. Its proof uses the native nonzero Schur minors and absence of rationally collinear triples (TRACE-826), local two-branch discriminant loops and chamber reversal. It explicitly allows extension to the alternate frequency basis and finite étale power-coordinate changes; thus irreducibility is invoked on precisely the joint torus used here. The vanishing resultant means the two monic polynomials have a common factor over \(\mathbb C(X)\). Since the literal polynomial is irreducible of degree \(N\), and the other polynomial also has degree \(N\), the two are identical. Evaluate \(X=e^{is b}\) for all \(s\); evaluating \(X=1\) gives the claimed bare trace relation.

This proof does not assume irreducibility, simple generator spectrum, or nonzero eigenbasis minors for the alternate. It uses no numerical gap estimate and no algebraic automorphism on transcendental matrix entries.

## Applications

1. **All algebraic translated alternatives.** If the bare operator is the same \(M_N\), the result plus TRACE-1097's translation classification implies that sharing *just one* eigenvalue up to an algebraic multiplier at \(s_0\ne0\) is impossible for any algebraic torus translation outside \((0,0)\), \((0,\alpha/\pi)\), where the latter is the original hopping-phase transpose. The classification is stated for \(n\ge2\). This is much stronger than nonidentity of complete spectra or complete powered unordered spectra. In particular no nontrivial dyadic compatible boundary character shares an eigenvalue algebraic ratio with the original pin. For those three actual half shifts, the first-response argument below also treats \(n=1\) in the toric scope.

2. **No algebraic ratio across the literal and the entire combined Galois/dyadic family.** Let \(g\in(\mathbb Z/N)^\times\) be the algebraic cyclotomic substitution of TRACE-1516 (fixing \(i\)), and translate the generator by one \(a=(a_q,a_p)\in H=(\tfrac12\mathbb Z/\mathbb Z)^2\); use \(M_g\) as bare operator. Write \(\epsilon=(-1)^{2a_q},\eta=(-1)^{2a_p}\). These are actual finite Fourier symbol phases, not arbitrary synthetic spectra. The literal is \((g,\epsilon,\eta)=(1,1,1)\). For any \(5\nmid m\), its bare intensity derivative at the general combined label is, from the raw Weyl calculation,
\[
 I'_{g,\epsilon,\eta,m}(0)
    =im\sum_{j\in E}d_j(\epsilon,\eta)
                  \big(\zeta^{g\kappa_mj}-\zeta^{-g\kappa_mj}\big),
\quad E=\{1,2,71,72,97,98,127,128\},
\]
\[
 1000d_j=(6(1-\epsilon)\eta,\ 100\epsilon,\ 3\eta,\ -50,\
                   6\epsilon\eta,\ 900\epsilon,\ 3\eta,\ -50)
 \quad\text{in the listed order}.
\tag{2}
\]
Here \(\kappa_m\) is the same actual unit of the Cayley formula; see half-character-deck-rigidity.md §§2–3 for its derivation. The signed \(E\)-indices are all distinct modulo 41. The difference of any two such rational coefficient polynomials has support at most 32 after reduction modulo \(X^N-1\). A nonzero rational polynomial of degree \(<N=41^n\) vanishing at \(\zeta\) is divisible by \(\Phi_{41^n}(X)=\sum_{r=0}^{40}X^{rN/41}\), and therefore has at least 41 nonzero terms. Thus equality of two numerical derivatives would require equality of their exact rational coefficient arrays. The unique magnitude 900 coefficient at \(\pm98g\kappa_m\) forces the two relative twists to be \(+1\) or \(-1\), with matching or opposite \(\epsilon\), respectively. In the negative case, the fixed coefficient \(-50\) at \(72g\kappa_m\) flips sign, a contradiction. In the positive case the coefficient \(3\eta\) at \(127g\kappa_m\) forces equality of the two \(\eta\) signs as well. This works even at \(N=41\).

Hence every nontrivial combined alternative has a different analytic intensity function at each \(5\nmid m\); in fact by Lindemann–Weierstrass the numerical intensities differ at every nonzero real algebraic \(s\). If it shared any eigenvalue up to an algebraic scalar with the original pin, the theorem would force analytic projective spectral equality, with \(|\omega|=1\) by unitarity at \(s_0\). Its intensities would then agree for the entire real \(s\)-axis, contradicting (2). Therefore **every eigenvalue ratio between the literal pin and any of the other \(4\varphi(N)-1\) combined Galois/dyadic alternatives is transcendental** (within the actual toric irreducibility scope). No assertion of irreducibility for arbitrary half-translated generators or pairwise disjointness between two nonoriginal alternatives is needed.

This separates also any equal integer powers: coincidence of a powered eigenvalue would give an algebraic root-of-unity ratio. At fixed \(N\) it gives exact late-clock cross orthogonality:
\[
 \lim_{L\to\infty} \frac1L\sum_{m=1}^L
       \operatorname{Tr}U(s_0)^m\,\overline{\operatorname{Tr}V(s_0)^m}=0
\]
for each nontrivial alternative, by the finite geometric series. The same holds for any fixed positive clock decimation. This is not a uniform Heisenberg-time cancellation estimate.

3. **Independent exact spectral algebra at the pin.** Algebraic independence of the evaluated joint monomials identifies the literal secular field over \(\overline{\mathbb Q}(e^{is_0 b_1},\dots,e^{is_0 b_r})\) with its generic rational-function-field specialization. Irreducibility therefore gives degree exactly \(N\) for each actual eigenvalue over that field. This qualitative statement does not assert numerical conditioning or eigenphase distribution.

**Verification and boundary.** The proof is a standard resultant argument after the already registered native irreducibility theorem, not a new verification of the full toric wall analysis. The below-41 support guard and the actual combined-family derivative data are independently replayed in half-character-deck-replay.py and formalized in HalfCharacterDeckFinite.lean for the finite arithmetic. No uniform physical eigenphase gap follows, since exact non-identities at algebraic parameters may be arbitrarily close. The registry source TRACE-1097 assumed entire powered-spectrum equality; its final irreducibility assertion is the key input. TRACE-1516/1519 already give projective nonisospectrality for selected Galois comparisons, but not the one-root implication here. No external priority claim.

