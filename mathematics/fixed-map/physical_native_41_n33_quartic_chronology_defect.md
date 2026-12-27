# Real quartic chronology defect at the literal 41-adic rare clocks

**BGS-TRACE-808.** Put \(N=41^{33}\), \(T=5N/41\), \(s_*=N10^{-80}\), and \(M^T=\eta^T I\) in the exact zero-character map. Write \(A_j=M^jAM^{-j}\) and \(S_T=\sum_{j=0}^{T-1} A_j\). For real \(s\), compare the phase-unwound actual rare trace and its resonant-only surrogate:
\[
F_k(s)=\Re\left(\eta^{-kT}\,N^{-1}\operatorname{Tr}[(e^{isA}M)^{kT}]\right),\qquad
G_k(s)=\Re\left(N^{-1}\operatorname{Tr}(e^{iksS_T})\right).
\]
For \(k=11,12,13,14\), respectively, the complete scaled fourth coefficient satisfies
\[
s_*^4[s^4](F_k-G_k)<-0.16,\;-0.19,\;-0.23,\;-0.27.
\]
The strict rational replay combines the pure-antipodal part and a separately bounded mixed part. When adding the two bounds one may count repeated pure-label terms a second time *only as nonnegative error allowances*; the signed pure subtotal and the signed mixed subtotal in the coefficient itself are disjoint. The result is a finite Taylor-coefficient comparison. Higher-degree terms are not bounded; it gives no inequality between \(F_k(s_*)\) and \(G_k(s_*)\), no form-factor estimate at this dimension, and no fixed-strength asymptotic comparison.

## Pure-antipodal component

Set p=41, N=p^33, T=5p^32 and s=N·10^-80. Let U(s)=exp(isA)M be the original zero-boundary map, and write A_j=M^jAM^-j, S=Σ_(0≤j<T)A_j. Unwind the exact scalar M^(kT) from the physical trace. Define D_pure(k) by taking the real degree-four coefficient of the normalized trace of

    [exp(isA_0) exp(isA_1) ··· exp(isA_(T−1))]^k − exp(iksS),

retaining terms for which the four original Fourier labels all belong to a single antipodal pair {v,−v}, then multiplying by s^4 at the literal s above. This is a formal finite-coefficient extraction, with actual time order and Taylor factorials at coincident slots. The 16 possible label pairs form disjoint classes of words even if two different pairs have overlapping Weyl orbits. One has

| k | Strict upper bound for D_pure(k) |
|---|---:|
| 11 | −0.322 |
| 12 | −0.383 |
| 13 | −0.450 |
| 14 | −0.522 |

No bound for the finite-s whole-trace difference is claimed. Mixed-label quartic terms and every other degree are outside this statement. Neither changing the strength nor an auxiliary average is involved.

## Exact inputs and normalization

Use the modular-midpoint Weyl product W_v W_w=e_N([v,w]/2) W_(v+w), e_N(t)=exp(2πit/N), with division by 2 interpreted modulo N. A trace vanishes unless the total label is zero, in which case the normalized trace is precisely the resulting scalar. Reversing the global symplectic sign, or replacing forward dilation by inverse dilation, leaves the real comparisons below unchanged. The bare period and native Wiener convention are the ones in TRACE-786 and TRACE-806, and the exact Gaussian-integer expansion is the same as symbol() in computations/verification/replay_native_weak_kick_antipodal_quartic.py. For clarity, in (p_mark,q_mark) labels, before the midpoint gauge sign, multiply

    (2−e_(0,7)−e_(0,−7))(2+e_(0,1)+e_(0,−1))
      [100−5i e_(0,1)+5i e_(0,−1)+(-3−4i)e_(1,0)+(-3+4i)e_(−1,0)],

remove the scalar 400, add 2000 to each of the two ±(0,7) coefficients, and divide by 4000. The modular midpoint gauge of each Gaussian coefficient is a unit and leaves all |g_v| unchanged; conjugacy of opposite coefficients follows from self-adjointness. Magnitudes squared on one representative of each antipodal pair, multiplied by 640000:

    (0,q), q=1,2,5,6,7,8,9: 1616,4,1,404,129600,404,1.
    (1,q), q=0,±1,±6,±7,±8: 16,4,4,1,1,4,4,1,1.

The dominant coefficient has modulus 9/20. The other 15 fourth powers sum to exactly 2938230/640000². The omitted physical scalar affects only the overall trace phase; all quartic comparisons use the centered A, as defined above.

Choose ρ=√2 with ρ≡17 mod41 and λ=3+2ρ. In split coordinates x=q_mark+p_mark/ρ and y=q_mark−p_mark/ρ, a positive rail has physical Weyl labels corresponding to h(x)=(x,C/x) for x in a coset of Γ=<λ> after incorporating the constant determinant factor in the bracket; in bracket notation

    [h(x),h(z)] = C(x/z−z/x).

C=(q_mark²−p_mark²/2)/ρ up to a harmless overall sign. All split coordinates and all native C are units modulo p. The residue group Γ mod p is {1,37,16,18,10}; v_p(λ^5−1)=1 gives order T at N and the entire principal congruence subgroup of the units. A pure closure has two signs of each kind: to rule out the other sign patterns up to global reversal, modulo p one checks both sums Σ ε_i x_i and Σ ε_i/x_i on this five-element subgroup for sign masks ++++ and +++− (1250 cases). Multiplicative coset factors and C cancel from both tests. Thus the coefficient of every remaining pure word, after the Weyl phase is extracted, is |g_v|⁴.

## Distinct bare slots: exact chronological multiplicities

For plus labels x,y and minus labels z,w, closure is equivalent to x+y=z+w=t and xy=zw. Indeed t is a unit since the residue group in the ratio x/y has odd order. Hence equivalently (z−x)(z−y)=0 and w=t−z. Exact clock indices satisfy a_x+a_y=a_z+a_w modulo T. On rooting a_x=0, with 0<a_y<T, the latter gives a_z,a_w both in (0,a_y) or both outside it when all four clocks are distinct. The circular signs therefore cannot alternate in the geometric sorted cycle. The alternating pair of Weyl cyclic orders does exist, and its phase is exactly 1: the wedge of h(x)−h(z) and h(y)−h(z) has factor (x−z)(y−z), so its area vanishes modulo N.

A particular linear permutation of the four distinct bare slots has multiplicity binom(k+3−d,4), where d counts descents in the bare slot indices. This counts turn assignments in {0,…,k−1}, weakly increasing with strict increases at descents. For a cyclic order with d_c cyclic descents, summing its four cuts gives

    W_k(d_c)=d_c binom(k+4−d_c,4)+(4−d_c)binom(k+3−d_c,4).

The geometrically sorted reverse pair has d_c=1,3 and mass (k⁴+2k²)/3; each other reverse pair has d_c=2,2 and mass (k⁴−k²)/3. Rotation leaves the Weyl phase unchanged for a closed tuple, and reversal conjugates it. In the resonant exponential each reverse pair has mass k⁴/3, from eight of the 24 equally weighted linear orders. Thus the difference per signed unordered set, in units s⁴|g_v|⁴, is

    (k²/3)(−1+2 cos φ_geom−cos φ_other).

Here the first term is the alternating reverse pair, and the other two are nonalternating. In particular the absolute upper bound for any rail is 4k²/3.

## Count and bound the full dominant distinct class

Let r=v_p(x−y). For 1≤r≤16, z must be in exactly one of the two disjoint additive classes x or y modulo p^(33−r). Each has p^r lifts, all on the rail; remove z=x and z=y. Counting ordered (x,y), counting one z from either class and dividing by four for the two sign-pair label orders gives

    L_r=T(p−1)(p^32−p^(32−r))/2.

At r=0 there are no distinct solutions. At r≥17 all four entries lie in one additive class modulo p^17, equivalently one bare residue modulo T17=5p^16. The multiplication condition is then automatic after the sum condition. There are M0=p^16 choices of each high digit. Give the two plus digits distinct values, choose the first minus digit other than either plus or their midpoint, and divide by four. Since 2 is invertible and the midpoint remains in the principal rail, the exact count is

    H=T17 M0(M0−1)(M0−3)/4.

For low r choose z in the class of x, so each signed set is accounted for twice by the ordered plus pair (x,y); let d=33−r. In relative clock coordinates rooted at x write a_y=b and move z by h times T_d, where 1≤h<p^r and T_d=5p^(d−1). Because λ^(T_d)=1+p^dη modulo p^33 with η=log(λ^5)/p modulo p^r, and x≡y mod p^r, the resulting two negative clocks are

    a_z=T_d h,   a_w=(b−T_d h) mod T.

With one cyclic rotation and possibly reversal, the two nonalternating Weyl orders start with +x,+y. Their phases are respectively

    e_N(C t(z−y)/(xy)),  e_N(C t(w−y)/(xy)),

by the midpoint product and closure. As h varies the two phases are geometric series of respective increment γ_r and −γ_r modulo p^r, where γ_r=2Cη. The sorted order changes only at a_z=b (also the discontinuity of a_w), or at the two possible intersections a_z=a_w. There are at most four intervals of consecutive h. The ordered distinction of the other two signs does not affect their cosines. By a geometric sum, the normalized residual 2cos φ_geom−cos φ_other sums to absolute at most 12/|sin(πγ_r/p^r)| over all h for each ordered plus pair.

For the dominant pair C=49/ρ up to sign. The companion verifier computes centered residues of γ_r for all 1≤r≤16. Specifically, lift ρ to p^17 and evaluate log(λ^5) there by its series through degree 16; further terms have valuation at least 17. Exact results give |γ_r|_centered/p^r>2/25 for all r and |γ_1|_centered=15. Thus sin≥4/25 (chord bound) and sin(15π/41)>9/10 (use cos(11π/82)≥1−(11π/82)²/2 and π<22/7). Using L_r/N²<.06 for each r, the aggregate divided by N² is bounded in absolute by

    .06 [ (12·10/9)/40 + 75·41/(40·1680) ] < .023,

where Σ_(r≥2) (p^r−1)^−1≤p/[(p−1)(p²−1)] by geometric summation. For high r use the crude bound 3H<.002232N². Since L+H>.951N², the entire dominant distinct class contributes strictly less than −.925 N² (.45s)⁴ k²/3.

## Coincident bare slots and rational totals

The main repeated class consists of one matched +/− pair at x and one at y≠x. Nontrivial phase occurs only when the bare types alternate XYXY or YXYX, and the four sign assignments for each have mean cos([h(x),h(y)]). Alternating types always separate same bare marks by another bare type, so true-slot factorials are not engaged in these orders. For x<y in the fixed bare cut, XYXY requires one strict ascent of turn number and YXYX two. Their total chronological weight is 4[binom(k+2,4)+binom(k+1,4)]=k²(k²−1)/3, versus k⁴/3 in the exponential. The total weight of all orders is k⁴ for both models: assign each of the four signed entries to a turn; a true-slot r-entry tie sums its r! orders with factor 1/r! if marks are temporarily indexed. Therefore the full repeated discrepancy per matched pair is +k²(1−cos([h(x),h(y)]))/3 in units s⁴|g_v|⁴. There are T(T−1)/2<.00744N² pairs.

Any other repeat is a same-sign repeat (including all equal). If x=y, closure gives (z−x)²=0, allowing at most p^16 values of z. Allowing both choices of repeated sign gives at most 2Tp^16 signed multisets. The sum of absolute contributions from the two models per multiset is at most 2k⁴s⁴|g_v|⁴, by the same temporarily indexed simplex argument, an overcount when identical entries share a label. Thus all such repeats over all rails cost <10^-24 for k≤14.

Finally s²N lies strictly between .463 and .464, and L+H<.952N². The strict upper bound for the total is

    −.925·.463²·(9/20)^4·k²/3
     + .464²·(9/20)^4·2·.00744·k²/3
     + .464²·[2938230/640000²]·(4·.952+2·.00744)·k²/3
     + 10^-24.

Clearing denominators gives the four displayed guards. The companion Python 3 standard-library verifier uses Fraction and integers, validates the exact native mark table, order and Hensel guards, and independently checks chronology and the Weyl signs on an exhaustive toy split prime-power orbit as well as turn-assignment counts at the four native k. It passes in both regular and -OO mode with identical output; no test uses an assertion erased by optimization.

The degree-four factor i⁴ is +1. The count bounds are all in raw closed-set units, not divided by N; a closed Weyl word has normalized trace equal to its unit-modulus phase, which explains the N² count scale. If the separate mixed-label bound is <.25·(k/14)², the four displayed pure guards alone give unified quartic upper bounds respectively <−.167, <−.199, <−.234 and <−.272. This combination still does not control the finite-s full trace.

## Mixed component and coincident-slot bounds

Finite Taylor result for the original \(N=41^{33}\), \(s=N10^{-80}\), zero character, \(T=5N/41\). At the bare scalar clock \(m=kT\) use normalized \(\mathrm{tr}_N\) and remove the common bare phase. Compare the REAL fourth Taylor term, evaluated at this \(s\), of \((\prod_{j<T} e^{isA_j})^k\) to \(e^{isk\sum_{j<T}A_j}\), \(A_j=M^jAM^{-j}\). This note bounds all mixed distinct bare-slot terms and **all** repeated bare-slot terms of that difference by \(0.249835863775(k/14)^2 < (k/14)^2/4\). Combining with the independent pure distinct-slot bound \(<-.52(k/14)^2\) gives \(<-.27(k/14)^2\) for the complete real fourth difference, or \(<-.26(k/14)^2\) with slack. Neither comparison is a bound for the full nonlinear trace at \(s\) or any higher Taylor remainder. Native Weyl/Egorov and split Cartan period: TRACE-786 and TRACE-806. Native \(\ell^1\) mass bound \(a<1.151\): TRACE-672/806.

## Ordered weight with four distinct bare dates

For an unordered set of four bare times and a specified mark at each, a fixed cyclic order has \(d\in\{1,2,3\}\) cyclic descents relative to natural sorted chronology. Its multiplicity across k repeated periods is \(W_k(d)=d\binom{k+4-d}{4}+(4-d)\binom{k+3-d}{4}\). In a linear order with e descents the period indices are weakly increasing with e required strict increments, giving \(\binom{k+3-e}{4}\); rotating the cut removes a descent in d rotations and a non-descent in the other \(4-d\). Static surrogate weight is \(k^4/6\) per cyclic order, counting four rotations of 24. Consequently \(W_k(1)+W_k(3)-2k^4/6=2k^2/3\), \(2W_k(2)-2k^4/6=-k^2/3\).

Reversing a closed Weyl word conjugates its scalar. Negating all raw marks preserves Weyl phases and conjugates the product of Fourier coefficients. Thus after global sign pairing, the real assigned-set discrepancy is \(s^4 k^2\Re(c_{\rm prod})(2\cos\Phi_{\rm natural}-\cos\Phi_{\rm other1}-\cos\Phi_{\rm other2})/3\), bounded by \(4s^4k^2|c_{\rm prod}|/3\). A signed assigned set corresponds to 24 choices of its ordered occurrences regardless of repeated mark values because its dates are distinct. Anchor first date at zero by common Egorov shift, costing T. The resulting mixed bound has prefactor \(k^2s^4 T/18\) times the weighted closure count in the remaining dates. We overcount repeated dates in that weighted census, which can only enlarge this absolute distinct-slot bound; their true discrepancy is bounded separately below.

## Mixed closure, exact singular guards, and geometric lift count

Split coordinates \(X=l+\sqrt2\,b,\ Y=l-\sqrt2\,b=C/X\), \(C=l^2-2b^2\), with \(\sqrt2=17\bmod41\) Hensel lifted. Native \(X,Y,C\) are units. Since \(\lambda\bmod41\) has order 5 and \(\lambda^5\) generates the entire principal unit subgroup, a time mark's Cartan track consists of exactly all the lifts of its five allowed mod-41 values. Fix initial X of the anchor mark and write the other X's as ratios \(t_1,t_2,t_3\) times that X. Closure is \(t_3=-1-t_1-t_2\) and \(F(t_1,t_2)=C_0+C_1/t_1+C_2/t_2+C_3/t_3=0\). Each allowed tuple closure determines one triple of bare dates. A smooth mod-41 residue root has unit gradient and exactly \(41^{32}=N/41\) lifts, with no further restrictions on high digits.

A singular mod-41 root satisfies \(C_i/t_i^2=C_0\bmod41\) for i=1,2,3, by differentiating \(F\) and using closure. Pick the unique compatible Hensel roots \(u_i^2=C_i/C_0\) with \(u_i\equiv t_i\bmod41\) and set \(S=\sum_{i=1}^3u_i\equiv-1\bmod41\). The p-adic critical point in that mod-41 box is \(t_i=-u_i/S\), and its critical value is \(C_0(1-S^2)\). The replay verifies the singular residue count equals the count of such compatible triples for each mark tuple, and **every** \(S+1\) nonzero modulo N has exactly valuation one. These latter boxes have no zero lifts even modulo \(41^2\) by Taylor expansion at their critical point. Remaining branches have \(S+1=0\bmod N\), sufficient here. The Hessian at the critical point when \(S=-1\bmod N\) has unit determinant \(-4C_0^2/(t_1t_2t_3)\).

No p-adic Morse normal form is needed. Around that critical point substitute \(t=t_*+41y\); \(F/41^2\bmod41\) is a homogeneous nonsingular binary quadratic. It has at most \(2(41-1)\) nonzero roots modulo 41 (two lines in the split case), each regular; the central zero rescales identically with the same quadratic, since higher Taylor terms are integral and the critical value is zero to precision 33. At required precision j the resulting bound is \(R_j=41^j+j(41-1)41^{j-1}\), by the recurrence \(R_j\le2(41-1)41^{j-1}+41^2R_{j-2}\), bases \(R_0=1,R_1\le81\). Variables after first rescaling are modulo \(41^{32}\), equations modulo \(41^{31}\), so there are at most \(41^2R_{31}=N(1+31\cdot40/41)\) roots in each singular box.

The replay excludes all tuple choices lying on one native antipodal rail (pure). Its weights are \(\prod (|\Re(4000c_v)|+|\Im(4000c_v)|)/4000^4\), a rational upper bound on \(|c_{\rm prod}|\), not a root-count normalization. Exact smooth weight numerator 189788810588616, over 109224 smooth solutions to tuple residue equations; surviving singular branch numerator 6786818405944, over 2012 exact-to-n33 critical branches. Multiplying by the preceding prefactor gives smooth bound .005147781756347505 and critical bound .2358114458254241 at \(k=14\). Exact rational upper comparisons, support generation, critical residue/lift bijection and valuation guard are in the maintained `computations/verification/replay_native_41_n33_quartic_chronology.py` (function `check_mixed`), run normally with assertions enabled. The maintained verifier uses explicit `check`/`req` exceptions rather than optimization-sensitive assertions; execute the recommended ordinary Python command. The old standalone filename and optimized-run comparison are historical, not current reproduction instructions. No chronological independence entered these mixed absolute bounds.

## Repeated bare dates

Insert independent real variables scaling the \(A_j\) at each bare date and form the one-period product \(P(s)\). Near zero write \(P(s)=\exp(i[sB+s^2C+s^3D+\cdots])\), with Hermitian coefficients for real \(s\) and real variables. Comparing \(\Re\mathrm{tr}_N P(s)^k\) and \(\Re\mathrm{tr}_N e^{iksB}\), the common fourth term \(k^4\mathrm{tr}_N B^4/24\) cancels; the remaining fourth difference is exactly \(k^2\) times the k=1 difference. This is coefficientwise in the independent variables, hence valid for each bare-date multiplicity pattern. It is an exact statement about finite Taylor coefficients, not a Floquet norm approximation. Patterns 4 and 3+1 have zero difference by cyclic trace.

For 2+2 at two distinct dates, the whole difference is \(s^4 k^2\mathrm{tr}_N(X^2Y^2-XYXY)/12\), by exact expansion of the two exponentials vs the symmetric product. If both raw date aggregates are zero, their amplitude mass is \(\sigma^2\), \(\sigma=\sum|c|^2=66033/160000\), with at most \(T^2/2\) unordered date choices and phase difference modulus ≤2. If both aggregates are nonzero, at least one split coordinate is a unit since a nonzero raw sum has coordinates bounded by 18; for each fixed marked choice and anchor date there is at most one other date (track order T). If only one aggregate is zero, closure is impossible. The bound is \(s^4 k^2(T^2\sigma^2/12+Ta^4/6)\), .008870188370549712 at k14.

For 2+1+1, the sum of absolute coefficients at k=1 in actual plus surrogate is at most one per fixed repeated date and pair of distinct remaining dates (half in actual, twelve permutations each 1/24 in surrogate). All permutations have identical closure condition for given assigned marks. Merge the two same-date marks. If their summed raw mark V is nonzero, orient split axes to make its first coordinate unit and eliminate one singleton coordinate: this gives the same triangle quadratic used in the actual cubic proof. If its leading coefficient is nonunit, reduction is either linear simple or has no root (the constant singleton norm is unit). Otherwise there are at most \(2\cdot41^{16}\) roots even for worst discriminant. This gives closure weight \(Ta^4\cdot 2\cdot41^{16}\). If V=0, the other marks must lie on inverse Cartan rails. Exactly opposite marks close only at the same date, forbidden here. The exact mod-41 coset plus norm test gives precisely four directed nonidentical inverse-rail label choices: the two same-orbit collisions are \(\{(-1,-1),(1,-1)\}\) and \(\{(-1,1),(1,1)\}\), combined with mark negation. Their coefficients each have modulus \(1/400\). These are kept, not discarded as mere mod-41 aliases, since the full principal unit subgroup is present. The repeated group has antipodal amplitude weight \(\sigma\), and there are at most \(T^2\) remaining date choices, giving \(s^4k^2(T^2\sigma/40000+T\cdot2\cdot41^{16}a^4)\), .000006447822176584225 at k14. Together all displayed bounds sum to .24983586377449787 at k14, strictly below 1/4 by exact rational check.
