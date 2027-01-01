# Signed Gram mechanism for the actual rough symplectic product chart: no logarithmic path cost between separated marks

**Written candidate general operator theorem; independently audit before registration.** It resolves a substantial analytic obstruction in the actual turn-1620 canonical radial linked-cycle argument (which took absolute stable-row estimates at cost log²(N) per edge). It does not yet resolve the full anchor-dependent radial max mask, full actual quantum/finite-atom transfer at fixed fractional clocks, or generic unmatched profiles. Those are separately open. Genuine classical chart density in the actual source is positive and log-Lipschitz, so the operator theorem applies directly to its leading exact mixed-area kernel, not only to a linear or smooth surrogate. The operator is defined using that exact classical phase. Finite-atom/scalar corrections require the scope described at the end.

## 1. Uniform nondegenerate oscillatory map with only log-Lipschitz mixed density

On fixed bounded intervals I,J, suppose q(u,s) is real, c≤q≤C and |q(x)−q(y)|≤C0 ω(|x−y|) with ω(h)=h log(e/h) for 0<h≤1/2. Let Φ(u,s)=∫_(u*)^u∫_(s*)^s q(a,b)db da, plus optional pure (one-coordinate) real phases, which are removable isometries. Define for K≥2 the operator

    T_K^a f(u)=sqrt(K)∫_J exp(iK Φ(u,s)) a(u,s) f(s)ds,

where a=1 or a=sqrt(q). Then ||T_K^a||_(2→2)≤C_* independent of K, with constant depending only on the intervals and stated bounds. The theorem includes charts with hard outer intervals and no smooth cutoff hypothesis there. Extend q to a slightly larger rectangle by nearest interval projection (positive log-Lipschitz); a similarly extended. Prove with fixed smooth outer cutoffs equal to 1 on I,J and then compress.

Here are complete details of a direct packet argument, avoiding an assumption that all pure higher derivatives of Φ exist. Put h=K^-1/2. Use smooth partition of unity by squares chi_i²(u) and chi_j²(s), centered at regular h-grid, supports width O(h), bounded overlap, fixed scaled derivatives. Incorporate the fixed exterior smooth cutoffs; they are bounded multipliers. There are O(h^-1) cells each way. On cell (i,j), coordinates x=(u−u_i)/h,y=(s−s_j)/h, factor the exponential into pure chirps exp(iK Φ(u,s_j)) and exp(iK[Φ(u_i,s)−Φ(u_i,s_j)]) and a mixed residual exp(iK∫_(u_i)^u∫_(s_j)^s q). Retain one chi factor each in the two packets, the other in the residual. On this residual ONLY, mollify q and the amplitude at scale e=K^-2/3. Standard convolution estimates from the modulus give uniform sup error O(e log(1/e)), and derivatives of order r=1,2,3 bounded by O(e^(1−r) log(1/e)). (For derivative, subtract the value at the shifted center in convolution against a zero-integral derivative of the mollifier; scaling gives this bound.) In scaled x,y coordinates derivatives of these three orders are uniformly bounded, since h^r e^(1−r) log(1/e)=O(1) even at r=3. The same holds for the mixed residual phase: K h²=1, differentiate its double primitives on bounded x,y. The block residual including cutoffs therefore has uniform C³ on one fixed compact scaled box, vanishing on its boundary. Its ordinary double Fourier coefficients c_(ij,ab) satisfy |c_(ij,ab)|≤C(1+a²+b²)^(-3/2), using three integrations by parts in whichever coordinate has larger absolute frequency. The constant in front of a block in normalized packets is sqrt(K) h=1. The error over ALL blocks is Hilbert–Schmidt O(sqrt(K) e log(1/e))=o(1): for each (u,s) only O(1) blocks overlap, mixed phase error on block O(K h² e log(1/e)), and the original kernel has prefactor sqrt(K). No product of a cell count and the maximum operator error is used.

For fixed integer Fourier sideband a, the normalized output packets over (i,j) are

    h^-1/2 chi_i(u) exp(iK Φ(u,s_j)) exp(i const a (u−u_i)/h).

They have a Bessel bound independent of K and a. It suffices to hold i fixed (across i there is bounded spatial overlap); the common sideband drops from Gram inner products. Hold a reference s_* and subtract the gauge Φ(u,s_*). Smooth q in u alone at scale E=1/K and define approximating chirps by integrating the smoothed ∂u(Φ(u,s_j)−Φ(u,s_*)) from u_i, preserving each phase constant there. On this cell their phase difference from the exact chirps is O(K h E log(1/E))=O(K^-1/2 log K) per packet. Since O(sqrt(K)) values of j, Hilbert–Schmidt of the difference synthesis map is O(K^-1/4 log K)=o(1). The approximate Gram phase for j≠j' in x coordinates has derivative of fixed sign bounded below by c|j−j'| (because q>c and K h²=1); its second derivative is bounded by C h logK |j−j'| from the mollified density. For smooth fixed scaled weight w=chi_i², one integration by parts produces term w φ''/(φ')² with L¹≤C h logK /|j−j'|. Integrate the other term w'/φ' once more, costing C/|j−j'|²+C h logK/|j−j'|²; no third phase derivative is needed. Boundary terms vanish by support. Thus absolute row sums of the Gram matrix are uniformly bounded, since Σ_(d≤O(sqrt K)) [d^-2+h logK/d]≤C. The exact Bessel bound follows by the already vanishing perturbation. The input packet family for fixed integer b is identical with the coordinates swapped (complex conjugate as appropriate). It also has a uniform Bessel bound.

For each pair (a,b), the global approximating operator is a diagonal coefficient map on the common index (i,j) between these two Bessel synthesis/analysis maps. Its norm is at most C sup_(ij)|c_(ij,ab)|. Sum over integer a,b using the absolutely summable power 3. Add the Hilbert–Schmidt error. This proves the claimed uniform L² bounds, including the particular half-density amplitude exactly. This proof uses neither artificially independent rows nor an absolute row-kernel L¹ bound.

## 2. A dimension-free nonlocal Gram commutator

Let A=T_K^{sqrt q}(T_K^{sqrt q})* on I; its exact kernel is

    A(u,v)=K∫_J exp(iK[Φ(u,s)−Φ(v,s)]) sqrt(q(u,s)q(v,s))ds.

Let X be multiplication by u. Then the stronger estimate

    ||A||≤C_*,                     ||[X,A]||_HS≤C_*           (1)

holds uniformly K. In particular every separated pair of coordinate subsets (distance≥g>0) has restricted row-kernel Hilbert–Schmidt norm ≤C_*/g. This is a true oscillatory cancellation; the old unsigned row bound O(log(Kb)/b) cannot supply uniform HS across a fixed separated region by simply taking its supremum.

Proof. In this part mollify the FULL integrated phase symmetrically in both variables at e=K^-4/5, extending on the larger rectangle above; its mixed derivative is q_e. After removing pure gauges, exact Φ has first derivatives log-Lipschitz in the corresponding coordinate uniformly, so symmetric convolution differs from Φ by O(e² log(1/e)) (the linear Taylor term integrates to zero separately in each coordinate). The amplitude sqrt(q_e) differs from sqrt(q) by O(e log(1/e)). Thus the exact T and smoothed T_e differ in HS norm O(sqrt(K)[ e log(1/e)+K e² log(1/e)])=o(1). Both have uniformly bounded operator norms by section 1, since q_e retains the same positivity and log-Lipschitz bound. Therefore A−A_e=o(1) in HS too; multiplying its kernel by u−v costs only a bounded factor. It suffices to prove (1) for the smoothed kernel.

Put d=u−v and b(u,v,s)=∫_0^1 q_e(v+t(u−v),s)dt, with the continuous definition at d=0. Thus ∂s(Φ_e(u,s)−Φ_e(v,s))=d b. Set r(u,v,s)=sqrt(q_e(u,s)q_e(v,s))/b(u,v,s), bounded uniformly. Integration by parts in s gives the exact formula, also by continuity at d=0,

    d A_e(u,v)= (1/i)[ exp(iK(Φ_e(u,s)−Φ_e(v,s))) r(u,v,s) ]_(∂J)
                −(1/i)∫_J exp(iK(Φ_e(u,s)−Φ_e(v,s))) ∂s r(u,v,s) ds.

Boundary contribution HS≤C by its pointwise constant bound. For the second, fix v. The smoothed modulus and elementary derivative rules imply ||∂s r||∞ ≤C logK, ||∂u∂s r||∞≤C e^-1 logK (products of two first derivatives log²K are absorbed). Extend in u by cutoffs in the larger rectangle, uniformly in v, to a smooth periodic function equal to ∂s r on I. Write its u Fourier coefficients as r_n(v,s). Parseval in u and integration in s give, uniformly in v,

    ∑_n ||r_n(v,·)||_(L²(J)) ≤ C e^-1/2 log K.

Indeed split at |n|≈e^-1, apply Cauchy–Schwarz to low coefficients and use weighted coefficient squares from the u derivative and Σ_(|n|>e^-1)n^-2=O(e) on the tail. For fixed v, the integral error above in L²(u) is at most

    K^-1/2 ∑_n || T_{K,e}^{1}[r_n(v,·) exp(−iK Φ_e(v,·))] ||₂
       ≤C K^-1/2 e^-1/2 logK=o(1),

by section 1's uniform amplitude-one bound and unit modulus multiplication. This step uses ℓ¹(L²_s), not the generally unjustified ℓ¹ of individually uniform Fourier coefficient bounds of a rough two-dimensional amplitude. Integrate v on its fixed interval to bound the remainder in HS. Thus (1) follows. The argument works with any smooth compatibility of q extension on the slightly larger intervals; no derivative of the unsmoothed q was used in a boundary integration by parts. Constants are uniform for the cited rescaled physical chart family.

## 3. Signed all-cycle bound under factorized separated-coordinate masks

Let A as above, and let X commute with arbitrary bounded multiplication masks along its u coordinate. Take any chain M of r factors A with such left/right masks of op norm≤1. Then ||M||≤C^r, and [X,M] is the sum of r terms containing one commutator [X,A]; thus ||[X,M]||_HS ≤ r C^r. For separated sets S,T at distance≥g, the kernel of [X,M] on S×T equals (u−v) times that of M. Hence

    ||P_S M P_T||_HS ≤ g^-1 r C^r.

For a closed q-cycle of A kernels whose u coordinates have prescribed multiplicative masks (each ≤1), and in which two selected, distinct vertices are confined to S and T, split at these vertices into the two chain lengths r,q−r≥1. Cyclic trace is bounded in absolute value by the Hilbert–Schmidt product:

    |Tr(P_S M_1 P_T M_2 P_S)| ≤ g^-2 r(q−r) C^q.             (2)

No sum over absolute internal paths, no log K amplification, and no restriction on q. All kernels may vary across edges provided each satisfies (1) and the multiplication-coordinate commutator bound with common constants. Formula (2) also tolerates finite sums of such factorized masks with the corresponding sum of weights. The operator products are trace class on these bounded intervals because the integral kernels are Hilbert–Schmidt. The trace is the classical cyclic integral by Fubini, and all products between the two prescribed vertices are summed before taking absolute values. In old physical units the K factors from A precisely match the N^q δ^(2q) in the rescaled chart loop. Thus the corresponding leading physical separated-mark signed cycle has no logarithmic loss per degree, in contrast to the old all-cycle path absolute argument.

## 4. Native applicability and unresolved exact mechanism

Turn-1620's `native_log_lipschitz_radial_full_cycle_polylog_near_Heisenberg_SP.md` and `native_open_flight_all_relative_cycles_canonical_radial_unmasked_low_SP.md` establish the true rescaled positive q_c and half-density connectors with mixed phase ∂u∂s Q_c=q_c, and uniform log-Lipschitz modulus on the actual physical product chart. Equations (1)–(2) therefore apply directly to its leading classical loop integral after each stable row is integrated, for factorizable u-coordinate masks and separated marked vertices. Small row scalar/endpoint corrections from that actual source have uniform pointwise relative error epsilon_N = O(J/N²+δ^β/N+N^-2 log N+exp(−cJ)), before the stable integration. Their integrated kernel corrections have HS norm ≤C K epsilon_N (pointwise kernel error of this size on a fixed box), and similarly after multiplication by u−v. Therefore if K epsilon_N=O(1), true corrected unweighted row operators satisfy the same uniform bounds, even if they are no longer nonnegative Gram operators. The corrected factorized cycles obey (2) unchanged. This does not control any error not known to be rowwise in the actual physical transfer; no invented quantum symbol approximation at arbitrary growing degrees is introduced here.

The exact old radial pulse is anchored in (u0,s0) and involves the max of all unstable coordinates relative to that anchor, hence is NOT a factorized u-mask. Its support implies a pairwise separation but one may not replace its actual signed weight by a larger nonnegative factorized mask before taking absolute values. A layer-cake representation by differences of nested intervals is possible for fixed anchor, but those intervals vary with the anchor and its stable row, and a uniform signed operator estimate through that extra dependence remains open. The old additional k logN cut/degree physical transfer precision barrier at fixed p≈ηN also remains; nor have arbitrary unmatched and nonshared trajectories been reduced to these separated chart loops. The present theorem is an analytic mechanism removing a true log-loss for the indicated factorizable signed class, not the full actual Kac low mass, not a proof of W6 closure or Sine₂. The natural next task is to combine the uniform signed commutator with the exact anchor-dependent nested interval masks (or a canonical smooth factorized atlas of separated marks retaining exact slide weight), while preserving physical chronology at every degree.
