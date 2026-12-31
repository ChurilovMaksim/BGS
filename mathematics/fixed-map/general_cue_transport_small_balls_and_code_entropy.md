# CUE transport small balls, orbit code entropy, and a logarithmic obstruction for deterministic-source microscopic heat

**Scope.** General all-dimensional theorem at density one: no deterministic array, even modulo arbitrary global rotations, has order-one microscopic matching distance to a positive-probability Haar-CUE sample. Uniform small-ball bounds yield a codebook entropy lower bound. This is a geometric and probabilistic obstruction to global relaxation at fixed microscopic time, not an obstruction to weak common-origin Sine_2 convergence. It applies to the actual deterministic frozen spectrum without changing the map. This proof uses neither Fisher information nor a spectral-gap estimate.

## 1. Definitions and statement

Let Q_N denote the CUE point law on the circle R/NZ (N points, expected intensity one). For two N-point multisets X,Y, let

d_N(X,Y)=min_sigma N^{-1} sum_{i=1}^N dist_circle(x_i,y_sigma(i)), 
d_orb(X,Y)=min_{a in R/NZ} d_N(X,Y+a).

Both minima exist; the first is the W_1 distance between the corresponding probability empirical measures. Let C be any deterministic finite nonempty codebook of N-point multisets, of cardinal K, and define B(C,d) by min_{Y in C} d_orb(X,Y)<=d.

For an integer m>=2, write L=N/m and sigma_L^2=Var_{Q_N} count([0,L)). Assume sigma_L>=1. Let p=1/64 and a=p sigma_L/64. Then whenever 0<=d<=a/4,

Q_N(B(C,d)) <= min(1, 2K(2Nm+1) exp(-p m/16)).                  (1)

All constants are absolute. No gap, simplicity, or regular-spacing premise is imposed on the templates; K may depend on N. In particular there are absolute c,C>0 such that uniformly in N, deterministic X, and 1<=d<=c sqrt(log N), for sufficiently large N,

Q_N{Y : d_orb(X,Y)<=d} <= C N^2 exp[-c N exp(-C d^2)].             (2)

The constants in the allowed range can be chosen to keep the exponent at least a positive power of N. Conversely the evenly spaced clock template has E_{Q_N} d_orb(X,Y)<=C sqrt(log N); the logarithmic square-root scale is optimal up to constants among all deterministic single templates.

For ANY law P_N on N-point sets and ANY codebook C, if E_{P_N} min_{Y in C} d_orb(X,Y)<=d/2, then

D(P_N || Q_N) >= (1/2)[p m/16 - log(2K(2Nm+1))]_+ - log 2,      (3)

with the same choice of m,L,d as (1). In particular for bounded per-point mean matching cost to exp(o(N)) deterministic codewords modulo rotation, the specific relative entropy is bounded away from zero. If mean matching cost is O(sqrt(t_N)) with t_N=o(log N), the single-codeword estimate is N^{1-o(1)} for total relative entropy. More generally (1) gives a uniform nontrivial tradeoff for growing K and d whenever log K=o(N exp(-C d^2)).

## 2. CUE count estimates, including both tails

The projection kernel in unfolded coordinates has squared modulus 
|K_N(x,y)|^2=(sin(pi(x-y))/(N sin(pi(x-y)/N)))^2.
For an interval length 0<L<=N/2, integrate |K_N(x,y)|^2 over the interval and its complement. For each displacement u in [0,L], the two oriented boundary crossing portions have size u, hence

sigma_L^2 >= (2/pi^2) int_0^L sin^2(pi u) du/u 
>= pi^{-2} sum_{j=1}^{floor(L)-1} (j+1)^{-1}.

Indeed N sin(pi u/N)<=pi u, and integrating sin^2(pi u) over each full unit interval gives 1/2. For all L sufficiently large this is >= c0 log L with an absolute c0.

The compressed projection kernel on the interval is a finite-rank positive contraction; the generating function of its count is det(I+(z-1)K_I), by the determinantal correlation expansion. Thus the count is a sum of independent Bernoulli variables with respective eigenvalues of K_I as probabilities. Let Z be its centered count and sigma^2 its variance. Independence and the fact E(B-EB)^4<=Var(B) give E Z^4<=sigma^2+3sigma^4<=4sigma^4 for sigma>=1. Hölder interpolation yields E|Z|>=sigma^3/(E Z^4)^{1/2}>=sigma/2. Since EZ=0, E Z_+=E Z_- >=sigma/4. On the other hand E Z_+ <=sigma/8+sigma sqrt(P{Z>=sigma/8}) by Cauchy-Schwarz; same for negative part. Therefore both

P{Z>=sigma/8}>=1/64,    P{Z<=-sigma/8}>=1/64.                     (4)

No CLT or asymptotic distribution is used. Negative association of counts in disjoint cells follows from the continuous determinantal negative-association theorem (Russell Lyons, *Determinantal Probability: Basic Properties and Conjectures*, arXiv:1406.2707, Theorem 3.7, preprint p.15, https://rdlyons.pages.iu.edu/pdf/icm.pdf). Its hypotheses hold because the CUE kernel is a finite-rank orthogonal projection on a compact circle. Negative association for all decreasing bounded functions follows from that for increasing functions by negating two factors; the product expectation inequality for finitely many nonnegative functions of the same monotonicity on disjoint cells follows by induction. This is the only external theorem used.

## 3. Uniform exponentially small probability of matching a given cell count vector

For an equal partition into m cyclic half-open cells of length L, let V_j be Q_N counts. Fix arbitrary nonnegative integer vector n_j. At least m/2 indices either have n_j<=L or have n_j>=L; choose ONE of these two classes, of size M>=m/2, resolving equality any way. Put J_j=1_{V_j>=L+sigma/8} in the first case, or 1_{V_j<=L-sigma/8} in the second. These have probabilities >=p by (4). All J_j have the SAME monotonicity in the respective cell counts; this is important. By negative association,
E exp(-s sum J_j)<=prod E exp(-s J_j)<=(1-p(1-exp(-s)))^M.
At s=log 2, Markov gives
P{sum J_j<=pM/2} <= exp[(log2)pM/2-pM/2]<=exp(-pM/8).
Here log2<3/4. On each J_j=1, |V_j-n_j|>=sigma/8. If sum_j|V_j-n_j|<=a m with a=p sigma/64, then sum J_j<=p m/8<=pM/4<=pM/2, so the cell-discrepancy event has probability <=exp(-p m/16), uniformly over n.

## 4. Random boundary transport and continuous rotations, with no union over arbitrary matches

For a fixed partition phase b uniform on [0,L), a matched pair at circular distance r falls in distinct cells only if some grid boundary crosses a chosen shortest connecting arc; by the union bound or counting expected crossings, the probability is <=min(1,r/L). Each such pair adds at most 2 to the L1 count-vector discrepancy. Thus for any X,Y (including repeated points) and any minimum matching of them,
E_b sum_j |V_j^b(X)-V_j^b(Y)| <= 2m d_N(X,Y).
If d_orb(X,Y)<=d, align a minimizing rotation of Y first; alignment and matching can be selected before the observation phase is sampled. When d<=a/4, the cell-discrepancy event <=am has conditional probability at least 1/2 by Markov. It follows pointwise for X in B(C,d) that the randomly phased partition admits some codeword and some shift fitting the L1 cell budget with probability at least 1/2.

For any FIXED phase b and codeword Y, the count vector of its rotated copy is piecewise constant in the single rotation parameter. Changes occur only at the at most Nm boundary-event rotation values; even including both side limits and exact boundary values there are at most 2Nm+1 possibilities. This holds regardless of coincidences. Thus the CUE probability for existence of any rotated codeword with discrepancy <=am is at most K(2Nm+1) exp(-pm/16) by section 3 and a finite union. Integrating over b and using the pointwise lower bound 1/2 proves (1). This argument does not attempt to compare a deterministic chosen rotation to a random CUE origin, which could give a false one-point inference.

For (2), choose a target L0=A exp(A d^2) with A an absolute large constant so that all L>=L0 have sigma_L>=1 and d<=p sigma_L/256. Let m=floor(N/L0) and assume L0<=N/4. Then m>=N/(2L0), L=N/m lies in [L0,2L0], and (1) implies (2). Restricting d<=c sqrt(log N) with c small ensures L0<=N^{1/2} for large N. Even without (2), (1) is exact in its range.

Conversely, using any fixed cut of the circle, the line-transport coupling cost to the evenly spaced clock is bounded by the integral of the absolute difference of the two cumulative distribution functions. The clock count differs from t by at most 1 for an arc [0,t), while Q_N centered count has mean zero and variance <=C log(2N) uniformly t: integrate the two crossing portions in the circle difference variable, bounded in total by 2u for 0<=u<=N/2, and use |K_N(u)|^2<=min(1,1/(4u^2)). Divide the cumulative count difference integral by N. Cauchy-Schwarz gives E d_N<=1+C sqrt(log(2N)), and min over rotation or circle distance only decreases the cost.

## 5. Relative entropy and deterministic-source microscopic heat

If E_P min orbital cost<=d/2, then P(B(C,d))>=1/2 (for d>0). The binary relative-entropy lower bound gives D(P||Q)>=P(B) log(1/Q(B))-log2, also valid if Q(B)=0 and P(B)>0. Apply (1) to obtain (3). For fixed mean transport budget, choose a fixed sufficiently large L0; m is comparable to N. The template can vary arbitrarily with N, and the proof is not an entropy argument about finite windows or convergence of local count histograms.

For standard beta=2 circular Dyson on the unfolded circle of length N, lifted ordered cyclic coordinates x_1<...<x_N<x_1+N follow Brownian marginal noise of unit variance t plus drift (pi/N) sum_{j!=i} cot(pi(x_i-x_j)/N). The drift is minus the gradient of the convex function -sum_{i<j} log sin(pi(x_j-x_i)/N) on this convex lifted alcove. Two independent processes X_t,Y_t from the SAME deterministic simple x satisfy by Ito and drift monotonicity
E N^{-1} sum_i |X_i(t)-Y_i(t)|^2 <=2t.
Projection of positions to the circle and Cauchy-Schwarz imply E d_N(X_t,Y_t)<=sqrt(2t); the circular distance can only be smaller. The drift inequality follows by localization in the open alcove with the sum-of-squares martingale under stopping, and passage from noncolliding continuous trajectories (standard Dyson beta=2 eigenvalue diffusion) by Fatou. The estimate extends to repeated initial points by limits of simple configurations and continuity of the unitary Brownian transition law. Choosing a deterministic realization y_t of the second marginal with mean matching cost at most sqrt(2t)+arbitrary epsilon gives a single deterministic codeword for the entire law of X_t. The same bound in orbital distance holds under ANY common shift of X_t, even if the shift is random or source/sample-dependent. Therefore for t fixed positive the specific KL gap from CUE is positive uniformly over all deterministic source spectra, including the actual BGS spectrum. At t_N=o(log N), t_N>=1, use d=4 sqrt(2t_N)+1 in (3) and L0=A exp(A d^2) to get D>=N^{1-o(1)}. For a finite family of deterministic templates evolving through respective independent heat laws, one codeword per template yields the stated codebook tradeoff. This is a transport-small-ball mechanism distinct from the separate Fisher lower bound.

No claim of a positive KL density at times tending to infinity is made; global entropy obstructions can coexist with convergence of all bounded local common-origin tests. The deterministic native spectrum itself is not claimed to have the Haar distribution or to fail weak Sine_2. The signed Half/J2/native V_N limits remain open.
