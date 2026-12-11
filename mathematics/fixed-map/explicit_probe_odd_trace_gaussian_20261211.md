# Independent circular Gaussian traces in a dimension-first limit on an explicit comparison arc

**BGS-TRACE-492 (scoped).**

11 December 2026. **Changed analytic symbol; deterministic parameter fixed
before dimension averaging. Not the literal physical conjecture.** Use either
good symbol \(H=t b\) or \(H=B_s\) in the
[explicit action theorem](explicit_probe_primitive_actions_20261211.md);
the latter arc goes through the literal matrix at \(s=1\), where action
independence fails and the following theorem does not apply. Put
\(F=\Phi^H_{-1/(2\pi)}L\), \(h=(2\pi N)^{-1}\), and for odd \(N\) let
\[
 V_N(H)=\exp(iN Q_N(H))M_N,\qquad
 Q_N(H)=\sum_{k,l}\widehat H(k,l) W_N(k,l),\quad
 W_N(k,l)=(-1)^{kl}T_N(l,k).
\]
Here \(T_N\) uses the modular half, whereas \(W_N\) is the ordinary
Weyl quantization. This formula applies the necessary physical sign,
rather than treating a raw modular symbol as the ordinary one.
The sum converges absolutely and defines a Hermitian finite matrix.

For each primitive geometric orbit \(P\) of period \(d\), take one
independent Haar phase \(Z_P\), re-used at every repetition of this *same*
orbit. Define
\[
 Y_m = \sum_{P:\, d\mid m} d\, a_{P,m}\, Z_P^{m/d},\qquad
 a_{P,m}=|\det(I-DF^m(x_P))|^{-1/2}
 ={\Lambda_{P,m}^{-1/2}\over 1-\Lambda_{P,m}^{-1}} .
\]
Then:

1. Under uniform sampling of odd \(N\in[X,2X]\), for any fixed finite list
   of positive integer clocks \(m_1,\ldots,m_k\), the actual trace vector
   \((\operatorname{Tr}V_N(H)^{m_j})_j\) converges in law and in all joint
   moments to \((Y_{m_j})_j\). The same holds for any fixed odd progression
   (an arithmetic progression all of whose terms are odd) and for odd
   \(N\le X\). The Haar phases are a description of a deterministic
   dimension average, not independently resampled physical kicks.
2. With \(\lambda=3+2\sqrt2\), the limiting variance is
   \(D_m=\sum_{P:d\mid m}d^2 a_{P,m}^2
       =m+O(m\vartheta^m+m(\sqrt\lambda/5)^m)\),
   \(\vartheta=1-1/8000\). Distinct positive clocks have limiting covariance
   and pseudocovariance zero. For any fixed \(k\) and pairwise distinct
   integer clocks with \(\min_j m_j\to\infty\), the vector
   \((Y_{m_j}/\sqrt{m_j})_j\) converges to \(k\) independent standard
   circular complex Gaussians (\(\mathbb E|Z|^2=1\)). Thus this is a
   two-limit trace theorem: odd dimension averaging first, then clocks.
3. At a fixed clock the limit is not literally a Gaussian: it has bounded
   support and \(\mathbb E|Y_m|^4=2D_m^2-\sum_{P:d\mid m}d^4a_{P,m}^4\).
   The sequential statement also implies a possibly extremely slow
   *unquantified* growing-clock window, not a rate or a Heisenberg estimate.

## 1. Why the actual odd-fibre trace has the claimed orbit phases

This normalization cannot be deduced just by applying an even-dimensional
torus trace formula. Write \(\mathcal T_n\) for the plane Weyl translation
and \(R_n=(-1)^{n_qn_p}\mathcal T_n\) for integral \(n\). On odd levels
the latter acts by \((R_n f)(q)=e(N n_p q) f(q-n_q)\). These \(R_n\)
are an honest representation of \(\mathbb Z^2\); \(R_nR_m=R_{n+m}\),
since \(n_p m_q\) is an integer. Also \(\mu_L R_n\mu_L^{-1}=R_{Ln}\):
metaplectic covariance plus \(L\equiv I\bmod2\). For any periodic
plane symbol, its Weyl operator commutes with the integral translations.
The comb fixed by \(R_n\) is preserved. The
[native odd comb calculation, §§3–7](../spectral_research/proofs/research_continuation_2026_10_20/odd_trace_and_algebraic_rigidity.md)
gives the exact descent scalar for the plane lift of \(L\):
\(\zeta_N=e^{2\pi i(3N-1)/8}\), \(M_N=\zeta_N(\mu_L|_{\rm comb})\).
The Weyl quantization of every ordinary Fourier mode descends exactly to
\(W_N(k,l)\). Consequently \(V_N/\zeta_N\) is the exact comb descent
of \(V=\exp(iN\operatorname{Op}^W_h(H))\mu_L\), also for arbitrary
absolutely Fourier-summable analytic \(H\) here.

At each *fixed* \(m\) the native odd comb formula writes
\(\operatorname{Tr}V_N^m/\zeta_N^m\) as one coherent plane-sector trace
of \(R_{-n}V^m\) per \(n\in\mathbb Z^2/(L^m-I)\mathbb Z^2\).
The absolute justification there extends from Fourier polynomial symbols
to the present analytic symbols: for fixed \(N,m\) the Fourier–Weyl word
expansion has summable absolute coefficients, bounded before conjugation
by \(\exp(mN\|\widehat H\|_1)\). Each shifted metaplectic word has
the same absolute coherent Gaussian integral bound, independent of the
shift, as in its (7.5)–(7.6). This proves the required Fubini exchange,
without pretending that this estimate is uniform as \(N,m\) grow.
Cyclicity and the \(R\)-deck give one sector per genuine fixed point.

For the leading fixed-time stationary asymptotic one may use the **plane
sector** computation of [Faure, §5.3.2, eq. (5.25)](https://www.numdam.org/articles/10.5802/aif.2341/).
The local fixed-orbit normal form there is on the plane and does not
require even \(N\); its lattice periodization in §2.3/§3 uses even \(N\)
and is **replaced**, not assumed, in the preceding paragraph. The map here
is exactly its smooth, small Hamiltonian perturbation of a positive-eigenvalue
hyperbolic linear cat; the perturbation Hamiltonian is \(-H/(2\pi)\)
for its unit artificial time. The real Weyl symbol has zero subprincipal
part. For clarity the same leading term is obtained directly by fixed-time
stationary phase in the real global one-step twist graph \(A(Q,q)\) of the
companion proof. The one-step leading kernel is
\(e^{i\pi/4}(2\pi h)^{-1/2} (A_{Qq})^{1/2}e^{iA/h}\) with \(A_{Qq}>0\);
the positive transport starts at \(1/2\) since \(A_{0,Qq}=1/4\).
In a cyclic sector its \(m\)-variable Hessian is negative definite by the
uniform one-step Hessian bound, including the repeated neighbors for
\(m=1,2\). The factor \(e^{im\pi/4}\) cancels the stationary signature
\(e^{-im\pi/4}\), so there is no varying Maslov phase. The amplitude is
\((\prod A_{Qq}/|\det\operatorname{Hess} \sum A|)^{1/2}
=|\det(I-DF^m)|^{-1/2}\). For the last identity, linearization of
\(p_j=-A_q(q_{j+1},q_j),\ p_{j+1}=A_Q(q_{j+1},q_j)\) produces the
cyclic Hessian Jacobi recurrence. Impose \(u_{j+m}=v u_j\);
the corresponding determinant has outer coefficients of magnitude
\(\prod A_{Qq}\) at \(v^{\pm1}\), and its zeros are precisely the two
multipliers of \(DF^m\). Setting \(v=1\) gives the identity, also for
\(m=1,2\) with the edges added rather than discarded. This is the fixed
periodic-orbit leading term, not a new long-time trace formula.

Finally the \((-1)^{n_qn_p}\) in the odd sector cancels the half-Weyl
endpoint \(e(-N n_q n_p/2)\) because \(N\) is odd. The remaining endpoint
identification subtracts \(n_p q_0\) in the cyclic action, exactly as for
the prequantum deck of the companion's §2. Thus repetition multiplies
\(I_P\) by \(m/d\), and all \(d\) marked starts contribute identically:
\[
 \operatorname{Tr}V_N^m
   = \zeta_N^m\sum_{P:d\mid m} d\,a_{P,m}\,e(N(m/d) I_P)+o_{m,H}(1).
                                                               \tag{1}
\]
There are only finitely many fixed points here, so no sum over a growing
number of errors is implicit. This is where the physical Weyl signs,
the winding quotient, the common metaplectic scalar, and cyclic
multiplicity are needed.

## 2. Joint phase law, exact fixed-time moments and sequential limit

By the action theorem, for every nonzero integer vector \(l\) on finitely
many primitive orbits, \(\sum l_P I_P\) is irrational: otherwise an integer
multiple would vanish modulo one. On any arithmetic progression of odd
dimensions the geometric-progression mean of \(e(N\sum l_P I_P)\)
therefore tends to zero, including contiguous dimension windows \([X,2X]\).
Characters, trigonometric-polynomial density and the preceding observation
give joint independent Haar phases for any finite list of orbits.
Restrict further modulo 8 to hold \(\zeta_N\) constant. Its powers in (1)
do not change the joint target: replacing all \(Z_P\) by
\(\zeta_N^{d_P} Z_P\) preserves the product Haar law and multiplies
each \(Y_m\) by \(\zeta_N^m\). All odd subprogressions have the same
limit. The deterministic trace errors in (1) tend to zero; for fixed
clocks the orbit sums and exact traces are eventually uniformly bounded.
This proves convergence also of each fixed polynomial joint moment.

For distinct \(m,n\) a term from the same orbit in their covariance
has unequal powers \(m/d,n/d\), hence mean zero. Independence across
different orbits settles the other terms, and no positive powers survive
in a pseudocovariance. At a single clock independent Haar factors
\(Z_P^{m/d}\) give the displayed fourth moment by directly pairing
the two positive and two negative factors; a term using just one orbit
is counted in both pairings and must be subtracted once.

Area preservation, cone expansion \(\Lambda_{P,m}\ge5^m\), and the explicit
strip bound \(\|F-L\|_\infty<10^{-78}\) from the companion place these
maps within the numerical hypotheses of
[the classical trace proof, §§1–3](../spectral_research/proofs/research_continuation_2026_10_20/classical_trace_and_pair_diagonal.md).
Its conjugated Fourier operator estimate depends here on the linear cat
and strip displacement, not on polynomiality of the specific kick:
the entries are Fourier integrals of \(e(k\cdot(F-L))\), controlled by
contour shift on the strip. Its trace-class difference from the linear
operator has norm \(<10^{22}\|F-L\|_\infty\), the complementary operator
norm is \(\le\vartheta\), and its flat-trace identity is
\(\sum_{F^m x=x}|\det(I-DF^m(x))|^{-1}=1+O(\vartheta^m)\).
These are the existing classical estimates, not a random-phase assumption.
The number of roots of least period less than \(m\) is
\(\le\sum_{j\le m/2}|\det(I-L^j)|=O(\lambda^{m/2})\).
Each squared amplitude is \(\le2\cdot5^{-m}\). Consequently
\(\sum_{F^m x=x}d(x)|\det(I-DF^m(x))|^{-1}
=m+O(m\vartheta^m+m(\sqrt\lambda/5)^m)\), as claimed.

For a fixed \(k\), write the normalized \(k\)-vector as a triangular array
of independent centered vectors indexed by primitive geometric orbits.
For each coordinate the modulus of any one summand is bounded by
\(\sqrt{m_j}5^{-m_j/2}/(1-5^{-m_j})\); hence the largest norm tends
to zero as \(\min_j m_j\to\infty\). For distinct clocks the complex
covariance is diagonal with entries tending to one and pseudocovariance
identically zero, as just proved. The Lindeberg condition for every
real linear combination is automatic from the uniform summand bound;
the scalar Lindeberg theorem and Cramér–Wold give independent standard
circular Gaussians. No uniform estimate for the quantum error in (1)
is being used. If desired, joint moment convergence in this second
limit also follows: Hoeffding's inequality for each real or imaginary
coordinate of the independent centered sum bounds its tails uniformly,
since the sum of its squared deterministic amplitude bounds is
\(D_m/m=O(1)\). Thus moments are uniformly integrable.

For the weak co-growing corollary fix \(k,H\). For every \(K\), convergence
in bounded-Lipschitz distance holds on the finite list of all distinct
\(k\)-tuples with clocks \(\le K\). Choose increasing \(X_K\) so beyond it
all these distances for the normalized quantum vector on \([X,2X]\) from
its corresponding Haar orbit vector are \(<1/K\); enlarge \(X_K\) so it
tends to infinity. With \(M(X)=\max\{K:X_K\le X\}\), any such tuple
bounded by \(M(X)\) whose smallest clock tends to infinity has the stated
Gaussian limit. No explicit growth rate is supplied, even logarithmic;
this nonuniform diagonal corollary must not be relabeled as an Ehrenfest
or Heisenberg theorem. Nothing here determines spacings or microscopic
point processes of individual matrices.
