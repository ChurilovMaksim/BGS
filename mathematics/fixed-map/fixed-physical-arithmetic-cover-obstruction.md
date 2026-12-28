# Hidden arithmetic fibres: fixed local gates with no commuting affine symmetry and non-Sine spectra

**Registry:** BGS-TRACE-1798. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Candidate, scope.** Fixed real trigonometric-polynomial Hamiltonians on the same two-dimensional torus and checkerboard cat as the literal model, at the same fixed physical coupling `tau=10^-80`. This is a counterexample to a universality criterion using only nonlinear Anosov dynamics, finite local gates, and absence of commuting affine automorphisms. The constructed maps are not even C^1-diffeomorphically conjugate to an affine map. It is not a counterexample to symmetry-resolved BGS, to a criterion requiring a simple complete spectrum, or to the unchanged literal primitive generator. All multiplicities below are *complete, unresolved* spectra. No claim about the compact Heisenberg-band canonical statistic follows solely from a collision atom.

## 1. Quantum and classical setup

Use the raw Weyl convention for odd `N`:
\[
 D_N(a,b)u(x)=e_N(a(x+h_N b))u(x+b),\quad
 h_N=2^{-1}\pmod N,\quad e_N(z)=e^{2\pi iz/N}.
\]
The ordinary physical Weyls are `W_N(a,b)=(-1)^{ab}D_N(a,b)` for integer labels. Let
\[
 C=\begin{pmatrix}3&2\\4&3\end{pmatrix},\qquad
 S=C^T=\begin{pmatrix}3&4\\2&3\end{pmatrix},\qquad
 M_N D_N(v)M_N^*=D_N(Cv).
\]
Since `C=I mod 2`, the covariance also holds for ordinary Weyls with their integer frequency labels. Write `Op_N(f)=sum_v fhat(v) W_N(v)`, `K_N(f)=exp(iN tau Op_N(f))`, and `U_N(f)=K_N(f)M_N`. There is no random phase or coupling average.

For a real symbol `f`, set `X_f=J grad f/(2 pi)`, `J(q,p)=(p,-q)`, and let `phi_f^t` denote its time-t flow. The classical map for the above adjoint convention is
\[
 F_f=S\circ\phi_f^\tau .
\]
This sign and order follow directly from the ordinary Weyl product `W_N(u)W_N(v)=exp(-pi i det(u,v)/N)W_N(u+v)`. Thus `iN[W_N(u),W_N(v)]=2N sin(pi det(u,v)/N)W_N(u+v)`, and replacing the sine by its argument gives the Fourier coefficients of `X_f a`. The cubic remainder summed against fixed smooth Fourier coefficients is \(O_{\rm op}(N^{-2})\); smooth transported symbols have uniformly bounded weighted Fourier norms for a fixed time interval. Unitary Duhamel gives `Ad_{K_N(f)} Op_N(a)=Op_N(a o phi_f^tau)+O_op(N^-2)`. Exact cat covariance and boundedly many factors preserve that Egorov error. This is the same fixed-physical normalization as FM035/TRACE1481, but we use explicitly stated labels and adjoint convention.

## 2. A fixed coprime arithmetic factor that a whole class of nonlinear kicks cannot remove

Let `p` be an odd prime, `N=p L`, `(L,p)=1`, with `L>1` odd. Let the physical symbol be `f(x)=g(p x)`, where `g` is any fixed real trigonometric polynomial, including asymmetric mixed symbols. There is an exact projective tensor factorization
\[
 U_N(g(p\cdot))\simeq M_{p,r_p}\otimes V_L,
 \quad r_p=L^{-1}\pmod p,
 \tag{1}
\]
where `M_{p,r_p}` is the character-r_p metaplectic implementation of C and `V_L` is a unitary on the L-dimensional factor. The same conclusion holds if the single kick is replaced by any finite product of kicks whose integer Fourier supports lie in `p Z^2`.

Indeed choose the CRT integers `r_p,r_L` so that `L r_p+p r_L=1`. With the unitary identification of the position space by residues, the raw Weyl translation factors exactly:
\[
 D_N(a,b)=D_{p,r_p}(a,b)\otimes D_{L,r_L}(a,b),
 \quad
 D_{d,r}(a,b)u(x)=e_d(r a(x+h_d b))u(x+b).
 \tag{2}
\]
The identity follows on every position entry from `e_N(z)=e_p(r_p z)e_L(r_L z)`, using reduction of the modular half. Nonzero unit character Weyls span the complete matrix algebra. Therefore the product of the two cat implementations has precisely the covariance of M_N and differs only by a unit scalar. Existence of either cat implementation follows by unitary equivalence of the finite irreducible Weyl representation and its label transform C, or by the usual quadratic kernel (here the off-diagonal entries are units at odd d). This elementary factorization is the known coprime Weil factorization, not a new representation-theoretic theorem.

For labels `p v`, the p factor in (2) is the identity. The physical sign `(-1)^{p^2 v_1 v_2}=(-1)^{v_1 v_2}` is absorbed into the L factor. Thus every such symbol quantizes to `I_p tensor B_L` with Hermitian B_L; functional calculus gives the same tensor structure for every kick, however large N tau is. This proves (1).

Suppose C mod p has order d and `C^j-I` is invertible mod p for every `1<=j<d`. Rephase M_{p,r_p} so that its d-th power is I. The exact action of its adjoint on all p^2 Weyl basis labels has trace equal to the number of fixed labels. For `1<=j<d` this gives
\[
 |\operatorname{Tr} M_{p,r_p}^j|^2
 =\operatorname{Tr}\operatorname{Ad}_{M_{p,r_p}^j}=1.
\]
If `m_k` is the multiplicity of the k-th d-th root, finite Fourier inversion yields
\[
 |m_k-p/d|\le (d-1)/d.
\]
Consequently each root multiplicity is at least `ceil((p-d+1)/d)`. Tensoring with an arbitrary unitary cannot decrease that lower bound, even if some products coincide.

For the actual C and p=41,
\[
 C^5-I=41\begin{pmatrix}82&58\\116&82\end{pmatrix}.
\]
Its order mod 41 is 5, and det(C-I)=-4 is a unit. Since every j in 1,...,4 is invertible modulo 5, a fixed vector for C^j is also fixed by C. Thus the hypothesis holds, and all five multiplicities of M_{41,r} are 8 or 9 (one is 9). In particular all eigenvalues of (1) have multiplicity at least 8, for all real tau and all such g. More precisely
\[
 |\operatorname{Tr} U_{41L}^m|^2
 =\begin{cases}
 41^2 |\operatorname{Tr}V_L^m|^2,&5\mid m,\\
 |\operatorname{Tr}V_L^m|^2,&5\nmid m.
 \end{cases}
 \tag{3}
\]
No statistics, simplicity or arithmetic hypotheses on V_L were inserted. The dimensions with v_{41}(N)=1 form a positive-density subset of odd dimensions (relative density 40/1681). This is not the 41-primary tower.

## 3. Exact duplication on the whole 41-primary tower: normalized deck orbits, not the half-character deck

Now suppose `p^2|N` with p odd and retain the symbol `g(p x)`. This argument is different from CRT and works on the pinned dimension sequence N=41^n, n>=2, although it changes the symbol. Write `b=N/p` (only in this paragraph). The subgroup
\[
 H=\{D_N(bw):w\in\mathbf F_p^2\}
\]
is an *actual abelian group of unitaries*, with no residual cocycle: \(b^2/N=N/p^2\) is integral. Every nonidentity element has zero trace, so the exact character projections
\[
 E_a=p^{-2}\sum_{w\in\mathbf F_p^2}e_p(-a\cdot w)D_N(bw)
 \qquad(a\in\mathbf F_p^2)
\]
are orthogonal projections of rank N/p^2 summing to I. All `D_N(pv)` commute with H, by the Weyl commutator phase since pb=N. Consequently the kick preserves every E_a, while M_N permutes their spaces by \(a\mapsto C^{-T}a\). Hence for each orbit O of that permutation, the direct sum (E_O=\sum_{a\in O}E_a) is U_N-invariant.

If g is inversion-even, the parity R u(x)=u(-x) commutes exactly with U_N. Indeed R sends D_N(v) to D_N(-v); ordinary signs agree at +/-v, and even g gives the same generator. The metaplectic conjugate M_N R M_N^* has the same Weyl covariance as R since -I commutes with C, hence is a scalar times R. Taking traces (Tr R=1 at odd N) makes that scalar 1. Thus R interchanges E_O and E_{-O}, preserving their full eigenvalue multisets.

If the order of C mod p is odd, no orbit other than {0} equals its negative: if `C^{-T j}a=-a`, raise to the odd group order to obtain a=-a, hence a=0. In particular with p=41 there are 336 nonzero orbits of length 5, paired into 168 distinct opposite-orbit pairs. The zero orbit has dimension N/p^2. The remaining `(1-p^-2)N` eigenvalue labels occur in exact equal-spectrum copies. Thus any eigenvalue of multiplicity one can come only from the zero orbit, and the total multiplicity outside the zero orbit is even at every phase. This argument also applies to a finite product of inversion-even p-imprimitive kicks.

The multiplicity bound is meaningful even if additional collisions occur across different orbit pairs or with the zero block. At N=41 (n=1), every 41-imprimitive kick is scalar and the stronger multiplicity-8 bound holds directly. Thus the even example has the duplication obstruction at **all** N=41^n, n>=1, at every real coupling. Combined with (1), the even example also has an obstruction on all odd N divisible by 41.

This is not the earlier dyadic H of fixed half-translations in the classical coordinates, nor a noncommuting sign mixture: it is a subgroup of exact modular Weyl operators for the *changed imprimitive symbol*. In particular it would be incorrect to infer the same reducing algebra for the literal 32-mode generator with primitive labels.

## 4. A single fixed bounded continuous test and an Abel lower bound

Let the N spectral phases be measured in turns and repeated periodically, unfold by N, and translate by a uniform origin on the length-N circle. Denote the resulting stationary point measure (with multiplicity) by Xi_N. Its intensity is exactly one, independent of degeneracies. Let k_lambda be the multiplicity of each distinct phase.

In case (1), every k_lambda>=8. Therefore for an interval I of length 1/2,
\[
 \Pr(\Xi_N(I)=1)=0,\qquad
 N^{-1}\sum_\lambda k_\lambda(k_\lambda-1)\ge7.
 \tag{4}
\]
In case (3), a singleton count in I must have a phase belonging to the zero orbit. By its expected count this gives
\[
 \Pr(\Xi_N(I)=1)\le 1/(2p^2),\qquad
 N^{-1}\sum_\lambda k_\lambda(k_\lambda-1)\ge1-p^{-2}.
 \tag{5}
\]
Both inequalities are for complete unresolved spectra. The second follows since every phase with a nonzero-orbit label has total multiplicity at least two.

The count event itself is not used as a continuity assumption. Fix I=[-1/4,1/4], delta=1/1000, and a continuous piecewise-linear chi equal to 1 on I, decreasing linearly to zero at distance delta outside I, zero thereafter. For locally finite point measures define the **single common bounded continuous local functional**
\[
 H(\xi)=\bigl(1-|\langle\chi,\xi\rangle-1|\bigr)_+.
\]
It equals the singleton indicator unless the two taper intervals contain a point. By intensity one and Markov, the expectations differ by at most 2 delta. The density-one Sine_2 determinantal field has first moment |I| and second factorial moment at most |I|^2 (its pair density is 1-sinc^2(pi(x-y))). Since `1_{n=1}>=n-n(n-1)` for every nonnegative integer n, its singleton probability is at least 1/2-1/4=1/4. It follows for both cases and for every stated N that
\[
 \mathbb E H(\mathrm{Sine}_2)-\mathbb E H(\Xi_N)
 \ge 1/4-1/(2\cdot41^2)-4/1000
 > 0.24 .
 \tag{6}
\]
No tightness of a higher count moment, convergence of factorial moments, or exclusion of mass escape is needed. This is an actual fixed continuous weak-law obstruction, not merely a large atom in an unbounded statistic. For the factorial pair-displacement measure the left sides in (4),(5) give exactly its zero-displacement atom (with the stated 1/N normalization). The triangular continuous test g(s)=(1−4|s|)_+ has Sine_2 expectation at most its integral 1/4 and the finite pair mass lower bounded by that zero-displacement atom.

There is also a complete **positive Abel** statistic obstruction. Let
\[
 B_N=N^{-2}\sum_{m\ge1}e^{-2m/N}|\operatorname{Tr}U_N^m|^2 .
\]
For r=e^{-2/N}, the Poisson kernel \(P_r(t)=1+2\sum_{m\ge1}r^m\cos(mt)\) is positive, and \(P_r(0)=\coth(1/N)\ge N\). Summing over all labeled pairs of phases in radians gives exactly
\[
 B_N=\frac{\sum_{i,j}P_r(\theta_i-\theta_j)-N^2}{2N^2}
 \ge\frac{N^{-1}\sum_\lambda k_\lambda^2-1}{2}.
\]
Consequently B_N>=7/2 in the CRT case, and \(B_N\ge(1-41^{-2})/2\) in the tower case. The expected CUE Abel statistic tends to int_0^\infty e^{-2s}\min(s,1)ds=(1-e^{-2})/4<1/4; this compares expectations, not concentration of individual samples. Positivity here uses the whole Abel spectrum; this estimate does not by itself give a lower bound for the different compact shifted-window canonical weight.

## 5. Explicit fixed nonlinear Anosov example with trivial commuting affine centralizer (CRT case)

Take the asymmetric real fixed symbol
\[
 f_A(q,p_0)=\cos(2\pi 41q)+\cos(2\pi41p_0)+\sin(4\pi41q)-\tfrac12\sin(8\pi41q)+\cos(2\pi41(q+p_0)).
 \tag{7}
\]
Here p_0 is the momentum coordinate, not the prime. Every Fourier coefficient is Gaussian rational, and all labels lie in 41 Z^2. The map \(F_A=S\circ\phi_{f_A}^{\tau}\) at `tau=10^-80` is genuinely nonlinear, analytic and symplectic. We prove that **no nonidentity affine torus automorphism commutes with it**, including affine inversions and determinant -1 maps. This does not claim that it has no nonlinear, reversing or quantum symmetry.

The following elementary quantitative facts will also be used in the next section. Use maximum norms for vectors and the induced row-sum norm for derivatives. For the trigonometric symbols in (7) and (8) below, direct Fourier coefficient bounds give \(\|X_f\|_\infty\le B=300\), \(\|DX_f\|_\infty\le L_0=200000\). Indeed \(\sum|\widehat f(v)|\|v\|_\infty\le 287\) for (7), and \(2\pi\sum|\widehat f(v)|\|v\|_\infty\|v\|_1< 7\cdot26896<200000\). The others are smaller. Thus
\[
 \|\phi_f^\tau-x\|_\infty\le B|\tau|,\quad
 \|\phi_f^\tau-x-\tau X_f(x)\|_\infty\le (L_0B/2)\tau^2,\quad
 \|D\phi_f^\tau-I\|_\infty\le e^{L_0|\tau|}-1 .
\]
In the fixed eigenbasis of S with basis columns (sqrt(2),1), (sqrt(2),-1), the condition-number upper bound in max norm is <3. Thus D F_A differs from diag(3+2sqrt(2),3-2sqrt(2)) by <10^-70 in this basis, and the same is true within 10^-68 of the inverse diagonal for D F_A^-1 (by the inverse matrix identity). The unstable cone `|v_s|<=|v_u|/2` and the stable cone for the inverse are strictly invariant and expand by at least 5 in their leading coordinate. The uniform cone criterion proves Anosov at this explicit fixed tau, not just for an unspecified neighborhood. The identical argument gives Anosov for the base even map below; its smooth conjugate remains Anosov. Topological conjugacy to the mixing hyperbolic linearization by the standard torus Anosov classification, and mixing of its smooth invariant area by the classical Gibbs equilibrium theorem, also apply; no quantitative decay rate is asserted.


The nonlinear map is furthermore **not C^1-diffeomorphically conjugate to any affine torus automorphism**. The two sine terms in (7) have canceling gradients at zero, while the cosine terms have zero gradient there; hence zero is an exact fixed point of the flow and F_A. At zero its Hessian is \(-4\pi^2 41^2\left(\begin{smallmatrix}2&1\\1&2\end{smallmatrix}\right)\), as the sine Hessians vanish. Consequently \(D F_A(0)=S\exp(\tau D X_{f_A}(0))\) and
\[
 \operatorname{tr}D F_A(0)
 =6+8\pi41^2\tau+r,\qquad
 |r|\le14L_0^2\tau^2 < 8\pi41^2\tau.
\]
The bound follows from the matrix exponential tail \(e^{L_0|\tau|}L_0^2\tau^2/2\), the norm bound \(\|S\|\le7\), and \(|\operatorname{tr}B|\le2\|B\|_\infty\). Thus the trace is strictly above 6. A C^1 conjugacy to an affine map must carry the fixed point to a fixed point and conjugate the two derivatives there; the affine linear part must also be integrally similar to S by homotopy, so would have trace exactly 6. Contradiction. This is stronger than merely verifying the map is nonlinear or smoothly conjugate to the bare cat.

Write the lift \(F(x)=Sx+d(x)\), with d periodic. Every flow above is area preserving and has mean-zero displacement: integrate its time derivative X_f against area, using preservation and zero Fourier constant of X_f. The mean-zero property is preserved by products of such flows and the linear S (the composition displacement mean is the sum with the corresponding linear action). For this F, the displacement satisfies
\[
 \|d-\tau S X_{f_A}\|_\infty\le 7L_0B\tau^2/2< 3\cdot10^8 \tau^2 .
\]

First a useful centralizer lemma. If A(x)=T x+t, `T in GL(2,Z)`, commutes with F on the torus, their homotopy actions give TS=ST, and the lifts give
\[
 d(Tx+t)-T d(x)=t-St+k,qquad k\in\mathbb Z^2.
\]
Averaging and using zero mean makes the right side zero, so \(t\in\mathrm{Fix}(S)=(\tfrac12\mathbb Z/\mathbb Z)^2\) (S-I has Smith invariants 2,2). Writing T in integer entries, commutation forces \(T=\left(\begin{smallmatrix}a&2c\\c&a\end{smallmatrix}\right)\). Its real eigenvalues are \(a\pm\sqrt2 c\) in the S eigenbasis, with product +/-1. Unless T=+I or -I, neither has modulus one: the only additional unit-modulus real possibility (1,-1) would require a=0 and 2c^2=1. Hence T is hyperbolic otherwise. Boundedness of \(d(T^n x+\cdots)=T^n d(x)\) for all integer n then gives d(x)=0 everywhere. This would make F linear. So for any nonlinear such F, the only possible affine commuting maps have linear part +/-I and t in the four fixed half-translations.

We now exclude those possibilities using just three Fourier coefficients of d, with rigorous error dominance. Write \(d_v=\widehat d(v)\). At v=41 e_1 and 41 e_2, the leading \(\tau S\widehat X_{f_A}(v)\) is purely imaginary, nonzero, and of max norm at least \(41|\tau|/14\), since `||S^-1||_infty=7` and the axis cos coefficients are 1/2. Their errors are at most \(3\cdot10^8\tau^2\), so both d_v are nonzero. This also establishes nonlinearity. Every nonzero half-translation has phase -1 at one of these odd-axis labels, which contradicts d(x+t)=d(x).

For an affine inversion, exact commutation requires \(d(-x+t)=-d(x)\), so \(e^{-2\pi i v\cdot t}d_{-v}=-d_v\). At v=82 e_1 the half-translation phase is always +1. The sine coefficient at this v is -i/2, and \(\widehat X_{f_A}(v)=i Jv\widehat f_A(v)\) is real and equal to the coefficient at -v. Thus \(\tau S(\widehat X(v)+\widehat X(-v))\) has norm at least \(82|\tau|/7\), larger than twice the rigorous error. This contradicts d_{-v}+d_v=0 for every t. All commuting affine automorphisms except the identity have been excluded.

By Section 2, this very map with one fixed *asymmetric* Fourier kick has complete eigenvalue multiplicities >=8 and the uniform weak-law and Abel defects (6) on N=41L, (41,L)=1. It is consequently not sufficient to test just the absence of an affine commuting symmetry. The CRT factor exhibits an exact *quantum* symmetry algebra containing the full commutant of the 41-dimensional cat factor tensored with identity. Its cat eigenspaces have multiplicities 8/9, carrying full matrix algebras. Fully resolving that algebra changes the statistic, so this is not a symmetry-resolved counterexample.

## 6. A prime-tower fixed three-gate example with primitive support and the same absence of commuting affine symmetries

Use instead
\[
 \begin{split}
 f_E(q,p_0)&=\cos(2\pi41q)+\cos(2\pi41p_0),\\
 h(q,p_0)&=\cos(2\pi q)+\cos(2\pi p_0)+\sin(4\pi q)+\cos(2\pi(q+p_0)).
 \end{split}
 \tag{8}
\]
The base `U_N(f_E)` has the even deck obstruction in Section 3 on N=41^n. Now form the exact fixed-gate conjugate
\[
 \widetilde U_N
 =K_N(h) U_N(f_E)K_N(h)^*
 =K_N(h)K_N(f_E)K_N(-h\circ S) M_N.
 \tag{9}
\]
The second equality is exact Weyl covariance, not an approximate BCH replacement. The three symbols are fixed bounded trigonometric polynomials, with Gaussian-rational coefficients, and the union of their supports generates the full integer Fourier lattice (already h has both axis generators and a mixed label). The number of gates is exactly three, independent of N, and the physical coupling of each is the same fixed tau. The exact spectra equal those of U_N(f_E), including the duplication fraction and weak-law/Abel barriers on the entire 41-primary tower. In particular the complete spectrum is not simple by the duplication bound. Conjugating the even centralizer reveals a hidden *nonlinear* rather than affine classical parity symmetry.

By the above adjoint convention, the classical map corresponding to (9) is
\[
 \widetilde F=\phi_{-h}^\tau\circ S\circ\phi_{f_E}^\tau\circ\phi_h^\tau .
\]
It is smooth symplectically conjugate to the base Anosov map, but neither map is C^1-diffeomorphically conjugate to an affine map: at the exact base fixed point zero, \(D X_{f_E}=-2\pi 41^2 J\), so with \(a=2\pi41^2\tau>0\),
\[
 \operatorname{tr}D F_{f_E}(0)=6\cos a+2\sin a>6.
\]
For \(0<a<1/10\), the elementary bounds \(\cos a\ge1-a^2/2\) and \(\sin a\ge a-a^3/6\) give the strict inequality. Trace at the corresponding fixed point is preserved by the smooth conjugacy. The same homotopy argument excludes a C^1 affine conjugacy. Its mean displacement is zero as above. Expanding the fixed finite composition and using the flow bounds quantitatively gives
\[
 \widetilde d(x)=\tau\{S X_{f_E}(x)+S X_h(x)-X_h(Sx)\}+R(x),
 \qquad \|R\|_\infty\le2\cdot10^9\tau^2.
 \tag{10}
\]
For clarity, the first two flows contribute an error at most \(2L_0B\tau^2\); multiplying by S costs 7; their exact shift from Sx is at most \(14B|\tau|\). The final flow contributes at most \(14L_0B\tau^2+L_0B\tau^2/2\) additional error. The sum is below \(2\cdot10^9\tau^2\).

At the three labels e_1,e_2,2e_1, only \(S X_h\) supplies the indicated Fourier coefficient in (10). Indeed the f_E labels are +/-41 e_j, and the transform of h's support by S^T is exactly
`+/- (3,4), +/- (2,3), +/- (6,8), +/- (5,7)`.
None meets those three labels or their negatives. The leading terms at the two primitive cos coefficients have modulus at least `|tau|/14`, and the separately bounded remainder is too small to cancel them; hence d_v is nonzero at both labels, and the even-frequency sine coefficient gives `||d_v+d_{-v}||>=2|tau|/7-4e9 tau^2>0`. Thus the same centralizer lemma and half-translation/inversion argument exclude all nontrivial commuting affine torus automorphisms of the nonlinear map \(\widetilde F\).

This is a fixed physical *bounded local product* obstruction even with primitive joint Fourier support and trivial affine centralizer, on the very 41-primary dimension sequence. It is **not** a single-exponential primitive kick and does not disprove any theorem requiring a particular one-step chronology or exact nondegenerate spectral arithmetic of the original kick. The entire result uses exact conjugation, not semiclassical spectral similarity: the hidden quantum symmetry algebra and duplicate blocks are simply conjugated by the fixed primitive gate. It also does not address level statistics after full symmetry reduction or after selecting one copy from each orbit pair.

## 7. Relationship to established results and novelty boundary

- The coprime decomposition of finite Weyl operators and the cat implementation is classical. A directly checked primary reference is P. Kurlberg, A. Ostafe, Z. Rudnick, I. E. Shparlinski, *On Quantum Ergodicity for Higher Dimensional Cat Maps*, Commun. Math. Phys. 406, 174 (2025), DOI [10.1007/s00220-025-05350-1](https://doi.org/10.1007/s00220-025-05350-1), §2.2 Lemma 2.1, §2.3 Lemma 2.2. The proof here specifies the physical ordinary sign and derives the complete kicked tensor law when the support is imprimitive; the cited theorem is for the linear map and its observables.
- Known arithmetic cat spectral degeneracies: J.P. Keating, *The cat maps: quantum mechanics and classical motion*, Nonlinearity 4 (1991), 309–341, DOI [10.1088/0951-7715/4/2/006](https://doi.org/10.1088/0951-7715/4/2/006); P. Kurlberg and Z. Rudnick, *Hecke theory and equidistribution for the quantization of linear maps of the torus*, [arXiv:chao-dyn/9901031](https://arxiv.org/abs/chao-dyn/9901031). No priority claim for the trace/fixed-label identity, symmetry multiplicities, or the fact that arithmetic cat spectra need not be RMT.
- Standard classical results used for the optional mixing statement: J. Franks, *Anosov diffeomorphisms on tori*, Trans. AMS (1969), DOI [10.1090/S0002-9947-1969-0253352-7](https://doi.org/10.1090/S0002-9947-1969-0253352-7), and A. Manning, *There are no new Anosov diffeomorphisms on tori*, Amer. J. Math. 96 (1974), 422–429; R. Bowen, *Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms*, LNM 470, 1975, ch. 4, DOI [10.1007/BFb0081279](https://doi.org/10.1007/BFb0081279). The explicit fixed-tau Anosov cone proof above does not rely on a structural-stability radius.
- Repository overlap audit against inspected HEAD ca249e3e: TRACE122 (bare trace-square CRT law, expressly no fixed kicked estimate), TRACE1157 (bare prime-power pair comb and nonlinear conjugates of bare maps); TRACE1160 (different T^4 invariant-fibration skew coboundary); TRACE1166 (T^4 even-potential Poisson pair law and parity splitting); TRACE1288 (isospectral comparators); TRACE1481 (smooth appended coboundary normal forms); TRACE790 (near absence of *literal* coarse Weyl commutant); TRACE697 (small general Fourier transported identity, no scalar form-factor conclusion). The older CRT factorization of the primitive 32 modes explicitly acts nontrivially on both factors (e.g. odd newest-sector source), unlike (1). The exact dyadic half-character orbit law is not the actual p-primary Weyl block group used here. Registry/source search for imprimitive symbol CRT factors, affine centralizer, finite-cover multiplicity, and translation-normalized deck found no identical combination.
- The specific proposed contribution is the exact imposed small arithmetic fibre for an entire *fixed nonlinear imprimitive finite-Fourier kick class*, the odd-order opposite-character duplication on a primary tower, a simple continuous test and positive Abel bounds, and explicit two-dimensional examples with proven trivial affine centralizer and a fixed-point derivative obstruction to any C^1 affine conjugacy (with a bounded primitive-support product in the primary example). The ingredients CRT, conjugation, parity and Poisson positivity are elementary/known. No general novelty or external-referee claim, no classification of all quantum symmetries, no original pinned canonical or BGS result.

## 8. Reproducibility

The companion exact finite replay checks all 41^2 character labels, the opposite orbit pairs, the modular phase of the 41^2 deck monomial cat and even kick, CRT phases at representative coprime dimensions, the exact leading Fourier symmetry tests, and rational defect constants. The Std-only Lean file checks finite modular orbit/inequality guards, not the continuum Anosov/Egorov or point-process theorem. Numerical checks if supplied are labeled diagnostic only.
