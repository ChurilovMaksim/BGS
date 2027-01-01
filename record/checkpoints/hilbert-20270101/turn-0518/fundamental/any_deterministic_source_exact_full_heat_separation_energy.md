# An exact fixed-age separation criterion for the entire oriented unitary spectrum from every deterministic source, without a trace-growth assumption

Fix any physical time t>0, normalized by E B_t=e^{−t/2}I. The dimensions tend to infinity through odd N. Let x_N be arbitrary deterministic spectra, with arbitrary multiplicities and determinants, let P_N be the **entire actual spectrum** of B_t x_N, and let Q_N denote class Haar. Define the directly computable damped initial trace energy
```
 E_N(t) = Σ_{j≥1} e^{−jt}|Tr(x_N^j)|²/j.
```
Then the following are equivalent:
```
 E_N(t) → ∞   ⇔   TV(P_N,Q_N) → 1   ⇔   TV(P_N,P_t^{b_N}) → 1,                    (1)
```
where b_N is any rotated regular N-clock. These are oriented observations, with no phase erased. The criterion holds for **each fixed positive time and every deterministic dimension sequence**, not only a relation between suprema of times. No common exponential trace bound, trace-limit subsequence, spacing, or genericity is assumed. The Cameron–Martin energy in the infinite all-coordinate model has the same divergence criterion because 1/(1−e^{−jt}) is bounded between 1 and (1−e^{−t})⁻¹. The proof of divergence, however, uses the true finite matrix equation and does not transfer singularity from a conjectural surrogate. Conversely, on every class E_N(t)≤M the whole moving proper Gaussian plus determinant experiment actually approximates the true one in the common reference L² coupling of `critical_pressure_true_heat_full_moving_experiment.md`, uniformly with O_{M,t}(polylog(N)/N) error. In particular every bounded-energy subsequence has an explicitly nonvanishing overlap with both references. The equivalences hold for subsequential divergence as well by restricting sequences. The test in the proof is an oriented deterministic matched statistic or a modulus of one trace; the matched statistic generally **cannot** be used unchanged after an unknown common rotation. No conclusion about a local unheated law follows.

## 1. Bounded energy controls the complete row, without a presupposed pressure bound

Use the proof of the critical column theorem just cited, with a=e^{t/2}, q=e^{−t}, J=log_a N, K=floor((log N)^3). We verify precisely its inputs, since |p_j|≤Ca^j with a fixed C need not hold now. We have |p_j|≤min(N,√(Mj)a^j). For the mixed Mehler diagonal M_r of (2) there, log M_{q exp(2/log N)}=O_{M,t}(1): on j≤2J the extra tilt is bounded and the appropriate power sum is E_N(t), while for j>2J the N² cap gives a vanishing geometric tail. At r=a⁻¹ the logarithmic diagonal is O_{M,t}(1+N/√log N). Indeed split at j₀=floor(log_a(N/√log N)), comparable to J. Up to j₀ the logarithmic power sum is bounded by MΣ_{j≤j₀}a^j=O(N/√log N); above j₀ it is bounded by N²Σ_{j>j₀}a^{−j}/j=O(N/√log N). At r=q exp(2δt), split again at 2J: the first part costs O_M(N^{8δ}) by the weighted energy, and the remainder is O(N^{-2+8δ}) for δ small. Fix δ<1/12. Finally the Cauchy bound log|e_h|≤ηh+o(N) for any η>0 holds uniformly by |p_j|/N→0 at each fixed j and the dimension cap.

Thus the same exact conjugated Bernstein-column estimate kills all macroscopic heights exponentially (the o(N) cost for M_{a⁻¹} is sufficient). The intermediate region D>N/log²N with short height tends to zero faster than any power, using 8δ<1, and K<D≤N/log²N costs O(exp(−c log²N)). The low-block determinant-exact Johansson–Lambert coupling and stable fourth moments are unchanged. In particular, at this same fixed t the joint difference of the densities is O_{M,t}(polylog(N)/N) in L², their norms are uniformly bounded, and the comparison kernels in both directions are parameter independent on this class.

A probability density with squared norm ≤C against Haar has overlap at least 1/(4C) with Haar: its mass above 2C is at most 1/2 by Cauchy/Markov. The regular clock also has bounded input energy since p_j(b)=0 unless N divides j and |p_{hN}|=N. On the common coupling the two model laws (x and b) have determinant-circle densities with uniformly positive minima for fixed t, and equal Gaussian covariances. Their squared mean displacement in complex Gaussian units is bounded by 2(E_N(x)+E_N(b))/(1−e^{−t}). Thus their affinity is bounded below by a positive constant depending on M,t: use the Gaussian affinity e^{−A/4} times the determinant affinity. Hellinger continuity under the common L² error (or the kernels in both directions) implies that the true x and b laws are also bounded away from TV=1. This proves both nondetection directions by extracting a bounded-energy subsequence whenever E_N(t) does not tend to infinity.

## 2. A damped terminal coordinate system with only lower harmonics in the conjugate bracket

Set J=ceil(4 log N/t) in this section and σ_j=e^{−jt/2}p_j(x); the energy above J is o(1), uniformly: bound it by N²Σ_{j>J}e^{−jt}/j. Write E=Σ_{j≤J}|σ_j|²/j, B=max_{1≤j≤J}|σ_j|. For the actual trace process put
```
 Z_j(v)=e^{−j(t−v)/2} Tr[(B_v x)^j],   0≤v≤t.
```
In the standard unnormalized trace Itô equations the linear drift cancels **exactly** with this factor, while the factors on a split j=i+(j−i) multiply exactly. Thus
```
 Z_j(v)=σ_j+η_j(v)−(j/2N)∫₀ᵛ Σ_{1≤i<j} Z_i(s) Z_{j−i}(s) ds.
```
The continuous complex martingales η_j start at zero. From the true unitary Brownian Itô conjugate brackets, for j>k,
```
 d⟨η_j,conj η_j⟩ = j²e^{−j(t−v)}dv,
 d⟨η_j,conj η_k⟩ = (jk/N)e^{−k(t−v)} Z_{j−k}(v) dv.                             (2)
```
Use Hermitian symmetry for k>j. The diagonal integrals are ≤j. In particular coordinate suprema have tails ≤4 exp(−c u²/j) by the real exponential martingale applied to real and imaginary parts. The potentially large *sum* harmonic j+k from nonconjugate brackets is absent in computing the L² modulus of a complex linear test. No independent-noise substitution is involved.

Here is a stopping estimate also used below. On indices 1≤j≤k write B_k=max_{j≤k}|σ_j|, choose u>0, and let τ be the first time that max|Z_j| exceeds 2(B_k+u), or t if none. Up to τ every nonlinear drift term in absolute value is at most
```
 Δ = (2t k²/N)(B_k+u)².                                                            (3)
```
If Δ<(B_k+u)/2 and max_j sup|η_j|≤u, the threshold cannot be reached by continuity. Thus the probability of early stopping is ≤4k exp(−c u²/k). In statements about the terminal equality on its good event, no assumption on the actual path after a stopping failure is necessary.

## 3. Divergent energy is truly detectable

First suppose B≤N^{1/4}. Use k=J, u=log²N in (3). Failure probability tends to zero and Δ=O_t(J²(N^{1/4}+log²N)²/N)=o(1/√log J). Take d_j=conj σ_j/j. The matched observation F(Y)=Σ_{j≤J} d_j p_j(Y) starts at value E in damped coordinates. The stopped noise M=Σ d_j η_j(τ) has mean zero and
```
 E|M|² ≤ E + [2(B+u)/N] J(1+log J) E = (1+o(1))E.                               (4)
```
Indeed the diagonal bracket sum is at most Σ j|d_j|²=E. Each j>k integrated offdiagonal absolute value, before stopping, is at most 2(B+u)j/N since ∫₀ᵗ e^{−k(t−v)}dv≤1/k. Sum both directions and use (Σ|d_j|)²≤(1+log J)E. The absolute drift error in F on success is ≤Δ√((1+log J)E)=o(√E). If E→∞, the event Re F≥E/2 has probability tending to one under P_N, by (4). Under Haar its mean is zero, and exact Haar conjugate orthogonality for j≤J<N gives E_Q |F|²=Σ j|d_j|²=E, so its probability tends to zero. This also holds under true regular-clock heat because its squared Haar-density norm is uniformly bounded (part 1) and Haar-null events remain negligible by Cauchy–Schwarz. This is a true linear oriented test even if the energy lives entirely in growing frequencies.

Now suppose B>N^{1/4} and choose k realizing B, so B≤Ne^{−kt/2}. Along any subsequence on which k→∞, k² B/N≤k²e^{−kt/2}→0; the same conclusion holds when k stays bounded and B/N→0. Use the prefix through k, still B_k=B, and u=log²N. Then Δ/B=o(1), failure probability o(1), and the terminal |p_k(Y)|≥B(1−o(1)) with probability tending to one. The Haar second moment is k≤J, so the modulus event has negligible Haar and clock probability. Finally if k is bounded and B/N does not tend to zero, pass to a subsequence with k fixed, B/N bounded away from zero, and all p_j(x)/N for j≤k converging. Let j₀ be the least positive index with nonzero limiting moment. It exists since the kth is nonzero. Dividing the damped equations by N and using induction, the lower normalized coordinates tend uniformly in probability to zero on 0≤v≤t: their initial conditions vanish, their martingales divided by N vanish, and their drift is a finite sum of lower products. At j₀ the terminal normalized trace therefore tends in probability to its nonzero damped initial limit. Its modulus distinguishes again. The subsequence principle covers mixing between all these cases without assuming a rate for B or a stable maximizing k. In the large-B branch this last test remains valid under any common output rotation, whereas arbitrary rotations are **not** asserted in (1). Combining the conclusions proves (1).

In particular, for a specific deterministic family the precise positive-time obstruction in this oriented full-spectral experiment is the square-summability of its actual initial harmonics after damping, including accumulated modest modes, not just one large trace. The criterion does not evaluate that sum in an unknown arithmetic model and cannot be reversed into a microscopic zero-time universality theorem.
