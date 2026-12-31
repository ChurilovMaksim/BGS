# The explicit clock has matching entropy and specific Fisher defect throughout the outer mesoscopic regime

Let x_N be the deterministic N-clock (regular N roots of unity), let B_t be true normalized unitary Brownian motion in physical time with E B_t=e^(−t/2)I, let P_{N,t} be its eigenvalue law, and Q_N=CUE. Write s=Nt/(4π²) for spacing-one microscopic age. General statements concern arbitrary N→∞, all determinants and any common rotation of the output. They do not concern the literal BGS one-step spectrum.

For t=t_N→0 and N→∞, set M_N=min(floor(1/(32t_N)),floor(√N/2)). Then provided M_N→∞,
D(P_{N,t}^{rot}||Q_N) ≥ c M_N                                                (1)
for any common rotation rot, including sample-dependent choices, with absolute c>0. This is a true extensive/subextensive relative entropy bound, not a conclusion from a diverging chi-squared quantity. In the outer mesoscopic regime √N≪s≪N (equivalently t→0 and t√N→∞), for either no rotation or an independent uniform common rotation,
D(P_{N,t}||Q_N) ≍ 1/t ≍ N/s,        I(P_{N,t}||Q_N)/N ≍ 1/s².                (2)
In the second comparison I is ordinary relative Fisher in spacing-one coordinates. Absolute lower/upper constants in (2), not sharp asymptotic constants, are claimed. For arbitrary sample-dependent rot the entropy lower still holds, but its process need not follow the heat semigroup; no Fisher derivative argument is used for such a rotation. No matching lower entropy order for all 1≪s≪√N is claimed by this argument.

## 1. Clock trace variance versus Haar lower tail

Put T_j=Tr U^j and S_M=sum_{j=1}^M |T_j|²/j, assuming 1≤M<N. Rotating all angles preserves S_M pointwise. Clock start is invariant under the Nth roots of unity and so is its heated law: E T_j=0 for j<N. The true heat variance satisfies E|T_j−E T_j|²≤2t j². Indeed the real and imaginary parts have HS Lipschitz constant at most j sqrt N by telescoping the unitary power and taking trace. The normalized Brownian heat preserves that Lipschitz constant (left/right translations are isometries). In the conditional-expectation martingale the squared bracket per physical time for either real component is bounded by (1/N)(j sqrt N)²=j². Integrate and add the two components. Consequently E_{P_{N,t}} S_M ≤ t M(M+1). For M≤1/(32t) and M≥1, this is at most M/16. Markov gives
P_{N,t}{S_M≤M/2} ≥ 7/8.                                                      (3)
This also holds for any adapted rotation.

Under Q_N the joint mixed moments of the trace monomials agree with independent circular Gaussians of variance j whenever the positive and negative weighted power sums both do not exceed N (Diaconis–Shahshahani 1994, exact moment theorem, maintained external reference). In particular all moments through order p of S_M coincide exactly with those of the sum of M independent unit exponentials whenever p M≤N.

For completeness let G_M have that gamma law. For 0<z≤1/2, E exp[z(G_M−M)] = exp[M(−z−log(1−z))]≤exp(CMz²), and likewise E exp[−z(G_M−M)]≤exp(CMz²). Chernoff yields P{|G_M−M|≥x}≤2 exp[−c min(x²/M,x)]. Integration of the tail against p x^{p−1} gives
(E|G_M−M|^p)^{1/p}≤ C(√(Mp)+p)
for p≥2, by the elementary gamma integral and Stirling upper bound (or direct moment estimate). Choose even p=2 floor(δ M/2), fixed δ>0 sufficiently small, such that C(√δ+δ)<1/4. For large M and M≤√N/2 one has p M≤N. Consequently, since p is even and centered moments of S_M match G_M exactly,
Q_N{S_M≤M/2}≤(2 C(√(p/M)+p/M))^p≤exp(−c M).                    (4)
No growing-dimensional Gaussian CLT, input independence of trace powers, or Haar negative-association assumption about traces is invoked.

Binary relative entropy data processing applied to the event in (3)–(4) gives (1), absorbing a fixed log2 error. This argument uses a low-frequency *fluctuation deficit* (not a nonzero deterministic low trace mean); it applies to the actual clock with all its first N−1 traces exactly zero.

## 2. Upper bound from exact class heat, and Fisher consequence

For a deterministic clock the Weyl residue character satisfies |χ_λ(clock)|≤1 for every λ, exactly. Thus its class heat likelihood obeys
1+χ²(P_{N,t}||Q_N)≤Z_N(t)=sum_λ exp(−t C_λ/N).
The uniform Casimir estimate from the direct companion general_uniform_casimir_heat_trace_asymptotics.md gives log Z_N(t)=O(1/t) for t→0 and Nt→∞. Relative entropy is at most log(1+χ²), by Jensen under P; averaging an independent uniform rotation decreases relative entropy. The exact clock-selected product formula in the companion permits a smaller leading upper constant but is unnecessary here.

In the regime t√N→∞, M_N≍1/t, so the upper and lower bounds prove the first assertion of (2). For no rotation and independent uniform common rotation the evolving spectral law is respectively true heat from the deterministic source and heat from its initial rotational mixture. Let H(s) denote its relative entropy on the spacing-one circle. De Bruijn and the nonincreasing relative Fisher I(s) (convex repulsive potential on a cyclic lifted chamber, with the usual cut/rotation projection) give H'(s)=−I(s)/2; these are the precise earlier full-heat identities used in the deterministic-source Fisher theorem. On any fixed multiple of the outer mesoscopic schedule, the verified entropy estimates read
c N/s ≤ H(s) ≤ C N/s.
Integrating the derivative on [s/2,s] gives I(s)≤4 H(s/2)/s ≤ C' N/s². Choose a fixed b>2C/c, so on [s,bs], H(s)−H(bs)≥(c/2)N/s. Since I(v)≤I(s) there, (b−1)s I(s)/2 bounds this difference from above, giving I(s)≥c' N/s². This proves (2). The same proof works with any finite additional fixed phase shift, by symmetry.

The clock is not the literal native map; the result concerns a deterministic source already exactly regular globally (all fixed traces vanish), showing that the full global kinetic defect persists at a quantitative order on scales where local Dyson relaxation may already be strong. It is not a new unheated weak universality theorem.
