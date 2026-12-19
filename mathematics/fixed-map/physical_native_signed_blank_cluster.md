# A Fourier mass barrier for signed minimal-blank selectors

Registered scope: **BGS-TRACE-948**.

Fix a compact positive macroscopic clock band \(m\asymp N\), the native bare displacement labels \(G_m=\operatorname{Fix}L^m\) of the physical map, and normalized Fourier measure on \(G_m\). Use \(E\) consisting of zero and all displacements having a centered bare blank of at least \(2\lceil\log_\lambda(4N)\rceil\) edges at any simultaneous origin of their displacement orbit. This is the bare support of [the torsion ceiling](physical_native_long_blank_torsion_ceiling.md), not a natural phase-space or independently rerooted pair mask. Let \(f\) be Hermitian, supported in \(E\), with \(f(0)=1\), let \(c=\widehat f(1)>0\), and define \(B_-=\sum_\chi(-\widehat f(\chi))_+\). No pointwise \(f\ge0\) is assumed. Then
\[
 c\,[1-O(N^{-1})]\le C\,\frac{\log(2N)}{N^2}\,(1+2B_-).
\]
In particular a selector seeking \(c\gtrsim N^{-1}\) must have negative Fourier mass \(\gtrsim N/\log(2N)\). This is an exact Fourier requirement, not a lower bound for its negative weighted trace.

## An all-origin cutoff and its cluster count

Choose a periodized smooth even bump \(0\le K_N\le1\) which is one on the middle square of all such blanks, and supported on a square of diameter \(C/N\) around zero. Write \(K_j(v)=K_N(L^jv)\) and
\[
 F(v)=1-\prod_{j\bmod m}(1-K_j(v)),\qquad
 H_j(v)=K_j(v)\prod_{r=1}^R(1-K_{j-r}(v)),\quad R=\lceil C_*\log_\lambda N\rceil .
\]
Then \(F=1\) on \(E\). For any fixed \(v\), regard the \(K_j(v)\) as probabilities of independent active sites on the cyclic index set. \(F\) is the probability of at least one active site. \(\sum H_j\) is the expected number of active sites with no active site among their \(R\) predecessors. Distinct such starts are cyclically separated by more than \(R\). A nonempty active configuration with no start has every consecutive gap at most \(R\); beginning at any active site, the first active site at forward distance more than \(R\) then has distance at most \(2R\), and reverse distance more than \(R\) since \(m>3R\). Thus pointwise
\[
 |F-\sum_j H_j|\le
  \sum_{\{i,j\}:\ \min(|i-j|,m-|i-j|)>R}K_iK_j.
\]

## Finite lattice decorrelation and Fourier control

For fixed \(b>1\), approximate \(K_N\)'s Fourier series by frequencies of length at most \(N^b\), with arbitrarily small polynomial error in the \(\ell^1\) tail (take enough derivatives of the rescaled bump). With \(A=L^m-I\), the finite average of a frequency is zero unless its label belongs to \(A^T\mathbb Z^2\). For frequencies \(|\ell|,|\ell'|\le N^b\), a surviving two-site frequency solves
\[
 \ell+(L^T)^t\ell'=A^T k,\qquad k\in\mathbb Z^2.
\]
Use the stable and unstable coordinates of \(L^T\). The stable component \(k_s\) is \(O(N^b)\), and \(k_u=O(N^b\lambda^{-(m-t)})\). For \(k\ne0\) the product of those components is bounded below, because it is a nonzero constant multiple of the nonzero integer \(2k_q^2-k_p^2\). Hence \(k=0\) if \(m-t>C_b\log_\lambda N\). The equation then forces \(\ell=-(L^T)^t\ell'\); the same invariant shows \(\ell'=\ell=0\) if \(t>C_b\log_\lambda N\). Choose \(R\) larger than these thresholds for the first cutoff. It follows that \(\mathbb E_{G_m}K_iK_j=O(N^{-4})\) at each distant lag, including the Fourier tails. Thus \(\|F-\sum H_j\|_{L^1(G_m)}=O(N^{-2})\).

For the second cutoff, \(H_0\) is an ambient smooth function supported on the support of \(K_N\), with amplitude at most one. For each fixed derivative order its derivative bounds are \(C (RN\lambda^R)^{O(1)}\); each differentiated factor introduces at most the fixed polynomial scale of its composed linear map, and a fixed derivative order only produces polynomially many factors in \(R\). Its ambient Fourier coefficients are \(O(N^{-2})\), and the \(\ell^1\) tail beyond a sufficiently large second polynomial cutoff \(N^{b_2}\) is arbitrarily small. The two cutoffs are chosen in sequence, so there is no circular dependence on \(R\).

Fix a nontrivial character of \(G_m\). For each time \(j\), at most one representative of its rotated class lies below \(N^{b_2}\) (use the exponentially long shortest vector of \(A^T\mathbb Z^2\)). If two such times have cyclic lag \(t\), their representatives solve the same equation above with a minus sign, so their smaller cyclic separation is \(O(\log N)\). For fixed one visit, all others lie within \(O(\log N)\) on the circle. Thus \(\left|\sum_j\widehat{H_j}(\chi)\right|\le C\log N/N^2\) for every nontrivial character, using the ambient coefficient bound and summed tails. Adding the \(L^1\) error gives the same bound on \(\widehat F(\chi)\). Its mean is \(O(N^{-1})\) because \(F\le\sum K_j\) and each mean is \(O(N^{-2})\) by the balanced lattice cutoff.

Finally \(c=\mathbb E_{G_m}fF\) since \(F=1\) on the support of \(f\). The constant term is \(c\widehat F(1)\). The remaining terms are bounded in modulus by \(\max_{\chi\ne1}|\widehat F(\chi)|\,\sum_\chi|\widehat f(\chi)|\); the latter sum is \(1+2B_-\) by \(f(0)=1\) and Hermitian symmetry. This proves the claimed bound for arbitrary signed physical selectors. It neither constrains their negative coefficients weighted by the actual Bloch energy nor identifies a literal form-factor value.

## Sharp bound by a signed zero-mean local marker

This sharper argument supersedes the logarithmic bound above, still for selfadjoint physical f supported on the bare same-displacement E, with f(0)=1 and c=f-hat(1). The claim is
  |c| <= C N^-2 (1+2 B_neg).
A separate endpoint example below shows its order is sharp for c comparable to 1/N. The proof does not give a weighted negative-energy lower bound for all f. Values of m are comparable to N; no upper-clock torsion hypothesis is needed for this section.

### Exact, zero-mean local entry marker

Use fixed eigen-coordinates (s,u) for L, so they evolve as (lambda^-1 s, lambda u). Choose a fixed small inner square |s|,|u|<=a in the RESCALED coordinates (multiply the centered torus lift by N), covering the middle-square image required by the blank lemma; hence any bare blank label has at least one orbit date in this core. Choose a large fixed B, and outer square S=max(|s|,|u|)<B. Use smooth real k_+ supported in S, between 0 and 1, equal 1 on the inner square and 0 sufficiently far from it. Use a smooth nonnegative k_- supported disjoint from k_+, positive on some small open box where both |s|,|u|>B/lambda, so every point there makes a SINGLE visit to S under consecutive integer times. Put k_alpha=k_+-alpha k_- for alpha>=0, and let K_N be its scaled periodic central marker of scale 1/N.

A visit is a date whose centered torus point lies in S_N. A run is a maximal cyclic sequence of consecutive visits, irrespective of whether K_N happens to vanish at some of its dates. Consecutive visit lifts have genuinely linear evolution because the one-step images of S_N lie in the injectivity chart when N is large. An entire-cycle run occurs only for v=0: genuine linear lifts including the seam give L^m v=v in R^2. In any finite run the stable coordinate is bounded from its first date by B lambda^(-distance), and unstable coordinate from its last date by the same bound, in the rescaled coordinates. Fix a positive even J such that B lambda^(-J/2)<a. Thus any run of span at least J contains inner core. Also at any date deeper than J from its entry, an inner core date occurs in the immediately preceding J dates (take J/2 before the current date).

Separate runs are far apart. If visit endpoints of positive lag t lie in different runs, their two short lifts z,z' satisfy L^t z-z'=n with nonzero integer n: if n=0, monotone stable and unstable coordinates keep every intervening date in S_N. Now |n_s| <= C/N, |n_u| <= C lambda^t/N; an integer n != 0 has |n_s n_u| >= c_*, a nonzero quadratic norm up to a fixed factor. It follows that t >= r_* = 2 log_lambda N-C. The same holds for the other cyclic orientation whenever both endpoints are in different runs. In particular runs cannot cross the fixed J-date memory.

Define at each date
  H_j(v)=K_N(L^j v) product_{r=1}^J [1-K_N(L^(j-r) v)].
For each finite run C, summing H_j over C gives W_alpha(C)=1-product_{j in C}(1-K_j) exactly: this is the usual telescoping if the entire past in the run lies inside J; if not, both past products vanish because an inner core visit is among the previous J dates. Previous different runs cannot enter that window. The magnitude |W_alpha(C)| is uniformly bounded in N and run length for fixed alpha: long runs contain a factor 0 and give 1, while shorter runs have at most J fixed factors. On the ambient torus H_0 is a smooth compact scaled marker: for nonzero K_N(v) the finite backward iterates in its definition require no torus wrapping, so after rescaling it is a single fixed function h_alpha on R^2.

Choose alpha to make the ambient mean of H_0 exactly zero. In rescaled R^2 the entry set E_in is the part of S with L^-1 z outside S. Up to the stable and unstable axes (measure zero), each S point belongs to one finite consecutive run; area-preserving entry-to-date changes of variable and the telescoping identity give integral h_alpha = integral_{E_in} W_alpha. At alpha=0 it is positive, as a positive-area set of entries reaches inner core. W_alpha is nonincreasing with alpha pointwise, all factors 1-k_++alpha k_- being nonnegative, and W_alpha <=1. On the open isolated negative-collar entries above W_alpha=-alpha k_-, so the integral tends to minus infinity. Continuity follows from fixed-J smooth H_0 formula on compact support. Fix one resulting alpha, independent of N, to make its integral zero.

### Long-clock saturated union has absolutely summable rare-run corrections

Let F(v)=1-product_{j=0}^{m-1}(1-K_j(v)); despite possible signs in K_j, F=1 exactly if any core is visited, hence on E. We show
  || F - sum_j H_j ||_{L^1(G)} <= C N^-2 .
Except the one entire-cycle point v=0, let R(v) be number of runs. By run telescoping the difference is zero if R(v)<=1 and is bounded by C_1^(R(v)) if R(v)>=2, since each factor product for a run is bounded. The exceptional point has empirical mass 1/D and difference 1.

First, the probability of at least two runs is O(N^-2). For any pair in different runs, circular lag t >= r_*. If r_*<=t<=R_0=C_0 log N, intersection S_N with L^-t S_N has area O(N^-4): the possible wrap shifts n are in |n_s|<=C/N, |n_u|<=C lambda^t/N. For two shifts, nonzero integer difference has |(n-n')_s(n-n')_u|>=c_*, so unstable spacing >=cN and there are at most C(1+lambda^t/N^2) shifts. Each lifted branch has area <= C lambda^-t/N^2 by intersecting the initial stable and final unstable restrictions. This is O(N^-4) after summation because lambda^t >= c N^2. Empirical on G the same bound follows from the balanced cell basis A^-1 L^floor(m/2); cell diameter O(lambda^-m/2) is exponentially small, and the number and total perimeter of the parallelogram branches at t<=R_0 are polynomial. For more distant dates use the following exact Fourier majorant.

A product of two rescaled positive Fejer kernels in the original torus coordinates, with degree <=C N, gives a nonnegative polynomial P_N>=1 on S_N and ambient integral <= C/N^2; take their frequencies a small fixed fraction of N so the whole square lies in the central lobe. At any set of dates whose circular gaps all exceed R_0, the G-mean of the product of shifted P_N is EXACTLY the product of their ambient means, when C_0 is sufficiently large. To verify this, rotate time origin into a gap leaving the first and last dates at least R_0/3 from it. A matching Fourier relation is
  sum_i (L^T)^(t_i) ell_i = ((L^T)^m-I) k,  ||ell_i||<=C N.
In the fixed eigen-coordinates of L^T, geometric endpoint sums give |k_s|,|k_u|<=C N lambda^(-R_0/3). The integer norm product excludes k!=0. If any ell_i!=0, the last nonzero unstable coordinate has magnitude >=c/N, and the preceding terms after factoring out the last power contribute at most C N lambda^-R_0, impossible. Only the all-zero Fourier term survives. This verifies the far pair bound and arbitrary separated joint bound together. A union bound over O(m^2) possible pairs gives P(R(v)>=2)<=C/N^2.

For larger R(v), take one starting date from each run. These are r_*-separated, so greedy circular R_0 packing retains at least ceil(R(v)/C_*) of them for a fixed C_* (each retained date deletes at most 1+2 ceil(R_0/r_*) start dates). Thus for k=ceil(r/C_*),
  P(R(v)>=r) <= binom(m,k)(C/N^2)^k <= (C'/N)^k
by the separated Fourier majorant. For 2<=R(v)<=2C_*, the previously proved pair bound controls E C_1^R = O(N^-2); for larger R(v), summing C_1^r(C'/N)^ceil(r/C_*) gives O(N^-3). This proves the claimed L^1 comparison.

### Uniform Fourier cap and signed mass inequality

With alpha fixed from 7.1, the scaled ambient H_0 has mean zero and smooth compact support. Consequently, for any fixed S>2 and all integer ell,
  |ambient H_0-hat(ell)| <= C_S N^-2 min( |ell|/N, (1+|ell|/N)^(-S) ).
The first bound follows by subtracting the zero mean in the Fourier integral; the second is rescaling and smooth decay. Truncate at a fixed polynomial radius N^b, with total tail O(N^-8) by choosing S large. On any nontrivial G character, small representatives of rotated classes occur only within O(log N) circular dates of a fixed occurrence, by exactly the norm-product test in section 5. There is at most one small representative per date. Moreover they form a subset of a SINGLE ordinary integer L^T-orbit: for time differences of size O(log N), the relation with A^T k implies k=0, by the same stable/unstable endpoint bound (or the exponentially large shortest dual vector vs the polynomial sizes). The sum of the above zero-mean profile along any such integer orbit is O(N^-2), uniformly, since the norm of the iterated representative is comparable to max(lambda^t |ell_u|,lambda^-t |ell_s|). On both monotone sides of their crossing, sum a geometric series below scale N and the decaying geometric series above N. For the trivial character the only small representative at every date is zero, whose coefficient vanishes, and tails are negligible. Thus the Fourier cap O(N^-2) for the rotated sum, plus 7.2, gives ||F-hat||_infinity <= C/N^2, including the mean. As F=1 on E supporting f, exact Fourier pairing gives |c|=|E_G fF| <= (C/N^2)||f-hat||_1 = (C/N^2)(1+2B_neg).

### Sharpness and the actual cost of the obvious uniform correction

Take a tiny smooth torus bump at scale N^-1 and let K be its convolution with its adjoint, normalized by K(0)=1. Its Fourier spectrum is nonnegative. The radius can be a fixed small enough multiple of 1/N that every support point evolves in the native centred chart throughout the full +/-ceil(log_lambda(4N)) dates; hence each rotated support is a subset of E. Its G-mean is c_K/N^2+negligible, c_K>0. The signed f=sum_{j<m} K(L^j v) - (m-1) delta_0(v) has f(0)=1, c comparable to m/N^2 and total negative Fourier mass <=m-1. Thus the order of the lower bound is attained for m comparable to N.

For this EXPLICIT construction the negative actual energy is asymptotic to m-1 under only the all-compatible cap and C_phys(0)=1+o(1): write g=sum rotated K-hat>=0 and negative coefficients as (m-1)/D - min(g,(m-1)/D). On the polynomial set of all rotated character classes admitting an ambient representative within a fixed large N^b, the energy of the subtracted minimum is at most (m-1) N^2 |set|/D, exponentially small. Outside it the energy is bounded by N^2 times the Fourier tail of g, which is o(1) from fixed smooth scaling. Thus this correction incurs actual negative weighted energy (m-1) C_phys(0)+o(1), and order N^2 when divided by c. Other f may concentrate their negative frequencies very differently; the sharp unweighted mass bound does not determine that physical weighted energy.
