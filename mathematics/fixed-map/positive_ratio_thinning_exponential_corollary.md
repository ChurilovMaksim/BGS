# Exact one-ratio Sine comparison identifies a Bernoulli thinning and forces uniform exponential count/void control

**31 December 2026.** This is an elementary but strong corollary of the exact one-ratio equality (16) proved conditionally in `small_reflection_stationarity_forces_dyson_positive_generator_and_sine_pair.md` SHA b066abe7d167eb88fe018185fb24530c83ddc21f072cb47f9568540c6ee81f48. It also applies independently whenever an intensity-one stationary process has that equality. The identity was noticed by the root during review. It does not impose a new moment assumption or infer prelimit pair uniform integrability.

For fixed B>0 define h_B(x)=B²/(B²+4π²x²)=(B/2)c_B(x), with c_B the unit-integral Cauchy kernel. Given a realization ξ, independently retain each particle label at x with probability h_B(x); denote the number retained by K_B. It is finite a.s. since E Σ h_B=B/2, by intensity one. In the exact positive ratio choose b+a=B and b−a=B√(1−s), 0<s<1. Then
\[
 e^{-g_{a,b}(x)}=\frac{B²(1-s)+4\pi²x²}{B²+4\pi²x²}=1-s h_B(x),\quad
 E(1-s)^{K_B}=E\prod_{x\in\Xi}(1-s h_B(x)).                           \tag{1}
\]
All products converge absolutely in the elementary infinite-product sense (Σ h_B finite), also for coincident labels. Equality of positive ratios for every a,b in the open region implies the PGF of K_B agrees on z∈(0,1) with that of the corresponding Sine₂ thinning. By holomorphic uniqueness of the generating function in the open disk, the entire integer-valued distribution agrees, not just finitely many moments.

The Sine factorial coefficients obey \(E(K_B)_m≤(\int h_B)^m=(B/2)^m\), by its determinantal correlation densities and Hadamard's inequality (unit diagonal of the positive-semidefinite sine kernel Gram). Thus for t≥0, expanding the nonnegative binomial series and using Tonelli,
\[
 E e^{t K_B}≤\exp[(e^t−1)B/2],\quad
 E e^{t(B/2)X_B}≤E e^{tK_B},\qquad X_B=\int c_B d\Xi,                \tag{2}
\]
where the second inequality is conditional Jensen given ξ. These hold exactly for the candidate P via the identified count law. In particular every fixed local count and every X_B has all finite exponential moments (use positive compact minimum of h_B), and Chernoff gives \(\Pr(X_B>2)≤e^{-cB}\) for a fixed c>0. The PGF equality also extends by this distribution equality to z≥1, giving exact equality for the one-ratio inverse specialization numerator height B√(1+s), denominator B, via E(1+s)^{K_B}. This uses the conditional product formula at z>1, justified by positive monotone products and equality of the finite PGF moments.

We also obtain an exponential void bound; no new Palm/ISDE claim is used elsewhere. For Sine₂ the thinned void probability is at most e^{-B/2}. One justification uses the standard DPP Fredholm determinant of the trace-class positive contraction with kernel \(\sqrt{h_B(x)}K_{Sine}(x,y)\sqrt{h_B(y)}\): its trace is B/2, eigenvalues in [0,1], so determinant of I minus it is bounded by the exponential of minus trace. This is the usual determinantal void identity; it can also be proved by the convergent factorial expansion. Transfer by (1). For length L, set B=εL with ε>0 sufficiently small fixed. On the event ξ([-L/2,L/2])=0 every retained candidate is outside this interval and
\[
 h_B(x)≤C\epsilon²h_L(x),\quad h_B(x)≤C\epsilon²<1/2\qquad (|x|≥L/2),
\]
by direct comparison of rational denominators. If also X_L≤2, then Σ h_B≤Cε² L and the conditional thinning void probability \(\prod(1-h_B)\) is ≥exp(−C'ε² L) by log(1-u)≥−2u on [0,1/2]. Since its unconditional probability is ≤exp(−εL/2), the probability of the two events is ≤exp(−(ε/2−C'ε²)L). Choose ε so the exponent coefficient is positive. Add the exceptional X_L>2 from (2) to get
\[
                         P(\Xi([-L/2,L/2])=0) ≤ C e^{-c' L}.           \tag{3}
\]
This is a property of the limiting stationary process under exact one-ratio matching, not an all-dimension finite native void bound. It strengthens the exact Sine pair law by a full thinned marginal and moment control, but does not claim that a single-ratio law alone determines all higher unthinned correlations. In particular the full general conditional Sine identification elsewhere comes from the commuting compact-gauge Trotter argument plus heat relaxation, not an unproved assertion about single-ratio completeness.
