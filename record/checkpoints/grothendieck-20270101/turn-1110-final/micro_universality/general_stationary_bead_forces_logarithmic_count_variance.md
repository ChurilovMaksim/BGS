# Fixed-level stationary bead laws force logarithmic number variance: an exact bounded-current dissipation proof without initial second moments

**New general candidate.** Fix one finite real level h. Let P be a stationary simple point process on R with component density one almost surely (not merely mean one), in the natural canonical principal-value state space of the bead process. Concretely, it suffices to assume its two-sided spatial PV unweighted Stieltjes field exists (the Najnudel–Virág state space with linear count growth and balance O(x/log²x) implies this), and the bead update using iid independent positive weights is well-defined by the canonical spatial PV, with one root in each gap. Assume iid weights of mean one, finite fourth moment and E[(-log E_1)_+²]<∞. Suppose the law P is invariant under this ONE fixed-level update. Then for some C depending only on h and weight law,

    Var_P X([0,L)) ≤ C' log(2+L) for all L≥1.                     (0)

The constant for the final small-scale spectral tail can also depend on P; in fact the proof supplies uniform local second-count bounds in the class. No second-moment, gap, count-variance rate, determinantal structure or finite-spectrum realization is assumed initially. For the Gamma(shape β/2, scale 2/β) weights all β>0 satisfy the moment conditions, so (0) plus the companion conservative Palm-Huber theorem `general_rigid_bead_invariant_measure_uniqueness_all_beta_and_positive_marks.md` proves UNIQUE stationary invariant law Sine_β at every fixed level and given positive component density under this canonical state-space condition, with **no prior count-variance bound**. This addresses the fixed-level invariant law problem posed by Najnudel–Virág (PTRF 179 (2021), 589–647, p594), not arbitrary nonstationary configurations or arbitrary dependent/random levels. For mixed component densities the conditional classification is stated at the end (they cannot be forced to coincide from mere intensity). Existence for Sine_β is classical in their arXiv:1904.00848v1 Theorem9. No actual BGS native invariance or density is asserted here. For β=2 the previous Jacobi-dual route gives more (exact one-ratio/pair identity) but the present proof uses no β=2 algebra.

## 1. Canonical field, marks, and the exact bounded current identity

For each spatial root, use z=x+iR, R>0, and let

    F(z)=PV∑_{p∈X}1/(z−p),
    F^m(z)=PV∑_{p∈X}E_p/(z−p),    ξ_R=F^m(iR)−F(iR),
    v_R(x)=−Im F(x+iR)=∑_{p∈X}R/[(x−p)²+R²],
    W(z)=F^m(z)−h, ℓ_R(x)=log|W(x+iR)|, θ_R(x)=arg W(x+iR)∈(−π,0),
    H_h(w)=−i log(w−h) with this branch in the lower half-plane, w_0=−iπ.

The pathwise component-density-one premise already implies exact intensity one without assuming even an initial first count moment. For the stationary integer-shift process C_j=X([j,j+1)), truncate C_0 at m and apply Birkhoff to min(C_0,m): its time average is bounded above by the time average of C_j itself, which tends to one by the given pathwise density. Thus E min(C_0,m)≤1 for every m. Monotone convergence gives E C_0≤1; Fatou of the nonnegative untruncated averages gives 1≤liminf E(n^−1 Σ_{j=0}^{n−1} C_j)=E C_0. Hence E C_0=1 and the stationary intensity is exactly Lebesgue measure. The same applies after conditioning on a positive component density and rescaling.

We use the same iid marks for every probe of a single update. The canonical spatial PV is assumed for F; F^m then follows from convergence of the mean-zero noise series at one anchor z=i (independent centered conditional summands with square-summable coefficients) and absolute locally uniform compensation of the remaining differences (z−p)^−1−(i−p)^−1=O_K(p^−2) on every fixed compact off the poles, using finite mean marks and the linear point-count growth. This handles the canonical spatial truncation itself. Derivatives of the field are absolutely locally uniformly convergent. In particular at fixed R, given X, ξ_R has mean zero and

    E(|ξ_R|²|X)=σ² v_R/R,
    E(|ξ_R|⁴|X)≤C (v_R/R)².                                     (1)

Here Σ |iR−p|^−2=v_R/R, finite a.s. by intensity. The fourth bound follows by independence of centered weights and the fourth-moment expansion (or applying the real centered expansion to two real coordinate sums); passage to the infinite series follows by conditional L4 Cauchy. The output configuration Y is simple and interlaces X strictly, and its component density stays one by the count difference bound ≤2 on every interval.

The canonical field F(z) tends to w_0 as R→∞ along the imaginary vertical line at a spatial root, almost surely: its imaginary part by the two-sided count density and Poisson summation by parts; for its real part let L(t)=∑_{0<|p|≤t}1/p, a convergent PV by the assumed canonical field (the O(1/p²) difference from 1/(i−p) is absolute). The real broad sum equals minus the Stieltjes integral of p_R(t)=t²/(R²+t²) against dL(t); integration by parts and the finite limit L(∞) write it as a bounded compensated integral against p_R'(t)dt of mass one escaping to infinity, hence it tends to zero. A deterministic spatial root is not an atom a.s. by stationarity. Marked field F^m(iR)→w_0 in probability by (1) and E v_R=π (Campbell exact intensity). The same holds for any other spatial root. The fields are translation-covariant: shifting the symmetric spatial cutoff by a fixed amount changes far boundary sums by o(1) because each fixed-width boundary strip has count o(R) from one-sided density C([0,R])/R→1 (and the reversed count law), and mark sums on either strip are also o(R) by the full ordered mark strong LLN applied at its endpoints; in the NV state space this is also exactly their Stieltjes covariance theorem. The following argument only needs that canonical covariance, and existence of the vertical limits.

Let J(s)=1 if s lies between an old pole x_i and its new root y_i, so for s away from poles and roots J(s)=1_{F^m(s)>h}. It is bounded, with distribution derivative J'=X−Y. The imaginary boundary value of log W is −π(1−J) a.e.; the only excluded real points are poles and roots, locally finite. Because θ(z) is bounded harmonic, it is exactly the Poisson extension of this boundary function. If F_Y is the canonical unmarked field of Y, then

    F_Y(z)−F_X(z)=∂_z log(F^m(z)−h).                             (2)

Indeed the imaginary part on each positive height is identical on both sides: v_Y−v_X=π P_R*(Y−X)=−π∂_x P_R*J and ∂_x θ=π∂_x P_R*J, where P_R=R/[π(x²+R²)]. The difference is holomorphic with zero imaginary part hence a real constant. The left side tends to zero at vertical infinity: either both canonical fields have the density-one limits just proved (Y belongs to the same state space by stationarity), or directly using the bounded J primitive, integrating by parts against (z−s)^−1 gives ∫J(s)/(z−s)² ds with norm ≤π/R. The right side similarly vanishes because

    |∂_z log(F^m(z)−h)|≤1/R,

as |(F^m)'(z)|≤∑ E_p/|z−p|²=−Im F^m(z)/R and |F^m(z)−h|≥−Im F^m(z). Thus the additive gauge in (2) is exactly zero.

Define the real increment D_R(x)=v_Y(x+iR)−v_X(x+iR). By (2) and Cauchy–Riemann for log W,

    D_R=−∂_x θ_R=∂_R ℓ_R,       |D_R|≤1/R.                      (3)

The positive imaginary density v, θ and D obey the upper half-plane Poisson semigroup (v by its point kernel, θ by bounded harmonic extension, D by differentiating θ). Finite ℓ-differences across heights are bounded in absolute value by the log ratio of heights and obey the same Poisson-height-shift identity by integrating D. No unbounded log convolution exchange is required for these differences.

## 2. Uniform log-field moments, and exact integrated stationary energy without L² fields

Both unmarked and marked W lie in the open lower half-plane; set U=iW in the right half-plane. For A>0 the bounded harmonic function Re[U/(U+A)] lies in [0,1] and is at least 1/2 on |U|≥A. Its expectation under the stationary horizontal field is constant in R: the expected bounded harmonic function is independent of x by stationarity, hence affine in vertical height, and boundedness on R>0 makes it constant. The vertical limit U→i(w_0−h) has positive real part, so this constant is its value there. For A≥1 it is ≤C_h/A. Apply the same argument to the right-half-plane variable 1/U, whose vertical limiting reciprocal is finite, to get P(|W|≤1/A)≤C_h/A. These uniform upper and lower tails imply, at each fixed p<∞,

    sup_R E |log|W(iR)||^p ≤C_(h,p),                              (4)

for both marked and unmarked fields. In particular H_h(F^m(iR))→H_h(w_0) in L² as R→∞ by convergence in probability and uniform >2 moment in (4). All analytic and field functions here are measurable under canonical PV truncation limits.

Stationarity at a fixed height y gives the same distribution for v_Y(y) and v_X(y). Although their squared means could initially both be infinite, stationarity and (3) imply the exact DIFFERENCE identity

    2 E[v_y D_y]+ E D_y²=0.                                     (5)

Indeed |v_Y²−v_X²|≤(2v_X+1/y)/y has finite mean by E v_X=π; apply equal distribution to min(M,v²) and dominated convergence of the integrable difference. This is not subtraction of two infinite moments. All expectations in (5) are at spatial location 0; stationarity holds jointly for the old and marked/new fields under horizontal translations.

For T>R let B=(R+T)/2. Using v_y=P_(y−R)*v_R and P_(y−R)*D_y=D_(2y−R), translation invariance and Fubini give E[v_y D_y]=E[v_R D_(2y−R)]. Here v_R is integrable and D is bounded uniformly in x, so Fubini absolute. Integrate (5) for R≤y≤B; (3) gives

    E[v_R (ℓ_R−ℓ_T)] = ∫_R^B E D_y² dy.                         (6)

The log difference is bounded (log(T/R)). Similarly v_T=P_(T−B)*v_B; commuting this kernel onto the bounded difference ℓ_R−ℓ_T transforms it into ℓ_B−ℓ_(2T−B), so apply (6) with R'=B,T'=2T−B:

    E[v_T (ℓ_R−ℓ_T)] = ∫_B^T E D_y² dy.                         (7)

Next take the two analytic field differences A(z)=F(z+iR)−F(z+iT) and B̃(z)=H_h(F^m(z+iR))−H_h(F^m(z+iT)), where z lies just above the real axis (in fact Im z>−R). Their product expectation is holomorphic: A is locally uniformly L¹ by the derivative bound |∂_y F|≤v_y/y and E v_y=π; B̃ is deterministically locally bounded by the log height ratio via (3) in complex form. For a compact z-domain in strictly positive heights above the poles, choose a fixed a>0 below its minimum shifted height. The Poisson kernels at all translated probe points in the compact and throughout the vertical integration between its heights R and T are bounded pointwise by C_K times the Poisson kernel at i a: this follows from the Cauchy kernel formula and bounded horizontal offsets and height ratios. Thus sup_K |A(z)|≤C_K v_a(0), an integrable random variable; B̃ has a deterministic compact bound. Dominated continuity and Morera/Fubini on contours give holomorphy. By horizontal translation stationarity the expectation is independent of Re z and therefore constant, and the bounds E|A(is)|≤π log((T+s)/(R+s)) and |B̃(is)|≤log((T+s)/(R+s)) force it to zero as s→∞. Thus E[A(0)B̃(0)]=0 and

    Re E[(overline{F_R−F_T})(H_h(F^m_R)−H_h(F^m_T))]
       = 2 E[(v_R−v_T)(ℓ_R−ℓ_T)]
       = 2∫_R^B E D_y² dy − 2∫_B^T E D_y² dy
       ≤ 2∫_R^∞ E D_y² dy.                                    (8)

This is the inverse-|D| dissipation identity implemented by finite vertical differences and bounded increments, without inverse-frequency or initial L² assumptions. Write the positive pointwise monotonicity gap

    M_h(w,w')=Re[(bar w−bar w')(H_h(w)−H_h(w'))]
             = |w−w'|² ∫_0^1 [−Im(w'+t(w−w'))]/|w'+t(w−w')−h|² dt≥0.

The equality follows by integrating the holomorphic derivative H_h'(w)=−i/(w−h), whose real part is positive on the convex lower half-plane. For w'=w_0 this gives, with a constant c_h>0,

    M_h(w,w_0)≥ c_h Ψ(|w−w_0|),     Ψ(t)=min(t²,t).              (9)

For bounded t integrate over a short initial t-parameter interval where the segment stays a positive distance from the real axis with bounded denominator; for large distance d integrate over an initial segment of parameter length c/d, where the segment is within fixed distance of w_0. In both cases the numerator is bounded below and denominator above there, yielding respectively d² or d.

In (8) replace F_R−F_T by F^m_R−F^m_T and subtract the additive noise covariance. The marked expression is pointwise M_h(F^m_R,F^m_T)≥0. As T→∞, ξ_T→0 in L² by (1) and H_h(F^m_T)→H_h(w_0) in L² by (4), while ξ_R is in L². Thus the noise covariance tends to E Re[bar ξ_R(H_h(F^m_R)−H_h(w_0))], finite. Fatou on the nonnegative marked expression (using convergence in probability and an almost surely converging subsequence at T→∞) yields

    E M_h(F^m_R,w_0) ≤ 2∫_R^∞ E D_y² dy
        + Re E[bar ξ_R (H_h(F^m_R)−H_h(w_0))].                  (10)

The finite RHS implies integrability of the marked monotonicity gap. Subtract the now integrable noise product at height R to obtain the exact upper bound on the actual unmarked drift

    E Re[(bar F_R−bar w_0)(H_h(F^m_R)−H_h(w_0))]
        ≤ 2∫_R^∞ E D_y² dy.                                   (11)

Its integrability follows from the same representation as nonnegative M_h minus an integrable ξ product. No sign about the noise covariance and no second moment of F_R were assumed. In particular conditioning in (11) on X is legitimate.

## 3. Uniform conditional coercivity with only mark moments

Fix X at height R and write w=F_R, v=−Im w>0, d=|w−w_0|, A=|w−h| and ξ=ξ_R. Define D_h(w,X)=Re[(bar w−bar w_0)(E[H_h(w+ξ)|X]−H_h(w_0))]. We prove for fixed h and all sufficiently large R uniformly over X,

    D_h(w,X)≥c_h Ψ(d)−C_h/R².                                   (12)

Let s=v_mark/v, a convex average of the iid positive marks with deterministic normalized coefficients given X. The convex function (−log s)_+² and Jensen give E[(-log s)_+²|X]≤C. For the infinite weighted sums use finite probability approximation or Jensen for the countable barycenter. This estimate holds even in an arbitrarily large physical hole.

**Near w_0.** If d≤δ fixed small (δ≤π/2), v≥π/2. Conditional mean ξ=0 and the second Taylor integral of the analytic H around w is controlled by |ξ|²/v² times

    ∫_0^1 (1−t)/[(1−t)+ts]² dt ≤ C(1+(-log s)_+).

Indeed for s≠1 this integral is (s−1−log s)/(s−1)², bounded for s≥1/2 and O(1−log s) as s↓0. Conditional Cauchy and (1) yield |E[H_h(w+ξ)−H_h(w)|X]|≤C/(Rv)≤C'/R. Thus by (9) the drift is ≥c_h d²−C d/R≥(c_h/2)d²−C'/R² by Young.

**Near the singular point h on the real axis.** Choose ε_h>0 sufficiently small, and suppose A≤ε_h. Then v≤ε_h, |Re w|≤|h|+ε_h, and d in a fixed bounded range bounded away from zero (π−ε_h). Write θ=arg(w+ξ−h) and ℓ=log|w+ξ−h|, θ_0,ℓ_0 their corresponding constants at w_0. The drift is

    (Re w)(E θ−θ_0)+(v−π)(E ℓ−ℓ_0).

The first term ≥−π(|h|+ε_h). By Jensen of log applied to |W|² and (1), E ℓ≤(1/2)log(A²+σ² v/R). For R≥1 this upper bound tends to −∞ uniformly as ε_h↓0. Choose ε_h so small (depending on h, mark variance) that the second term beats the first by at least 1. Since d is in a fixed bounded range this gives ≥c_h Ψ(d). This step avoids any inverse moment of an isolated mark at a near-real singular field.

**Remaining region d≥δ and A≥ε_h.** Let t=v/(R A²)≤1/(R A). The bad event |ξ|>A/2 has conditional probability p≤C t² from (1). On its complement the Taylor remainder after linear term is bounded by C|ξ|²/A², so its contribution is ≤Ct. On the bad event the same analytic difference minus linear term is bounded by π+|log(|w+ξ−h|/A)|+|ξ|/A. Its positive log part ≤|ξ|/A, giving expectation over bad ≤C√t √p≤Ct for all large R (t bounded). Its negative part ≤log(A/v)+(-log s)_+, since |w+ξ−h|≥sv. Here p log(A/v)≤Ct: indeed setting u=v/A∈(0,1], t log(A/v)=u log(1/u)/(RA)≤C/(R ε_h). The remaining negative log term costs ≤C√p≤Ct by the uniform log-s moment. Together (and conditional mean ξ=0) this proves the uniform bias bound

    |E[H_h(w+ξ)−H_h(w)|X]| ≤ C_h v/(R A²).

Multiply by d≤A+|h+iπ| to bound the drift loss by C_h/R, since v≤A and A≥ε_h. By d≥δ we have Ψ(d)≥min(δ²,δ)>0, so for large R absorb this entire loss into half the lower bound (9). The three regions cover all lower half-plane w, proving (12). This step is pointwise over all physical spectra, even with clusters, very small v, or unbounded conjugate field.

## 4. Bootstrap the exact broad entropy drift to quadratic-R decay

From (11),(12) and |D_y|≤1/y we get initially

    e(R):=E Ψ(|F_R−w_0|) ≤ C_h/R.                               (13)

Improve using only the bounded field angle θ_R of the marked field. On the event |F_R−w_0|≤δ, |ξ_R|≤δ with δ sufficiently small, the arg function is Lipschitz and

    |θ_R−θ_0|²≤C_h(|F_R−w_0|²+|ξ_R|²).

The complement has probability ≤C e(R)+C/R: the first bad event is bounded by e(R)/Ψ(δ), and (1) and E v_R=π bound the other by C/R. Since the angle is always bounded, and Ψ is exactly squared distance near the reference,

    E|θ_R−θ_0|²≤ C_h[e(R)+1/R] ≤ C_h/R.

As θ is bounded harmonic, (3) gives D_y=−∂_x P_(y/2)*(θ_(y/2)−θ_0), and ||∂_x P_(y/2)||_1≤C/y. Minkowski over the stationary joint marked law yields E D_y²≤C y^−2 E|θ_(y/2)−θ_0|²≤C_h/y³. Therefore (11),(12) now yield the sharp broad truncated entropy estimate

    e(R) ≤ C_h/R².                                              (14)

No approximate linearization, empirical second moment or rate of convergence to the far field was used. The result is a consequence of stationarity at one phase and the exact transported boundary current in (2),(3).

## 5. Restore the full second moment by broad-tail lifting

Pointwise kernel comparisons prevent invisible rare large values of v_R from escaping the truncated energy. For any factor A≥2 and |s|≤AR/2, the Cauchy kernels give v_(AR)(x)≥(c/A) v_R(x+s) (apply termwise R versus AR kernels; the denominator A²R²+u² ≤C A²[R²+(u+s)²]). Also exact Poisson convolution and its positive kernel lower bound on |s|≤AR/2 give

    v_(AR)(x) ≥ c/(AR) ∫_|s|≤AR/2 v_R(x+s) 1_{v_R(x+s)>K A} ds.

Choose fixed K large enough that existence of any such high value implies v_(AR)(x)≥cK≫π+1 by the first comparison. On that event Ψ(|F_(AR)−w_0|)≥c v_(AR), and otherwise the displayed tail integral is zero. Consequently by horizontal stationarity, (14) implies for all A≥2 and large R

    E[v_R 1_{v_R>K A}] ≤ C_h/(A R)².                            (15)

For the moderate region v_R≤2K, |v_R−π|²≤C_K Ψ(|F_R−w_0|): the imaginary difference is bounded there, so Ψ's possible linear branch still dominates it up to that constant. For v_R>2K restore the full moment by layer cake

    E[v_R²; v_R>2K] =2K E[v_R;v_R>2K]+∫_{2K}^∞ E[v_R;v_R>u]du
                   ≤ C_h/R²

using (15) with A=u/K. Thus

    E (v_R−π)² ≤ C_h/R².                                        (16)

This argument upgrades rare high field tails without assuming uniform integrability of their squares. Every fixed local count now has finite second moment: for an interval of finite length L pick a fixed R≥max(L,R_0); v_R at its center bounds c C_L/R from below pointwise, and (16) gives finite E C_L² (indeed such constants are bounded in the class for fixed L/h). The centered point measure therefore has a well-defined covariance diffraction spectral measure.

## 6. The logarithmic count-variance consequence

For completeness, write Ξ=X−Leb for the centered stationary random measure. Finite second moments of local counts give a positive-definite translation invariant covariance tempered distribution (bound covariance between arbitrary unit cells using Cauchy and the stationary one-cell second moment). By Bochner–Schwartz or the stationary translation spectral theorem it has positive Radon spectral measure σ in cycles Fourier convention. For compact smooth real f, E|∫ f dΞ|²=∫ |f_hat(t)|² σ(dt). Extend to interval indicators by smooth bounded approximation supported in a fixed compact: counts have finite local second moments, deterministic endpoints null by stationary finite intensity, so integrals converge in L². Their Fourier transforms converge uniformly from L¹ approximation and in spectral L² by the identity for differences; hence the identity holds for the indicators. The same extends to the normalized Poisson kernel P_R: truncate/smooth it, with L² random tail ≤constant times the sum over unit cells of the kernel's sup values (Minkowski, finite stationary local second moment), tending to zero. The Fourier transform converges uniformly and the spectral identity persists. In particular (16) gives

    ∫ e^(−4πR|t|) σ(dt) = π^−2 E (v_R−π)² ≤ C_h/R².

Hence σ([−r,r])≤C_h r² for all sufficiently small r>0 (take R=1/r). In particular no atom at zero. High frequencies are harmless: for |t|≥1,

    ∫_1^2 |hat 1_[0,l](t)|² dl = ∫_1^2 sin²(πtl)/(πt)² dl ≥ c/t²,

because the average sine square differs from 1/2 by at most 1/(2π|t|). Since E C_2²<∞ bounds every variance at l≤2, Tonelli gives ∫_{|t|≥1} t^−2 σ(dt)<∞. Intermediate frequencies bounded away from zero also have finite t^−2 weighted σ by local finiteness. Finally for L large,

    Var C_L = ∫ |hat 1_[0,L](t)|² σ(dt)
              ≤ ∫ min(L²,1/(πt)²) σ(dt).

For |t|≤1/L the integral is O(1). On dyadic rings 2^j/L≤|t|≤2^{j+1}/L within the small-frequency regime, mass ≤C_h(2^{j+1}/L)² and weight ≤L²/(π²2^{2j}), giving O(1) per ring and O(log L) total. The remaining frequencies contribute a finite uniform constant by the preceding estimate. This proves (0), completes the automatic logarithmic count rigidity theorem and yields the all-β fixed-level uniqueness with the conservative Palm-Huber theorem. No such deduction is claimed for arbitrary dependent h, arbitrary state-space configurations without canonical PV, intensity-random stationary mixtures or the unmodified BGS native spectrum without proof of its required stationarity.

**Component-density disintegration.** More generally, fix β>0 and fixed finite h. For any stationary finite-intensity invariant law of canonical simple bead configurations, if its component densities Λ are positive almost surely, then it is exactly a mixture of Sine_β processes at those component densities. Indeed Λ is the almost sure spatial count density by stationary ergodic theorem and is unchanged by interlacing. The invariant kernel equation therefore disintegrates on Λ (test the joint law also by bounded functions of Λ), and every conditional law is stationary. For Λ=λ>0, scale x→λx, which makes the component density one and sends the level to h/λ by the exact linear scaling of the spatial PV. Apply automatic (0) and the companion Palm-Huber uniqueness to that conditional law: it becomes unit Sine_β after scaling. Thus prescribed **component** density gives uniqueness, while prescribed mean intensity alone allows actual mixtures. If the state space is extended to include the empty process with identity update, a zero-density component is empty by zero conditional mean intensity and may be included in this mixture; the classical NV state space itself requires points unbounded both ways and excludes vacuum. No claims beyond canonical spatial PV and the specified fixed-level kernel are made.
