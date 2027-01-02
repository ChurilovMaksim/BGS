# Actual nonlinear local terminal operator conjugacy by separated leaf phases and one-dimensional stationary reduction (recovered)

**Recovery provenance.** This is a fresh reconstruction of the analytic content of lost local source 758b4ba5bf0d1f630b9a6b2c3b5adc728b94454587204c8b82b96f3c760f13e3, not a byte-identical recovery. Previous finite and Lean tests passed (1440 and 4 bounded algebra lemmas respectively); they have independent recovery receipts. The exact complementary small-chord-label proof of Pair b9fe9f6e is stronger in its different cutoff scope. No scalar cancellation or BGS universality follows here.

**Native scope.** Fixed actual ordinary terminal marks TRACE1524/766, exact midpoint and mixed half-density Jacobian 9aa62b43, exact local four-corner action 0c767033, and mixed analytic parameter estimates e108d114. For a small genuine physical product chart, localize matrix endpoint positions to a common interval and output root points to the chart. The finite terminal synthesis intertwines right quantum swap on the two-copy operator space with the actual physical four-corner weighted pullback, to operator norm O(N^-1). On a simultaneously shrinking common endpoint and physical output chart (the slowly shrinking native aperture scale), improve to o(N^-1) including the genuine feedback. This is a localized finite operator law, not a global atomic frame inverse or a matched signed scalar inverse-join history theorem.

## 1. Actual ordinary endpoint kernel

Write x=(q,p)=Ψ(u,s), with u labelling stable leaves and s labelling unstable leaves. Physical Fourier label k=(a,b), ξ=k/N, v=Jξ=(ξ_p,−ξ_q). This is the ordinary physical convention of TRACE766 (opposite sign from the alternative raw shift/modulation label order). The centered modular ordinary Weyl entry at position indices j,l=j+b is exp(2π i a(j+b/2)/N), with the actual midpoint b/2. Restrict both matrix endpoint positions to the same small lifted interval I, with fixed product endpoint cutoffs (same on both copies), so differences are uniquely centered. Integer lifts across the principal-grid boundary have no extra parity factor under the ordinary magnetic deck law. Use normalized HS ||Y||²=N^-1Σ|Y_jl|², hence counting ℓ² input is Ṽ_jl=N^-1/2 Y_jl. Let A_N synthesize the exact terminal marks F=a_N e^{2π i N s(x,ξ)} with fixed small smooth frequency cutoff equal one on a larger saddle neighborhood and with product chart output cutoff. Here a_N=exp(−L_v∞/2+B_v∞/N) is the true infinite corrected amplitude from 9aa62b43. The finite column kernel, before endpoint/output cutoffs, for Y=j/N,Z=l/N,Q=(Y+Z)/2,D=Z−Y is exactly

    N^-1/2 Σ_(a∈Z) χ_ξ(a/N,D) a_N(x,(a/N,D))
                  exp(2π i N[s(x,(a/N,D))−Q a/N]).           (1)

The extension of the sum to Z is exact because the frequency cutoff is supported strictly in the centered grid. The input localization multiplies endpoint entries, and all cutoff products commute with right endpoint exchange after tensoring. The output product cutoff commutes with stable-label swap.

## 2. Exact one-dimensional stationary reduction and separated phase

The true terminal midpoint envelope is ∂ξ s=H_{Jξ}(x)+Jξ/2. Let y=H_v(x), z=y+v; y lies on the true stable plaque of x, z on its unstable plaque. Both plaques are nonvertical and transverse in the actual small near-bare chart. At endpoint positions Y,Z, the unique stationary chord is ξ=(p_s(u,Y)−p_u(s,Z), Z−Y), with p_s,p_u the stable/unstable leaf momenta. Its midpoint q=(Y+Z)/2 is precisely the critical equation in ξ_q for (1). The Hessian s_ξqξq equals 1/(p_{s,Y}−p_{u,Z}), so is uniformly bounded away from zero with fixed sign. All saddle parameters lie in the interior frequency cutoff-one box, by choosing the fixed chart and endpoint margins small. Uniform analytic parameter estimates of the true relative Green construction apply, with no high pure transverse x derivatives.

Let φ(x,Y,Z) be the critical value. Partial Legendre differentiation and the exact envelope give

    ∂_Y φ=−∂_ξp s−ξ_q/2=−p_s(u,Y),
    ∂_Z φ=+∂_ξp s−ξ_q/2=+p_u(s,Z).

Define S_s(u,Y)=∫_(qref)^Y p_s(u,q')dq', S_u(s,Z)=∫_(qref)^Z p_u(s,q')dq'. At Y=Z=q(x), ξ=0 so φ=0. Thus exactly

    φ=−S_s(u,Y)+S_u(s,Z)+Γ(x),
    Γ(x)=S_s(u,q(x))−S_u(s,q(x)).                            (2)

This is the actual nonlinear phase, not its frozen quadratic version.

## 3. Exact factorized leading half-density and uniform finite estimates

Apply Poisson summation in a in (1). Nonzero reciprocal aliases are nonstationary: ∂ξq s−Q is uniformly small on the fixed small chart/margin, so the shifted derivative lower bound is c(1+|alias|). Integration by parts in analytic parameter with smooth cutoff gives arbitrary polynomial decay, including any fixed number of endpoint derivatives. The zero alias is a one-dimensional stationary integral with prefactor √N and fixed nonzero Hessian, therefore

    e^{2π iNφ}(b0+N^-1 b1)+O(N^-2),                           (3)

uniformly, with a higher expansion to arbitrary fixed order. The coefficients have uniformly bounded fixed analytic endpoint derivatives before cutoff multiplication; dependence on real x is continuous. This standard parameter stationary expansion uses a uniform Morse coordinate on the stationary neighborhood, nonstationary IBP on its complement, and no high x derivatives. The true feedback exp(B_v∞/N) is expanded in b1. The fixed Maslov factor e^{iπ sign(s_ξqξq)/4} is common across the chart.

The true principal half-density from 9aa62b43 is sqrt(det D_x D_ξ s) divided by sqrt|s_ξqξq|. Indeed in variables Q=(Y+Z)/2,D=Z−Y, partial Legendre differentiation gives det D_x D_(Y,Z)φ=det D_x D_ξ s / s_ξqξq (sign immaterial), since the first mixed column divides by the Hessian and the second subtracts its scalar multiple; det ∂(Q,D)/∂(Y,Z)=1. Changing output to chart coordinates multiplies the determinant by the positive area density ρ(x). Formula (2) gives the diagonal mixed matrix. Hence, up to the common Maslov scalar,

    b0=ρ(x)^−1/2 sqrt|∂_u p_s(u,Y)| sqrt|∂_s p_u(s,Z)|.      (4)

The fixed leaf-label derivatives are bounded away from zero. At x=(q(u,s),p(u,s)) they equal −ρ/q_s and ρ/q_u respectively by implicit differentiation at fixed q, and both q-coordinate direction derivatives are nonzero. The same holds at nearby endpoint leaf points. The e108d114 holomorphic D_x H_v estimate, implicit differentiation of the partial stationary equation, and Cauchy in the endpoint parameters give uniform fixed endpoint derivatives of D_x∂_(Y,Z)φ. Consequently for output x,x' (distance d in chart), the gradient of phase difference equals (−p_s(u,Y)+p_s(u',Y),p_u(s,Z)−p_u(s',Z)), has size between cd and Cd, and its fixed higher endpoint derivatives are O_j(d). Apply discrete TT* with Poisson on endpoint grid and nonstationary IBP. For any fixed P the kernel is bounded by C_P N²(1+Nd)^−P+O(N^{2−P}) on fixed chart; nonzero aliases have uniformly separated gradients by small momentum difference. Schur for P>2 gives uniform synthesis norm for each fixed coefficient in (3). Pointwise high-order errors cost only O(N) in HS due O(N²) input columns, and can be made arbitrarily small by retaining enough terms. Thus the exact A_N and its leading finite factorized synthesis A0 satisfy ||A_N−A0||=O(N^-1), ||A_N||+||A0||=O(1). The phase and amplitude calculations are valid on the fixed chart and derivative estimates require only actual mixed analytic parameter regularity.

## 4. Exact principal right-swap and shrinking improvement for full literal local R

Put X=(x1,x2) and TX=((u1,s2),(u2,s1)). Differentiating Γ in (2) cancels momentum evaluations at q(x); therefore ∂uΓ=∂u S_s(u,q(u,s)), ∂usΓ=(∂u p_s)q_s=−ρ. The oriented rectangle fundamental theorem yields Γ(x1)+Γ(x2)−Γ(TX1)−Γ(TX2)=−j(X), with true curved area j=∫_[u1,u2]∫_[s1,s2]ρ. The quantum right swap S exchanges Z1,Z2; endpoint and output product cutoffs commute respectively. By (2),(4), exactly

    (A0⊗A0)S=R_pr(A0⊗A0),
    R_pr f(X)=sqrt(Jac T(X)) exp(−2πiN j(X)) f(TX).

The one-leaf factors agree after exchange, density ratio gives sqrt(Jac T) with respect to true product area, and the gauge difference gives the stated orientation. R_pr is selfadjoint unitary. Tensor telescoping proves the fixed-chart O(N^-1) bound, including the bounded true local feedback exp(D_b/N).

For shrinking endpoint intervals of radius r (same center, r→0 slowly), rescale endpoint variables in Poisson and IBP by r. The TT* kernel becomes C_P(Nr)^2(1+Nr d)^−P+O((Nr)^(2−P)), dimension four analogous. Aliases have gradient at least c Nr(1+|alias|). Schur is uniform for Nr→∞ in admitted inverse-iterlog regime. Thus if the fixed derivatives of the amplitude in scaled endpoint variables are o(1), its synthesis norm is o(1). Output cutoffs are applied only as bounded multipliers, shrinking endpoint cutoffs only after stationary expansion in fixed frequency cutoff.

Write b1=b0 c before cutoffs, relative coefficient continuous in real x, uniformly analytic in endpoints from actual sums and stationary expansion. The two-copy first correction difference after factoring common phase and principal density is

    c(x1,Y1,Z2)+c(x2,Y2,Z1)−c(TX1,Y1,Z1)−c(TX2,Y2,Z2).

Its sup tends to zero when both physical points and all four endpoints approach their common center. Every strictly positive fixed scaled endpoint derivative is O(r^j). Product endpoint cutoffs preserve this smallness in scaled variables. Therefore the first correction contributes o(N^-1) in operator norm; higher coefficients are O(N^-2) using the same synthesis estimates and sufficiently many stationary terms to make HS residual negligible. Finally the actual D_b of cecf2e24 §1 is a two-sided four-corner difference of fixed Hölder potential b_* (TRACE599 §§2,5). Its tails are uniformly exponentially summable by stable/unstable pairing, each finite term continuous and vanishing when roots coincide. Hence D_b→0 uniformly on compact diagonal; multiplying by exp(D_b/N)−1 costs o(N^-1) via Bessel bound. The full actual R=exp(D_b/N)R_pr therefore satisfies

    ||(A_N⊗A_N)S−R(A_N⊗A_N)||=o(N^-1)

on simultaneous shrinking common chart/endpoints, with full fixed chart O(N^-1). Pair b9fe9f6e gives complementary small chord-label support rather than endpoint cutoff support. This is finite local operator intertwining, not global frame inverse, matched independent source/target histories, scalar mixed cubic, J2 or BGS/Sine₂ proof.
