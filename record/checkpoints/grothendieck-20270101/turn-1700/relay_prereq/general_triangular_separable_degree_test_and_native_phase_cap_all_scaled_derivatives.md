# Mixed grid-variation norm of the exact triangular completion and selected native all-scaled-marker derivatives

**General statement and actual selected application.** For the exact direct/reflected finite triangular numerator operation H_N, paired with the standard matched reference R, derive an absolute output-clock norm inequality for arbitrary separable numerator-degree tests. It includes a sharp one-shore discontinuous threshold / other-shore Lipschitz class, independent complex microscopic numerator variables, and growing Euler orders. Apply it only to the actual selected common-open-flight canonical phase-cap germ of exact d070f8fb78565165349953a8b3fe33279f8849bcd308e4ad76a35da5018e4dda and d0d0adbef7a94ffb59bba986329d1fd6677f57d6c8c99c5c05b339eb49834835, with that proof's real quantum weights, marker support and localized corrections. This improves the *class of admitted signed probes*, not the geometric extent of the selected family; it does not prove original full ratio hierarchy or pair universality. The shifted bivariate polynomial identity below is ALREADY maintained in `native_projected_matched_positive_interior_ratio_exact_reference.md`, §1 equation(4), so is not a new identity.

## 1. Exact general response on finite degree tests

Let integers p,A,B>=0, p>=max(A,B), g=N-A-B. As in TRACE1210, H_N keeps direct x^p T^A S^B when g>=0, and adds reflected x^(p+g) T^(N-B) S^(N-A) when g>0. Let R=(1-xT)(1-xS)/((1-x)(1-xTS)). The exact known identity is

    K_m(T,S)=[x^m]H_N(x^p T^A S^B R)
      = T^A S^B [1_{m=p}+(1-T)(1-S) sum_{n=0}^{min(m-p-1,g-1)}(TS)^n], g>0;
      = T^A S^B 1_{m>=p},                                    g=0;
      = 0,                                                   g<0.

Empty sums are zero. This uses STRICT reflected g>0 and the reflected constant restoring the last double-marker term; no coefficientwise triangle inequality before this exact cancellation. It is valid also for independent complex T,S; no conjugation is imposed. All numerator exponents remaining after H_N lie between 0 and N separately.

Given any complex-valued grid functions f,h on {0,...,N}, define the separable linear marker test J_f,h (T^i S^j)=f(i)h(j). Use U_f=max_i |f(i)|, L_f=max_{i<N}|f(i+1)-f(i)|, V_f=sum_{i<N}|f(i+1)-f(i)|, likewise for h. For g>0 the exact tested output is

    J_f,h K_m = f(A)h(B) 1_{m=p}
             + sum_{n=0}^{min(m-p-1,g-1)} Delta f(A+n) Delta h(B+n),       (1)

where Delta f(i)=f(i+1)-f(i); for g=0 the result is f(A)h(B)1_{m>=p}, and zero otherwise. The plus sign in the mixed difference follows from the two negative marker factors. The ranges A+n,B+n<=N-1 in (1), including at n=g-1, are valid since A+g=N-B<=N and B+g=N-A<=N. For any M=floor(B0 N), B0 fixed >0, summing absolute values over m=0,...,M gives

    sum_m |J_f,h K_m| <= U_f U_h + (M+1) min(L_f V_h, L_h V_f), g>0;
                       <= (M+1) U_f U_h,                        g=0;
                       = 0,                                     g<0.        (2)

Indeed each mixed sum is at most either L_f V_h or L_h V_f, independently of p and g. Every uniformly bounded deterministic output-clock weighting multiplies the RHS by its uniform bound. This is a general discrete two-dimensional mixed-variation estimate, independent of any BGS geometry or analytic radius. It uses no cancellation in the absolute sum over m (only the exact finite triangular cancellation before it). In particular when f(i)=F(i/N), h(i)=G(i/N), one may take min(L_f V_h,L_h V_f)<=min(Lip F Var G,Lip G Var F)/N if one shore is Lipschitz and the other of bounded variation; the other product may be infinite and not used. Either shore may have a moving step discontinuity with uniformly bounded BV. NN threshold concentration is thereby avoided on one shore, without any smooth approximation of that shore's indicator.

## 2. General shell-count compensation principle

Suppose a signed source germ is a sum, for k>=2, of labeled duration schedules d_1,...,d_k>=1, total p<=M, upper/lower permutations with exact quotient k! (number (k!)^2 before label quotient), and has per schedule/topology an integrated coefficient size at most C^k N^(-k-c k), c>0 independent of k,N. In its leading marker polynomial, each first-marker subset on each shore has exponents A=sum epsilon_i d_i and B=sum epsilon'_i d_i with epsilon,epsilon' in {0,1} determined by the cycle subsets, at most 4^k terms with bounded coefficients. Permit causal extra spectator A_N with bounded unweighted coefficient l1 norm through x-clock M and total numerator-degree N shell O(N^-2), support p>=max(A,B). Permit extra causal corrected defect series with aggregate weighted source coefficient error O_D(N^-D) times the schedule bound (all D fixed), in full unweighted marker coefficient l1, but not necessarily homogeneous leading degrees. This is exactly the scope of d0d0adbe §§2–4, not a hypothesis asserted for other native profiles.

Set

    W_N=U_f U_h +(M+1)min(L_f V_h,L_h V_f).

For leading terms off equality, use (2), sum at most binom(M,k) duration lists and 4^k marker subsets, then sum spectator absolute mass once. This gives O(W_N) sum_{k>=2}(C'B0 N^-c)^k. In equality, for a fixed spectator (u,v) and selected marker subsets with at least one epsilon_i+epsilon'_i>0, the equation sum_i(epsilon_i+epsilon'_i)d_i=N-u-v determines at most one duration after fixing others. There are at most binom(M,k-1) legal lists. Multiplying (2)'s exceptional O(N U_f U_h) bound, k! and the per-schedule estimate gives O(U_f U_h) sum_{k>=2} k (C''(1+B0)N^-c)^k. If all epsilon_i+epsilon'_i=0, equality is supplied only by the spectator shell N, O(N^-2), offsetting the O(N) exceptional response without a duration constraint. The defects are paid by the crude O(N W_N+N U_f U_h) loss, with freely summed durations, and their superpolynomial adjusted norm means this remains negligible relative to the same leading result when W_N grows at most polynomially. All of these counts use only positive duration constraints, hence remain valid with additional true physical schedule restrictions.

Thus for M=floor(B0N), whenever W_N<=N^C0 for a fixed C0, the completed selected germ satisfies

    sum_{m=0}^M | J_f,h [x^m] H_N(source R A_N) |
      <= C_{B0,C0} W_N N^(-2c) + O_D(W_N N^-D),                       (3)

with harmless fixed constants. Equivalently one can state a uniform bound without the polynomial-growth proviso by retaining the explicit multiplicative defect factor, since all errors are linear in the chosen test norm. When W_N=0 all tested terms vanish. No positivity hypothesis on source, functions, or resulting signed outputs is used. Leading marker exponent homogeneity and the exceptional spectator control are necessary here, not imported into all profiles. The bound also holds when the marker test is a sum of separable terms, with the corresponding projective norm sum on RHS. Hence it gives a general test-space closure via absolutely convergent separable decompositions, not only polynomial monomials.

## 3. Actual all-upper W6 selected applications

Use all original geometry, global atlas, source goodness, true axis-piece product law, open-flight ribbon and local defect comparisons of d070f8fb; its uniform clean schedule estimate C^k N^(-k-c0 k) and the all-defect/spectator marker coefficient norms are those verified in d0d0adbe. No assumption of the raw profile coefficients being all absolutely small is introduced. Use c=c0>0 in (3). For all fixed B0>0, the selected full excess germ after exact triangular completion R and actual matched spectators satisfies, uniformly over bounded clock weights:

1. If F,G are complex-valued bounded functions of scaled numerator degrees with either Lipschitz F and BV G or BV F and Lipschitz G, with uniformly bounded corresponding norms, then the signed output l1 tends to zero at rate O(N^-2c0). In particular a moving threshold G(t)=1_{t<=b_N} on either shore is permitted against the other shore's bounded Lipschitz test, in the full selected *reflected* Heisenberg band; uniform in b_N. Multiplication by arbitrary fixed bounded clock weights can follow the l1 estimate. This is a degree test in the true triangular representation, not a particle-count indicator.
2. For independent complex z,w in a fixed compact bidisk, use F(t)=exp(zt), G(t)=exp(wt). Their sup and Lipschitz/BV norms are uniform. The selected complex-valued coefficient l1 in all fixed bounded output bands is O(N^-2c0) uniformly at T=exp(z/N), S=exp(w/N). Scaled mixed Euler derivatives of every FIXED order on smaller complex bidisks are O(N^-2c0), by Cauchy's formula coefficientwise followed by triangle inequality inside the circle integrals. This extends d0d0adbe's same positive radius and one mixed Euler to independent complex microscopic numerator probes; it does not assert a full multishift numerator hierarchy, which requires more than two marker alphabets.
3. For nonnegative integer Euler orders r,s (possibly growing arbitrarily with N), evaluated at T=S=1, use f(i)=(i/N)^r, h(i)=(i/N)^s with 0^0=1. These are precisely N^(-r-s) D_T^r D_S^s. U=1, V<=1, L<=min(1,r/N) for r>=1 and L=0 for r=0, likewise s. Thus W_N<=C_B0(1+min(r,s,N)). Consequently the selected full germ has normalized mixed derivative output l1 bounded by

    C_B0 (1+min(r,s,N)) N^(-2c0) + O_D((1+min(r,s,N)) N^-D).          (4)

It remains o(1) even with arbitrarily large one-shore order if the other grows o(N^(2c0)); in particular all fixed mixed orders and all bounded one-shore orders uniformly over unbounded other order. This avoids any derivative of physical local phase or any order-dependent analytic expansion: derivatives act only on the exact finite numerator powers *after* H_N. It does not claim uniform cancellation for simultaneously comparable linear-scale orders.

## 4. Sharpness of the variation boundary and scope

The factor N in (2) cannot generally be removed for two discontinuous moving thresholds. Set A=B=p=0, g=N, 1<=j<=N-1; f(i)=h(i)=1_{i<=j}. Then both increments equal -1 at precisely i=j and zero otherwise. Formula(1) gives unit output for all m>=j+1 (as well as the direct constant at m=0). Taking M>=N gives absolute response at least N-j. Thus (uniform arbitrary BV)x(BV) cannot be asserted off shell merely by exact triangular projection. This is a warning about the abstract kernel, not a counterexample to smallness of the full selected integral; extra duration constraints or signed cancellations could help two sharp cuts. Likewise for r=s=N, both increments near i=N-1 are of order one, so general simultaneous very high Euler orders cannot have uniformly bounded output response. These obstructions illustrate why the one-shore variation/Lipschitz asymmetry in the general statement matters.

The full BGS common-origin weak Sine2, original density/Kac, canonical unmatched J2, generic nonshared primitive profiles, positivity of selected signed coefficients, independent ordinary rank-one dynamics, and mixed multishift ratio hierarchy all remain open. No change of the actual unitary, kicks, averaging, or geometric selection is made. The novelty here is this exact post-projection test norm and its application to an already physically audited selected family; the shifted polynomial kernel itself and the equality-shell counting are credited to existing exact source and d0d0adbe.

## 5. Stronger actual two moving threshold result away from the marker diagonal

The preceding abstract adverse example is attained at coinciding step indices, but the literal homogeneous leading marker support gives a new constraint for two sharp cutoffs at *different* indices. Let f(i)=1_{i<=j}, h(i)=1_{i<=j'}, 0<=j,j'<N, and q=j-j'. Write the true spectator factor A_N=L_light exp E_heavy of TRACE1210(C), d0d0adbe §2; truncate x-clock at M. For every integer q!=0 its coefficient difference-shell (numerator exponent u-v=q) satisfies

    ||A_N||_{u-v=q} <= C_{B0}[N^-2 + exp(-c_light |q|)].                 (5)

Proof: a single heavy period d has marker differences 0,d,-d. Its nonzero difference shell q fixes d=|q|, with O(N^-2) absolute coefficient for d<=M; total heavy coefficient norm O(N^-1). Difference shells are additive even though their signs may differ; in a product with nonzero total difference at least one factor has nonzero difference. Fix the others and sum its prescribed nonzero shell (uniform bound), then sum all other factors absolutely. This bounds the nonzero difference shells of exp E_heavy-1 by O(N^-2) via k/k! times the other factors' total norms. Its difference-zero shell is O(N^-1), and the identity contributes1 only there. Light factor has exponentially small absolute shell for |u-v|=|q| by its fixed analytic radius and nonnegative numerator exponents. Convolve by splitting heavy difference nonzero (uniform O(N^-2), sum all light coefficients once) from heavy difference zero (light difference q). This proves (5). No assumption that u-v has positive sign throughout a product.

For the threshold pair, formula(1) has a mixed nonconstant response only if A+n=j and B+n=j' at the same n; thus necessarily A-B=q. Its absolute clock-summed response is <=M+1, the isolated direct contribution remains <=1, and the original equality shell g=0 obeys the prior N-shell bound. For fixed topologies, marker subsets, spectator u,v, leading input durations in the nonconstant-response off-equality case therefore obey

    sum_i (epsilon_i-epsilon'_i) d_i = q-u+v.                          (6)

If some difference coefficient is nonzero (necessarily +1 or -1), the same one-determined-duration argument as in §2 bounds the number of ordered lists by binom(M,k-1). This pays the entire O(N) clock response, after summing arbitrary spectator mass once. If all difference coefficients are zero, (6) requires the spectator difference shell u-v=q. For q!=0 use (5); the unconstrained duration count multiplied by O(N) is charged at most O(N^-1+N exp(-c_light|q|)), instead of O(N). Defect selections may freely violate (6); their worst O(N) test cost is negligible by the already verified superpolynomial local coefficient-norm suppression. In equality-shell cases g=0 use §2's sum-degree constraint, which is independent of q, so no change or new overlap counting needed.

Thus the actual selected full reflected phase-cap germ has output-clock l1 under two sharp moving scaled numerator-degree threshold tests bounded by

    C_B0 N^(-2c0) [1+N exp(-c_light|j-j'|)] + O_D(N^-D),     j!=j'.     (7)

It is o(1) uniformly whenever |j-j'|>=C'log N with c_light C'>1, in particular on any compact set of **distinct** scaled threshold positions. This holds even though neither shore is Lipschitz. Both discontinuities are retained exactly, not mollified. Distinct indices separated only by o(log N) are not promised this convergence. At exact coincidence j=j', the difference-zero spectator shell includes its identity, so (5) fails and there is no general gain from (6) when epsilon_i=epsilon'_i for every label. The actual all-common subsets are real combinatorial possibilities, so their signed restricted degree response remains open absent further input. Consequently neither (7) nor §3 can claim uniform two-shore raw degree total variation or full diagonal CDF convergence. This new homogeneous *difference-shell* compensation complements d0d0adbe's homogeneous *sum-shell* compensation and is a distinct selected probe class, not merely a special-case bound for (2).

## 6. Unified two-shore discrete BV cross-energy criterion

The same proof in fact handles arbitrary complex-valued grid functions f,h through one mixed-increment cross-energy, not only individual sharp steps. Define

    C_N(f,h)=sum_{i,j=0}^{N-1}|Delta f(i)| |Delta h(j)| exp(-c_light|i-j|).

For leading off-equality mixed terms in (1), fix (i,j), the marker subsets and the spectator monomial. Their necessary condition is A-B=i-j; if at least one core difference coefficient is nonzero, a duration is determined and its total contribution is at most O(N^-2c0) V_f V_h after summing |Delta f(i)||Delta h(j)| and spectator mass. If all core difference coefficients vanish, then the spectator difference shell equals i-j, and (5) with the same bound extended trivially to q=0 yields at most O(N^-2c0)[N^-1 V_f V_h+N C_N(f,h)]. The isolated direct term costs U_f U_h, and the sum-degree equality shell remains paid as before. Each mixed test contribution has at most one n for fixed (i,j,A,B), so no extra row multiplicity has entered these bounds. Defects have the crude product test norm U_f U_h+(M+1)V_f V_h, enough with superpolynomial local suppression. We obtain the uniform selected absolute output-clock norm

    ||tested selected output||_1 <= C_B0 N^(-2c0)
       [U_f U_h + V_f V_h + N C_N(f,h)]
       + O_D(N^-D [U_f U_h+V_f V_h]).                              (8)

This is the general BV criterion corresponding to the literal homogeneous sum- and difference-shell duration entropy, with no derivative restriction even in the leading response. It includes §5 since the increments of each single-threshold test are a single unit mass; it includes §3's BV/Lipschitz case because C_N<=C L_f V_h and likewise on the other shore. It permits BV functions with simultaneous discontinuities provided the actual absolute jump-increment cross-energy is o(N^(2c0-1)) and their total variations/sup norms stay bounded. For separated fixed supports (of increments) it is exponentially small. More generally, if either increment measure has mass <=C N^-a in all fixed-size grid intervals (uniform a>1-2c0), then C_N=O(N^-a V_other), giving convergence. At common jumps this sufficient criterion need not hold; the adverse exact kernel confirms one cannot silently omit the cross-energy. Formula(8) is an upper bound after projection and integration of the selected library, not an assertion that the full signed degree distribution is tight or converges on all sets. It unifies the newly admitted tests under one explicit norm, and retains the exact algebraic source of both exceptional shell mechanisms.
