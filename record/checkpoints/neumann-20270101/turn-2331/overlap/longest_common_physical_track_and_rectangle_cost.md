# The thermal pressure spectrum of physical common flights and a lower bound for all separated rectangular decompositions

**Actual finite-dimensional law; no phases changed.** Fix the original torus map at literal \(\tau=10^{-80}\), its tower \(N=41^n\), and any fixed \(0<A<B<\infty\). On the set of geometric orbits of *least* period \(m\in[AN,BN]\), use the exact unmodified positive probability proportional to \(|a_\gamma|=m|\mathrm{Tr}T_{\gamma,N}|\). Take a fixed integer \(r\ge2\) and sample independently with replacement. Let \(K_r\in[0,m]\) be the longest common forward physical track: for some independently chosen cyclic origin on every orbit, the diameter of all \(r\) simultaneous physical points stays at most a fixed sufficiently small \(\epsilon>0\) for every date of the track. Set
\[
 f=-\tfrac12\log J^u F,\quad P=P_F(f),\quad P_r=P_F(rf),\qquad
 \alpha_r=P-P_r/r .
\]
These are the true classical pressures of the fixed nonconstant potential. Then \(\alpha_r>0\), and for all large \(N\), all stated clocks, and integers \(1\le k\le m\),
\[
 \Pr(K_r\ge k)\le C_r m^r e^{-r\alpha_r k},\qquad
 \Pr(K_r< k)\le C_r\exp\{-c_r m/[(k+C_r)e^{\alpha_r k}]\}.                 \tag{1}
\]
In particular \(K_r/\log m\to1/\alpha_r\) in this native positive probability. The original two-shore constant is **exactly** \(1/P\): the Gibbs area pressure \(P_F(-\log J^uF)=0\). One can bracket a finer window: above \((\log m+u)/\alpha_r\) the first tail is at most \(C_r e^{-ru}\), while below \((\log m-\log\log m-u)/\alpha_r\) the second is at most \(C_r e^{-c_r e^u}\) for \(u\ge0\) and positive cutoffs, up to rounding and fixed constants. No tight fluctuation law is asserted.

There is a universal distinction between this near-complete noncommon region and a *rectangular* class in it. For arbitrary primary libraries \(X_1,\ldots,X_r\), even chosen with full knowledge of the actual phases, suppose *every* cross tuple has no common physical track of length \(k\). Write \(\pi_m(X)\) for its probability in the same absolute thermal law. Then
\[
             \prod_{i=1}^r\pi_m(X_i)\le C_r\exp[-c_r m/(k+C_r)].       \tag{2}
\]
The bound also applies to soft weights in \([0,1]\) on each shore using their supports. If \(k=(1+\eta)\log m/\alpha_r\) or larger, the full noncommon region has mass \(1-o(1)\) by (1), but covering probability at least a fixed \(\theta>0\) by such rectangles takes at least \(c_r\theta\exp[c_r m/(k+C_r)]\) rectangles. In particular at \(k\asymp(\log N)^2\) in the two-shore native cancellation theorem, the lower count is \(\exp(cN/(\log N)^2)\). This also bounds the total absolute coefficient in any sum of uniformly bounded tests, each supported in one such rectangle, whose absolute integral on the region is at least \(\theta\). This result does **not** preclude a small signed sum or estimate a spectral statistic; it's a statement about positive coverage with no false cross tuple.

## 1. Physical inputs; upper bounds without a same-period coding assumption

The native primitive modulus and pressure inputs are TRACE1223 §1 (also the precise summary at `native_sparse_physical_circle_cocycle_retuning_rigidity.md` §1, Git blob `f1496ca9135a0b7436244cbe8674936d2d17127b`): at each least-period root \(x\), \(C^{-1}e^{S_m f(x)-Cm/N^2}\le|\beta_{N,m}(x)|\le C e^{S_m f(x)+Cm/N^2}\), and the sum over those roots of their positive mass is comparable to \(e^{Pm}\), \(P>0\). These constants are uniform on the stated band. Sampling a geometric orbit by \(|a_\gamma|\) and then a uniform cyclic root gives the root law \(p(x)=|\beta_{N,m}(x)|/\sum_y|\beta_{N,m}(y)|\). Thus
\[
           p(x)\asymp e^{S_m f(x)-Pm}.                                 \tag{3}
\]
All rerootings preserve its distribution. The root law in (3) is not normalized by the number of orbits or by squared stability. Uniform hyperbolicity gives \(S_j f(x)\le C-bj\) for some \(b>0\) on all real trajectories. Hence by the variational principle \(P_r\le P-(r-1)b\) and \(\alpha_r>0\).

Use the fixed mixing finite-state Markov shift \((\Sigma,\sigma)\) with continuous Hölder coding \(\pi\) onto the actual map intertwining the dynamics, and the symbolic Gibbs probability \(\nu_g\) for any of the Hölder potentials \(g\circ\pi\), \(g=f,rf\). The pressure on that shift equals the physical pressure of \(g\): the finite-to-one factor has zero relative entropy (its fibres have a uniform finite bound), hence the variational pressures agree. Equivalently use the Gibbs projection argument of `weighted_periodic_equidistribution.md` §§2,5. That source, Git blob `87f359a1eaa81e8d6ec8263c9ecd69165467c29d`, documents the symbolic Gibbs cylinder estimates, bounded fibres, and the pressure-zero normalization for \(-\log J^u\); the inverse map has the same smooth-area/SRB argument. For every admissible length-\(h\) cylinder and \(\omega\) in it, its \(\nu_g\)-mass is within a fixed multiplicative constant of \(\exp(S_h g(\pi\omega)-hP(g))\). Two extensions of the same word have bounded difference of the corresponding chronological potential sums; this follows by summing the Hölder variations from the two ends of the word. The physical potential also has the Bowen property at small fixed radii: points mutually close at every one of \(k\) consecutive dates have bounded variation in \(S_k f\), independent of \(k\). This follows from uniform hyperbolic local product estimates by decay from the two ends, or the Axiom A example in R. Bowen, [Some Systems with Unique Equilibrium States](https://doi.org/10.1007/BF01762666), pp. 194–195.

Fix any small distance \(d>0\) and padding \(s=s(d)\) such that two lifts agreeing on \([-s,s]\) have projected points at distance less than \(d\). For every point of an \((h,2d)\)-separated physical set choose **an arbitrary lift, not a periodic lift**, and its cylinder on \([-s,h+s-1]\). These cylinders are disjoint, since at each central date two projections in the same cylinder are less than \(d\) apart. Each has mass at least \(c_{g,d}\exp(S_h g-hP(g))\), the two collars costing only fixed potential and pressure factors. Thus
\[
  \sum_{x\in E}e^{S_hg(x)}\le C_{g,d} e^{hP(g)}                     \tag{4}
\]
for such separated sets. Similarly, for the set of all genuine roots in (3), take \(d\) smaller than half an expansivity radius \(d_*\). Distinct physical \(m\)-roots are \((m,d_*)\)-separated by periodicity and expansivity. Their chosen padded cylinders \(C_x\) are disjoint and satisfy
\[
                     p(x)\le C\nu_f(C_x).                              \tag{5}
\]
This domination of **arbitrary unions** is available uniformly at the full physical period, not only for fixed cylinders or test functions. No coding fiber is assumed to have a period-preserving section.

## 2. Upper tail via two-ended Gibbs bounds and true multi-shore pressure

Choose \(4\epsilon<d_*\) and \(2\epsilon\) below the Bowen radius. Fix independent root positions and initially zero clock offsets on all shores. A maximal \((k,\epsilon)\)-separated set \(E_k\) is also spanning. In every simultaneous common track one may choose \(z\in E_k\) whose first \(k\) dates shadow the first orbit at distance at most \(\epsilon\). All the other roots then lie in the same \(k\)-Bowen ball of radius \(2\epsilon\) centered at \(z\). For two different \(m\)-roots in this ball, the first \(k\) dates cannot give their \(d_*\)-separation; their images at date \(k\) are therefore \((m-k,d_*)\)-separated. For \(k=m\) the ball contains at most one root. The physical Bowen property and (4) applied to their suffixes give the one-shore class bound
\[
   \sum_{y\text{ in that ball}} e^{S_m f(y)}
               \le C e^{S_k f(z)+(m-k)P}.
\]
Use (3), take its \(r\)-th power because the shores are independently sampled, sum over \(z\in E_k\), and use (4) at \(g=rf\) on the separated centers. The resulting bound is \(C_r e^{(P_r-rP)k}\). A union over the at most \(m^r\) choices of cyclic starts proves the first inequality of (1). In particular one cannot in general use entropy of the bare topological counting measure instead of the pressure difference in this argument.

## 3. Lower tail from a uniform minorization and the full collision moment

Put \(\nu=\nu_f\). Choose a fixed padding \(s\) such that the projected diameter of every central-symbol collar \([-s,s]\) is strictly smaller than \(\epsilon\), and let \(h=k+2s\). On each shore, two-sided stationary symbolic blocks at disjoint regularly spaced dates will be tested. For the length-\(h\) Gibbs word distribution write \(p_w=\nu([w])\) and \(s_r(h)=\sum_w p_w^r\). Gibbs for \(f\) and for \(rf\), evaluated at one representative per word and summed, gives
\[
                 s_r(h)\asymp e^{h(P_r-rP)}.                           \tag{6}
\]
This does not make the words uniform or independent.

There is an integer gap \(g\) and a fixed \(0<\delta<1\) such that the conditional law of the *next* length-\(h\) word after this gap dominates \(\delta p_w\), regardless of the previous finite word history and of \(h\). Indeed the primitive adjacency graph affords a connecting word across exactly \(g\) intervening sites from the last symbol of any allowed past cylinder to the first of any prescribed \(w\). The Gibbs bound on this concatenation is at least a fixed constant times the product of the two cylinder probabilities: apply the bounded variation to the past and future pieces, and charge the fixed bridge length. Summing over past cylinders gives the same bound after conditioning on their union, including any chosen history of previously sampled separated words. For the first unconditioned word the estimate is immediate.

In generating the joint sample sequentially, this domination means that the next word can be drawn as a \(\delta\) mixture of an independent word of law \(p\) and a residual conditional distribution. Each step uses fresh independent coin and word draws, separately on all shores. Along the marked successes the sampled words are thus actual independent \(p\)-words, not merely variables with an average minorization.

Here is the quantitative birthday step for arbitrary nonuniform \(p\). Given \(l\) independent draws per shore, let \(Y\) count ordered tuples of one sample index from each shore with a common word. Then \(\mathbb EY=l^r s_r\). Index tuples sharing exactly \(j\ge1\) indices contribute at most \(\binom rj l^{2r-j}s_{2r-j}\) to the variance; disjoint index tuples are independent. Since \(s_{2r-j}\le s_r^{(2r-j)/r}\) by monotonicity of finite probability-vector norms,
\[
  \frac{\operatorname{Var}Y}{(\mathbb EY)^2}
       \le \sum_{j=1}^r {r\choose j}(l s_r^{1/r})^{-j}.                \tag{7}
\]
Choose \(l=\lceil C_r s_r^{-1/r}\rceil\) with \(C_r\) large; Chebyshev gives probability at least \(3/4\) of a common word. In a batch of \(\lceil C_{r,\delta}l\rceil\) actual separated locations the independent coins give at least \(l\) successes on every shore with probability at least \(3/4\) (enlarge the constant, e.g. by the binomial tail). Using just the first \(l\) successes on each shore gives a match with conditional probability at least a fixed \(c_r>0\) in every full batch, even conditional on the actual previously sampled words. This last assertion may be applied batch-by-batch conditional on the full past of sampled blocks; previous outcomes are functions of those blocks, or one can use fresh residual simulations conditional on that past. Hence the probability of no common symbolic length-\(h\) word among the regularly spaced locations within the first \(m\) symbols of all shores is at most
\[
       C_r\exp[-c_r m/((h+g)s_r(h)^{-1/r})].
\]
If a batch does not fit, enlarging \(C_r\) makes this trivial; lost first/last strips and integer floors cost only fixed factors. On the disjoint product cylinders of (5), the physical chosen lifts have exactly the interior word symbols of every sampled sequence in those cylinders. If all \(r\) stationary sequences on such a product share one word of length \(h\) at these independent locations, the central \(k\) projected dates of the original orbit roots agree to within \(\epsilon\) in diameter. Therefore the union of products from physical tuples with \(K_r<k\) is contained in the symbolic no-match event. Using (5) *once per shore*, then (6), proves the second inequality of (1).

## 4. A lower bound against rectangular all-alignment certification

For shore \(i\) form its length-\(h\) symbolic language \(L_i\) from all length-\(h\) words in arbitrary symbolic lifts at all dates of participating orbit roots. If a single word belonged to every \(L_i\), its central \(k\) positions would supply the forbidden physical common track at suitable independent starts. Thus \(\bigcap_iL_i=\varnothing\) and, setting \(t_i=\sum_{w\in L_i}p_w\), we have \(\sum_i(1-t_i)\ge1\). Every padded cylinder of an actual root of \(X_i\) exhibits only words in \(L_i\) at separated positions in its central interval of length \(m\). If \(J=\lfloor m/(h+g)\rfloor\), the Gibbs minorization bounds the probability of this by \((1-\delta(1-t_i))^{\max(J-1,0)}\); for the first block a trivial factor one suffices. Apply (5), multiply, and use \(1-v\le e^{-v}\) and the complement inequality to obtain (2). There is no assumption of independence between adjacent dates, of positivity of the original *complex* phases, or of any slab representation of the full hard indicator. The covering result is simply positive subadditivity (or the triangle inequality for absolute coefficients).

**Prior-work boundary.** Symbolic longest-common-substring logarithm laws for stochastic mixing sequences predate this argument: Barros–Liao–Rousseau, [Advances in Mathematics 344 (2019), 311–339](https://doi.org/10.1016/j.aim.2019.01.001), and for multiple sequences see [Barros & Rousseau, arXiv:1912.07516](https://arxiv.org/abs/1912.07516). The pressure interpretation of Rényi sums in Gibbs systems is classical. Our use is the native finite periodic, true nonconstant W6 half-weight, physical-diameter (rather than exact symbolic) law with explicit tails, and the universal simultaneous restriction (2). The sibling signed theorem `ce202246` estimates only its particular deterministic two-shore marks, not all the geometrically noncommon probability mass isolated here. Neither (1) nor (2) is a signed trace, a proof of cold BGS, or an exact extreme-value distribution.
