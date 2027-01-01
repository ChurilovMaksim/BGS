# Primitive elliptic metric model: exact chiral determinant law, extensive fixed-time signed heat, and one surviving signed exponentially thin mode

**Scope.** This is an explicit smooth degree-one, odd-rank unitary connection on the SAME two-dimensional base torus, with a fixed primitive indecomposable holomorphic bundle, native-sized curvature operator O(1/N), nonzero normalized marked trace and square trace in one direction, and exact all-time determinant-winding law from the holomorphic classification. At every proportional Heisenberg time its actual **signed Bochner AND Dolbeault heat traces** on End(E)⊗End(E) are at least cN, although its holomorphic swap signature is exactly 1. In contrast its **signed high principal-angle count of exponentially thin transverse real leaf spectral windows** equals 1 for all large odd N. This is a genuine sign-sensitive comparison, not the fixed BGS connection or its sharp Half transfer. The model lacks the actual hyperbolic clock/covariance and Lie dispersion, and is not a native counterexample. It distinguishes precisely which spectral/physical observable can and cannot be controlled by the primitive elliptic topology alone.

## 1. Primitive holomorphic structure and explicit metric deformation

Use x,y coordinates on R²/Z², complex z=x+iy. On C^N let Z e_j=e( j/N)e_j, X e_j=e_{j-1 mod N}, e(u)=exp(2πiu), so ZX=e(−1/N)XZ. Define deck transitions for vector sections

    s(x+1,y)=e(y/N) Z s(x,y),    s(x,y+1)=X s(x,y).

Their corner consistency follows by ZX=e(−1/N)XZ. The original flat-projective unitary connection has scalar coefficient A⁰=−2πi x dy/N, respecting both transitions (a unitary deck change Γ sends A to ΓAΓ⁻¹−dΓ Γ⁻¹). Its curvature is −2πi dx∧dy/N, rank/degree (N, ±1) under either orientation; use the usual degree i Tr F/(2π) for +1. Fix its induced (0,1) holomorphic structure. The End(E) connection is exactly flat with deck Ad Z and Ad X. It splits into the N² distinct N-torsion characters by the finite Weyl basis, each with a flat unitary metric, so its H⁰ is scalar. Thus E is indecomposable of primitive degree, in particular stable by the primitive elliptic classification. All future metric changes keep the same holomorphic structure.

Let b be the real periodic smooth function with b'(u)=ε(cos 2πu + cos 4πu), where ε>0 is a sufficiently small fixed constant. Set a diagonal Hermitian metric in the above holomorphic structure

    h_j(y)=exp(N b((j+y)/N)),       j∈{0,…,N−1}.

It respects both unitary deck identifications, since X h(y) X*=diag(h_{j+1}(y))=h(y+1). The compatible Chern connection before orthonormalization has (0,1) part unchanged and added (1,0) term h⁻¹∂h; A⁰ is scalar. In the actual orthonormal gauge v=h^{1/2}s, the net addition is (∂−\bar∂)log h/2. For a y-only f, this equals −i f'(y)dx/2. Hence the exact physical connection is

    A=A⁰ − (i/2) diag_j b'((j+y)/N) dx,
    F_A=F_{A⁰}+(i/(2N)) diag_j b''((j+y)/N) dx∧dy.

In particular the curvature OP is O(1/N) uniformly. The metric condition number may grow exponentially in N; no uniform equivalent-metric estimate is presumed. Because its holomorphic structure is unchanged, all primitive elliptic cyclic flat-twist determinant-winding identities in the root's general theorem apply EXACTLY, not just approximately. In particular at odd N the nonzero non-N-divisible winding coefficients of the all-time signed Dolbeault logdet are zero and the untwisted holomorphic signature of End(E)⊗End(E) is 1.

The true physical Wilson loop along x→x+1 at fixed y has eigenvalues (up to reversing the entire orientation)

    e(−(j+y)/N) exp(i b'((j+y)/N)/2).

Indeed parallel transport at fixed y solves the exact diagonal equation; the end is identified by the inverse Γ_x. Thus normalized trace and normalized square trace converge uniformly in y to the integrals of e(−u) exp(i b'(u)/2) and e(−2u) exp(i b'(u)) respectively. For small fixed ε these are iε/4+O(ε²) and iε/2+O(ε²), by expanding the exponential and Fourier orthogonality. Both nonzero. We make **no assertion** about a corresponding nonzero y-direction anchor, exact full first-design spectral gap at short times, or the actual two-variable structural distribution.

## 2. Swap cancels all distinct matrix-unit label orbits exactly

Let F=End(E) with its induced unitary connection in the orthonormal gauge, and act on F⊗F over the SAME base. On matrix units E_{jk} the x deck character is e((j−k)/N), the y deck simultaneously shifts j,k by −1, and its coefficient is the scalar −i[b'((j+y)/N)−b'((k+y)/N)]dx/2. On F⊗F the y-shift thus acts on ordered tuples (j,k;l,m) by common cyclic shifts in all four labels. Each orbit sector is reducing for both Bochner and Dolbeault Laplacians and the directional covariant generators. Swap S exchanges the ordered pairs (j,k) and (l,m) and commutes with those operators. If an orbit is its own exchange, there exists s mod N with (l,m)=(j+s,k+s) and (j,k)=(l+s,m+s), hence 2s=0. N odd implies s=0 and (l,m)=(j,k). Thus every distinct-label orbit is paired with a **different** reducing orbit and contributes zero to the trace with S, by a unitary exchange. Only identical-label orbits contribute; S equals +I there. This is exact for any trace-class function of either Laplacian and for finite-rank spectral comparisons, independent of metric perturbation size.

For an identical-label orbit, put d=j−k mod N, unwrap v=k+y on the circle of length N, and keep x of period 1. Its scalar x-deck has phase e(2d/N), and its connection coefficient is −i[b'((v+d)/N)−b'(v/N)]dx, the doubled difference. On x mode \(e((m+2d/N)x)\), m∈Z, the exact Bochner energy on v is the scalar selfadjoint operator

    H_{d,m}=−∂_v² + [2π(m+2d/N) − b'((v+d)/N)+b'(v/N)]²,

with periodic v boundary. Accordingly the entire signed heat trace is the POSITIVE trace sum of these sector heats (not a single scalar sector picked by hand). The analogous chiral heat has the exact first-order factorization form of \bar∂*\bar∂ on this scalar connection. In particular its quadratic form differs in normalization but is bounded above by a fixed constant times the Bochner quadratic form, by applying triangle/Cauchy to ∇_x+i∇_y; it is nonnegative. It retains the same exact parity cancellation, so it too is a positive sum of identical-label orbit heat traces at untwisted χ=0. This does not imply positive **nonzero-winding Fourier coefficients** of signed chiral heat at varying χ, where the integral against characters can cancel.

## 3. Extensive genuine signed heat for each proportional Heisenberg time

For m=−1, s=d/N near 1/2, write

    f_s(u)=2π(2s−1)−[b'(u+s)−b'(u)].

At s=1/2 the second harmonic cancels and the first changes sign: f_{1/2}(u)=2ε cos 2πu. Thus for s∈[1/2−cε,1/2+cε] with fixed sufficiently small c>0, f_s(0)>ε and f_s(1/2)<−ε, by the Lipschitz bound in s and the displayed constant slope. Every such s has a zero u_s, with uniform derivative bound |f'_s|≤2||b''||∞. For each of the ≥c' N distinct d in this band, take a fixed compact smooth normalized bump of width sqrt(N) in v centered at N u_s, periodized on the v-circle. It has kinetic energy O(1/N) and potential energy O(1/N) by the derivative bound on f_s(v/N). Its Rayleigh quotient on H_{d,−1} is ≤C/N. The same trial vector has Dolbeault quotient ≤C'/N by the above quadratic form inequality. Different d's are exactly orthogonal reducing sectors. The compact scalar Laplacian minmax principle supplies at least one eigenvalue ≤C''/N in each such sector, for each heat operator. Therefore for every fixed positive t_clock,

    Tr(S e^{−t_clock N Δ_Bochner}) ≥ cN e^(−C'' t_clock),
    Tr(S e^{−t_clock N Δ_Dolbeault}) ≥ cN e^(−C'' t_clock).

These inequalities are for the complete signed traces, not just positive lower bounds on unsigned dimensions. They coexist with exact primitive holomorphic signature 1 and exact determinant-winding law. They directly preclude deducing o(N) signed heat at a time-N scale merely from the primitive elliptic class, curvature OP O(1/N), or logdet winding cancellation. No assertion about t_clock→∞ uniformly or any physical native echo follows.

## 4. In the same adverse model the exponentially thin real two-leaf signed angle count is exactly one

Let e_s=(s_x,s_y), e_u=(u_x,u_y) be the actual two transverse irrational eigenlines of the bare hyperbolic matrix, with s_y,u_y nonzero. For each line e, let P_e(a) project onto the spectral interval [−a,a] of its selfadjoint covariant derivative (any common fixed sign convention). Set a,b≤R_N⁻¹ where R_N grows faster than every power of N (the actual anti-pulse construction uses exp(polylog N)). On an identical-label sector (d,m) the directional operator is

    −i e_y ∂_v + e_x [2π(m+2d/N)−b'((v+d)/N)+b'(v/N)].

A diagonal unitary periodic gauge removes its zero-mean v-dependent term **exactly**: take the exponential of a signed primitive proportional to (e_x/e_y) N[b((v+d)/N)−b(v/N)], which is periodic in v; the constant mode term remains. Thus directional spectral values are the scalar free values 2π[e_y n/N+e_x(m+2d/N)], n∈Z. Since a,b≪1/N, for each (d,m) each leaf interval contains at most one n. In case both are nonempty, their unique normalized eigenfunctions have overlap modulus

    |∫_0^1 exp(iγ N[b(u+s)−b(u)]) e(nu)du|,

where s=d/N, n is the relevant integer Fourier difference, and γ=s_x/s_y−u_x/u_y is a genuine nonzero real constant (its sign is immaterial). No bound on n is needed.

For d≠0 the supremum of this modulus is uniformly bounded by some θ<1 for all large N. We justify this finite-type claim. Put L=N|sin(πd/N)|≥2 min(d,N−d) on the centered half interval. The trigonometric phase divided by L has first-harmonic modulus a positive fixed constant (depending on γ, ε) and second-harmonic modulus uniformly bounded, since |sin 2πs|≤2|sin πs|. At each u at least one of its derivatives of orders 2,3,4,5 has absolute value ≥c>0: the linear system recovering the cosine/sine coefficients at that point from this derivative vector is invertible, since the nonzero distinct frequencies 1,2 have distinct squares and the odd/even two-by-two systems are invertible. This bound is independent of the additional linear Fourier phase 2πnu, whose derivatives of those orders vanish. Partition the unit circle at the roots of the finitely many trigonometric equations derivative_k=±c/2, k=2,3,4,5. Each has at most 4 zeros unless identically constant; threshold nonzero prevents the degenerate zero case, and the number of pieces is uniformly bounded. On each choose an order with derivative ≥cL/2 in absolute value throughout. The standard one-dimensional van der Corput derivative estimate of order k≥2 gives O(L^(−1/k)), hence O(L^(-1/5)) after the finite partition, uniformly in n. For bounded positive min(d,N−d), pass to the finitely many fixed integer signed d_0 via uniform convergence N[b(u+s)−b(u)]→d_0 b'(u). For each nonzero d_0, the periodic function exp(iγ d_0 b'(u)) has no Fourier coefficient of modulus 1: equality in the triangle inequality would make the integrand a constant unit phase a.e., and then differentiating forces b'' constant, impossible. Its Fourier coefficients tend to zero by integration by parts. Thus its supremum is strictly less than 1. Uniform convergence transfers the gap uniformly in all integer n. Combining bounded and unbounded d proves the claim. This is the ordinary derivative version of van der Corput; no native graph/FIO estimate is invoked.

For d=0 the gauges coincide with identity. A nonzero principal singular value between the rank-one leaf modes demands equality of n indices; simultaneous free stable/u smallness forces both m and n zero by transversality and a,b≪1/N. Hence exactly one singular value equals 1 among the identical-label orbit direct sum, and all others are bounded by θ<1. The full two-leaf projection product and its spectral projectors decompose over all ordered label orbits, with off-identical sectors swapped in pairs just as in §2. For each fixed N, any positive-angle cut is finite rank: the same directional rank-one-per-x-mode calculation applies to every tuple orbit, with the sum of its diagonal connection coefficients a smooth periodic scalar zero-mean function; its gauge Fourier coefficient tends to zero as |m|→∞ since n_s−n_u grows linearly with |m|, while the gauge function is fixed at that N. This is enough for the spectral projection trace; no uniform unsigned count estimate is needed. Consequently for every δ_N→0 the true **signed** high-principal-angle count

    Tr(S 1_{[1−δ_N,1]}(P_u(b) P_s(a) P_u(b)))

is exactly 1 for all large odd N. This uses the exponentially thin bandwidth, not the Heisenberg derivative energy. It is the same sign-sensitive spectral notion that would be useful for a native parity proof, but here the exact scalar matrix-unit orbit decomposition and finite-type scalar gauge are special features of the adverse model. Neither the actual K trace nor a native general noncommutative version has been derived.

**Attribution and boundary.** Primitive elliptic torsion and cyclic determinant identity are the accompanying root theorem based on Atiyah 1957 Lemma 22. The scalar metric, decomposition, heat comparison and signed thin-angle calculation above are explicit. This model is flagged nonnative: the genuine small native curvature has different structural singularity, and the actual hyperbolic U cocycle/strong Lie dispersion are absent. It demonstrates that topology alone does not give the needed time-N heat bound, but that signed thin angles can have a much stronger cancellation than real heat even with extensive near-horizontal energy states.

## 5. Stronger chiral obstruction: exponentially small, signed-positive quasimodes

The chiral comparison is substantially worse than the O(1/N) Bochner trial estimate. On an identical-label x-mode, up to fixed scalar normalization, the Dolbeault differential on v is the first-order operator \(\partial_v\pm f_s(v/N)\) with one of the two common signs determined by the orientation. At s=1/2, f_s(u)=2ε cos(2πu) has simple roots u=1/4 and 3/4 with opposite derivatives. By shrinking the fixed s-band of §3, there are uniformly simple roots near these two locations for all included s (implicit or intermediate-value theorem on small intervals, using uniform derivative signs). Choose the root u_s where the derivative of \(\pm f_s\) is positive. There are fixed radius ρ>0 and c_0,C_0>0, independent of s, such that the primitive

    F_s(u)=∫_{u_s}^u ±f_s(w) dw

satisfies c_0(u−u_s)^2 ≤ F_s(u) ≤ C_0(u−u_s)^2 when |u−u_s|≤2ρ. Pick a smooth cutoff χ((u−u_s)/ρ) equal to one for |u−u_s|≤ρ and supported within 2ρ. On the v-circle length N the trial section

    ψ_s(v)=χ((v/N−u_s)/ρ) exp(−N F_s(v/N))

solves the first-order equation EXACTLY where χ=1. The derivative of the cutoff is O(1/N) and supported where F_s≥c_0ρ². The squared norm is at least c sqrt(N) by integrating on |v−N u_s|≤sqrt(N), where the exponential has a fixed positive lower bound. The squared chiral differential of this trial vector is at most C N⁻¹exp(−2c_0ρ² N) (bound the support length by N). Hence its normalized Rayleigh quotient is at most C N^(-3/2)exp(−2c_0ρ² N). Different d again are orthogonal reducing sectors, so for some fixed c_1,c_2>0 the signed chiral spectrum has at least c_1 N eigenvalues (including possibly zeros) at energies ≤exp(−c_2 N). For all times from a fixed positive time up to e^(c_2 N/2), the signed chiral heat trace is ≥(c_1/2) N for large N. Nonetheless its exact holomorphic signature is 1. Most of these are genuine positive eigenvalues, not additional exact kernel vectors: the primitive torsion classification fixes the signed kernel count, and in these diagonal reducing sectors every contributing vector is even while off-identical sectors cancel exactly.

This explicit Witten-type local trial construction is independent of the discrete-angle comparison and of any small-time heat expansion. It shows why an exponentially long, but only subexponential in N, chiral filter cannot by itself recover the cohomological signature uniformly over such metrics. The real two-leaf signed angle estimate §4 continues to be exactly 1 at superpolynomial bandwidths, so replacing it by a one-sided chiral defect, even exponentially small, discards essential information. This is a particularly sharp adverse to a prospective use of the all-time determinant-winding law as a quantitative finite-time signed rank estimate. Again it makes no statement about the actual fixed hyperbolic clock or the native structural geometry.

## 6. A stronger arithmetic proof of §4, with no phase finite-type hypothesis

For the actual two bare eigenlines used in §4 one has s_x/s_y=√2 and u_x/u_y=−√2 (or interchanged). Put the integer q=Nm+2d. The simultaneous exponentially thin free-band conditions for the two scalar gauged leaf modes read, after multiplying by N and fixed nonzero constants,

    |n_s+√2 q|≤C N/R_N,    |n_u−√2 q|≤C N/R_N.

If q≠0, elementary Pell irrationality gives |n±√2 q|≥c/(1+|q|) whenever the left side is ≤1: use the nonzero integer n²−2q² and factor it. Thus |q|≥c R_N/N−1, and the relative Fourier difference satisfies |n_s−n_u|≥c R_N/N. The gauge phase in §4 has derivative on the unit v/N-variable bounded by C N||b'||_∞. Integrating once by parts bounds any such overlap by C N||b'||_∞/|n_s−n_u| = O(N²/R_N), superpolynomially small. This is stronger than the finite-type bound: it holds for arbitrary smooth periodic b with polynomial derivative bound and does not rely on nondegenerate curvature or oscillatory stationary phases. If q=0 then odd N and 0≤d<N imply d=m=0, and both n indices vanish for large N. Precisely one identical-label orbit mode survives as before. This argument also establishes the needed finite rank at fixed N directly by |q|→∞ with all other parameters fixed. It is the arithmetic thin-window condition, not the detailed b potential, that excludes the high Fourier-difference overlaps in this diagonal metric model.
