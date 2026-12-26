# Single fixed-width logarithmic Abel quota plus canonical DLR forces finite process energy

**Registry:** BGS-TRACE-1569 (single-width DLR/canonical universality and radial Bregman), BGS-TRACE-1570 (cutoff equivalence and raw-deficit separation). **Status.** Conditional theorem for the literal finite spectra (also valid for any periodic deterministic sequence); no native quota or DLR residual proved. A genuine weakening of the previously registered discriminant/resampling bridge: one fixed radial width suffices, not the full discriminant nor a uniform small-radius quota. The separate exact cutoff-multiplier theorem below identifies the latter stronger quota. A nonnative near-clock comparison proves why raw discriminant control is inappropriate even when the target is the weak stationary law and canonical statistic. No novelty priority or external referee judgment claimed.

## 1. Statement and normalizations

For each integer N let the N angles, possibly repeated, give a periodic counting measure X_N on the real line with period N and unfolded labels x_j=N theta_j/(2 pi). P_N is the law under uniform spatial origin. All sums count labels with multiplicity. Write p_m=sum_j exp(i m theta_j), q_m=p_m/N, and define two distinct positive Abel quantities

\[
\begin{aligned}
L_N(a)&=\frac1N\sum_{m\ge1}e^{-am/N}\frac{|p_m|^2}{m},\\
S_N(a)&=\sum_{m\ge1}e^{-am/N}|q_m|^2=-L_N'(a),\qquad a>0.
\end{aligned}\tag{1}
\]

In particular L_N is not the standard unweighted Abel trace square S_N. It includes infrared frequencies; bounding S_N at one a does not alone give a bound for L_N(a).

**Theorem A (one-width DLR and canonical criterion).** Suppose

\[
\limsup_{N\to\infty}L_N(a_0)<\infty\quad\text{for some }a_0>0,\tag{2}
\]

and, for each rational bounded open interval I of positive length and each nonnegative compactly supported continuous phi, either of the following canonical determinant-resampling residuals vanishes:

\[
\lim_{L\to\infty}\limsup_{N\to\infty}|P_N(F_\phi-K_{I,L}F_\phi)|=0,\tag{3a}
\]
\[
\lim_{N\to\infty}|P_N(F_\phi-K_{I,N}^{\rm circ}F_\phi)|=0.\tag{3b}
\]

Here F_phi=exp(-<phi,xi>), K_{I,L} and K_{I,N}^{circ} are exactly the line-cutoff and full circular beta=2 kernels defined in native_conditional_discriminant_dlr_resampling.md, §§1,5,6, respectively. They preserve the inside count and exterior, and their interior densities are the squared Vandermonde times the product of squared exterior chord/line factors. Either residual, with (2), suffices for P_N => Sine_2 as weak counting-measure laws. The same one-width cap yields local squared-count logarithmic moment UI and convergence of the full canonical statistic V_N to 8/3, by Theorem C (§7). No all-order factorial-moment conclusion is claimed.

**Theorem B (separate cutoff equivalence).** Let I_N(eta) be the total squared gradient-field energy in one period, divided by 2 pi, after subtracting the individual logarithmic self-gradients inside radius eta as in the previous bridge. For every fixed N and eta>0,

\[
\begin{aligned}
\frac{I_N(\eta)}N&=Z(\eta)+\frac1N\sum_{m\ge1}\frac{|p_m|^2}{m}K(2\pi\eta m/N),\\
K(t)&=\frac1\pi\int_{\mathbb R}\frac{J_0(t\sqrt{1+v^2})^2}{1+v^2}\,dv,\\
Z(\eta)&=4\eta(1-2/\pi).
\end{aligned}\tag{4}
\]

Thus the following two iterated quotas are equivalent:

\[
\sup_{0<a\le1}\left\{\limsup_{N\to\infty}L_N(a)+\log a\right\}<\infty,\tag{5a}
\]
\[
\sup_{0<\eta\le1}\left\{\limsup_{N\to\infty}\frac{I_N(\eta)}N+\log\eta\right\}<\infty.\tag{5b}
\]

This controls renormalized energy of every stationary subsequential limit without any DLR assumption. Theorem A assumes strictly less: the local Gibbs conditional law itself supplies the missing short-distance logarithmic energy in the limit. No equality of the process-energy infimum with the explicit finite cylinder field is asserted.

The external uniqueness input is Theodoros Assiotis, *Uniqueness for DLR equations of Sine_beta*, arXiv:2609.06832v1 (6 September 2026), Theorem 1.1 and Definitions 2.2, 2.5–2.6, https://arxiv.org/pdf/2609.06832v1. It is the same preprint theorem incorporated in the previous bridge. It requires stationary beta-DLR and finite divergence-compatible renormalized energy W^{div}. It does not assert uniqueness from intensity alone. We prove that exact finite-energy hypothesis; no new external theorem is needed. The convention for W^{div} is as in that source and Leblé–Serfaty, *Large Deviation Principle for Empirical Fields of Log and Riesz Gases*, Invent. Math. 210 (2017), 645–757, §§2.6.4 and 2.7.1/3/4, https://courant.nyu.edu/~serfaty/LDPcorrection.pdf.

## 2. Exact cylinder field Fourier calculation

Use G_N(x,y)=-log|2 sin(pi(x+iy)/N)|+pi|y|/N, H_N=sum_j G_N(x-x_j,y), E_N=grad H_N, lifted periodically. Distributionally -div E_N=2pi(X_N-Leb_line). G_N has horizontal mean zero and decays at vertical infinity. Set f_eta(X)=(log(eta/|X|))_+, and E_{N,eta}=E_N-sum_{x in X_N}grad f_eta(. -(x,0)); the sum is locally finite. Its divergence is -div E_{N,eta}=2pi(sum_j sigma_j^eta-Leb_line) on the cylinder, sigma normalized radius-eta circle measure (periodically projected). The background is the line of unit density. The formula holds with overlaps and any eta, no minimum gap assumption. E_{N,eta} is a gradient, locally square-integrable and square-integrable over a period, even for coincident labels, since the singularity at each charge has been canceled individually. The potential is H_{N,eta}=H_N-sum f_eta.

For m in Z set k_m=2 pi m/N, h_m(y)=N^{-1} integral_0^N H_{N,eta}(x,y)e^{-ik_m x}dx. Vertical Fourier transform is unnormalized, hat h_m(s)=integral_R h_m(y)e^{-isy}dy. For m!=0 the line background vanishes, and transforming the normalized circle source yields

\[
(k_m^2+s^2)\widehat h_m(s)=2\pi q_{-m}J_0\left(\eta\sqrt{k_m^2+s^2}\right).
\]

Here J_0(t)=(2pi)^{-1}integral_0^{2pi} exp(i t cos alpha)dalpha. The formula follows by rotation of the circle-angle Fourier integral. Parseval with these conventions gives

\[
\frac{I_N(\eta)}N=\frac1{4\pi^2}\sum_m\int_{\mathbb R}(k_m^2+s^2)|\widehat h_m(s)|^2\,ds.
\]

For m!=0 each signed m contributes |q_m|^2 integral J_0(eta sqrt(k_m^2+s^2))^2/(k_m^2+s^2) ds. Replace s by |k_m|v and add the two signs to get exactly (4). The horizontal zero mode E_{0,y} solves -E_{0,y}'=2pi(rho_eta-delta_0), rho_eta the vertical marginal of normalized circle measure, and vanishes on |y|>eta. For 0<y<eta the solution is E_{0,y}=2 arccos(y/eta), and for negative y the odd reflection (the line background fixes the jump). Its absolute value is <=2pi. Hence Z(eta)=(4eta/pi) integral_0^1(arccos t)^2 dt=4eta(1-2/pi), since the integral equals pi-2 by integration by parts. This is independent of spectrum and N. (The horizontal zero mode of E_x vanishes by periodicity.) This also makes the m=0 Parseval expression unambiguous. For any eta, outside |y|>=eta, E_{N,eta}=E_N. The full unsmeared nonzero horizontal mode at y!=0 is h_m(y)=q_{-m} N/(2|m|) exp(-|k_m y|) (equivalently p_{-m}/(2|m|) times the exponential); integrate the horizontal and vertical derivatives on both tails to obtain

\[
L_N(4\pi\eta)\le I_N(\eta)/N.\tag{6}
\]

In particular K(t)>=e^{-2t}. Formula (6) does not depend on signs or arbitrary phases.

## 3. Multiplier envelope; from one fixed log-Abel bound to finite coarse field and local second moments

The elementary J_0 integral shows |J_0(t)|<1 for every t>0: equality in the triangle inequality of unit-modulus complex numbers would force e^{it cos alpha} constant a.e. Hence K(t)<1 for t>0 and K continuous by dominated convergence. For 0<t<=1, restrict its deficiency integral to 1/t<=v<=2/t: the argument lies in [1,sqrt(5)], where |J_0|<=c<1. The integral weight of this segment is >=c' t. Thus 1-K(t)>=c_1 t. For t>=1, elementary stationary phase gives |J_0(t)|<=C t^{-1/2}: split neighborhoods of width t^{-1/2} around the two stationary angles, bound them by their length, and integrate e^{it cos alpha} by parts on the complement, using both the boundary contribution and integral of |cos alpha|/(t sin^2 alpha) bounded by O(t^{-1/2}). Therefore K(t)<=C/t. Choose a sufficiently large fixed T so C/t <=(1+t)^(-1/2) for t>=T, choose c_0<=1,2c_1, and shrink c_0 further so the maximum of K on [1,T] is <=(1+c_0 T)^(-1/2). Convexity yields (1+c_0t)^(-1/2)>=1-c_0t/2 for t<=1. We get globally

\[
0\le K(t)\le(1+c_0t)^{-1/2}=\mathbb E\exp(-c_0t V).\tag{7}
\]

where V has Gamma(shape 1/2, rate 1) density v^{-1/2} exp(-v)/sqrt(pi), and E|log V|<infinity. The series in (4) is nonnegative, so Tonelli gives

\[
I_N(\eta)/N\le4\pi\eta+\mathbb E_V L_N(2\pi c_0\eta V).\tag{8}
\]

We now use only (2). For all sufficiently large N, L_N(a0)<=C. Since (m/N)e^{-a0m/N}<=1/(e a0), S_N(2a0)<=(e a0)^{-1}L_N(a0)<=C'. For r=e^{-a/N}, the Poisson formula is

\[
1+2S_N(a)=\frac1{N^2}\sum_{i,j}P_r\left(\frac{2\pi(x_i-x_j)}N\right),\qquad
P_r(\theta)=\frac{1-r^2}{1-2r\cos\theta+r^2}.\tag{9}
\]

At fixed 2a0, the Poisson kernel is >=c_{a0} N for circular unfolded distance d_N<=1. Partition [0,N) into its N unit bins, occupation n_b. Then

\[
\frac1N\sum_b n_b^2\le C''.\tag{10}
\]

uniformly. The same holds for bins after any spatial translation using a factor 4 bound by the original bins. Hence P_N has uniform local count second moments, although the estimate (10) alone does not give UI of local count *squares*; see the stronger radial argument in §7. For 0<a<=1, the elementary estimates 1-e^{-a/N}~a/N and sin(pi d_N/N) >= 2 d_N/N for d_N<=N/2 give P_r<=C N a/(a^2+d_N^2). Cyclic bins with index difference l=0,1,-1 contribute at most CN/a times sum n_b^2, while for circular index distance l>=2 the minimal d_N>=l-1 and the bound is CNa/(l-1)^2. Cauchy gives sum_b n_b n_{b+l}<=sum_b n_b^2 for every l. Dividing by N^2 and summing the convergent tail yields S_N(a)<=C/a. For a>=1 it is bounded by monotonicity. Integrating L_N'=-S_N between a and a0 (or using monotonicity for a>=a0) gives the uniform envelope

\[
L_N(a)\le C(1+\log_+(1/a)),\qquad a>0.\tag{11}
\]

The finitely many omitted dimensions can be ignored in subsequential limits. Then (8) bounds I_N(eta)/N at every fixed eta>0, in particular eta0=1/4, uniformly along the sequence. Crucially (11) has an uncontrolled logarithmic coefficient C; it does not yet yield finite renormalized energy as eta tends to zero.

If (5a) is assumed, (11) gives the fixed-eta integrable dominating envelope in (8), allowing reverse Fatou after limsup_N. By monotonicity the limsup L_N(a) is bounded by C+log_+(1/a) with coefficient exactly 1 under (5a). Applying (8) and E|log V|<infinity yields (5b), since log_+(1/(eta z))+log eta<=log_+(1/z) for eta<=1. Conversely (6) with a=4pi eta immediately gives (5a) from (5b), up to constants. This proves Theorem B. The process-energy implication follows by the stationary field extraction and cutoff argument below (for the expected B_eta upper bound, use (5b) directly rather than §6).

## 4. Coarse field compactness, variance at all lengths, and transfer of the DLR residual

Stationarity and exactly unit expected intensity give tightness of P_N on locally finite counting measures. Under (10), counts on compact windows have uniform second moment, hence their first moments are uniformly integrable. Any subsequential limit P is stationary of intensity exactly one. Translate both X_N and E_{N,eta0} by the common uniform origin. From (8),(11) the expected squared norm of the translated truncated field on any compact rectangle is bounded. Extract a joint limit (xi,E_eta0) in vague counting measures and local weak L^2 of fields. One rigorous construction is countably many smooth dense weak evaluations on rational compact rectangles, joint tightness of evaluations from the norm tails, and diagonal extraction on bounded weak Hilbert balls (compact metrizable there). Closed weak balls in the evaluation topology plus uniform norm-tail bounds ensure limiting evaluations represent a consistent local L^2 field almost surely. Stationarity passes by approximating translated evaluations on larger rectangles uniformly on bounded balls. The recovered field is measurable in strong local L^2 (hence strong local L^p on compacts after recovery, 1<p<2), since the countable dense weak evaluations generate the Borel sigma-field of each separable Hilbert ball and of their countable union. Lower semicontinuity of the weak squared norms, followed by vertical exhaustion, gives

\[
\mathbb E\frac1{2\pi}\int_{[0,1]\times\mathbb R}|E_{\eta_0}|^2\le C.\tag{12}
\]

The distributional divergence relation passes by local atom matching away from deterministic boundaries (counting measures with multiplicities allowed): -div E_eta0=2pi(sum sigma_x^{eta0}-Leb_line). We may recover E=E_eta0+sum grad f_eta0 in local L^p, 1<p<2. It is divergence-compatible with xi. For fixed eta, recover E_eta=E_eta0+sum(grad f_eta0-grad f_eta); the kernel difference bounded, compactly supported, and in L^2. Atom matching and L^2 continuity of translations show the joint convergence at this fixed eta and local second moments show its expected strip energy finite. One could also invoke (8),(11) at this eta. No uniformity as eta->0 has yet been claimed.

We need a coarse discrepancy estimate with constant independent of r. It holds both in the prelimit translated field laws and their joint limit. Let r>=2, chi_r(x) equal 1 on [0,r], supported [-1,r+1], with derivative bounded independently r. Let v_r(y)=v(y/r) for smooth compact v equal 1 on [-1,1]. Test divergence with chi_r v_r. Since eta0=1/4, v_r is one on each small circle, so the background and circle counts differ from exact count [0,r]-r by a bounded contribution from unit-width endpoint strips (smearing and horizontal ramps), with L^2 norm O(1) by (10). The derivative term splits:
- Horizontal derivative chi'_r v_r: L^2 norm squared O(r), supported in two strips of bounded horizontal width (full expected strip field energy O(1) by stationarity).
- Vertical derivative chi_r v'_r: L^2 norm squared O(1), supported in horizontal length O(r) (full expected strip field energy O(r)).
Cauchy–Schwarz on the two derivative supports separately proves, for xi_N under P_N and xi under P,

\[
\mathbb E|\xi([a,a+r])-r|^2\le C(1+r),\qquad\text{uniformly }a,\ r\ge1.\tag{13}
\]

The infinite lifts of the finite cylinder allow r>N as well; only r<=N/2 is needed in the circular comparison. The variance proof uses no full renormalized energy or unsmeared pair-gap cost.

The limit's symmetric exterior tails now converge with square-integrable force. For A(r)=xi((0,r])-xi([-r,0)), ||A(r)||_2<=C sqrt(r) for r>=1 by (13). By Chebyshev and Borel–Cantelli at r=k^2, then monotone raw count interpolation, both one-sided centered counts divided by r converge to zero a.s.; thus A(r)/r->0. For every fixed L>=1, Stieltjes integration by parts and Minkowski give convergence a.s. and in L^2 of

\[
S_L=\operatorname{PV}\sum_{|u|>L}\frac1u,\qquad
\|S_L\|_2\le\frac{\|A(L)\|_2}{L}+\int_L^\infty\frac{\|A(r)\|_2}{r^2}\,dr\le\frac C{\sqrt L}.\tag{14}
\]

The boundary formula is interpreted on deterministic L with no endpoint atom a.s. Let T_L=sum_|u|>L 1/u^2. Local count L^2 bounds and Minkowski over unit bins imply ||T_L||_2<infinity (indeed O(1/L) for L>=2). The a.s. finite absolute tail and (14) imply uniform convergence on compact inside y of normalized exterior log potentials by log|1-y/u|=-y/u+O(y^2/u^2) for sufficiently distant u. The remaining finitely many exterior labels cause no issue except at deterministic boundary locations, absent a.s. This is precisely Assiotis exterior move-cost admissibility.

For (3a), the fixed-L resampler is continuous at configurations with no atoms at endpoints of I and [-L,L] by its positive Gram determinant ratio (previous bridge §5), including coincident exterior labels. Laplace test observables are bounded. Weak convergence followed by (3a) and the tail convergence just proved gives P(F_phi)=P(K_{I,infty}F_phi). These Laplace tests determine the law. Consequently P=P K_{I,infty}. Since K fixes exterior and count, invariance applied to 1_A F for any conditioning event A proves the canonical conditional Gibbs law, not merely an unconditioned relation. For arbitrary bounded Borel sets, embed inside rational interval and condition on the extra fixed points; the finite conditional Vandermonde density factors accordingly. Null sets have zero count by intensity. Thus P satisfies Definition 2.2 beta=2 DLR.

For (3b), use the same prelimit discrepancy (13). At origin s choose representatives u in [-N/2,N/2); for bounded inside y and |u|>L>2 sup_I|y|+1, the circular exterior log ratio is

\[
\log\left|\frac{\sin(\pi(y-u)/N)}{\sin(\pi u/N)}\right|=-y w_N(u)+O_I(u^{-2}),\qquad
w_N(u)=\frac\pi N\cot(\pi u/N).
\]

Expected absolute Taylor remainder sum O_I(1/L) by exact unit intensity. For r>0, w_N(N/2)=0, 0<=w_N(L)<=1/L, |w_N'(r)|<=C/r^2. Stieltjes integration with A_N(r) the signed one-sided count difference and (13) gives E|sum_{L<|u|<=N/2}w_N(u)|<=C/sqrt L uniformly N>2L. Hence the sup-norm of the normalized far log potential tends to zero in expectation in the iterated limit. For fixed L all near chord factors divided by (2pi/N)|y-u| converge uniformly to 1 via the removable sinc ratio; the same for internal Vandermonde. Inside and nearby exterior counts are tight by intensity. Thus the log-density difference on the fixed-count fibre up to harmless constants tends to zero uniformly in probability, N first then L. Their normalized interior densities therefore converge in TV in expectation: sup log difference delta yields TV<=min(1,e^{2delta}-1). This compares two Gibbs reference kernels, never the deterministic native conditional law. For compact Laplace tests, remote periodic copies of the inside replacement cannot affect support for sufficiently large N. We have precisely (3a) from (3b), and hence DLR under either assumption. All this step uses only the one-width quota (2), not (5a) or the raw discriminant.

## 5. The decisive new step: DLR supplies the missing local logarithmic pair integrability

We now use the DLR property of P just obtained, and only its coarse field estimates, to derive the short-distance logarithmic energy. In I=(-2,2), condition on the exterior xi|_{I^c} and its interior count n. Conditional exterior points have |u|>=2; endpoint atoms are absent a.s. Write S=S_2 and T=T_2 from (14), both square-integrable by the preceding estimates. Normalize the exterior beta=2 potential by cancelling exterior constants:

\[
V(y)=-2\operatorname{PV}\sum_{|u|>2}\log|1-y/u|,\qquad y\in I.
\]

Since |y|<2<=|u|, log(1-y/u)<=-y/u termwise. Passing to symmetric sums, V(y)>=2yS>=-4|S|. For y in J=(-1,1), the expansion with quadratic bounded remainder yields V(y)<=C(|S|+T). Both inequalities are uniform on the stated regions, with no bound assumed on the random distance of exterior points from the boundary of I. This choice of trial region avoids any boundary singularity of the exterior potential.

For labeled inside coordinates Y=(y_1,...,y_n), define

\[
\begin{aligned}
U(Y)&=-2\sum_{i<j}\log|y_i-y_j|,\\
H(Y)&=U(Y)+2\binom n2\log4+\sum_i[V(y_i)+4|S|].
\end{aligned}\tag{15}
\]

Because |y_i-y_j|<=4, the shifted pair part dominates 2sum_{i<j}log_+(1/|y_i-y_j|), and each shifted exterior part is nonnegative. Thus H>=0. Values at collisions may be +infinity; the uniform reference gives these a null set. The actual conditional DLR law is the unordered image of e^{-H}/Z relative to the product probability uniform on I^n. Conditional density is symmetric, so unordered/labeled convention causes no discrepancy. The extra constants in (15) do not change this Gibbs law. Z is finite positive, since H finite away from coincidences and boundary and 0<=e^{-H}<=1.

For this conditional distribution mu, nonnegativity of relative entropy gives

\[
\mathbb E_\mu H\le-\log Z.
\]

Indeed KL(mu||uniform(I^n))=-E_mu H-log Z>=0; E_mu H finite since H e^{-H}<=1/e. Restrict its partition integral to J^n whose reference probability is 2^{-n}. Jensen on the independent product uniform on J^n gives

\[
-\log Z\le n\log2+\mathbb E_{\mathrm{unif}(J^n)}H
\le C[n^2+n(|S|+T)+n].\tag{16}
\]

because the uniform two-coordinate logarithmic integral over a fixed interval is finite, and the exterior bound on J is uniform. This inequality treats large n without any extra n^2 log n loss; importantly, it requires only the second count moment and exterior force second moments. Combining (15),(16), (13),(14), and Cauchy–Schwarz in the unconditional law proves

\[
\mathbb E_P\sum_{\substack{x,y\in\xi\cap I\\x\ne_{\rm label}y}}\log_+(1/|x-y|)<\infty.\tag{17}
\]

Here a coincident pair of distinct labels would contribute +infinity; the finite bound thus also excludes repeated labels in I, and by stationarity globally. This simplicity also follows directly from DLR absolute continuity. The pair count itself is integrable by E n^2. In particular for any fixed eta<=1/4,

\[
\mathbb E_P\sum_{x\in\xi\cap[0,1]}\sum_{\substack{y\in\xi,\ y\ne x\\|x-y|\le2\eta}}[1+\log_+(\eta/|x-y|)]<\infty.\tag{18}
\]

since all labels involved lie in I. The sum tends to zero in expectation as eta decreases to zero, by dominated convergence using (17) and local finiteness/simplicity. No prelimit estimate of tiny gaps, repulsion exponent, or all higher count moments is used. Nor is the unknown uniqueness theorem being used to prove an energy criterion: (16) is an elementary finite-fibre Gibbs entropy inequality using the DLR property established solely from the bounded residual.

## 6. Finite process energy from the coarse field and (17)

For each eta>0 let

\[
\overline A_\eta=\mathbb E\frac1{2\pi}\int_{[0,1]\times\mathbb R}|E_\eta|^2,\qquad
\overline B_\eta=\overline A_\eta+\log\eta.
\]

They are finite for every fixed eta by §4. Fix 0<epsilon<eta<=1/4. Define u(X)=sum_{x in xi}(f_eta-f_epsilon)(X-(x,0)), a locally finite, nonnegative, bounded per charge, compact-in-y function. Then E_epsilon=E_eta+grad u and

\[
-\Delta u=2\pi\sum_x(\sigma_x^\epsilon-\sigma_x^\eta).
\]

Integration by parts in the squared field difference yields the following **exact expected per-unit-length** identity:

\[
\begin{aligned}
\overline A_\epsilon-\overline A_\eta
&=\mathbb E\sum_{x\in\xi\cap[0,1]}\left[\int u\,d\sigma_x^\epsilon+\int u\,d\sigma_x^\eta\right]\\
&\quad-2\mathbb E\int_0^1u(t,0)\,dt.
\end{aligned}\tag{19}
\]

To justify for the stationary nonperiodic law, first insert chi_R(x), equal to 1 on [-R,R], zero outside [-R-1,R+1], bounded derivative. The field square difference equals 2 E_eta dot grad u+|grad u|^2; distributional integration by parts gives (19) with chi_R on circle and line integrals and boundary error involving chi_R' u (2E_eta+grad u). At fixed cutoffs, u and grad u are bounded in magnitude by a fixed constant times the local charge count in a radius-eta horizontal interval, since the singularity in f_eta-f_epsilon is exactly canceled inside epsilon. Their expected strip square integrals on each side are bounded by local count second moments. E_eta has finite expected full strip square integral. Cauchy–Schwarz bounds expected absolute error O(1), so dividing by 2R it vanishes. All integrations may equally be approximated by smoothing the piecewise Lipschitz cutoffs/kernels; the interface distributions are the displayed circle measures and pairing with continuous u is well-defined. Replacing circle evaluations with anchors in [-R,R] instead of chi_R on the circles changes only the boundary strip of bounded width; expected difference O(1) from the same local count second moments. By stationarity and Campbell (or translation-invariant expected measures on anchors), normalized expected anchor sum equals its unit-interval value; the same for field and line integrals. This proves (19), including the exact factor 2 and no retained boundary flux. The argument does not assume disjoint smearing discs.

By unit intensity and Tonelli, E integral_0^1 u(t,0)dt=2(eta-epsilon), since integral_R f_eta(t,0)dt=2eta. The self term of each anchor x in the first circle integral is log(eta/epsilon), and the self term in the second is 0. Cancel these with log epsilon-log eta, using expected unit count. Thus

\[
\overline B_\epsilon-\overline B_\eta=Q(\epsilon,\eta)-4(\eta-\epsilon).\tag{20}
\]

where Q is the expected sum in (19) of only nonself pairs (nonnegative).

Here is a uniform microscopic bound on the pair terms. Put d=|x-y|>0 for distinct labels and 0<r<=eta the radius of a circle about x. Since f_eta-f_epsilon<=f_eta, its ring evaluation from y is <=mean_{alpha} log_+(eta/|d+r e^{i alpha}|). It is zero for d>2eta. For d<=2eta, distances are <=3eta and the positive part is <=log eta-log|d+r e^{i alpha}|+log3. The elementary circle average identity

\[
\frac1{2\pi}\int_0^{2\pi}\log|d+r e^{i\alpha}|\,d\alpha=\log\max(d,r).
\]

is Jensen's formula (or power-series integral on either d>r or r>d; equality by integrable log-sine integral at d=r). Consequently the ring term is <=log_+(eta/d)+log3. Sum the two rings to get

\[
0\le Q(\epsilon,\eta)\le2\mathbb E_P\sum_{x\in[0,1]}\sum_{\substack{y\ne x\\d\le2\eta}}[\log_+(\eta/d)+\log3].\tag{21}
\]

This is finite by (18), uniformly over epsilon<eta, and tends to zero when eta tends to zero. Fixing eta=eta0, (20),(21) give a constant upper bound on all Bbar_epsilon as epsilon->0, although no such prelimit log-pair bound is assumed. The estimates even show the expected small-scale increments of the normalized field energy are Cauchy. We next verify the almost-sure and process-level energy conventions, rather than confusing expectation of finite cutoffs with the expected limsup defining W^{div}.

For each rational eta>0, apply the two-sided Birkhoff theorem for unit horizontal translations of the joint stationary law to the nonnegative integrable unit-strip squared field norm. It gives a.s. existence and integrability of

\[
A_\eta=\lim_{R\to\infty}\frac1{2R}\frac1{2\pi}\int_{[-R,R]\times\mathbb R}|E_\eta|^2,
\]

with E A_eta=Abar_eta. Nonnegative strip integral interpolation extends integer R to all positive real R. By (13), Chebyshev and Borel–Cantelli at r=k^2, followed by monotone interpolation of raw counts, a.s. density is one on each half-line. The long average of local count squares also exists and is finite a.s. by Birkhoff.

For every rational pair 0<epsilon<eta<=eta0 redo the window integration by parts of (19) samplewise. Its boundary terms have bounded expected absolute value at fixed cutoffs, so after division by 2R tend to zero a.s. along R=2^k by Markov and Borel–Cantelli. Same for replacing anchors, since the boundary count-product terms have bounded expectation; this handles also smearing and background integration at the edges. Discard all nonnegative cross-circle terms and keep the self log term. Using unit long count density and integral_R(f_eta-f_epsilon)=2(eta-epsilon), we obtain a.s. for B_eta=A_eta+log eta

\[
B_\epsilon\ge B_\eta-4(\eta-\epsilon)\ge B_\eta-4\eta.\tag{22}
\]

This uses fixed cutoffs and then the long average, not shrinking cutoffs with R. The countable set of identities holds simultaneously. Hence rational B_eta has an extended-real limit as eta decreases to zero (almost monotone: liminf >= limsup), and a uniform deterministic lower bound from A_eta0>=0. By Fatou and the expectation upper bound from (20),(21), its expected limit is finite; thus the limit finite a.s. Under (5b) rather than DLR, replace this expectation upper bound by per-cutoff lower semicontinuity of the weak field norms in §4 and the assumed (5b); (22) still holds using just count moments and stationarity.

For completeness all real eta, not just rationals, are included: on any closed [a,b] subset (0,eta0], the per-charge grad f_eta-grad f_eta' squared L^2 norm is <=C_{a,b}|eta-eta'|, since it is supported in the annulus between the two circles. On a long strip, Cauchy–Schwarz pointwise over overlapping charge contributions bounds the sum squared norm by this single-charge norm times the sum over unit bins of nearby-bin counts squared, including finitely many edge bins. The long average of these local count squares is a.s. bounded by Birkhoff, with edges harmless by the same uniform expectation/density argument, or by enlarging the strip by a bounded amount. Thus square roots of long field-energy averages are uniformly equicontinuous in eta in [a,b], extending the rational limits to all real cutoffs. The recovered E is divergence-compatible, and the limit of B_eta is a.s. finite and integrable. Taking the infimum over admissible fields in Assiotis Definition 2.5/2.6 only decreases the energy (universally bounded below by the cited convention). Therefore W^{div}(P)<infinity. This proves the process-energy hypothesis of the external theorem, not just expected coarse strip regularity.

Apply Assiotis Theorem 1.1 at beta=2. Every stationary subsequential limit P under (2) and either (3a),(3b) is Sine_2. Tightness establishes Theorem A. This is a fixed-width one-log-Abel criterion, with no small-width normalization hypothesis. It still requires a genuine actual O(1) bound in (2) (including the low clock contribution) and the true nonlinear DLR residual, neither proved here.

## 7. A further exact radial Bregman gain: squared-count uniform integrability and full canonical V

**Theorem C (unconditional for any spectral sequence satisfying a one-width quota).** Under (2), for every fixed R>0,

\[
\sup_N\mathbb E_{P_N}\left[\xi([0,R])^2\log(2+\xi([0,R]))\right]<\infty.\tag{23}
\]

Here as everywhere finitely many initial dimensions do not affect asymptotics. Consequently under Theorem A the complete unmarked canonical statistic V_N tends to 8/3, and all compact ordinary two-label tests converge, not merely the weak law. Higher factorial moment UI is not asserted. This is the radial strengthening of the unsmeared Bregman argument at the end of TRACE-1555 (which used the full raw discriminant cap).

Choose once 0<a<=min(1,a0). The already established (11) gives sup_N L_N(a)<infinity. Let r=e^{-a/N}, and for real 0<=x<=N define

\[
f_r(x)=-\log|1-r e^{2\pi i x/N}|,\qquad t=2\pi x/N,\qquad D=1-2r\cos t+r^2.
\]

For uniformly ordered labels including multiplicities, denote x_{j,l}=x_{j+l}-x_j in cyclic increasing lifts, j=1..N and 1<=l<N. Then sum_j x_{j,l}=Nl by counting each successive gap l times. Define the Bregman difference at integer l

\[
B_r(x\mid l)=f_r(x)-f_r(l)-f_r'(l)(x-l).
\]

Though f_r is not globally convex, we claim B_r(x|l)>=0 for every x in [0,N] and integer 1<=l<N, when 0<a<=1 and N>=2. Differentiate exactly:

\[
f_r'=-\frac{2\pi}N\frac{r\sin t}{D},\qquad
f_r''=\left(\frac{2\pi}N\right)^2\frac{r[2r-(1+r^2)\cos t]}{D^2}.\tag{24}
\]

The derivative increases on the central interval and decreases in the two end intervals. The convex-middle left endpoint x_c is determined by cos(2pi x_c/N)=2r/(1+r^2), or sin^2(pi x_c/N)=(1-r)^2/[2(1+r^2)]. Since 1-r<=a/N<=1/N, while sin(pi/N)>=2/N, we obtain x_c<1. The right endpoint is N-x_c, so every integer l lies in the convex middle; the supporting tangent is below f_r there. To handle the concave end intervals, it suffices to check their endpoints 0,N (a concave function minus a linear one attains its minimum on an interval at an endpoint). By reflection x->N-x,l->N-l assume l<=N/2. Then f_r'(l)<=0 and

\[
\begin{aligned}
-l f_r'(l)&\le(\pi l/N)\cot(\pi l/N)\le1,\\
f_r(0)-f_r(l)&=\frac12\log\left[1+\left(\frac{\sin(\pi l/N)}{\sinh(a/(2N))}\right)^2\right]\\
&\ge\frac12\log\left[1+\left(\frac{4l}{a\cosh(1/4)}\right)^2\right]>1.
\end{aligned}\tag{25}
\]

The first follows from D>=2r(1-cos t); for the second use sin(pi l/N)>=2l/N and sinh(a/(2N))<=(a/(2N))cosh(1/4), valid for N>=2,a<=1. Thus the tangent at l lies strictly below f_r(0); at N it is no higher than its value f_r(l), itself <=f_r(N). Reflection covers the other l. This proves positivity on the whole closed range, including zero gaps, without assuming convexity there.

The absolutely convergent radial Fourier expansion of f_r gives

\[
N L_N(a)=N f_r(0)+\sum_{j=1}^N\sum_{l=1}^{N-1}f_r(x_{j,l}),\qquad
L_{\rm clock}(a)=-\log(1-e^{-a}).
\]

Subtract the N-clock value at the same N and radius. Since each l has zero sum of deviations x_{j,l}-l, all tangent contributions cancel exactly:

\[
\sum_{j,l}B_r(x_{j,l}\mid l)=N[L_N(a)-L_{\rm clock}(a)]\ge0.\tag{26}
\]

Hence this total positive cost is O(N) under (2). For 0<=x<=R<N/2 and 1<=l<=N/2, by the chord bounds |1-r e^{2pi i l/N}|>=2sqrt r sin(pi l/N)>=c l/N and |1-r e^{2pi i x/N}|<=a/N+2pi x/N,

\[
B_r(x\mid l)\ge\log\frac{c l}{R+a}-1.\tag{27}
\]

with an absolute c>0, using the tangent bound in (25). This is finite and valid for coincident labels too; the radial mass regularizes their near-zero energy but not the cost of fitting many ranks into a short interval.

In any forward interval of length R<N/2 containing k labels (endpoints are ignored on the null set of roots), take inside forward pairs of rank difference ceil(k/4)<=l<=floor(k/2). At least c'k^2 such pairs exist for sufficiently large k; their oriented unfolded distances are <=R even across the circular seam and l<=N/2, since k<=N. For each such pair (27) yields >=log k-C_R. The nonselected pairs all have nonnegative costs. Therefore pointwise

\[
k^2\log(2+k)\le C_R\left[1+\sum_{\text{inside forward pairs}}B_r(x_{j,l}\mid l)\right].
\]

For one oriented cyclic pair, the set of uniform origins for which both its endpoints in that orientation belong to the forward interval has length at most R. Averaging the inequality, (26) gives (23). In particular all local count square laws are uniformly integrable (for any threshold M, E[k^2 1_{k>M}]<=C_R/log(2+M)). This is an actual probabilistic strengthening of a single Abel quota, not an implication from mere weak convergence.

By Theorem A, the weak limit is Sine_2. Let nu_N=(1/N)sum_{j=1}^N sum_{y in X_N} delta_{y-x_j}, including the same-label term. The difference measure test against a continuous compactly supported g equals the expected counting-measure double sum of h(x)g(y-x), with h continuous compact support of integral one, by uniform translation and periodicity. This is continuous under vague convergence on local counting measures, including multiplicities; its magnitude is bounded by a constant times one compact local count squared. By (23), expectations converge, yielding

\[
\nu_N\xrightarrow{\rm vague}\delta_0+[1-\operatorname{sinc}^2(\pi u)]\,du.
\]

For every real shift j, nu_N([j,j+1]) uniformly bounded: anchor a first point in [0,1], its partner is in [j,j+2]; then Cauchy–Schwarz and uniform second moments yield a bound independent of j and N. The previously defined canonical tent weight w of TRACE-795 has Fourier kernel Re hat w(u)=O((1+u^2)^-1). Thus its spatial tails are uniformly summable by these unit-bin bounds. The exact periodization of TRACE-795 (sign/reflection irrelevant to the real even difference measure) now gives

\[
\begin{aligned}
V_N&=\int_{\mathbb R}\operatorname{Re}\widehat w(u)\,d\nu_N(u)\\
&\longrightarrow\int_{\mathbb R}w(t)\,dt+w(0)-\int_{\mathbb R}w(t)(1-|t|)_+\,dt=8/3.
\end{aligned}\tag{28}
\]

The last evaluation uses the canonical w supported above the unit Heisenberg edge as defined in TRACE-795/1555, not a new normalization. Consequently the statement in Theorem A includes both weak Sine_2 and full V_N convergence. Pair uniform integrability also gives all ordinary compact two-label tests, with the appropriate same-label subtraction; it does not by itself control orders three and higher. Equations (23),(27) depend only on a fixed-width quota, not on the full discriminant, the small-radius quota (5a), or the DLR condition.

## 8. Native quantitative status, independent finite controls, and next target

The hypotheses are applied to the literal physical traces p_m=Tr U_N^m, not the opened, phase-twisted or averaged matrix. One fixed width of L_N is substantially weaker than a full discriminant upper bound and immune to individual astronomically tiny gaps. It is also stronger than a single unweighted Abel trace square or the currently known logarithmic-clock bounds. On the literal fixed map TRACE-651 gives q~log N and |q_m|<=CN^{-b} for 1<=m<=q, and TRACE-1558 gives sum |q_m|^2<=C ceil(D/q) on each consecutive D-clock interval, arbitrary start. Indeed for any fixed a>0, dividing the positive all-clock logarithmic energy into the short prefix and subsequent q-blocks gives only

\[
L_N(a)\le C N^{1-2b}\log(2+q)+C\frac Nq[1+\log_+(N/(a q))].\tag{29}
\]

and S_N(a)<=C_a N/q. The upper bound (29) is O_a(N) rather than the needed O(1). The actual absolute trace bound TRACE-113 improves the very early prefix (p_m<=C A^m with fixed A<sqrt(lambda)), not the missing mesoscopic/Heisenberg sum. These estimates are stated only to locate the real missing inequality. The new theorem does not evaluate that literal quota. Nor is the earlier finite-step entropy-free critical aperture an upper bound on the same positive long-clock sum. The target now is only one finite-resolution physical bound plus the bounded Gibbs residual, not an unsmeared high-clock discriminant deficit.

For exact weak-law vs raw-discriminant separation, even the N-clock with one neighboring pair moved to tiny chord exp(-N^3) (leaving all other labels unchanged) has a bounded L_N(a) for each fixed a>0 and D_N/N arbitrarily large. Indeed the clock has L_clock(a)=-log(1-e^-a). Its trace difference satisfies |Delta p_m|<=C min(m/N,1). The log-Abel squared weighted difference norm is N^{-1}sum e^-am/N |Delta p_m|^2/m=O_a(1/N), and triangle inequality gives convergence to L_clock(a). Yet the selected gap contributes inverse log 2N^3 to the discriminant deficit and all other chord factors are <=2, so D_N>=2N^3-O(N^2). The weak law remains random translate of the clock; it is not canonically DLR. This example separates the two upper bounds; it does not disprove any native claim. A stronger exact-prefix-preserving comparator is separate and is not required for this theorem.

**Finite fixture, independent of the map:** N=5, x=[0.17,0.23,1.31,2.77,4.81], eta=a=0.37. The first two smearing discs overlap. Direct midpoint quadrature of the explicit gradient E_N - sum grad f_eta on x in [0,N], y in [0,14], doubled by vertical reflection, evaluates I_N(eta)/N as 1.4879347148 (800 horizontal bins), 1.4879726231 (1600), 1.4879252892 (3200). The cylinder derivative used z=(pi/N)(d+iy), d shortest horizontal representative:

\[
E_x=-\frac\pi N\operatorname{Re}\cot z,\qquad E_y=\frac\pi N(\operatorname{Im}\cot z+\operatorname{sign}y),
\]

and + (d,y)/(d^2+y^2) whenever d^2+y^2<eta^2, separately for each charge. The zero-mode exact value is 0.53780273689598. The nonzero-mode sum (4) via K(t)=(2/pi)integral_0^{pi/2}J0(t/cos alpha)^2 d alpha by Gauss–Legendre quadrature, with positive omitted tail, gives totals 1.4877401596 (m<=2000), 1.4878801819 (m<=6000), 1.4879164799 (m<=12000), consistent with the direct gradient at the expected truncation/discretization error. This sanity check does not claim interval-certified numerical equality. At t=.03,.3,1,3 the numerical K values .97568607,.76004358,.29863384,.07533546 lie between e^{-2t} and (1+.01t)^(-1/2), as expected; the proof uses an unspecified universal c_0 rather than this finite sampled constant.

The same fixture at a=.37 gives sum B=8.456162897294025 versus N[L_N(a)-L_clock(a)]=8.456162897294030 (difference −5.33e−15), min actual B=.0034675158. A 10001-point grid on the closed unfolded range tested all integer tangents for N=2,3,41,127 and a=.1,1 without negatives. The proof of positivity is analytical, not extrapolated from grid tests.

For independent verification: (i) check Fourier factors, zero mode and overlapping smearing normalization; (ii) check one-width→unit-pair bound→log envelope→Gamma mixture; (iii) verify coarse discrepancy separately for the sides and vertical derivatives, and circular residual tail; (iv) audit Gibbs entropy bound and ring log-average formula, expected/samplewise boundary removal, a.s. Birkhoff and Fatou; (v) check radial tangent sign outside convex interval, exact rank cancellation, pair UI and canonical tail. The finite Bregman cancellation itself can be formalized algebraically via sum_j deviations=0; it does not by itself formalize analytic cutoff/limit or external DLR uniqueness. Exact dependency on the external preprint and on prior repository definitions is explicit. No claim of formal Lean status for the entire theorem is intended before actual formalization.
