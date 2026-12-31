# Ergodic stationarity for the gauge-free rank-one Lévy generator implies invariance at every reflection level

**Candidate general implication.** Keep the gauge-free cot-level generator of `gauge_free_cot_level_rank_one_levy_generator.md` (exact companion source before this file). Let P be a stationary **translation-ergodic** point-process law of positive finite intensity lambda, with its unit-density rescaling realizable for the forward rooted rank-one continuity theorem. Assume J(F;P)=0 for every finite product of shifted strictly positive real determinant-ratio probes F in the limiting local form of that source. Then the intrinsic weighted rank-one transition at every real level z leaves P invariant. This holds regardless of initial lost intensity in a realization, because J is gauge-free and can be intrinsically rescaled before using fixed-level transition continuity. In particular at unit intensity it supplies the full small-angle invariance premise of the separately derived Dyson generator/pair identification. For lambda>0, its unit rescaling has that premise and hence its factorial pair is Sine_2 at unit density by that separate theorem. No native J stationarity or ergodicity is supplied. No conclusion that arbitrary nonergodic J-stationary laws are level-fixed, nor full Sine weak law from small-angle generator before its own uniqueness upgrade, is asserted here.

## 1. Reduction to unit density and intrinsic transition

The line formula J is exactly homogeneous under spatial rescaling after the probe heights/shifts and radial contrasts are correspondingly rescaled. Multiplying coordinates by lambda multiplies the radial heights/shifts by lambda (in the fixed denominator normalization), leaves each shifted positive ratio functional unchanged under the matched coordinate/parameter scaling, and divides each line Herglotz integral/difference by lambda. Thus the original centered marked Z's are lambda times their unit-intensity counterparts. In representation (5) of the companion, change u=lambda u' to obtain J(original test;P)=lambda J(rescaled test;D_lambda P). All product tests in the rescaled parameters arise this way. The positive factor lambda permits reduction of stationarity to unit density. Unit-intensity ergodic law is always realizable by the periodization/edit construction in the audited forward intensity theorem. Hence we may assume lambda=1 from now on.

For this P, the separately established density-one rank-one continuity theorem gives a joint marked line field and intrinsic transition T_z P for every fixed real z, with the same iid exponential marks at all probes and every observation position. More explicitly the real cot level field F along the line has the actual convergent compensated infinite marked Stieltjes representation from that theorem; it is translation covariant. The positive Herglotz values at lower/upper interior probes and their differences follow from the same absolutely integrable tail comparison, with a far gauge that vanishes in probability as the cutoff grows in this density-one class. Thus the limiting rank-one update of any positive ratio f at any fixed translated root x is represented by the finite determinant-lemma rational factor of the new J source, with the full marked gauge Y_x and centered vector Z_x (the full gauge is now given by the intrinsic line field, not by an independent hidden tag). This follows by the same rank-one weak continuity and field convergence, or directly from the line interlacing field using the paired interior probes. Joint consistency for translated roots follows by using the same marked input and unique interlacer. Output T_z P is stationary since the intrinsic field/transition commute with common spatial translations, and each realization's input/output counts differ by at most one on any finite interval. The local bounds and translation covariance extend from deterministic shifts to integral averages by continuity of the off-real kernels. Multiplicities are handled by the earlier continuity theorem.

For completeness the vector of full off-real fields is a continuous function of x on any compact interval a.s. on the above marked process: differences in x use derivatives with integrable inverse-square far tails, controlled uniformly for compact shifts by a summable positive kernel, and the compensated field has one finite reference value. The positive Poisson field is likewise continuous. Hence gauges and centered probe vectors are bounded (realization-dependent) on each fixed compact interval, and fixed-level output ratios are continuous as functions of the translated origin. No uniform-in-length bound is assumed.

## 2. Uniform integrated one-observable controls

Let f be one of the compact positive determinant-ratio limiting probes (or a finite positive product), f_x its translate. Write Δ_z f_x=f_x(T_z xi,E)−f_x(xi) for one coupled reflection with the **same marks**. These variables are on the joint marked input probability law. From the line limit of finite (1), positivity gives |Δ_z f_x|<=C f_x(xi), and f_x<=exp(-c R_x), R_x the fixed positive unweighted local Poisson density. With W_x the maximum modulus of the centered **marked** field Z at its finite probe list, E[W_x^p|xi]<=C_p R_x^p for all fixed p by the positive-kernel estimate and exponential mark Jensen, exactly as in the companion.

Define

                  B_x=PV integral_R Δ_z f_x dz,
                  Q_x=integral_R |Δ_z f_x|² dz.                         (1)

Both use the physical fixed levels z. Shift z by the local marked gauge Y_x in each integral. On |u|>2(1+W_x), the first-order Taylor difference of the rational factor obeys |Δ f_x|<=C f_x W_x/|u| and its symmetric sum obeys |Δ_+f_x+Δ_-f_x|<=C f_x W_x²/u². On the bounded leftover interval use the exact relative bound. The shift is legitimate for B_x by symmetric PV translation (large-u first-order 1/u term), and directly for Q_x by absolute integrability. This proves the pointwise bounds

             |B_x| <= C f_x(1+W_x),   0<=Q_x<= C f_x²(1+W_x).           (2)

They imply E|B_x|²<=C and E Q_x<=C uniformly in x, using the damping and conditional mark moments. The estimates include configurations with arbitrary count moments. They apply without needing any quantitative rate on the far gauge: its absolute value no longer occurs.

## 3. Long spatial average square and ergodicity

Fix a probe f and write c=E_P f. Let

             A_L(xi)=L^-1 integral_0^L f_x(xi) dx,
             Phi_L(xi)=(A_L(xi)-c)^2.                                (3)

J(Phi_L;P)=0 for each fixed L: expand the square as a constant, linear integral of probes, and double integral of products of two probes at fixed shifts. The assumption holds at every pair of shifts. For shifts in a fixed [0,L] one may use Riemann sums and the common-reference gauge-tail estimate with constants depending on L (all shifted kernels comparable with that fixed common reference, so the positive products' damping and centered field bounds apply uniformly on the fixed shift interval). This justifies J-linearity and the indicated ordinary spatial integrations at each L. No exchange with L->infty occurs in this step.

For the physical common-level transition with the same marks, Δ_z A_L=L^-1 integral_0^L Δ_z f_x dx. Algebra at each level gives

 Phi_L(new)-Phi_L(old)=2(A_L-c)Δ_z A_L + |Δ_z A_L|².

The first term admits symmetric PV integration at fixed L, because the gauge and centered fields are bounded on the compact x-interval for each realization as noted in §1; the large-level rational expansions then have uniform tails there after symmetric cancellation, so PV integration commutes with the finite x average. The integrable result B_L=L^-1 integral_0^L B_x dx has E|B_L|²<=C by Jensen and (2). The second term has Q_L=integral_R |Δ_z A_L|² dz<=L^-1 integral_0^L Q_x dx by Jensen and Tonelli, with E Q_L<=C independent L. These facts also justify the expectation of the integrated square identity defining J(Phi_L): equivalently apply the gauge-free formula separately to the finite shift products then integrate, which is exactly the same PV expression as above. Hence stationarity gives

                  0=2 E[(A_L-c)B_L]+E Q_L.                         (4)

Translation ergodicity of the input P and bounded f imply A_L->c in L² by the continuous stationary ergodic theorem. The uniform L² bound on B_L therefore forces E Q_L->0. On the other hand Jensen at each z and stationarity of both P and T_z P give

 E|Δ_z A_L|² >= |EΔ_z A_L|² = |E_{T_z P} f-E_P f|²,
 E Q_L >= integral_R |E_{T_z P} f-E_P f|² dz.                         (5)

The last right-hand side is independent of L. Passing L->infty makes it zero, so the two probe expectations agree at almost every level. For any one marked input, varying a finite real level moves each noncollapsed gap root continuously within its gap, preserves residual multiplicities, and yields vague local continuity (only finitely many relevant gaps for a compact window). For the noncompact integrable probe tails, finite-output first intensity one by interlacing and stationarity controls the expected tails uniformly in level; alternatively finite-level arc count differences are bounded by one and the integrable derivative estimate handles the tail. Thus the bounded probe expectation is continuous in level, and the equality holds at every real z. A countable positive product probe family determines the rooted weak law by the already established positive Poisson/Laplace approximation theorem. Therefore T_z P=P for every z. Undo the scaling in §1 to prove the claim for lambda.

## 4. Limits of this inference

The proof is a new way to upgrade a single **gauge-free integrated** generator stationarity on the positive-product algebra to all individual level transitions on an ergodic component, using spatial averages and the nonnegative jump quadratic variation. It does not assert that a stationary *nonergodic* P has fixed individual components; then A_L tends to a random ergodic expectation rather than c and (4) does not force Q_L to vanish. Nor does it assert that J-stationarity implies a full J-semigroup invariance without a well-posedness argument. The small-angle companion's Dyson generator conclusion still requires its own separate proof and eventual upgrade from a generator subdomain to full heat stationarity. The exact weak Dyson heat large-age relaxation theorem then gives its unique density-one invariant law, but cannot be used to assume that intermediate stationarity. The actual literal BGS pin has not been shown J-stationary, unit-density, or ergodic. This result identifies a coherent new physical target, not a proof of those inputs.
