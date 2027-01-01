# Ray-Markov Lie completion: dimension-free control from rank-one additive access

**Scope.** This is a general finite theorem, not a proof of native rank-one accessibility. An actual (possibly high-rank) common-horizontal frame tested by genuine one-body winding operators has a quantitative obstruction if a family of normalized rank-one additive markers is available with small averaged squared Ward. We assume only the one-copy orbit uncertainty gap, not Haar or two-copy design. The intermediate Markov chain consists of auxiliary operator labels, never independently sampled physical shores.

## 1. Setup

Let H=C^N and let J be a finite fixed-degree balanced unitary representation derivative (e.g. H⊗H⊗H*⊗H*, with arbitrary passive logical register). Extend J complex-linearly from Hermitian matrices: on conjugate slots it acts by minus transpose, so J([X,Y])=[J(X),J(Y)], J(X*)=J(X)*, ||J(X)||op≤s||X||op for s slots, and J(I)=0 in the balanced representation. Let Ψ be any unit vector. For a ray v with unit representative let P_v=vv*. Let μ be a probability on rays with exact first-design, E P_v=I/N, and ray uncertainty

    E_v (||X v||²−|v*Xv|²) ≥ κ tr_N X*X

for every traceless complex X, κ>0. Define e=E_v||J(√N P_v)Ψ||². Assume e is power-small in N; no uniform individual Ward statement is needed. A projector on a conjugate slot uses the conjugate representation, not a separately rotated draw. The same proof works with ε-first-design and uncertainty as in §5.

## 2. First transition: the two N factors cancel exactly

The ray overlap a(v,w)=Tr(P_v P_w)=|v*w|² is invariant under gauge. For independent μ samples v,w, put A=J(P_v), B=J(P_w). These have op norms ≤s, and by vector Cauchy on the s commuting physical slots,

    E A² ≤ (s²/N) I,      E ||AΨ||²=e/N,

using E P_v=I/N and each slot sign squared. Thus independent averaging gives

    E ||[A,B]Ψ||² ≤ 2 E||ABΨ||²+2 E||BAΨ||² ≤ 4s² e/N².

Likewise [A,[A,B]]=A² B−2ABA+BA². For A²B use ||A||≤s and the first-design average of A² on BΨ; for ABA use ||A||≤s and condition on A to average B² on AΨ; for BA² condition on A and use ||A²Ψ||≤s||AΨ||. All three terms have averaged squared norm ≤s⁴ e/N². Squared triangle gives E||[A,[A,B]]Ψ||²≤16s⁴ e/N². This treatment is valid although A occurs twice; we do NOT assume it independent of itself.

The exact matrix identity is

    P_v P_w = ( [P_v,P_w]+[P_v,[P_v,P_w]] )/2 + a(v,w)P_v.

Indeed P_vP_wP_v=a P_v. By conditioning on v, E_w a²≤E_w a=1/N. The final term contributes at most e/N². Hence there exists C_s with

    E_{μ×μ} ||J(P_vP_w)Ψ||² ≤ C_s e/N².                    (1)

Since P_vP_w=(v*w)|v><w|, define the stationary reversible Markov kernel K(v,dw)=N a(v,w) μ(dw). It has exact rows 1 and stationary law μ. Equation (1) is precisely

    E_{v~μ,w~K(v,.)} ||J(√N |v><w|)Ψ||² ≤ C_s e.          (2)

The squared Ward holds independently of arbitrarily chosen phases of the ray representatives; it costs one N for the transition's likelihood, and the second N for the matrix unit's trace-HS normalization, exactly offset by (1). No division by a or lower bound on an individual nonzero overlap is taken. Complex Ward is allowed by complex-linear extension; its real and imaginary Hermitian components have total squared cost at most twice this, after reversal symmetry.

## 3. Long paths by balanced bracketing

For a stationary K-path v_0,...,v_m write E_m=E||J(√N |v_0><v_m|)Ψ||². For any midpoint j, with u=v_0, v=v_j, w=v_m, the identity

    |u><w| = [|u><v|,|v><w|] + <w,u> P_v

is exact (all ray representatives are unit). Let F=J(√N |u><v|), G=J(√N |v><w|), both op ≤s√N. Then

    ||J(√N |u><w|)Ψ|| ≤ s(||FΨ||+||GΨ||)+||J(√N P_v)Ψ||.

This is pointwise and does not use independence of subpaths, midpoint, or endpoints. After square and expectation, stationarity of every subpath/midpoint gives

    E_m ≤ C'_s (E_j+E_{m−j}+e).                           (3)

For m≥2 choose j=floor(m/2); with E_1≤C_s e, (3) implies E_m≤C''_s (m+1)^p e for a fixed p=log_2(4 C'_s)+2, by a balanced binary tree of depth ceil(log_2 m). This is polynomial in the actual path length, not exponential in m. The additive marker is a sum of explicitly balanced nested matrix brackets from the sampled edge markers and intermediate projectors (the edge identity itself is Lie). It may be used as an algebraic test, not a new random physical evolution.

## 4. Gap, endpoint decorrelation and full Casimir

On ordinary-Frobenius matrix space the positive selfadjoint operator S=N E |P_v)(P_v| has scalar eigenvector I/√N with eigenvalue 1. The uncertainty inequality and first-design give, for traceless X,

    (X,SX)=N E|Tr(P_vX)|² ≤(1−κ)||X||_F².

On L²(μ), K is the Gram operator of the map X↦√N Tr(P_vX), so nonzero spectra of K,S coincide, rank K≤N². Consequently for m≥1,

    ||K^m(v,w)−1||_{L²(μ×μ)} ≤ N (1−κ)^m.

This is density relative to μ×μ of the stationary endpoints minus independent endpoints. Its L¹ norm is bounded the same; testing the bounded integrand ||J(√N |v><w|)Ψ||²≤s²N yields

    E_{μ×μ} ||J(√N |v><w|)Ψ||² ≤ C_s (m+1)^p e + s² N² (1−κ)^m.       (4)

For κ≥N^{-o(1)}, choose m=ceil((D+3) log N / κ)=N^{o(1)} to make latter O(N^{-D}) and preserve any fixed negative power Ward e. Independent endpoints of an exact first-design give exact isotropy in complex matrix space normalized by tr_N: E |√N |v><w|)(√N |v><w|)|=I/N². Explicitly for any X with tr_N X*X=1 the averaged squared coefficient equals E|w*X*v|²/N=1/N². Therefore the left side of (4) is the uniform Weyl/HS additive Casimir (same as mean over the N² normalized matrices in any tr_N-orthonormal complex basis).

For the balanced tensor action the latter controls squared distance to the full collective-invariant space with an absolute constant independent of N (see TRACE1605's Haar logarithm argument, or prove: Haar U=e^{iH}, center H, real isotropic covariance of H with tr_N H²≤π², displacement ≤||J(H)Ψ||, and Haar-averaged squared displacement=2||Ψ−P_inv Ψ||²). Thus an entire orthonormal near-horizontal frame with average e=N^{-c} cannot have rank r≫dim(full inv). For degree two balanced two-plus/two-minus, dim=2 ordinary permutation tensors. Applied pointwise at a true winding base with passive register then averaged, the full-invariant projection has rank 2 per physical fibre and average occupancy ≤2/r by orthonormality; (4) would give r≤2+o(1) if e uniform power-small in integrated mean and κ uniform subpower. The argument does not assert an available actual pure port under native D_R, and no BGS/Half closure is claimed yet.

## 5. Approximate one-copy design and basewise application

Assume M=E P_v, ||M−I/N||op≤q with Nq≪κ and q polynomially small at arbitrary requested exponent; define r(v)=N Tr(P_v M)∈[1−Nq,1+Nq], Z=∫r(v) dμ(v), π(dv)=r(v)μ(dv)/Z and K(v,dw)=N a(v,w) μ(dw)/r(v). Then K has rows 1, station π, symmetric positive density NZ a(v,w)/(r(v)r(w)) relative to π. In §2 E A²≤s²(1/N+q), E a²≤1/N+q. Edge law is NZ^{-1}a μ×μ, so (2) holds with absolute harmless factors; in path recurrence stationary projector energy is ≤(1+O(Nq))e. No comparison across different winding bases is made.

The Gram S is now S=N E_{μ} r(v)^{-1}|P_v)(P_v| on ordinary matrix HS. It fixes M=∫P_v dμ. On X⊥M, ||Tr(X)I/N||_F≤Nq||X||_F, since Tr(MX)=0 and ||M−I/N||F≤√N q. The given uncertainty for traceless X_0, plus E||X_0 v||²≤(1/N+q)||X_0||F², yields N E|Tr(P_v X_0)|²≤(1−κ+Nq)||X_0||F². By the scalar L² triangle for X=X_0+cI and r(v) close to 1, (X,SX)≤(1−κ+O(Nq))||X||F². Thus spectral gap ≥κ/2 eventually when Nq=o(κ). Endpoint TV proof follows with π stationary, rank≤N². Finally M_π=E_π P_v satisfies (1−O(Nq))M≤M_π≤(1+O(Nq))M, hence (1−O(Nq))I/N≤M_π≤(1+O(Nq))I/N. Independent π-endpoint covariance is comparable to I/N² in tr_N Hilbert space, via its tensor product of physical marginals. This gives the same Casimir lower with 1−O(Nq) loss. The estimates hold fiberwise and can be integrated, including a μ varying with x, provided the same κ bound and q apply at all bases; one common m then suffices.

**Actual access gap.** TRACE2651 supplies uniform native uncertainty and powerful first-design (on any chosen ray). It does not expose a chosen projector additively. Even if one projector P has small Ward, direct rotating the normalized generator √N P may cost √N times the native raw displacement e_frame≈N^{−1/2+o(1)}; this is not power-small. A uniform family or rotation-stable extraction from curvature, or a more refined averaged Ward transfer, is needed. This issue is separate from Markov completion once that family is present.
