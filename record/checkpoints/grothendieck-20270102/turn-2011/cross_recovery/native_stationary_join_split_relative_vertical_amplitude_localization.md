# Actual stationary join/split relative vertical amplitude has bounded and localized independent-date dependence

**Native corrected ordinary amplitude input.** Maintain the genuine finite cyclic vertical graph and integrated rate construction of TRACE765/1517/1524/1496, with the exact ordinary stationary join/split geometry c700a384 and target reference branches of 96b6ccab/e0a4f309. We compare the *actual* separately closed translated source-segment vertical amplitudes to the actual joined target vertical amplitude on proportional clocks. This is the amplitude companion to the centered pure action; it does not drop the bounded feedback or replace literal W6 coefficients by corrected ordinary coefficients. It does not evaluate the original independent-history scalar.

Use a true ordinary joined M=m+n target root with its two actual seam dates 0,m, and the two translated source-segment branches centered at their actual stationary label. Let u be the relative covector parameter in a fixed small complex box. On the full independent-date algebra A_R0, the actual segment relative base displacements w_j(u) obey

    Σ_j exp(eta dist(j,C_0)) ||w_j(u)||_R0 <= C |u|

for C_0={0,m}, by the actual cyclic Green construction (cce2dd8c/e0a4f309). A small fixed change of the convention at a seam changes the date distance by at most one. The two shorter cyclic segments use their own reference cycles whose terminal identifications correspond to the same two seam neighborhoods in the joined index. All parameter domains below may be reduced by a fixed margin.

The ordinary corrected amplitude formula in this maintained setting, after the same exponentially negligible contracting vertical determinant omission as TRACE1496, is

    A_gamma = Lambda_gamma^(-1/2) (1-Lambda_gamma^(-1))^(-1)
                      exp(B_gamma/N),
    Lambda_gamma = lambda^(clock_gamma) exp(2 Σ_j a_(gamma,j)),
    B_gamma = Σ_j b_(gamma,j).

Here the a,b are the actual integrated scalar rates from the finite cyclic analytic vertical graph. This is the true ordinary normalization of the cited transfer (including its calibrated pure action separately), not a newly invented bare determinant approximation. The horizontal translations preserve the vertical coordinates. The actual analytic vertical map has a fixed contracting fiber derivative norm q<1 (the maintained .2 bound suffices) and uniformly bounded small-box local base/fiber derivatives; the unmarked and marked cyclic graphs stay in the same fixed invariant analytic domain. The local integrated rates a,b have uniform fixed analytic derivative bounds there. Use the same fixed-coordinate conventions as the existing ordinary amplitude; the argument only uses these established contraction and locality estimates.

We prove the amplitude ratio

    R_A(X,u) = A_m^(translated)(X,u) A_n^(translated)(X,u) / A_M^(ordinary)(X)

has, on a fixed smaller complex u box,

    ||D_u^alpha R_A||_R0 <= C_alpha,
    ||(1-P_R) D_u^alpha R_A||_R0 <= C_alpha exp(-cR)             (1)

for every fixed multi-index alpha, uniformly on proportional m,n. Its actual u=0 positive stability part is exactly the stationary Hessian determinant factor, and its remaining feedback ratio is 1+O(N^-1) in this algebra, with the feedback kept as an analytic factor.

## 1. Vertical difference localized at the two cuts

Let xi^0_j denote the actual finite cyclic vertical graph on the ordinary joined reference. Let xi^s_j(u), in joined date indexing, be the actual two separate cyclic vertical graphs over the two shifted translated source segments. On every nonseam transition, both graphs use the same local analytic vertical map, evaluated at base X_j and X_j+w_j respectively. Thus their difference d_j=xi^s_j-xi^0_j satisfies in the fixed independent-date norm

    ||d_(j+1)|| <= q ||d_j|| + C ||w_j||,

uniformly also for small complex parameters. At the two cyclic seam identifications the predecessor date of a separate segment differs from the joined predecessor, so we simply use the uniform bounded analytic graph domain to bound that jump by a fixed constant. Equivalently, insert an extra fixed positive forcing supported at the two seams in the above inequality. This is not a claim that the separate graph equals the joined one at a seam.

Iterating this scalar contracting inequality on the cyclic joined clock gives

    Σ_j exp(eta' dist(j,C_0)) ||d_j|| <= C (1+|u|),

for a smaller fixed eta'>0: the inverse of the one-step contraction has a geometric cyclic kernel, whose convolution is uniformly bounded in this weighted date norm. The same bound applies if a local integrated rate depends on one adjacent vertical component, since a fixed shift changes weights by at most a constant. Hence the local analytic difference of the actual a,b rates on the two systems has total norm O(1+|u|), and its sum over dates outside C_R is O(exp(-cR)). All statements concern the full independent-date norm, not evaluation on a selected physical root.

## 2. Localized dependence of the relative scalar rates

The preceding bound concerns size at distant dates. To establish independent-date *dependence* localization for the full scalar sum, truncate the rate-difference sum to dates in C_(R/2) (round radii and absorb a fixed margin). At each such date approximate both graph values, joined and separate, by starting from one fixed admissible constant vertical graph value and iterating the corresponding local vertical maps along its last floor(R/4) predecessors. The uniform fiber contraction gives error O(q^(R/4)) in A_R0 for each approximate graph. Every date encountered in these backward finite segments lies in C_R: ordinary chronological movement increases distance to the two seams by at most one per step, and a separate segment-wrap transition travels from one seam neighborhood to the other, both already included. The same statement holds if a short cyclic clock is traversed more than once. We may absorb the fixed number of adjacent local rate variables in the radius margin.

For the shifted separate base components in this finite approximation replace w_j by its localized-core approximation w_j^R (the truncated nonlinear cyclic Green equation of cce2dd8c/e0a4f309). The A_R0 error is O(exp(-cR)|u|), by the full l1 displacement-difference estimate. The vertical approximation error from these base replacements remains of that order by the uniform fiber-contraction geometric series. The resulting approximate rate differences at each retained date depend only on X_j with j∈C_R, since their graph iterates, their localized displacement values and their local base variables all do. Summing over O(R) retained dates and adding the distant-date tail costs at most C(1+R)exp(-cR), bounded by another fixed exp(-c'R).

Consequently the two true cyclic relative rate sums

    A_diff = Σ_(source 1∪source 2) a_(s,j) - Σ_(joined) a_(0,j),
    B_diff = Σ_(source 1∪source 2) b_(s,j) - Σ_(joined) b_(0,j)

have bounded fixed A_R0 norms and admit C_R-dependent approximations with exponentially small fixed-algebra error. Contractivity of P_R gives the asserted projected tails. All constructions are analytic in u by the genuine vertical/relative contraction iterates in a common fixed complex box; Cauchy on a smaller box transfers these bounds to any fixed derivatives. No global analytic extension of a true stable/unstable physical product chart is needed.

## 3. Exact scalar ratio and feedback

The lambda powers in the source product and joined amplitude cancel exactly because m+n=M. Therefore the exact corrected relative scalar factor is

    R_A = exp(-A_diff+B_diff/N)
           (1-Lambda_M^-1)
           /[(1-Lambda_m^-1)(1-Lambda_n^-1)].                  (2)

The maintained amplitude contraction gives ||Lambda_gamma^-1||_R0 <=C exp(-c clock_gamma) uniformly on the fixed complex u domain; its Neumann factors and fixed parameter derivatives are consequently exponentially close to one. Since m,n are proportional to M, these nonlocal exponentially small terms also satisfy the projected localization bound: for R<=M, exp(-c min(m,n))<=exp(-c'R) with a fixed corridor constant; for R beyond the entire finite cyclic set, P_R is the identity. Multiplication and exponentiation of the bounded relative sums in the actual unital algebra preserve their exponential projected-tail approximation (use their localized approximants, not a purported multiplicativity of P_R). This proves (1).

At u=0 the stationary join determinant identity in c700a384 gives

    |det H_join|^-1/2 /
       sqrt(|det(DF^m-I)| |det(DF^n-I)|)
        = 1/sqrt(|det(DF^M-I)|)

on the actual matched physical splice, with the actual appropriate segment linearizations. Thus the positive stability part of the actual ratio (2) at the critical point is exactly sqrt(|det H_join|) in the physical covector convention. This is an equality of actual stationary half-densities, not a near-bare replacement or an assertion that the joined and split vertical rate sums coincide. The remaining exact feedback factor is exp(B_diff/N), with B_diff bounded in fixed A_R0 and localized as above. Therefore this factor is 1+O(N^-1) in that norm, but its actual dependence is explicitly retained in (2). The known common scalar calibration and pure magnetic critical action are carried in the matched ordinary phase identity c700a384/e0a4f309, rather than redefined in this amplitude calculation.

The reverse orientation, starting at two ordinary split source roots and a translated M-graph, is obtained by interchanging which cyclic vertical organization is the reference. The same forced seam-local difference and relative truncation prove the analog of (1). Its stationary positive stability ratio is the exact split determinant factor from c700a384.

## 4. Consequence and remaining scope

This supplies a uniformly analytic localized amplitude for the true **unmarked corrected ordinary** centered stationary contraction on the actual branches. It does not identify full backward first-entry histories with one local analytic scalar, or justify dropping a literal W6 deck ratio. The exact literal-to-corrected coefficient ratio has its separate full-deck signed treatment, and any desired stationary expansion including it must retain the actual deck factor and its relative comparison. The contact divergence factors R_a, the exact discrete O(1/N) phase increment corrections, and the hard support masks must also be carried through their own expansions. A zero-alias stationary evaluation with those weights, and an identification with the exceptional independently localized scalar projection rather than the complete twirl, remain separate tasks. No value of native J2 or weak Sine2 follows.
