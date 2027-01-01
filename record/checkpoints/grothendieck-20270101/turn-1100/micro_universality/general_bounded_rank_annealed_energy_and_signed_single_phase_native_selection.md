# Bounded-rank mean energy plus SIGNED annealed single-phase stationarity selects every pin, including the canonical pair statistic

**General candidate, with an explicit native interface.** For a bounded number of fixed physical phase parameters with uniformly bounded total port rank, assume only one **mean** microscopic Abel trace-energy bound and **signed annealed** asymptotic stationarity under one genuine fixed nonidentity Haar rank-one reflection, tested by all products of positive ratios at one fixed pair of interior radii. Then every pin converges uniformly to Sine₂; every pin also has its complete unheated two-point correlation convergence and original canonical squared-tent energy limit. In the native BGS family when the exact TRACE2279 decomposition is used at the literal pin, the consequence is J₂→−4/3. No separate density detector, escaped-gauge test, mean **absolute** phase residual or control of arbitrarily small gaps is needed under this stronger one-width energy hypothesis. Neither actual native mean energy nor actual native signed annealed rank-one stationarity is established here.

This combines exact BGS-publications snapshot 2ea30e24d7c2795061d1abf4c785f4fce9c734a5, article 25b (18b) `papers/25b-uniform-spectral-pin-transfer/paper.pdf` Git blob 4162881446c455ca2e3c5556268188633f71ff20, SHA256 132bcec1034ee3b2ce48753f688b3ea485ae4feec81c7a61c96eabc02e6e992e, Theorem 9.1 pp17–19 and exact rank-one metric (5.4) p10; maintained TRACE2412; and the new single-phase beta-two invariance and Palm Huber dissipation theorem. The novel combination is the SIGNED ensemble residual with one phase and a full uniform-pinned conclusion, including ordinary pair UI, and a sharper finite mean-energy transfer. The prior 18b circular Gibbs selection uses a mean ABSOLUTE Gibbs residual and does not prove the new fixed-phase mechanism.

## 1. Exact phase metric and sharpened arbitrary bounded-rank mean-energy transfer

For unitaries U,V of dimension N let p_m(U)=Tr U^m and use the microscopic Abel convention of publication 25b,

    L_N(U;a)=N^−1 Σ_{m≥1} e^(−am/N) |p_m(U)|²/m, a>0.

If V=(I+(e^(iφ)−1) vv*)U, normalized v, 0≤φ≤2π, then publication 25b equation (5.4) gives the exact all-clock distance

    Σ_{m≥1}|p_m(V)−p_m(U)|²/m² = φ(2π−φ)/2.                         (1)

Here is an elementary alternative proof also covering multiplicities and noncyclic v by continuity. First take simple U with all spectral weights of v positive. The real cotangent secular equation for V supplies one new eigenphase in every cyclic old gap, with the lift y_j(φ) starting at the left endpoint x_j as φ↑ from zero and tending to the right endpoint x_{j+1} as φ↑2π. All turns are measured modulo one. Consequently the oriented half-open arcs [x_j,y_j(φ)) are disjoint up to endpoints; define their indicator f on the unit turn circle. Its mean q=Σ_j(y_j−x_j) is continuous in φ from zero, and equality of the determinants gives exp(2πiq)=exp(iφ). Thus q=φ/(2π) exactly. The distributional circle derivative of f is Σ_j(δ_{x_j}−δ_{y_j}), so for nonzero integer m its Fourier coefficients obey 2πim f_hat(m)=overline[p_m(U)−p_m(V)]. By Parseval and reality of f,

    Σ_{m≥1}|p_m(U)−p_m(V)|²/m²=2π² Var_circle f=2π² q(1−q),

which is (1). For arbitrary U and v approximate by simple spectra with strictly positive weights, use continuity of each power trace and dominated convergence with finite-N bound 4N²/m². End phases have equality zero. This derivation is not a priority claim for (1), which the pinned publication proves through composition by an inner function.

For arbitrary U,V with rank(V−U)≤R, diagonalize the unitary VU* on its nonidentity subspace into r≤R orthonormal one-dimensional eigenspaces of phases φ_i∈(0,2π). Factor it into these rank-one phases and telescope the Hardy vectors (p_m/m) in Hilbert norm. Therefore

    (Σ_{m≥1}|p_m(V)−p_m(U)|²/m²)^(1/2)
       ≤ Σ_{i=1}^r [φ_i(2π−φ_i)/2]^(1/2) ≤ π R/√2.                 (2)

No approximation to a common eigenbasis of U,V is asserted: the common eigenbasis is only that of their relative unitary VU*, whose factors are exactly applied. The multiplier sending the Hardy vector to the Abel vector is sqrt(m/N) e^(−am/(2N)), of max norm (ea)^−1/2. Hence

    |√L_N(U;a)−√L_N(V;a)| ≤ π R/√(2ea).                             (3)

This improves the 25b Theorem 9.1 triangle coefficient 2πR/√(6ea); its phase-specific refinement is the sum in (2) divided by sqrt(ea). It holds for all finite arrays, all repetitions and actual phase values. In particular for any parameter family with pairwise difference rank≤R and any parameter probability measure ν,

    sup_b √L_N(U_b;a) ≤ (∫ L_N(U_t;a)ν(dt))^(1/2)+πR/√(2ea).         (4)

The bound holds pointwise even if the maximizing pin has zero parameter measure. If instead ∫D_N(U_t)ν(dt)=O(N) for the ordinary discriminant deficit D_N=NlogN−log|Disc det(wI−U)| (∞ at nonsimple spectra), it implies the first term bounded. Indeed with r=e^(−a/N), trace expansion and |1−r e^(iθ)|²≥r|1−e^(iθ)|² give, for simple spectra,

    L_N(U;a) ≤ D_N(U)/N−log[N(1−r)]−(N−1) log r/2
              ≤ D_N(U)/N+C_a,

with C_a=|log a|+3a/2 sufficient. At nonsimple spectra the inequality remains true with ∞ on the right, and integration gives the claimed alternative. The mean condition has not been proved for the native fixed pin's actual phase family. Conversely mean energy bounded iff any one pin has bounded energy under (3); phase averaging cannot automatically manufacture the missing positive trace cap.

## 2. Exact one-width cap removes density and ordinary-pair obstacles

The maintained TRACE2412 source `native_subheisenberg_log_trace_cap_and_soft_energy_compactness.md`, SHA256 97277399310c444d8bc682711ce89776d7a64b898b28de5ce39a2f0348e0efa5, proves that a bounded L_N at any one fixed a is equivalent to its bounded soft energy (the difference is only the finite clock term −log(1−e^(−a))), and hence to a bounded fixed-fraction pre-Heisenberg positive trace prefix. Its positive count-tail theorem implies uniformly for any fixed R'>0,

    E C_(N,R')² log(2+C_(N,R')) ≤ C_(R',a,energy).                    (5)

It also proves that every stationary subsequential weak law is hyperuniform, with Var_P C_L=o(L) as L→∞. All these estimates are uniform over pins by (4). In particular local counts are uniformly integrable (including squares), every weak limit has intensity one, and its component density Λ is one almost surely: C_L/L→Λ a.s. by the stationary count ergodic theorem, while Var(C_L/L)=o(1/L) and E C_L/L=1 force convergence to one in probability. Exact intensity preservation and hyperuniformity hold for the averaged law too: (5) transfers to the mixture over the finite pin law, all spatial count means remain R', and the positive count-tail integral underlying TRACE2412 is linear in that finite law because variances are E C_L²−L² with common exact mean. Thus its bounded tail proof works unchanged for this random initial array independent of the origin.

Consequently for any deterministic U_N, a bounded one-width energy plus untagged asymptotic stationarity under one fixed Haar reflection φ by the TRACE2420 positive determining products, evaluated before and after true reflection at the same origin, suffices: for every weak subsequence the exact density-one fixed-phase rooted continuity passes the residual to P=R_φP; the new general single-phase Jacobi/Palm theorem identifies P=Sine₂. The uniform pair UI in (5) then supplies the actual ordinary two-point convergence and the canonical squared-tent V_N→8/3 limit via TRACE2412 and `native_discriminant_quantitative_canonical_pair_transfer.md` (SHA256 61c029a7e8d1e81a11f2971be31b71e6735a1ef573952ddcb44e1abb23504217, TRACE2411). At the literal BGS pin the prior TRACE2279 exact decomposition V_N=4+J₂+o(1) gives J₂→−4/3. This conclusion requires the genuine initial energy and stationarity estimates, not the energy of an arbitrary smoothed model.

## 3. SIGNED annealed rank-one stationarity suffices uniformly over finitely many physical pins

Fix q≤q_0 and a family of actual unitary phase-port products, for example

    U_N(b)=D_{q,N}(b_q) A_{q,N} ... D_{1,N}(b_1) A_{1,N} U_{0,N},
    D_{i,N}(b_i)=I+(exp(i b_i)−1)P_{i,N},

all A_{i,N} fixed unitaries, all P_{i,N} orthogonal projections with sum of ranks ≤ R fixed independent of N, and b∈(R/2πZ)^q product Haar measure ν. (A fixed total product can be absorbed into the zero pin; nonorthogonal subspaces and arbitrary product order are allowed.) The telescoping telescopic difference of any two pins has rank≤R. One can equivalently use pressure-independent finite orthogonal-port phase coordinates in the same model. Keep the actual common uniform origin, and let Ξ_N(b), Ξ'_N(b) be the actual pinned and genuine fixed-phase Haar rank-one-reflected spectrum at ONE prescribed φ∈(0,2π), with the fresh Haar direction independent of all pins and origin. Assume the mean energy condition of §1 at one width a_0, and, for one fixed pair b_*>a_*>0, all finite products F of the positive determinant-ratio field at rational shifts and positive integer powers (TRACE2420),

     ∫ E[F_N(Ξ'_N(b))−F_N(Ξ_N(b))] ν(db) → 0.                      (S)

The residual is signed BEFORE parameter average. There is no need to test |E_origin,v[F'_N−F_N]| in this theorem, no tag, independent spectral origins, or varying phase.

Consider the annealed original law μ_N=∫ μ_N(b)ν(db) and any weak subsequence P. By §2 it has component density one and the exact fixed-phase weak continuity for arbitrary random finite spectra applies because the auxiliary Haar mark is independent; Ξ_N(b) is random only from parameters and root. Limits of the positive ratios are bounded local laws by their integrable inverse-square tails. Thus (S) yields P=R_φP by the countable positive determining products. The new one-phase Jacobi/Palm theorem implies P=Sine₂. Hence the annealed law μ_N→Sine₂. This argument is NOT available for an unmarked residual without density-one, because its escaped Hilbert level can remain correlated with the pin.

To transfer to all individual deterministic pins, let F be any bounded test of a finite rational interval count tuple. Changing just b_i by signed shortest circular difference δ rotates on a rank-r_i subspace, conjugated by the fixed factors to the left of D_i, with r_i=rank P_i. Factor this rotation into r_i rank-one rotations of phase δ. For each rank-one positive oriented phase δ∈[0,π], the oriented eigenphase motion from §1 has total turn displacement δ/(2π); negative δ follows by reversing the two matrices. If an interval of fixed unfolded length R' is shifted by one eigenvalue displacement d turns, the uniform-origin indicator has mismatch probability at most 2d, independently of R' as long R'<N. Summing over the eigenvalue matching and repeating the rank-one rotations yields for each such F with B intervals and ||F||∞≤1,

    |E_b F−E_t F| ≤ (2B/π) Σ_i r_i |b_i−t_i|_(2π).                 (6)

The same argument is valid in arbitrary eigenvalue multiplicities by limits at finite N: interval count expectations root-averaged are continuous in point positions because endpoints have zero Lebesgue measure. Bound (6) is uniform N and needs no independence of distinct phases.

All μ_N(b) are uniformly tight by unit mean local counts. Use a countable determining class of bounded rational count tests (it determines measures on the stationary locally finite point configurations and is continuous under weak convergence at every stationary law of finite expected intensity because deterministic interval endpoints have zero atoms). Ascoli's theorem on the compact q-torus and (6) give, along a further subsequence from any subsequence, continuous limits of these scalar tests simultaneously and hence a weakly continuous map b↦μ_∞(b) of stationary point laws. In detail the point-law limits at each b exist by uniform tightness, and any such subsequential limit has exactly the prescribed count-test values, so uniqueness and continuity follow from tightness. For any b_N→b the same test equicontinuity gives μ_N(b_N)⇒μ_∞(b). Bounded convergence of the tests under ν yields

    Sine₂ = ∫ μ_∞(b) ν(db).

Sine₂ is a translation-ergodic stationary point law (the sine projection process is mixing; equivalently factorization of local bounded count/Laplace tests over arbitrarily distant intervals follows from its decaying off-diagonal kernel). It is therefore an extreme point among stationary point laws, implying μ_∞(b)=Sine₂ for ν-a.e. b. Since ν has full support and the limiting map continuous, this equality holds for all b. This contradicts any subsequence with a bad moving pin, so the individual weak laws converge uniformly in all pins. This is the known finite-parameter compact pin transfer mechanism applied to the **new** signed annealed rank-one selection. The finite number of parameter variables is essential in this proof: equicontinuity in an increasing-dimensional phase torus need not provide uniform pin control. An arbitrary Haar random direction may be used for the independent rank-one reflection but must not be silently replaced by the port direction correlated with μ_N(b).

Finally (5) holds uniformly over pins. Applying the same TRACE2412 pair transfer to any sequence of moving pins shows uniform pair convergence and uniform canonical band energy V_N(b)→8/3. At the literal unchanged zero character pin the verified canonical J₂ conclusion follows as in §2. The signed stationarity condition (S) and one-width mean energy remain substantive open native inputs. In particular no claim that finite-rank phase annealing of the literal matrix makes (S) automatic: a rank-one perturbation along an already used phase direction is exactly stationary for its uniform phase, but such direction conditional on the outgoing spectrum is not a fresh independent Haar mark. That erroneous substitution fails already for a deterministic rigid clock.
