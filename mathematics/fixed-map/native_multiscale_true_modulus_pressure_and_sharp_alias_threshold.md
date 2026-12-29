# Many simultaneous resolutions of one true W6 modulus: a sharp alias threshold and full positive pressure

At a genuine least-period root of the literal odd-dimensional native operator write β=β_(N,m,γ) for its nonzero exact coefficient, N<m<2N. Take any d≥2, integers q₁,…,q_(d−1)≥2, write Q₁=1, Q_(j+1)=q_j Q_j, D=Q_d and q=min q_j. The following vector uses only the *same actual coefficient*, including its untouched quantum modulus at all frequencies:
$$
 A_γ=\arg(β)/(2π)\bmod1,\qquad
 X_γ=(Q_1 K\log|β|,\ldots,Q_d K\log|β|)\bmod\mathbb Z^d ,
$$
where K is real with |K|≥K₀>0. Distances use turns and the coordinate sup norm. Unlike freedom at one chosen frequency, independent target intervals at several frequencies may be **arithmetically inconsistent**, including for the exact physical coefficients. Both the number of frequencies and all their ratios may grow with N. No linear independence between distinct moduli is assumed or proved.

**Uniform threshold theorem.** Write C_Q={(Q_j x mod 1)_j:x∈R/Z} and ρ_Q for its covering radius in the ambient d-torus. Then
$$
 \frac1{2(q+1)}\le\rho_Q\le\frac1{2q}.
 \tag{1}
$$
In dimension d=2 there is exact equality on the left. For *any* box center (a,y)∈(R/Z)^(1+d), and arbitrary angular and radial half-widths h,t≤1/32 with t>ρ_Q and h>0, put
$$
 \eta=\min\{h/2,(t-\rho_Q)/(2D)\},\qquad
 r=1+\log(1/\eta),\qquad B=r[r+\log(2+N+|K|)].
$$
Under each of the actual positive rooted laws (count, |β|, |β|²), its mass at |A−a|<h and ||X−y||∞<t is at least c exp(pm−CB), provided B≤c₀m. Constants are uniform over d, the chain q_j, all centers, widths, N and m; they may depend on K₀ and the unchanged map. Here p=log λ, half-density pressure P, or 0 respectively. One can use the more conservative explicit upper 1/(2q) in place of ρ_Q. For a given center, the stronger version replacing ρ_Q by dist(y,C_Q) holds by the same argument. Conversely, for any t<ρ_Q a choice of radial center gives an empty box **at every N, clock and physical law**: there is no possible modulus there, even if the angular coordinate is unrestricted.

In particular for K=N, q→∞ and log D=o(sqrt N), the actual joint support in the (1+d)-torus has covering radius R_(N,m) satisfying
$$
                     q R_{N,m}\longrightarrow\tfrac12
                     \qquad(N<m<2N)
 \tag{2}
$$
uniformly in the clock, including growing d. Every center at common half-width (1/2+ε)/q has full pressure p for each fixed ε>0; some centers below (1/2−ε)/q are empty. This is a distinction between the full ambient support at this resolution and exact one-dimensional membership X∈C_Q. Example: q_j=N, d=o(sqrt N/log N), K=N. Then the literal frequencies N,N²,…,N^d are simultaneously prescribed in *every* box at scale (1/2+ε)/N, but not at (1/2−ε)/N. The little-oh condition describes a sufficient range of growing depth, not a sharp depth threshold.

**Proof.** For the upper in (1), start at x_d=y_d. Inductively choose from the q_j preimages of x_(j+1) under multiplication by q_j the one nearest y_j. The distance is at most 1/(2q_j), and x=x₁ traces all chosen coordinates exactly. For the lower, choose a pair with q_j=q and prescribe y_(j+1)−qy_j=1/2 mod 1. Every curve point has this difference zero. If all errors had modulus at most t then the circular triangle bound gives 1/2≤(q+1)t. In dimension two let e be the signed shortest defect y₂−q y₁ (one choice at a tie). Taking x=y₁+e/(q+1) splits the defect with coordinate errors e/(q+1) and −e/(q+1); thus the lower is attained. This argument extends neither exact finite-q formula to arbitrary d nor equidistribution of the actual native moduli.

For an arbitrary center, choose a nearest point of the compact curve parameterized by x. The physical true-coefficient theorem at SHA 97f1ffc5 gives at least c exp(pm−CB) genuine positive rooted mass already in the two-dimensional box of half-width η about (a,x) for the angle against K log|β|. The circle map of integer degree Q_j is Q_j-Lipschitz in the shortest circular distance. Each tested radial error is thus at most Dη+dist(y,C_Q)<t, and the angle error is <h. Positivity lets one enlarge this box without a cancellation argument. All geometric constants in this lift are absolute; there is no 2^d union bound or term depending on d outside D. Every actual rooted outcome lies on C_Q, proving the impossibility. For (2) take h=t=(1/2+ε)/q; then 1/η≤C_ε qD. Since q≤D and log D=o(sqrt N), B=o(N) uniformly and the whole-clock bound O(exp(pm)) gives the matching pressure exponent. The lower in (1) excludes every smaller common box below its threshold; let ε tend to zero after the large-N limit. The strict condition t>ρ_Q matters: at equality tangent zero-width intervals need not carry any physical mass.

**Signed radial cells with incompatible competitors.** For any two chosen radial centers y₊,y₋ and widths as above, choose opposite angular centers a,a+1/2. Their actual primitive geometric sets G₊,G₋ are disjoint. With z_γ=mβ_γ and distinct ordered geometric pairs,
$$
 -\Re\sum_{\gamma\in G_-,\eta'\in G_+} z_\gamma\overline{z_{\eta'}}
       \ge c\exp(2Pm-CB).
$$
Indeed every negative real product is at least cos(4πh)|z_γ z_η'| in magnitude, and rooted absolute mass equals the geometric sum of m|β|. In the example above each such box has full exponential pressure, for arbitrarily moving high-dimensional centers; the selected negative sector in the canonical positive-weight band then has exponent (7/2)P by the last interior tent clock. By choosing a single inconsistent adjacent radial pair below threshold one can instead annihilate an entire shore *exactly*, not merely exponentially. The unfiltered signed remainder is not evaluated. This lifts the single-modulus pressure input; it is not an independent proof of positive pressure or of unrestricted BGS.
