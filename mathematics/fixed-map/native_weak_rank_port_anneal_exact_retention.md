# Exact weak rank-port phase annealing retains the literal fixed pin

**Registry:** BGS-TRACE-1954. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Scope.** Keep the exact literal one-body unitary U=U_N (any N≥3 is enough for the identities; the asymptotic specialization is N=41^n). The auxiliary products below change it by fresh random phase ports at each step. An exact retention law shows why weak rank-one randomization does not replace the physical Heisenberg-clock intensity by a Haar-marked answer. The formula leaves the actual pin itself unevaluated, and is not a new randomization hypothesis about the literal map.

## 1. Isotropic independent phase ports: exact scalar retention

Let P_t be an independent conjugation-invariant random orthogonal projector of deterministic rank r_t, 0≤r_t≤N (for example Haar-conjugate a fixed rank-r_t projector), and ζ_t an independent unit complex phase with mean μ_t. All choices at distinct dates are independent. Set
\[
 Z_t=I+(\zeta_t-1)P_t,\qquad
 Y_m=Z_m U\cdots Z_1 U,\quad p_m=\operatorname{Tr}U^m .
\]
Each Z_t is unitary; no change in literal U or its coupling is made inside this definition. Define
\[
 b_t=1-\frac{r_t}{N}(1-\mu_t),\qquad
 a_t=1-\frac{2r_t(N-r_t)(1-\Re\mu_t)}{N^2-1}.
\]
Then the following exact identities need no large-N approximation:
\[
 \boxed{\mathbb E\operatorname{Tr}Y_m=(\prod_{t=1}^m b_t)p_m,\qquad
 \mathbb E|\operatorname{Tr}Y_m|^2
   =1+(\prod_{t=1}^m a_t)(|p_m|^2-1).}                 \tag{1}
\]
Indeed E P_t=(r_t/N)I by conjugation invariance and trace, yielding the first factor. On ordinary End the average channel T_t=E Ad Z_t commutes with all unitary conjugations. This implies it is the identity on the scalar line and a scalar on the traceless subspace: diagonal unitary conjugations force each off-diagonal matrix unit to be an eigenvector (all their characters are distinct); permutation matrices force all these eigenvalues to agree. On the diagonal subspace permutation equivariance has constant diagonal and constant off-diagonal coefficients, so is scalar on the centered diagonals. A two-coordinate rotation taking E_11−E_22 to E_12+E_21 shows that the two traceless scalars agree. Scalar line and tracezero are reducing because each Ad Z_t is unital and trace-preserving. Thus T_t is P_scal+a_t(I−P_scal), where its superoperator trace determines the scalar:
\[
 1+(N^2-1)a_t=\operatorname{Tr}_{\mathrm{End}}T_t
 =\mathbb E|\operatorname{Tr}Z_t|^2
 =N^2-2r_t(N-r_t)(1-\Re\mu_t).                         \tag{2}
\]
Here the adjoint trace identity follows by vectorizing as Z_t⊗bar Z_t. Independence gives E Ad Y_m=T_m Q⋯T_1 Q, Q=Ad U, and all T_t commute with Q. Taking its trace on scalar and traceless components proves (1).

In particular, uniform phases (μ_t=0) and rank r_t=1 at every date yield
\[
 b=(N-1)/N,\qquad a=(N-1)/(N+1),\qquad
 \mathbb E|\operatorname{Tr}Y_m|^2-1
     =\left(\frac{N-1}{N+1}\right)^m(|p_m|^2-1).      \tag{3}
\]
For m/N→s>0 the multiplier tends to e^{−2s}, uniformly for s in a fixed positive compact band in the equivalent form a^m=e^{−2m/N}+o(1). Thus the entire actual intensity excess survives with a known order-one attenuation on the physical Heisenberg band. In particular any trace estimate o(N) for this particular fresh-port marked ensemble at these clocks would itself imply the corresponding o(N) native estimate; there is no independent Haar mean calculation from (1). Conversely for a general rank sequence and uniform phases, if max r_t=o(N), log a_t=−2r_t/N+O((r_t/N)^2+r_t/N^2), whenever N is sufficiently large, by the explicit formula and Taylor bound for log(1−x). Thus a total rank budget ∑r_t=O(N) retains an order-one multiplier, while if ∑r_t/N→∞ under max r_t=o(N), the multiplier tends to zero (but a vanishing multiplier need not overcome growing |p_m|²). This is an exact tradeoff, not an assertion that the auxiliary ensemble is Haar at any rate.

For the literal nonnegative compact-band test w and canonical V_N=N^−2∑_m w(m/N)|p_m|², use one sequence of independent rank-one marked factors and its partial products Y_m at different clocks. The same marginal calculation gives its expected annealed statistic
\[
 \mathbb E V_N^{\rm aux}=N^{-2}\sum_m w(m/N)
      \left[1+a^m(|p_m|^2-1)\right].                  \tag{4}
\]
In particular, if the support m/N belongs to [A,B] with 0<A<B<∞, then a^{BN}V_N≤E V_N^{aux}≤V_N+O(N^{-1}) for integer-clock rounding absorbed by the real-power inequalities. The lower bound uses 1−a^m≥0; the upper bound uses a^m≤1 and bounded compact-band count. Thus boundedness of this auxiliary canonical expectation is equivalent to boundedness of the actual positive canonical statistic. Equation (4) is a weighted intensity identity; it is not equality between the limiting marked and unmarked canonical values.

## 2. Uniformly selected coordinate port: rank-N error, exact product

Instead choose a rank-r_t coordinate subspace uniformly among all subsets of a specified orthonormal basis at date t (basis may vary deterministically). Keep μ_t=0, independent. Let D_t be the orthogonal conditional expectation onto operators diagonal in this basis, rank N on End. For a matrix unit with distinct indices, the phase multiplier of conjugation has average zero if exactly one endpoint selected, otherwise one. The probability of exactly one selected endpoint equals
\[
 1-\alpha_t=\frac{2r_t(N-r_t)}{N(N-1)} .
\]
For a diagonal matrix unit the multiplier is always one. Hence, exactly,
\[
 T_t=\alpha_t I+(1-\alpha_t)D_t,\qquad
 \mathbb E|\operatorname{Tr}Y_m|^2
       =\operatorname{Tr}_{\mathrm{End}}(T_m Q\cdots T_1 Q).
\]
Every α_t is in [0,1] for N≥2. Expand the two choices at each date, with nonnegative weights summing to one. The all-identity term is A_m |p_m|² with A_m=∏α_t. Each other term contains a rank-N projection D_t interleaved with contractions, hence is a contraction of rank ≤N and trace absolute value ≤N. Thus
\[
 \boxed{\left|\mathbb E|\operatorname{Tr}Y_m|^2
               -A_m|p_m|^2\right|\le N(1-A_m).}       \tag{5}
\]
A slightly sharper centered form follows by separating the scalar line: each nontrivial word acts identically on the scalar, and rank at most N−1 on the traceless space, giving
\[
 \left|\mathbb E|\operatorname{Tr}Y_m|^2-
    \left[1+A_m(|p_m|^2-1)\right]\right|
                   \le (N-1)(1-A_m).                  \tag{6}
\]
No trace of a word is assumed positive; the modulus bound follows from rank and operator norm. For r_t=1, α=1−2/N; at m~sN its multiplier again tends to e^{−2s}. The error is order N, not o(N), at the scale of the target pair statistic. On each fixed positive clock band (4)-type weighted integration of (5) gives a bounded additive error and a positive retained fraction of V_N. Thus boundedness of the coordinate-port auxiliary mean is equivalent to boundedness of V_N, but convergence to the exact canonical constant is not transferred. Unlike the independent isotropic port formula, D_t need not commute with the actual Q. One cannot replace the remainder in (5) by zero using only its rank.

## 3. Exact finite falsification controls and limits of scope

The constituent channels can be checked without approximate Haar sampling. For rank one, the finite distribution that chooses a uniformly random coordinate vector with probability 1/(N+1), and otherwise a vector with uniform moduli 1/sqrt N and independent fourth-root phases, has exactly the same second projector moment as a Haar port: E P_{ij}=δ_ij/N and
\[
 \mathbb E[P_{ij}P_{kl}]
    =\frac{\delta_{ij}\delta_{kl}+\delta_{il}\delta_{jk}}{N(N+1)} .
\]
Indeed phase averaging leaves only index pairings; the coincident four-index entry is 2/[N(N+1)] because of the coordinate component, and each other surviving entry 1/[N(N+1)]. This is sufficient to verify the whole channel for ζ∈{−1,1} equiprobable (also μ=0) exactly in Gaussian rational arithmetic. The independent coordinates check the other formula by summing all subsets, and an arbitrary non-diagonal rational complex unitary tests the composition and trace. The finite Python controls and narrow Lean algebra are separate; neither purports to formalize Haar integration or the native BGS estimates.

The exact same literal U occurs at every date, but the auxiliary Z_t are explicitly independent new noise; (1)–(6) do not estimate the W6 equal-time distinct-root sum, the signed static exterior scalar, or evaluate the literal zero-mark pin. Their purpose is to identify exactly why a bounded total-rank weak randomized ensemble could control the original positive statistic only if an actual bound for that auxiliary ensemble were independently established. Stronger dephasing erases the pin and is not a deterministic substitute.
