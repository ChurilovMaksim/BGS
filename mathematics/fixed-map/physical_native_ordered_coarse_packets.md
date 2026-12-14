# Coarse Weyl mixing and consecutive ordered traces of the original map

**BGS-TRACE-747.** Let N be odd, q divide N, H_q=(N/q)(Z/q)^2, and A_q be the span of the raw Weyls D_v for v in H_q. Write tr for Tr/N and ||·||₂ for its Schatten norm. The original U=KM uses exactly τ=10^-80 and zero boundary phase.

For every fixed integer j≥1 there is α_j>0 with
|tr(D_u U^j D_v U^(-j))| ≤ C_j (q/√N)^α_j
for arbitrary u and every nonzero v in H_q. Consequently
|tr(X U^j Y U^(-j))−tr(X)tr(Y)| ≤ C_j q²(q/√N)^α_j ||X₀||₂ ||Y₀||₂
for X,Y in A_q, with X₀=X−tr(X)I. The bilinear result for negative fixed j follows by cyclicity. In §5, stronger joint factorization holds at consecutive times through every fixed r≤80. The actual unmeasured dynamics, not repeated measurement or a product of transition probabilities, enters all these assertions.

The dependency for exact signs and the finite symbol is [TRACE-106](physical_kick_trace_decay.md), the free permutation convention is in [TRACE-699](physical_native_degree_zero_signed_cancellation.md), and the bare-flight comparison used below is [TRACE-701](physical_native_degree_zero_midpoint_modes.md). TRACE-701 already proves qualitative one-kick marked decay and is not claimed as new here. All results are deterministic and at fixed coupling. The analytic proof is distinct from the finite arithmetic replay and Lean guard.

## 1. Localization and exact signs

Use J(x,p)=(p,−x), W_d=ordinary half as in TRACE-106, D_d=(−1)^(d₁d₂)W_d the raw Weyl, Ω(d,c)=−d·Jc. W_d W_c=e^(πi Ω(d,c)/N)W_(d+c). Hence W_d D_v=e(−d·Jv/N)D_v W_d, with e(t)=exp(2πit). For a unit packet ψ and z on the torus define
δ_z(ψ)=max_{k=1,2} ||(W_{e_k}−e(z_k))ψ||.
A translated D_v ψ has exactly the same error at z−Jv/N, including raw-vs-ordinary signs. The scalar ambiguity in D_v or in a choice of packet section never alters the modulus of an overlap. By ordering the two generator powers and telescoping,
||(W_d−e(d·z))ψ|| ≤ |d|₁ δ_z(ψ)+π|d₁d₂|/N.
This uses integer d without reduction modulo N in the intermediate ordering. M W_d M* = W_{Sᵀd}, S=[[3,4],[2,3]], from TRACE-699 or directly testing the two generators in the kernel of TRACE-106. Thus δ_{Lz}(Mψ) ≤ 7δ_z(ψ)+12π/N with L=S^(-1)=[[3,−4],[−2,3]].

Let g be the actual ordinary-half symbol of TRACE-106 (5), A=Σ_c g_c W_c, K_t=e^(itNA). Let Φ_t be the flow of B₀=−J∇g/(2π). For z(t)=Φ_t z,
d/dt e(d·z(t))=−2π Σ_c Ω(d,c)g_c e((d+c)·z(t)).
For ψ(t)=K_t ψ the derivative of (W_d−e(d·z(t)))ψ(t) equals iNA times that vector plus
[iN[W_d,A]−(d/dt)e(d·z(t))I]ψ(t),
where iN[W_d,A]=−2N Σ_c g_c sin(π Ω(d,c)/N) W_(d+c).
For d=e₁,e₂ the difference from replacing the sine by its argument costs O(N^-2), by finite support. The preceding telescoping bound controls the remaining forcing by C(δ_{z(t)}(ψ(t))+1/N). Unitarity, Duhamel and Gronwall give δ_{Φ_t z}(K_t ψ) ≤ exp(C|t|)(δ_z(ψ)+C|t|/N). Consequently U^j propagates packet centers by F^j for F=Φ_τ∘L and multiplies errors by at most a constant depending on j, plus O_j(1/N).

For centered residues x choose ψ₀ proportional to (1−|x|/R)_+, R=floor(√N), say N≥9. Its unnormalized squared norm is ≥R/4. The first generator has error ≤2πR/N; the adjacent difference bound for the second gives error ≤2√2/R. Thus δ₀=O(N^-1/2). At mesh z in (N^-1 Z/Z)^2 put ψ_z=D_{NJz}ψ₀; its center is z. Averaging the rank-one projectors gives I/N exactly by Weyl irreducibility (or summing modulation first). Hence
tr(D_u U^j D_v U^(-j)) = N^-2 Σ_z ⟨U^j ψ_z, D_u U^j D_v ψ_z⟩.
Each of the two states has localization error O_j(N^-1/2), respectively at F^j(z) and F^j(z+h)+k with h=−Jv/N, k=−Ju/N. For states approximating eigenvectors of a unitary W with unit eigenvalues a,b, the modulus of the overlap times |a−b| is ≤ the sum of errors (compare ⟨Wψ,Wχ⟩ with ⟨aψ,bχ⟩). Taking the coordinate with largest torus distance and using |e(t)−1|≥4 dist(t,Z), each overlap is ≤C_j/(ρ√N) outside the set dist∞(F^j(z+h)−F^j(z)+k,Z²)≤ρ. No phase cancellation is assumed.

## 2. A nonconstant scalar projection for every finite iterate

Use lifts to R², λ=3+√8 and ℓ=(1,−√2), so ℓL=λℓ. Let B=(Φ_τ−id)/τ, and define the real analytic periodic function
H_j(y)=λ^(1−j)ℓ(F^j(L^(-1)y)−L^(j−1)y)/τ
      =Σ_{i=0}^{j−1} λ^(−i) ℓ B((LΦ_τ)^i y).
The formula is exact by iterating F(x)=Lx+τ B(Lx). For every j≥1 the Fourier coefficients at e₁ and e₂ both have modulus >.004. Indeed, Σ|g_c|≤2 and |c|₁≤10 imply ||B₀||∞≤20, Lip∞ B₀≤1300, ||B−B₀||∞≤13000τ. Since ||L||∞=7, ||(LΦ_τ)^i y−L^i y||∞≤140τ(7^i−1)/6≤24τ·7^i. For 0≤i<min(j,10), replacing ℓ B((LΦ_τ)^i y) by ℓ B₀(L^i y) costs ≤1.4·10^5·7^i τ each; total <10^14 τ. For i≥1 the linearized summand has zero coefficient at e₁,e₂, since (Sᵀ)^i e_k has second coordinate ≥3 and g has vertical degree one. At i=0, (B₀)^hat(d)=−iJd g_d, g_(1,0)=1/20−i/200 and g_(0,1)=e^(−iα₀)/200; the projected moduli are ≥.005. The omitted tail of the actual series costs ≤60 λ^(−10)/(1−λ^(-1))<.000002. Thus the claimed lower bounds are independent of j. Replacing the whole nonlinear trajectory by a linear one over large j would NOT be valid; only the first ten terms were approximated.

## 3. Uniform finite type for fixed j, including wraps

For w≠0 on the torus, η(w)=max_k |e(w_k)−1|, define f_w(y)=(H_j(y+w)−H_j(y))/η(w). For each fixed j the family has compact closure in C^∞ with real analytic limits: H_j is real analytic periodic, hence bounded on a smaller uniform complex strip depending on j; a fundamental-theorem-of-calculus estimate on centered w bounds the divided difference there since η(w)≥4||w||∞. Equivalently any limit at w=0 is a directional derivative divided by 2π times the maximum absolute coordinate of the unit direction. At least one of the two indicated Fourier coefficients always has modulus ≥.004, so no limit is constant. By compactness and analyticity, for the family and every point some directional derivative of order 1 through r_j is ≥c_j in modulus, for a finite set of directions and positive c_j: vanishing of every positive-order derivative at a point would give an analytic constant. A finite cover by parameter neighborhoods times small boxes can keep the chosen derivative bounded below throughout each box. Slicing these boxes in that direction gives
meas{|f_w−a|≤t} ≤ C_j t^(1/r_j)
for all real a and t>0. For clarity, on a one-dimensional interval if the sublevel set has length b, select r+1 points spaced ≥b/(2r+2) inside it; the divided difference bound and the mean-value theorem imply c_j≤C_r t b^(−r). This proof needs no monotonicity of the first derivative for r=1 beyond its nonvanishing. The constants are not asserted uniform in j.

Take centered representatives h,k above; w=Lh mod Z² is nonzero and η(w)≥4/q since L unimodular and v a nonzero coarse label. The actual lifted mismatch is F^j(z+h)−F^j(z)+k. Only finitely many integer vectors m arise in a ρ-neighborhood (ρ≤1) of this mismatch, uniformly in h,k and N for fixed j, by the Lipschitz bound on the lift of F^j. For each such m, apply ℓ to the mismatch minus m. With y=Lz, the result is
ℓ(L^j h+k−m)+ τ λ^(j−1) η(w) f_w(y).
Thus nearness implies |f_w(y)−a_m|≤C_j qρ for a real constant a_m, even for wraps; there is no illegitimate scalar reduction modulo an irrational direction. L permutes the mesh y. Thickening each good mesh point to its disjoint mesh square enlarges the last threshold by at most C_j/N, using the uniform first derivatives of f_w. The good fraction is ≤C_j(qρ+1/N)^(1/r_j), summing over the finite possible m.

For q≤√N use ρ=q^(-1)(q/√N)^(r_j/(r_j+1)). This lies between N^-1/2 and 1; both the good fraction bound and the bad-overlap bound are O_j((q/√N)^(1/(r_j+1))). For q>√N use unitarity. This proves α_j=1/(r_j+1). The bilinear result follows by orthogonality of raw Weyls and Cauchy on q² labels, since the scalar rows and columns vanish off their intersection.

## 4. Free-clock consequence

For N=7^n, q=7^d, q²|N, let C be M^(3N/(7q)) normalized by scalar to order q, and P_s its spectral blocks. TRACE-746 gives C^a∈A_q (for nonunit a use q/gcd(q,a)); equivalently C commutes with D_{qv} for all v. TRACE-699 L5 gives p_s=tr(P_s)≥6/(7q) from the primitive shell: all units in the split basis lie on q-cycles of C. Therefore
tr(P_s U^j P_t U^(-j))=p_s p_t [1+O_j(q³(q/√N)^α_j)]
uniformly in blocks. This tends to relative factorization for q=N^o(1), or any q=o(N^(α_j/(6+2α_j))). At j=1 the same k_st equals tr(P_s K P_t K*) since M commutes with P_t. The proof does not give a log-time result or an estimate for j∼N. In particular neither iteration of block probabilities nor a claim about the full signed band is justified.

## 5. Joint consecutive-time traces of the original map

The following proof works for every fixed integer 1 ≤ r ≤ 80. The constants need not be uniform in r; the estimate does not cover N-growing windows.

For X_i∈A_q set X_i[i]=U^(−i) X_i U^i. For each fixed r in the range, some γ_r>0 gives
|tr(X_r[r] X_{r−1}[r−1] ⋯ X_0[0])−∏_{i=0}^r tr(X_i)| ≤ C_r q^(r+1)(q/√N)^γ_r ∏_{i=0}^r ||X_i||₂.
The opposite monotone ordering follows by adjoints. Inserting I permits arbitrary omitted dates in 0…r. This is a joint signed trace, not just measured transitions. For q=N^o(1) the error vanishes; for free-clock projections the analogue with relative error holds since their masses are ≥6/(7q). No estimate for a nonmonotone product, microscopic pairs or the fully kicked Heisenberg band follows.

**Ordering and exact recurrence.** It suffices to bound the Weyl words. The descending product telescopes to U^(−r) D_{v_r} U D_{v_{r−1}} U ⋯ U D_{v_0}. Its normalized trace is the average of
⟨U^r ψ_z, D_{v_r} U D_{v_{r−1}} U ⋯ U D_{v_0} ψ_z⟩.
Put h_i=−Jv_i/N (centered). The first packet is centered at y_r, the second at y'_r, where y₀=z, y'₀=z+h₀ and y_i=F(y_{i−1}), y'_i=F(y'_{i−1})+h_i on the lifts. Both errors are O_r(N^−1/2). Set d_i=y'_i−y_i and d₀^lin=h₀, d_i^lin=L d_{i−1}^lin+h_i. The cumulative pre-kick shifts are a_i=L d_{i−1}^lin mod Z² for 1≤i≤r; a₁=Lh₀ and a_{i+1}=L(a_i+h_i) mod Z². Write η_i=max_k |e(a_{i,k})−1|, η_*=max_i η_i and W=max_i λ^(1−i)η_i. Then λ^(1−r)η_*≤W≤η_*. All these denominators vanish precisely if h₀,…,h_{r−1} vanish modulo Z², by invertibility of L. In that case the word has trace tr(D_{v_r}), exactly zero for a nonzero terminal-only label and exactly one for the entirely scalar word. Otherwise W≥4 λ^(1−r)/q. The terminal h_r never enters a_i and is left in the constant d_r^lin.

With x_i=L y_{i−1}=(LΦ_τ)^(i−1)L z=:G^(i−1)Lz and E_i=d_i−d_i^lin, one has E₀=0 and exactly
E_i=L E_{i−1}+τ ζ_i,    ζ_i=B(x_i+a_i+L E_{i−1})−B(x_i).
Here B=(Φ_τ−id)/τ from §2. Put b_i(x)=B₀(x+a_i)−B₀(x). In sup norms induced by ℓ∞, §2 gives ||B₀||≤20, ||DB₀||≤1300 and the Fourier bound gives ||D²B₀||≤10^5. The variational equation implies ||DΦ_t−I||≤2600τ and ||DΦ_t||≤2 for 0≤t≤τ. The integral formula B=τ^(-1)∫₀^τ B₀∘Φ_t dt then gives ||DB−DB₀||≤10^7 τ, ||DB||≤1400. Use centered a_i, so ||a_i||∞≤η_i/4. Hence
||ζ_i||≤10^4(η_i+||E_{i−1}||),     ||ζ_i−b_i(x_i)||≤10^7 τ η_i+10^4||E_{i−1}||.
With ||L^m||≤2λ^m, set R=max_{0≤i≤r} λ^(−i)||E_i||. The above recurrence gives R≤2·10^4 τ r(W+R), so R≤4·10^4 τ r W. Applying ℓ=(1,−√2) yields the important uniform relative estimate
||ℓ E_r/(τ λ^(r−1)) − Σ_{i=1}^r λ^(1−i)ℓ b_i(x_i)||∞ ≤ 10^10 τ r² W.     (A)
In particular the remainder vanishes proportionally to the maximum cumulative-translation chord (even the smaller weighted maximum), irrespective of how close individual translations are. The recurrence handles shifts of size 1/q without ever dividing an O(τ²) absolute remainder by 1/q.

**Harmonic separation.** Replace x_i by L^i z in the sum in (A). From §2, ||x_i−L^i z||∞≤24τ·7^(i−1). Since ||D b_i||≤10^5 η_i, this costs ≤3·10^7 τ·7^r W including the ℓ projection. Choose t with λ^(1−t)η_t=W, and k∈{1,2} attaining η_t. The Fourier coefficient of the linearized sum at (Lᵀ)^t e_k comes only from date t, because (Lᵀ)^m e_k has vertical coordinate of modulus ≥3 whenever m is a nonzero integer (for m negative use Sᵀ), whereas B₀ has vertical degree one. Its modulus is |ℓ J e_k|·|g_(e_k)|·W≥.005 W. Errors in (A) and the bounded replacement are <.001 W for all r≤80. Thus the normalized analytic scalar f_h(z)=ℓ E_r(z)/(τ λ^(r−1) W) has a nonzero Fourier coefficient of size ≥.004 drawn from a fixed finite set.

**Compactness and conclusion.** For fixed r, E_r(z) is periodic and analytic on a complex strip independent of the real shifts: the finite composed maps have a common smaller strip by compactness, since all intermediate maps are real on the real torus. E_r is independent of h_r, and E_r=0 at all earlier h_i=0. Bounds for the partial derivatives with respect to the real shifts on that strip, plus ||h₀||∞≤7η₁/4 and ||h_i||∞≤(7η_{i+1}+η_i)/4 for 1≤i<r, give ||E_r||_strip≤C_r W. One may center every h_i since integral changes cancel in E_r. Hence f_h has compact analytic closure on a smaller strip. The lower coefficient just proved excludes constant limits. Use the same directional sublevel argument as §3. Only O_r(1) integer wraps m occur for the lift d_r^lin+E_r. For each m, a ρ-near coincidence implies
|ℓ(d_r^lin−m)+τ λ^(r−1) W f_h(z)| ≤ 3ρ.
Therefore the good mesh fraction is O_r((qρ+1/N)^(1/s_r)) for some finite s_r, and the remaining overlap is O_r(N^−1/2/ρ). Optimizing as in §3 gives γ_r=1/(1+s_r). The all-zero tuple gives the exact product of scalar traces. Sum all other tuples by Cauchy, using the q² Weyl coefficients for each factor. This proves the stated formula. The endpoint guard uses exact arithmetic: 3·10^7·7^80·10^-80+10^10·80²·10^-80 < 1/1000.

## 6. One fixed physical cluster in a bare Heisenberg band

Use the commuting projection and Gram estimates of [TRACE-701, §P3](physical_native_degree_zero_midpoint_modes.md) (equations P5–P7) for X_m=M^(m−s_m) D_b M^(s_m), s_m=floor((m+1)/2)−1, and B=U^j. For fixed b throughout the window and I in any interval of length O(N), the joint Weyl eigenspaces of X_m and their Gram row sums depend only on free clocks, not on B. Our marked bound gives their union-projection cost at most C_j q[q^-2+(q/√N)^α_j]. Thus on integers N supported on any fixed finite set of odd primes,
```
sup_b Σ_(m in I) |tr(M^(m−s_m) D_b M^(s_m) U^(−j))|²
  ≤ C_j (1+log N)^|P| q[q^-2+(q/√N)^α_j].
```
Choose q dividing N with q²|N and q comparable to N^δ, with 0<δ<α_j/[2(1+α_j)], by the divisor selection in TRACE-701. The right side is O_j(N^-η_j) for some η_j>0. This estimates a coherent fixed physical cluster against a long *bare* complement, not a fully kicked long return. The fixed mark b cannot be optimized independently at each m. No claim about the full signed band or Sine₂ is made.
