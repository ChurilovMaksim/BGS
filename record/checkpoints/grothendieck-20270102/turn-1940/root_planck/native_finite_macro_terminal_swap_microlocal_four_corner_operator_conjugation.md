# Finite ordinary Weyl swap transported by the true macro-terminal frame: local quantitative four-corner operator conjugation

**Native local operator theorem candidate, building on 9aa62b43, e108d114, 0c767033 and the exact joint frame 0cc3268a.** Here prove the quantitative local FIO composition, under the analytic/mixed-regularity terminal inputs of those sources. The conclusion converts the exact physical Hilbert-space right swap into the actual nonlinear stable/unstable four-corner weighted involution on a microlocal domain. No frozen irrational-axis modular transform is used. It is not a statement that the original independent source/target histories form a complete synchronized local frame, nor a bound for the unweighted scalar J₂ or generator.

Let A_N be the infinite-terminal Fourier synthesis with a real smooth cutoff χ in a sufficiently small fixed macro translation box (as in e108d114); set h=1/N. Its symbol is the true phase s(x,ξ) and the true positive Van Vleck amplitude a=sqrt(Jac H), with column Weyl gauge chosen consistently. Uniform exponentially small finite-history amplitude corrections or a scalar O(1/N) feedback multiplier may be included if their stated analytic ξ seminorms obey the same uniform bounds. We use the actual operator input `D_x∂ξ^j H_v` bounded at each fixed order and real C^{1,α} phase in x from e108d114 (α>0). The fixed true phase differs from the flat canonical quadratic stably polarized one by O(τ) in the required ξ Hessian and mixed derivative norms on a slightly enlarged small box; this follows from the actual near-bare relative Green/holonomy estimates. Constants in all estimates are fixed for the chosen cutoffs and charts. If a smaller positive α is needed for simultaneous mixed derivative regularity we use it.

Let J_N be right multiplication by Hilbert swap on normalized two-copy Hilbert–Schmidt Weyl coefficient space. Define
```
                        V_N=(A_N⊗A_N) J_N (A_N⊗A_N)^*.
```
For a common small root product chart, with all possible marked endpoints and brackets contained in its valid enlarged chart, choose smooth root-space cutoffs inside it. Let T exchange the stable coordinates of the two roots (or the equivalent matched other-branch convention). Let j be the true oriented rectangle area from 0c767033. On every compact microlocal subdomain where all four χ cutoffs equal one on the associated canonical chord endpoints, V_N equals the local full-action operator
```
        (R_N f)(X)=exp(−2π i N j(X)) sqrt(Jac T(X)) f(TX)
```
after the matched microlocal cutoffs, with operator error o(1), in fact O(N^-c) for some c>0 depending on fixed regularity margins. Away from this plateau the leading operator has the same weighted-pullback phase and a smooth-in-frequency semiclassical cutoff given by the four transported χ factors. The exact sign is the ordinary right-swap convention in 0c767033; reversing the endpoint convention reverses all phases consistently. No statement about points outside the common chart is made.

## 1. Exact finite ordinary tensor Weyl matrix and the six-variable kernel

For two-copy Weyl labels k,l,k',l' in the small macro support, tensor Parseval gives
```
 (J_N)_{k,l;k',l'}=N^-2 Tr(W_k* W_k' W_l* W_l')
 = N^-1 exp[(iπ/N)(σ(k,k')+σ(l,l'))] 1_{k+l=k'+l'}.
```
The raw/ordinary gauge is the fixed exact convention of TRACE766; this formula uses the ordinary Weyl product W_a W_b=exp(−iπ σ(a,b)/N)W_{a+b}. In the sum of four labels no modular wrap is possible for the fixed small macro support. If the total is zero, the cross-pair phase σ(k'−k,l'−l) vanishes exactly. This gives the displayed formula without modular halves or any irrational axes relabeling.

Let κ=(k+l)/N, ξ=k/N, ν=k'/N, u=ξ−κ/2, v=ν−κ/2. These are continuous integration variables after Poisson, not half-integral finite index substitutions. The phase in the actual kernel at output root pair X=(x1,x2), input Y=(y1,y2) is
```
 Ψ=s(x1,ξ)+s(x2,κ−ξ)−s(y1,ν)−s(y2,κ−ν)+σ(u,v).
```
The amplitude is the product of four actual terminal amplitudes/cutoffs, with input factors conjugated, and smooth local base masks. The prefactor of the lattice sum is N^-1. Poisson sum the original integer variables (k+l,k,k') on Z^6: the zero alias term is N^5 times the corresponding six-dimensional integral. In the chosen common small lifted root chart, all ξ-gradients of Ψ are small (midpoint differences and the small relative shifts); the nonzero dual aliases have uniform gradient lower bound c(1+|n|). Fixed high-order nonstationary integration by parts in the analytic frequency variables makes their total O(N^-J) for any prescribed J, absorbing N^5 and summing aliases. Changes in root lifts only reindex the dual lattice by the true ordinary deck phase; no global modular stable axes have been used.

## 2. Two-variable nondegenerate stationary reduction

For this continuous integral choose a fixed real symplectic frame near the bare stable axes, of determinant one. In the bare matched sign the phase terms quadratic in u,v are u_u u_s−v_u v_s+σ(u,v)=(u_u−v_u)(u_s+v_s). Introduce the real integration variables
```
 a0=u_u−v_u,   b0=u_s+v_s,   c0=v_u,   d0=v_s,
 ζ=(κ,c0,d0) ∈R⁴.
```
This change of continuous variables has determinant modulus one. In the bare case, writing X_r=x1−x2, X_c=(x1+x2)/2 (similarly Y), the phase is
```
 (X_c−Y_c)·κ + X_{r,u} a0 + X_{r,s} b0 + a0 b0
       +(X_{r,u}−Y_{r,u})c0 − (X_{r,s}+Y_{r,s})d0 .
```
The a0,b0 Hessian is [[0,1],[1,0]], invertible, signature zero. The actual true phase has this Hessian perturbed by O(τ) uniformly on the fixed small box. For every retained ζ and pair of nearby base points, solve the two stationary equations in a0,b0: the inverse bare Hessian gives a contraction implicit equation (the derivative perturbation is uniformly small), hence a unique solution in a slightly larger fixed box chosen to contain the near-bare solution. If a critical point is outside the actual smooth support its localized amplitude is zero; away from the critical neighborhood repeated IBP is uniform. Use a smooth partition of that fixed extended domain if required. The actual Hessian at the solution is still of mixed signature. Its smooth frequency dependence and mixed base regularity are exactly those of the terminal phase, by the implicit equation and uniform inverse bound.

Apply ordinary *two-dimensional* stationary phase in a0,b0 with parameters (X,Y,ζ). Only frequency derivatives are taken, all available uniformly to every fixed order. The selected critical term is N^-1 exp(2π iN Φ(X,Y,ζ)) times the principal amplitude (four original half-densities/cutoffs divided by sqrt of the absolute stationary Hessian determinant); the signature contributes phase +1. There is a full fixed-order expansion in N^-1 with smooth frequency coefficients. The remainder can be made O(N^-J) for arbitrary fixed J before the N^5 prefactor (including derivatives in the remaining frequency variables if needed, by the fixed parametric stationary construction); the off-critical part is rapidly small by IBP. No high derivatives in X,Y have been used for stationary phase. Thus after prefactor the leading reduced four-frequency integral has factor N^4.

## 3. Exact nonlinear base graph, near-diagonal Schur bound and principal amplitude

The reduced phase generates the conjugated canonical relation of 0c767033: right swap exchanges the appropriate chord endpoints, then the actual polarized root map x=[y,z] gives the exact output T of the input. Consequently on Y=T X the reduced phase Φ is independent of every remaining frequency, equals −j(X) in the pullback convention, and all its ζ derivatives vanish there. Its normal derivative with respect to the input Y is the associated cotangent parameter. The mixed derivative of that normal parameter in ζ is invertible: in the bare formula it is the fixed invertible map of (κ,c0,d0) to center and relative dual variables, and the actual mixed derivative remains uniformly near it. Equivalently this follows from the already established local canonical graph covering T. By the same near-bare bound and the mean-value formula in base coordinates, uniformly throughout this localized chart
```
 |∂ζ Φ(X,Y,ζ)| ≥ c |Y−T X|  (Y≠T X).
```
All needed higher frequency derivatives of the reduced phase differences are O(|Y−TX|) by the uniform mixed derivatives and the fact they vanish at Y=TX. Real base regularity is C^{1,α}; the amplitude coefficients are at least C^α in base (or a smaller fixed positive exponent), with uniformly bounded frequency derivatives. Hence the reduced kernel away from d=|Y−TX| has bound C_M N^4 (1+Nd)^−M after IBP. The same bound with an extra N^-j holds for each higher-order stationary coefficient, since its symbol has the same frequency derivative bounds; take the final remainder order large to make its operator norm negligible by trivial integration. The nonlocal kernel outside any actual valid canonical chart is not inferred from this local calculation.

On d≤N^{-1+ε} expand the actual reduced phase at Y=TX:
```
 Φ(X,Y,ζ)=−j(X)+(Y−TX)·∂_Y Φ(X,TX,ζ)+O(d^{1+α}).
```
Replace the amplitude by its value there, error O(d^α). With the N^4 kernel factor, the Schur error on this neighborhood is O(N^−α+ε(5+α)) plus smaller terms. Choose fixed 0<ε<α/(5+α). Outside, both kernels' Schur tails are o(N^-c) by high-order frequency IBP. Change the remaining frequency variable to the input cotangent `η'=−∂_Y Φ(X,TX,ζ)`, a uniformly invertible smooth map of ζ throughout a slightly reduced domain. The leading kernel is now precisely
```
 e^{−2πiN j(X)} N⁴ ∫ e^{2πiN (TX−Y)·η'} a_pr(X,η') dη'.
```
Here a_pr is a real positive principal half-density times the product of the four cutoffs at their canonical points. Its modulus where cutoffs equal one is sqrt(Jac T(X)). One can check this directly by the determinant chain rule for half-density stationary composition; an equivalent elementary algebra verification freezes the quadratic jets of the three generating functions at the critical point. The constituent terminal quadratic maps with amplitude sqrt|det ∂x∂ξ s| are exactly unitary by linear change of variables, Fourier Plancherel and multiplication by pure quadratic phases. The linear right swap has the exact unitary symplectic Fourier prefactor. Their quadratic composition has base linear map DT and the stationary Hessian of mixed signature; its delta-graph amplitude must have modulus sqrt|det DT| by Plancherel/change of variables. This computation uses only the same Hessian determinants appearing in our two-variable stationary phase and final frequency change, so gives their positive product exactly. The mixed signature and fixed Weyl phases give no extra complex factor. This is the local half-density factor in actual physical area chart, not in unweighted stable label Lebesgue measure.

Therefore the leading operator is R_N followed by a left semiclassical pseudodifferential cutoff σ(X,η') (change X by T in the cutoff if placed on the input side). The symbol is one on the valid microlocal plateau. For smooth compact additional phase-space test cutoffs strictly inside that plateau, the product with σ−1 has operator norm o(1): use the left symbol composition with frequency derivatives bounded and C^α base variation (Taylor in small translations, bound O(h^α)), or use the corresponding Schur kernels with the same Hölder bound. This proves the claimed localized operator comparison at a positive power. The proof never uses an exact smooth global stable polarization; only analytic frequency differentiation and real base mixed regularity in a common chart.

## 4. What this does and does not settle

The actual nonlinear phase-changing local frame is now identified microlocally with physical right swap, with quantitative operator error despite true nonconstant stable tensor. Combining this theorem with the complete joint two-terminal HS-frame result 0cc3268a can transport arbitrary **matched** local mode pairings of corrected signed root fields through the true four-corner involution. This gives a concrete testable mechanism for oscillatory entry frames commuting with the half-density R action. It does NOT show that the original scalar cubic, whose source and target histories were independently summed, equals such a matched complete frame pairing. Also a uniform o(1) L² operator error cannot be applied to an exponentially large unsigned root distribution: signed transfer or actual finite band trace identities must be used at every application, and any needed sharper normalization must be established separately. The literal W6 shifted-history phase-amplitude corrections must be retained across the full macro region where established, rather than replaced by the current positive frame. Generic signed distinct same-total orbit-pair skew, scalar V/J₂ and Sine₂ remain open. No result here uses the actual eigenphase process as a premise.
