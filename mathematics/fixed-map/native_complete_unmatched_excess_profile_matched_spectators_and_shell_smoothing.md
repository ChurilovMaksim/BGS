# Complete primitive unmatched excess-profile fibers: all matched spectators and exact degree-shell averaging

**Scope.** Actual literal W6 finite primitive Fredholm ratio at the canonical high window, and the same once-counted balanced return-free chart libraries of 4c3a8f05 and 57ab4462. Complete each chosen first-occurrence unmatched primitive target collection with **all** equal-multiplicity matched primitive spectators, including extra common multiplicities on its own target names. This is a genuine additive selection in the actual finite reflected representation. We prove an exact universal-ramp convolution with absolute o(1) total error for slow chart libraries; do not claim its residual tends to zero.

## 1. Exact excess profile and full matched product

For each true primitive name γ of period d, write P_{γ,j}(Y)=[ξ^j] det(I−Yξ Tγ)/det(I−ξ Tγ), as TRACE1210 §3, and define the matched local factor

    Gγ=Σ_(j≥0) x^(dj) P_{γ,j}(T^d) conj P_{γ,j}(T'^d),    Zmatch=Πγ Gγ.

Bars conjugate coefficients, not formal variables. Consider an ordered disjoint pair of finite sets of primitive names E_+,E_- with each target period≥d_* and equal total periods p=Σ_+d=Σ_-d, as in the actual balanced geometric library. Fix its entire primitive **excess profile** eγ: +1 on E_+, −1 on E_-, zero elsewhere. Exact coefficient selection in the original full primitive ratio (before the finite triangle) gives

    x^p Π_(γ∈E_+) Hγ,+ Π_(γ∈E_−) Hγ,− Π_(γ∉E) Gγ,          (1)
    Hγ,+=Σ_(j≥0) x^(dj) P_{γ,j+1}(T^d) conj P_{γ,j}(T'^d),
    Hγ,−=Σ_(j≥0) x^(dj) P_{γ,j}(T^d) conj P_{γ,j+1}(T'^d).

This follows by writing original nonnegative positive/negative multiplicities j_+,j_- at every primitive name, solving their difference exactly, and collecting common clock x=AB with both total powers equal. Thus common spectators on arbitrary names, including unmatched own names, are fully retained. Extra common multiplicities do NOT alter the excess profile. By intrinsic cut recovery of the previous balanced-source proof, each chosen ordered excess profile is uniquely recovered by its target collections, with exactly k! label multiplicity. Distinct libraries/charts/durations cannot overlap as profiles. In particular selection (1) is intrinsic to the chosen finite coefficient representation, not an arbitrary independent marker average or determinant self-inversion.

For large d the exact trace-norm monodromy estimates used in TRACE1210 give `||P_{γ,j}(T^d)||_coeff ≤ C (C'ρ_γ)^j`, with ρ_γ=Λγ^-1/2 exp(Cd/N²). This follows by Cauchy in ξ for |Y|≤2, radius c/ργ, and summing the polynomial Y-coefficients by geometric coefficient estimates on radius 2. The substitution Y=T^d preserves coefficient norm. Ground lower bound |Tr Tγ|≥c ργ for d≫√N follows from uniform exact W6 rank-one relative error and |p_h−p0|≤C/N² (up to changing the positive comparison constant for d≤BN). Hence

    ||Gγ−1||_1 ≤C ργ²,
    ||Hγ,+−Pγ,1(T^d)Gγ||_1 ≤C ργ³,
    ||Hγ,−−conj Pγ,1(T'^d)Gγ||_1 ≤C ργ³.                   (2)

Use all formal nonnegative clocks, or truncate x≤BN; the bounds hold in either coefficient algebra. The factors ργ are exponentially small in d. For all d≤BN, the actual exact zero-pressure TRACE1249 lifted to true primitive periods gives

    Σ_(γ:d)|Tr Tγ|²=1/d+O(e^−cd).                          (3)

Indeed the rooted periodic squared sum is 1+O(e^−cd) by exact W6 relative remainder and uniform pressure zero. For proper repeats with least period e|d, e≤d/2, the positive rooted ground weight at d is exp[(d/e)S_ep_h] up to uniform bounded factor; Λ_e≥5^e and Σ_(root e) Λ_e^-1=O(1). Since d/e−1≥1, the extra weight ≤C exp(−c(d−e)); any O(d/N²) factor is absorbed in its exponent. Summing all e≤d/2 and dividing by d proves (3). All-period comparison follows by the same uniform small-h bounds even for d>BN: extra exp(Cd/N²) absorbed, pressure exactly zero; only d≥d0 fixed is needed.

Consequently the exact TRACE1210 factorization has no heavy term:

    Zmatch=R L_N,
    R=(1−xT)(1−xT')/[(1−x)(1−xTT')],                       (4)

where L_N is uniformly bounded analytic on a fixed tridisk radius>1. To see it explicitly follow TRACE1210 §3: use (3) instead of its old approximate-pressure e_{d,N}, so the first-degree correction Σ_d (Σγ|TrTγ|²−1/d)x^d(1−T^d)(1−T'^d) is itself exponentially summable on a fixed larger radius. Every higher primitive term is likewise exponentially summable by ‖Pγ,j‖ estimate and Σ_(γ:d) dΛγ^-1=O(1). Treat finitely many short factors analytically without logging, as there. Hence the exact light coefficients have support p≥max(a,b), L_N(x,1,T')=L_N(x,T,1)=1, and uniform exponential absolute coefficient decay (already TRACE1210 §3). Also the truncated absolute norm of Zmatch is polynomial in N: ‖R‖_{≤BN}≤C N² and ‖L_N‖_1≤C.

At each profile (1), replacing Hγ,± by its leading factor times Gγ costs at most C^k e^−c d_* times the product of true leading target trace moduli after taking coefficients absolutely, by (2), and multiplying all other factors costs polynomial N by (4). One may obtain the same with a factor (CN)^C via removing the long target Gγ from the full product using ‖(Gγ)^−1‖≤2. Over the complete actual chosen library, the sum of absolute first-occurrence coefficients is at most N^C exp(C k logN) by the positive inverse unstable weights and finite source schedule entropy from 57ab4462. Thus total error remains exponentially small for k≤N^(1/3), d_*≫√N. The physical triangular response per monomial normalized by N² is uniformly bounded, all p≤BN; hence the complete signed selection (1) equals the raw first-occurrence germ F of chosen unmatched target collections times the exact Zmatch, up to exp(−c√N) at the canonical statistic. There is NO need to invert an individually marked determinant or assume the geometry library closed under conjugate-reflection.

## 2. Exact universal response and exceptional shell

For each raw monomial x^p T^a T'^b, TRACE1210(D) gives its exact output mixed derivative after completing with R, equal to

    a b 1_(m=p) + min((m−p)_+,N−a−b),   a+b<N;
    a b 1_(m≥p),                       a+b=N;
    0,                                 a+b>N.                (5)

The full light L_N in (4) convolves this response by its own shifts (l,u,v), with p+l,a+u,b+v. There is NO approximate seam replacement; the exceptional shell a+b+u+v=N remains exact, including parity. Under the normalized canonical weighted functional, ordinary response in (5) costs ≤C, exceptional shell ≤CN, uniformly. A naïve global coefficient bound losing a factor N for every input is false economy; below use actual duration composition counts to retain only the correct shell.

## 3. Exact duration count controls the exceptional shell even for true local quantum source corrections

Fix k≥3, m0/N∈[5/4,7/4], d_i=L+ℓ_i, ℓ_i≥0, Σℓ_i=s, with L=ceil[(1−ε)m0/k], s=ε m0+O(k). Use ε=R^-γ, R=loglog N and k≤A R² (same range as the prior signed charts, or narrower). In particular s≍ε N≫k. Fix numerator-selected subsets A,B of the k source labels. Their degrees are a=Σ_A d_i, b=Σ_B d_i. Let c_i=1_A(i)+1_B(i)∈{0,1,2}; a+b=L Σc_i+Σc_i ℓ_i. Fix light shift u+v=q≥0 with q≤C log N. If the c_i are constant, their sum gives 0,m0,2m0, none equal to N−q in the input band for all sufficiently large N. If not, choose i,j with distinct c_i,c_j. Fix the remaining k−2 nonnegative integers of total ≤s; the two equations for ℓ_i,ℓ_j have a unique real solution, hence at most one admissible integer pair. Consequently

    # {ℓ: Σℓ=s, Σ c_i(L+ℓ_i)=N−q} ≤ binom(s+k−2,k−2),
    ratio to all durations binom(s+k−1,k−1) ≤ (k−1)/(s+k−1).  (6)

This is exact without coprimality hypotheses or assuming generic durations. Parity is retained (6 includes a zero count on impossible parity). Light coefficient tail with q>C log N can be made smaller than any chosen N^-D by exponential summability. Thus replacing the uniform ordinary response bound C by exceptional bound CN on its actual duration shell increases the average absolute bound by at most C k/ε, not N.

Crucially all actual local connector integrals from 57ab4462 are **independent of d_i** (including retained common source density R_N), up to exp-small geometry/transfer errors. Therefore the exact duration count may be used for their actual signed coefficient envelope, even before a hook transform. Likewise when dropping the common local R_N, the error is bounded uniformly per marker by C k N^-3/2 times absolute envelope, and (6) still controls the entire exceptional response; the error does not have to be assumed sign-independent of d_i, just uniformly bounded. Earlier corrected raw small-chart absolute throughput per chart is N^o(1), from the exact factorial counts and area Δ=R/√N. Multiply by k/ε=N^o(1) from actual shell frequency and ‖L_N‖_1≤C. With ≤CN charts, replacing Π_i R_N by 1 incurs N^(−1/2+o(1))=o(1) globally, EVEN with the full matched spectator completion. Same finite cylinder/physical geometry errors remain exponential after the full schedule entropy. Thus the literal completed balanced excess-profile selection is given, to absolute o(1) globally, by the explicit continuum variable-duration hook germ (4c3a8f05 §2, now with actual quantum K_h (3) of 57ab4462) times the exact R L_N, then response (5). This strengthens the earlier raw relative representation cancellation and keeps every matched spectator, with an absolute error that does not conceal the canonical target.

No shell is simply thrown away. In particular if A=B, a+b is even, so N odd kills the bare shell; however light shifts q odd can create the shell. A uniform estimate replacing L_N by 1 requires controlling this actual residual parity. For A≠B, the c_i=1 class can create unit lattice span but a higher finite difference estimate, not merely (6), is needed for additional signed light cancellation. The remaining explicit signed continuum completed fiber may be nonzero; its absolute asymptotic and the full generic unmatched complement are **open**.

## 4. Second finite differences localize the actual light correction to masks with ≤1 odd-duration label

The first-occurrence germ after dropping R_N is now the exact duration-independent connector polynomial (4c3a8f05); no source dependence on durations survives in its coefficients. By the exact fermionic sign exchange there, only masks with |A\B|≤1, |B\A|≤1 survive. In particular the odd-weight class {i:c_i=1} has size at most two. We prove that the *entire* light-factor contribution L_N−1 on masks with two such labels is absolutely o(1) globally, including the exceptional shell. The same proof works with ≥2 odd labels if some other representation supplied them. All small fixed k may be kept separate; choose k≥k_min sufficiently large fixed below. No signed cancellation estimate for the actual light factor on masks with zero or one odd label is claimed.

Write Q(ℓ)=Σ c_i d_i, a(ℓ)=Σ_A d_i, b(ℓ)=Σ_B d_i. Let E denote uniform average over ℓ_i≥0, Σℓ_i=s. We first give precise finite difference bounds, all uniform for integer u,v≤C log N and any light clock shift l≤C log N; shifts exceeding that have superpolynomial light coefficient tail. A shell Q=N−u−v (or neighbor within O(log N)) can meet this duration domain only if Σ c_i/k∈[c_0,1−c_0] for a fixed positive c_0 when N large: Q=L Σc_i+O(s), L≈m0/k and m0/N∈[1.25,1.75], ε→0. This forces at least c k indices with c_i=0 and at least c k nonzero indices. The statement remains true on the domains translated by finitely many unit vectors used below, which only widen the possible Q by O(1). Choose k_min large so these two classes each contain at least four indices. In the case of two or more odd labels, choose disjoint pairs (i_1,j_1),(i_2,j_2) with c_(iν)=1,c_(jν)=0. Let t_ν=e_(iν)−e_(jν). Then Q(ℓ+tν)=Q(ℓ)+1 and total ℓ unchanged. The two pairs have disjoint support. A sum on a true shell after fixing r=0,1,2 distinct coordinates to any of the bounded integers arising in these translations has normalized count bounded by

    C (k/s)^(r+1).                                          (7)

Indeed after fixing these at most two coordinates, there are still two remaining distinct c values (many zeros and nonzeros remain); fix all but two remaining coordinates and use the same unique linear solve as (6), and count at most binom(s+C+k−r−2,k−r−2) free choices, divided by binom(s+k−1,k−1). Here C is fixed; the binomial ratio bound follows by successive factorial cancellation and (1+C/s)^k=O(1). Coordinates allowed −1 or 0 from translated domains change total by bounded integers only.

### Exceptional shell

For fixed l, the shell component of the normalized weighted response is

    B_l(u,v)=N^-2 W(p+l) E[(a+u)(b+v) 1_(Q+u+v=N)],           (8)
    W(z)=Σ_(m≥z) w(m/N),  W(z)=O(N).

Let ∆_u,∆_v denote unit forward differences. Align the four shells in ∆_u∆_v B by reindexing ℓ to a common integer vector on Σℓ=s and common Q=N−u−v, using translations −t_1 and −t_2 for the shifted u and v terms respectively. Extend every summand by the indicator of the original nonnegative composition domain. Under these reindexings a,b are affine functions, each shift changes them by O(1), so the polynomial (a+u)(b+v) has sup O(N²), first difference O(N), mixed second difference O(1). The domain indicator factors over coordinates, and each of the two translations changes only its own pair. Consequently a single domain difference is supported on one pair's boundary (a union of O(1) coordinate hyperplanes with coordinate value in {−1,0,1}) and their mixed difference on intersections of two DIFFERENT coordinate hyperplanes. The product rule for finite differences, (7), and W=O(N) give

    |∆_u∆_v B_l| ≤ C[N(k/s)^3+(k/s)^2+(k/s)/N].               (9)

No analytic smoothing of an equality shell, no parity averaging, and no use of equidistribution of durations is involved; these are finite integer bijections of all allowed compositions.

### Ordinary direct term and ramp

For the ordinary term ab δ_(m=p) of (5), shifted response has normalized value

    D_l(u,v)=N^-2 w((p+l)/N) E[(a+u)(b+v) 1_(Q+u+v<N)].

Its mixed difference splits by the elementary discrete product rule into the mixed difference of the polynomial times an ordinary indicator, first differences of the polynomial times a shell indicator, and the difference of two neighboring shell sums weighted by the polynomial. The latter difference can use a SINGLE composition translation t_1, exactly as above, with boundary count O((k/s)^2) and first polynomial difference O(N). Thus

    |∆_u∆_v D_l| ≤ C[N^-2+(k/s)/N+(k/s)^2].                    (10)

For the ramp term define

    g_l(D)=N^-2 Σ_m w(m/N) min((m−p−l)_+,D_+),

so ordinary ramp response is g_l(N−Q−u−v), including zero on the shell and above. For D≠0 the discrete second difference of g_l (through three successive integers not straddling zero) costs O(1/N²): each newly saturated integer clock alters the first difference by at most one w/N². At the single kink straddling zero it costs O(1/N), since the first positive difference is W(p+l+1)/N². Averaging this exceptional location using (6), with the constant-c cases impossible, gives

    |∆_u∆_v E g_l(N−Q−u−v)|≤C[N^-2+(k/s)/N].                (11)

If no relevant shell meets a duration domain, the above mixed differences only use the polynomial ordinary indicator and the smooth ramp bound; thus all estimates also apply without the nonconstant-c requirement in that case.

Finally for l>0 the light coefficients l_(l,u,v) of TRACE1210 satisfy zero row and column sums at each l. Therefore their weighted response sum equals the sum against the rectangular mixed difference R_l(u,v)−R_l(u,0)−R_l(0,v)+R_l(0,0), where R_l is the total averaged (8)+(10)+(11). This rectangular difference is bounded by u v times the supremum of the adjacent mixed differences estimated above. Uniform exponential summability of |l|uv, including all l, and s≍εN give the total response norm per fixed coefficient mask

    C N^-2[1+(k/ε)+(k/ε)^2+(k/ε)^3]=N^-2+o(1)               (12)

for the slow chart range. The truncation at C log N is harmless: the light tail times the universal O(N) shell response and the global absolute coefficient throughput is smaller than any required N^-D by choosing C large. Summing all such masks, compositions, clocks and charts using the exact absolute envelope ≤N^(1+o(1)) now gives **o(1)** globally (indeed N^-1+o(1)). This estimate is for the total difference between actual completed F R L_N and F R on the two-odd-label sector, not the value of F R itself. The absolute small-chart error for the actual quantum kernel/source transfer was already controlled in §3.

What remains for the light correction is identified exactly: the zero-odd-label masks A=B, and one-odd-label masks where one shore's subset contains the other's with a single extra label. They cannot simply be assigned the two independent unit-shift estimate; the former has exact even parity Q and the latter only one available odd-label coordinate. This is a genuine arithmetic seam obstruction on the actual fermionic support, not a generic all-mask coefficient bound.

## 5. Exact signed subset-lattice graph formula for the remaining hook weights

Let H=u⊥⊂R^k, u=k^−1/2(1,…,1), and hook r of the exact 4c3a8f05 transform. Its polynomial matrix is

    M_r(T)=Σ_(|A|=r) E_A T^d(A) − Σ_(|B|=r+1) F_B T^d(B),
    E_A=|P_r e_A><P_r e_A|, F_B=|i_u e_B><i_u e_B|,

where P_r=I−u∧i_u is orthogonal projection onto Λ^r H, and i_u is contraction (adjoint of wedging u). Both projected vectors belong to Λ^r H. Therefore

* Tr E_A²=(1−r/k)², Tr F_B²=((r+1)/k)² by the contraction squared norm of an exterior unit basis vector, equal to its support cardinality/k.
* For distinct A,A' of size r, Tr E_A E_A'=1/k² if one label is swapped, zero otherwise. Indeed <P e_A,P e_A'>=−<i_u e_A,i_u e_A'>; the two contraction expansions have exactly one common basis vector iff they share r−1 labels, with inner product ±1/k. Identical argument gives Tr F_B F_B'=1/k² for one swap at size r+1, zero for all other distinct pairs.
* Tr E_A F_B=1/k if A⊂B, zero otherwise: the vector i_u e_B is already in Λ^r H since i_u²=0, and <e_A,i_u e_B>=±1/√k exactly for inclusion.

This proves the exact graph identity, preserving arbitrary durations and the entire signed shell response:

    Tr[M_r(T)M_r(T')^T]
      = (1/k) Σ_(A⊂B, |A|=r, |B|=r+1) (T^d(A)−T^d(B))(T'^d(A)−T'^d(B))
        − (1/k²) Σ_(unordered one-swap edges A,A' at size r OR r+1)
               (T^d(A)−T^d(A'))(T'^d(A)−T'^d(A')).            (13)

For diagonal verification, the first inclusion degrees are k−r or r+1 divided by k. The subtracted swap degrees are r(k−r)/k² and (r+1)(k−r−1)/k². Their differences are exactly the diagonal squares above. Offdiagonal inclusion/swap entries are as computed, including endpoint ranks r=0,k−1 (no swap on singleton rank levels). Since this identity is coefficientwise, one may apply ANY actual triangular, matched-completed, or light-shift functional to it; no mean-duration approximation has entered.

Multiplying by the hook scalar k! s_r/d_r², d_r=binom(k−1,r), and summing hooks, the precise actual coefficient of each mask pair is consequently:

    A=B, |A|=r: k!(s_r+s_(r−1))/binom(k,r)^2;
    A⊂B, |A|=r, |B|=r+1 (or reverse): −k! s_r/(k d_r²);
    |A|=|B|=r, |A△B|=2: (k!/k²)[s_r/d_r²+s_(r−1)/d_(r−1)²]. (14)

Nonexistent hooks omitted; convenient boundary convention s_−1=s_k=0, with any associated nonexistent quotient defined zero. All other coefficient mask pairs identically vanish. This statement concerns masks, prior to collecting identical numeric duration monomials, and remains correct if duration-sum collisions occur. In particular there is no mysterious remaining high Hamming-distance shell cancellation.

For the zero-odd-label (diagonal) masks the first coefficient is an **exterior permutation** character, not an individual hook: by Frobenius, s_r+s_(r−1) is normalized class sum of [z^r] det(I+zPπ) at the actual relative derangement weights. In the special pure transposition class k even, det(I+zPπ)=(1−z²)^(k/2), so all odd r vanish and even r coefficient has the explicit alternating factor (−1)^(r/2) binom(k/2,r/2). This observation is merely a finite algebra diagnostic; actual Zℓ include every proper loop length, no claim of pure transposition exactness.

On the actual diagonal shell after L_N shift, q=u+v must be odd (N odd). For each fixed r and q the exact composition count is zero unless Q=(N−q)/2−rL is an integer in [0,s], and otherwise equals

    binom(Q+r−1,r−1) × binom(s−Q+k−r−1,k−r−1),              (15)

with the usual forced empty-group convention if r=0 or k. The shell mixed derivative on it uses exactly ((N−q)/2+u)((N−q)/2+v), independent of the individual duration composition. Multiplying (15) by (14) and the binom(k,r) choices of A gives the explicit diagonal light residual. It is not justified to suppress this term by replacing the exceptional shell by an ordinary ramp; odd light shifts create a genuinely possible even-duration shell at odd N. The pure L_N=1 kernel has no such diagonal shell. One-odd-label incidence masks in (14) likewise have an explicit three-group composition count obtained by summing the extra single ℓ coordinate, with the remaining even group totals fixed by its parity. A full asymptotic/compensating identity for these coupled signed graph responses is the remaining task, not solved by the second-difference localization.
