# Unweighted microscopic rank-r boundary transport from the local marked input law, with arbitrary multiplicities

**General comparison candidate at fixed r, no Sine assumption on the initial law once its component density is one.** Extends the method of maintained TRACE2025 (marked Sine fixed aperture Clark transport) to compare the *unweighted* outgoing spectra of distinct prescribed frame ensembles at any common stationary unit-component-density input. Unlike recovery from the support of a matrix measure, the determinant derivative retains multiplicities invisible to the port at finite N. This is relevant to the new finite Haar aperture backward-Sine criterion (root SHA96c0cd03, contingent on the separate one-reflection retrospective theorem of micro). It does not evaluate the actual native output.

Fix r, deterministic U_N, and orthonormal Stiefel isometries E_N, \widetilde E_N:C^r→C^N sampled from frame ensembles independent of a single common uniform root X. Suppose along a subsequence the original unweighted common-origin laws converge to P, component density exactly one almost surely, and both joint input laws of the original unweighted process and matrix positive mass process

    M_N=Σ_(distinct a,k) N E_N* Π_a(U_N) E_N δ_(x_a−X+kN)

converge to the same process (Ξ,M), where Ξ has law P and, conditionally on the labeled configuration including multiplicities, M attaches independent g g* to each label, g∈C^r standard complex Gaussian (sum collided masses). Let B_N→B in U(r), deterministic with respect to the frame and origin. Then the outgoing unweighted point laws of

    V_N=(I+E_N(B_N−I)E_N*) U_N

and analogously \widetilde V_N have the same weak limit; this limit is determined by (Ξ,M) and B, requiring neither prior pair UI nor simplicity nor finite cyclicity. In particular with one Haar comparison frame, any second ensemble giving the same input mark law has the same unweighted outgoing law.

## Joint marked resolvent continuity

Let t∈R, η>0, z=exp(2πi(X+t+iη)/N), G=E*(I−zU_N*)^-1 E, H=2G−I. Its real and imaginary Hermitian parts are exactly the matrix Poisson and conjugate-Poisson convolutions with M as in TRACE2025 Eq.(2). The far kernel for imaginary part is not absolutely integrable.

For each fixed unit q∈C^r the scalar q*Mq is a density-one exponentially marked stationary point measure. Its component density is one almost surely by the count ergodic theorem for Ξ plus the conditional iid mark strong law along the labeled sequence. Its Poisson average at height A tends to one in L1 as A→∞. To see this without any count variance premise, the spatial cumulative mass divided by length tends to one in both directions a.s.; integration by parts against the dilated Cauchy kernel gives almost-sure convergence using eventual linear bounds on cumulative mass, and equal mean one gives L1. The prelimit scalar marked measure has exact origin-averaged first intensity one for every frame. For every fixed A its Poisson average converges in law by local joint marked convergence and integrable tails; mean one on both sides yields convergence of E|P_A*M−1| via 2(1−E min(P_A*M,1)). Apply the scalar uniform-circle Hilbert tail inequality TRACE2025 Eq.(3): broad-height imaginary conjugate-Poisson fields vanish in probability as A→∞ after N→∞. Polarize finitely many q's to transfer matrix entries. For fixed η,A, subtract the broad imaginary field at height A from that at η: integrable O_A((1+|x|)^−3) tail and local convergence then identify joint limits with the original Ξ at any finite list of off-real probes. Send A→∞ to obtain the canonical matrix H law determined by (Ξ,M); this repeats TRACE2025 §1 but replaces the sine-specific variance bound by the true component-density and iid mark ergodic theorem.

H is analytic in the upper half-plane probe w=t+iη and Re H≻0 at each fixed w in the limit: Poisson coefficients are strictly positive and Ξ has infinitely many labels, r of whose iid Gaussian marks span almost surely. The analytic function limit and its derivatives at probes may be obtained jointly by tightness in the compact-open topology. For clarity, on a disk centered at w0 in the upper half-plane, the scalar q*H(w)q is positive-real analytic, so Carathéodory/Harnack (or disk Schwarz after Möbius normalization) bounds its sup on a strictly smaller disk by C(|H(w0)|+1) for finitely many polarized q. A finite chain of overlapping disks exhausts compacts; tightness of finite probe values then gives tightness of analytic fields by Montel. Evaluation on a countable dense set determines the unique limit. Derivatives converge by Cauchy's formula, avoiding unproved direct tail of a real principal value derivative. Positive definiteness holds jointly on any prescribed finite probes and by Harnack throughout compact connected domains.

## Exact determinant ratio observes the unmarked difference

For D_X(z)=det(I−z X*), exact finite determinant lemma yields

    D_{V_N}(z)/D_{U_N}(z)
       = det[I−(G−I)(B_N*−I)]
       = det G · det(I−S B_N*),      S=I−G^-1.

Order matters for the matrix but determinants cyclically agree. Both factors are nonzero in the upper half-plane probe: strict Re H≻0 implies strict contraction of S=(H−I)(H+I)^-1 and invertibility of G. The same holds in the limiting field. Hence quotient and its analytic logarithmic derivative (Q'/Q, needing no choice of log branch) converge jointly with initial Ξ at every finite probe list and are identical for the two frame ensembles.

With w=t+iη the finite periodic Poisson convention of TRACE2025, differentiating the determinant yields exactly

    P_(N,η)*(Ξ_V−Ξ_U)(t)
        = −(1/π) Im ∂_w log [D_{V_N}(exp(2πi(X+w)/N))
                                  / D_{U_N}(exp(2πi(X+w)/N))].   (1)

Indeed ∂_w log D_U=−(2π i/N) Σ_j[(1−z e^(−iα_j))^-1−1], whose imaginary part is π−π P_(N,η)*Ξ_U; the constants cancel. This counts ALL labels regardless of rank of their aperture projection. The original Ξ_U smoothed values converge jointly with the field by integrable tails. Therefore the outgoing smoothed unweighted point fields, jointly at every finite probe list, have the same limiting laws.

Both outgoing processes are tight by exact common-origin first intensity one; for any weak subsequence the periodized smoothed fields converge to the line Poisson smoothed fields via the same integrable tail. These fields at countably many rational (t,η)>0 determine the local point measure: uniqueness by Poisson approximate identity, or use compact tests and η↓0, with tails justified by finite mean. Thus all outgoing subsequential laws coincide, including arbitrary finite multiplicities. This avoids inferring unweighted counts from matrix mark support (which can miss unobserved repeated labels).

## Application to actual native closed-pulse aperture (conditional on evaluated outgoing law)

For the fixed r independent Haar frame, Gaussian marking conditional on any original limit P follows by Haar Stiefel moments (or direct Gram normalization of iid Gaussian rows). The actual native short closed-pulse frame TRACE2011/2025 has all fixed balanced tensor moments superpolynomially close to Haar, uniformly in any prescribed eigenbasis and initial fixed r-frame. On each bounded observation window truncate at K labels, costing at most |window|/K by exact mean. On that truncation every finite moment of scaled rank-one matrix marks N E*ψψ*E agrees with Haar up to o(1), uniformly in the chosen labels and eigenbasis, because only finitely many labels and degrees occur. The iid complex Gaussian Wishart mark vector is moment determinate (a finite Gaussian quadratic exponential bound near zero), and higher moments ensure uniform integrability of each fixed polynomial. Standard subsequence moment determinacy and the truncation give the full joint local unmarked/marked limit for any P, multiplicities counted by summing collision labels. No claim for growing r or a deterministic chosen frame, or for boundary B depending on the random frame, is needed.

Now suppose the unweighted outgoing spectra after ONE actual native randomly prepared fixed r closed-pulse aperture, with deterministic moving B_N, converge to Sine₂. The original common-origin inputs are tight. Exact finite rank-r interlacing (factor the relative unitary into r rank-one phases) bounds the difference of counts in any fixed rational interval by at most 2r, uniformly in N. Any joint limit of input/outgoing has equal component densities by dividing growing rational intervals and the ergodic theorem. Sine₂ output then forces input component density one, allowing the preceding comparison for any candidate input P and a further subsequence where B_N converges. Thus the Haar aperture output also tends to Sine₂. The independent rank-one-chain comparison SHA96c0cd03, and the separate all-phase one-step retrospective theorem (micro source to be exact-pinned after peer), would identify P=Sine₂ without requiring a marked output. This is a true physical auxiliary aperture route to original native weak universality, not actual output Sine₂. Pair UI for the original canonical J₂ remains separate. No literal spectral result is asserted from the fixed-degree design alone.
