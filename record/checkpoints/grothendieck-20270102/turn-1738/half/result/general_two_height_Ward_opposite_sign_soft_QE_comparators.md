# The two-height bounded Ward has genuinely opposite signs under exact relative QE and soft positivity
This is an obstruction to deriving a uniform one-sided global Ward inequality solely from the soft positivity/outer-defect formulas and relative QE. It does NOT furnish a native BGS counterexample. Both signs occur at the same fixed positive heights in deterministic comparators on the actual arithmetic dimensions N=41^n, with the same scalar soft C=a_N I and zero relative QE defect.

## 1. Exact multiplicity-clock data
Let N=kL, and U have each Lth root of unity repeated k times. Then the angular mean of the normalized one-ratio F in f62ac0f6 is independent of L:
    M_k(b,c)=E_(x uniform circle) exp[−∫_b^c P_(s/k)(x) ds],
where P_t(x)=(1−e^-2t)/|1−e^(-t+ix)|² is the usual circle Poisson kernel. This follows either from D_b(θ)=(1−e^(-b/k+iLθ))^k or by exact root averaging of the Poisson sum. For each fixed k, the finite Ward PDE coefficients of f62ac0f6 tend as L→∞ to the operator
    D = ∂_b²−∂_c²
      +2(1/b−2/(b+c)+2/(c−b)) ∂_b
      −2(1/c−2/(b+c)−2/(c−b)) ∂_c .
Thus the limiting doubled global Gaussian Ward is D M_k(b,c).

Choose a_N>0 inverse iterated log squared as in the actual soft-ball regime, C_N=a_N I. Its relative time-average defect is exactly zero for every T and every U. It has no dark eigenstate, a_N→0, r=Na_N→∞, N/r²→0 and Tr(C(I−C))/Tr C=1−a_N→1. Consequently it obeys the scalar hypotheses of the soft matching, inner defect and real outer readout theorems. This is intentionally a scalar comparator, not an actual phase-space-localized aperture.

## 2. Positive clock sign
For k=1, put p=e^-b, q=e^-c. The elementary analytic expansion of (1−p z)/(1−q z) and Parseval give
    M_1(b,c)=e^(b−c)[1+(p−q)²/(1−q²)].
At b=B,c=2B, with B large, the bracket equals 1+O(e^-2B), and all its first and second b,c partial derivatives are O(e^-2B). Therefore
    D M_1(B,2B)= e^-B [1/(3B)+O(e^-2B)]>0
for sufficiently large fixed B. The leading coefficient is 2(1/b+1/c−4/(b+c)).

## 3. Negative fixed multiplicity sign at the same heights
For k→∞ and (b,c) in any compact subset of 0<b<c,
    √k (1−M_k(b,c)) → √(c²−b²)/√π,
with its first and second b,c partial derivatives.

Proof: scale x=y/√k on the principal circle. For each fixed y≠0 and fixed s>0,
    P_(s/k)(y/√k) → 2s/y²,
including its first two derivatives in s. Uniformly for s in a compact positive interval and |y|≤π√k, the exact denominator identity
    |1−e^(-s/k+ix)|²=(1−e^-s/k)²+2 e^-s/k (1−cos x)
shows P_(s/k)(y/√k) comparable to 1/(y²+1/k). Its first two s-derivatives are bounded by a fixed constant times that same kernel by direct differentiation. Hence the weight exp(−∫_b^c P_(s/k) ds) suppresses all polynomial derivative factors by exp(−ε/(y²+1/k)) on the compact height pair. The integrands for 1−M_k and its first two partial derivatives after scaling are then dominated by C min(1,1/y²), uniformly in k, including the y=0 region and the circle seams. Dominated convergence (also for differentiated integrals) gives the asserted limit with prefactor
    (1/(2π)) ∫_R [1−exp(−(c²−b²)/y²)]dy = √(c²−b²)/√π.
For the last evaluation substitute y=√(c²−b²)/t on y>0, then integrate by parts using ∫_0^∞e^-t² dt=√π/2.

Applying D to this C² limit, and writing Q=c²−b², gives
    √k D M_k(b,c) → −3/(√π √Q)<0.
Indeed for f=−√Q one has ∂_b f=b/√Q, ∂_c f=−c/√Q and (∂_b²−∂_c²)f=1/√Q; the two first derivative terms of D sum to −4/√Q.

At the same sufficiently large fixed B of §2 now choose a fixed k=41^j sufficiently large. The resulting M_k has strictly negative D M_k(B,2B). Both k=1 and this fixed k define exact U_N on every tower N=41^n once n≥j. Therefore both strict opposite limiting Ward signs occur under the exact same scalar C_N and relative-QE/soft outer positivity assumptions, with each spectrum having a nonempty unit-intensity periodic local limit. There is no density-loss or unbounded growing multiplicity in either N→∞ sequence; the auxiliary k→∞ calculation serves only to pick one finite multiplicity k.

The genuine native geometry and signed phase information are missing from these comparators; they show why universal convexity, angular stationarity, exact soft determinant winding or positivity alone cannot impose either sign of the central two-height Ward, nor a Sine₂ upper pin.
