# Weighted clock Hilbert–Schmidt comparison and exact spectral assignment equivalence

**Source and new delta.** BGS-publications snapshot 2ea30e24d7c2795061d1abf4c785f4fce9c734a5, article 20f (papers/20f-coherent-quantum-histories/paper.pdf), Theorem 13.3 printed pp.22–23, exact PDF SHA256 c37c67eb1d2b42d076be76509939c2ec8093832e9ef690ffdc817713843ab1ec, Git blob 585901acf5eab100f1d7db76b0f63ae27ccfa1cf. It already obtains common-origin count agreement under max_{m≤cN}||U^m−W^m||op→0 without common eigenbasis, using doubly stochastic eigenbasis overlaps. Here the exact coupling calculation is extended to arbitrary positive clock calendars and only **mean normalized squared Hilbert–Schmidt power error**, and identifies the optimized conjugation discrepancy exactly as an assignment cost. This is an upper comparison test, not a way to substitute a nonnative approximant for the literal fixed map.

Let U,W be arbitrary N-dimensional unitaries, eigenphase turns x_a,y_b modulo 1 with repetitions allowed. Let π be a finite probability on integer clocks (positive or negative; m=0 contributes zero). Define
  K_π(d)=Σ_m π_m |e^{2π i m d}−1|²,
  E_π(U,W)=Σ_m π_m ||U^m−W^m||²_{2,N},
where ||·||_{2,N}²=Tr(T*T)/N. Let d(x,y) be shortest circular turn distance. Then
  min_{V unitary} E_π(U,V W V*) = min_{σ permutation} (1/N)Σ_a K_π(x_a−y_{σ(a)}).       (1)
More precisely for the given pair U,W without optimizing,
  E_π(U,W)=(1/N)Σ_{a,b} |<u_a,w_b>|² K_π(x_a−y_b)                                   (2)
in any orthonormal eigenbases, including any repeated eigenvectors. This follows by Parseval on each eigenvector u_a; sum and average clocks. The overlap matrix is doubly stochastic. Its cost is at least the minimum permutation cost by the finite Birkhoff convex hull theorem, while every permutation of eigenbasis labels is realized by a physical conjugating unitary V. Thus (1) is exact, with the optimizer attained by conjugation mapping eigenbases. No random phase, spectral matching assumption, or transport regularity used.

For M≥2 take π uniform on clocks 1,...,M. The finite chord kernel has the universal bounds
  (1/8) min(1,M²d²)≤K_π(d)≤4π² min(1,M²d²),   0≤d≤1/2.                             (3)
For d≤1/M, use first floor(M/2)≥M/3 terms and sin(πm d)≥2 m d to obtain ≥16 M²d²/81. For d≥1/M, the geometric sum has magnitude at most 1/(M|sinπd|)≤1/2 so K≥1. Upper uses |e^{it}−1|≤min(2,|t|). (3) is the same lower proof as 20f and adds immediate upper. Consequently the optimized mean squared power error is uniformly equivalent to the optimal mean truncated **squared** spectral displacement at angular resolution 1/M; both directions, no common basis needed. For a heterogeneous π the exact formula (1) remains valid; a bound like (3) must actually be checked for that clock calendar. An ensemble supported on a sublattice qZ has exact additional zeros at d=1/q, so cannot serve as a nonaliased resolving calendar. This adverse control is not a statement about all microscopic laws.

**Common-origin bound.** For an unfolded interval length R<N, one uniform origin s∈[0,N), count difference obeys by double stochasticity
  |C_U(s,R)−C_W(s,R)|≤Σ_{a,b} P_{ab}|1_I(Nx_a−s)−1_I(Ny_b−s)|.
A single pair has mean mismatch measure ≤2 min(R,N d_ab)/N. Since min(R,N d)≤max(R,N/M) min(1,M d), Cauchy and (3) give
  E_s |C_U−C_W| ≤2√8 max(R,N/M) √E_π(U,W).                                          (4)
For optimized conjugation use (1), since spectra unchanged. The same holds for any finite list of intervals by summation or union bound on inequality of integer counts. In particular with M~cN the new hypothesis E_π=o(1) suffices for identical common-origin weak point-law limits, even if a small number of clock powers have operator norm error 2, or a changing exceptional spectral subspace prevents uniform operator control. The conclusion follows by tightness from mean unit intensity, no fixed endpoint atoms at stationary weak limits, and convergence of common-origin finite interval counts. For random U,W (coupled by any common underlying probability law independent of the origin), replace √E_π with √E E_π via Jensen. When M<N the precise factor N/M in (4) makes the required rate explicit.

For a general calendar π for which K_π(d)≥c min(1,M²d²), replace √8 by c^{-1/2}. One may even put a global rotation into the conjugation and minimize the associated cost over a common phase; for the common-origin *marginal weak laws* that rotation is harmless, but for same-origin coupling (4) state explicitly which rotation was made.

No assumption about the canonical square-count moments is included: the error estimate is first-moment transport. Rare clusters can produce unbounded second moments despite identical weak laws. Likewise mere rank-r one-step perturbation gives at most E_π≤4 M r/N by telescoping ranks, which need not be small at M~N even for r=1, and is not a free proof of rank-one reflection stationarity. This sharp bounded comparison separates spectral transport from any actual proof of a close native approximant.
