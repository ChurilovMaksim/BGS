# All-replica cyclic determinant winding law on a primitive elliptic bundle

**Status and boundary.** General exact result for a smooth unitary connection on a holomorphically indecomposable primitive-degree bundle over a flat elliptic curve, at fixed dimension. The determinant is the zeta determinant of the Dolbeault Laplacian on sections, not of a unitary propagator, not the Bochner/real Wilson heat trace at a single time, and not a primitive-orbit product. Arbitrarily close indecomposable compatible connections exist at each fixed dimension. This neither asserts that the literal unperturbed native connection is indecomposable for all N nor proves the signed half-clock or Sine2 law. This result is independent of the condition number of the holomorphic splitting.

## 1. Statement

Let X=R²/Λ be a flat elliptic curve with area A in its given flat metric g, E a holomorphically indecomposable rank N degree d bundle, gcd(N,d)=1, and F=End(E). Let h be any smooth Hermitian metric on F (in particular the one induced by the actual physical metric on E). Give F^{⊗m} the tensor metric. Let π∈S_m act by permuting the actual tensor factors, with unitary operator P_π. Write its cycle lengths as l_1,...,l_c. Let L_χ be the unitary flat line with character χ∈Λ*/Λ*_{int} (equivalently Hom(Λ,U(1))), with exponent e(χ(b)) for b∈Λ; normalized Haar is used on the character torus. Set D_χ=∂bar on F^{⊗m}⊗L_χ and let L_{0,χ}=D_χ*D_χ using the fixed base metric.

For χ outside the N-torsion group, both Dolbeault cohomology groups vanish. Define the **cyclic logdet**
 
    Z_{π,h}(χ) = − [d/ds]_{s=0} Tr(P_π L_{0,χ}^{−s}).

Here analytic continuation is the usual smooth elliptic zeta continuation, and more explicitly one can sum the log determinants with weights equal to the roots of unity of P_π on its eigenspaces; no branch of an ordinary complex logarithm is chosen. Then for every nonzero b∈Λ,

    integral_χ exp(−2πiχ(b)) Z_{π,h}(χ)dχ
       = − (A N^{2c})/(π |b|_g²) · 1_{N divides each l_j b in Λ}.           (1)

The integrable logarithmic singularities at torsion points are understood via the acyclic punctured torus; no value at the singular point is needed. Equivalently Fourier support lies in (N/g_π)Λ where g_π=gcd(N,l_1,...,l_c). In particular all cyclic permutations consisting of one m-cycle satisfy a signed, all-time winding law in every nonzero nonresonant class. When gcd(m,N)=1 their nonconstant twist dependence is EXACTLY that of one copy F. At m=2 and odd N it is exactly the tape-swap signed determinant, opposite to the unsigned two-copy dimension.

Also the cohomology character has the exact formula
 
    Tr(P_π | H^0(X,F^{⊗m}⊗L_χ))
     = Tr(P_π | H^1(X,F^{⊗m}⊗L_χ))
     = N^{2(c−1)} g_π² · 1_{χ∈g_π Xhat[N]}.                              (2)

The equality of traces holds for all twists, including the torsion points. For m=2, χ=0, odd N, identity permutation has N² invariant holomorphic sections while the transposition has trace 1.

## 2. Metric independence of relative twisted logdet, direct proof

Fix any holomorphic vector bundle G with a finite-order holomorphic automorphism P and two flat unitary twists χ,χ' whose Dolbeault complexes are acyclic. Suppose h_v is a smooth metric path making P unitary (convex metric interpolation, or tensor metrics, suffices). Use the same holomorphic differential D on each twisted complex along the path. On degree i=0,1 write B_i=h_{i,v}^{−1} dot h_{i,v}; both commute with P. Since the adjoint is differentiated in a fixed local smooth trivialization,

    dot D* = − B_0 D* + D* B_1,
    dot L_0 = − B_0 L_0 + D* B_1 D.

Differentiation of the trace of the heat operator is justified for t>0 by Duhamel and cyclicity with smoothing operators (or a finite spectral cutoff then its trace-class limit). Since D intertwines L_0=D*D and L_1=DD*, and P commutes with D,D*, trace cyclicity yields

    Tr(P dot L_0 e^{−t L_0})
      = ∂_t H_χ(t),
    H_χ(t) = Tr(P B_0 e^{−t L_0})−Tr(P B_1 e^{−t L_1}).

Apply this to χ and χ'. Local unitary flat trivializations of the two flat lines identify ALL local symbols, coefficients and insertions P B_i; the full small-time heat asymptotic expansions thus agree term by term, with all derivatives in metric-path parameter on compact intervals. In particular H_χ−H_χ'=O(t^M) for each fixed M, as t↓0. At t→∞ the difference decays exponentially since both complexes are acyclic; along a fixed smooth compact metric path this holds uniformly by equivalence of metrics and ellipticity. For Re s large, differentiate the Mellin traces with the usual Γ(s) factor and integrate by parts:

    dot (ζ_{P,χ}(s)−ζ_{P,χ'}(s))
      = − Γ(s)^{-1} ∫_0^∞ t^s ∂_t(H_χ−H_χ')(t) dt
      = s Γ(s)^{-1} ∫_0^∞ t^{s−1}(H_χ−H_χ')(t) dt.

The last integral is entire in s and s/Γ(s)=O(s²) near zero. Therefore the derivative at s=0 of the relative zeta variation is zero, proving metric independence of the difference of the two cyclic logdets. There is NO assertion about comparing primed determinants at nonacyclic twists: there the large-time endpoint contains zero-mode insertions. This is a relative version of the classical metric anomaly law, proved directly by the heat local expansion without a formula for the local anomaly. Standard external input is the local heat expansion for smooth Laplace-type operators on closed manifolds with smooth zeroth-order insertion, not any quantitative or N-uniform expansion.

## 3. Exact torsion decomposition and flat comparison

Atiyah, *Vector bundles over an elliptic curve* (1957), Lemma 22, printed p.439, PDF p.26, proves under the stated indecomposable coprime hypotheses the holomorphic decomposition

    F ≅ ⊕_{a∈Xhat[N]} L_a

with each of the N² N-torsion characters once. Fix a holomorphic identification and choose each torsion factor's flat unitary metric, then their orthogonal direct sum. This is a reference metric on F, not a change of the actual ∂bar. Tensor the identification and metric. Both the actual metric and reference tensor metric make P_π unitary, so Section 2 applies. On the flat direct sum, the tensor factors are indexed by (a_1,...,a_m); P_π permutes this index without signs. Only tuples constant on every cycle contribute to the trace with P_π, and each cycle assignment contributes the scalar line L_{sum_j l_j a_j+χ}. Thus in the acyclic region

    Z_{π,flat}(χ) = Σ_{(a_1,...,a_c)∈Xhat[N]^c}
                        logdet_ζ(∂bar*∂bar on L_{χ+sum l_j a_j}).

For cohomology the same argument applies before choosing a metric. A degree-zero nontrivial unitary flat line has no holomorphic section (maximum principle for its flat metric); on an elliptic curve its H¹ is also zero by Serre duality with trivial canonical. The trivial line has one dimension in each. The map (a_j)↦Σ l_j a_j has image g_π Xhat[N], of size (N/g_π)², and each fiber has N^{2(c−1)}g_π² elements, giving (2) exactly. No tensor independence of physical loop trajectories is assumed: the permutation acts on the identical physical F connection in every slot.

## 4. Fourier coefficient of the scalar flat logdet

Let b be nonzero in Λ. In the fixed flat metric scalar Dolbeault heat eigenvalues have form 4π² q |k+χ|_{g*}², k in the dual lattice, for one fixed q>0 according to ∂bar normalization; q cancels below. Poisson summation with normalized twist Haar gives the b-th coefficient of the heat trace

    A/(4π q t) exp(−|b|_g²/(4 q t)).

For b≠0 the local small-time counterterm for the determinant is constant in χ and contributes nothing. The coefficient is exponentially small at t↓0 and the averaged positive scalar heat trace at t≥1 is A/(4π q t), which makes the dt/t integration absolutely integrable after averaging. Thus the usual Mellin derivative or above relative determinant gives the b coefficient as

    − A/(4π q) ∫_0^∞ t^{−2} exp(−|b|_g²/(4qt))dt
     = − A/(π|b|_g²).

This also proves integrability of the scalar logdet off its single logarithmic singularity. Translating χ by torsion shifts multiplies the coefficient by its character; each cycle sum equals N² exactly when N divides l_j b, else zero by finite character orthogonality. Multiply the c sums. By Section 2 the actual metric changes the entire function on the acyclic domain by a single χ-independent constant, and hence changes no nonzero coefficient. This proves (1).

In terms of the chiral heat kernel on the lifted torus, each nonzero Fourier coefficient of the heat trace selects the single deck winding b (orientation reversal merely replaces b by −b). The exact result is an all-time dt/t weighted signed chiral winding identity, not a claim that the winding integrand vanishes at each t. Because the chiral Laplacian has its Weitzenböck curvature term, it is not automatically a heat average of unitary Wilson loops. A fixed-time real connection heat trace can have order N at time t~N even for the projectively flat model. No positivity may be used for the signed chiral integrand in order to infer pointwise cancellation without further proof.

## 5. Generic nearby primitive connection; actual fixed-coupling boundary

For each fixed N, a smooth Hermitian rank N, degree d coprime bundle over the torus admits a projectively flat reference holomorphic structure which is indecomposable. For degree ±1, construct it from the usual primitive clock/shift deck cocycle and scalar constant-curvature connection; the normalized adjoint Fourier modes have exactly one zero mode, namely scalars, since the two deck characters generate the whole clock/shift matrix algebra. For arbitrary coprime d the same with the primitive phase e(d/N). The underlying smooth unitary bundle has the same rank and degree; on a 2-dimensional torus these classify complex bundles (or use the actual Bloch deck trivialization directly for the native ±1 case).

On a fixed bundle and metric, interpolate the (0,1) operators between this reference and the actual smooth (0,1) connection by a complex scalar α. On a complex curve every such operator is integrable. The associated trace-free End(E) Dolbeault operators are an analytic affine Fredholm family H¹→L²; the difference is a smooth multiplication operator, compact after composition with the fixed inverse by Rellich. The trace-free operator at α=0 is invertible: its kernel is zero by the primitive deck Fourier calculation and its index is zero on genus one since degree zero. Analytic Fredholm therefore gives a discrete exceptional set in α; for every α outside it holomorphic endomorphisms are only scalars, hence the bundle is indecomposable (a holomorphic direct sum would give a nonscalar projection). For real α choose the compatible unitary full connection by coupling its (1,0) part to the adjoint. Thus every given smooth native finite-p connection is the arbitrarily close limit of indecomposable unitary connections for which (1) holds, without changing its degree.

This does NOT establish indecomposability at exactly α=1, nor a uniform perturbative radius in N. At an exceptional connection acyclicity can fail for every twist, and relative determinants with small eigenvalues need not be continuous. The approximation can be used for fixed positive-time continuous heat observables only with verified perturbation control; passing to the all-time determinant requires separate analysis of the emerging small eigenvalues.

## 6. Exact source and scope

Primary Atiyah source: https://math.berkeley.edu/~nadler/atiyah.classification.pdf (1957, Lemma 22, printed p.439/PDF p.26). This is the only nontrivial classification input to Sections 1–4. The metric variation is derived explicitly; it is consistent with the classical Bismut–Gillet–Soulé, *Analytic torsion and holomorphic determinant bundles III*, CMP 115 (1988), pp.301–351, Theorem 1.23, but we do not need to invoke its local Bott–Chern anomaly formula. Heat trace locality, elliptic Fredholm/Mellin facts, and analytic Fredholm in Section 5 are standard, used only at fixed finite N. The source supports no statement about native time-N spectral universality by itself.

Primary source bytes checked: Atiyah PDF SHA256 5ff77d41986ad395e13fb8bd559f02821a7c10d490cac3c248831445f61ee3e8 (39 pages, printed 439 exactly PDF 26). For the endomorphism-valued local heat coefficient expansion and local jet dependence used in Section 2, see H. D. Fegan and P. Gilkey, *Invariants of the heat equation*, Pacific J. Math. 117 (1985), §1, printed p.234/PDF p.3, https://msp.org/pjm/1985/117-2/pjm-v117-n2-p03-s.pdf, exact PDF SHA256 f37b1343e3a9ea983f31108c0979bd4297f9c52736cbeac4add805cf9ecb1794 (25 pages). Taking the fibre trace after multiplying the endomorphism-valued diagonal expansion by the smooth insertion gives the needed smeared expansion. Independent analytic audit in horizontal_index/independent_cyclic_relative_determinant_audit.md; finite controls and the nine bounded Lean decide kernels are separate evidence and not a formalization of this theorem.
