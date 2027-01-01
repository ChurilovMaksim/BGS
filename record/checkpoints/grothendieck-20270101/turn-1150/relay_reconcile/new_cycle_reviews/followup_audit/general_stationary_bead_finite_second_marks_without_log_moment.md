# Automatic logarithmic count rigidity and stationary bead uniqueness with only finite-second-moment positive marks

**Stronger general positive-mark theorem.** In the consolidated all-beta bead uniqueness theorem, exact source `general_stationary_beta_bead_uniqueness_consolidated_theorem.md` SHA256 a28293850721c3859579d3a1f3fdefbf41680f8129bd46bb717761126ea4930d, the non-Gamma mark hypothesis of finite fourth moment and squared negative-log moment can be reduced to **strictly positive iid mean-one weights of finite second moment only**. All its other hypotheses and conclusions hold: any independently sampled finite real level law, no level moments, arbitrary spatially stationary point law of prescribed finite positive component density, multiplicities removed by invariance, automatic canonical PV. Every invariant law has O(log(2+L)) count variance; there is at most one at each component density. Existence for Gamma marks and unique Sine_beta remain the classical existence plus previous proof; for arbitrary marks no new existence claim. No claim unrestricted vertical invariant laws are spatially stationary, or actual native BGS stationarity.

This is a new extension, not a change to the original exact sources. Its key is the sign of the log-modulus loss in the unmarked drift, coupled to a weighted Palm Markov estimate using independent Bernoulli thinning. It removes both the fourth mark moment and every negative-log mark moment. The Palm transport in the consolidated source already operates under only positive finite-second marks in the weak variance class, so the sole missing extension is the global integrated coercivity in the automatic count-rigidity step.

## 1. Weighted logarithmic control without any negative-log mark moment

Rescale to component density one after canonical-PV and duplicate-excess arguments in the consolidated theorem and automatic PV source 42362744071a723304f9cafc99fe146ca2e6641bbded067492c3813d17297118. Thus X is simple, stationary intensity one, with almost-sure two-sided density one but initially no second count moment. Let `K_R(u)=R/(R²+u²)` for R>0, `v_R(x)=Σ_i K_R(x−x_i)`, `v^m_R(x)=Σ_i E_i K_R(x−x_i)` and `s_R=v^m_R/v_R`. These positive fields are finite almost surely by Campbell and finite mean one of marks. E v_R=π exactly. Their canonical complex fields exist from the finite-intensity stationary Hilbert transform and iid finite-mean marks. Finite-second marks also give conditional centered complex noise variance at each root exactly `E(|ξ_R|²|X)=σ² v_R/R`, no fourth moment asserted.

Since each mark is strictly positive, choose δ>0 with p=P(E_i≥δ)>0, and let B_i=1_{E_i≥δ}. We have δp≤E E_i=1. The iid Bernoulli indicators are independent of X, and the retained point process is a stationary thinning. Assign every old point x_i to the first retained point y(i)=x_j with j≥i and B_j=1 (including itself if retained), and let M_{y} count the old points assigned to retained y. Both signs have infinitely many retained labels almost surely, and each group is finite. Under the old unmarked Palm law with independent fresh marks, index zero's displacement L_0=y(0)−x_0≥0 satisfies E^0 L_0<∞. Indeed Palm shifts preserve the gap law; exact Palm inversion over consecutive cells gives E^0(x_1−x_0)=1, valid with only finite intensity and positive two-sided density (Campbell/Tonelli). If K is the number of failed Bernoulli trials before first success starting at label zero, independent of X, then L_0=Σ_{j=0}^{K−1}(x_{j+1}−x_j), hence E^0 L_0=E K=(1−p)/p. The corresponding group multiplicity M_{y(0)} is bounded by the sum of one forward geometric waiting time (including success) and one backward geometric waiting time to the last strictly preceding retained index; both tails are geometric. Thus E^0 log² M_{y(0)} is finite, including p=1 (then L=0,M=1). No count variance or gap square moment used.

Now `v_thin(x)=Σ_{j:B_j=1}K_R(x−x_j)=Σ_i K_R(x−y(i))/M_{y(i)}` exactly by positive regrouping. Put `a_i=K_R(x−x_i)/v_R(x)` so Σa_i=1. Since E_i≥δ on retained points,

    s_R(x) ≥ δ v_thin(x)/v_R(x)
           = Σ_i a_i b_i,
    b_i = δ K_R(x−y(i))/(M_{y(i)} K_R(x−x_i))>0.

The function f(t)=(-log t)_+² is convex and nonincreasing on (0,∞) (its derivative increases to zero at 1). Jensen for the countable probability weights a_i therefore gives

    v_R L_s² ≤ Σ_i K_R(x−x_i) (-log b_i)_+²,
    L_s=(-log s_R)_+.

Direct positive kernel comparison, for L=y(i)−x_i and u=x−x_i,

    K_R(u)/K_R(u−L) = [R²+(u−L)²]/[R²+u²]
      ≤ 2(1+(L/R)²).

Hence `(-log b_i)_+ ≤ |log δ|+log M_{y(i)}+log 2+log(1+(L_i/R)^2)`. For R≥1, the square of the last term is bounded by C(1+L_i), since log²(1+t²)≤Ct for t≥0. The assignment is translation covariant. Campbell at the horizontal origin, with its iid marked Palm law, integrates the Cauchy kernel to π and leaves the Palm expectation of the label-zero bound (not a spatial-root gap moment). Thus

    sup_{R≥1} E[v_R L_s²] ≤ C(δ,p) <∞.                           (A)

Even an extremely heavy negative-log tail of an individual E_i creates no problem: this estimate is on the weighted field ratio, using the next retained point, not isolated mark logs.

A complementary rare downward bound uses maximum normalized mass. Since K_R≤1/R, `a_i≤1/(R v_R)` conditionally on X. Define `w_i=R v_R a_i ∈[0,1]`, Σw_i=R v_R. For t>0, using independence and `1−e^{−tw}≥w(1−e^{−t})` on [0,1],

    E exp(−t Σ_i w_i B_i | X)
       = ∏_i (1−p+p e^{−t w_i})
       ≤ exp[−p (1−e^{−t}) R v_R].

This follows for infinite sums by truncated products and dominated convergence since total mass finite. Markov at t=1 gives

    P(Σ a_i B_i<p/2 | X) ≤ exp[−p(1−e^{−1}−1/2) R v_R].

As `s_R≥δ Σ a_i B_i`, put b=δp/2∈(0,1/2] and c=p(1−e^{-1}−1/2)>0. Then

    P(s_R<b | X) ≤ e^{-cR v_R}.                                (B)

Combine (A),(B) by unconditional Cauchy–Schwarz with the same v_R weighting:

    E[v_R 1_{v_R>π} L_s 1_{s_R<b}]
       ≤ (E[v_R L_s²])^{1/2}(E[v_R 1_{v_R>π}1_{s_R<b}])^{1/2}
       ≤ C e^{-cπ R/2} (E v_R)^{1/2}.

In particular define the X-measurable residual `r_R(X)=v_R 1_{v_R>π} E[L_s 1_{s_R<b}|X]`. It is nonnegative, finite almost surely, and

    E r_R(X) ≤ C e^{-c'R}.                                     (C)

Thus no conditional uniform log moment, no square of v_R, and no hidden mark inverse moment enters (A)–(C).

## 2. Sign-sensitive conditional drift with only second moments

Let w=F_R=u−iv, v=v_R>0, reference w_0=−iπ, d=|w−w_0|, A=|w−h| and centered ξ=F^m_R−F_R. Define H_h(w)=−i log(w−h) on the lower half-plane, with branch arg∈(−π,0). Write ℓ=log|w−h|, θ=arg(w−h). The exact monotonicity and conditional drift are

    M_h=Re[(bar w−bar w_0)(H_h(w)−H_h(w_0))]
       =d²∫_0^1 v_t/|w_t−h|² dt,
    Q_h=Re[(bar w−bar w_0)(E[H_h(w+ξ)|X,h]−H_h(w_0))].

Here w_t=w_0+t(w−w_0), v_t=−Im w_t. The finite-level or arbitrary independent mixed-level law uses the same h at all probes and marks independent of (X,h). The final-segment estimate of the exact prior uniform-h source 37d25dd180520df3d64a6a5f3f6b964d496cebfdecd5544c975a499b7d142009 holds for every h,w:

    M_h≥c_0 (d v/A²) min(d,A), M_h≥0.                           (D)

The initial-segment estimate on compact levels |h|≤H gives `M_h≥c_H Ψ(d)`, `Ψ(d)=min(d²,d)` as previously proved. Neither uses marks.

Fix small ε>0 and A≥ε; let `t=v/(R A²)≤1/(Rε)`. Because Eξ=0 and E|ξ|²=σ² v/R, Markov (SECOND moment) gives bad probability `P(|ξ|>A/2|X,h)≤C t`. On good |ξ|≤A/2, analytic Taylor remainder of log after linear term ξ/(w−h) is at most C|ξ|²/A²; its entire drift contribution in absolute value is ≤C d t. On bad, linear term expectation ≤C E[|ξ|/A;bad]≤C√t√P(bad)≤Ct; angular difference is bounded by π, and positive log ratio `log_+(|w+ξ−h|/A)≤|ξ|/A`. These also cost at most Ct in their respective scalar expectations. The linear part cancels exactly globally by Eξ=0, not by assuming it cancels separately on the good event.

The new sign distinction: H_h=θ−iℓ, so

    Q_h−M_h = u E(θ'−θ|X,h)+(v−π) E(ℓ'−ℓ|X,h),

where θ',ℓ' correspond to w+ξ. The negative part of ℓ'−ℓ is harmful **only when v>π**; for v≤π it helps the lower bound. On bad, in the harmful case v>π use `|w+ξ−h|≥s_R v`, hence

    log_-(|w+ξ−h|/A) ≤ log(A/v)+L_s.

On s_R≥b the last term is bounded by |log b|. On s_R<b keep it as a positive residual and remove conditioning on h since s_R depends only on X and same independent marks. Because `|u|≤d` and `0<v−π≤min(d,v)` in harmful case, we obtain the precise lower bound

    Q_h ≥ M_h − C_ε d t
                − C 1_{v>π} d t log(A/v) − r_R(X).              (E)

All constants independent of h. The coefficient of the residual is v, not d; this is mandatory for (C). The conditioning is meaningful for almost every X: (A) gives conditional L_s moment finite since v>0; positive log controlled by finite mark second moment. For any finite h the field logarithm is integrable; uniform centered log moments under the joint spatial law follow also from the previous bounded harmonic proof, independently of negative-log mark assumptions.

Absorb the first loss of (E) exactly as before via (D): if d≥δ_0 and A≥ε, its ratio to M_h is ≤C/[R min(δ_0,ε)], so it is ≤M_h/4 for sufficiently large universal R. If d≤δ_0≤π/2, A≥v≥π/2≥d, use M_h≥c d²v/A² and Young to obtain ≤M_h/4+C v/(R² A²)≤M_h/4+C/R². These bounds are uniform every h. The extra logarithmic loss from using only second (rather than fourth) moment occurs only at v>π; handle it as follows.

- If d≤A, (D) gives `M_h≥c d² v/A²`. Young yields

      C d (v/(R A²)) log(A/v)
        ≤ M_h/4+C (v/A²) log²(A/v)/R²
        ≤ M_h/4+C'/R²,

  as v>π and x=v/A∈(0,1] give `(v/A²) log²(A/v)=(x²/v)log²(1/x)≤C`.
- If d>A, (D) gives `M_h≥c d v/A`. The ratio of the logarithmic loss to M_h is at most `C log(A/v)/(RA) ≤ C/(R v)≤C/(πR)`, since log y / y is bounded on y≥1. Absorb into M_h/4 for large R.

Consequently for A≥ε and all h, `Q_h≥M_h/2−C/R²−r_R(X)`.

For A≤ε choose ε<π/2 sufficiently small uniformly in h and mark variance. Then v≤ε<π, so no harmful negative log term at all. The earlier uniform near-singular proof applies unchanged using only Eξ²: Eℓ'≤(1/2)log(A²+σ² v/R)≤(1/2)log(ε²+σ² ε/R). The angle term is uniformly bounded below even |h| large: if h≥ε, u≥0, θ'−θ_0≥−arctan(π/h), so u(Eθ'−θ_0)≥−(h+ε)arctan(π/h)≥−2π, symmetric for large negative h, compact h trivially. As v−π≤−π/2 and ℓ_0≥logπ, choose ε so Q_h≥1. Thus on any compact h-range |h|≤H, the initial segment estimate on M or bounded d in the singular region gives

    Q_h ≥ 1_{|h|≤H} c_H Ψ(d) − C/R² − r_R(X).                (F)

Outside that compact range only the same uniform lower error remains. Independent level distribution ν has positive mass on some finite compact range. Average (F) jointly and use (C):

    E Q_H ≥ c_ν E Ψ(|F_R−w_0|) − C/R² − C e^{-c'R}.          (G)

This is the same sharp integrated coercivity required by the original theorem, with negligible exponential residual. We never needed a conditional fourth moment, nor a uniform conditional mark log² moment.

## 3. Complete automatic rigidity, uniqueness, and boundaries

The exact current identity F_Y−F_X=∂ log(F^m−H), bounded increment D_R=−∂_x arg=∂_R log, |D_R|≤1/R; stationary truncated squared difference; Poisson midpoint transfer; analytic product cancellation with Morera compact domination; positive marked monotonicity Fatou and subtraction of L² noise covariance, all proved in exact source 76248f1305cb8e0f94baf40e84bf63f6b255e74f187d06bc164ef334e35b6b92 and uniform h extension 37d25dd1. These steps only need finite conditional noise variance, not its fourth moment. Centered log moments under arbitrary h come from bounded harmonic right-half-plane ratio tests and vertical limit, not a conditional mark-log hypothesis. Thus they apply unchanged, giving

    E Q_H ≤ 2∫_R^∞ E D_y² dy.

Combining (G) and D_y≤1/y gives first e(R)=E Ψ(|F_R−w_0|)=O(1/R). The bounded argument and finite conditional mark variance alone give E|θ_R−arg(w_0−H)|²≤C[e(R)+1/R]. Differentiating Poisson smoothing from half height gives E D_y²≤C y^{-2}[e(y/2)+1/y]=O(y^{-3}); reinsert (G) to get e(R)=O(R^{-2}) (exponential term innocuous). The positive broad-tail lifting and diffraction variance arguments depend only on this estimate, stationarity and the positive Poisson density, so restore E(v_R−π)²=O(R^{-2}) and Var X([0,L))=O(log(2+L)) with all local second moments finite. These are exactly the original proved final steps. The conservative Palm-Huber uniqueness theorem with the consolidated §4 growing near-mark list needs only finite second mark moment and strict positivity, and arbitrary independent finite levels. Therefore it applies without further changes and identifies at most one horizontally stationary invariant law for every such general mark distribution with given positive component density. Scaling/disintegration and Gamma reference existence as in consolidated theorem.

The result does not assume any lower support bound on marks, their negative moments, finite (-log E)_+ moment, or fourth moment. The Bernoulli retained threshold is fixed by the law and is not a truncation of the actual update: it was used only as a positive lower comparison in (A)–(C). The actual drift and dynamics use all original fresh marks. It is not an existence proof for arbitrary positive marks and not an unrestricted invariant-law result without horizontal stationarity. Literal fixed native BGS rank-one limit has Gamma marks (already covered), and its actual stationarity/weak Sine premises and actual signed Abel bound remain open. No new native universality conclusion is asserted.
