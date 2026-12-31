# The optimal deterministic-source global TV relaxation scale for circular Dyson heat

**Scope.** The following result concerns the full random spectrum after circular Dyson heat started from a deterministic N-point configuration, even after an arbitrary common rotation. It is not a statement about weak locally rooted laws. In density-one microscopic time t, convergence of these full laws to Haar CUE in total variation is impossible unless t/N→∞. Conversely that condition suffices for the explicit evenly spaced deterministic clock, and for Haar-typical initial spectra in probability. Thus the sharp scale for possible full-TV relaxation from a deterministic source is N times the microscopic local scale, whereas local Sine₂ may already hold. No native BGS/weak-law obstruction is asserted.

## 1. Notation and exact first two trace SDEs

Use the length-N circle at unit intensity and the beta=2 Dyson SDE in the lifted cyclic alcove, with independent standard Brownian noises:
dx_j=dB_j+(π/N)∑_{l≠j}cot(π(x_j−x_l)/N) dt.
Let u=t/N, z_j=exp(2π i x_j/N), T_k=∑_j z_j^k, and let Q_N denote Haar-CUE eigenvalues. The full unitary Brownian at this time has the normalization in the earlier full-heat source B_{4π²t/N}U_N; we use only the displayed SDE, which fixes all constants unambiguously.

By Itô and the exact polynomial identity
(z_i^k−z_j^k)(z_i+z_j)/(z_i−z_j)=z_i^k+z_j^k+2∑_{l=1}^{k−1}z_i^{k−l} z_j^l
(with cot((θ_i−θ_j)/2)=i(z_i+z_j)/(z_i−z_j)), the pole cancels in each paired trace drift. In the u-clock,
dT_k=−2π² k T_k du−(2π² k/N)∑_{l=1}^{k−1}T_l T_{k−l} du+dM_k.
The complex continuous martingales have d⟨M_k,overline M_l⟩=(4π²kl/N) T_{k−l} du and d⟨M_k,M_l⟩=−(4π²kl/N) T_{k+l} du, where T_0=N and T_{−j}=overline T_j.

In particular T_1(u) solves a linear Ornstein-Uhlenbeck drift exactly, with mean e^(−2π²u)T_1(0) and complex centered second moment 1−e^(−4π²u). For simple deterministic starts these calculations hold by Itô localization; extension to repeated starts follows by approximation and continuity of the unitary Brownian law. The trace drifts are polynomial and bounded for each fixed N, so there is no nonintegrable collision term.

## 2. Uniform full-spectrum TV separation for bounded macroscopic heat time

Let u_N=t_N/N, and let P_N be the spectrum law at t_N from any deterministic starting spectrum, after rotating all eigenangles by the same angle (even an angle depending on the entire outcome, any added randomness, or the source). This preserves every |T_k|. Write TV in the probability convention sup_A |P(A)−Q(A)|.

**Small-time strongest separation.** If u_N→0, then uniformly over all deterministic source spectra and all such rotations,
TV(P_N,Q_N)→1.
Indeed E|T_1(u_N)−e^(−2π²u_N)T_1(0)|²=1−e^(−4π²u_N)≤4π²u_N. The radial value |T_1| is therefore in a shrinking interval of radius u_N^(1/4) about a deterministic number, with probability tending to one (at u_N=0 use radius N^−1). Under Q_N, T_1 converges to the circular standard complex Gaussian Z, with E|Z|²=1. Hence its radial CDF converges uniformly to the continuous Rayleigh CDF. The Q_N probability of any shrinking interval tends uniformly to zero, including intervals with diverging centers. This proves the total variation assertion. The Haar limit is classical Diaconis–Shahshahani, *On the eigenvalues of random matrices*, J. Appl. Prob. 31A (1994), 49–62, Theorem 1 (and the exact moment theorem in §3), DOI 10.1017/S0021900200106989; author-paper copy https://staff.math.su.se/shapiro/UIUC/random_matricesN.pdf. For T_1 alone E|T_1|^{2k}=k! for N≥k, and rotational invariance plus moment determinacy suffice. The same source gives tightness of T_2 under Q_N.

**Finite-time necessity.** For every fixed finite C there is c(C)>0 such that
liminf_N inf_{deterministic source, rotations, 0≤u≤C} TV(P_N,Q_N) ≥ c(C).
Equivalently full TV convergence from deterministic sources requires u_N→∞.

Proof by contradiction: choose a sequence with TV→0, pass to u_N→u∈[0,C]. Both |T_1(u_N)| and |T_2(u_N)| are tight under the pre-rotation laws, since their moduli are rotation-invariant and tight under Haar. The centered Ornstein-Uhlenbeck martingale term has bounded L², uniformly in u≤C. Tightness of T_1(u_N) forces the deterministic radii |T_1(0)| to be bounded (e^(−2π²u_N)≥e^(−2π²C)). Pass to T_1(0)→a∈C. The exact integrating factor and Doob L² estimate give a uniform O_P(1) bound on sup_{v≤C}|T_1(v)|, including v after u_N by continuing the original process. Set V_2=T_2/N. Its SDE is
dV_2=−4π² V_2 du−(4π²/N²)T_1² du+N^−1 dM_2.
The last martingale has total complex bracket ≤16π² C/N². Thus uniformly for 0≤v≤C,
V_2(v)=e^(−4π²v)V_2(0)+o_P(1).
Terminal tightness of |T_2(u_N)| implies V_2(u_N)→0 in probability, hence V_2(0)→0 deterministically and sup_{v≤C}|V_2(v)|→0 in probability.

For the centered T_1(u_N), the integrating factor gives the complex stochastic integral of e^(−2π²(u_N−v))dM_1(v) over [0,u_N]. Its mixed bracket with the conjugate is 1−e^(−4π²u_N), and its complex self-bracket is
−4π² ∫₀^{u_N} e^(−4π²(u_N−v)) V_2(v) dv →0 in probability.
These brackets are uniformly bounded, since |V_2|≤1. For completeness, for each real linear combination of real and imaginary parts, write the resulting continuous martingale X with bracket A≤C', convergent in probability to a deterministic variance A_*. The complex exponential exp(iX+A/2) is a true mean-one martingale (bounded modulus e^{C'/2}). Replacing its factor exp(A/2) by exp(A_*/2) in expectation costs o(1) by bounded convergence in probability. Hence E e^{iX}→e^{−A_*/2}; the joint limit follows by Cramér-Wold. It is therefore a circular complex Gaussian with variance v=1−e^(−4π²u) (degenerate at u=0). The unrotated T_1 limit is e^(−2π²u)a+√v Z. Any common rotation preserves its radial distribution, so TV→0 would force that radial law to equal |Z|.

This is impossible for finite u. With b=e^(−4π²u)|a|² and v=1−e^(−4π²u), equality of the radial laws would require equality of their second and fourth moments. The Gaussian identities give E|mean+√v Z|²=b+v and E|mean+√v Z|⁴=b²+4bv+2v². Matching the Rayleigh moments 1,2 first forces b=1−v>0, after which the fourth is 2−b²<2. The contradiction uses moments of the *explicit limiting laws*, not unjustified uniform integrability of the original near-TV sequence.

## 3. Sufficiency for an optimally chosen deterministic source, all rotations unnecessary

This is not a worst-case mixing-time result for arbitrary deterministic input. For u_N→∞, the class heat operator on L²(Q_N) is selfadjoint and diagonal in irreducible unitary characters χ_λ, λ_1≥⋯≥λ_N integers. The heat eigenvalue is exp(−2π²u C_λ/N) with
C_λ=∑_{j=1}^N [λ_j²+(N+1−2j)λ_j].
This is the standard radial Casimir formula; it follows directly by conjugating the circular Dyson generator by the alternating filled fermionic sea (Vandermonde) on a Weyl alcove. Explicitly, on full angular torus θ the generator in u-time is (2π²/N)(∑∂_j²+∑_{i≠j}cot((θ_i−θ_j)/2)∂_i) after including the factor in the gradient of log squared Vandermonde (equivalently the drift term in §1); the Weyl alternant with frequencies λ_j+(N+1)/2−j has kinetic difference C_λ above the filled sea. The Weyl character formula expresses its ratio to the filled alternant as χ_λ. Orthogonality under Haar and completeness follow also by the alternant Fourier basis, with the half-integer shift for even N. This derivation avoids any large-N heat kernel asymptotic.

With p_u(x,y) the class transition density relative to Q_N, orthonormal spectral expansion and Parseval give
E_{x∼Q_N} χ²(p_u(x,·)||Q_N)=∑_{λ≠0} exp(−4π²u C_λ/N).             (1)
For any u>0 the sum is finite for fixed N; the estimate below supplies uniform control as u→∞. Equivalently (1) is the squared Hilbert-Schmidt norm of the mean-zero class heat kernel. The entire statement concerns spectra; no dimension factor of irreducible representations is inserted into the class-function heat trace, as opposed to the full group heat trace.

Let k_i=λ_i−λ_{i+1}∈N₀ for 1≤i<N and m=λ_N∈Z. Then
∑_j (N+1−2j)λ_j=∑_{i=1}^{N−1} i(N−i) k_i,
and by Jensen (1/N)∑λ_j² ≥ (m+b(k))², b(k)=N^−1∑ i k_i.
Since i(N−i)/N≥min(i,N−i)/2, we have
C_λ/N ≥ (m+b(k))² + (1/2)∑_{i=1}^{N−1} min(i,N−i) k_i.
For all u≥1, the uniformly translated Gaussian lattice sum ∑_{m∈Z}exp(−4π²u(m+b)²) is bounded by an absolute C_0 (choose nearest integer and sum tails). For k=0 the nontrivial m-family contribution tends to zero as u→∞ independently of N. For all k≠0, geometric summation yields the upper bound
C_0 [ ∏_{j≥1}(1−exp(−2π²u j))^{−2} − 1 ],
which tends to zero as u→∞ (log product bounded by a convergent geometric tail). There are at most two indices i with min(i,N−i)=j, giving the exponent −2 in the product. Thus the right side of (1) tends to zero uniformly in N as u→∞.

There is also a single explicit deterministic source for every N, without the averaging argument: the evenly spaced clock z_j=exp(2π i j/N). In the Weyl character formula its numerator is det(z_j^{λ_i+N−i}) and its denominator det(z_j^{N−i}). If there is a repeated residue λ_i+N−i mod N, the numerator has two equal rows and vanishes. Otherwise the residues are all distinct, and the numerator is a row permutation of the same Fourier matrix as the denominator (negative frequencies cause no problem modulo N). Hence |χ_λ(clock)|≤1 for every λ, exactly. The spectral expansion gives

χ²(p_u(clock,·)||Q_N)=∑_{λ≠0}|χ_λ(clock)|² exp(−4π²u C_λ/N),

bounded by (1). The full-TV upper estimate is therefore attained by the clock if u_N→∞. For a Haar-distributed draw of x_N the same convergence holds in probability by (1) and Markov. TV ≤(1/2)√χ², and an independent uniform common rotation is a Markov contraction preserving Q_N, so the same deterministic-source existence holds under that rotation. This is deliberately not a bound for an arbitrary source such as the frozen BGS unitary.

For the explicit clock the unrotated exponential rate is uniform in N once u≥1. Every nontrivial λ has C_λ≥N: if k=0, this is Nm²≥N; otherwise the linear term contributes at least N−1 and the integer-square term at least one. The uniform heat trace at u=1 therefore yields χ²≤C exp(−4π²u), and TV≤C' exp(−2π²u). Conversely the determinant is the character of λ=(1,…,1), of modulus one and Casimir N. Its initial value has modulus one, while its Haar mean is zero, so TV≥(1/2)exp(−2π²u). This lower statement is for the unrotated law only. Under an independent uniform common rotation the characters of nonzero charge ∑λ_i vanish. The remaining nontrivial charge-zero λ has both a positive and a negative entry, hence ∑k_i≥2 and ∑λ_j²≥2, so C_λ≥2N. The independently rotated clock then satisfies TV≤C' exp(−4π²u), by the same upper argument. This exponent is also sharp for that *independent uniform rotation*. Let χ=|T_1|²−1 be the adjoint character of charge zero and Casimir 2N (N≥2); χ(clock)=−1. For the rotated clock density f relative to Haar, ∫(f−1)χ=−α with α=exp(−4π²u), while the established χ² bound gives ||f−1||₂≤Cα. The Haar fourth moment of χ is uniformly bounded, using the exact Haar trace eighth moment for N≥4 and the finite N<4 cases. Thus a fixed large truncation χ_K=clip(χ,−K,K) has ||χ−χ_K||₂≤1/(2C) uniformly N. Cauchy-Schwarz yields |∫(f−1)χ_K|≥α/2, so TV≥α/(4K). No matching exponential rate for sample-dependent adaptive rotation is claimed.

**Conclusion.** The scale t/N→∞ is both necessary for all deterministic initial choices (even with adaptive common rotation) and sufficient already for the explicit equally spaced deterministic clock. This strictly differs from the earlier log-time extensive entropy lower bound and from local weak Sine₂ at fixed age. The exact lower argument uses low global Fourier modes, so it cannot be repurposed as a disproof of native microscopic universality. No result here evaluates the signed Half sector or J₂.
