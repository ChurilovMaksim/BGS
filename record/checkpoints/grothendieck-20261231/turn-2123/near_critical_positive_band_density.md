# Near-critical positive joint Fourier density: saturation without an SOS hypothesis

Source: independent continuation of supplied manuscript §§54–56, audited by two workers. This note uses the infinite-line characterization (54.1)+(54.2) ⇔ Sine₂ proved there. It is not a result about the frozen BGS spectral density without verification of the finite hypotheses.

Let N→∞ and d_N/N→1. Let P_N be an arbitrary symmetric nonnegative probability density on (R/NZ)^N of Laurent degree at most d_N−1 separately in every coordinate, in the basis e^{2πix/N}. Average uniformly over one common translation to make the law stationary; this preserves the band. Denote by ρ₂,N the factorial pair density and D_N=ρ₂,N(0,0). Assume D_N→0. Then the periodically unfolded point process with its uniform origin converges weakly to Sine₂, and its second local moments converge. If P_N vanishes on all coincidence diagonals for every N, all local moments converge, with bounded linear exponential moments for fixed compact counts. No determinantal, fermionic sum-of-squares, or factorization assumption is made.

## 1. Conditional band and contact estimate

In the Campbell measure delete the entire periodic fiber of the chosen label (not just one alias), obtaining C*_N(dx,dη). Conditional root periodized density p_η is a nonnegative trigonometric polynomial of band [−(d_N−1)/N,(d_N−1)/N]; condition on the other N−1 labels, then forget their order by symmetry. Weight w=(1+x²)^−1 and disintegrate w C*_N, yielding p_η dx M_N(dη), ∫w p=1, M_N total π from intensity one. A fixed smooth χ with Fourier transform identically 1 on [−3/2,3/2] and supported in [−2,2] gives p=χ*p for large N. Integrating by parts twice gives

    |p^{(j)}(x)| ≤ C(1+x²)(1+j)^2(4π)^j.

Uniformly on a fixed enlarged compact interval, positivity and a C² bound imply |p'(y)|≤C_I √p(y) (take a Taylor step in the descending direction of length proportional to |p'|, with a large enough uniform constant), then p(x)≤2p(y)+C_I s² at |x−y|≤s. Assign every x∈I at distance ≤s from η to a nearest y∈η. Therefore

    ∫_{I,dist(x,η)≤s} p(x) dx ≤ 4s Σ_{y∈η∩I_s} p(y) + C_I |I| s².

Integrating over M_N, the sum on the right equals ∫_{I_s}ρ₂,N(y,y)dy=D_N |I_s|, directly by conditioning on N−1 labels and evaluating the continuous polynomial density at their coordinates. Thus for I=[0,1] the expected number b_N(s) of marked points with any distinct label within s is O(s D_N+s²), uniformly. For s<N/2 the alias deletion does not change this count. Consequently

    E(ξ_N([0,a))−1)_+ ≤ a b_N(a) ≤ C(a²D_N+a³).

Tightness follows from mean intensity one. In any weak subsequential limit no intensity is lost: the probability of nonempty small interval at continuity endpoints is at least a−C a³; expected count ≤a by Fatou, and stationarity followed by a↓0 implies intensity one. Hence first-count uniform integrability on compact intervals.

## 2. Critical band in the limit

For compact root probes and local continuous environmental probes, C*_N agrees with ordinary reduced Campbell C_N on those supports once N exceeds their combined diameters. For Schwartz root probes the tails are bounded by their L¹ tails using intensity one. For root probe g with Fourier support compact and separated from [−1,1], the exact integral against C*_N is zero for large N. Weak convergence and first-count uniform integrability permit passage to all such tests (choose ordinary local continuous multiplicative tests for environment). The limit therefore satisfies the exact one-removed-particle Campbell band (54.2), and the previous excess bound gives (54.1). The independently audited §§54–56 of the relay yield Sine₂.

## 3. Pair moments even with contact defect

Any exact positive finite quadrature μ on the length-N circle matching Lebesgue Fourier modes |m|<d_N allows positive joint P_N to be transferred to μ^{⊗N} by integrating coordinates successively. On grid atom z weight w_z, B_z occupancy: E B_z=w_z, E(B_z)_2=w_z² D_N; distinct z,y have E B_z B_y=w_z w_y f_N(z−y), where f_N(t)=ρ₂,N(t,0).

Use the finite Toeplitz construction of §55.2 at d=d_N: prescribe any two distinct x,y, v(z)=d^{-1/2}(e^{2πir z/N})_{r=0}^{d−1}, V=[v(x),v(y)], t=||V*V||^{-1}≥1/2. The residual I−tVV* is PSD singular Toeplitz, with a positive Vandermonde decomposition. This follows by representing it as Gram vectors, extending their one-step isometry to a unitary, and applying its spectral decomposition. Add back prescribed weights and scale all weights by N/d. The resulting exact quadrature has w_x,w_y≥N/(2d). By Cauchy–Schwarz,

    f_N(x−y) ≤ √[(1/w_x+D_N)(1/w_y+D_N)] ≤ 2d/N+D_N.

The bound extends to the diagonal by continuity. Since f_N is bandlimited, convolution with χ yields uniformly bounded derivatives. Every subsequence has a locally uniform sublimit f of band [−1,1]. On the equally spaced d-grid with atom weights a=N/d, Var B=a+a²(D_N−1). Hence |f_N(ma)−1|≤a^{-1}−1+D_N for nonzero m mod d. In the limit f(m)=1 for each fixed nonzero integer, and f(0)=0. Weak Sine₂ already proved, so Fatou against nonnegative compact tests of pairs gives f≥1−S², where S(t)=sin πt/(πt).

The bounded nonnegative function h=f−1+S² has band [−1,1] and double zeros at every integer. Periodize hhat and t hhat on the frequency circle; their Fourier coefficients vanish, implying on (0,1) that A+B=0 and t A+(t−1)B=0 for A=hhat(t), B=hhat(t−1). Thus support ⊂{−1,0,1}; boundedness excludes derivatives of deltas, and the double zero at 0 gives h=c sin²πt with c≥0. The stationary covariance spectral measure is min(1,|t|)dt+cδ₀/2−c(δ₁+δ_{−1})/4. It must be positive (passing the covariance form from the finite laws using the uniform pair bound and Schwartz tails). Hence c=0. This proves locally uniform pair convergence, compact second-count moment convergence and UI₂, and integrable-weight pair convergence by the uniform bound. This conclusion needs no higher moment premise.

## 4. Strong result with exact diagonal zeros and finite rigidity

If the exact diagonal zeros hold, p(y)=p'(y)=0 at all remaining particles. For any fixed bounded I and m distinct η points inside, repeated-zero interpolation gives p(x)≤C_I(1+2m)^2 (C|I|)^{2m}/(2m)! at x∈I. Campbell disintegration and M total π imply the same factorial-decay bound times |I| for E[Z 1_{Z≥m+1}], Z=ξ_N(I). For N>|I| there are no aliases in I. This proves the claimed all-order and exponential moment control.

Exact degree d−1=N−1 has stronger finite rigidity: multiply P_N by ∏z_i^{N−1}, z_i=e^{2πix_i/N}. The resulting polynomial vanishes on z_i=z_j, as does its derivative in z_i by nonnegativity and the double zero. The torus restriction is Zariski dense in that diagonal. Thus (z_i−z_j)² divides for every pair. Distinct factors are nonassociated irreducibles, so the product Δ² divides. Per-variable degree 2(N−1) is saturated, and the quotient is constant. On the torus this is exactly a constant times |Δ|² (normalized CUE). For d>N the residual after division is a nonnegative Laurent polynomial of excess degree d−N, not assumed a sum of squares.

## 5. Adverse examples and scope

Fixed wider band b>1: thin Sine of base density b independently to intensity one. It has level repulsion and widened Campbell band but is not Sine₂ of density one.

Contact-only cannot imply all higher moments. Put w_N(x)=N^{-2}|Σ_{k=0}^{N−1}e^{2πikx/N}|², a normalized probability density on circle length N. Choose a uniform center and then N iid points of density w_N relative to that center. Contact density D=(N−1)∫w_N²=(N−1)(2+N^{-2})/3. Mix this with CUE with rare-branch probability ε_N=N^{-3/2}. Then D_mix=O(N^{-1/2})→0, but on a fixed local interval, center within a suitable subinterval has probability comparable to N^{-1}, and conditional local occupation is Θ(N), so cubic factorial moment ≥c ε_N N²→∞. All degrees remain ≤N−1. This preserves the weak/pair theorem, not all orders.

These are general finite-to-infinite results; the actual deterministic quantum eigenangle process is singular at finite N. A construction of an approximating positive critical-band joint density with contact defect tending to zero that preserves its local law would be a substantive new native step. No such construction has been established here.
