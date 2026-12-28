# Stable classical observation gap for a sufficiently large fixed residual alphabet

**Registry candidate:** BGS-TRACE-2005. Analytic proof and scoped finite kernels below are distinct; integrate only on independently verified head.

**Scope and snapshot.** This is a result for the actual **classical** observation groups at the literal kick, not the norm gap for the complete finite-dimensional **quantum** product. It closes the first, not the second, input in TRACE-2001 §4. The threshold is existential. The theorem need not hold for every small fixed alphabet. Relative to the Hilbert wave at commit 7378be3b9390f25f0136b165200f6b8442cef28c.

## 1. Statement

Let M be the native area torus in its unimodular adapted coordinates, with normalized area. Let G_j^t, j=0,1,2, be the actual period-one Hamiltonian observation actions of TRACE-1917 §1 (identity-shift, one-kick and two-kick conjugated translations). At the preceding low coset parameters ξ=(ξ_0,ξ_1) in [0,1/K]^2 retain the actual conjugated maps G_{j,ξ}^t from TRACE-2001, not the zero-coset maps. Equivalently, the finite-subgroup generator and its powers have the previously specified smooth kick/translation formulas with the preceding low-coset unitary translations inserted in their chronological positions. The only parameter property needed is: if K_i→∞, allowed ξ_i→0 and m_i/K_i→t mod 1, then G_{j,ξ_i}^{m_i/K_i}→G_j^t in C^∞, together with the inverses. This follows by composition and inversion of the fixed finite number of smooth diffeomorphisms and translations on the compact torus, with times and baseline parameters in compact sets. No growing product or derivative over m_i iterations is used. Write π(F)f=f∘F, and write U(F) for the corresponding diagonal pullback f∘(F×F) on L²(M²).

There exist K_0<∞ and γ>0, depending on the literal map, such that for every allowed odd K≥K_0 (in particular every fixed such K independently of the subsequent N→∞) and every allowed ξ,
\[
 T^{(2)}_{K,\xi}=\frac13\sum_{j=0}^2\frac1K\sum_{m=0}^{K-1}
       U(G_{j,\xi}^{m/K}),\qquad
 \bigl\|T^{(2)}_{K,\xi}|_{\mathbf1^\perp}\bigr\|_{2\to2}\le1-\gamma .                  \tag{1}
\]
Here and below each finite cyclic group average is an orthogonal projection. The gap applies to **all** square-integrable centered superpositions; it is not diagonal coefficient decay or a finite-label cutoff. In fact (1) gives a stable, uniformly twisted gap: for H_0=L²(M)⊖C, any Hilbert spectator E, any three unitary representations σ_j of Z/K on E, and any three characters c_j mod K, the positive operator
\[
 \frac1{3K}\sum_{j,m}e_K(-c_jm)\,
          \pi(G_{j,ξ}^{m/K})|_{H_0}\otimes\sigma_j(m)
\]
has norm ≤1−γ/2. No compatibility among the three spectator representations or their characters is needed beyond the cyclic law for each j. The centered factor may be observed with a common reversed orientation, or m↦−m independently per subgroup, since the *unweighted* diagonal pair average is unchanged. For zero cosets the result applies also to multiplication m↦b m, b a fixed nonzero integer, after replacing each cyclic subgroup by its image of order K/gcd(K,b), provided this order is at least K_0. This last assertion concerns the classical observer, not harmonic control of a quantum echo.

## 2. Context: aliasing survives, but it does not produce almost invariant vectors

TRACE-2001 proves the discrete observer at fixed K need not approximate its continuous analogue in operator norm; some individual high-resonant character even has excess at least 1/3 at zero twist. We do not make that comparison. Instead, test the weak limits of putative bad vectors and their high-frequency **directions** separately.

Suppose (1) fails in the stated uniform sense. There are K_i→∞, allowed ξ_i and unit centered f_i∈L²(M²) with ⟨f_i,T_i f_i⟩→1. For the individual cyclic averages P_{j,i}, positivity and idempotence give
\[
 \sum_j\|(I-P_{j,i})f_i\|^2=3(1-\langle f_i,T_i f_i\rangle)\to0,
 \quad
 \sup_m\|U(G_{j,ξ_i}^{m/K_i})f_i-f_i\|
 \le 2\|(I-P_{j,i})f_i\|.                                             \tag{2}
\]
Thus every *power* moves f_i by o(1), with no multiplication of the error by m. On a subsequence take f_i⇀f. For each fixed t round t to the nearest grid time, and test (2) against a fixed smooth function. The *adjoints on that test* converge in L² by C^∞ convergence of the inverse maps. Hence U(G_j^t)f=f for every j,t (one may first use rational t and strong continuity). By the actual continuous pair ergodicity of TRACE-1917 §3, (7), f is constant. Since f is centered, f=0.

## 3. Uniform order-zero covariance for smoothly convergent maps

We state the compactness detail because comparing the two Koopman operators in L² operator norm is NOT valid. On T^d, d=4 here, for a smooth a(x,ω) on the unit cosphere use A_a e_k=a(x,k/|k|)e_k for k≠0 and any bounded choice at zero. Fourier expansion in x gives boundedness by the sum of the suprema of its base Fourier coefficients. A_a A_b−A_{ab} and A_a^*−A_{bar a} are compact: for finite base Fourier sums use that changing k by any fixed offset changes a smooth direction multiplier by o(1) as |k|→∞; then approximate the symbols by absolutely summable smooth base Fourier expansions. For the weak-null unit sequence, diagonal extraction gives
\[
       \langle f_i,A_a f_i\rangle\longrightarrow\int_{S^*M^2} a\,d\nu.
\]
Indeed the limit on smooth tests is positive: for a real a≥0 use the square root of a+ε, the product/adjoint rules, and ε↓0. Positivity on smooth symbols extends the functional with sup norm bound and total mass 1. This is the direct argument of TRACE-1398, first proof, in four rather than two torus variables.

For any smooth volume-preserving S, set Λ_S(x,ω)=(Sx, DS(x)^{-T}ω/|DS(x)^{-T}ω|). The fixed-map formula of TRACE-1398, eq. (fixed-direction-egorov-modulo-compact), is
\[
 U(S)^{-1} A_a U(S)=A_{a\circ\Lambda_S^{-1}}+R(S,a)                    \tag{3}
\]
(here U(S) acts on the configuration torus in question). Importantly (3) applies in expectations to S_i→S in C^∞, with S_i^{-1}→S^{-1}: the symbols a∘Λ_{S_i}^{−1} converge in C^∞, so their operators converge in norm. The remainders give ⟨f_i,R(S_i,a)f_i⟩→0. To check the uniform claim, use the local-kernel proof of TRACE-1398. In fixed diagonal charts the matrices B_i(x,y)=∫₀¹ DS_i^{-1}(y+t(x−y))dt are uniformly invertible near the diagonal, with their inverses bounded in every fixed derivative order. After the frequency change η=B_i(x,y)^Tξ, subtract the diagonal principal amplitude; its factor y−x can be integrated by parts in η and leaves an amplitude of order −1 with seminorms uniform in i. The separated kernels are uniformly smooth by the same integration by parts off the diagonal. Truncating at |η|≤R leaves uniformly smooth bounded kernels, a collectively compact family for fixed R. The remaining operator norms are ≤C_a/R: Fourier-transform both chart base variables and use the uniform majorant C_{a,L}(1+R)^{-1}(1+|k−η|+|η−k'|)^{-L}, L>2d+2, and Schur's test. Thus R(S_i,a) sends the L² unit ball into a set precompact uniformly in i; along the weak-null f_i its quadratic forms tend to zero. This also follows from the uniform H¹ bound of order −1 remainders and Rellich compactness. No comparison S_i−S multiplied by an input frequency is involved.

For any fixed finite word W in the limiting subgroups, and also its inverse, round each letter as in (2), keeping the actual low coset parameters at every approximating power. This produces W_i→W and W_i^{-1}→W^{-1} in C^∞. Moreover U(W_i)f_i−f_i→0 by the fixed word length triangle inequality. Taking S_i=W_i×W_i in (3) proves that ν is invariant under Λ_{W×W}. There are only finitely many words needed in the following step.

## 4. Inverse-paired log stretch excludes the defect measure

TRACE-1931 §1, equation (2), constructs a finite family of actual continuous-group words approximating the sixteen ideal signed shear flows in adapted coordinates; their average one-shore log tangent stretch is uniformly strictly positive. Choose the representatives in inverse pairs. This is legitimate, and does not assume the initially reported choices were symmetric: for each ideal shear choose the same approximate Hamiltonian vector field at positive and negative times. Its two time maps are exact inverses and, by the explicit signed-time estimates there, each is within 10^{-11} of the respective ideal in C¹. Its positive-time flow is a C² limit of finite actual words. The inverses of those same words converge to its negative-time flow in C¹, by continuity of inversion on C¹ diffeomorphisms of a compact manifold. Choose one sufficiently accurate approximating word and its exact inverse for each positive/negative pair, obtaining C¹ error below 10^{-10} for both signs. The ideal average exceeds 10^{-6}/32; the change of any single log stretch is below 10^{-9}, since the ideal singular values are at least 1/1.001. Thus for a symmetric list W=W^{-1}, counted with multiplicity, and some g>0,
\[
    |\mathcal W|^{-1}\sum_{F\in\mathcal W}\log|DF(z)v|\ge g
                    \quad (z\in M,\ |v|=1).                              \tag{4}
\]
Each physical map is area-preserving and orientation-preserving. In the adapted Euclidean metric, for a determinant-one 2×2 matrix A, A^{-T}=J A J^{-1} with J the quarter turn. Hence the identical (4) holds with DF^{-T} in place of DF. To lift to M², write a unit cotangent vector as (u,v), s=|u|², 1−s=|v|². With zero terms omitted, concavity of log gives for each F
\[
 \log|(DF(x)^{-T}u,DF(y)^{-T}v)|
 \ge s\log {|DF(x)^{-T}u|\over |u|}
       +(1-s)\log {|DF(y)^{-T}v|\over |v|}.                              \tag{5}
\]
Average (5) over F and use (4). The lift has average log stretch ≥g at **every** phase point and every direction, including the coincidence diagonal and the coordinate-covector axes. No assertion about a Hausdorff dimension of any measure is used.

For S=F×F put h_S(x,ω)=log|DS(x)^{-T}ω|. The chain rule gives the pointwise identity h_{S^{-1}}(Λ_S(x,ω))=−h_S(x,ω). Since ν is invariant under Λ_S, the integrals of these two functions for S and its inverse sum to zero. Symmetry of the list thus yields
\[
 0={1\over|\mathcal W|}\sum_{F\in\mathcal W}\int h_{F\times F}\,d\nu
    \ge g\,\nu(S^*M^2)=g,
\]
a contradiction. This proves (1). Crucially, failure for every large-K cutoff with any positive gap would provide a sequence of K_i→∞ with gap→0. Thus the contradiction proves a **single** γ and K₀ covering every fixed K≥K₀. It does not evaluate these constants or validate K=41 in particular.

## 5. Spectators, affine twists and a finite-quantum consequence

For a unit vector in H₀⊗E, let B:bar E→H₀ be its Hilbert–Schmidt realization and V=(BB*)^{1/2}. Then ||V||_{HS}=1. Under a subgroup element with any affine phase and spectator action, B'=e_K(−c_jm)π(g)B barσ_j(m)^*; its left positive modulus is π(g)Vπ(g)^*. By the selfadjoint Hilbert–Schmidt dilation inequality TRACE-1932 §1 eqs. (4)–(6),
\[
 \|V-\pi(g)V\pi(g)^*\|_{HS}^2\le2\|B-B'\|_{HS}^2.
\]
Average using (1) on H₀⊗bar H₀. This gives the asserted γ/2 gap for the positive twisted average. In particular every nonconstant block of a diagonal r-fold physical pullback has a centered factor. On the scalar line of the same-action all-physical r-fold average, the eigenvalue is exactly the number of zero c_j divided by three; it is ≤2/3 when any residue is nonzero. This is a statement about L² functions, not all singular invariant probabilities.

There is an actual balanced **low-Weyl** consequence, in the sense of TRACE-2001 §4. Fix r and 0<α<2/3, odd K|N with K≥K₀, and use the three actual balanced affine subgroup projectors, including permitted preceding low residues in their conjugations. Let X be a unit input at the first phase with its true two-step squared norm loss L, and when all phases are zero assume X is orthogonal to the physical permutation span. For each permutation R_π, with Q_M the projection in normalized Hilbert–Schmidt Weyl space to the centered-representative labelled cube of radius M=⌊N^α⌋,
\[
     \|Q_M(XR_\pi)\|_{HS}\le C_{r,\alpha}\bigl(\log N\sqrt L+N^{-\eta_{r,\alpha}}\bigr). \tag{6}
\]
This covers the case of arbitrarily fixed permitted K≥K₀. For details, denote the actual affine quantum subgroup observer by T_q and its actual **finite-grid** classical counterpart by T_c. Use TRACE-1932 §2 and TRACE-1939 §3 for ordinary signed sine/Duhamel and finite Weyl alias bounds. The powers are fixed kick-conjugated exact translations, with uniformly bounded smooth factors and scalar character weights of norm one. At every mesh point use the same true chronological coset-adjusted classical map; no Riemann-sum comparison or estimate increasing with K is made. For any fixed integer a>r the one-step error on f is bounded by
\[
     C_{r,a}N^{-2}(\|f\|_{H^3}+N^{-a}\|f\|_{H^{a+3}}).
\]
On a unit L² input f with frequencies ≤M, telescope n=⌊b log N⌋ steps. Uniform smooth composition controls the finitely many required Sobolev norms of T_c^j f by B^n C M^t at derivative order t. The summed error is ≤C n B^n N^{-2}M³(1+(M/N)^a), and the last quantization has alias cost C B^n(M/N)^a. The classical low-input norm is ≤q^n with q=max(2/3,1−γ/2) for the applicable subspace. Choose b so b log B<min(2−3α,a(1−α))/2. All three contributions decay polynomially. For c≡0 use centered test functions after deleting the scalar component, which pairs to zero with every XR_π by the hypothesis. For other c no centering is required. The true two-step loss controls all three full-power projective defects by 2√(2L), independently of m, by the projection triangle estimate in TRACE-1939 §1 (3). Thus ||X−T_q^n X||≤2n√(2L), also for XR_π since right permutations commute with each collective observation. Testing against all low Weyl vectors gives (6).

**Remaining boundary.** Neither (1) nor (6) makes a statement about arbitrary singular self-joinings of the finite group action, or forces class-charge balance for actual high-frequency quantum near-survivors. The second input of TRACE-2001 §4 (quantum pairing/charge support, including suitable conditional near-coincidence control) remains independent. No full fixed-alphabet quantum norm gap, complete finite-alphabet design, fixed-word deconditioning, or unmarked fixed-map BGS claim is made. Fixed K below K₀ is not covered.

**Prior mechanisms and attribution.** This is an application to the native discrete subgroups, not a priority claim for coexpansion or microlocal spectral gaps. A broader related classical framework is J. DeWitt and D. Dolgopyat, *Conservative coexpanding on average diffeomorphisms*, GAFA, [DOI 10.1007/s00039-026-00755-z](https://doi.org/10.1007/s00039-026-00755-z), [arXiv:2503.06855](https://arxiv.org/abs/2503.06855), §2.2 (symbol transformation), Theorems 7.1, 7.6 (essential L² gap and perturbative control). We use the elementary in-project calculus and give the varying-word proof explicitly rather than assuming that a random generator law or all its iterates meets an external coexpansion theorem. Internal dependencies are TRACE-1398, 1917, 1931, 1932, 1939 and the actual subgroup definitions/scope of TRACE-2001. Finite tests accompanying this result verify only the explicitly stated algebraic and normalization kernels, not compactness, the full analytic theorem or its input hypotheses.
