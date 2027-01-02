# Quantitative local nonlinear ordinary-Weyl right-swap conjugation by the true terminal frame

Maintain 9aa62b43, e108d114, and the exact terminal/end-point canonical relation 3c31a952; use Wick 2dc's ordinary/raw sign-checked flat antecedent only as a check. This proves an actual local *continuous physical symbol* operator comparison for the finite ordinary-Weyl right-swap matrix conjugated by the true nonlinear terminal frame, with a quantitative O(N^-1) leading operator error and higher fixed expansions. It does not assert that the original independent source-target scalar signed cubic equals a complete frame contraction, nor that the leading O(N^-1) error gives the needed o(N^-1) signed HS error automatically.

## 1. Fixed small cutoffs and exact ordinary tensor matrix coefficients

Let 𝒜_N be the actual terminal synthesis c↦Σ_k ψ(k/N)c_k F_{N,k}(x) from e108d114, with smooth compact small-frequency cutoff ψ equal one on a smaller box. The two-copy synthesis is 𝒜_N⊗𝒜_N, into physical area² on the two true phase-space bases. Work on one small chart product where the true stable/unstable four-corner T_s swaps the stable labels, with all four corners in a larger fixed chart. Let χ(x_1,x_2) be a bounded smooth output cutoff supported there (it may shrink further, uniformly bounded). Choose the chart size and a fixed smaller smooth input label cutoff θ(k_1/N,k_2/N) sufficiently small relative to ψ's interior margin: for every supported x and input labels, all chord endpoints of the terminal maps at T_s x, and those after exchanging the two right endpoints, lie in the same chart lift; the exchanged output chord labels lie strictly inside ψ=1 with a fixed margin. This is possible uniformly because H_v−x=O(|v|), and all x pairs in this chart are close. Use ordinary centered Weyl indices and choose the boxes sufficiently small that no total-label modular alias can occur among these four labels.

In the normalized ordinary tensor Weyl matrix basis (W_{k_1}⊗W_{k_2})/N on the physical operator Hilbert space, right multiplication by Hilbert Swap is Hermitian unitary and has exact coefficient

    J_{l,k}=N^-1 1_{l_1+l_2=k_1+k_2}
               exp[(iπ/N)(σ(l_1,k_1)+σ(l_2,k_2))].          (1)

Indeed take N^-2 Tr[(W_{l_1}* W_{k_1}⊗W_{l_2}* W_{k_2})Swap] and use Tr_⊗[(A⊗B)Swap]=Tr(AB). With the specified ordinary unwrapped cocycle W_aW_b=e^(-iπσ(a,b)/N)W_{a+b}, each first product has the positive phase of (1). The two residual Weyl indices sum to zero and their mutual cocycle vanishes. The trace is N exactly there and zero otherwise. The small boxes turn the modular equality into the displayed integer equality; no modular midpoint or extra raw parity is silently introduced.

## 2. One-column Poisson reduction, exact critical point and stationary Hessian

For each fixed input pair k=(k_1,k_2), the column of (𝒜⊗𝒜)J, restricted to output x=(x_1,x_2), is a two-dimensional sum over l=l_1 with l_2=k_1+k_2−l. Put u_i=k_i/N, λ=l/N, λ_2=u_1+u_2−λ. Its normalized phase in the exponential e( N · ) is exactly

    S(x,u,λ)=s(x_1,λ)+s(x_2,λ_2)
               +(1/2)[σ(λ,u_1)+σ(λ_2,u_2)],

and its prefactor is N^-1. Its scalar amplitude is ψ(λ)ψ(λ_2)a_N(x_1,λ)a_N(x_2,λ_2), with a_N=exp(−L/2+B/N). All fixed λ,u derivatives are uniformly bounded on the larger parameter boxes by the infinite analytic relative estimates; the same holds for the phase's parameter derivatives except its fixed harmless lift-linear base part. Poisson summation in l gives N times the corresponding compact integral plus its integer aliases.

The critical equation is

    ∂_λ S = m(x_1,λ)−m(x_2,λ_2)−(1/2)J(u_2−u_1)=0,

where m=∂_ξs is the exact physical terminal midpoint H_v+v/2. For the input terminal roots T_s x and chord parameters u_i, apply the exact right-endpoint exchange of 3c31a952: its output root pair is x, and its output chords have total displacement (hence total ξ) equal to the original total. Their midpoint difference is exactly (1/2)J(u_2−u_1), giving the stationary λ_*. This critical point is in the ψ=1 interior by construction.

Its Hessian in λ is

    H=D²_ξ s(x_1,λ_*)+D²_ξ s(x_2,λ_{2,*}).

It is uniformly close to twice the fixed bare Hessian, invertible with one positive and one negative eigenvalue. Indeed TRACE766 §4 proves uniform near-bare stationary twist Hessians on finite roots; the infinite mixed midpoint derivative has the same near-bare estimate by the uniform envelope convergence (or directly by differentiating the real near-bare intersecting leaf graphs). This holds throughout the small convex larger parameter box. A gradient map whose derivative is uniformly close to a fixed invertible linear map is injective there, by integrating the derivative along straight segments; therefore λ_* is the unique critical point on the integration support. It is uniformly separated from the cutoff edges. For the nonzero Poisson aliases, the displayed gradient before subtracting the alias is uniformly small in magnitude by the small chart/input/output parameter boxes; hence subtracting an integer nonzero vector gives lower bound c(1+|alias|). Ordinary smooth frequency integration by parts kills all these terms to arbitrary powers, including any fixed number of u derivatives (pay the finite additional N powers by increasing the order).

For the principal integral, smooth parameter stationary phase in the two λ variables gives, after its prefactor N, the uniform expansion

    exp(2π i N S_*(x,u)) [b_0(x,u,N)+N^-1 b_1(x,u,N)+...],

where each fixed coefficient and the remainder after factoring the stationary phase have all fixed u derivatives uniformly bounded at their stated order. This uses only smooth/analytic λ,u derivatives, uniform nondegenerate Hessian and compact stationary margin; x is a bounded continuous parameter for this expansion, no x derivatives are needed. For example apply the parameter Morse lemma with Hessian close to the fixed invertible bare Hessian, separate a small critical neighborhood by a smooth cutoff, and expand the compact transformed amplitude at its origin in the resulting quadratic integral; the complementary integral is nonstationary. Differentiating the parameter-normalized remainder after factoring the critical phase in that construction uses the same fixed smooth derivatives and a uniformly smooth λ_*(u). The stationary signature is zero, so its Maslov factor is one. The leading coefficient is

    b_0 = a_N(x_1,λ_*) a_N(x_2,λ_{2,*}) / sqrt(|det H|).

No long-history scalar weight is included in this stationary integral; this is the terminal frame conjugacy itself.

## 3. Exact nonlinear stationary action and amplitude determinant

The canonical composition theorem 3c31a952 applies to this same endpoint exchange with the sign convention in (1). In particular the stationary generating phase satisfies exactly on the chosen real lift

    S_*(x,u)=s((T_s x)_1,u_1)+s((T_s x)_2,u_2)−j(x).

For clarity its output phase shift is fixed at u=0 by the actual two curved leaf triangle action (1) of 3c31a952, giving −j(x); the stationary canonical relation covers T_s and hence the parameter derivatives and base derivatives agree with the displayed phase. There is no residual action constant depending on u: the derivatives in u are the input chord midpoints by the ordinary generating function envelope; the endpoint relation identifies these exactly with the stated terminal midpoints. Orientation can also be checked by the Wick flat reference: stable-label swap with the ordinary physical chirp gives the negative rectangle phase.

The leading modulus is computed without guessing a stationary determinant. At fixed u write L_i=D²_ξs(x_i,λ_{i,*}), M_i=D_{x_i}∂_ξs(x_i,λ_{i,*}). Let a=M_1 dx_1, b=M_2 dx_2 denote differential vectors (distinct from the amplitude). Differentiating the critical equation gives H dλ=−a+b. Let dt be the differential of the second output midpoint, so dt=b−L_2 dλ. Then conversely

    a=dt−L_1 dλ,   b=dt+L_2 dλ.

The linear change (dt,dλ)→(a,b) has absolute determinant |det H|. The reduced phase's two derivatives in input u are the input midpoints; their differentials at fixed u are dt−J dλ/2 and dt+J dλ/2 by the exact bilinear term in S. This latter change has absolute determinant one. Hence

    |det D_x ∂_u S_*|=det M_1 det M_2 / |det H|.

On the other hand the exact phase formula gives its mixed determinant equal to

    Jac T_s(x) · Jac H_{Ju_1}((T_s x)_1) · Jac H_{Ju_2}((T_s x)_2).

By 9aa62b43, |a_N(x_i,λ_i)|²=det M_i. Thus b_0 has exactly the product of the two input terminal half-densities times sqrt(Jac T_s(x)). The complex unit feedback of the output and input terminal amplitudes differs only by a unit factor 1+O(N^-1), with the same bound after each fixed u derivative, since each B_v is uniformly analytic bounded. The local splice feedback D_b/N is another such bounded factor independent of u. Consequently the leading column after multiplying χθ agrees with the literal local half-density operator

    R f(x)=sqrt(Jac T_s(x)) exp(−2π i N j(x) + D_b(x)/N) f(T_s x)

applied to the two terminal input column, up to N^-1 times a bounded parameter-smooth amplitude. Use the corresponding global conjugate if reversing the Weyl orientation. The bounded D_b term does not affect the canonical relation.

## 4. Turn the column expansion into an operator estimate

An entrywise O(N^-1) column error cannot be summed over O(N⁴) input pairs. Instead every retained stationary coefficient, and its parameter-normalized remainder, has the *same* reduced phase just identified. Its frequency variable is u∈R⁴ with compact cutoff θ, its output base is x in the fixed chart product, and all its fixed u derivatives are uniformly bounded (times the stated N powers for error terms). The x dependence may be rough; it is bounded with the chart cutoffs. The TT* Schur proof of e108d114 §2 applies directly in dimension four to this reduced phase: its u gradient differences are differences of the two actual H_{Ju_i} maps at T_s x and T_s x'. They are bounded below by c|x−x'| on the chosen chart pair, because T_s and H_v are uniformly bi-Lipschitz. Their higher u derivatives differ by O_j(|x−x'|) by e108's holomorphic D_xH_v estimate and integration along the real chart segments. The extra −j(x) independent of u cancels from the derivative comparison. Poisson aliases in the input u sum are nonstationary on the small chart; each kernel is bounded by

    C_J N⁴ min(1,(N|x−x'|)^−J) + C_J N^{4−J},

times the square of the amplitude norm. Schur in the four-dimensional physical product chart bounds every such synthesis uniformly in ℓ²→L² norm. Multiplying by the explicit stationary correction powers gives the same operator orders, not dimension losses. Alias remainders without the factored reduced phase can be made so small entrywise at any fixed u degree that even the O(N⁴) input count is harmless in HS norm (choose an arbitrarily high integration order).

Thus the exact finite local column composition satisfies

    || χ[(𝒜⊗𝒜) J − R(𝒜⊗𝒜)] Θ ||_{ℓ²→L²(area²)}
              ≤ C/N,                                      (2)

where Θ is multiplication by θ on the input tensor labels and 𝒜 includes ψ. The RHS synthesis on supported k already has ψ=1, and all critical output labels lie in ψ=1. The proof also gives a fixed arbitrary-order expansion of the left difference as N^-j reduced-phase synthesis operators with uniformly bounded norms, plus an O(N^-L) operator remainder after retaining sufficiently many terms. It does not assert the first correction coefficient vanishes, and hence not o(N^-1) for the *leading* R alone. Output cutoffs can shrink, as they are bounded multipliers applied after the uniform local estimate.

For the actual positive independent source product measures on proportional clocks, the same operator bound holds with exponentially small additional error by applying positive periodic equidistribution to the Gram entries of the column-difference operator: each exact finite column is a sum of O(N²) bounded terminal factors with prefactors and polynomial Hölder norms, and each right-side term also has polynomial Hölder norm. Thus all Gram entries have polynomial norm, the O(N⁴) input size costs only polynomial, and the positive literal/stability mass comparison is a relative Loewner bound. Likewise for a fixed two-date ordinary root positive measure with proportional cyclic gaps, use the actual two-date positive periodic transfer on those chart variables. This does not transfer signed root traces.

Finally choose θ to be a product of two small frequency cutoffs squared, both equal one on a still smaller box. By e108d114 output microlocal completeness, (𝒜⊗𝒜)Θ(𝒜⊗𝒜)* reproduces any fixed smooth semiclassically localized output with momentum in the corresponding interior. Applying (2) to Θ(𝒜⊗𝒜)* and the uniform Bessel bound proves the actual conjugation to local R on that microlocal output, with o(1) total operator error (the column comparison term itself is O(N^-1); the completeness remainder has its own o(1) rate). All local patch cutoffs remain explicit.

## 5. Signed limitation

The finite ordinary swap is now quantitatively related to the full nonlinear local physical rectangle involution, not just its flat canonical graph. But the original scalar mixed cubic is an exceptional single source-target contraction, not the complete Weyl frame pairing; individual corrected scalar histories and literal W6 ratio have the separate errors of 926c1438/95a0060b/Half two-cut factorization. In particular large signed source vectors can make an O(N^-1) leading operator error contribute at a non-vanishing normalized scale. The full stationary expansion allows retaining the first and higher corrections, but their cancellation in the actual marked skew contraction is not proved here. Nor does local operator norm transfer alone show that the true inverse-join history A_m lies in the cutoff terminal synthesis range with negligible **signed** residual. No native scalar cubic/J2/Sine₂ claim is made.
