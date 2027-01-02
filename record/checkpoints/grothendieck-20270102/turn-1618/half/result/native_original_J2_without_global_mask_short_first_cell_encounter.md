# Original native J₂ localized to a short first-cell/first-hit encounter WITHOUT a global orbit mask

**New central signed localization.** Fix the literal odd zero-twist model and proportional clock m∈[AN,BN]. Let δ_N tend to zero at the explicit fourth/fifth-log radius of f0f0c22a; choose r=δ/20 and a uniform mesh, M=O(δ^-2). Take enlarged analytic bumps g_i as in 40d38fdd: real [0,1], within E_N=Ce^−cNlog²N of one on radius5r, ≤E_N on exterior radius9r, uniform shrinking-strip fixed Fourier moments. Let β_N=(logN)^−o(1) be the explicit conservative moving-hole direct FUP exponent (different from root coefficient β_m(x)), ℓ=ceil(A_Nβ_N^-1 logN), A_N=logloglogN→∞. All asymptotics below are uniform in proportional clocks. The entire native original distinct-geometric signed J₂ can be written, to o(1), as local marked encounter sums with every actual chronological mark within signed dates |t|<ℓ=(logN)^(1+o(1)) of the physical witness on each shore, and with NO globally imposed cyclic occupation weight, no inverse witness count, no repeated random alignment law. This improves the masked local-grid Palm bridge 3480e014/2bf01360. The remaining signed local value is not evaluated.

## 1. Direct signed deletion of no-common-cell in two FIXED short windows
Take I={0,...,ℓ−1}; ℓ<m for large N. Define
    B_i(x)=∏_(t∈I)(1−g_i(F^t x)),  A_i(x)=1−B_i(x),
    D(x,y)=∏_(i=1)^M(1−A_i(x)A_i(y)).
These real exact path scalars lie in [0,1]. They are not cyclically invariant, and do not need to be. Expand
    D=∏_i[B_i(x)+B_i(y)−B_i(x)B_i(y)].
There are exactly 3^M terms with signs ±1, each a product of one actual chronological mark per shore on the fixed short interval I:
    ∏_(t∈I) ∏_(i∈J_x)(1−g_i(F^t x))
      ×∏_(t∈I) ∏_(i∈J_y)(1−g_i(F^t y)),
where J_x∪J_y is the entire mesh, so at least one shore is nonempty. The factors' strip Fourier budgets are uniform over all subsets by ef6d1d7f §2. Every nonempty subset mark is deep O(E_N) on the buffered interior of one chosen moving hole. By f0f0 §4 direct damped corrected operator estimate its consecutive ℓ active dates have norm ≤C N^(β_N/8) exp(−cβ_N ℓ). Reserve one trace-class unmarked end step outside I (legal since ℓ<m−1), norm O(N) for the actual fixed analytic digits. The remaining unmarked stretch length m−ℓ−1 has norm ≤C_B by TRACE1521(1), as in the maintained native_logarithmic_arc_recurrence_bounded_palm_interference.md. The entire corrected trace on that shore is ≤C N^(1+β_N/8) exp(−cβ_Nℓ); exact ratio Wiener removal and vertical determinant error are as f794 §4, uniform in all deck modes. The other shore, if unmarked, has exact O_B(N) cap; if marked, same bound. Each product term of the COMPLETE signed pair factors exactly, not a sum over fixed opposite roots. Thus
    |Σ_(x,y) β_m(x) conjugate β_m(y) D(x,y)|
       ≤ C N^(2+β_N/4) 3^M exp(−cβ_N ℓ) + O(3^M poly(N)e^−c'm)
       = O(N^−P) for every fixed P>0.
Indeed β_Nℓ≥A_N log N, M=(log N)^o(1). Uniformity in independently chosen fixed deck characters also follows, but rerooting below is for the unmarked original pair. No approximation in the algebra or truncation of physical roots; repetitions included. In particular the entire original signed pair is retained by 1−D, a scalar probing ONLY two fixed near-logarithmic windows, with no global W.

## 2. Positive diagonal and actual radical
For any one mesh center i_0, let bad(x) indicate no actual visits to its radius-2r inner cell during I. On the complement B_i0(x)≤E_N. The moving positive Gibbs estimate of 3480e014 §§1–2 (single window, no partition union needed) gives Σ_x |β_m(x)|² bad(x)=O(N^−P) for every fixed P>0. For two roots of the same geometric orbit x~y, whenever both are good,
    D(x,y) ≤ 1−A_i0(x)A_i0(y) ≤2E_N.
For arbitrary roots the bound D≤1 holds. The literal cyclic invariance of β and exact same-orbit multiplicities d(x)≤m therefore yield
    Σ_(x~y) β_x conjugate β_y D(x,y)
      ≤2E_N Σ_x d(x)|β_x|² + 2Σ_x d(x)|β_x|² bad(x) = O(N^−P)
for each fixed P after increasing the input exponent. This uses a positive squared-root estimate, not the signed full-pair deletion to infer diagonal retention. The original radical source bd9a9561 (5),(6),(11) bounds the actual nonzero bare-displacement radical distinct-geometric absolute subtotal by CN²e^−c_tau m/log(2N) at N=41^n; all weights here are [0,1], so removing that subtotal in aggregate BEFORE independent reroot remains valid. The geometric diagonal retains +4 in V_N. Hence for J_{2,N}=N^−2 Σ_m w(m/N) Σ_(x not~y, bare(y)−bare(x) notin K_N) β_x conjugate β_y,
    J_{2,N}=N^−2 Σ_m w(m/N) Σ_(x not~y) β_x conjugate β_y (1−D(x,y))+o(1),
with literal w(t)=16(1−4|t−3/2|)_+². No noninvariant radical label is left in the coming reroot.

## 3. Exact first-cell followed by first-hit disintegration
Order the M cells once arbitrarily, and use two exact scalar telescope identities:
    1−D(x,y)=Σ_(i=1)^M A_i(x) A_i(y) ∏_(j<i)(1−A_j(x)A_j(y)),
    A_i(x)=Σ_(a=0)^(ℓ−1) g_i(F^a x) ∏_(s=0)^(a−1)(1−g_i(F^s x)).
All factors are real in [0,1]. There is NO probability assumption about the orbit. Substitute the second identity on both shores in the first. Independently reroot each fixed (a,b) term by x'=F^a x, y'=F^b y. This is a bijection on actual geometric roots including repeats, preserves unmarked β_x and x not~y, and makes the witness g_i(x')g_i(y'). For shifted windows define
    I_a={−a,...,ℓ−1−a}, B_j^a(x)=∏_(t∈I_a)(1−g_j(F^t x)), A_j^a=1−B_j^a.
The exact weight on rerooted roots is
    L_N(x,y)=Σ_i g_i(x)g_i(y) Σ_(a,b=0)^(ℓ−1)
         [∏_(t=−a)^−1(1−g_i(F^t x))]
         [∏_(u=−b)^−1(1−g_i(F^u y))]
         ×∏_(j<i)(1−A_j^a(x) A_j^b(y)).
All scalar factors are literal. 0≤L_N≤Mℓ² pointwise. Every mark is at a chronological date in I_a or I_b respectively, length ℓ and |t|<ℓ, with witness date0; no residual global W. If d(x,y)≥δ=20r, for every cell at least one g_i endpoint is exterior to radius9r, hence L_N≤Mℓ² E_N. Its exact hard patch outside d(x,y)<δ incurs O(Mℓ² E_N exp(Cm))=O(e^−c'Nlog²N) on the complete raw absolute pair mass. Thus the original exact central target has representation
    J_{2,N}=N^−2 Σ_m w(m/N) Σ_(x not~y, d(x,y)<δ_N) β_m(x) conjugate β_m(y) L_N(x,y)+o(1).
V_N=4+J_{2,N}+o(1), and the still-open value is J_{2,N}→−4/3.

The factor ∏_(j<i)(1−A_j^aA_j^b) may itself be expanded into ≤3^M separable actual chronological words over the TWO SHORT shifted windows, since 1−A_j^aA_j^b=B_j^a+B_j^b−B_j^aB_j^b. All individual-time mark products have uniform analytic Fourier moments by the near-unit/finite Leibniz argument; collapsing the whole ℓ-step word into a single base symbol would not have those bounds. The expansion permits signed transfer at the full-root level but does not permit unsigned summation over the other shore's root count or arbitrary asynchronous quantum composition. Nor is the first-cell telescope a proof of local phase cancellation. Its gain is a direct local-window, reciprocal-free, globally unmasked identity of the genuine original J₂. No full BGS/Sine₂ theorem or sign/limit of the surviving local sum is claimed.
