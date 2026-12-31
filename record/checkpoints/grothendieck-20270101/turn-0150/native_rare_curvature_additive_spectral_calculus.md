# Rare-spectrum additive functional calculus from a collective adjoint defect

**Scope.** An exact finite-dimensional quantitative lemma useful for actual rare curvature logarithms with a trace-norm cap. It removes the ordinary pair-sum ambiguity for nonlinear spectral clipping up to a controlled rare two-leg error (and has a better bound if the relevant triple rarity is controlled). It does not by itself give a high-rank curvature orbit covariance or a full near-survivor algebra inverse.

Let D=D* on dimension N, normalized norms \(\|\cdot\|_{p,N}\), and \(J(D)=D\otimes I+I\otimes D\) on physical two-copy space. Suppose \(\|D\|_{1,N}\le L\). Let \(f:\mathbb R\to\mathbb R\) be bounded C² with bounded first two derivatives and f(0)=0. For T>0, the scalar inequality

```math
|f((x+y)/T)-f(x/T)-f(y/T)|
 \le C_f\,\min(1,|x|/T)\min(1,|y|/T)\tag{1}
```

holds: for both arguments small use the mixed derivative integral; for one small use the first derivative twice and f(0)=0; for both large use the bound of f. Diagonalizing the selfadjoint D on the two tensor factors gives the exact normalized Hilbert--Schmidt estimate

```math
\|f(J(D)/T)-J(f(D/T))\|_{2,N²}
 \le C_f\left(\frac1N\sum_j\min(1,|d_j|/T)^2\right)
 \le C_f L/T.\tag{2}
```

The norm is the square root of the product double average; this is the essential two-leg rarity gain. No sign assumption or eigenvalue gap is made.

For any matrix X on the physical two-copy space, divided differences in the spectral basis of J(D) give

```math
\|[f(J(D)/T),X]\|_{2,N²}\le
 \frac{\|f'\|_\infty}{T}\,\|[J(D),X]\|_{2,N²}.
```

Combining with (2) yields the genuinely additive nonlinear spectral clip bound for bounded-op test operators,

```math
\boxed{\|[J(f(D/T)),X]\|_{2,N²}
 \le \frac{C_f}{T}
 \big(\|[J(D),X]\|_{2,N²}+L\|X\|_{\rm op}\big).}\tag{3}
```

For arbitrary normalized-HS X the op-norm factor cannot simply be dropped. If instead both physical two-copy reduced densities of vectorized X are trace-norm close to \(I/N²\) (distance β), \(\|X\|_{2,N²}=1\), the two terms from the error in (2) are at most \(C_f(L/T+\sqrt\beta)\) since that error also has op norm ≤C_f. One-leg marginal flatness alone is not enough for this product rarity estimate.

For the literal rectangle curvature application, the actual real rectangle log D is already an observed additive marker: if the rectangle is near I in op norm and collective adjoint near-invariant defect is ε, the principal logarithm functional calculus gives commutator defect proportional to ε divided by the rectangle normalization. The independently studied actual rare positive mass has substantial spectral trace mass above a polynomial threshold T. If L is O(polylog N), choose smooth f supported in the positive large-eigenvalue range and/or clipping it to a bounded positive range. Equation (3) turns it into a rare additive spectral marker despite ambiguity of individual eigenvalue sums. Its rank is ≤LN/T up to fixed threshold constants by Markov. The error squared \(O((L/T)^2)\) is much smaller than the typical rare rank fraction O(L/T) when T grows polynomially and the marker retains corresponding mass. Curvature sign-indefiniteness does not invalidate (3).

## Exact refined triple-rarity variant

There is a useful variant when controlling additive clips in the four vectorized physical slots directly. Let four signed scalars x_i (two incoming negatives included) have sum S, and choose f odd, bounded Lipschitz, linear on [-1,1]. Then

```math
\left|\sum_{i=1}^{4} f(x_i/T)\right|²
\le C_f\left[
 |S/T|²+
 \sum_{i<j<k}\prod_{a\in\{i,j,k\}}\min(1,|x_a|/T)^2
 \right].\tag{4}
```

To prove it, if \(|S|\ge T/4\) use the boundedness of f. Otherwise, when all |x_i|≤T, linearity gives only the first term. If the largest absolute value exceeds T, the second largest is at least T/4 by the small sum condition (otherwise the other three cannot cancel a term >T). If the two largest terms have opposite signs, oddness and Lipschitz bound their f-sum by C(|S|+|x_3|+|x_4|)/T, and boundedness gives the minimum with a constant. If they have the same sign, one of the remaining terms must have magnitude at least a fixed multiple of T, so the triple term is already bounded below by a positive constant. In the first case the two largest min factors are bounded below and the residual is controlled by |S/T|² and the largest of the remaining squared clipped terms, giving (4).

By exact commuting-slot spectral calculus, (4) makes the additive clip defect on an arbitrary vectorized X depend on actual **triple** rare curvature coincidences, rather than a crude pair event. If transported rare spectral supports satisfy a quantitative monogamy or product-density estimate for triple coincidences, this can be much stronger than (3). Such an estimate is not asserted here. This variant was also independently identified in the phase investigation.

## Boundary

These are general finite operator inequalities, not a proof of spectral curvature trace-norm estimates or of actual transported-orbit effective rank. Even with genuine rare additive markers, constructing a sufficiently large positive covariance without adding independent ordinary deck translations remains the core native problem. The lemma is useful precisely because it separates the nonlinear one-particle spectral clip issue from that geometric/quantum orbit problem.
