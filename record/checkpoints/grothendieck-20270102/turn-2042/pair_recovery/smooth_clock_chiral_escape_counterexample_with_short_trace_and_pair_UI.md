# Sharp chiral escape at cubic count scale, even with exact vanishing short trace corridor and pair UI

**Deterministic comparator, not the native map.** This example is specifically for Wick5a1124's *smooth proportional two-clock* cubic and the compact count-damped one-port chiral detector35f7. It shows why neither smooth microscopic gap localization nor disappearance of all bounded compact chiral tests, even combined with pair UI, short-trace bounds and a strong macro individual trace bound, justifies removing the count damping. It does not show failure of the actual native BGS law.

## 1. Simple spectrum on the 41-adic necessary test tower

Take N=41^n, Q=41^floor(n/2), L=N/Q (all odd). A base exact Q-fold rotational spectrum has full phases

    theta_(r,j) = 2pi r/Q + (2pi j + xi_j)/N,
    0<=r<Q, -(L-1)/2<=j<=(L-1)/2,
    xi_0=0, xi_(-j)=-xi_j, xi_j in (-pi,pi) for j>0.

It has exactly one point in each consecutive microscopically unfolded bin of width 2pi, hence a uniform bound on counts in every fixed-length interval. It is exactly invariant under global reflection. Choose the xi_j so, for every fixed C and all large n,

    max_(1<=|k|<=C L) |sum_j exp(i k (2pi j+xi_j)/L)|
                                  <= C' sqrt(L log L).            (1)

Such choices exist by a direct probabilistic construction: choose positive-index xi_j independent uniform on (-pi,pi), determining negative by reflection. The paired summands are independent bounded reals 2cos(k(2pi j+xi_j)/L), expectation after adding j=0 is

    1+ sinc(pi k/L)(sum_j exp(2pi i k j/L)-1).

For nonzero integer k it has absolute value at most 2 (if L divides k, sinc=0). The elementary Hoeffding bound for the sum of L/2 independent bounded variables, followed by a union bound over 1<=|k|<=L², yields (1) with a constant independent of all fixed C. Choose any successful realization (and all xi strictly interior). Thus this is a deterministic base sequence with individual macro trace cancellation, not an averaged spectrum. Q-fold rotations force p_m=0 unless Q|m.

In each rotational cell remove K=floor(L^(1/3)) of its base labels (the same subset within each cell). Add K simple labels in two unfolded clusters, one at location 0 of size floor(aK) and another at positive location d of size K-floor(aK), with fixed 0<a<1, b=1-a, a≠b. All added labels lie within o(1) unfolded distance of their stated locations and are distinct from each other and from all retained base labels. Use identical choices in all Q cells. Both cluster locations are strictly in the cell for large L. The actual final spectrum is simple, Q-fold rotational and generically not reflection invariant. No spectral matrix dynamics or action library is asserted.

It has the exact short corridor p_m=0 for 1<=|m|<Q, far larger than any logarithmic clock. For nonzero m=Q k with |m|<=CN, adding/removing K terms in each fundamental cell and (1) give

    |p_m| <= Q [C' sqrt(L log L)+2K]
           = O(sqrt(NQ log L))=O(N^(3/4) sqrt(log N)),              (2)

because Q is comparable to sqrt N up to fixed factors. In particular max |p_m|²=o(N²/log N) on every fixed macro corridor. These are compatible with short upper bounds and individual macro discrepancy of the actual project, not with arbitrary exact native trace values.

## 2. Bounded chiral reflection and pair UI survive

Let Theta be common uniform origin, and fix any bounded unfolded interval radius R. The probability that the observed local window meets any changed label is O_R(QK/N)=O_R(K/L)->0, simply by the union of possible origins for each change. Consequently all bounded compact common-origin tests on the modified sequence differ from those of the reflection-symmetric base by o(1). In particular all the compact count-damped factorial chiral tests (1) of35f7 tend to zero, for every fixed damping and cutoff. The same holds for any bounded local reflection witness, independently of existence of a unique weak subsequential limit.

For pair UI, the background (retained) count in a fixed window is uniformly bounded because it is a subset of the base. The added labels can meet the window only when its origin is within O_R(1) unfolded distance of one of the Q paired cluster centers, an event of probability O_R(1/L). For large L at most one cell's cluster pair can meet it, so added count <=K. Thus the contribution of the added count squared is O_R(K²/L)=O_R(L^-1/3)->0. The whole fixed-window squared count is uniformly integrable along the sequence: beyond a fixed base count cap, split C_N<=C_R+added count and use this vanishing expectation, dealing separately with finitely many early N. Density remains one because the full spectrum has N labels. Weak reflection and pair UI have therefore not detected a residual cubic-scale rare cluster.

## 3. Exact nonvanishing smooth proportional-clock skew

Let W>=0 be any nonzero real compact Gevrey-s two-clock weight supported in a positive proportional corridor of (m/N,n/N); its support has bounded s,t>0. Use the exact scalar

    C_N=N^-3 sum_(m,n) W(m/N,n/N) p_m p_n conjugate(p_(m+n)).
    
By the exact two-dimensional Poisson formula of Wick5a1124,

    C_N=N^-1 sum_(i,j,k) K_N(N(theta_i-theta_k),N(theta_j-theta_k)),

with uniform exponential-in-a-power decay in the shortest relative coordinates, and K_N uniformly converging on fixed compacts to the positive-exponential Fourier transform K_W. Fix d>0 sufficiently small that (s+t)d<pi throughout the support of W (with s,t now continuous clock coordinates). This is compatible with distinct cluster locations. 

The original reflected base has Im C_N=0 EXACTLY, because each trace p_m is real. Replacing it by the retained background changes the cubic by O(QK/N): each summand with a removed label has two other labels from a uniformly bounded local-count set, and for each fixed label the double sum of the decaying kernel is uniformly bounded. This last assertion holds also when the fixed label is not the reference k: max of the three shortest pair distances is bounded above and below by fixed multiples of max of the two relative distances in the kernel, by the torus triangle inequality. Summing the resulting decaying annuli against the uniform unit-bin counts is finite independently of N.

Now expand the total triple sum into retained and added parts. Terms with exactly one added label are likewise O(QK/N). Terms with exactly two added labels in the same cell are O(QK²/N) by the single remaining background summation and the uniform decay bound. All contributions having two added labels in different cells are O(N^-B) for every fixed B: their shortest unfolded separation is at least cL, so at least one relative gap in the kernel is >=cL/2, and the total label count over triples is at most N³. Since L is a positive power of N, the Gevrey tail pays every polynomial factor. These estimates are absolute and do not assume any cancellation of the cross terms.

The only order-one term left has three added labels in the same cell. Its exact weight is QK³/N -> 1. Its local cluster measure converges to a delta at 0 plus b delta at d, after normalization by K, and the arguments of K_N lie in a fixed compact. Consequently

    lim Im C_N
      = ab(a-b) int W(s,t) [sin(sd)+sin(td)-sin((s+t)d)] ds dt.      (3)

To check the coefficient, the triple Fourier weight of the two-point probability measure is
(a+b e^(isd))(a+b e^(itd))(a+b e^(-i(s+t)d)).
Its imaginary part is exactly the integrand in (3) times ab(a-b). The remaining sine expression is 4 sin(sd/2) sin(td/2) sin((s+t)d/2), strictly positive on the support. Thus (3) is NONZERO.

Repeated-label terms in the actual all-label imaginary cubic cancel globally as in35f7, and are negligible in the same-cell cluster asymptotic directly by their O(QK²/N) count. The construction permits arbitrarily tiny within-cluster distinct perturbations rather than any multiplicity. Everything is along the full specified odd 41-adic tower; there is no use of even dimensions.

## 4. Correct implication and threshold

The escape occurs exactly at per-cell cluster scale K~L^(1/3): triple mass QK³/N is order one, squared-count mass QK²/N tends zero, and probability of seeing a cluster tends zero. Thus even a successful proof of the bounded compact physical rank-one reflection detector35f7 would not automatically imply the raw smooth proportional scalar skew. A separate actual signed tail or uniformly integrable cubic local count bound is required if that unbounded cubic is the target. An alternative weak-law route may keep its observables bounded and avoid this particular tail, but must establish its full necessary signed hierarchy, not just a single chiral triple.

The construction deliberately does not reproduce the exact nonzero native short traces or actual orbit action phases; it is an obstruction to inference from the stated upper bounds, weak reflection and pair UI, not an alternate realization of the native map. This is precisely why further native signed information is necessary, rather than a failure of the proved stationary sewing or bounded detector.
