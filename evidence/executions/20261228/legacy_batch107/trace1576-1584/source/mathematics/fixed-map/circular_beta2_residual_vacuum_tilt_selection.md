# Selection by the finite circular Gibbs residual: random electric tilt, vacuum, and Jensen rigidity

**Registry:** BGS-TRACE-1584.


**Status.** Scoped general theorem for deterministic sequences of circular spectra, hence a conditional theorem for the literal fixed BGS map. The actual unresampled circular resampling residual, vanishing long-void fraction, and uniform microscopic second-moment bound are **not proved** here. New relative to TRACE-1576/1577: the bounded **circular** residual alone is sufficient for the scaled-sine-mixture classification. It is not necessary to assume density one or to assume the far force tends to zero before passing to the limit. The possible mixtures are further constrained, and the density selection requires only exclusion of a vacuum component, or alternatively a bounded unit-window second moment. This is different from the general classification of stationary *line* DLR laws: circular precursors retain information from a remote electric field. No priority claim, complete Lean formalization, or external referee claim. Base for statements compared: local `b2a327b7`, maintained native weak-criterion note TRACE-1576/1577. No numerical experiment certifies the proof below.

## 1. Statements

Let X_N be N deterministic labels on the circle of unfolded circumference N, extended periodically and viewed from a common uniform origin, with stationary law P_N and exact intensity one. For each integer A≥1 assume the **physical circle** canonical β=2 count-preserving replacement kernel K^circ_{N,A} on [-A,A] has negligible bounded Laplace residual:

    P_N(F_φ − K^circ_{N,A}F_φ) → 0,       F_φ(ξ)=exp(−〈φ,ξ〉),       (C)

for all nonnegative continuous compactly supported φ. The fixed A may be chosen first, N→∞ afterwards. This assumption does not say that the actual deterministic conditional distributions converge in total variation. It is a subfamily of the previously proposed (C) for all rational intervals.

**Theorem.** Under (C) every weak subsequential limit P is a mixture of scaled sine processes Sine_{2,m}, admitting the vacuum at m=0. The mixing variable m≥0 is the almost-sure spatial density under P. Besides E m≤1, each such limiting mixture satisfies

    E[1/m ; m>0] ≤ 1.                                               (1)

If P assigns no mass to the vacuum then P=Sine_{2,1}. If P has intensity exactly one and E_P[m²]<∞ then again P=Sine_{2,1}, even if a vacuum component was not a priori excluded. Consequently either of the following additional **separate** hypotheses gives full weak native universality and condition (D), though not necessarily prelimit pair uniform integrability or convergence of V_N:

    lim_{L→∞} limsup_N P_N{ξ([-L,L])=0}=0,                         (V)
    or                        sup_N E_{P_N}[ξ([0,1])²]<∞.          (M2)

Thus, in the presence of (C), the weak Sine-2 conclusion is equivalent to the purely one-sided long-void test (V); no upper-crowding or variance information is required under this alternative. The other alternative (M2) is only a single fixed-window square bound, not a smoothed logarithmic energy cap or uniform integrability of the squares. The usual finite-mean line-DLR mixture 1/2 vacuum + 1/2 Sine_{2,2} is therefore **not** a possible limit of (C) with its full unit intensity. This conclusion concerns circular residual approximability, not the validity of that mixture as a line-DLR law.

The mechanics of the proof are: do not discard the remote force; conservation of a true one-sided spatial density rules out that force in material of positive density; the complex Herglotz mean then controls what can be hidden in vacuum. All order-of-limits statements below go through subsequences and use no rate in (C).

## 2. Compactness, balance, and the slowly resolved analytic field

Tightness of P_N on locally finite counting measures follows from exact unit expected compact counts. Every weak limit P is stationary, of intensity ≤1 by truncation, so deterministic endpoints have zero mass almost surely. Under P let m=E[ξ([0,1)) | invariant sigma-field for translation by 1]. The forward and backward Birkhoff theorem and monotonic interpolation give both one-sided spatial densities m almost surely, and E m is the intensity. On the invariant event m=0 the conditional expected count in the unit bin is zero; stationarity and its integer translates imply that the configuration is empty there. Conversely the vacuum has m=0.

We use the standard almost-sure symmetric principal value balance for a stationary finite-intensity point process:

    pv sum_{0<|u|<T, T→∞} 1/u exists,    sum_{|u|>1} u^{-2}<∞.    (2)

Here and below cut symmetrically in the physical coordinate and sum with multiplicities. For clarity: f=ξ([-1/2,1/2)) is integrable. Cotlar's two-sided ergodic Hilbert theorem for the invertible unit translation gives almost-sure convergence of sum_{j=1}^k (f(T^jξ)−f(T^{-j}ξ))/j. On bin j the substitution of 1/u for 1/j costs at most C ξ(bin j)/j², summable a.s. by first moments. The last partial bins cost o(1) a.s. by Borel–Cantelli and sum_{j≥1}P(f>ε j)<∞. The inverse-square estimate is immediate from the first moment. Precise external source statement: M. Cotlar, *A unified theory of Hilbert transforms and ergodic theorems*, Rev. Mat. Cuyana 1 (1955), 105–167; exact two-sided L¹ formulation also given in D. Çömez, *The Ergodic Hilbert Transform for Admissible Processes*, Canad. Math. Bull. 49 (2006), p.203 Introduction, [publisher](https://doi.org/10.4153/CMB-2006-021-2). The absolute summability of 1/u is not assumed.

For phases λ_j of X_N and uniform origin s define the analytic positive-real function

    H_N(z)=N^{-1}sum_j (λ_j+z)/(λ_j−z),     H_N(0)=1.

With R≥1, r=exp(−2πR/N), let Z_{N,R}=H_N(r exp(2π i s/N)). In representatives u=x_j−s∈[-N/2,N/2) put t=2πu/N and

    p_{N,R}(u)=(1/N)(1−r²)/(1−2r cos t+r²),
    q_{N,R}(u)=(π/N) 2r sin t/(1−2r cos t+r²),
    w_N(u)=(π/N)cot(πu/N).

Then Re Z_{N,R}=sum p_{N,R}(u), h_{N,R}:=sum q_{N,R}(u)=−π Im Z_{N,R}. At the antipode the odd kernels are zero. **No positive moment assumption** is needed for tightness of h: for 0<p<1, the analytic principal power H_N^p has real part at least cos(πp/2)|H_N|^p, so the circle mean identity gives

    E_s |Z_{N,R}|^p ≤ 1/cos(πp/2)                                  (3)

for all N and all 0<r<1. In particular relevant positive logarithms are uniformly integrable. The density component still has exact mean one at each size but may lose first moments in a limit.

Fix any subsequence with P_N⇒P. There is a further subsequence and a **single** sequence R_N→∞ arbitrarily slowly with R_N/N→0 on which, jointly,

    X_N ⇒ X~P,     Re Z_{N,R_N} ⇒ m(X),     h_{N,R_N} ⇒ h,         (4)

and, for every fixed integer A≥1, with convergence in C([-A,A]) jointly with (4),

    W_{N,A}(y)+y h_{N,R_N} ⇒ W_A^X(y),                             (5)
    W_{N,A}(y)=sum_{|u|>A} log |sin(π(y−u)/N)/sin(πu/N)|,
    W_A^X(y)=pv sum_{|u|>A} log|1−y/u|.

W_{N,A} uses only the N labels in one period. All assertions concern the same joint law Π of (X,h); **no conditional independence, measurability of h from X, or a marked resampling identity is asserted or needed**.

Here are the diagonal details. For each fixed R the scalar p_{N,R} tends locally uniformly to p_R(u)=R/[π(R²+u²)], and q_{N,R} to q_R(u)=u/(R²+u²). For N sufficiently large at this fixed R, p_{N,R}(u)≤C R/(R²+|u|²) on the representative half-circle. On |u|>K>2A+1,

    |w_N(u)−q_{N,R}(u)|≤C R²/|u|³,
    |log|sin(π(y−u)/N)/sin(πu/N)|+y w_N(u)|≤C_A/u².

For the first identity the difference is exactly w_N(u)(1−r)²/(1−2r cos t+r²); the second follows by Taylor with |sin(π(u−v)/N)|≥c|u|/N for |v|≤A, including near the antipode. At fixed R, the joint variables (X_N, sum p_{N,R}, W_{N,A}+y sum q_{N,R}) therefore have expected far cutoff errors O(R/K) and O_A(1/K+R²/K²), uniformly in N large. Compact cutoff functions of the local points converge since the limit has no deterministic endpoint atoms; for a realization near the exterior endpoints there are only finitely many close exterior labels, at strictly positive distance from [-A,A], which makes the finite log functions continuous there. Thus for each fixed R the joint limits are X, sum_u p_R(u), and the absolutely tail-convergent sum

    sum_u [1_{|u|>A} log|1−y/u| + y q_R(u)].

Under P, sum_u p_R(u)→m almost surely: integrate the symmetric count ξ([-t,t]) against −p_R'(t), use ξ([-t,t])/(2t)→m, and int_0^∞ 2t(−p_R'(t))dt=1. The preceding log sum tends in C([-A,A]) to W_A^X as R→∞. In fact (2) makes the log principal value uniform by the O_A(u^{-2}) remainder, and pv sum_u q_R(u)→0: write q_R(u)=u^{-1}[1−R²/(R²+u²)] for u≠0 and use summation by parts on the convergent symmetric principal value of 1/u. The positive cutoff R²/(R²+t²) has total variation one, tends to 1 at each fixed t, and its derivative mass escapes to infinity, giving convergence of the cut sum to the same principal value. A point at 0 makes zero q contribution (and is absent P-a.s.). Now diagonalize the *fixed R* convergence, taking R=1,2,... through arbitrarily long increasing dimension blocks and handling successively all integer A's. This yields joint convergence to (X,m,(W_A^X)_A) of the real density and compensated log functions, with R_N/N→0. By (3) the remaining real marks h_{N,R_N} are tight; extract the additional joint subsequence. This proves (4),(5) without supposing D or a vanishing far field.

## 3. What (C) really supplies: unmarked resampling with a random constant tilt

Let K_{A,h} use the line kernel in [-A,A] with its realized count n and exterior labels, but multiply the usual squared-distance/line exterior density by exp(−2h sum_i y_i). For each finite h the kernel is well-defined: (2) gives the finite uniform log potential W_A^X, its exponential is positive and bounded on the compact fibre away from the finite endpoint null exceptional set, and the inside Vandermonde is nonzero a.e. By (5), the actual finite-circle exterior density divided by constants independent of the trial coordinates tends to exp{2 sum_i[W_A^X(y_i)−h y_i]}. The internal chord Vandermonde after division by its constant (2π/N) factor per pair converges uniformly to the line Vandermonde. The inside count is finite and stable along local convergence with no endpoint point. The bounded Laplace test of the outside is continuous at the same local configurations, and far periodic copies cannot intersect its support for N large. Concretely a joint Skorokhod representation of (4),(5) allows bounded convergence of normalized finite-dimensional fibre integrals and then of the bounded resampling observables. Thus (C) implies for each integer A

    P(F)= E_Π [(K_{A,h}F)(X)]                                       (6)

first on local Laplace tests. Since their integrals determine laws, (6) holds for every bounded measurable F of X. The right side is averaged over Π: this does **not** give conditional DLR at fixed h, nor does it test any unobserved h-dependent F. The right side mixes absolutely continuous finite-count interior densities, so under P there are almost surely no multiple points in [-A,A]; use all A to obtain simplicity.

**Claim.** m(X) h=0 almost surely in Π.

For centered [-A,A] map the actual inside configuration scaled by x/A to its empirical *probability* ν_A. If the count is zero define ν_A=dt/2=:ν_*. Under P, ν_A→ν_* a.s.: for m>0 use both one-sided count laws and monotonicity on a finite grid; for m=0 the configuration is vacuum. Therefore P F_A→0 for the bounded Borel test F_A=d_BL(ν_A,ν_*), bounded-Lipschitz distance on probabilities on [-1,1]. It is permissible to use this A-dependent test, since (6) is an exact equality in the already-taken infinite-size limit for each separate A.

Fix a Π-typical simple realization with m>0 and finite h. Write n=#[-A,A]∼2mA. The scaled reference interior law is the n-particle squared Vandermonde on [-1,1] with external weight

    w_A^h(t)=exp(2 W_A^X(A t)−2h A t).

Use A. B. J. Kuijlaars and E. Miña-Díaz, *Universality for conditional measures of the sine point process*, J. Approx. Theory 243 (2019), [arXiv:1703.02349v2](https://arxiv.org/pdf/1703.02349), DOI [10.1016/j.jat.2019.03.002](https://doi.org/10.1016/j.jat.2019.03.002), Proposition 1.5, (1.22)–(1.24). Here this is precisely a *fixed* exterior-sequence use: the ordered doubly infinite scaled sequence mX has both p_j/j→1 and principal-value balance by (2), and the source half-width is mA. The product at scaled t is exp(2 W_A^X(A t)). Its comparison slope is (2A/n) pv sum_{|u|>A}1/u→0. With V(t)=(1+t)log(1+t)+(1−t)log(1−t), γ=−h/m, their inequalities yield

    limsup_A sup_{[-1,1]} (n^{-1}log w_A^h(t)+V(t)−γt) ≤0,
    n^{-1}log w_A^h(t)→−V(t)+γt uniformly on each compact inside (−1,1).

Indeed the pure upper/lower bounds use V(t/α) and V(αt) on their respective global/inner intervals; let α↓1 using continuity of V, and 2h A/n→h/m. No uniformity over realizations is used.

If γ≠0 the uniform ν_* cannot maximize

    J_γ(ν)= int int log|x−y|dν(x)dν(y) − int Vdν + γ int t dν.

Explicitly 2 int log|x−y|dν_*(y)=V(x)−2. Vary ν_* by densities (1+b t)dt/2, |b|<1. The change in J_0 is O(b²) (the first variation vanishes and the signed quadratic integral is finite), and the linear tilt gains γ b/3. Choose b of the same sign as γ and small: there is a strictly better probability. Scaling its support slightly to [-a,a] with a<1 preserves a positive strict advantage by continuity of V and the log-energy scaling, and yields a bounded probability density supported away from endpoints.

For precision, this implies the K_{A,h}-probability of a fixed weak neighborhood of ν_* tends to zero, for this realization. For the lower bound on log partition/n² integrate against iid trial points of the improved compactly supported probability of bounded density ≤M. Lebesgue product integration dominates M^{-n} times that reference product expectation. Jensen and the compact log-weight limit give liminf at least the improved J_γ. For an upper bound on the integral restricted to a closed neighborhood B of ν_* replace log|x−y| by max(log|x−y|,−K). The log-integrand/n² is bounded by the truncated energy at the empirical probability, plus K/n and the uniform global upper errors. The volume is ≤2^n. Let K→∞; compactness and monotonicity show the resulting limsup bound is sup_B J_γ. By upper semicontinuity of J_γ the closed neighborhood can be chosen small enough that this is strictly less than the improved value. In particular liminf_A (K_{A,h} F_A)(X)>0 for each realization with m>0,h≠0. Equation (6), P F_A→0, nonnegativity and Fatou exclude every such realization in Π. This proves m h=0 without disintegrating the resampling identity at fixed h.

On m>0 we now have h=0; on m=0 the count is zero so every tilt gives the same vacuum kernel. Thus (6) is just P=P K_{A,0} for each integer A. On m>0 the scaled fixed sequence mX satisfies KMD Assumption 1.2 as above: their Theorem 1.3, after undoing the scale m, sends the resampled kernel in any fixed central compact to sin(πm(x−y))/(π(x−y)). Positive Gram determinants and the locally uniform diagonal bound for that fixed realization give convergence of local Laplace expectations by the Fredholm expansion, as in TRACE-1576. On the vacuum the expectation is identically one. Bounded convergence in (6) shows P=E[Sine_{2,m}]. This proof classifies the limits of (C) without first knowing any version of (D).

## 4. Exact shielding law and a no-vacuum selection

Write Y=−h/π so that Z_{N,R_N} converges to Z=m+iY. We know mY=0; thus Z lies on the nonnegative real ray or on the imaginary axis. For every continuous compactly supported real f on the imaginary axis apply its bounded harmonic extension F(x+iv)=int_C P_x(t−v) f(t)dt to the right half-plane, where C=R and P_x(t)=x/[π(x²+t²)] for x>0; at x=0 set F(iv)=f(v). The extension is bounded and continuous up to the axis. Applied to H_N on the disk, it is harmonic by holomorphic composition and has circle mean F(1), for each r<1. Taking the joint weak limit in (4), and separating the real and imaginary parts of the support, yields the exact positive-measure identity

    Pr_Π{m=0, Y∈dy} = [P_1(y) − E_Π(1_{m>0} P_m(y))]dy.            (7)

This describes the *hidden mark* on the vacuum, not necessarily measurable from the observed configuration there. For y≠0 the right density is continuous by dominated convergence (P_m(y)≤1/(2π|y|)), hence nonnegative pointwise. Let y↓0; monotone convergence gives E[1/m;m>0]≤1. We already have E m≤1. In particular if Pr(m=0)=0, Cauchy–Schwarz gives 1≤(E m) (E 1/m)≤1, forcing m constant equal to 1. More generally if v=Pr(m=0), then E[(m−1)²/m;m>0]≤2v and E|m−1|≤v+sqrt(2v) by Cauchy. These bounds concern the limiting mixture.

Condition (V) excludes vacuum in every subsequential limit: for each fixed L the empty-window event has null boundary under stationary P, so its probabilities pass to limits, then decrease to the vacuum probability as L→∞. The previous paragraph proves weak Sine-2. Conversely a weak Sine limit satisfies (V) since its asymptotic density is one. Weak convergence to unit Sine and exact first moments also imply (D) without any prelimit UI assumption on squares: for each fixed L, E_{P_N}|C_L/L−1|=2E_{P_N}(1−C_L/L)_+; the latter bounded test passes to the sine limit, whose large-L value vanishes.

## 5. Real-line Jensen rigidity and the finite-second-moment alternative

We record a useful elementary rigidity principle. If a real random variable W has E|W|<∞ and a∈R satisfies

    E log|W−(x+iy)| ≥ log|a−(x+iy)|     for all real x and y>0,    (8)

then W=a almost surely. Indeed D_y(x), the nonnegative difference of these potentials, is continuous. For b>0 the Poisson formula on the upper half-plane gives P_b*D_y(x)=D_{y+b}(x). Explicitly P_b*log|·+iy−t|(x)=log|x+i(y+b)−t|: differentiate in y, use the convolution of the two Cauchy/Poisson densities P_b*P_y=P_{b+y}, and fix the constant by subtracting log y and letting y→∞ (dominated convergence using logarithmic tails). Fubini against the law of W is justified by E log(2+|W|)<∞ and the integrable logarithmic tails of the Poisson kernel. But

    b D_{y+b}(x) = (b/2) E log[1+(x−W)²/(y+b)²]
                   −(b/2)log[1+(x−a)²/(y+b)²] →0.

Use log(1+t²)≤2|t| and dominated convergence with the finite first moment; no second moment of W is assumed. Since b P_b(t)→1/π, nonnegativity and Fatou give int D_y(x)dx=0. Thus the potentials are equal throughout the upper half-plane. Differentiating in y shows P_y*law(W)=P_y*δ_a for all y; letting y↓0 as an approximation of the identity gives the claim.

Subharmonicity of log|H_N²−z| gives its circle mean at radius r at least log|1−z|, for every fixed z in the upper half-plane. At z for which the analytic function has boundary zeros the same mean inequality holds by the subharmonic inequality (isolated zeros give integrable logs); 1−z≠0 here. By (3), the positive parts log⁺|Z_{N,R_N}²−z| are uniformly integrable (for example bound tails using the uniform p moment of |Z|). Replace log by its maximum with −K, pass to the weak limit, then let K→∞. Since Z² is real, |Z²−z|≥Im z, so this gives (8) for W=Z² with a=1. Consequently, if

    E_Π[m²+Y²]<∞,                                                   (9)

then Z²=1 by the rigidity principle, and Z=1 follows from Re Z≥0. No convergence or uniform integrability of the prelimit *squares* is used in this Jensen step: only finite second moment of the limiting complex mark and the uniform positive logarithmic tail from (3).

In fact if E m=1 and E m²<∞ then (9) holds automatically. Multiply (7) by y² 1_{|y|≤T}, integrate, and use int_{−T}^T y² P_m(y)dy=(2/π)[mT−m² arctan(T/m)]. As Y=0 whenever m>0, this gives

    E[Y²; |Y|≤T]=(2/π)[T(1−E m)+E(m² arctan(T/m);m>0)−arctan T].

For E m=1 the limit is E Y²=E m²−1 by monotone convergence, possibly infinite if E m²=∞. Thus (9) holds in the claimed case and the finite-variance full-intensity mixture is trivial.

Finally (M2) gives unit intensity of every weak limit by uniform integrability of bounded-interval counts (cover intervals by unit bins and apply Cauchy–Schwarz). Also E_P ξ([0,1))²≤liminf_N E_{P_N} ξ([0,1))² by truncation and the null endpoints; the conditional-expectation definition of m then gives E_P m²≤E_P ξ([0,1))². This gives the second sufficient alternative by (9). A bound at any one positive microscopic Poisson-square width likewise implies (M2), since the Poisson density from particles in a centered unit interval is bounded below by a width-dependent positive multiple of that count. No logarithmic weight 1/m on trace powers or prelimit uniform pair-square integrability is required here.

## 6. Boundaries, checks and native status

* There is no claim of uniqueness from (C) **without** an additional condition. Clusters at d_N evenly spaced teeth with d_N→∞, N/d_N→∞ (divisors on the tower) give vacuum weak limit and satisfy fixed bounded circular residuals trivially, even with vanishing short Fourier traces. The positive density conclusion requires the no-vacuum test, the square bound, or another valid selection input. In the extreme vacuum case (7) requires the hidden imaginary mark to be standard Cauchy. This is checked exactly for the ideal d_N-tooth config: up to rotation H_N(z)=(1+z^{d_N})/(1−z^{d_N}), and R_N growing sufficiently slowly with d_N R_N/N→0 sends the positive-real function at a random angle to an imaginary Cauchy variable. Thus discarding h from the outset would give a false unconditional density argument.
* Even within P=P K_{A,0} the stationary finite-intensity DLR measures include all scaled-sine mixtures. The additional restrictions (1),(7),(8) arise from the **original finite circular** kernel and complex analytic radial law; they are not consequences of the limiting line specification. In particular (L) alone must not be used in place of (C) in this theorem.
* Under (M2) a rare crowding defect could keep prelimit second moments non-uniformly integrable; no global tent-energy limit or convergence of an unbounded statistic is inferred. Under (V) not even a uniform second moment was assumed.
* For the literal U_N the established short pressure window and marked hard-void identities do not give (V): a maximum unfolded gap of O(N/log N) diverges in the wrong order. The exact geometric reading is P_N{ξ([0,L])=0}=N^{-1}sum_j(g_j−L)_+, so (V) is precisely uniform integrability of the forward gaps under the uniform **label** Palm measure (equivalently, vanishing length fraction occupied by gaps much longer than L). Neither a lower bound on the number of short gaps nor their average, which is exactly one, implies this. This distinction is the remaining actual-density opportunity. In particular under (C), a uniform bound on the empirical mean of g_j^{1+δ} for *any* δ>0 is sufficient by elementary Markov, without a lower bound on tiny gaps or upper bound on occupancy.
