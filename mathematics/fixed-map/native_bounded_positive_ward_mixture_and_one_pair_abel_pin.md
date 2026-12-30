# Bounded positive Ward alone forces the sine density mixture; one positive pair Abel upper pin forces full weak Sine₂ and the canonical pair value

**Status.** New general identification/compactness theorem for deterministic periodic spectra with one common origin and also for their annealed versions. It removes every prelimit count moment, density or logarithmic energy hypothesis from the *mixture* conclusion. A single fixed positive pair Abel upper bound at the unit-density sine benchmark upgrades the mixture to full weak Sine₂ and supplies pair uniform integrability at the same time. This is a new strictly weaker complete conditional BGS route; neither the actual bounded marked Ward expectation limit nor the one positive Abel upper pin is established for the literal fixed map here. No claim is made of a new general-beta DLR uniqueness theorem. The beta-two mixture identification uses the previously credited deterministic Kuijlaars–Miña-Díaz theorem as in TRACE-1576.

Companions: `screened_dipole_ward_full_dlr_and_weak_sine.md` (SHA 2b5cdcac976aec0cdf311f7d15df3ce06c4ad25c59d7a6fa324e8cd392021619), `native_positive_poisson_probes_generate_screened_marked_ward.md` (SHA 02a40a5f1b6dd18e9e2f6ba7fc42fee8ca9cebc22437ce433ba13899359a0ae7), `native_paired_height_poisson_ward_localization_first_count_only.md` (SHA 9e4af496ffe26ecee32ae7e8c8d3189ac0aabbfc68df7c37544844ec15dfb125), and actual phase comparison `native_actual_phase_transfer_and_weighted_positive_ward_bilinears.md` (SHA 81c669d2fb76b4ebd31f047ed5240a3d56516b61a43107d8829189b843f73484). The novelty is the **bounded observation → limiting screened identity → ordinary conditional Gibbs despite arbitrary density/lack of second moments**, by reciprocal-PV exterior cutoff and bounded reservoir count, and the final one-pair-moment strict-convex pin. The preceding screened theorem used polynomial subquadratic count variance to justify an untruncated ordinary Ward expectation; we avoid that stronger step here.

## 1. Complete theorem and hypotheses

For dimension $N$ put the $N$ actual eigenlabels of any unitary spectrum on a circle of unfolded integer length $N$, periodically extend and center at one uniform origin. Let $P_N$ be the resulting stationary point-process law; exact intensity equals one, even when labels repeat. One may also take an extra expectation over random spectra of size $N$ before the independent uniform origin (this will be useful only for the already rigorously transferable native diffuse phase ensemble).

Use the bounded positive marked screened probe tests precisely of Theorem A/B of the preceding positive-probe companion: all $u,v,a_0,\ldots,a_d$ are finite fixed real linear combinations of upper-half-plane positive circular Poisson kernels $b_{w,N}(x)=-\Im[(\pi/N)\cot(\pi(w-x)/N)]$, $a_0$ is a nonzero combination with nonnegative coefficients, and $g$ is a bounded smooth scalar of their true linear spectral statistics with bounded first two derivatives and compact support in the first positive coordinate. The screened field is
\[
        f_i=g(S_{a_0},\ldots,S_{a_d})[S_v u(x_i)-S_u v(x_i)] .        \tag{1}
\]
Its finite residual is the true unweighted unfolded Ward divergence, including the cotangent pair contribution and the moving-coordinate derivatives, as in the companions. The requirement is
\[
           \lim_{N\to\infty} E_{P_N}\mathcal W_N(f)=0
          \qquad\text{for every fixed positive marked test (1).}    \tag{2}
\]
**Theorem A (mixture without prelimit UI).** Under (2) alone, every weak subsequential common-origin limit is a mixture
\[
                     P=\int_{[0,\infty)} \mathrm{Sine}_{2,d}\,\sigma(dd),             \tag{3}
\]
where $\mathrm{Sine}_{2,d}$ is the scaled sine process of intensity $d$ (empty process at $d=0$), and the mixing law is precisely the distribution of its almost-sure scalar spatial density. Its mean is the intensity of the weak limit, which is at most one. **No** first-count UI, local square/cubic bound, variance condition, macroscopic density assumption, or unmarked split--join evaluation is required before taking the weak limit. Intensity loss and a density mixture are allowed in (3).

**Theorem B (one fixed positive pair Abel upper pin).** In addition to (2), suppose that for even *one* fixed $a>0$, with $p_m=\operatorname{Tr}U_N^m$ (extra ensemble expectation if applicable),
\[
            \limsup_{N\to\infty}\frac1{N^2}\sum_{m\ge1}e^{-2am/N} E|p_m|^2
                         \le \frac{1-e^{-2a}}{4a^2}.                \tag{4}
\]
Then the full weak law is $P_N\Rightarrow\mathrm{Sine}_2$, the limit in (4) actually exists and is equality, and **every fixed-window squared count is uniformly integrable**. Consequently the ordinary factorial pair measures converge and the original compact order-two weighted tests converge. For the actual canonical weight on $N=41^n$ and the maintained exact relation TRACE-2279, $V_N\to8/3$ and $J_{2,N}\to-4/3$. For the full odd-dimensional weak target use (2), (4) along the full odd sequence. No higher factorial-moment UI is asserted. The upper bound (4) is a single *ordinary positive* Abel pair statistic; it is not the earlier cubic split--join profile and is not required for mixture (3).

As a purely bounded alternative for upgrading (3) to unit-density weak sine, one may replace (4) by
\[
    \lim_{a\to\infty}\limsup_N E\min\{1,|X_{a,N}-1|\}=0,
    \quad X_{a,N}=\frac1N\sum_j\frac{1-e^{-2a/N}}{|1-e^{-a/N}e^{i(s+\theta_j)}|^2}.       \tag{5}
\]
This condition uses only fixed-then-large widths and the positive Poisson density at a single randomly shifted center. It does not by itself give pair UI. The count condition (D) of TRACE-1576 likewise pins the mixture if convenient, but is no longer needed to pass the screened identity to its limit.

## 2. Passing the bounded positive probe tests without count UI

Tightness of $P_N$ follows from exact intensity one and compact exhaustion. Any subsequential limit $P$ is stationary, with intensity at most one: apply Fatou to nonnegative continuous compact test functions. In particular its deterministic endpoints are unoccupied almost surely. Thus every fixed interval count has finite expectation under $P$ itself; no statement about prelimit count UI is inferred from this.

Write $r_w(x)=1/(w-x)$ for the line cotangent limit when $\Im w>0$, $b_w=-\Im r_w>0$, and $a_w=\Re r_w$. The finite circular $b_{w,N}$ is precisely the positive periodization of $b_w$, and satisfies uniform bounds $|b_{w,N}|\le C(1+d_N(x))^{-2}$ for fixed probes. The same uniform bound holds for every fixed derivative in a compact set of probes and for a conjugate difference $a_{w,N}-a_{z,N}$, by Cauchy--Riemann and its compact-path representation. Same-label products of those functions and their derivatives have the same or faster tail. They converge to the corresponding line functions uniformly on compact sets by the cotangent limit. For each such function $h_N$ we have
\[
  S_{h_N}(P_N)\ \Longrightarrow\ S_h(P)                             \tag{6}
\]
jointly for every fixed finite list. Indeed truncate all functions by a smooth cutoff on $[-L,L]$ and use vague convergence and the compact uniform convergence, controlling any uniform value error by the tight local count (bounded first mean suffices). The expectation of the *absolute* discarded tails is $O(1/L)$ uniformly in $N$ by exact intensity one (and likewise for $P$ with intensity at most one), hence they vanish in probability uniformly. This proves (6) by truncated approximation, with no first-count UI. The limiting sums are a.s. absolutely convergent.

For every fixed positive marked test (1), use the exact finite residual representation from the preceding probe and phase-transfer companions. Its leading wedge terms are combinations of $2G S_{b_w}S_{b_z}S_{a_w-a_z}$, all other terms same-label products and scalar marked derivatives. These are functions of precisely the finite statistics in (6). Every statistic is dominated in absolute value by the first nonnegative reference statistic times a fixed constant. By the scalar mark cutoff and bounded derivatives the residual is a uniformly bounded continuous polynomial-times-mark function of these feasible observation vectors; outside the support it is zero (including the relevant partial derivatives). One may extend by clipping other coordinates outside the compact feasible support if needed. The coefficients converge to their line versions, or use the product-of-observables formula directly with the corresponding line kernels. Joint convergence (6) and boundedness therefore give convergence of its expectation to the corresponding line functional. In particular (2) gives zero expectation of every such **global line positive-probe marked residual** in $P$.

We check that this line functional really is the screened Ward residual, not an analytically defined surrogate. For any stationary finite-intensity law, the symmetric reciprocal sum
\[
       \lim_{L\to\infty}\sum_{1<|x|<L}\frac1x                       \tag{7}
\]
exists almost surely. This is the established stationary Cotlar application in TRACE-1576 §3, using the classical two-sided $L^1$ ergodic Hilbert transform of Cotlar (1955), as stated in the primary formulation Çömez, *The Ergodic Hilbert Transform for Admissible Processes*, Canad. Math. Bull. 49(2) (2006), pp.203–212, p.203 Introduction, DOI 10.4153/CMB-2006-021-2. Specifically unit-bin counts are in $L^1$, their symmetric ergodic harmonic sum converges a.s., inverse-square bin replacement errors have finite expectation by stationarity, and the outer partial-bin errors vanish a.s. by Borel–Cantelli from integrability of the unit-bin count. The same proof supplies all real cutoffs. No norm convergence of (7) is assumed. The inverse-square far sum is absolutely summable a.s., with finite expectation. Thus $A_w=S_{a_w}$ exists by symmetric PV, since its tail differs from $-1/x$ by $O(x^{-2})$, and $B_w=S_{b_w}$ exists absolutely. In particular $S_{a_w-a_z}=A_w-A_z$ is the absolute convergent difference.

For the line kernel $k(x-z)=1/(x-z)$ the exact identity
\[
 k(x-z)(b_w(x)-b_w(z))=a_w(x)b_w(z)+a_w(z)b_w(x),\qquad b_w'=2a_w b_w
\]
holds with continuous divided differences at coincidences. Hence the single-probe unweighted loop on any **finite** labelled truncation is $2 A_{w,L} B_{w,L}$. To evaluate the global wedge, restrict the derivative and pair sums to $[-L,L]$, keeping the full scalar coefficients $S_u,S_v,G$ and derivatives of $G$ given by its full linear statistics. The leading part tends to $2G B_w B_z(A_w-A_z)$ by this exact truncated identity and (7); other statistics converge absolutely. Equivalently use the corrected symmetric kernel $J_u$ of the earlier probe companion, now on the line. Its reciprocal-$3/2$ separable bound makes its double sums absolutely convergent a.s. by finite intensity and $\sum (1+|x_j|)^{-3/2}<\infty$ a.s.; the outer correction has exact limit $-\sum_j f_j\Re r_i(x_j)$ because $\sum_j f_j=0$ converges absolutely and the symmetric conjugate sum has a finite PV. Both descriptions give the same bounded line functional. Thus these are legitimate global screened Ward identities in the limiting law with precisely the correct finite-to-line summation convention.

Apply the paired-height localization proof of the preceding companion **within this fixed law $P$**. Its local first-count UI is automatic from its finite intensity (not a uniform prelimit claim). The line version of the stronger corrected kernel estimate is identical, and the paired-height positive approximate identity with reference positive damping is precisely the line construction used there; no periodization is needed in this application. The same cutoff argument (finite mean of the reference probe, compact-count linear tail integrability, and derivative of the positive reference mark bounded by its inverse cutoff) proves zero expectation for all compact local screened fields. Such compact screened residuals are absolutely summable after grouping the far terms; their expectation is finite because at most the fixed number of moved labels occur and the nearby count and inverse-square distant tail enter linearly. We have therefore obtained the honest local screened Ward condition in $P$ without any prelimit UI or limiting second moment assumption.

## 3. Restoring ordinary conditional Ward with exterior reciprocal cutoff and bounded reservoir density

By stationarity and the ergodic theorem on unit-bin counts, both half-line normalized counts converge almost surely to the same finite random variable $D\ge0$, with $ED$ equal to the intensity of $P$. Interpolate integer lengths by monotonicity. On $D=0$ the configuration is empty a.s., by applying conditional expectation of the unit-bin count to the invariant zero-density event and then stationarity over all integer bins. The random spatial density $D$ is unchanged by editing a configuration on a bounded interval, hence it is measurable from that interval's exterior. On $D>0$ the reciprocal PV (7) is still available without any norm bound. We now derive the ordinary Gibbs equation on every such positive-density component; no unweighted integrability of the ordinary reciprocal drift is required.

Fix a compact local vector field $f$ supported in a bounded centered $J$, with bounded number of moving labels and first fibre derivatives as earlier, but not necessarily screened. Write $S=\sum_i f_i$, a bounded scalar. Choose a fixed centered radius $L_0>2\operatorname{radius}(J)+2$, not meeting any deterministic atoms almost surely. Let $w$ be a nonnegative smooth compactly supported scalar in $(1,2)$, $m_w=\int w>0$. For fixed parameters $K>0$, $\epsilon>0$, $M>0$ choose smooth cutoffs $\eta_K$ of nonnegative density, $\chi_\epsilon$ of nonnegative reservoir mass, and $\phi_M$ of signed reciprocal sum, taking values in $[0,1]$:

* $\eta_K=1$ on $[0,K]$ and zero on $[2K,\infty)$;
* $\chi_\epsilon=0$ on $[0,\epsilon m_w]$ and one on $[2\epsilon m_w,\infty)$;
* $\phi_M=1$ on $[-M,M]$ and zero outside $[-2M,2M]$.

Take a fixed $C>4$, then $R$ large compared to $L_0$. With all sums over actual labels including repeated ones define
\[
 T_R=\sum_j w(x_j/R),\quad L_{CR}=\sum_{L_0<|x_j|<CR}\frac1{x_j},\quad
 \omega_R=\eta_K\left(\frac{C_{[-CR,CR]}}{2CR}\right),\quad
 \Gamma_R=\omega_R\,\chi_\epsilon(T_R/R)\,\phi_M(L_{CR}).               \tag{8}
\]
All cutoff coordinates are independent of any moving-label derivative in $J$ (the count coordinate uses its fixed fibre). Define the compensated field on the union of the local interval and the distant reservoir $(R,2R)$ by
\[
       F_i=\Gamma_R f_i\ (x_i\in J),\qquad
       G_j=-\Gamma_R S\,\frac{w(x_j/R)}{T_R}\ (R<x_j<2R),              \tag{9}
\]
zero elsewhere, with smooth zero convention whenever $T_R/R\le\epsilon m_w$. Thus the total displacement is identically zero, including zero denominator events, and its total absolute mass is bounded by the fixed sum of absolute components of $f$ plus $|S|$, uniformly in $R,C,K,\epsilon,M$. The density cutoff imposes a deterministic local count cap at most $4KCR$ whenever any component/derivative is nonzero. Thus this is a legitimate screened local field on the fixed-at-this-step interval $(-CR,CR)$ after the usual smoothing of the boundaries of $J$ and $\pm L_0$. As in the preceding screened theorem, multiply by a smooth common cutoff switching off when any label is in a narrow strip at these boundaries. The support of every moved label (in $J$ away from its own boundary or in the reservoir away from $\pm L_0,\pm CR$) never intersects those strips for sufficiently small strip width. Hence the cutoff derivatives contribute zero in the moving-label divergence. The fixed enclosing count cap bounds local pair divided differences at each fixed $R,C$ uniformly in strip width (all components near those boundaries are zero; elsewhere the common cutoff multiplies the bounded fixed-fibre difference quotients). Distant grouped tails are integrable. Letting those strips shrink by dominated convergence at fixed $R,C$ justifies the screened identity for (9). The density count cutoff itself is constant within the enclosing fibre. No use of a local second moment enters this justification.

We evaluate that identity with symmetric cutoff $|y|<CR$, let $R\to\infty$ at fixed $C,K,\epsilon,M$, then let $C\to\infty$. The omitted combined screened tail is bounded in absolute expectation by $C_f/C$ uniformly in $R,K,\epsilon,M$: the center subtraction leaves $\sum_i(F_i+G_i)[(x_i-y)^{-1}+y^{-1}]$, bounded by $C_f R|y|^{-2}$ for $|y|>CR$, and integrate by the finite intensity of $P$. This is the same absolute screened tail as in the first theorem but uses no density moment.

The local divergence is exactly $\Gamma_R\sum_i\partial_i f_i$. In the local *unbalanced* truncated interaction, write $W_{CR}(f)$ for the usual local divergence plus truncated pair term of $f$ itself. It decomposes as
\[
                       W_{CR}(f)=Z_{CR}(f)-2S L_{CR},                \tag{10}
\]
where $Z_{CR}$ has an integrable limit and is dominated in absolute value by a fixed integrable random bound: the pairs within $[-L_0,L_0]$ are bounded by a constant times that count, and for exterior $y$ use the absolutely summable correction $(x_i-y)^{-1}+y^{-1}$, whose absolute expectation is finite by inverse-square tail and intensity. By (7), $L_{CR}\to L_\infty:=\lim_{L\to\infty}\sum_{L_0<|y|<L}1/y$ a.s. Multiplication by $\phi_M(L_{CR})$ bounds the potentially nonintegrable last term in (10) by $2\|S\|_\infty\,2M$. This is the key reciprocal cutoff, not an assumption that ordinary Ward is integrable. Using the density limits and bounded convergence with the $Z$ domination, the local contribution tends in expectation to
\[
            E[\eta_K(D)\chi_\epsilon(Dm_w)\phi_M(L_\infty)\,\mathcal W(f)] ,         \tag{11}
\]
where $\mathcal W(f)$ is its a.s. finite ordinary PV residual. It may be unbounded/nonintegrable without the indicated reciprocal cutoff.

The reservoir divergence tends to zero. Derivatives of $w(x_j/R)$ contribute $1/R$, coefficients containing $T_R^{-1}$ are bounded by $(\epsilon m_w R)^{-1}$ on their support, and the enclosing count cap gives at most $4KCR$ reservoir labels. The derivative of $\chi_\epsilon$ adds its fixed derivative times $1/R$; the exact quotient differentiation is the same as equation (12) of the earlier screened theorem. Thus these terms are $O_{K,C,\epsilon}(1/R)$ deterministically. There is one extra derivative from the reciprocal cutoff: on a moving reservoir label $x_j\in(R,2R)$, $\partial_j L_{CR}=-1/x_j^2$, bounded by $R^{-2}$. Its contribution, using bounded total compensator mass and bounded $\phi_M'$, is $O_M(R^{-2})$. The density count cutoff is constant on its fibre and has no derivative. There is no reciprocal-cutoff derivative in the original local moves because $L_0$ exceeds their support.

For the reservoir interaction define $\nu_R=R^{-1}\sum_{|x_j|<CR}\delta_{x_j/R}$. The density limits imply $\nu_R\Rightarrow D\,du$ on $[-C,C]$ almost surely as $R\to\infty$. With the same continuous divided difference $b(u,v)=(w(u)-w(v))/(u-v)$ (extended by $w'(u)$), the exact signed reservoir pair term is
\[
 -\frac{\Gamma_R S}{T_R/R}\left[\iint b(u,v)d\nu_R(u)d\nu_R(v)-\frac1R\int w'(u)d\nu_R(u)\right].          \tag{12}
\]
The subtracted diagonal is exactly one self-label per label, not a deletion of all coincident geometric pairs. On the nonzero density cutoff, $\nu_R([-C,C])\le4KC$ deterministically; the denominator is bounded below by $\epsilon m_w$ on the support of $\chi_\epsilon$. Thus (12) converges in expectation by bounded dominated convergence, with no $L^2$ concentration assumption. The limiting reservoir contribution is
\[
 -E\left[\eta_K(D)\chi_\epsilon(Dm_w)\phi_M(L_\infty) S D\right]\,\frac1{m_w}\iint_{[-C,C]^2} b(u,v)dudv .       \tag{13}
\]
The expression at $D=0$ is zero by the reservoir cutoff (continuous regularized quotient); here the zero-density configuration is already a vacuum. On the support of $\eta_K$ the density is at most $2K$. The continuum kernel satisfies the exact previous identity
\[
                 \iint b(u,v)dudv=2\int w(u)\log\frac{C+u}{C-u}du=O(m_w/C).            \tag{14}
\]
This follows by symmetric inner principal value, or by integrating the continuous divided difference after deleting and then restoring a vanishing diagonal strip. Thus (13) has size $O_{K,f}(1/C)$. Combine the exact zero screened expectation, the grouped tail, (11), the negligible reservoir divergence and (13), then let $C\to\infty$. We obtain for every fixed $K,\epsilon,M$ and every such compact local field $f$ the **localized ordinary identity**
\[
             E[\eta_K(D)\chi_\epsilon(Dm_w)\phi_M(L_\infty)\,\mathcal W(f)]=0 .       \tag{15}
\]
This derives what is needed without ever requiring $E|\mathcal W(f)|<\infty$ globally. The positive-density reservoir, reciprocal cutoff and deterministic density-count cap replace the stronger variance and $L^2$ PV bounds in the first screened theorem.

## 4. Conditional DLR and mixture identification

Take a rational centered interval $I$ and fix a count $n$. Condition on the true exterior and this count as in the first screened theorem; use a uniformly labelled version on $I^n$ for the conditional measure. Let $f$ be a compactly supported smooth permutation-equivariant vector field in $I^n$, with a multiplier given by an arbitrary bounded smooth exterior cylinder (and the count indicator). It is a fixed local test in the proof of (15) (enlarge the local interval to include the cylinder's support while keeping moved labels inside $I$). Fix $L_0$ large enough to contain that support when applying the reciprocal cutoff if desired. More economically, one can take a fixed $L_0>2\operatorname{radius}(I)+2$ for all such cylinder multipliers: no moved label lies near $L_0$, and the reservoir eventually lies outside the fixed support of each multiplier, so the same proof with that $L_0$ works unchanged. The reciprocal sum $L_\infty$, density $D$ and all three cutoffs in the limiting multiplier of (15) are measurable from the exterior of $I$, not from the trial inside coordinates. The conditional reciprocal field on compact subsets of $I$ is finite and smooth by (7) and absolute convergence of differentiated inverse-square tails. The localized Ward expectation is integrable by (10), so the usual monotone-class argument on smooth exterior cylinders gives the ordinary conditional equation (18) of the first screened theorem for almost every exterior and count on the set where that exterior multiplier is positive. Use a countable dense family of compact $C^1$ tests on each labelled fibre, then approximate within that compact (the exterior field is bounded there), so they all hold on a common full set. Now take a countable union over $K,M\to\infty$ and $\epsilon\downarrow0$. This covers every exterior with $0<D<\infty$ and finite $L_\infty$. Dividing out the positive exterior multiplier therefore gives the full ordinary conditional Ward on that event. On $D=0$ the configuration is empty and the conditional statement is trivial.

We can now invoke exactly the remaining steps of the first screened theorem, which are conditional on (18) and do not use its earlier variance estimates. In particular the collision test $\phi_i=c(x)\sum_{j\ne i}(x_i-x_j)\rho((x_i-x_j)/\delta)$ has bounded divided differences and limit coefficient $m(m-1)(m+1)>0$ on a multiplicity-$m$ cluster; its conditional use forces simplicity. On the ordered open chamber the distributional equation $\partial_i\mu=(\partial_i\log W)\mu$ has positive smooth $W=\prod_{i<j}(x_j-x_i)^2\prod_i q_\zeta(x_i)$, so $W^{-1}\mu$ has zero distributional gradient and is a constant multiple of Lebesgue measure on the connected chamber. The strictly positive exterior weight $q_\zeta$ is the symmetric normalized log product, with uniform compact convergence by the reciprocal PV and inverse-square tail. This recovers the full count-preserving beta-two conditional Gibbs density on every rational centered interval. Conditioning inside a larger such interval yields the same specification for every fixed bounded Borel set. There is no assumption of number rigidity or a priori log-gap energy.

Apply the stationary finite-intensity beta-two DLR mixture classification TRACE-1576, Theorem A. Its deterministic kernel input is Kuijlaars--Miña-Díaz, *Universality for conditional measures of the sine point process*, J. Approx. Theory 243 (2019), 1–24, Assumption 1.2 and Theorem 1.3, DOI 10.1016/j.jat.2019.03.002, [arXiv:1703.02349v2](https://arxiv.org/pdf/1703.02349v2). The a.s. two-sided spatial densities and symmetric reciprocal sum verified above are exactly the relevant conditions, after scaling each positive-density component to unit density. It identifies the mixing law as $D$ in (3). This proves Theorem A for every subsequential limit of the original periodic laws; not even the previously assumed first-count UI was needed for passing the bounded tests.

## 5. One positive pair Abel upper pin is enough and also supplies square UI

Let $X_{a,N}$ be the positive density in (5) at one fixed $a>0$. Its exact mean over origin is one and its second moment is
\[
       E X_{a,N}^2=1+\frac{2}{N^2}\sum_{m\ge1}e^{-2am/N}E|p_m|^2.      \tag{16}
\]
It is one of the positive observation statistics in §2 (with height $a/(2\pi)$ and factor $1/\pi$). Under weak subsequential $P_N\Rightarrow P$ it converges in distribution, with no moment assumption, to the actual line statistic
\[
                 X_a(P)=\sum_{x\in\xi}\frac{2a}{a^2+4\pi^2 x^2},\qquad\xi\sim P .    \tag{17}
\]
By (4) and (16) its finite second moments have limsup at most $1+(1-e^{-2a})/(2a^2)$, finite. Therefore first moments are uniformly integrable and $E X_a(P)=1$. By stationarity and the integral-one line kernel in (17), the intensity of $P$ is one, so $ED=1$ in the mixture (3). This proves mean preservation **from the single pair upper condition**, not from a separate count assumption.

Conditional on $D=d$, the exact line sine kernel at density $d$ gives
\[
       E[X_a(P)^2\mid D=d]=F_a(d):=d^2+\frac{1-e^{-2ad}}{2a^2}.       \tag{18}
\]
To verify constants, the kernel $h_a(x)=2a/(a^2+4\pi^2 x^2)$ has Fourier transform $e^{-a|t|}$ in the $e^{-2\pi i tx}$ convention. The density-$d$ sine covariance structure factor is $\min(|t|,d)$: from the determinantal pair density $d^2-|K_d(x-y)|^2$ and $\widehat K_d=1_{[-d/2,d/2]}$, the variance of a linear statistic is $\int|\hat h(t)|^2[d-(d-|t|)_+]dt$. Insert $h_a$ and integrate $2\int_0^\infty e^{-2at}\min(t,d)dt=(1-e^{-2ad})/(2a^2)$. The mean is $d$ by integral one. This includes the vacuum $d=0$ and all finite positive densities. The formula requires only the actual scaled sine law already identified, not a prelimit pair-correlation hypothesis.

The function $F_a$ is strictly convex on $[0,\infty)$: $F_a''(d)=2(1-e^{-2ad})>0$ for every $d>0$, and strict convexity extends to the endpoint by integrating the derivative. Fatou on (16)–(17), the upper pin and Jensen with $ED=1$ give
\[
 F_a(1)\le E F_a(D)=E X_a(P)^2\le\liminf_N E X_{a,N}^2
       \le\limsup_N E X_{a,N}^2\le F_a(1).                          \tag{19}
\]
All are equal. Strict equality in Jensen forces $D=1$ a.s. Consequently $P=\mathrm{Sine}_2$, and since every subsequential limit is so identified, full weak convergence follows. Moreover the moment convergence in (19) along the sequence (each subsequence contains a further with the same conclusion) gives convergence of $E X_{a,N}^2$ to the exact benchmark. Nonnegative variables $X_{a,N}^2$ now converge in distribution and in first moment, so they are uniformly integrable by the standard truncation argument. The positive periodic kernel of $X_{a,N}$ is uniformly bounded below by a positive constant on any fixed compact unfolded interval for all sufficiently large $N$ (same elementary estimate as the cubic companion with $L$ in place of its unit length). Thus $C_I^2\le C_{a,I}X_{a,N}^2$ for every fixed window placed relative to the origin, and its square is uniformly integrable. The ordinary pair transfer through local square UI therefore applies, including the full canonical compact tent clock weight via its summable inverse-square spatial kernel and the exact native decomposition TRACE-2279. This proves Theorem B. In particular no separate soft scalar cap or cubic cap must be added after (4).

For alternative (5), in the mixture law conditional mean of $X_a$ is $D$ and its conditional variance from (18) is at most $1/(2a^2)$, independent of $D$. Thus $E_P|X_a-D|$ tends to zero by conditional Cauchy--Schwarz (the difference is integrable even if $E D^2$ is not finite). The bounded 1-Lipschitz function in (5) passes through distribution convergence at each fixed $a$ by §2; sending $a\to\infty$ gives $E\min(1,|D-1|)=0$. This identifies unit density without any moment upper pin, but pair UI does not follow from these bounded tests alone.

**Native scope and possible phase transfer.** The actual weighted generator-diagonal marked identity and score target, and the deterministic bound for transporting every bounded positive marked residual from the accessible weak-law-transferable small actual phase ensemble, are given in the phase companion. The conditions (2), (4) are meaningful there also, and suffice for the annealed weak Sine law and pair UI in that ensemble. Weak convergence then transfers to the literal pin by TRACE-1953. Transferring its ensemble pair value to the unbounded actual pair statistic at the pin would still require an upper pin or other pair UI at the pin (mean matching alone is insufficient). Directly verifying (2), (4) at the pin closes both weak and pair conclusions on the corresponding sequence. Their evaluation, especially the finite mixed marked residuals and the one actual positive Abel upper, is still unproved. The theorem reduces the genuinely needed weak-statistics assumptions but does not bypass the missing native coherent dynamics.
