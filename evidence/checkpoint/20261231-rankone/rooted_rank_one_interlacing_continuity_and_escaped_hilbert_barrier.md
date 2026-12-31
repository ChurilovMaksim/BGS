# Rooted rank-one reflection: unit-component-density continuity, native short-bridge implementation, and escaped Hilbert obstruction

Date: 31 December 2026. **Candidate general theorem, not an evaluation of the BGS pin.** This addresses a different randomization from circular Dyson heat: a single multiplicative rank-one perturbation. The point-process origin is still one uniform common angle. Local point-law continuity is conditional on unit ergodic-component intensity; it fails without that condition even for exceptionally regular deterministic spectra with exact long zero-trace prefixes. The underlying weighted interlacing mechanism is classical (Najnudel–Virág, *The bead process for beta ensembles*, arXiv:1904.00848, published PTRF 179 (2021), 589–647); this note proves a new continuity/gauge boundary, not the invention of the bead process. The primary arXiv:1904.00848v1 PDF gives the reflection equation (1) on printed p.1/PDF index 1, the Sine-beta invariant-law theorem (Theorem 9) on printed p.16/PDF index 16, and the general Stieltjes convergence theorem (Theorem 16, printed p.24/PDF index 24 and following) with an explicit far-field constant and counting/weighted-tail hypotheses. Its Hermite-corner application on pp.43–44 computes a nonzero escaped constant from the semicircle density; the possibility of such constants is therefore prior, not our novelty. Its introduction p.0 explicitly leaves uniqueness of the bead Gibbs description open. The new comparison here is the unit-component-density-only common-root continuity (allowing multiplicities), the same-weak-input but different-output sharp regular circular countermodels, and the fixed-design implementation; no priority for a weighted Stieltjes level transform, CUE invariance or escaped constants themselves is claimed. No uniqueness theorem is assumed below.

## 1. Statement and conventions

For dimension N eigenangle turns \(\theta_{j,N}\in\mathbb R/\mathbb Z\), multiplicities allowed, let \(\Xi_N=\sum_{j,m}\delta_{N(\theta_{j,N}-X+m)}\), with one independent uniform \(X\in[0,1)\). Let V_N=(I+(e^{i\varphi_N}-1)vv^*)U_N, with an independent Haar complex unit vector v, and write \(\Xi'_N\) using the SAME origin. Suppose \(\varphi_N\to\varphi\in(0,2\pi)\) in probability, independently of v and X; it may be deterministic.

**A (unit-density continuity).** If \(\Xi_N\Rightarrow\Xi\) vaguely in law, and the stationary limit has ergodic-component intensity 1 almost surely, then \((\Xi_N,\Xi'_N)\) converge jointly. The limiting pair is determined solely by \(\Xi\) and \(\varphi\), via the following explicit marked transform. Place independent mean-one exponential marks E_j on the labels of each atom of \(\Xi\), including all multiplicities. At real u outside the support define
\[
 F_R(u)=\frac1\pi\sum_j E_j\left[\frac1{u-x_j}-\frac{u-x_j}{R^2+(u-x_j)^2}\right].                  \tag{1}
\]
For every fixed R>0 this is absolutely convergent locally uniformly off the poles. As R→∞ it converges in probability, locally uniformly after subtracting the common polar part, to a well-defined real field F. In each open gap between successive distinct initial atoms, the unique solution of \(F(u)=\cot(\varphi/2)\) is placed in the output, and a multiplicity m at an initial atom leaves exactly m−1 output points at that atom. This transform preserves unit ergodic-component intensity. It is valid without a second-count moment assumption, and without pathwise counting-rate estimates for the initial limit. The construction permits random initial spectra independent of the auxiliary marks, as well as deterministic ones.

**B (actual native short-design implementation).** On the actual N=41^n pin the independent Haar v in A can be replaced by \(Yv_0\) for any deterministic unit v_0, where Y is the genuine subpower native closed gauge bridge of TRACE-2006 §1/TRACE-2003, provided the same initial component-density hypothesis holds. Indeed its fixed-degree balanced moments differ from Haar by O_A(N^-A) for every fixed A. This is a new operation on the actual pin (multiplicative rank-one reflector using a native bridge state), not the original pin itself or another claim of unmarked mixing. The theorem needs no intensity-preserving marked-ensemble substitution.

**C (failure without unit component density).** Fix a∈(0,1), and choose M,K→∞ odd, N=MK (e.g. M=K). There exist two families of simple deterministic spectra with all gaps in [c/N,C/N] (fixed c,C>0), exact p_m=0 for 1≤m<M, and the same weak rooted law, a mixture of stationary clocks of densities l=1−a,1,h=1+a with equal weights. Their weak **output alone** after one Haar rank-one reflection (\(\varphi=\pi\)) has different distributions. The two output limits are also attained for any vector ensembles with the uniform fixed-design property of B. Thus a rank-one reflector cannot replace the established fixed-positive microscopic Dyson forward weak-law continuity on arbitrary limits, even under first/second-count UI, sharp gap bounds and long exact low-clock trace control. The obstruction is an escaped nonzero Hilbert level correlated with the local density, not loss of intensity, hidden rare clusters, or raw matrix eigenvalue degeneracy. Neither family is the literal BGS pin.

## 2. Finite exact determinant, interlacing and vector moments

In an orthonormal eigenbasis set w_j=|v_j|², all w_j>0 with probability one for Haar v. If z=e(y), \(e(t)=e^{2\pi it}\), the determinant lemma away from poles gives
\[
 \det(zI-V_N)/\det(zI-U_N)=1-(e^{i\varphi_N}-1)\sum_j w_j\frac{e(\theta_j)}{z-e(\theta_j)}.                 \tag{2}
\]
Since \((e^{i\beta}-1)^{-1}=-1/2-(i/2)\cot(\beta/2)\), the real equation for a new angle y is
\[
 \sum_jw_j\cot\pi(y-\theta_j)=\cot(\varphi_N/2).                       \tag{3}
\]
Its left side decreases strictly from +∞ to −∞ between every two consecutive distinct poles. At a pole of multiplicity m, (2) has a genuinely simple pole because the combined weight is positive, leaving m−1 eigenvalues there. Multiplicities and cyclic wrap are therefore accounted for exactly. Under arbitrary design ensembles, zero weights may occur at finite N: the rank-one interlacing remains by continuity from positive weights, and on any fixed finite list of local labels those weights become asymptotically positive in probability by the moment convergence proved next.

For Haar v, the vector of weights is a normalized independent exponential vector: \(Nw_j=E_j/(N^{-1}\sum E_k)\). In particular for fixed ℓ every choice of ℓ distinct labels has the same joint limit of \(Nw_j\), independent exponentials. Its covariance is \(\operatorname{Cov}(Nw_i,Nw_j)=(N\delta_{ij}-1)/(N+1)\). Thus for any coefficients c_j,
\[
 E\left|\sum_j c_j(Nw_j-1)\right|^2\le\sum_j|c_j|^2.                 \tag{4}
\]
For B, fixed-degree balanced tensors of Y give moment convergence uniformly over all choices of endpoint bases and all deterministic label tuples; each fixed joint moment of Nw involves only finitely many monomials, multiplying the superpolynomial error by a fixed power of N. The Haar moments converge to those of independent exponentials. Tightness follows from first moments, higher moments are uniformly integrable from the next higher fixed moment, and the exponential law is multivariate moment determinate (each real linear combination has a moment-generating function near zero; factorial moment bounds show that every candidate with these moments has the same mgf by dominated exponential series). This proves joint iid mark convergence on every fixed list of distinct labels, uniformly over the list. The means, covariances in (4) differ by O_A(N^-A), uniformly over label pairs for every fixed A. The variance bound consequently extends, with O_A(N^-A)(\sum|c_j|)^2 extra error and the corresponding mean error. This argument applies conditional on any deterministic angle pattern and on its uniform origin, since Y is independent of the origin and the mixed moment bound is uniform over basis and labels.

By stationarity, the finite rooted processes have exact first intensity 1; the assumption of A gives that of the limit. Counts in fixed compact intervals are tight (first moment Markov); for continuous compactly supported nonnegative cutoffs they are uniformly integrable by weak convergence and equality of expectations. Marked local point-process convergence follows by restricting to at most L labels in a fixed compact window, taking L→∞ using Markov, and applying the uniform joint mark limit for ≤L labels. At coalescing poles the marks add; the marking law is iid by labels, which gives the same sum law under every local ordering. This extends to all compact marked tests, and to integrably decaying smooth tails by first intensity and uniform bound on mean marks.

## 3. Vanishing far Hilbert gauge under unit component density

Use normalized Lebesgue measure on the turn circle, and \(\mu_N=N^{-1}\sum_j\delta_{\theta_j}\). Put \(r=\exp(-2\pi R/N)\), and let P_r and Q_r be the Poisson and conjugate-Poisson kernels, respectively
\[
 P_r(t)=\frac{1-r^2}{1-2r\cos2\pi t+r^2},\qquad Q_r(t)=\frac{2r\sin2\pi t}{1-2r\cos2\pi t+r^2}.
\]
Let \(D_{N,R}=P_r*\mu_N\). Exact periodization says \(D_{N,R}(X)=\int p_R(x)d\Xi_N(x)\), where \(p_R(x)=R/(\pi(R^2+x^2))\). For each fixed R the right side converges in distribution to \(p_R*\Xi(0)\): truncate its absolute integrable tail, whose expectation is small uniformly in N by exact first intensity. The expected value of both the finite and limiting variables is 1. Nonnegative convergence with matching expectation gives convergence of E|D_{N,R}(X)−1| to E|p_R*\Xi(0)−1|.

The stationary ergodic theorem for the random measure, with ergodic-component density one almost surely, gives averaged counts on long intervals divided by their length tending to one a.s. and in L¹. For completeness use unit-bin counts under integer shifts and the continuous translation ergodic theorem: the continuous averaging density agrees with the discrete average up to endpoint terms divided by length, and convergence in L¹ also follows from nonnegativity and matching expectations. Poisson convolution is a positive mixture of symmetric interval averages because p_R is even decreasing on [0,∞): integrate \(-2t p_R'(t)\) times the average on [-t,t], a probability weight rescaling t/R. Its weight on bounded t goes to zero. Hence
\[
 \lim_{R\to\infty}\limsup_N E\|D_{N,R}-1\|_{L^1(\mathbb T)}=0.       \tag{5}
\]
Here the outer E permits random initial arrays; for deterministic arrays it is redundant. No second-moment bound is invoked.

The analytic Herglotz integral of a positive density f has Re≥0 and center value \(\int f\). Its principal qth power, 0<q<1, has real part at least cos(πq/2) times its modulus to power q. Circle averaging and the harmonic mean-value identity give the standard elementary bound \(\int|H_f|^q\le\sec(\pi q/2)\|f\|_1^q\) (apply first in smaller disks, then Fatou). Apply to the positive and negative parts of the smooth density D_{N,R}−1 and use q-subadditivity. The imaginary part of their difference at the boundary is exactly Q_r*\mu_N; this follows by Fourier multiplication, as P_r has coefficients r^{|k|} and Q_r those −i sgn(k)r^{|k|}. Consequently
\[
 E\int|Q_r*\mu_N|^q\le C_q(E\|D_{N,R}-1\|_1)^q.                    \tag{6}
\]
The derivative of the conjugate kernel obeys \(\|Q'_r\|_1\le C/(1-r)\) for r≥1/2, by direct differentiation and the bound C/((1-r)^2+dist(t,Z)^2); for fixed R this is O(N/R). Movement of the common root by |u|≤B/N changes the field by at most the integral of the derivative along that interval. Taking expectation over X gives \(E\sup_{|u|≤B}|(Q_r*\mu_N)(X+u/N)-(Q_r*\mu_N)(X)|≤CB/R\). Equations (5)–(6) prove the far unweighted Hilbert field vanishes locally uniformly in probability as N first, then R, tend to infinity.

For the centered marks the same far contribution is \(G_{N,R}(u)=N^{-1}\sum_j(Nw_j-1)Q_r(X+u/N-\theta_j)\). At u=0, (4) and the uniform root show \(E|G_{N,R}(0)|²≤N^{-1}\int Q_r²≤C/R\). The extra design error is negligible for fixed R, because \(N^{-1}\|Q_r\|_\infty≤C/R\), and its mean error is also negligible. To control a whole compact interval we can use the derivative covariance bound rather than absolute coefficients: \(E|G'_{N,R}(u)|²≤N^{-3}\int|Q'_r|²≤C/R³\), since direct differentiation yields \(\|Q'_r\|_2²≤C(1-r)^{-3}\). Integration and Cauchy–Schwarz give \(E\sup_{|u|≤B}|G_{N,R}(u)-G_{N,R}(0)|≤CB/R^{3/2}\). The native design errors are again negligible because for fixed R the coefficients of the derivative are bounded and polynomially many. Thus the marked version of the far field vanishes too. In total,
\[
 \lim_{R\to\infty}\limsup_N\Pr\left(\sup_{|u|≤B}\left|\sum_jw_jQ_r(X+u/N-\theta_j)\right|>\epsilon\right)=0.      \tag{7}
\]
This is the actual gauge-removal step. Notice that (5) fails when the limiting component density is not one, even if its mean is one.

## 4. Infinite marked field and continuity of roots

Define the finite truncated field by subtracting Q_r from every cotangent in (3). Its kernel has exact periodization
\[
 N^{-1}[\cot\pi x/N-Q_{e^{-2\pi R/N}}(x/N)]
 =\sum_{m\in\mathbb Z}\frac1\pi\left[\frac1{x+mN}-\frac{x+mN}{R^2+(x+mN)^2}\right].                \tag{8}
\]
Indeed use the symmetric cotangent partial fraction expansion and the real part of its translate by iR/N, \(Q_r(t)=\Re\cot\pi(t+iR/N)\); subtraction makes the series absolutely convergent. Thus the field with weights w is precisely (1) on the periodic marked spectrum with marks Nw (marks are repeated on periodic copies). The kernel in brackets is O(R²/|x|³) for |x|≫R; its derivatives obey similar integrable tail bounds. Uniform first intensity of marked labels in expectation therefore gives tail removal on each bounded u-set. On finite local windows, marked point convergence from §2 gives field convergence locally uniformly away from limiting poles, including convergence of the smooth difference for different R,R'. This can be made on a Skorokhod coupling of marked measures; restrict to compact intervals avoiding finitely many poles, and remove integrable tails in probability. No choice of off-support interval is made before this local convergence.

Using the same finite marked field at R and R', (7) bounds their difference in supremum norm on [-B,B], including poles by cancellation. Their joint limits are the corresponding differences of (1). For each ε>0 the probability that a fixed pair of limiting differences exceeds ε is bounded (using the portmanteau theorem with a slightly smaller threshold) by the sum of the far-field probability bounds from (7). Thus as min(R,R')→∞ the limiting differences are Cauchy in probability in C([-B,B]). Subtract F_1 to get smooth functions and use completeness for convergence in probability; a diagonal selection over integer B produces a consistent random real field F=F_1+continuous correction on the complement of the poles. The common finite field and its local point measure then converge jointly to the marked Xi and F in this off-pole topology, by (7), the fixed-R convergence and the Cauchy approximation. This constructs F from the marked Xi alone, not an extra hidden variable.

For u,v in a common open gap, the exact difference in (1) and the estimate on the smooth term derivative give
\[
 F(u)-F(v)=\frac{v-u}{\pi}\sum_j\frac{E_j}{(u-x_j)(v-x_j)}.           \tag{9}
\]
To justify taking the limit, the rational two-pole sum has absolutely convergent far tails by first intensity, and the smooth term is bounded in expected difference on bounded u,v sets by C|u-v|/R using \(\int|(R²-x²)/(R²+x²)^2|dx=O(1/R)\). For a.s. equality simultaneously on a countable dense set and then everywhere in each gap, use convergence in probability and continuity. Each summand is positive when u<v in the same gap; at least one mark is positive. Since F differs from F_1 by a continuous function, it has the same positive residues at the poles and tends to opposite infinities at the two ends of each gap. The unit-density premise ensures infinitely many distinct atoms towards both ends almost surely. Therefore the roots in the statement exist, are unique and stable under uniform convergence on compact subintervals. Endpoint collisions of finite poles generate exactly one root in each shrinking gap, with the original residual m−1 multiplicity counted using (2). More explicitly choose disjoint small neighborhoods of the finitely many limiting poles in a compact interval with no endpoint atoms, and use positive signs of the field at fixed points on both sides to identify every noncollapsed gap root; all remaining finite roots lie in those shrinking neighborhoods and their count equals the number of collapsed adjacent labels minus one. This includes finite zero weights in design samples, by the local mark convergence and probability of vanishing such weights tending to zero. Tightness of all finite output counts follows from interlacing and input tightness. This proves joint vague convergence including multiplicities. Interlacing changes every finite interval count by at most two, hence preserves component density. Equations (1)–(9) complete A/B. The CUE/Sine₂ law is a fixed point of this particular limiting transform since independent left multiplication preserves Haar exactly and the CUE limit has unit ergodic density. No uniqueness of this fixed point is proved here.

## 5. Two regular countermodel profiles and their full limit

Let ρ_A on the turn circle equal l,1,h on successive thirds. Let ρ_B equal l,1,h,1 on successive intervals of lengths 1/3,1/6,1/3,1/6. Both positive profiles have integral one and the same value histogram. For each profile let q=F_ρ^{-1} with F_ρ(t)=\int_0^tρ(s)ds, and put
\[
 s_j=q((j+1/2)/K),\quad θ_{mj}=(m+s_j)/M,\quad 0≤j<K,\ 0≤m<M.         \tag{10}
\]
All circular gaps are between 1/(hN) and 1/(lN): the inverse quantile slope lies between 1/h and 1/l, including wrap by its periodic lift. The exact geometric sum over m vanishes for every nonzero clock not divisible by M, in particular 1≤m<M. At common origin X write T={MX}; T is uniform. At every T a fixed positive distance from a jump, the local nodes (u in a bounded window) are precisely a lattice of spacing 1/ρ(T) with fractional quantile offset \(S_K=KF_ρ(T)-1/2\bmod1\). On each constant-density interval, the slope of S_K as a phase is Kρ(T) so (T,S_K) converges in distribution to (T,S) with independent uniform S: integrate continuous tests in T and S against full periods and bound the two incomplete end periods, or use Fourier orthogonality and the Riemann–Lebesgue lemma on each interval. Remove neighborhoods of the finitely many jumps and let their width tend to zero. This proves the claimed identical initial weak law and exact intensity.

For the reflection determine the unweighted cot field. The elementary identity \(\sum_{m=0}^{M-1}\cot\pi(x+m/M)=M\cot\pi Mx\) (log differentiation of the sine product) gives
\[
 \frac1N\sum_{m,j}\cot\pi(X+u/N-θ_{mj})=\frac1K\sum_j\cot\pi(T+u/K-s_j).            \tag{11}
\]
For T in the interior of a constant interval, the right side differs by o(1) from
\[
 r_0\cot\pi(r_0u+S_K)+Hρ(T),\quad r_0=ρ(T),\quad Hρ(T)=\operatorname{pv}\int_0^1ρ(v)\cot\pi(T-v)dv.               \tag{12}
\]
For a direct proof use a symmetric radius δ>0 about T wholly inside that interval, split the sum into near and far, and let K→∞ first. On the near range the arithmetic nodes are exact; replacing cot by 1/(π times argument) costs O(δ²) uniformly on bounded u-sets away from the poles. The symmetrically truncated arithmetic harmonic sum gives the cotangent at phase r_0u+S_K, including the O(1/Kδ) incomplete end mismatch. The far sum is a Riemann sum in the quantile variable, converging uniformly at T a fixed distance from jumps and for bounded u. The removed near integral of constant density has symmetric principal value zero; far integral is Hρ(T). Sending δ↓0 proves (12), also through a compact restriction away from lattice poles. For fixed T the limit of the logarithmic expression defining Hρ is finite except jumps, which are a null event. Equation (12) can also be proved directly by piecewise constant integration; no global weak law alone determines its Hρ term.

For centered Haar marks, first take finitely many neighboring lattice labels, then take the cutoff to infinity. The omitted far centered cot contribution has fixed-u second moment ≤C/L when microscopic distance >L by (4) and the minimum gap bound, or by averaging over X and using \(N^{-1}\int_{dist>L/N}\cot²πt\le C/L\). Uniform compact control follows by bounding expected derivative on the same fixed label cutoff: away from the compact interval derivative coefficients are O((1+distance)^{-2}) and their sum ≤C/L (uniform gaps), while centered absolute mark means are bounded. The same analysis works for approximate design moments. The local marks converge to independent exponentials, independently of T and S by the uniformity of §2. Hence the full equation (3) at level zero tends to
\[
 r_0\mathcal F(r_0u+S)+Hρ(T)=0,\qquad \mathcal F(x)=\cot\pi x+\frac1\pi\sum_{j\in\mathbb Z}\frac{E_j-1}{x-j}.     \tag{13}
\]
The independent mean-zero series converges a.s. at one noninteger x (finite sum of variances); differentiation is locally absolutely summable off poles, since expected absolute derivative tail is O(1/L). It therefore defines a continuous field off the integers, with derivative \(-\pi^{-1}\sum_j E_j/(x-j)^2\) by the cot partial fraction identity, and positive residues. This gives local joint convergence by the same root argument as §4. In each gap (j,j+1) let \(j+T_z^{(j)}\) be the root of \(\mathcal F(x)=z\), with \(T_z^{(j)}\in(0,1)\). Conditional on T, the output points are
\[
 \left\{\frac{j+T_z^{(j)}-S}{r_0}:j\in\mathbb Z\right\},\qquad z=-Hρ(T)/r_0.      \tag{14}
\]
In particular the far deterministic field is an actual level difference, even though no particle intensity escapes and the input short traces vanish exactly. All constants in this construction concern explicit nonnative spectra.

## 6. An output-only measurable statistic detecting the level

The single-gap root T_z:=T_z^{(0)} is a strictly decreasing continuous function of z for each realization of the marks. Conditional on all other marks, varying E_0 moves this root strictly monotonically (the field at every interior x increases strictly with E_0), so \(e^{2\pi i T_z}\) is not constant a.s. Define
\[
 d(z)=1-|E e^{2\pi i T_z}|>0.                                        \tag{15}
\]
The function d is continuous by dominated convergence and even: reflect x→1−x and reverse labels, which sends the field to its negative in law. Its minimum is strictly positive on any compact set of z.

As z→+∞, the root tends to 0 and
\[
                  zT_z\longrightarrow E_0/\pi\quad\text{in every fixed }L^p.       \tag{16}
\]
Here are the tail details, not just a pathwise Taylor expansion. For 0<x≤1/2 write \(\mathcal F(x)=E_0/(\pi x)+R(x)\). The remainder has a finite limit at zero. Its supremum on that half-gap has an exponential upper tail: the deterministic cot remainder is uniformly bounded, the centered value \(\sum_{j\ne0}(E_j-1)/(-\pi j)\) has an exponential moment in a neighborhood of zero by independence and square-summability of the coefficients, and its variation is bounded by C\(\sum_{j\ne0}|E_j-1|/j²\), which has a positive exponential moment because the coefficients are summable. Denote the supremum by Z. The event T_z>1/2 requires \(\mathcal F(1/2)>z\), hence has exponentially small probability from the bound \(2E_0/\pi+Z\). Also Pr(Z>z/2) is exponentially small. Outside these events the root equation gives \(zT_z≤2E_0/\pi\). On the exceptional set 0<T_z<1 gives negligible pth scaled moment for every p. Since a.s. \(zT_z=E_0/\pi+T_z R(T_z)\to E_0/\pi\), this proves (16). Expanding the Fourier mean to second order with the third moment remainder now yields
\[
 |E e^{2\pi i T_z}|^2=1-4\pi²\operatorname{Var}(T_z)+O(E T_z³+(E T_z²)^2)
 =1-4/z²+o(z^{-2}),
 \qquad \boxed{\ d(z)\sim2/z²\ }.                                 \tag{17}
\]
By symmetry this holds at both signs of infinity.

The output (14) itself, without seeing the initial lattice or any marks, determines r_0 and d(z) as measurable functions. The first is its a.s. limiting count density, by one point per lattice gap. Conditional on T,S, \((T_z^{(j)})_{j\in\mathbb Z}\) is a translated function of the two-sided iid marks, hence ergodic under j→j+1. Therefore
\[
  \lim_{L\to\infty}\left|\frac1{\Xi'([-L,L])}\sum_{y\in\Xi'\cap[-L,L]}e^{2\pi i r_0 y}\right|=|E e^{2\pi i T_z}|.       \tag{18}
\]
At most two incomplete lattice gaps are immaterial. The phase e^{-2πi S} cancels in modulus. Use integer L if desired; the limits define Borel statistics on the respective full-probability sets. This does not assume the initial and output processes jointly observed.

## 7. Distinct asymptotic output tails

For a piecewise constant profile the explicit Hilbert field is
\[
 Hρ(T)=\frac1\pi\sum_b \Delta_b\log|\sin\pi(T-b)|,                   \tag{19}
\]
where Δ_b=ρ(b^+)−ρ(b^−) at a jump b; integrate cot separately on each interval. In the low-density region, Hρ stays bounded except at its bounding jumps. For A its bounding jump at 0 has absolute jump 2a, and the other a; for B both have absolute jump a. At each endpoint, \(|Hρ(T)|=(|\Delta_b|/\pi)\log(1/|T-b|)+O(1)\), because distinct remaining jumps are away from b. Thus with z=−Hρ(T)/l, uniform T conditional on ρ(T)=l satisfies
\[
 \lim_{t\to\infty}t^{-1}\log\Pr(|z|>t\mid r_0=l)=-\frac{\pi l}{J},\quad J=\max_{b\text{ bounds low region}}|\Delta_b|.       \tag{20}
\]
The finite positive interval lengths only affect multiplicative constants. Since d is positive on compact z-sets and (17) holds, for small ε the event d(z)<ε is squeezed between tail thresholds \((\sqrt2±o(1))/\sqrt\epsilon\). Consequently
\[
 \boxed{\lim_{\epsilon\downarrow0}\sqrt\epsilon\log\Pr(d(z)<\epsilon\mid r_0=l)=-\frac{\sqrt2\pi l}{J}.}             \tag{21}
\]
The two rates differ (J=2a for A, J=a for B) for the measurable output-only statistics (18). This proves C, a genuine failure of weak forward continuity at fixed rank-one reflection. It is not a failure of the previously established common-root weak Dyson semigroup continuity, which uses a different mechanism.

## 8. Scientific boundary and next step

The recent native unit-component-density criterion (e.g. #703's `native_full_common_origin_sine_iff_initial_mesoscopic_density.md`) is exactly the missing input for the positive rank-one continuity theorem. A genuinely physical comparison of the native fixed pin to its rank-one update (not merely a marked trace Gaussian law) would therefore yield a stationary law of the infinite weighted interlacing chain. Such invariance already forces simplicity: multiplicity m>1 leaves m−1 and creates no new repeated atoms in open gaps; the excess-count intensity drops by the intensity of repeated atom locations, contradicting invariance unless the latter is zero. But a proof of native rank-one invariance, and a proof that all such stationary unit-density bead-chain laws are Sine₂, are separate requirements; neither follows from the design, from the continuity/gauge theorem, or from the Sine fixed point. Najnudel–Virág explicitly leave the Gibbs characterization uniqueness issue open in their introduction; no invariant-law uniqueness is imported. The positive half does not evaluate native J₂, and the negative half does not refute native Sine₂. The new issue resolved is precisely whether common-origin weak law alone can carry a different physical randomization, and why the rank-one route, unlike heat, needs the component-density condition.
