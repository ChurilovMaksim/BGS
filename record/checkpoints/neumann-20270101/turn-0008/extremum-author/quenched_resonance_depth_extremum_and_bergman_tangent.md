# A sharp deep-resonance extremum and a physical Bergman tangent, even though the cold law is not Sine

The original unitary is never replaced by Haar. We prove that the *single frozen physical short-pulse port* has the entire mean radial census even when closed labels lose intensity, that the logarithmic first moment of deep resonance widths has a universal sharp additive maximum, and that equality forces an entire Gaussian analytic resonance tangent. The non-Sine native arithmetic corridor attains this maximum and has the same Bergman tangent as Sine. This is a true positive asymptotic mechanism for an open probe, not a proof of the literal fixed-strength closed BGS conjecture.

## 1. Complete radial census for one frozen native port, with no no-loss assumption

Use the notation of d67a6082: radian unfolded coordinates, active zeros of the scalar inner transfer function including its obligatory disk-center zero, cancelled exact dark poles separately at depth zero; original dimension N. Write P_r for the usual circle Poisson kernel of mean one against normalized angular measure, and P_lambda for the kernel centered at the argument of a disk zero lambda (P_0=1). Let b=-N log|lambda|, r=exp(-y/N), and
\[
 D_{y,N}(\theta)=N^{-1}\sum_{b\ge y}P_\lambda(\theta).
\]
Its angular integral is exactly the actual fraction of depths at least y. For 1<=y<=N there are two pointwise deterministic bounds, with absolute constants,
\[
  D_{y,N}\le C y^{-1}[-\log|S(r e^{i\theta})|],\qquad
  D_{y,N}\le C\{\Re H^0(r e^{i\theta})+1/y\}.                       \tag{1}
\]
Here H^0 is the equally weighted closed-label field of the *same* unitary (with repetitions). For b>=y, |lambda|<=r and
\(|1-r\bar\lambda e^{i\theta}|\le2|1-\bar\lambda e^{i\theta}|\).
Using \(-\log|B_\lambda(z)|\ge(1-|B_\lambda(z)|^2)/2\) and the disk automorphism identity bounds each contribution from below by \((1-r^2)P_\lambda(\theta)/8\). Summing establishes the first inequality of (1). For the second, \(P_\lambda\le4P_{r\lambda}\) for these same zeros, and the Poisson semigroup makes their total at most four times the Poisson convolution of the positive full winding measure. The signed difference between the winding measure and the equally weighted active closed eigenangles has interval discrepancy at most 1/N (monotone boundary phase and its successive crossings). Thus integration by parts against the smooth Poisson kernel bounds the convolution discrepancy by \(C\operatorname{TV}(P_r)/N\le C/y\); the inactive closed-label measure is nonnegative.

For a genuine frozen TRACE2011 pulse on the original tower, write e_j=N|v_j|^2 in a fixed eigenbasis. Partition the angular circumference 2 pi N into comparably sized bins of unfolded radian length at most y, with O(N/y) bins. By the conditional-projector variance argument of 63e45eb4 (B), for each fixed integer y>=2 simultaneously, almost surely,
\[
 \limsup_N N^{-1}\sum_{m_I>0}\frac{(\sum_{j\in I}e_j-m_I)^2}{m_I}
       \le C/y .
\]
Here m_I counts labels with multiplicity. Bins with marked mass below m_I/2 therefore carry at most C/y of all unweighted labels in limsup. Inside a bin the maximum and minimum of P_r at every evaluation angle differ by a factor at most e: its angular log derivative in unfolded radians is bounded by 1/[N sinh(y/N)]<=1/y. The contribution from good bins to Re H^0 is consequently at most 2e times the genuine marked Re H. The bad contribution is positive and its angular mean is at most C/y in limsup. Therefore on E={|S(r exp(i theta))|<=epsilon}, epsilon<=1/5, the integral of the second bound (1) is at most C Pr_theta(E)+O(1/y) in limsup, since Re H <=(1+epsilon)/(1-epsilon) there. On its complement the first bound costs C log(1/epsilon)/y. At any fixed height, the genuine frozen angular law on a tagged subsequence is the same canonical marked limit as under a true Haar direction (63e45eb4). Portmanteau for the closed small disk and the Haar estimate (1) of d67a6082 (or that estimate with epsilon increased infinitesimally before taking the limit) bound the limsup of the rare probability by C(epsilon y+sqrt(epsilon y)). With epsilon=min(1/5,y^-3), using compactness of the tagged laws, we obtain the unconditional, *single frozen port* estimate
\[
    \limsup_N\eta_{N,v}([y,\infty])\le C\frac{1+\log y}{y},\quad y\ge2.          \tag{2}
\]
Monotonicity transfers the integer bound to real y. No total-variation replacement of a design by Haar, global log-Lipschitz bound for -log|S|, or angular count-square UI for the closed spectrum is used.

On compact positive-depth intervals the interior zero process converges by the local Schur law and Hurwitz; the all-moment compact-box anti-crowding of maintained TRACE2038 applies to this very same frozen pulse for arbitrary deterministic input. Hence local zero counts are UI there. Integrating a compact angular weight transfers the local mean to the actual quenched empirical radial measure (the common angular origin ranges over the entire circle). Since the true limiting meromorphic inner field has no exponential factor (d67a6082), the interior intensity per unit radian-center length is da times kappa(db) with 2 pi kappa((0,infinity))=E V. Formula (2) prevents missing mass at infinity even when closed labels lose local mean. Total unit mass gives on every true tagged subsequence, almost surely over the single choice of ports, the **full** quenched radial convergence
\[
           \eta_{N,v}\Rightarrow (1-\mathbb E V)\delta_0+2\pi\kappa(db).
                                                                            \tag{3}
\]
Thus quenched true finite Jensen averages at every fixed y converge to J(y)=2 pi integral min(y,b) kappa(db), even though their pointwise logarithms were not interchanged with the design. Together with 583fb4e7, (3) also implies that on any such subsequence the iterated (dimension first) super-Heisenberg normalized Hilbert--Schmidt survival and the eigenvalue-sum survival both tend to 1-EV; their difference disappears. Indeed the latter at fixed L has limit integral exp(-2L b) against (3) (a possible extra center zero has zero weight), while the former is the truncated first-return moment identity. Nonnormality at any fixed time is not being discarded.

## 2. Absolute sharp second-order depth budget; no unmarked regularity input

For any canonical true-port cold limit, let H=(1+W)/(1-W), H^0 be its unmarked anchored field with the same escaped scalar, and x the real unfolded locations *with multiplicities*. If W is identically 1 the H chart would be singular, but it does not occur: every canonical H at a positive height is finite (equivalently the annealed positive-real tail below). The positive real kernel of H is \(2y/[y^2+(t-x)^2]\) per true independent unit exponential label. The difference field equals the conditionally L²-convergent analytic sum
\[
       H(z)-H^0(z)=2i\sum_x\frac{G_x-1}{z-x},\qquad G_x\ \text{independent Exp}(1).
\]
Use one term per label, not a fresh mark per observation. Define L(y)=-E log|W(iy)|=J(y) and \(c_*=(\log2+\gamma_{\rm Euler})/2\). For **every** true limiting law, even with unmarked density loss,
\[
         \limsup_{y\to\infty}\big[J(y)-\tfrac12\log y\big]\le c_*.             \tag{4}
\]
If the event of component density and escaped anchor (Lambda,G) different from (1,0) has positive probability then the expression in (4) tends to minus infinity. Equality as a limit in (4) holds **if and only if**
\[
 D_y=\sqrt y\,[H^0(iy)-1]\longrightarrow0\ \text{in probability},
 \qquad \{\log(1+|D_y|):y\ge y_0\}\ \text{is asymptotically uniformly integrable}.      \tag{5}
\]
Here and below asymptotic UI means \(\lim_{A\to\infty}\limsup_{y\to\infty} E[X_y\mathbf 1_{X_y>A}]=0\) for a nonnegative family. Condition (5) already forces (Lambda,G)=(1,0) almost surely. These statements have no pair-count moment premise.

**Scale-sharp small ball.** Universally for y>=1 and 0<epsilon<=1/4,
\[
       \Pr(\sqrt y\,|H(iy)-1|\le\epsilon)\le C\epsilon^{2/7}.                     \tag{6}
\]
Let t=epsilon^{2/7}, M=t^{-1} and k count labels in [-My,My]. On k<ty the expected positive real part of H contributed in this region, including the indicator of this low count, is at most 2t by conditioning on the positions and the scalar. The far positive contribution has unconditional expectation at most C/M by Campbell and unmarked mean intensity <=1/(2 pi). On the event in (6), Re H>=3/4, so the low-count part costs C(t+1/M). On k>=ty condition on all nonselected marks and on the positions. Each of the k remaining independent exponentials has real coefficient at least 1/(M²y). A sum of k independent exponentials scaled by coefficients >=a has density bounded by C/(a sqrt k): for k=1 this is direct, and for k>=2 Fourier inversion uses the characteristic function product dominated by (1+a²s²)^(-k/2), whose integral is O(1/(a sqrt k)) by the beta integral (or an elementary Gaussian bound near zero and dyadic tails). Thus the high-count part of (6) costs at most C M² epsilon/sqrt t. Substitution proves the assertion. This excludes escaping negative log mass of \(\sqrt y|H(iy)-1|\) *uniformly in y*. It is not a two-dimensional density assumption about the spectrum.

At each positive height E log|H+1|=log 2 exactly. In finite circles H+1 has no zero and value 2 at disk center, so Jensen applies. Its logarithm has no negative part since Re H>=0; and it is uniformly integrable in the limit because \(\Pr(|H|>s)\le C/s\) for s>=2, uniformly over circle radii and all probability spectral measures. To see the bound average the nonnegative harmonic real part of H/(s+H), equal to 1/(s+1) in mean; on |H|>=s it is at least 1/4. The same canonical-law passage yields the equality. In particular with \(T_y=\sqrt y[H(iy)-1]\) we have exactly
\[
      J(y)-\tfrac12\log y=\log 2-\mathbb E\log|T_y|.                              \tag{7}
\]

**The true mark-noise tangent.** On almost every stationary unmarked component the rescaled counting measure of all labels, \(y^{-1}\sum_x\delta_{x/y}\), tends vaguely to \(\Lambda\,du/(2\pi)\), with both one-sided densities; growth is bounded linearly on retained large symmetric intervals on each fixed realization. Conditional on the entire unmarked array and its tag, the functions
\[
    M_y(z)=\sqrt y\,[H(yz)-H^0(yz)]
\]
converge in law on compact subsets of the upper half-plane to \(\sqrt\Lambda\,\mathcal G(z)\), where the centered proper Gaussian analytic field has covariance
\[
      E\mathcal G(z)\overline{\mathcal G(w)}=\frac{4i}{z-\bar w},
      \qquad E\mathcal G(z)\mathcal G(w)=0 .                                      \tag{8}
\]
Indeed the largest absolute coefficient on a compact is O(y^-1/2), the covariance sums tend to the integrals of the Cauchy kernels against the above uniform measure, and the tails are uniformly O(1/R) beyond |x|/y>R by dyadic growth. Integration over the real line by closing a contour gives (8) and the zero unbalanced covariance (the two same-half-plane poles cancel, also for the coinciding endpoint by continuity). Lindeberg follows from finite second moments, maximal coefficient tending to zero, and bounded limiting sum of squares. Conditional second-moment bounds on a slightly larger compact and the analytic submean inequality give compact-open tightness. Removing any fixed finite list of marks has vanishing effect; by conditional approximation with finite-mark cylinder functions this convergence is stable against every bounded fixed observable of the original tagged and marked configuration. In particular if Lambda=1 the limiting Gaussian is independent of such data; for bounded deterministic functions of the unmarked array *varying with y*, conditional characteristic-function convergence still gives the joint independence statement along subsequences whenever the latter observables converge in law. The unconditional estimate \(E|M_y(i)|^2\le2\) follows directly from independence and Campbell.

The original high-height field converges in probability to Lambda+iG/pi in the H chart by the invariant-projection identity of 642bd09c (with its vacuum convention). Thus if (Lambda,G)!=(1,0) on positive mass, |T_y| diverges in probability on this event. Estimate (6) and truncation imply E log|T_y| tends to plus infinity. Otherwise Lambda=1,G=0 almost surely. On every sequence y->infinity take a further subsequence where D_y converges in law on the complex plane compactified by infinity to some D. By (8) and bounded conditional characteristic functions, (D_y,M_y(i)) converges jointly to (D,Z), with Z independent proper complex normal of variance 2. Thus T_y converges on the same compactification to D+Z with infinity absorbing. The universal negative-log UI (6), and truncation of the positive log, give
\[
 \liminf E\log|T_y|\ge E\log|D+Z|\ge E\log|Z|=(\log2-\gamma_{\rm Euler})/2 .
\]
For the middle inequality average over the uniform angle of Z: with its radius R, the conditional mean of log|D+Z| at D=d is E log max(|d|,R), uniquely minimized at d=0 since all positive radii have strictly positive density. Infinity gives plus infinity. This proves (4). Equality along all y forces all such subsequential D=0, hence D_y->0 in probability. Then T_y tends in law to Z; convergence of its total log means and (6) force UI of the positive logarithms, by truncation. Since \(E|M_y(i)|^2\le2\), \(\log(1+|M_y(i)|)\) is itself UI. The triangle inequality and \(\log(1+a+b)\le\log(1+a)+\log(1+b)\) transfer positive-log UI in either direction between T_y and D_y. Conversely (5) plus (6),(8) gives convergence of both logarithmic parts, proving the iff. Here replacing log^+ by log(1+|.|) only adds a bounded difference.

There is also a leading-order mixed-component form
\[
      \limsup_{y\to\infty}\frac{J(y)}{\log y}\le\tfrac12\Pr((\Lambda,G)=(1,0)).
\]
Indeed (6) gives a uniform integrable negative-log error in (7). On the complement of (1,0), for any fixed delta>0 the probability of \(|T_y|\ge y^{1/2-\delta}\) tends to the mass of that complement or more, by the nonunit high-height limit and then a small fixed cutoff. Truncate the lower bound for \(\log^+|T_y|\) accordingly. Equality of the leading term alone is weaker than equality in (4).

## 3. Equality forces a Bergman tangent; the true non-Sine 41-adic corridor attains it

Under (5), the rescaled unweighted analytic functions \(D_y(z)=\sqrt y[H^0(yz)-1]\) tend to zero in probability uniformly on every compact of the upper half-plane. Indeed for z=x+is, stationarity makes its single-point law that of \(D_{ys}(i)/\sqrt s\). On compact ranges 0<s_0<=s<=s_1 the expectations of the nonnegative \(\log(1+|D_y(z)|)\) tend uniformly to zero by (5); area integration and submean bounds for that subharmonic function yield the claim on smaller compacts. Therefore the *full* rescaled marked analytic functions \(\sqrt y[H(yz)-1]\) converge stably on compact subsets to (8) at Lambda=1. Equivalently \(2\sqrt y W(yz)\) has the same limit, since H(yz)+1 tends locally to 2. Hurwitz--Rouché gives the unweighted zero point-process limit for actual resonance centers and depths rescaled by y: it is the upper-half-plane Bergman determinantal process relative to planar area, kernel
\[
        K(z,w)=-\frac1{\pi(z-\bar w)^2},\qquad K(z,z)=\frac1{4\pi(\Im z)^2}.
\]
This last Gaussian zero identification is classical: by the Cayley map to the disk the covariance (8), up to a deterministic nonvanishing analytic multiplier, becomes that of the power series with independent complex standard Gaussian coefficients. See Y. Peres and B. Virág, *Zeros of the i.i.d. Gaussian power series: a conformally invariant determinantal process*, Acta Math. 194 (2005), Theorem 1, https://arxiv.org/abs/math/0310297. This is **stability relative to bounded fixed local data of the original process**, not a claim that the entire finite-depth microscopic resonance process is independent or Bergman, and not an arbitrary joint schedule for dimensions and depths.

At the *actual* nonzero shrinking-coupling arithmetic 41-adic limit of 63e45eb4/0a9e74f7 the unit-density unweighted configuration consists of equally spaced D=41/5 teeth (turns), with multiplicity 8(1+v_41(a+j)). All components have escaped scalar zero by the known canonical arithmetic law. Decompose into periodic layers k>=0 of spacing 2 pi D 41^k in radians and unweighted density fraction rho_k=8/(D 41^k). The uniform random origin makes each layer's rotation phase phi_k uniform on the circle (no independence across layers). Its H^0 contribution at iy is \(\rho_k(1+w_k)/(1-w_k)\), \(w_k=\exp(i\phi_k-y/(D41^k))\), using the canonical periodic cotangent sum with no imaginary constant. The sum of the layers' centered transforms converges in L² for fixed y by the same estimate below; its imaginary high-height limit is zero and its real part is the correct positive residue sum, which identifies it with the original anchored field. Since sum rho_k=1, Fourier orthogonality within *each* layer and Minkowski give
\[
   \|\sqrt y[H^0(iy)-1]\|_2
       \le2\sum_{k\ge0}\rho_k\sqrt{\frac y{\exp(2y/(D41^k))-1}}
       \longrightarrow0 .
\]
Each term tends to zero, and the summable uniform majorant is C 41^(-k/2). Hence (5) and the extremal (4) hold, and the genuine physical iterated deep open process is Bergman. The same extremal value is attained by unit Sine: from its true width law in d67a6082,
\(J(y)=\tfrac12\int_0^{2y}(1-e^{-u})du/u=\tfrac12[\log(2y)+\gamma_{\rm Euler}+E_1(2y)]\), so equality and the entire tangent follow. Yet the arithmetic corridor has 36/41 open mass collapsing to zero depth, positively not Sine, while unit Sine has none. Even the complete deep limiting DPP and its extremal radial budget cannot alone settle the missing shallow-mass and conditional-passive-sign tests of the literal large-N fixed-strength tower. Statements about that tower above are the unconditional single-port census and extremal constraints for every actual sublimit, not a claim that its extremal equality or its cold law has been established.
