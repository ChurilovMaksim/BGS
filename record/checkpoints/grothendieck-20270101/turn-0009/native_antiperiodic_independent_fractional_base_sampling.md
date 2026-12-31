# Independent fractional-base sampling before anti-compatible pulses

**Scope.** Companion to `native_antiperiodic_root_independent_pulse_factorization.md` (SHA `4c2334ea1d6c86e60180bb90b1094d2e9bc24489df42860f1f1c5f72c441f3be`). The true uniform anti-compatible root law allows independent, locally nearly uniform **fractional** physical-center base sampling before the independent inner pulse variables. In particular a quantitative local paired- or marginal-channel gap on a small ball of bases, if proved, can be used without proving a gap at every background base or making an ergodicity assumption about the surviving trajectories. This does not give independent opposite bases, a free ordinary Weyl conjugation, or the missing gap itself.

## 1. Independent pre-shifts preserving the actual anti-root law

Use the preceding $x\in\ker(L^h+I)$ uniform, target dates $t_i\in[0,h)$, logarithmic spacing at least $2J+2$, with $J=C_0\log N$ enlargeable by a fixed factor. Before drawing the independent inner winding variables $b_i$, draw independent outer variables $w_i$ uniformly from $[-W,W]^2\cap\mathbb Z^2$ for a fixed polynomial $W=N^\gamma$ (integer rounding harmless). Set

$$\widetilde x=x+\sum_i L^{-t_i}(L^h+I)^{-1}w_i\pmod{\mathbb Z^2}.$$

Every summand is an anti-compatible root shift. For each fixed realization of $w_i$, $\widetilde x$ is uniform when x is uniform. In fact (conditional) uniformity remains true without any claim that its resulting half-return matrices are independent. Treat all these outer shifts **exactly** as a new physical background $\widetilde x$. Do not approximate its chronological terminals and do not infer that the outer gates themselves were independently prescribed in that background. Conditional on $x$ and all $w_i$, the subsequent inner variables $b_i$ are independent, and the preceding true inner-pulse factorization applies uniformly in this now fixed anti-compatible background.

At target date $t_i$, the ith outer shift has lift $(L^h+I)^{-1}w_i=P_s w_i+O(W\lambda^{-h})$, where $P_s$ is the stable real eigenprojection of L (the unstable contribution is exponentially small; the stable multiplier differs from one exponentially). All other outer shifts admit the same centered lift formulas as the preceding source, and by separation their total norm at this target is at most $C W\lambda^{-2J}$. Consequently in the torus metric

$$\operatorname{dist}(\widetilde x_{t_i},\ x_{t_i}+P_s w_i)\le C W(\lambda^{-h}+\lambda^{-2J}).\tag{1}$$

Choose $C_0$ large enough to make this $O(N^{-D})$ for any fixed desired $D$. Thus, conditional on x, the target bases modulo integer deck changes are uniformly small perturbations of independent translations of the projected lattice distribution; both signs remain exact opposites on the two shores. Outer-variable changes of all the intermediate chronological unitary factors are allowed and retained.

## 2. Quantitative equidistribution of the projected lattice

$L=(3,-4;-2,3)$, $\lambda=3+2\sqrt2$ and $P_s=(\lambda I-L)/(\lambda-\lambda^{-1})$. For $k=(k_1,k_2)\in\mathbb Z^2\setminus\{0\}$, direct multiplication gives

$$P_s^\mathsf{T}k=(k_1/2+k_2/(2\sqrt2),\ k_2/2+k_1/\sqrt2).$$

At least one component has nonzero irrational coefficient. By the quadratic algebraic norm, for this component its distance to the nearest integer is $\ge c/(1+|k|)$: write the component minus the nearest integer in the form $(a+b\sqrt2)/4$ with integers a,b, b nonzero. Its product with the algebraic conjugate has absolute value at least $1/16$, and the conjugate is bounded in absolute value by $C(1+|k|)$ since the original nearest-integer difference is at most $1/2$. Therefore

$$\left|\mathbb E_w e(k\cdot P_s w)\right|
=\prod_{j=1}^2\left|(2W+1)^{-1}\sum_{q=-W}^W e(q(P_s^\mathsf{T}k)_j)\right|
\le C(1+|k|)/W.\tag{2}$$

This is uniform in arbitrary center translates. Let $0<r<1/10$ and choose one fixed smooth nonnegative bump bounded by one, compactly supported in the Euclidean unit ball and with positive integral. Scale by r and translate into a given torus ball of radius r (center arbitrary, periodize). Its integral is $c_1r^2$, and the weighted Fourier sum $\sum_{k\ne0}(1+|k|)|\widehat f(k)|\le C/r$ by elementary scaling, Fourier integration by parts of sufficiently high fixed order and summing the lattice shells. From (2):

$$\mathbb P_w(y+P_s w\in B_r(y_0))\ge c_1r^2-C/(Wr)\ge (c_1/2)r^2\tag{3}$$

when $W\ge C_1 r^{-3}$, uniformly in y, $y_0$. With (1) at error $<r/2$, use balls of half radius for the independent target events. Conditional on x these events are independent, each of probability at least $c r^2$, and guarantee that the actual realized base $\widetilde x_{t_i}$ belongs to the prescribed full ball. No independence of other outer variables or chronological terminals is asserted in this conditional event statement.

## 3. Stability budget for a hypothetical favorable base gap

The all-base scalar-free logarithmic derivative bound of `native_fast_fixed_winding_holonomy_flatness_and_multiplicativity.md`, SHA `81400a4538307d3de6fc3b711b7cc427568dc9987e0c028a533fdddb5bf51743` equation (8), and the actual leaf tails imply for relative stable or unstable displacement d, arbitrary bases y,y+v and all truncation clocks p,

$$\|S(y+v+d,y+v)-S(y+d,y)\|_{op}\le C|d|\left[\frac{|v|}{N}(1+p)^2(\Lambda/\lambda)^p+\lambda^{-p}\right],$$

and similarly T. Here $\Lambda=\lambda e^{C_\tau\tau}$ is the already certified homogeneous seminorm growth constant, so $b_1=\log\lambda/\log\Lambda>.99$. Take $p=\lfloor\log(N/|v|)/\log\Lambda\rfloor$ (the v=0 identity is exact). The finite derivative and both tail terms are bounded by $C|d|(1+\log(N/|v|))^2(|v|/N)^{b_1}$, uniformly for $0<|v|\le1$. Applying to d=s_b,u_b and telescoping fixed deck $G_b$ gives

$$\|H_b(y+v)-H_b(y)\|_{op}\le C |b|(1+\log(N/|v|))^2(|v|/N)^{b_1}.\tag{4}$$

Use compatible local real base lifts; arbitrary integer changes conjugate by the known Weyl chart and only rotate a scalar. The induced adjoint channel and any fixed tensor degree lose at most a fixed multiple of this same modulus. In particular at polynomial winding radius $R\le N^\beta$, a hypothetical collective (or marginal) channel complement gap $g_N$ at one base $y_N$ persists at least $g_N/2$ on the actual torus ball of radius r whenever

$$C N^\beta(1+\log(N/r))^2(r/N)^{b_1}\le g_N/2.\tag{5}$$

This is because the appropriate Haar/permutation invariant subspace is preserved by fixed chart unitaries; for an opposite-base scalar complement the same statement applies. With $r=N^{-\alpha}$, $g_N\ge N^{-a}$ it suffices to take fixed $\alpha>(a+\beta-b_1)/b_1$; if $\beta=1+10^{-62}$ and the gap is inverse-polylog this can be a tiny positive exponent. Choose $W\gg N^{3\alpha}$ and then the enlarged log spacing so (1) is much smaller than r and the inner-pulse RMS error remains $o(\sqrt N)$. There are still $k\asymp N/\log N$ targets on any proportional half interval.

Conditional on outer variables and x, the inner-pulse mean channels are independent across dates as before. Each of the independent good target events guarantees a gap at least $g_N/2$ at that date, and all other mean channels/intervening exact unitaries are contractions on the prescribed invariant complement. Thus the **conditional** product norm bound $\prod_i(1-g_N/2)^{\mathbf 1_{\rm good,i}}$, averaged over the outer draws and arbitrary x, is at most $(1-c r^2 g_N)^k$. This implication is valid even though the intervening terminals depend on all outer draws: condition first, use deterministic norm contractivity, then average the independent good-event lower bounds. If $a+2\alpha<1$, this is smaller than every inverse polynomial. The assertion applies either to the actual paired nonscalar complement (then directly the signed seam bound) or to a marginal same-sign balanced degree-two complement (then the marginal frame-potential bound, and the Cauchy-Schwarz criterion of the main discussion using independent inner blocks; if conditioning on outer variables, use the same conditional bounds before averaging).

**Limit and adverse gauge control.** The genuine missing input remains any such true base-specific quantitative collective/marginal gap. This theorem only makes the base-frequency condition inexpensive. In particular placing compensating labels $L^{-D}z$ and $-L^Dz$ at dates $t-D,t+D$ produces two anti-root translations whose sum is *exactly zero*. Their apparent intermediate integer base change is merely a deck gauge, with compensators also conjugating the chronological gates. It cannot give an ordinary-relative Weyl conjugation for free. The construction above samples actual fractional bases, not independent integer gauge choices or independent signs.
