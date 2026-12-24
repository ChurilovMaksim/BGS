# Native dual-Bloch unitary holonomies and exact cross-spectral densities: joint multiplicity N²

**Registry:** BGS-TRACE-1253.


**Theorem.** Using the exact pressure-zero and corrected joint Haar identities, fix a sufficiently large odd N and the literal native U. For the full quantum-corrected homoclinic representation \(\mathcal U_n\) on \(L^2(\nu_h)\), n∈Z², defined in native_full_quantum_corrected_joint_homoclinic_exact_haar_phase, its joint spectral multiplicity is a constant equal to N², with the upper bound proved first and the matching lower bound in §6. More precisely the cross spectral measures of the dense family \(v_l(z)=e(l\cdot z)\), l∈Z², have exact Haar densities
\[
     d\mu_{lk}(\xi)=\frac1N\operatorname{Tr}(W_l(\xi)W_k(\xi)^*)\,d\xi .       \tag{1}
\]
Here \(W_l(\xi)\) is an actual continuous unitary stable/unstable holonomy loop of the native N-dimensional dual Bloch bundle at twist ξ. The Fourier/trace convention used below is fixed consistently; simultaneous reflection of ξ or swapping cross-index inner product convention gives the equivalent formula. Thus the multiplicity is exactly the rank of the span of the \(W_l(\xi)\) in End of that fibre, not yet proved to equal N². The proof includes a uniform-in-N exponentially small **finite trace shift identity** for every dual homoclinic l below. This connects the infinite action representation to matrix-valued native return readout. It does not currently bound the single zero-twist return at its Heisenberg clock or the full winding grid. The matrix-inserted transfer convergence is fixed-N with a common exponential rate available but potentially N-dependent prefactor.

## 1. Exact fractional Weyl trivialization and uniform native bundle regularity

Use the plane exact odd comb convention in odd_trace_and_algebraic_rigidity §§2–5 and full-Bloch trace pairing in physical_dense_winding_mass_and_sign_20261202, final section. Write \(L=S^{-1}\), \(B=L^{-T}=S^T\) for the dual twist automorphism, and \(\xi=(\alpha,\delta)\) for the twist character \(R_n\mapsto e(\alpha n_q+\delta n_p)\). The plane Weyl \(\mathcal T_{(u,v)}\) has product scalar \(\exp(i(vu'-uv')/(2h))\), \(h=(2\pi N)^{-1}\). For a real twist displacement b=(b_1,b_2), put \(T_b=\mathcal T_{(b_2,-b_1)/N}\). Its exact commutation \(R_nT_b=e(b\cdot n)T_bR_n\) means it is a unitary between the twisted comb fibres E_ξ and E_(ξ+b). This follows also directly by conjugating \(P_\xi\) in the exact comb pairing; there is no varying arbitrary fibre norm. A local chart on the bundle is \(T_\xi:E_0\to E_\xi\) using a real lift of ξ. If two lifts differ by an integer k, the transition is a fixed finite zero-fibre Weyl \(T_k\) times a scalar with derivatives O(1/N) on bounded chart lifts. This is an explicit smooth trivialization, not merely a choice of Schwartz basis.

The actual one-step plane operator is \(V=K\mu_L,\ K=\exp(iN\tau A_h)\). Exact metaplectic covariance gives \(\mu_L T_b=T_{Bb}\mu_L\). Thus, on unwrapped lifts, for each base ξ,
\[
      T_{-Bb}V_{\xi+b}T_b
          =\big(T_{-Bb}K T_{Bb}\big)_{\xi'}\,\mu_{L,\xi},
       \qquad \xi'=B\xi.                                    \tag{2}
\]
Subscripts simply indicate the departing/arriving fibre. The translated kick changes its finite Fourier Hamiltonian coefficients by unit characters whose phases are linear in b divided by N. Each coefficient derivative in b is O(1/N) uniformly over all real b and odd N. The exact Duhamel identity for its exponential then gives
\[
 \|T_{-Bb}V_{\xi+b}T_b-T_{-Bc}V_{\xi+c}T_c\|\le C\tau\,|B(b-c)| .   \tag{3}
\]
No dependence on the sizes of the real lifts b,c is needed. The finitely many Fourier modes of the actual Hamiltonian are the only input. Formula (2) also proves in local bounded real-lift charts the one-step bundle matrix has Lipschitz constant O(τ+1/N), uniformly in N; integer lift transitions contribute only the stated scalar derivative and constant Weyl. We do not infer dimension-uniform long return products from this local fact.

## 2. Stable/unstable loops and actual finite twisted trace comparison

For each l∈Z², put \(u_m=-(B^m-I)^{-1}l\), \(u_s=P_s^B l\), \(u_u=u_s-l=-P_u^B l\), and b=u_s mod Z² =u_u mod Z². Then \(u_m-u_s=O(|l|\lambda^{-m})\) on real lifts. In (2)–(3), the iterated base product along r positive steps satisfies the exact telescoping identity
\[
 P_r(b')=T_{-B^r b'}V^{(r)}_{\xi+b'}T_{b'},
\]
where its factors in the unshifted fibre sequence are the right side of (2) with displacement \(B^j b'\) at each time. Consequently the finite stable comparison \(S^{(r)}(b')=(V^{(r)}_{\xi+b'})^* T_{B^r b'} V^{(r)}_\xi\) equals \(T_{b'}P_r(b')^* V^{(r)}_\xi\). When b'=u_s the increment from r to r+1 after fixed target gauge is O(τ |B^{r+1}u_s|), by (3); the series is summable. This defines the unitary stable holonomy \(S_l(\xi):E_\xi\to E_{\xi+b}\), with tail ≤Cτ |l| λ^-r. The backwards version with displacement u_u and V^-1 is exact too: inverse covariance from (2) gives the analogous per-step bound Cτ |B^{-j}u_u|. Thus its holonomy \(U_l(\xi):E_\xi\to E_{\xi+b}\) has tail ≤Cτ |l| λ^-r'. Both are continuous unitary bundle maps by uniform tails for fixed l, and smooth finite products; using local trivializations in §1, finite products through J dates have derivatives ≤C_l λ^(C J) uniformly N, so splitting at J comparable to log(1/t) gives a fixed weaker Hölder exponent, with coefficients polynomial in (1+|l|) if required. The loop is \(W_l=S_l^*U_l\) on E_\xi, and W_0=I.

Take a periodic twist B^m ξ=ξ mod1 and r=floor(m/2), r'=m-r. The stable finite shifted comparison uses real u_m, whereas the backward comparison uses real u_m-l near u_u. Crucially
\[
                 B^{-r'}(u_m-l)=B^r u_m                      \tag{4}
\]
as real vectors, since (B^m-I)u_m=-l. Thus they use the very same physical middle Weyl; there is no arbitrary chart scalar at the internal seam. Write \(P=V^{(r)}_\xi,\ Q=V^{(r')}_{B^r\xi}\) and primed P',Q' for the shifted orbit; their periods are QP and Q'P'. With \(I=T_{B^r u_m}\) at the middle date, the shifted finite stable map is \(S_m=P'^* I P\), while the finite backward holonomy is \(U_m=Q' I Q^*\). Both map E_\xi to E_(ξ+u_m). The exact identity \(Q'P' S_m=U_m QP\) gives
\[
             \operatorname{Tr} V^{(m)}_{\xi+u_m}
                     =\operatorname{Tr}( S_m^*U_m V^{(m)}_\xi).      \tag{5}
\]
There is never a replacement of the long return \(V^{(m)}_\xi\) by a semiclassical propagation.

To compare finite maps with the homoclinic holonomies, factor the target Weyl by (2). Compare r products for u_m and u_s by exact unitary telescoping and (3), obtaining error ≤Cτ∑_(j≤r)|B^j(u_m-u_s)|≤Cτ |l|λ^{-(m-r)}. The stable tail adds Cτ|l|λ^-r. The backward comparison for u_m-l and u_u similarly gives Cτ|l|(λ^-r+λ^-r'). These estimates compare \(T_{-u_m}S_m\) with \(T_{-u_s}S_l\) on E_\xi, and \(T_{-(u_m-l)}U_m\) with \(T_{-u_u}U_l\). Upon restoring the target fibre, the stable and unstable identifications \(T_{u_m}T_{-u_s}\) and \(T_{u_m-l}T_{-u_u}\) have identical net real shift \(u_m-u_s\); their scalar ratio from the exact Weyl product is O(|l|²λ^-m/N) from unity. Hence (5) yields the actual uniform trace readout
\[
 |\operatorname{Tr} V^{(m)}_{\xi+u_m}
      -\operatorname{Tr}(W_l(\xi)V^{(m)}_\xi)|
 \le C N \big(\tau |l|+|l|^2/N\big)\lambda^{-m/2}.          \tag{6}
\]
A harmless constant covers odd m and small clocks; this is polynomial in growing |l|, and uniform N and periodic ξ. No relative trace error or probability law is assumed. Fixed l stable and unstable maps genuinely preserve the continuous fibre metric.

## 3. Cross joint spectral measures and finite trace weights

Use the Fourier convention on primal root labels \(z∈G_m=\operatorname{Fix}S^m\): \(n_z=(S^m-I)z\) modulo its integer winding lattice and \(\widehat\beta(\xi)=\sum\beta(z)e(-\xi\cdot n_z)\) on the dual periodic twist grid. The all-Bloch exact trace pairing identifies this with actual \(\operatorname{Tr} V^{(m)}_\xi\), with the same common scalar independent of ξ: in the inverse physical convention the winding is n'_z=(L^m-I)z=-L^m n_z, so its positively weighted character at an invariant twist equals \(e(-\xi\cdot n_z)\). The normalized cross measures below are unchanged by that common scalar. This is the precise all-twist source of the dual, not arbitrary standard Euclidean frequency assignment.

For \(l,k∈\mathbb Z²\) define \(\beta_l(z)=e(l\cdot z)\beta(z)\), so \(\widehat\beta_l(\xi)=\widehat\beta(\xi-(B^m-I)^{-1}l)\), exactly the shift u_m in §2. Define a complex finite measure on the dual grid by the point weights
\[
       \rho_{lk,m}(\xi)=\widehat\beta_l(\xi)
                       \overline{\widehat\beta_k(\xi)}/(D_m H_{2,N,m}).
\]
Its total variation ≤1 by Cauchy–Schwarz and character Parseval (each \(\beta_l\) has the same squared norm H2). Finite character orthogonality gives its nth Fourier coefficient equal to
\[
        H_{2,N,m}^{-1}
        \sum_z \beta(z+a_m(n))\overline{\beta(z)}
                    e((l-k)\cdot z+l\cdot a_m(n)).
\]
By the exact corrected full-phase Fourier bridge, its limit for each fixed n is
\(\int F_n(z)e((l-k)\cdot z+l\cdot a(n))d\nu_h
  =\langle\mathcal U_n v_l,v_k\rangle\), where F_n is the coefficient in (4) of that note. Indeed the bridge proof simply multiplies the marked observable by the fixed character e((l-k)·z) and the constant scalar \(e(l\cdot a_m(n))\to e(l\cdot a(n))\). Its Hölder norms and finite comparison are still controlled, and the same estimate allows polynomial loss in (1+|l|+|k|) for growing lists. Thus by the uniform total variation bound and trigonometric polynomial density, \(\rho_{lk,m}\) converge weakly to the cross spectral measure of \(v_l,v_k\).

At fixed N,l,k and m→∞, insert (6) and the corresponding k comparison into the finite weights. The trace caps are N and holonomy matrices unitary, so total variation error is O_N((1+|l|+|k|)^2 λ^-m/2), with the actual \(H_{2,N,m}\to1\) from exact pressure zero. The remaining cross measure is given by the normalized grid values
\[
  D_m^{-1}
   \operatorname{Tr}(W_l(\xi)V^{(m)}_\xi)
     \overline{\operatorname{Tr}(W_k(\xi)V^{(m)}_\xi)}.
                                                               \tag{7}
\]
This is exactly a matrix-marked trace of the adjoint cocycle \(Q^{(m)}_\xi=\operatorname{Ad}V^{(m)}_\xi\): define \(D_{lk}(\xi):X\mapsto W_l(\xi) X W_k(\xi)^*\) on End E_\xi, and \(\operatorname{Tr}_{End}(D_{lk} Q^{(m)}_\xi)\) equals the product in (7). All depend continuously (indeed Hölder) on the base ξ. The use of a cross trace does not give a probability unless l=k; total-variation and trace estimates above are the proper signed ones.

## 4. Marked adjoint periodic trace theorem at each fixed N

We give the precise extension of the already verified scalar pressure transfer. For any fixed continuous (or Hölder) endomorphism observable D of the adjoint bundle, the following limit holds:
\[
 \lim_{m\to\infty} D_m^{-1}\sum_{B^m\xi=\xi}
                 \operatorname{Tr}(D(\xi)Q^{(m)}_\xi)
       =\int\operatorname{Tr}(D(\xi)P_{\rm id,\xi})\,d\xi,       \tag{8}
\]
where \(P_{\rm id}\) is projection onto \(I/\sqrt N\). This assertion is for fixed N, not uniform norm convergence of the transfer with increasing N.

Take the previously fixed mixing Markov coding of B and local unitary charts, then the two-sided future holonomy gauge C(x) from pressure proof §3. The actual adjoint one-step matrices are A(x), future ones \(A^+(x)=C(\sigma x)A(x)C(x)^*\), and all these preserve the normalized identity vector e. The marked periodic trace becomes \(\operatorname{Tr}(D^+(x) A^{+(m)}(x))\), with \(D^+(x)=C(x)D(\pi x)C(x)^*\), using cyclicity at the periodic point. Approximate continuous D⁺ uniformly by a fixed centered-cylinder \(D_u^+\) depending on coordinates [-u,u]. In normalized periodic sums the operator sup error costs at most \(C N^2\|D^+-D_u^+\|_\infty\) because the matrices are unitary and symbol counts O(λ^m). First fix u, then take m→∞; afterwards u→∞.

The centered-cylinder insertion may be converted exactly to future-dependent using stationarity of the periodic word sum. Put x=σ^u y; at periodic y one has \(A^{+(m)}(σ^u y)=A^{+(u)}(y) A^{+(m)}(y) A^{+(u)}(y)^*\). Thus each marked trace equals the trace with future insertion
\[
          E_u(y)=A^{+(u)}(y)^* D_u^+(σ^u y) A^{+(u)}(y)
\]
multiplying \(A^{+(m)}(y)\). It is Hölder as it depends on the finite future coordinates of the cylinder and fixed positive powers of the Hölder future cocycle. Its inner product \(\operatorname{Tr}(E_u P_{\rm id})=\operatorname{Tr}(D_u^+(σ^u y)P_{\rm id})\) since each conjugator fixes e.

For completeness the finite block marked trace convergence follows from the same approximants as the pressure proof, but requires an operator remainder rather than just eigenvalue trace bounds. Write L for the future transfer and L_v for the length-v cocycle approximant preserving the finite word space \(\mathcal E_v\) of functions depending on first v−1 symbols. Approximate the fixed Hölder E_u by one representative per (v−1)-cylinder, E_{u,v}; its sup error is exponentially small in v, and its Hölder norm is uniformly bounded for fixed u,N. Multiplication \(M_{E_{u,v}}\) preserves \(\mathcal E_v\). The trace of \(M_{E_{u,v}}L_v^m\) on that finite space is exactly the weighted symbolic sum with insertion at the rooted periodic word. This follows from the same overlapping word block path trace, with the marked matrix multiplication at the root; weights telescope to λ^-m, including repeated words.

By the independently proved simple peripheral scalar projection of L, its other spectrum lies in a circle r<1 (the uniform spectral-radius refinement even allows r fixed in N, but no uniform resolvent is needed here). Norm convergence L_v→L and Riesz contours imply rank-one projection Π_v near1 and uniformly bounded resolvents on the circle |z|=r at this fixed N. Every L_v fixes the same constant e, so its rank-one peripheral eigenvalue is exactly1. Holomorphic functional calculus yields \(\|L_v^m(I-\Pi_v)\|\le C_N r^m\) on the fixed Hölder Banach space. Its restriction to \(\mathcal E_v\) is legitimate: the peripheral projection maps into the constant vector, and the finite word space is invariant; alternatively all spectral spaces above the quotient radius θ lie inside that space. The operator norm of the E_{u,v} multiplication is bounded for fixed u by its uniform Hölder bounds. Therefore the absolute trace of the marked remainder on the finite word space is ≤ \(C_{N,u} k_0^v r^m\) by dimension times norm, k_0 the fixed number of symbols. Taking v=floor(η m) with k_0^η r<1 makes this vanish; replacing A_v and E_{u,v} by their exact future values costs O_{N,u}(m e^-bv) in the normalized periodic trace by unitary product telescoping and uniform sup approximation.

The main finite rank trace \(\operatorname{Tr}(M_{E_{u,v}}\Pi_v)\) converges to \(\operatorname{Tr}(M_{E_u}\Pi_1)\) by norm approximation and finite rank (use a fixed weaker Hölder exponent for multiplication convergence). The true rank-one projection is \(\Pi_1 F=e\int\langle F,e\rangle d\mu_{\rm Parry}\), because L fixes e and each A^+ fixes e, so the scalar integral functional is invariant by the normalized scalar-transfer law; it takes value one on e. Hence the trace is \(\int\operatorname{Tr}(E_u P_{\rm id})d\mu_{\rm Parry}\). Undo the shift and approximate cylinder, then undo the holonomy gauge (which fixes e), to get the claimed symbolic limit. Markov-boundary periodic counting from pressure proof §5 removes the boundary with error ≤C_N supD e^-cm, since unitary adjoint matrices have norm1 and dimension N². The Parry measure projects to Haar for B, by entropy maximality. \(D_m/\lambda^m\to1\). This proves (8). For continuous ψ in testing cross measures one can approximate by smooth functions; all finite trace bounds fixed N suffice. No spectral-radius-only estimate has been mistaken for uniform power mixing.

## 5. Exact density and multiplicity consequence

Apply (8) to \(D(\xi)=f(\xi) D_{lk}(\xi)\) for arbitrary continuous scalar f on dual torus. With \(P_{\rm id}\) as above,
\[
 \operatorname{Tr}(D_{lk}P_{\rm id})
      =\langle D_{lk}(I/\sqrt N), I/\sqrt N\rangle
      =N^{-1}\operatorname{Tr}(W_l W_k^*).
\]
Equations (7)–(8) and weak convergence in §3 prove (1).

Independently of this density formula, the previously verified \(\xi_1=\) Haar and \(\mathcal U_n M_l=e(l\cdot a(n))M_l\mathcal U_n\) imply every modulated vector v_l has Haar spectral law, hence the entire joint maximal spectral type is Haar since these vectors span densely. The cross density formula identifies the multiplicity precisely: use the usual spectral theorem for commuting unitaries and a countable dense family; the fibre Hilbert space is spanned by the measurable sections of v_l for a.e. dual ξ, and their Gram matrix is exactly (1). Equivalently construct the measurable closed subspaces of End E_\xi spanned by \(W_l(\xi)\), with normalized HS inner product; the map on finite expressions \( \sum f_l(\mathcal U)v_l\mapsto \sum f_l(\xi) W_l(\xi)\) is isometric by (1), and its range is dense in the measurable direct integral of that span (trigonometric polynomials and measurable section approximation suffice). Therefore joint multiplicity at ξ equals the dimension of that span and is at most N². It is at least one, since W_0=I.

This multiplicity is a.e. constant: multiplication by \(e(l\cdot z)\) conjugates the joint spectral projections by the torus shifts \(\xi\mapsto \xi+v_l^{dual}\), \(v_l^{dual}=(l\cdot a(e_1),l\cdot a(e_2))\) mod1. These shifts generate a dense subgroup because their joint annihilator is n with \(a(n)\in\mathbb Z²\), hence only n=0 by the full homoclinic lattice injection. Thus the integer multiplicity function is invariant a.e. under this dense translation group. Continuity of translations in Haar L² for each level-set indicator makes it invariant under all translations, so it is constant a.e. No proof here that its constant value is N² (bare model has that value, but phase perturbation and continuity alone do not prove it for every literal N). The pointwise rank can also be seen to be constant using holonomy concatenation along the dense homoclinic group, but that is not necessary.

Consequently the exact corrected homoclinic representation has a finite Lebesgue multiplicity at most N² tied to literal finite-dimensional unitary holonomy loops, not merely Lebesgue spectral type of one special vector. Equations (6),(8) are genuine links to finite Bloch trace shifts and matrix insertions; the latter still has potentially large fixed-N resolvent constants. Even an exact Haar centre spectral law and this finite multiplicity do not control the distinguished periodic zero-twist trace or the exponentially finer entire winding grid at m∼N. The full canonical BGS limit remains open.


## 6. Exact full matrix span and exact spectral multiplicity N² (uses peripheral simplicity)

This strengthens the upper bound to equality at every sufficiently large fixed odd N. It does not prove a dimension-uniform condition number for the holonomy frame or a bound on the literal zero-twist canonical trace. The key algebra closure observation is from Pell, completed here using the separately audited sole simple scalar peripheral transfer eigenvalue.

**Exact holonomy composition and covariance.** The stable/unstable holonomies of §2 obey, writing b_l=P_s^B l mod1,
    S_(l+k)(ξ)=S_k(ξ+b_l)S_l(ξ),    U_(l+k)(ξ)=U_k(ξ+b_l)U_l(ξ).
Indeed composition in the defining finite-product limits cancels the intermediate return products; the inserted real fractional Weyls multiply exactly with NO scalar, since their real lifts at each date are on the same one-dimensional stable (respectively unstable) eigenspace, whose symplectic pairing is zero. These same exact identities hold for the limiting maps. Shifting the defining products by one date gives
    V_(ξ+b_l) S_l(ξ)=S_(B l)(Bξ) V_ξ,
and the same for U_l, hence
    W_(B l)(Bξ)=V_ξ W_l(ξ) V_ξ*.
In particular
    W_(l+k)(ξ)=S_l(ξ)* W_k(ξ+b_l) U_l(ξ).                 (A1)
All maps are actual unitary fibre maps; no arbitrary scalar gauge appears in these equations. Local chart choices would conjugate them consistently.

**The span at the fixed twist 0 is an algebra.** Let \(\mathcal A_0=\operatorname{span}_{\mathbb C}\{W_l(0):l∈Z²\}\), a finite-dimensional closed subspace containing I. For fixed l take l_j=B^j l, j→∞. Its real stable lift b_(l_j)=B^j P_s^B l tends exponentially to zero. By §2's stable holonomy tail estimate, \(S_{l_j}(0)\) tends to the identity in the local fractional chart; in fact its distance from \(T_{b_{l_j}}\) is ≤Cτ|b_(l_j)|. Covariance at the fixed twist gives exactly \(W_{l_j}(0)=V_0^j W_l(0)V_0^{-j}\). Because \(V_0\) is a finite-dimensional unitary, there is an unbounded subsequence of positive j with \(V_0^j→I\) by compact recurrence of its finitely many eigenphases. Along this subsequence \(W_{l_j}(0)→W_l(0)\).

For any X∈\(\mathcal A_0\) choose one finite linear combination \(X(ξ)=\sum_k c_k W_k(ξ)\) with X(0)=X. Formula (A1) shows
    S_(l_j)(0)* X(b_(l_j)) U_(l_j)(0) ∈ \mathcal A_0.
Since \(U_{l_j}=S_{l_j}W_{l_j}\), the expression tends in the fixed fibre E_0 to \(X W_l(0)\) along the recurrence subsequence (use continuity of each finite \(W_k\) in its local chart). Closedness proves that \(\mathcal A_0\) is stable under right multiplication by every generator. It is therefore a unital algebra. Each generator is unitary; its inverse belongs to its polynomial algebra by Cayley–Hamilton (nonzero determinant), hence every adjoint generator, and by linearity every adjoint element, belongs to \(\mathcal A_0\). This establishes that it is a unital *-subalgebra, not only that its generators generate some larger algebra.

**If this algebra were proper, it creates a forbidden peripheral transfer eigenfunction.** Suppose \(\mathcal A_0\ne M_N(\mathbb C)\). The finite-dimensional *-algebra commutant theorem (or Burnside plus complete reducibility) implies its commutant contains a nonzero traceless operator. Covariance at 0 and invertibility of B on the integer lattice show \(\operatorname{Ad}V_0\) maps \(\mathcal A_0\) onto itself, hence its commutant onto itself. The latter's traceless subspace is nonzero and invariant under the unitary HS adjoint action. Choose a nonzero traceless \(X_0\) in it with \(V_0 X_0 V_0^*=\zeta X_0,\ |\zeta|=1\).

For every point of the dense dual homoclinic group define a section by the two equal formulas
\[
       X(b_l)=S_l(0) X_0 S_l(0)^*
              =U_l(0) X_0 U_l(0)^*.                        \tag{A2}
\]
Equality follows because \(X_0\) commutes with \(W_l=S_l^*U_l\). The index l is unique by injection of the homoclinic lattice. Exact composition shows this section is transported by BOTH stable and unstable global holonomies between any two such points. This means transport along the corresponding real stable or unstable displacement representatives. Its trace is zero and its HS norm is fixed nonzero at every point.

To extend it continuously, take nearby b_l,b_k and the intermediate local linear product point y lying on the small stable plaque of b_l and the small unstable plaque of b_k. Since each endpoint is homoclinic to 0, the point y is asymptotic to 0 in both future and past, hence is itself in the complete homoclinic lattice (for a hyperbolic toral automorphism the global stable and unstable manifolds of 0 are images of the respective real irrational eigenlines; their intersection consists exactly of P_s^B n mod1, n∈Z²). Both short legs have real lift lengths O(dist(b_l,b_k)) by transversality. The corresponding global homoclinic stable/unstable representative is exactly this local real vector, since an irrational eigenline has no nonzero integer vector. The holonomies along these legs differ from the associated fractional Weyl transports by O(τ times leg length) by the same direct geometric series of (3) for the entire small stable/unstable lift. In local fractional charts the Weyl transports identify the nearby fibre matrices up to scalar; scalar conjugation has no effect on X. Equivalently, the product of the two short fractional shifts differs from the shift of the endpoint difference only by a unit scalar from the physical Weyl law. Equation (A2) along the two legs therefore gives a uniform local Lipschitz bound \(C\tau\|X_0\|_2 \operatorname{dist}(b_l,b_k)\) in these fixed local fibre charts (enlarge C harmlessly for chart sizes). This holds despite each long global holonomy separately possibly winding many times. The dense section extends to a global Lipschitz adjoint-bundle section X with nonzero constant norm and trace zero. It remains stable/unstable transported in the local plaques by approximating any nearby fibre pair with homoclinic product points, using continuous local holonomies. Covariance and the eigen-equation at 0 also give by continuity
\[
                     V_\xi X(\xi)V_\xi^*=\zeta X(B\xi).     \tag{A3}
\]

Pull X into the two-sided Markov coding and use the exact stable gauge C(x) of the pressure proof. The stable holonomy \(H(x,y)\) there is the adjoint of the physical stable bundle transport: if x,y share their future, shift far enough that their chosen cylinder charts coincide, insert the small fractional Weyl identifying the two close physical fibres, and take the unitary product limit; in the same chart this identification tends to identity (scalar phases cancel under adjoint), giving exactly H. The physical stable transport of X thus implies \(C(x)X(\pi x)C(x)^*=X(\pi\bar x)\) in the chosen matrices, depending only on the future of x. It is Hölder on the common weaker coding exponent used by L, since X is Lipschitz, the coding Hölder and the stable gauge has that positive Hölder exponent. Denote this future section \(Y(x)\). Equation (A3) becomes \(A^+(x)Y(x)=\zeta Y(\sigma x)\). The normalized future transfer therefore satisfies \(\mathcal L Y=\zeta Y\) by the weights summing to one. Y is traceless everywhere and nonzero, contradicting the established sole peripheral eigenvalue 1 with one-dimensional invariant scalar space. This contradiction proves \(\mathcal A_0'= \mathbb C I\) and thus \(\mathcal A_0=M_N(\mathbb C)\).

A finite selection of N² loop matrices independent at 0 remains independent on an open neighborhood by continuity. By §5 the joint multiplicity is constant a.e. and equals the rank of that span, so the existence of the open neighborhood of full rank proves **exact multiplicity N²**. In fact (A1) shows rank invariant under each dense homoclinic translation, and full rank is an open condition, so the rank is full at every dual point too. We can thus say the actual holonomy loops span the entire matrix fibre at every ξ. This is an exact finite-dimensional realization of the full corrected homoclinic Haar law with N²-fold Lebesgue spectrum. The argument proves no uniform lower frame bound or uniform finite choice of basis loops as N→∞, and in particular it does not evaluate the exceptional periodic zero-twist trace.
