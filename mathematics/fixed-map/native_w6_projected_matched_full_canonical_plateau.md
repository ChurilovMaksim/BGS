# Actual W6 triangularly reflected matched contribution to the full canonical high window

**Stable claim:** BGS-TRACE-1210

Theorem. On the original literal map and tower N=41^n, use the exact physical W6 primitive Fredholm factors verified in bgs_20261224_native_exact_w6_primitive_matched_determinant_ratio.md. In the exact finite self-inversive representation of the center-averaged determinant ratio, retain direct numerator coefficients j+k≤N and use reflection of both coefficients for j+k>N. Within each representation retain equal primitive monodromy multiplicities on the positive and negative sides. The resulting all-degree matched contribution to the canonical weighted statistic V_N=N^−2 Σ_{m≥1}w(m/N)|Tr U_N^m|² is
    V_N^{match}=N^−1 Σ_{m≥1} w(m/N)+O_w(N^−1) → 8/3,
for the actual canonical Lipschitz tent-squared w=16(1−4|t−1.5|)_+². More generally any fixed Lipschitz compact weight supported in [1+ε,B], ε>0, has limiting matched contribution ∫w. This evaluates an additive signed part of the actual literal statistic, not the total: the complement consists precisely of unmatched primitive multiplicity products in this selected finite representation, and remains unbounded in this argument. No physical independent marker averaging or coefficientwise projection of the previous close-offset error is assumed.

## 1. Exact reflection, and the weighted linear functional

Write D(z)=det(I−zU)=Σ_{j=0}^N c_jz^j. Unitarity gives c_j=c_N overline(c_{N−j}), |c_N|=1. In the exact physical center-averaged ratio
   ∫ D(Cz) overline(D(bar D z)) / [D(Az) overline(D(bar B z))] dθ/(2π), z=e^{iθ},
the bar notation means independent negative variables B,D, so the numerator term c_j overline(c_k) C^j D^k z^{j−k}. If j+k>N, replace both coefficients by the self-inversive expression, obtaining c_{N−k} overline(c_{N−j})(CD)^N (D^−1)^{N−k}(C^−1)^{N−j} with the same z^{j−k}. The phases c_N cancel exactly. The denominator series are unchanged. On the direct and reflected representations respectively, perform the exact coefficientwise equal-primitive-multiplicity selection on the ratio germ from the physical W6 product. This defines one particular matched subset; it is not claimed independent of representation.

Set x=AB, T=C/A, T'=D/B. In the matched germ, every monomial x^p T^r T'^s has p≥max(r,s), since numerator degrees cannot exceed total positive or negative marker degree p. Write H_N for the exact triangular direct plus reflected operation on such monomials:
  direct x^p T^r T'^s if r+s≤N;
  reflected x^{p+N−r−s}T^{N−s}T'^{N−r} if r+s<N;
sum the two when both conditions hold (indices r,s nonnegative). The reflection map follows by distributing (CD)^N and substituting C'=D^−1,D'=C^−1 into A^iB^j(C')^r(D')^s, with matching i+r=j+s=p. This reflection representation partitions the ORIGINAL output numerator coefficients into degrees sum ≤N or >N, without odd-dimensional seam omissions. In particular all reflected exponents in x are ≥p.

At T=T'=1, the mixed Euler derivatives T∂_T T'∂_{T'} of the full physical ratio yield Σ_{m≥1}x^m|Tr U^m|² (differentiate each numerator ratio then center-average). Evaluation of the finite matched representation first, then the same derivatives, defines its exact additive contribution. Denote the weighted normalized differentiated functional on any matched germ F by
  L_N F = N^−2 Σ_{m≥1} w(m/N)[x^m](T∂_T T'∂_{T'} H_N F)|_{T=T'=1}.
Everything coefficientwise finite as reflected clock ≥original. It suffices below to keep original x-degree ≤BN, since higher p cannot enter.

## 2. Exact coefficient response of the universal infinite kernel

Use R(x,T,T')=(1−xT)(1−xT')/[(1−x)(1−xTT')]. Equivalently
 R=1+Σ_{m≥1}x^m(1−T)(1−T') Σ_{j=0}^{m−1}(TT')^j .
Let Φ_N(p;r,s)=L_N(x^p T^r T'^s R), p,r,s≥0, p≥max(r,s). We prove
  |Φ_N(p;r,s)| ≤ C_w if r+s<N,
                ≤ C_w N if r+s=N,
                =0 if r+s>N,                             (A)
uniformly p≤BN. For p≤εN/2−2 (and N large), r+s≤2p<N if necessary choose p≤N/4 as well, the exact formula is
  Φ_N(p;r,s)=(N−r−s) W_0/N²,
  W_0=Σ_{m∈Z}w(m/N).                                      (B)

Here is a complete weighted seam calculation. Write W(z)=Σ_{m≥z} w(m/N) for integer z and set u=r+j,v=s+j. Each R row j has four monomials with displacements (a,b)∈{0,1}², signs (−1)^{a+b}, m≥j+1. An untruncated direct row contributes W(p+j+1) to N²Φ, because Σ_{a,b}(−1)^{a+b}(u+a)(v+b)=1. For an untruncated reflected row, let U=N−u,V=N−v,Z=p+N−r−s−j+1. Its exact total contribution, after summing m≥j+1 with reflected weight, is
 UV W(Z)−[(U−1)V+U(V−1)]W(Z−1)+(U−1)(V−1)W(Z−2)
 = W(Z−2)−(U+V)w((Z−2)/N)
       +UV[w((Z−2)/N)−w((Z−1)/N)].
For rows used below 0≤u,v≤N. Both full-row expressions O_w(N) by compact support and Lipschitz difference, regardless of p. The constant term R=1, with its possible direct and reflected images, contributes O_w(N²) to N²Φ.

Let H=N−r−s>0. If H=2L even, L≥1, include direct and reflected full rows j=0,…,L−1 as a reference sum (2L full rows). The direct j=L only keeps a=b=0 at q=r+s+2j=N; the reflected j=L−1 has OMITTED (a,b)=(1,1) exactly at that same total degree N. These two terms have identical derivative weight (r+L)(s+L) and identical clock p+m, because (N−r−L)(N−s−L)=(r+L)(s+L). Their m-ranges differ only at m=L: the direct extra starts m=L+1, the reflected omission starts m=L. Thus combined seam correction is exactly
 −(r+L)(s+L)w((p+L)/N).
If H=2L+1 odd, L≥0, both full rows j=0,…,L−1 are kept, and j=L retains direct terms a+b≤1, reflected term a=b=0 only. Now u+v=N−1, direct partial derivative −uv−N+1, reflected derivative (N−u)(N−v)=uv+N, reflected clock p+m+1. The total seam row is therefore
 Σ_{m≥L+1}{−(uv+N−1)w((p+m)/N)+(uv+N)w((p+m+1)/N)}
 = W(p+L+1)−(uv+N)w((p+L+1)/N).
Both seam corrections O_w(N²), while there are O(N) full rows. This proves the first bound of (A). If H=0, only direct j=0,a=b=0 survives besides the constant term, for all m≥1 (there is no matching negative seam partner). That row contributes rs W(p+1)=O_w(N³), giving the exceptional bound. H<0 all terms vanish.

For p small as in (B), every full-row threshold p+j+1 or Z−2,Z−1 is <(1+ε)N, so the tails W equal W_0 and all explicit w terms vanish. The same holds for the constant term clock p or p+N−r−s, and every seam boundary w term. Thus each full direct/reflected row gives W_0; even H has exactly H such rows and no seam correction; odd H has H−1 rows plus seam W_0. This proves (B). In particular Φ_N(0;0,0)=W_0/N exactly for all N sufficiently large. This is the finite CUE plateau, including all seam terms. It also agrees with the exact full finite reference Riemann–Siegel kernel 1+x(1−T)(1−T')(1−(xTT')^N)/[(1−x)(1−xTT')].

## 3. Uniform coefficient factorization of actual W6 matched error

Write the marker-matched physical product Z_match=∏_γ G_{γ,N}, as in the audited physical W6 note. Explicitly with period d,
  G_{γ,N}=Σ_{k≥0} x^{dk} P_{γ,k}(T^d) overline(P_{γ,k})(T'^d),
where P_{γ,k}(y) is the ξ^k coefficient of det(I−yξ T_γ)/det(I−ξ T_γ), and the bar conjugates coefficients only. The degree of P_{γ,k} is ≤k; P_{γ,0}=1 and P_{γ,k}(1)=0 for k≥1, since the ratio then is identically 1. Also P_{γ,1}(y)=(1−y)Tr T_γ. This gives support p≥max(r,s) and the exact identities G(x,1,T')=G(x,T,1)=1.

We claim the coefficient factorization
 Z_match/R=L_N^{light}(x,T,T') exp E_N^{heavy}(x,T,T'),
 E_N^{heavy}=Σ_{d≥d_0} η_{d,N} x^d(1−T^d)(1−T'^d),       (C)
with |η_{d,N}|≤CN^−2 exp(Cd/N²), and L_N^{light} uniformly bounded analytic on a fixed tridisk |x|,|T|,|T'|≤R_*>1 independent of N (large). Both factors retain support p≥max(r,s) coefficientwise and identities L(x,1,T')=L(x,T,1)=1. No near-offset assumption in (C).

Proof: audited physical W6 monodromy estimates give ||T_γ||≤.415^d, ||T_γ||_1≤C ρ_γ with ρ_γ=Λ_γ^−1/2 exp(Cd/N²), Λ_γ≥5^d, and Σ_{γ:d} dΛ_γ^−1≤C. For |T|≤R_* near1, Cauchy on |ξ|=c/(ρ_γ R_*^d) for small fixed c ensures both Fredholm log series absolutely bounded at a uniform constant, by ||T_γ||_1 and geometric operator powers (all |y|≤R_*^d). Hence |P_{γ,k}(T^d)|≤C(c^−1ρ_γ R_*^d)^k for k≥1. Thus for d large enough, uniformly on the tridisk,
  G_{γ,N}=1+x^d(1−T^d)(1−T'^d)|TrT_γ|² + O(ρ_γ^4 R_*^{6d}).
For large fixed d_0 this G−1 uniformly <1/2; its analytic log differs from the first-degree term by the same order. Summing errors over primitive γ converges uniformly and absolutely, since ρ_γ^4≤Λ_γ^−1·5^−d exp(C'd/N²) and R_* sufficiently close1. Finitely many d<d_0 factors are uniformly analytic and bounded on the tridisk without logging: ||T_γ||≤.415^d implies use |ξ|=(.7R_*)^−d, then |yξ| ||T_γ||≤(.415/.7)^d, uniform bounds of Fredholm logs using trace norm, and geometric convergence for the G sum if R_*³·.7²<1.

From the exact full same-geometric ramp and imprimitive subtraction in the prior physical note,
  Σ_{γ:d}|TrT_γ|²=1/d+e_{d,N},
  |e_{d,N}|≤C[θ^d/d+N^−1 d b^d+N^−2 exp(Cd/N²)], θ,b<1.
For d≥d_0 split e_{d,N}=ℓ_{d,N}+η_{d,N} with |ℓ|≤C(θ^d/d+N^−1 d b^d), |η|≤CN^−2 exp(Cd/N²), e.g. clip the real coefficient to the first permitted interval. The exponential of Σ_{d≥d_0} ℓ x^d(1−T^d)(1−T'^d) is uniformly analytic bounded on the tridisk further shrinking R_*>1 if necessary. Define L_N^{light} by multiplying this exponential, the exponential of summed large-d log errors, the finite small-d products G, and exp[−Σ_{d<d_0} x^d(1−T^d)(1−T'^d)/d]. This is precisely (C), since log R=Σ_d x^d(1−T^d)(1−T'^d)/d as a germ. Every ingredient vanishes in its exponent (or equals1 in products) at T=1 or T'=1; formal support p≥max(r,s) preserved by multiplication, analytic log and exp of series with zero constant term. This proves all claimed properties. In particular by Cauchy on a smaller fixed tridisk the light coefficients l_{p,r,s} have uniformly exponentially summable absolute values in p+r+s. For each p>0,
  Σ_s l_{p,r,s}=0 for every r, and Σ_r l_{p,r,s}=0 for every s;
and the x^0 coefficient of L is1.

## 4. Weighted projection error, including exceptional shell

For this section view all products modulo x^{⌊BN⌋+1}. This is legitimate by §1 reflection increasing clock. For a coefficient array F use its absolute ℓ¹ norm ||F|| and shell norm ||F||_q summing coefficients with r+s=q. From (C) the heavy series has norm O(N^−1) because O(N) values d≤BN each O(N^−2). For every q≥1, ||E_heavy||_q≤C_B N^−2, since each d contributes to positive shells only at q=d or q=2d (the q=0 terms do not satisfy this bound). Products are truncated with nonnegative p,r,s. For q≥1,
  ||(E_heavy^k)||_q≤k sup_{q'>0}||E_heavy||_{q'} ||E_heavy||^{k−1},
by choosing at least one positive-shell factor in each product and summing all other factors absolutely; its residual shell is determined. Therefore F=exp(E_heavy)−1 has norm O(N^−1), and every positive shell norm O(N^−2). Multiplication by the light factor gives ||L F||=O(N^−1) and
  ||L F||_N ≤ C N^−2 ||L|| + ||L||_N ||F||_0 = O(N^−2),
where ||L||_N≤C exp(−cN) from fixed analytic radius. By the uniform Φ bounds (A), the contribution of R L F to L_N is O(N^−1), INCLUDING the O(N) multiplier on shell N.

For the light factor alone, compare R L versus R. Use (B) for p≤c_ε N with any fixed small c_ε<min(ε/2,1/4). For every p>0 in that range, the Φ coefficient is linear in r+s, annihilating the light coefficients by the exact row/column zero sums in §3. At p=0 the factor is1. The entire remaining p>c_ε N light tail contributes O(N exp(−c'N)) by uniform Φ bounds (A) and exponential summability. We conclude
  L_N Z_match = L_N R + O_w(N^−1)
              = W_0/N + O_w(N^−1).
A compact Lipschitz Riemann sum gives W_0/N=∫w+O(N^−1). For the native w this equals 8/3. This projection argument is independent of and strictly stronger than applying the close-offset ratio bound before projection (which was invalid).

## 5. Precise scope and relation to sibling result

This is a coefficient-level, all-degree, exact finite-unitarity matched sector result for the literal quantum map, with the original phases and transverse W6 Fredholm factors. There is no change of model, coupling, average, or dimension subsequence. The subtraction defines a genuine additive signed unmatched remainder via the exact triangular representation:
  V_N=8/3 + V_N^{unmatched,triangle}+O(N^−1).
The remaining problem is V_N^{unmatched,triangle}→0 or a strictly nonzero limiting behavior. The matched sector is not a nonnegative summand of the full statistic, and can neither bound the full V_N nor establish BGS alone. It is nonetheless no longer a formal Gaussian approximation or an unprojected near-source diagonal ramp. Companion Annular's projected Abel theorem uses convergence at fixed t=e^−2a/N; this compact high-window proof is direct, so avoids any Laplace inversion or signed-measure tightness. Primary references and exact W6 source provenance as in prior physical factorization note. Request independent audit of coefficient reflection, all seam parity cases, analytic factorization and positive-shell bound. No repo edits.

## 6. Stronger exact reference coefficient identity and pointwise full matched ramp/plateau

Joint with the independent triangular calculation of Annular. Both the previous weighted theorem and its independent audits are retained; this is a stronger algebraic consequence. Denote by K_N^F(m) the unnormalized [x^m] mixed Euler derivative of H_N F at T=T'=1. For each monomial shift x^p T^r T'^s R, put D_0=N−r−s. Then the exact identity for every integer m≥0 is
 K_N^{x^p T^rT'^s R}(m)
 = rs·1_{m=p} + min((m−p)_+,D_0), if D_0≥1;
 = rs·1_{m≥p}, if D_0=0;
 = 0, if D_0<0.                                      (D)
This contains all seam cancellations coefficientwise, even for weights lacking regularity.

Proof. Expand R=1+Σ_{m_0≥1} x^{m_0} Σ_{n=0}^{m_0−1}(TT')^n(1−T)(1−T'). In a row n, choose a,b∈{0,1}, δ=a+b, sign (−1)^δ. The direct term is retained when 2n+δ≤D_0, derivative weight (r+n+a)(s+n+b), clock m=p+m_0≥p+n+1. The reflected term is retained when 2n+δ<D_0. Reindex it by n'=D_0−n−δ. Its derivative weight becomes exactly (r+n'+a)(s+n'+b), since reflected values are N−r−n−a=s+n'+b and N−s−n−b=r+n'+a. Its clock lower bound is m≥p+n'+1, and its new condition is 2n'+δ>D_0, n'≤D_0−δ (with n'≥0). Thus together the direct and reflected terms give one copy of every n between 0 and D_0−δ, subject to m≥p+n+1. For n≤D_0−2 the four signed weights sum to 1. At n=D_0−1, the three allowed terms δ≤1 sum to 1−P with P=(N−r)(N−s). At n=D_0, the sole δ=0 term is P. When m=p+D_0, the last included row is n=D_0−1, so there is an apparent deficit P; exactly then the reflected constant monomial contributes P and cancels it. The direct constant monomial gives rs·1_{m=p}. At m≥p+D_0+1 the final row P cancels the terminal deficit, with no reflected constant. D_0=1 follows by the same calculation with zero initial full rows; D_0=0 has only the direct constant and the unique direct n=0,a=b=0 row; D_0<0 no term survives. This proves (D).

Consequently for **every fixed B>0, uniformly integers 1≤m≤BN**, the actual triangularly reflected primitive-matched form factor satisfies
                K_N^{Z_match}(m)=min(m,N)+O_B(1).      (E)
In particular every bounded Riemann-integrable compactly supported weight on positive scaled clocks satisfies
 N^−2 Σ_{m≥1}w(m/N)K_N^{Z_match}(m) → ∫_0^∞ w(t)min(t,1)dt.
This covers both the CUE ramp and plateau as matched contributions, not merely the canonical support above1.

Proof of (E). Work again modulo x^{⌊BN⌋+1}. For the light factor coefficients l_{p,r,s}, each p has total sum 0 except p=0 coefficient1. Thus compare the term in (D) against min(m,N) under this sum. For D_0≥1, the min difference is bounded by p+r+s (elementary 1-Lipschitzness of truncated nonnegative min in each argument); the extra delta rs·1_{m=p} is bounded by p² since r,s≤p. If D_0≤0, the entire difference is bounded by N+rs≤r+s+p². Absolute light coefficient exponential summability yields O(1) uniformly m. The heavy F=exp E−1 has total norm O(N^−1) and positive (r+s)-shell norms O(N^−2), as above. It also has **every positive x-degree shell norm O(N^−2)**, by exactly the same one-positive-factor convolution proof: E has coefficient norm O(N^−2) at any fixed degree p=d≤BN, no constant p=0. After multiplication by L, the total norm is O(N^−1), exceptional (r+s)=N shell O(N^−2), and each x-degree p=m>0 shell O(N^−2) (use sup positive x-shell of F times ||L||; p=0 coefficient F zero). In (D), ordinary min term ≤N costs O(1); exceptional r+s=N product rs≤N² costs O(1) by its shell bound; the isolated rs·1_{p=m} term ≤N² costs O(1) by the x-degree shell bound. This proves (E). Integrating against the fixed weight over O(N) clocks incurs O(N^−1) weighted error. The exact unshifted reference in (D) is min(m,N), proving the limit.

Independent dual audits of §§1–5: Annular PASS and Native spectral PASS, including exact phase reflection, Lipschitz weighted seam calculations and tridisk/coefficient exceptional shell control. The new exact identity (D) was derived independently by Annular and checked here; pointwise strengthening (E) independently reviewed. Scope remains selected matched part of actual finite representation, not actual full BGS.
