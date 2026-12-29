# The literal zero-twist Floquet spectrum versus true phase-space charge packets

**Unconditional statement.** Use the actual U=U_N on its distinguished
zero Bloch fibre, N=41^n, literal coupling 10^-80. The following holds
on each of four physical spaces D with propagator V: the one-body space
(V=U, d=N), the full two-positive space (V=U⊗U, d=N²), and its actual
symmetric and alternating sectors (same V restricted, d=N(N±1)/2).
Write M(dt) for the actual positive Gaussian-frame structural charge
POVM on that space: push by h(z) in one body, by h(z)+h(w) in two
bodies, compressing to the selected sector. All results are deterministic
on the *zero* twist; no winding labels or time/ensemble averaging of the
physical operator is used. Put K0=1/2+ε_* from TRACE1308.

For every fixed 0<a<K0, there is a translated square partition {C_j}
of side ℓ=1/floor(N^a) and mutually orthogonal projections R_j on D,
possibly zero, such that for some κ=κ(a)>0
$$
 \sum_j\|M(C_j)-R_j\|_1/d+
  [1-d^{-1}\sum_j\operatorname{rank}R_j]=O(N^{-\kappa}). \tag{1}
$$
After decreasing κ as needed, uniformly for every nonzero R_j and
all integers 1≤|h|≤T=floor((a/8)log_λ N),
$$\|R_j V^h R_j\|_{op}\le C N^{-\kappa}. \tag{2}$$
For the **entire** spectral projection Q_I of V on any circular arc I,
writing |I| for its normalized circle length,
$$\sup_{I,j}\|R_jQ_I R_j-|I|R_j\|_{op}
        \le C/\log N. \tag{3}$$
This controls every vector inside each physical packet and all spectral
windows simultaneously, not just individual matrix trace averages.
Equivalently an entire eigenphase window of length O(1/log N), including
all its degeneracies, has squared overlap O(1/log N) with each packet.
The packets' original charge leakage on every vector and the rank loss
above are inverse power. The near-full resolution and (3) are compatible
with individual eigenvectors residing outside the retained image; no
uniform assertion on the discarded component for all eigenvectors.

**Direct consequences for the actual observable, not just its rounded
version.** Let tr_D=Tr/d. Uniformly every arc I,
$$
 \sum_j|\mathrm{tr}_D(Q_I M(C_j))-|I|\,\mathrm{tr}_D M(C_j)|
       \le C/\log N. \tag{4}
$$
For |I|log N→∞ this yields total variation o(1), uniformly at that
width, between the actual charge law of Q_I/Tr Q_I and the tracial
charge law on the whole N^(-a) grid. In the single-body case the latter
is exactly the h-pushforward of the uniform physical grid. For **every
choice of orthonormal eigenbasis** of V, outside an O(N^-κ′) fraction,
$$\sup_{x\in\mathbb T^2}\langle w,M(B(x,\ell))w\rangle
    \le C/\log N. \tag{5}$$
In particular this is a genuine small-ball assertion on the actual
one-body zero-twist Husimi measures, and gives at least log log N−O(1)
Shannon entropy of their structural charge-cell outcomes. It is not
individual microscopic equidistribution. Finally (1),(2) imply
|tr_D V^h|≤C N^-κ, 1≤|h|≤T, by taking a basis subordinate to the
packets and completing it. This short-time scalar consequence is not
claimed to be the first semiclassical trace estimate, nor an extension
to Heisenberg times, unfolded local level spacings, or full BGS.

**A genuine zero-fibre input, including a direct one-body proof.**
TRACE1308 theorem eq. (T), exact file SHA256
98bb92bdab3946962a003714cc5999ad033f331027d88131b32d3c1a8f7a533c:
on each actual fibre X(k)=p_k^-1 W_k (or its positive tensor square)
is a unitary with ||X(k)−A(k)||_{2,d}≤C N^-γ for |k|≤C N^K0,
A(k)=∫e(k·t)M(dt). The two-positive telescoping assertion follows
in full HS and on the sectors since d≍N²; both Fourier effects and
unitaries commute with Swap. The latter sectors are invariant under
every U⊗U and W_k⊗W_k, and have exactly tracial one-body marginals,
by Tr_2[(I±Swap)/2]=(N±1)I/2. There is no invocation of a hypothetical
near-invariant exotic subspace or unspecified moving centre. Exact
signed covariance on the fixed zero fibre gives
V^s X(k) V^(-s)=X(B^s k) with B=L^(-T), including cancellation of the
native common quadratic scalar. The genuine one-body estimate is used
directly, not inferred from a claim on the diagonal eigenvector pairs.

For S=floor(N^K0) take product triangular weights ω on Q_S. The positive
collision measure d^-1 Tr[M(dt)M(du)] has mass one and its normalized
product Fejér mean at t−u is Σ_k ω(k)||A(k)||²_{2,d}≥1−O(N^-γ).
Choose ρ=N^(-(K0+a)/2); the Fejér kernel is ≤C/(Sρ)²<1/2 outside
distance ρ, so that collision mass there is O(N^-γ). An averaged
translate of the grid of side ℓ separates a pair at distance ≤ρ
with probability ≤2ρ/ℓ. Therefore some translated grid has
Σ_j Tr M(C_j)²/d≥1−e, with e=O(N^-γ+N^(-(K0−a)/2)).
Apply the finite positive-operator rounding from stage24 proof exact
2f8b93602452eb84065ced13d956cb6ed373bd9f41ba571912f519d4d58a8a24,
§2 eqs (4)–(6) and its following SVD/polar argument. Its inputs are
only a POVM of total I and this collision bound. It gives orthogonal
P_j, rank P_j≤2 Tr M(C_j),
Σ_j||P_j−M(C_j)||_1/d=O(sqrt e), and rank surplus deficit O(e).
In particular d^-1Σ_j Tr[P_j M(C_j^c)]=O(sqrt e). This argument
applies on the d-dimensional space D whether it is one- or two-body.

**Uniform localization at the shorter isotropic clock.** Put c=a/8,
B0=a/2, R=a/3, q=floor(N^B0), w=N^-R. In the following one can choose
a<1 so that w≫N^-1/2; the actual published supercritical margin is
tiny, or simply decrease the admissible K0 to its specified native value.
For |s|≤T and u∈Q_q with triangular weights use k=B^(-s)u, k′=u.
Then |k|≤C N^(5a/8) is inside TRACE1308 and |k|ℓ≤C N^(-3a/8);
qw→∞. With D_k=X(k)−A(k), form
K_s=Σ_u ω(u)[D_k*D_k+V^(-s)D_u*D_u V^s]. Then Tr(K_s)/d≤C N^-2γ.
On each P_j keep the spectral subspace R_j^0 of the compression of
M(C_j^c)+Σ_s K_s to eigenvalues ≤z, with
z=[C(sqrt e+(1+T)N^-2γ)]^(1/2). The further removed relative rank is
O(z), inverse power. Every unit ψ in R_j^0 has mass ≥1−z on C_j.
Applying the squared-norm covariance and the Fejér real-deficit argument
in bb30443ee9945859b5cb499768e9428dab269c3256fde516fad72e23c0e892e3
(with G=I on D) shows simultaneously for every |s|≤T that V^s ψ has
M-mass ≥1−l on B(L^s t_j,w), t_j the original cell center, with
l=O(sqrt z+N^(-3a/4)), hence inverse power. This proof applies equally
to single-body X,A by their displayed genuine estimates.

**Discard recurrent centres at negligible actual rank.** For h≥1,
L^h−I is nonsingular and ||(L^h−I)^(-1)||≤C uniformly, by real
hyperbolicity and a fixed diagonalizing basis. If dist(L^h t_j,t_j)≤
3w, choose an integer lift of the closest lattice point and invert to
get t_j within Cw of some point of ker(L^h−I) on the torus. This set
has cardinal |det(L^h−I)|≤C λ^h. Thus all cells deleted by any h≤T
are contained in O(λ^T) balls of radius C′w, since ℓ≪w. At zero twist
the single-body tracial charge law ν_N satisfies ν_N(B(x,u))≤
C(u+N^-1/2) for small u, by the true 1/2-Hölder inverse h^-1
(TRACE1076 §1), and coupling grid points to their area cells using
the forward 1/2-Hölder estimate (same argument as stage24 §1).
The convolution ν_N*ν_N obeys the same bound on translates. The
positive sector trace measure is ≤(N²/d)ν_N*ν_N by 0≤P_sector≤I.
By rank P_j≤2Tr M(C_j) the normalized rank of all deleted cells is
therefore O(λ^T(w+N^-1/2))=O(N^{-5a/24}+N^{a/8-1/2}).
Set R_j=0 for these cells, R_j=R_j^0 otherwise. Trace-norm triangle
for the initial approximants gives (1). For each remaining centre
and 1≤h≤T, its initial C_j is disjoint from B(L^h t_j,w).
For normalized x,y∈R_j, the initial effect M(C_j) has failure at
most z on x and success at most l on V^h y. Split the inner product
using its two effect square roots to get |⟨x,V^h y⟩|≤sqrt(z)+sqrt(l).
Taking a supremum and adjoints yields (2). We do not assume that all
pairwise physically transported spaces literally commute.

**Elementary spectral discrepancy from (2).** For unit ψ in R_j the
circle law μ of V at ψ has |μhat(h)|≤C N^-κ for 1≤|h|≤T. Its
normalized Fejér window f_T(x)=|T^-1 Σ_{s=0}^{T-1} exp(2πisx)|²
has μ-mean on every translate ≤1/T+C N^-κ and is bounded below by
an absolute constant when ||x||≤1/(2T). Thus every interval of
length 1/T has μ-mass O(1/T). For completeness let n=floor(T/2);
the positive Jackson kernel J=f_n²/(∫f_n²) has integral 1, degree
2(n−1)≤T, and J(x)≤C n/(1+n||x||)^4. The normalization follows by
integrating the central lobe of f_n² and the geometric-series envelope.
For every arc I, the discrepancy between 1_I(x) and its convolution
with J is ≤C(1+n dist(x,∂I))^-3 by integrating the tail, including
endpoints by the trivial bound. Each annular boundary strip of thickness
1/n consists of at most four intervals of length 1/n and hence has
μ-mass O(1/T); summing the cubic tail gives O(1/T) convolution error.
The integral of 1_I*J against μ differs from |I| by at most
C N^-κ Σ_{h=1}^T 1/h via |Jhat(h)|≤1 and the elementary interval
Fourier coefficients. This proves (3) by self-adjoint quadratic-form
duality, without assuming the spectral law is simple or nonatomic.

For (4), use (3) in the trace on each R_j and sum; replacing R_j by
M(C_j) on either side costs O(N^-κ) by (1). In any orthonormal
eigenbasis {w} the average of Σ_j |⟨w,(M(C_j)−R_j)w⟩| is at most
Σ_j||M(C_j)−R_j||_1/d. Outside a further O(N^-κ/2) fraction this
total is O(N^-κ/2). For an eigenvector at phase θ, (3) with a window
of length 1/T about θ bounds ||R_j w||²≤||R_jQ_I||²≤C/T, even in a
degenerate eigenspace. Any ball of radius ℓ meets at most sixteen
translated grid squares; summing their effects and applying the preceding
transfer yields (5). All observable estimates here refer to actual
native Gaussian-frame charge space, not to an arbitrary auxiliary
measurement or a randomly chosen conjugacy of U.
