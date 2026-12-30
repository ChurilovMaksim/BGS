# True real unitary noise: per-eigenstate centered transport and the native unbounded canonical energy

**Direct dependencies and exact scope.** Use the actual literal Gaussian frame, U, L=floor(c log N) and k_j of the asynchronous Gabor source SHA 9890da4f6352a40379df326386f23fc14b9162be919faa04a6bf831b836ea903, and the same real static Hermitian perturbation X=sum_x xi_x E_x, W_s=exp(isX)U, s²=lambda/N as in the unitary transport source SHA 834e87bfe9fd05fc01c8cdb8945fc08d7d32092a8c3d755043c78495fefea474. Crucially use the **all-initial-label** coherent-return estimate sum_{j=1}^L sup_x |<g_x,U^j g_x>| <= C from the logarithmic packet proof in the first source (geometric series in (2), and L N^-nu=o(1)). A bound just on the averaged k_j would not establish (2) below. TRACE1419 gives the native canonical clock kernel's first two derivative decay estimates; we provide the short derivation below. No imported noncommutative Gaussian norm theorem, simple-spectrum assumption, sorting-concentration or independent endpoint noise.

Let n_b be the number of unperturbed eigenphases in each of N half-open unit bins on the unfolded circle of length N, and C_N=N^-1 sum_b n_b² >=1. This is a deterministic measured parameter of the original closed system. Let V_can(S)=N^-2 sum_m w(m/N)|Tr S^m|² for the original fixed native squared tent w(t)=16(1-4|t-3/2|)_+². For lambda>=0 with lambda=o(L), the following bounds hold in absolute, not fractional, normalization:
```
|E V_can(W_s)-V_can(U)| <= C (lambda/L) C_N ,
E |V_can(W_s)-V_can(U)| <= C [(lambda/L) C_N + sqrt((lambda/L) C_N)] .           (1)
```
Constants are uniform once lambda<=L for sufficiently large N. Thus if lambda C_N=o(log N), the true *real unitary* static noise preserves the whole unbounded canonical observable in annealed mean and in L1. In particular at fixed nonzero intensity C_N=o(log N) suffices; not even a bounded second count moment, much less its uniform integrability or a third moment, is required. There is NO assertion that this unmarked microscopic crowding condition is presently proved for the literal fixed map. The theorem includes unconditional quantitative error limits relative to the actual C_N. It does not evaluate V_can, imply Sine_2, or turn the noise into a Dyson ensemble. The earlier holomorphic model needs no crowding but is not unitary. This proof uses genuine Gabor-noise structure not covered by a deterministic RMS displacement theorem on arbitrary matched arrays (compare TRACE1980/1984).

## 1. Smoothing a *static* generator by a near-identity change of spectral basis

Put T(A)=U A U*, Y=L^-1 sum_{j=0}^{L-1} T^j X and Z=L^-1 sum_{j=0}^{L-2}(L-1-j)T^j X, with empty sum zero. Exact finite telescoping gives X-Y=(I-T)Z and ||Z||<=L||X|| in the operator norm. The spectrum of W_s equals that of
   W=e^(-isZ)e^(isX)U e^(isZ)=e^(-isZ)e^(isX)e^(isT(Z))U .
The product to the left of U has first variation iY at s=0. For every real s, its operator norm second derivative is at most (2||Z||+||X||)^2: all differentiated terms have only Hermitian insertions in products of unitaries; the multinomial bound follows. The exponential e^(isY) obeys the corresponding bound since ||Y||<=||X||. Integration with Taylor remainder gives
   ||W-e^(isY)U|| + ||W-(I+isY)U|| <= C s² L² ||X||² .                    (2a)
There is no requirement that sL||X|| be small to derive this inequality.

Let A_x=L^-1 sum_{j=0}^{L-1} T^j E_x. These are positive, sum_x A_x=I, and Y=sum_x xi_x A_x. For each x, the Gram matrix of the L unit vectors U^j g_x has diagonal one, and every row and column has off-diagonal absolute sum at most 2 sum_{j=1}^{L} sup_x |<g_x,U^j g_x>|. The norm is thus at most C, uniformly, by Schur. The synthesis matrix has the same squared norm as its Gram, proving A_x<=C/(NL) I. By functional calculus A_x²<=C A_x/(NL). Consequently
   E Y=0,    E Y²=sum_x A_x² <= C/(NL) I .                                  (2)
This is a variance operator bound in *every* direction, not merely a trace estimate divided by N. For the original separate generator, sum E_x²=I/N and E Tr X⁴<=3/N: Wick's two adjacent pairings each sum to Tr[(I/N)^2]=1/N. The crossed sum is at most 1/N as well by |Tr(ABAB)|<=Tr(A²B²) on Hermitian A,B via Hilbert-Schmidt Cauchy-Schwarz, then summing. Therefore E||X||^4<=3/N and E||X||²<=sqrt(3/N). Higher Gaussian moment machinery is unnecessary.

## 2. A uniformly centered spectral transition out of *each* true source state

Choose any eigenbasis ψ_i of U, eigenphases θ_i; for each realization choose an eigenbasis φ_j of the conjugate W with eigenphases α_j, counted with multiplicity (one may instead sum by spectral projections to avoid any measurable choice within tied eigenspaces). The joint spectral weights B_ij=|<ψ_i,φ_j>|² form a doubly stochastic matrix in each realization. Let d_ij be the signed shortest lifted displacement from θ_i to α_j multiplied by N/(2π), so |d_ij|<=N/2, with a fixed choice at the antipode. For z on the unit circle, principal |arg z|<=(π/2)|z-1|. The exact spectral identity
   sum_j B_ij |e^(iα_j)-e^(iθ_i)|² = ||(W-U)ψ_i||²
and (2a) give a uniform bound, since ||(e^(isY)-I)ψ_i||<=s||Yψ_i||. Namely
   sup_i E sum_j B_ij d_ij² <= eta² := C [lambda/L + lambda² L⁴/N].          (3)
In the error term, N² s⁴ L⁴ E||X||⁴ <=3 lambda² L⁴/N. This uses a distinct coupling from any path-ordered bijection of eigenphases; no assumption on matching the two couplings is made.

The spectral identity for its *signed first Fourier character* is
   sum_j B_ij [exp(2π i d_ij/N)-1] = e^(-iθ_i)<ψ_i,(W-U)ψ_i>.
By (2a) and E Y=0 the right side is bounded in absolute value AFTER expectation by C s² L² E||X||². On [-π,π] the bound |v-sin(v)|<=C v² follows from Taylor and compactness (with either value at the antipode). Taking imaginary parts thus gives
   sup_i |E sum_j B_ij d_ij| <= beta := C [lambda L²/sqrt(N) + eta²/N].    (4)
When lambda<=L, beta+eta²<=C lambda/L for large N, including arbitrarily small lambda (zero gives equality). This centering of the signed microscopic transfer, rather than a bound on the unsigned first moment alone, provides the full factor lambda/L in the annealed bias.

## 3. Absolute canonical bias with a single initial quadratic bin count

Write z_i=Nθ_i/(2π) modulo N, z'_j=Nα_j/(2π) modulo N, and ρ(v) for geodesic distance to 0 on this circle. Put K(v)=N^-1 sum_m w(m/N)e^(2π imv/N). Its periodic derivatives up to j=2 satisfy |K^(j)(v)|<=C(1+ρ(v))^-2. Indeed the trivial estimates bound each by a constant; the compact functions t^j w(t) have first derivative of bounded variation (including corner jumps), hence the sum of absolute second differences of their N-grid samples is O(N^-1) by integrating differences of their first derivatives. Two discrete summations by parts and |1-exp(2π iv/N)|>=c ρ(v)/N yield the decay. This is the unfolded form of the TRACE1419 estimate. We have exactly V_can(U)=N^-1 sum_{i,k} K(z_i-z_k), which is real, and the analogous formula for W.

For each pair i,k let t=z_i-z_k, r=ρ(t). In a fixed realization use the **product kernel** B_ij B_kl, j,l ranging freely with multiplicity. Its two marginals are the corresponding rows even when i=k; no stochastic assumption about independent eigenstates or marks is needed. Under this conditional probability put h=d_ij-d_kl. By (3),(4) after expectation, E h²<=4 eta² and |E h|<=2 beta. The change in the kernel is K(t+h)-K(t) by periodicity. If r<=2, bounded second derivative gives an expected Taylor error <=C eta². For r>2 and |h|<=r/2 the whole real segment t to t+h stays at circular distance >=r/2 from zero, hence the expected Taylor error there is <= C eta²/(1+r)². On |h|>r/2 the absolute contribution of the two undifferentiated kernels is <= C Pr(|h|>r/2)<=C eta²/r², and the subtracted first-order term there is <=C (1+r)^-2 E[|h| 1_{|h|>r/2}] <= C eta²/r³. The full linear expectation has modulus <=C beta/(1+r)². Uniformly for every source pair this proves
   |E sum_{j,l} B_ij B_kl [K(z'_j-z'_l)-K(z_i-z_k)]| <= C(eta²+beta)/(1+r)². (5)
Column sums exactly one give the actual energy difference on summation of its left signed expressions, not a weighted surrogate. For points in unit bins b,c the envelope is at most C(1+dist_cyclic(b,c))^-2. Summing by cyclic offsets and using sum_b n_b n_{b+h}<=sum_b n_b² proves N^-1 sum_{i,k}(1+ρ(z_i-z_k))^-2 <= C C_N. In particular 0<=V_can(U)<=C C_N. Inequality (5) now yields the first assertion of (1). The same proof applies to any fixed real nonnegative compact Heisenberg-band weight for which t^j w has derivative of bounded variation for j=0,1,2. Positivity is only used in the next paragraph.

Finally let f be the complex vector of the true random weighted traces (components sqrt(w(m/N)) Tr W_s^m/N). The integrated trace-variance theorem at exact SHA 834e87bf gives S=E||f-Ef||²<=C lambda/L for lambda<=L, since s² L³=o(1). Since E||f||²=E V_can(W_s)<=C C_N, elementary expansion about its deterministic mean vector gives
   E |V_can(W_s)-E V_can(W_s)| <= 2 ||Ef|| sqrt(S)+2S
                               <= C sqrt(C_N lambda/L)+C lambda/L .
Combine with the bias estimate and C_N>=1 for the second assertion of (1). This transfers the genuinely signed same-shore effects in *mean* under the stated source-size condition; the variance estimate alone could not supply it.

**Limits and controls.** A quantitative slowly splitting q-cluster comparator on the same tower has C_N of order N/q, q comparable to log N, and can have divergent real annealed mean drift even with the two-center short-time dispersive input and a simple spectrum (source SHA ce7e6a52caf267b348048be6b7058c4d3e766fdc6d68671fa32af02a542d5dbe). It does not satisfy this source condition at the demonstrated lambda, and this result does not prove that condition necessary. Conditions on actual smooth-observable QE or at fixed classical clocks need not bound microscopic unmarked C_N. No bootstrap using the target band's V_can alone: its kernel oscillates and does not dominate a positive near-diagonal count.
