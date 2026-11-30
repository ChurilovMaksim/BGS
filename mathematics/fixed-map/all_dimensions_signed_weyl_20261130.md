# Log-free return obstruction in all dimensions with exact Weyl covariance

Let \(S\in\mathrm{SL}_2(\mathbb Z)\) be fixed and hyperbolic. Use the symmetric Weyl quantization with any compatible boundary phase, even if the phase varies with dimension, or the odd periodic convention. For a real kick at size \(N\), write \(W_{1,N}=\sum_{v\ne0}|c_{v,N}|\,|v|\). If
\[
 W_{1,N}|\tau_N|N^{3/2}[K(N)\mathcal D(N)]^{1/4}\longrightarrow0,\qquad
 K(N)=\prod_{p\mid N,\ p\text{ odd}}(1+1/p),\quad
 \mathcal D(N)=\sum_{d\mid N}\varphi(d)/d,
\]
the uniform-origin spectrum cannot converge weakly to Sine₂, along any sequence of dimensions. In particular every fixed smooth kick has this obstruction at \(\tau_N=O(N^{-3/2-\varepsilon})\), for fixed \(\varepsilon>0\). This is not a result at fixed nonzero coupling, and does not identify the quantum symmetry class.

## The even lift and the primitive quadratic algebra

At even N the symmetric integer Weyl operators satisfy T(v+Nk)=(-1)^det(v,k)T(v). This follows from the explicit clock and shift, since the extra sign exponent Nk₁k₂ is even. S preserves the determinant, Weyl product phase and adjoint, so T(v)↦T(Sv) is a well-defined matrix *-automorphism. It is implemented by a unitary M_N unique up to scalar. Use orthogonality modulo N and r=ord_(2N)S for the scalar return. Covariance then gives M_N^r scalar because T(v+2Nk)=T(v). The ratio ord_(2N)S/ord_N S is at most 2 by reduction of the matrix order. This paragraph uses the zero boundary phase at even size; compatible phases are handled below.

To use one generator at all primes, put a=S₂₂ and f=gcd(S₁₂,S₂₁,S₁₁−S₂₂)>0, and write S=aI+fJ. Then J has lower right entry zero and is nonscalar mod every prime. Write T=tr J, D=det J, Δ=T²−4D. The fixed Δ is nonzero and nonsquare since S is hyperbolic. The algebra J²−TJ+DI=0 is faithful at every prime power, since a nonscalar matrix has a cyclic basis modulo the prime, which lifts. An element X+YJ has norm X²+TXY+D Y². Its determinant is that norm, so every S-power has norm one. The invariant form Q(v)=det(v,Jv) is nonzero over Q on nonzero integer labels, and has Q(αv)=Norm(α)Q(v).

## Uniform reduction kernels of the norm-one group

At odd primes the norm equation is smooth at a norm-one point by Euler's degree-two identity, which says the gradient dotted with (X,Y) equals 2. Each level lifts with exactly p possibilities. At good primes the total size is (p±1)p^(a−1), according as the algebra is a field or split. At odd bad primes the equation reduces to a square equal to one, so the size is 2p^a. All those sizes are even.

For modulus 2^a and level m≥2, a kernel element has coordinates X=1+2^m x, Y=2^m y. Its norm-one equation modulo 2^(a−m) is 2x+Ty+2^m Norm(x+yJ)=0. Fix y. The difference at two possible x is (x−x')[2+2^m(x+x'+Ty)], whose bracket has exact valuation one. There are at most two x for each y. Thus the kernel has size ≤2⋅2^(a−m). For m=1, reduce first modulo 4, costing at most four coordinate classes, and then use the m=2 bound. For m=0 use all at most 16 classes modulo 4. The cases a≤2 obey the same coarse constant. Hence every reduction kernel at two has size ≤8⋅2^(a−m), including the whole norm-one group at m=0. This estimate needs no smoothness in characteristic two.

Write K(N)=∏_(p odd, p|N)(1+1/p) and ω_o for the count of its factors. The finitely many bad primes and the prime two cost constants depending only on S. The local kernels imply r/ord_d S ≪_S N K(N)/d for d|N. In the lcm of the odd-primary group sizes, every term is even, so their product can be divided by 2^(ω_o−1), with an immaterial separate pure two-power bound. Including the two-primary lift gives r/N ≪_S 2^(-ω_o)K(N), and in particular r=O_S(N).

## The affine conic count also works at two

For a reference output w=x+y of a pair of Weyl labels, an alternative first summand is αx where α=X+YJ is a power of S. The second summand has the same invariant norm, so Q(w−αx)=Q(w−x). Let B be the polarization of Q, and let c=B(w,x), b=B(w,Jx). The equation is c(X−1)+bY=0. Direct calculation with the quadratic relation gives
  2b−Tc = Δ det(w,x).
At p^a remove e=min(v_p(c),v_p(b),a). If e<a, the primitive line modulo p^(a−e) has the parameterization (X,Y)=(1+b₀ z,−c₀ z). The norm equation becomes z[(2b₀−Tc₀)+Norm(b₀−c₀J)z]=0. For m=a−e and v=v_p(2b₀−Tc₀)<m, this has at most 2p^v roots over Z/p^m. If the quadratic coefficient has valuation above v, the second factor has exact valuation v and gives at most p^v roots. Otherwise divide by its valuation, and one of the two factors has valuation at most the valuation of their nonzero separation, so two root neighborhoods suffice. If v≥m use all p^m residues. Lift with the norm-one kernel bound above. If e=a use the whole group, since Δdet is then zero modulo p^a. This yields local count O_S(p^min(a,v_p(det(x,y)))) at the finitely many bad primes including two. At each odd good prime it is ≤2p^min(a,v_p(det(x,y))). No division by two or by an input label occurs.

For fixed labels u,v the lag determinant is d₀X+e₀Y with d₀=det(u,v), e₀=det(u,Jv). They cannot both vanish because Q(v)≠0. If d|N divides the determinant, remove their fixed gcd and reduce the modulus to d'=d/gcd(d,d₀,e₀). The primitive homogeneous line cuts the cyclic S-group in at most two points, since two norm-one points on a primitive line have scalar quotient of square one. This remains true at two because the group being intersected is cyclic. The same divisor sum from the odd proof now applies using the reduction ratio, giving the common Hilbert–Schmidt input with a factor 2^ω_o and S-dependent constants.

## Other exact symmetric Weyl boundary phases

The same argument is uniform over boundary phases compatible with exact covariance, including dimension-dependent selections of such phases. To see this, start with the symmetric Weyl operators built from clock and shift whose Nth powers are exp(2πiθ₁) and exp(2πiθ₂). Their alias law is
  T_θ(v+Nk)=exp(2πi θ·k)(−1)^(det(v,k)+N k₁k₂) T_θ(v).
The Weyl product phase and adjoint are independent of θ. The map T_θ(v)↦T_θ(Sv) preserves precisely the aliases satisfying
  θ·(S−I)k + (N/2)[(Sk)₁(Sk)₂−k₁k₂] ∈ Z for all k∈Z².
Modulo two the quadratic bracket is linear in k because its polarization is the alternating determinant, which S preserves. For even N the bracket contributes an integer, and θ=0 works. At odd N a compatible phase always exists by solving the linear equation over R; S−I is invertible for a hyperbolic S. Doubling the condition gives 2θ(S−I) integral, so the denominator divides c=2|det(S−I)| uniformly in N and the chosen phase. The exact covariance then follows from the same matrix algebra automorphism argument.

Take r=ord_(2cN)S for this general symmetric lift. Every translated alias at that return has exponent integer and sign one. The ratio r/ord_N S is bounded by (2c)^4 since a matrix in the reduction kernel has at most 2c choices in each entry. For the remaining proof, the scalar-return time needs only to be an integer multiple of the order modulo N, with multiplier bounded in terms of S. The following norm estimates are uniform over the compatible phases. The existing periodic odd result is also available independently under its separate convention. No conclusion is assigned to boundary conditions for which the specified exact covariance fails.

## Independent audit and sharper Fourier weight

The following estimate yields the Fourier weight in the theorem. One can take ℒ¹ Fourier mass with one derivative, W₁,ₙ = Σ_(v≠0)|c_(v,N)| |v|, and require
  W₁,ₙ |τ_N| N^(3/2) [K(N) D#(N)]^(1/4) → 0.
Fixed odd bad-prime factors are absorbed in the constant depending on S.

Here is the short proof of the improvement. Use r₀=ord_N S and R for the actual signed scalar-return time. For the standard even phase R≤2r₀, and for each compatible symmetric phase R≤C_S r₀ by the reduction kernel argument. Prime powers retained in d|N increase their order by factors dividing their prime-power ratio, by binomial lifting. The omitted prime powers contribute the order at their product M, at most 3M: their odd local group orders are all even, and after dividing each by two they are at most the corresponding prime power. The order at modulus 2^a is at most 3⋅2^(a−1). Thus r₀/ord_d S≤3N/d and r₀≤3N. This replaces the reduction estimate with the extra K factor. For the two-adic affine proof one can additionally replace full norm-one lifting by lifting in the cyclic subgroup, with at most 2^e preimages per retained point from level a−e to a.

At any output and reference pair (S^i u,S^j v), count admissible multipliers modulo N. A given multiplier fixes the first time mod r₀, hence costs at most R/r₀ first times and then at most L_v=R/ℓ_v second times. Swap the roles for L_u. The trivial count gives m⋅min(L_u,L_v). The affine count then bounds output multiplicity by O_S(2^ω_o min(L_u,L_v) min(m,g)), where g=gcd(N,det(S^i u,S^j v)). For fixed i and d|N the cyclic homogeneous count gives at most 2(1+3D_uv(N/r₀)m/d) eligible j, with D_uv=gcd(det(u,v),det(u,Jv))>0. Multiply by φ(d) min(1,m/d) and sum. The term without m/d uses Σ φ(d) min(1,m/d)≤mD#, and the other uses Σ (φ(d)/d) min(1,m/d)≤D#. Thus the weighted pair sum is O(m²(1+D_uv N/r₀)D#). The adjugate and sharper reduction imply L_v≤C_S gcd(N,|Q(v)|). Consequently sqrt(min(L_u,L_v)(1+D_uv))≤C_S |u||v|, using |Q(v)|≤C_S|v|², D_uv≤C_S|u||v|, and min(|u|,|v|)≤sqrt(|u||v|). Cauchy–Schwarz at each output yields the block fourth-moment input and chronological commutator bound O_S(W₁,ₙ² m sqrt(2^ω_o (N/r₀)D#)). The linear bound follows from the same label repeat estimate and is O_S(W₁,ₙ sqrt(m)). With m running to R and 2^ω_o r₀≤C_S N K, the balanced trace parameters are a≪_S W₁,ₙ |τ|N^(3/2), z≪_S W₁,ₙ² τ²N³ sqrt(K D#).  [Pinned chronological proof](log_free_chronological_return_20261130.md) [Pinned totient weighting](totient_weighted_return_20261130.md)

For arbitrary fixed \(S\) and a compatible boundary phase, the return ratio has a finite upper bound depending only on \(S\). Use the [bounded modulated-count witness](dyadic_commutator_named_return_20261129.md#one-fixed-bounded-statistic-and-the-explicit-comparison) with a fixed frequency range covering that bound and a sufficiently large fixed window (the reference grid size grows only linearly with the window). Its deterministic expectation tends to at least one as the normalized scalar return tends to one, whereas the Sine₂ expectation can be made smaller than one half by the same exponential concentration and deficit estimate. The argument transfers to the odd periodic representation, which has the same modulus-\(N\) counting and a scalar return at its ordinary matrix order.

The [finite replay](../../computations/verification/all_dimensions_signed_weyl_replay.cjs) checks norm fibers, signed aliases, divisor reductions, label periods and mixed affine intersections at the tested sizes. It is not a proof of the asymptotic by sampling.

