# Microscopic point-process equivalence under quantum induction through a relatively equidistributed aperture

## General finite-dimensional theorem
Let U_N be any unitary, P_N an orthogonal projection of rank r=r_N, Q=I−P, and a=r/N. Assume r→∞, no eigenstate of U_N is in ker P (equivalently the finite open compression A=QU_NQ on Q has spectral radius <1), and for some integer T=T_N,
    σ_N := a^{-1} || T^{-1} Σ_{t=0}^{T−1} U_N^{-t} P U_N^t − a I ||_{2,N} →0,
    T_N/(Na²)→0,
where ||X||_{2,N}²=N^-1 Tr X*X. These are relative time-average, NOT individual gap or trace-form-factor assumptions. Define the r-dimensional unitary colligation return matrix on the unit circle
    V(z)= z [PUP + z PUQ (I−z A)^−1 QUP],    |z|=1.
Use U_N's eigenangles θ_j and one common uniform Θ∈[0,2π). Let
    Xi_N= Σ_{j,k∈Z} δ_{N(θ_j−Θ+2π k)/(2π)}
    Zeta_N= Σ_{ν,k∈Z} δ_{r(arg λ_ν(V(e^{-iΘ}))+2π k)/(2π)}.
Thus Xi is the original common-origin process, and Zeta is the induced return matrix microscopic process about the FIXED target eigenangle zero, at the same single θ. No random independent origin or phase twist has been added. Then Xi_N and Zeta_N are asymptotically identical in probability under this coupling for the vague topology. Quantitatively for fixed real s<t, and sufficiently large r so 2π max(|s|,|t|)/r<π,
    E_Θ |Xi_N([s,t])−Zeta_N([s,t])|
      ≤ (|s|+|t|) σ_N + C(s²+t²) T_N/(Na²).                 (1)
In particular original weak Sine₂ is equivalent to weak Sine₂ of this induced return matrix at angle zero. This statement alone gives neither law.

## Exact crossing and relative slopes
Put U(φ)=e^{iφP}U. Write U in P,Q blocks D,C,B,A. The lower block of U(φ)ψ=e^{iθ}ψ forces y=z(I−zA)^−1 Bx for z=e^{-iθ}; the upper block is exactly e^{iφ}V(z)x=x. The maps of eigenspaces are inverse, so multiplicities agree. The finite colligation identity gives V^*V=I for |z|=1 (or compare norms of the upper and lower equations with arbitrary x). Therefore the angles of V(e^{-iΘ}) are the negatives of the twisting φ at which eigenangles of U(φ) cross Θ.

Choose continuous real lifts θ_j(φ) of the eigenphases, with cyclic extension by 2π, on a small interval around φ=0. This analytic unitary one-parameter family admits locally analytic branches, and monotonically labeled Lipschitz lifts across degeneracies. At differentiability points
   θ'_j(φ)=⟨ψ_j(φ),P ψ_j(φ)⟩ ∈ [0,1]
in an orthonormal eigenbasis that diagonalizes the derivative within each degenerate eigenspace. Since an eigenstate of U(φ) in ker P would also be an eigenstate of U there, all slopes at analytic branch points are positive. Thus crossings are counted with the same multiplicities as eigenvalues of V. The Lipschitz bound ensures no branch makes a full revolution on our φ interval. At endpoint θ equal to a spectral point there can be an endpoint count ambiguity, irrelevant under uniform Θ.

Let K_T(W)=T^-1 Σ_{t<T} W^{-t}P W^t. An eigenstate of W has the same expectation of P and K_T(W). Since ||U(φ)−U||≤|φ|, telescoping gives
    ||K_T(U(φ))−K_T(U)|| ≤ 2T|φ|.
By normalized Hilbert–Schmidt diagonal Cauchy–Schwarz in the eigenbasis,
    Σ_j |θ'_j(φ)−a| ≤ N a σ_N + 2NT|φ|.
Integrating, for either sign of φ,
    Σ_j |θ_j(φ)−θ_j(0)−a φ|
       ≤ r σ_N |φ| + NT φ².                              (2)
This actual spectral comparison uses only vanishing φ; it does not assert invariance under a fixed nonzero twist.

## From tiny twist to the original local process
For v∈R set φ_v=−2πv/r. At uniform Θ define the signed endpoint crossing count
    C_v(Θ) = signed number of branches crossing Θ on twisting from φ=0 to φ=φ_v,
where negative twisting gives negative counts. The induced phase angle is −φ, so Zeta([s,t])=C_s−C_t a.e. Define deterministic-drift comparison C^0_v from replacing θ_j(φ_v) by θ_j(0)+aφ_v. Then C_s^0−C_t^0=Xi([s,t]), since aφ_v=−2πv/N. Both C and C^0 count oriented arcs lifted from the same starting phase. For each such branch, the integral of the absolute difference of its two arc indicators is bounded by the angular distance between their endpoints divided by 2π, including when endpoint order changes or the arc crosses the circle cut. By the triangle inequality and (2),
    E|C_v−C_v^0| ≤ |v| σ_N + 2π v² T/(Na²).
Apply at s,t to prove (1).

Both processes have uniform bounded expected mass on each fixed compact interval: Xi has exact intensity one by uniform Θ, Zeta by (1) (indeed exact intensity one follows also from V(0)=0 and matrix moments). On any compact approximate continuous compactly supported test f by a step function on finitely many fixed intervals; expected step-function difference tends to zero by (1), and the approximation error is bounded by uniform mass times the uniform mesh error. Hence |∫f dXi−∫f dZeta|→0 in probability for every such f. A countable convergence-determining test family gives vanishing distance in probability for a metrization of vague topology. The usual coupling implication then gives equivalence to any prescribed weak limit law, including nonstationary laws, not merely Sine₂.

## Importance and limitation
The induction changes dimension from N to r and makes root lifetime short when P is a localized geometric aperture with a true open gap. The relative time-average condition is stronger than absolute quantum ergodicity for shrinking apertures but is accessible by short-time semiclassics. The resulting equivalence is for complete common-origin local weak law, not just canonical pair energy (second moments require separate UI). It transfers the actual target to a genuine r-dimensional induced return operator on the circle at one fixed aperture eigenangle. The angular derivative of this return operator need not be approximately scalar in operator norm; proper-delay spectra may be broad. No Haar or Sine₂ premise for V is deduced.
