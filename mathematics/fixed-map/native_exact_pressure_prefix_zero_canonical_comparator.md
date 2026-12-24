# Exact native pressure-prefix conditioned comparison with vanishing canonical high-band energy

**Stable claim:** BGS-TRACE-1219

**Independently audited nonnative comparison theorem.** On the literal fixed-tau N=41^n tower, let q=floor(log N/P) be the native half-pressure cutoff from BGS-TRACE-632, and p_j=Tr U_N^j the actual complex short traces. There exist nonnative simple comparison unitaries V_N with:
- exactly p_j for every 1<=j<q (full literal consecutive pressure prefix), same determinant, same eigenbasis as literal U_N if desired;
- minimum angular spacing >=c/N and uniform O(1) occupancy of every unfolded unit arc; qualitative multiplicative phase independence except determinant and no new zero traces can be imposed by the tiny same-level perturbation mechanism already in TRACE-632 §7;
- canonical complete V_N-statistic (denote tent energy by E_N to distinguish comparison matrix)
      E_N=N^-2 sum_m w(m/N)|Tr V_N^m|² ->0,
  indeed |Tr V_N^m|<=O((log N)^8) uniformly the actual high band [1.25N,1.75N].
- if desired, actual nonclock voids in this comparison: for a fixed H>2 below chosen as dense-segment density, its unfolded random-origin void probability at every fixed L>1/H tends to 1−1/H>0, while canonical energy vanishes.

This strictly strengthens the older low comparison in TRACE-632 (O(N²) raw Heisenberg energy) to vanishing specific canonical high band, preserving its full exact pressure prefix, determinant and separation. It shows nonzero protected short traces, all pressure-prefix moment data, spacing/occupancy upper caps, and positive void-type nonclock event by themselves do not force any positive canonical lower bound. It is not a counterexample to actual native dynamics or the genuine W6 orbit amplitude structure. No priority claim. The universal Abel floor already TRACE-007/1138, not a new result here.

## 1. Exact representing density and piecewise dense segments

Use native pressure prefix inputs of TRACE-632 §§2,6. Its admissible Gram/quadrature plus mollification construction gives for each large N a smooth probability density f_N relative to Haar dtheta/(2pi), with constants
   epsilon<=f_N<=C,   ||f_N'||_infty<=C q,
and exact normalized moments int e^(ij theta) f_N dtheta/(2pi)=p_j/N for 1<=j<q. This is already proved there from actual W6 short-trace bound and admissible Gram. We do not require f_N moments beyond this prefix, but use its existing uniform positive lower bound for correction. q~log N (P>0 constant).

Let M=ceil(q^8), partition the circle into M equal arcs I_i of length 2pi/M. Let mu_i=int_{I_i} f_N dtheta/(2pi). Round N mu_i to nonnegative integers n_i with |n_i−N mu_i|<=1 and sum_i n_i=N (take floors then allocate residual). Choose once fixed H>max(2,C+1), independent of N. In each cell place n_i equally spaced angles, centered about its midpoint with spacing exactly h=2pi/(HN); empty if n_i=0. Since n_i<=C N/M+1 and H>C, every nonempty segment lies inside its own cell with boundary margins >=c/M for N large. The global spacing is >=c'/N because within segment h, across cells gaps >=c/M≫1/N. All physical angles distinct.

For every |j|<=2q, both the empirical nodes and f-density in a cell differ from its midpoint exponential by <=C|j|/M (Lipschitz). Sum cell masses and rounding errors:
   | N^-1 sum_d e^(ij theta_d) − int e^(ij theta) f_N dtheta/(2pi) |
                <= C(|j|/M + M/N).                         (1)
Rotate all nodes by common gamma with |gamma|<=pi/N to make determinant exactly det U_N: e^(iN gamma) equals desired unit-modulus determinant ratio. Use real angle lifts and keep this common rotation; derivative/spacing unchanged. Normalized moment error worsens at most |j| pi/N. Denote resulting node angles theta_d^0. The determinant matches exactly before correction.

## 2. Exact full prefix correction preserving determinant and smooth increments

Use explicit fixed-inverse contraction of TRACE-632 §4 (repeat briefly). Let
   b(theta)=(1,(cos j theta,sin j theta)_{1<=j<q}),
   h_vec(theta)=(theta,(sin(j theta)/j,−cos(j theta)/j)_{1<=j<q}),
so h_vec'=b. At nodes theta_d^0 the matrix B=N^-1 sum b b^T has least eigenvalue >=epsilon/2−o(1)>0: under f-density Haar inner product it is >=epsilon times Haar trig Gram (min eigenvalue1/2), and (1) through 2q bounds each entry error by C(q/M+M/N+q/N); operator norm error O(q) times this, tending0. Desired average change Delta in h_vec has first coordinate0, and remaining components are the actual normalized moment errors divided by j, with appropriate signs. From (1) and sum_{j>=1} j^-2<infty,
    ||Delta||<=C(q/M+M/N+q/N).
Then q^(5/2)||Delta||=o(1). Apply the exact fixed inverse contraction to the node deformation
   theta'_d=theta_d^0+alpha·b(theta_d^0).
Its average h_vec change derivative B at0 and derivative difference <=C q^(5/2)||alpha|| (||b||<=sqrt q, ||b'||<=C q^(3/2)). Contraction solves the exact moment conditions with ||alpha||<=C||Delta||. First coordinate change0 means sum real lift increments exactly0, preserving determinant. Thus every actual p_j for j<q, not only normalized cap or approximate prefix, is exactly matched. The shared smooth angular correction d(theta)=alpha·b(theta) satisfies
   ||d'||_infty<=C q^(3/2)||alpha||=o(1),
   ||d''||_infty<=C q^(5/2)||alpha||=o(1).
It is an increasing degree-one diffeomorphic correction, so all spacings >=c/N and between filled cells the large gaps survive. Within each filled segment spacing is h(1+o(1)) uniformly. Occupancy of any unfolded unit arc O(1).

The generic regular-level perturbation of TRACE-632 §7 is applicable since nodes simple and the low trace + determinant derivative has full rank after deleting any one column (trig polynomial degree q−1 cannot vanish at >2q−2 distinct points). On this same exact-data level choose further perturbation with every angle change <N^-6, if desired to avoid all non-determinantal integer multiplicative relations, all ratios that are roots of unity, and no new zero trace at later clocks. That lemma's interpolation argument avoids a countable union of proper closed subsets in a local regular chart. This preserves separation, determinant and every exact prefix moment. It also perturbs each trace at |m|=O(N) by <=N|m|N^-6=O(N^-4). We prove canonical bound before this tiny perturb, which then transfers.

## 3. Direct high-band oscillation bound, no summation by parts across gaps

In one filled segment before smooth correction, equally spaced nodes theta_k^0=theta_start+kh, k=0,...,n_i−1. After correction put zeta_k=m[theta_k^0+d(theta_k^0)]. For m/N in [5/4,7/4],
   a_k=zeta_(k+1)−zeta_k
        = m h (1+O(||d'||)) = (2pi/H)(m/N)(1+o(1)).
Since fixed H>2, this is in a fixed compact subinterval of (0,2pi), uniformly over all high-band m, all segments and N large. Thus |1−e^(i a_k)|>=c_H>0. Moreover
 sum_{k=0}^{n_i−3}|a_(k+1)−a_k|
       <=m h² n_i ||d''||_infty <=C_H ||d''||_infty/M,
as h n_i<=2pi/M. Empty/singleton segments trivial. For longer segment set t_k=e^(i zeta_k), c_k=(1−e^(i a_k))^−1. The identity t_k=c_k(t_k−t_(k+1)) and discrete summation by parts give
    |sum_{k=0}^{n_i−1} t_k|<=1+2/c_H+sum |c_k−c_(k−1)|
                            <=C_H(1+sum |a_k−a_(k−1)|).
The inverse function derivative uniformly bounded on that compact increment interval. Therefore each filled segment contributes O_H(1) to every high-band trace. Sum over M cells: |Tr V_N^m|<=C_H M uniformly. Positive tent weight bounded, O(N) clocks, so
      E_N<=C M²/N=O(q^16/N)->0.
The tiny generic exact-level perturbation in §2 costs O(N^-4) trace per clock and does not affect conclusion. This improves the older separated-node Fejer O(N²) band-energy bound by deterministic nonstationary phase within equal-spacing segments; no reliance on alias estimates for macroscopic gaps.

## 4. Nonclock void law and comparator closeness scope

In unfolded units N theta/(2pi), within each filled segment consecutive spacings are (1/H)(1+o(1)) uniformly, and the total length between first/last points of all segments is
  sum_i (n_i−1)_+ /H + o(N) =N/H+o(N).
Boundary gap/segment crossings of any fixed length L occupy at most O(M L)=o(N) roots. Away from these boundaries the filled-segment lattice locally has spacing 1/H+o(1) uniformly, and outside it has no point nearby. Thus for L>1/H all filled interior spatial origins encounter a point in length L, all gap interiors void; uniform void probability for a uniformly chosen spatial origin tends to 1−1/H. More generally for L>=0 fixed the limiting void is (1−1/H)+(1/H)(1−H L)_+ by summing the positive part of each interpoint spacing minus L and dividing by N (the o(N) boundary corrections vanish). This is an explicit nonclock comparison, not merely regular N-gon with zero void above length1. It has unit intensity and bounded local occupancy despite macroscopic cell gaps. Exact determinant and prefix survive even though microscopic law not clock.

Because full literal pressure prefix exactly matched, prior TRACE-632 §7 Jackson discrepancy theorem applies unchanged: comparison and native empirical angles both have macroscopic arc discrepancy O(1/q) from Haar. Couple their sorted phases in the same literal orthonormal eigenbasis; operator difference O(1/q). This is nonnative spectral comparison, not equality of short matrix powers or actual quantized generator.

**Scope:** the comparison meets actual short scalar moment constraints, determinant, eigenvectors if desired, local spacing/occupancy bounds, and qualitative phase exclusions, yet E_N→0 despite positive microscopic void. It does NOT match literal W6 primitive determinant weights/action correlations, fixed-map quantization or actual parameter; those are precisely possible extra information needed to defeat this limitation. Existing TRACE-632 high comparison goes in opposite energy direction with same prefix; this result sharpens its low side specifically in the canonical band. No claim of actual V_N lower, upper, or limit.
