# The Pell return obstruction at even dimensions

For the fixed Pell matrix \(S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\) and a real Weyl symbol of finite weighted mass
\[
 W=\sum_{v\ne0}|a_v|\,|v|^{3/2}\sqrt{1+\log(2+|v|)},
\]
let \(U_N=e^{iN\tau_N A_N}M_N\). At even \(N=2^a n\) (\(n\) odd) use the **signed** Weyl system below and its exactly covariant lift. Along any such sequence tending to infinity, the uniform-origin spectrum is not weakly Sine₂ if
\[
 W|\tau_N|N^{3/2}K(n)^{1/2}d(N)^{1/4}\to0,qquad
 K(n)=\prod_{p\mid n}(1+1/p).
\]
Together with the [odd theorem](log_free_all_odd_toral_maps_20261130.md) this excludes weak Sine₂ for the Pell map along any sequence of dimensions when \(\tau_N=O(N^{-3/2-\varepsilon})\), for fixed \(\varepsilon>0\). There is no asymptotic claim at fixed nonzero coupling, nor a statement about even dimensions for general matrices.

## Signed Weyl system and the doubled modulus

Choose \(ZX=e^{2\pi i/N}XZ\) and \(T(u,v)=e^{-\pi iuv/N}Z^uX^v\) in the standard irreducible clock and shift representation. For integer labels \(v,k\), the product law has phase \(e^{\pi i\det(v,w)/N}\), and
\[
 T(v+Nk)=(-1)^{\det(v,k)}T(v)
\]
because \(N\) is even. Labels in one full residue system modulo \(N\) form an orthonormal basis of matrices in normalized Hilbert–Schmidt norm. The rule \(T(v)\mapsto T(Sv)\) respects the signed aliases, the product and the adjoint because \(S\) preserves determinants. It is therefore a matrix *-automorphism, so an exactly covariant unitary exists, unique up to a common scalar. Ordinary orthogonality is modulo \(N\), while the scalar return uses the period modulo \(2N\).

For S=[[3,4],[2,3]], J=(S−3I)/2=[[0,2],[1,0]], J²=2I. Write r=ord_(2N)(S) and R=r/N; r is a multiple of the matrix order modulo N. For N=2^a n with n odd, ord_(2^(a+1))(S)=2^a. Proof: S²−I has exact entrywise content valuation 2; if X=I+2^k C with k≥2 and some odd entry of C, then X²−I=2^(k+1)(C+2^(k−1)C²) has valuation k+1. The mod-2 order is one and mod-4 order two, so this proves the exact powers by induction; binomial exponentiation proves identities lift by at most factor two at each step. Hence r≤2^a r_n, where r_n=ord_n(S), and R≤4/3 (also when n=1). Moreover r/ord_N(S)≤2. Exact covariance and T(v+2Nk)=T(v) give M_N^r scalar.

## The affine count at the prime 2

The [odd-primary affine estimates](dyadic_commutator_named_return_20261129.md#affine-intersections-and-output-multiplicity) remain unchanged. At 2^a, preserve Q and divide the factor 2 by reducing the affine line to modulus 2^(a−1), not by treating 2 as a unit. Set H=a−1 and b=−2 det(x,y), c=Bform(w,x). If b≡0 mod 2^H, then v2(det)≥a−2 and the full norm-one group modulo 2^a has ≤4·2^a points, at most 16 gcd(2^a,det), including a=1. This coarse group count follows from at most four roots of A²=1+2B² modulo 2^a; for a≤2 it is obvious, for a≥3 divide by a fixed odd root and count u²=1 from consecutive even u−1,u+1, one of which has valuation exactly 1.

Otherwise remove e=min(v2(b),v2(c)), use m=H−e≥1 and the primitive representation (1+b0 z,−c0 z) modulo 2^m, with v=v2(b0)<m. Its norm imposes z(2b0+qz)=0 with q=b0²−2c0². It has at most 2^(v+2) roots: if v+1≥m trivial; otherwise let u=v+1 and j=v2(q). If j>u, the second factor has exact valuation u and the count is 2^u. If j≤u, remove 2^j; modulo 2^(m−j) the normalized two factors differ after multiplication by a unit by a constant of valuation u−j. The product condition forces one of the two factors to vanish modulo 2^(m−u). Each of those two classes has at most 2^(u−j) solutions before lifting and at most 2^u after lifting. Each reduced pair admits at most 4·2^(a−m) lifts to a norm-one pair mod 2^a, choosing B and again using the unit-square bound. This gives ≤2^(v+e+5)=64 gcd(2^a,det) since v+e=v2(b)=1+v2(det). Faithfulness here follows directly from the entries of A+B J. Thus the CRT output-multiplicity bound costs only a fixed factor at 2 (64 suffices).

## Lag classes and the norm estimates

For a lag divisor d|N use the same primitive homogeneous equation with J and D_uv. Across all primes the primitive line is free and any norm-one point is a generator, so comparisons in the cyclic S-group still have ≤2 solutions, even though the entire ambient scalar unit ring can have more square roots of one. The reduction ratio r/r_d is at most 2 K(n) N/d: the odd factor uses the standard local kernels, and the 2-part uses the exact formula ord_(2^k) S=2^(k−1) for k≥1 with order at 2⁰ also one. Lift of all factors bounds the ratio of lcms by the product of local ratios. The label-period bound follows as in the odd proof via [v,Jv] and the adjugate, with factor ≤2 from r/ord_N and at most g K(g_odd) from reduction below N, g=gcd(N,|det(v,Jv)|). Signs from repeated or aliased Weyl terms can only reduce the absolute orbit sums and fixed-output moment majorants; use the triangle bound. At most r/ell_v visits per fixed residue, with ell_v|ord_N(S)|r. The scalar zero residue modes can be removed, preserving the phase-invariant local law.

Substitute these counts into the [odd chronological proof](log_free_all_odd_toral_maps_20261130.md#lag-classes-fourth-moment-and-chronological-return): keep 2^omega(n) times a fixed 64 factor, r/N≤2^(1−omega(n))K(n) for n>1 (also ≤2 for n=1), and use d(N) for the divisor sum. The resulting normalized return estimates give the same qualitative shrinking threshold |τ_N|N^(3/2)K(n)^(1/2)d(N)^(1/4)→0 for even sizes with the same weighted smooth-symbol mass convention as the odd general theorem (fixed S). On a two-power sequence this is o(N^(-3/2)(log N)^(-1/4)). The standard bounded modulated witness applies because r/N≤4/3.

For clarity, the arithmetic substitution gives \(a\ll_S W|N\tau_N|\sqrt r\) and \(z\ll_S W^2|N\tau_N|^2N K(n)\sqrt{d(N)}\) in the chronological trace bound. Indeed the modified fourth-moment prefactor for a subblock of length \(m\) is \(O_S(W^2m\sqrt{2^{\omega(n)}K(n)(N/r)d(N)})\); multiplying by \(r/m\) uses \(2^{\omega(n)}r/N\le 2K(n)\). Thus both inputs vanish. The odd and even arguments use the same bounded separating statistic and uniform upper bound for the period ratio, so a mixture of parities cannot restore the weak limit.

The [integer replay](../../computations/verification/even_pell_signed_weyl_replay.cjs) checks 43,690 affine coefficient cases at powers of two, exact two-primary orders through the tested exponent range, 845 divisor-kernel cases, 39,600 label periods, and 12,400 signed alias and product comparisons. It does not compute eigenphases or prove the asymptotic by sampling.

