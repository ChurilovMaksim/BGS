# Primitive-action rephasing obstruction preserving the actual matched W6 sector, finite determinant and exact native pressure prefix

**Stable claim:** BGS-TRACE-1223

**Independently audited nonnative comparison theorem.** On each N=41^n use the **actual** exact native W6 geometric primitive orbit monodromies T_{gamma,N}, their periods, unstable multipliers, rank-one/transverse parts, trace norms, repetition law, and all their same-primitive matched weights from the independently audited exact determinant ratio factorization. There exists an explicitly **nonnative independent primitive phase reassignment** T_gamma -> eta_gamma T_gamma, |eta_gamma|=1, eta_gamma=1 for every period <q=floor(log N/P) (actual half pressure cutoff), such that:
1. The reassigned primitive determinant Euler product as analytic germ is an exact finite N-dimensional unitary characteristic polynomial with same native determinant, same exact native short traces p_d for d<q, simple separated comparison eigenvalues and qualitative phase exclusions if desired.
2. Every same-geometric W6 trace-square contribution (all repeats), all-degree identical-primitive matched ratio coefficients, and hence exact projected matched Abel/high-band reference results are UNCHANGED. The actual weights/stabilities and all phase-insensitive primitive pressure estimates are unchanged.
3. Yet its complete unmarked canonical high-band statistic tends to ZERO. Thus combining exact pressure prefix, actual phase-insensitive W6 primitive weights, matched projected CUE evaluation, and exact finite self-inversive determinant polynomial still cannot imply a positive canonical lower bound, let alone CUE, without the native action phase relations. This is NOT an actual fixed-map counterexample: independent primitive phases violate the literal action correlations, precisely the missing unmatched information.

Inputs: previous exact primitive determinant germ and trace law, W6 ground/transverse bounds and primitive stability sum; actual half-pressure partition estimate TRACE-632 C4 proof; exact native pressure-prefix zero-canonical segment comparator from previous note (double-check extended prefix below); classical phase relabeling of entire monodromy preserves repetition multiplicatively. No orbit geometry changed; only a comparison spectral generating library, not a quantization. This is an information barrier new beyond just arbitrary spectral rounding: it retains the ENTIRE actual primitive matched sector and exact finite determinant cancellations.

## 1. Actual primitive amplitude disk at periods d>=q

Use the exact trace law
    p_m=Σ_{d|m} Σ_{gamma:period d} d Tr(T_gamma^(m/d)),
and uniform ground/transverse bounds
    |Tr T_gamma^k| <= C Lambda_gamma^(-k/2) exp(C k d/N²),    (1)
Lambda_gamma>=5^d, and for k=1
    |Tr T_gamma| >= Lambda_gamma^-1/2 exp(−C d/N²)(1−C theta^d), theta<1.
The lower is the exact ground modulus minus transverse trace bound (.175^d relative ground). Both follow from the audited W6 monodromy factor split, not positivity of signed phases. Stability sum Σ_{gamma:d} d Lambda_gamma^-1<=C. The actual real half-pressure P>0 is fixed, and rooted classical partition sum
    Z_d=Σ_{F^d x=x} Lambda_x^-1/2=e^{P d}(1+O(theta_1^d))
from the same periodic pressure estimate used in TRACE-632 C4 (-phi/2−P), independent of N. Proper repeated primitive orbit part in this real partition sum is bounded O(1): for j|d,j<d, j<=d/2,
    Σ_{gamma:j} j Lambda_gamma^(-d/(2j))
       <= C 5^(-(d−2j)/2),
sum over all j<=d/2 bounded geometric. Thus primitive part d Σ_{gamma:d} Lambda_gamma^-1/2>=c e^{Pd} for d large. By (1) lower,
    S_d:=d Σ_{gamma:d}|Tr T_gamma| >= c exp[(P−C/N²)d]       (2)
uniformly all d>=q, N large, since q tends infinity. The maximal single primitive side length satisfies <=C d 5^(-d/2) exp(Cd/N²), negligible versus S_d for d>=q, N large. Consequently independently rotating the complex sides d Tr T_gamma by unit phases fills the entire closed disk radius S_d. Elementary polygon lemma: attainable modulus interval of finite complex sides of given lengths is [max(2 a_max−sum a_i,0),sum a_i]; induction by adding one length and triangle intervals (or connectedness plus extremal polygon closure); here largest side<=half total, so inner radius0, common rotation gives whole disk.

For any already selected earlier primitive phase assignments (in particular the original at short d), the contribution from proper repeats to the next p_d obeys
    |I_d|:=|Σ_{j|d,j<d} Σ_{gamma:j} j eta_gamma^(d/j) Tr(T_gamma^(d/j))|
       <= C exp(Cd/N²)                                      (3)
by (1), stability sum and same geometric factor 5^{−(d−2j)/2}. All phase choices harmless in this bound. For d=q,...,q+K−1 with fixed K, (3) O(1), while S_d>=c' N by q=floor(log N/P). Choose K sufficiently large fixed (depending actual P,c,C) that for every d>=q+K and all N large,
    S_d >= N+|I_d|                                           (4)
uniformly even unbounded d. Indeed lower at d=q+K is c e^{P(K−1)} N e^{-C(q+K)/N²}, can make >3N; increasing d improves it; ratio |I_d|/S_d <=C' e^{-(P−2C/N²)d}=O(1/N) uniformly there. Thus the new period's primitive phase disk can realize any target trace of modulus <=N at every d>=q+K, after subtracting its actual already assigned repeat subtotal. For transition d=q,...,q+K−1 it can realize target zero (indeed many values), and existing low period phases untouched.

## 2. Exact short-prefix comparison with additionally prescribed transition zeros

We need a comparison spectrum with target p'_d=p_d for all d<q, p'_d=0 for q<=d<q+K, and high-band canonical energy o(1). The preceding zero-canonical dense-segment comparator was for q only; it extends to this fixed K extra zero prefix with the same proof, as follows.

Define Q0=q+K, normalized desired moments t'_j=p_j/N if j<q and t'_j=0 for q<=j<Q0, t'_0=1 and Hermitian negative moments. The Toeplitz Gram of size Q0 has uniform off-diagonal row sums <.8 for large N, just as TRACE-632 q×q admissibility: at each row at least one side length <=(Q0−1)/2, the large side contributes <=Σ_{j<q}|p_j|/N<=e^-P/(1−e^-P)+o(1)<.72 by TRACE632 C4, and short side <=C Σ_{j<=q/2+K} e^{Pj}/N=o(1). Zero extra moments do not contribute. Its total off-diagonal absolute sum is
    2 Σ_{j<q}(Q0−j)|t_j| =2 Σ_{u=1}^{q−1}(u+K)|t_(q−u)|=O_K(1).
The fixed constant may be larger than 3 in TRACE632 definition, but its quadrature/density proof only uses a uniform constant: row bound still gives spectrum [.2,1.8]; norm resolvent expansion with total O_K(1) gives Christoffel kernel Q0+O_K(1); finite quadrature q+K distinct nodes with weights 1/Q0+O_K(Q0^-2) and spacing c_K/Q0 by the same unitary extension/normalized frame derivative argument. Scale moments by at most 1.1 for positive Haar-mixed bump convolution as there, row bound <.8 retained. Thus obtain smooth positive representing density f_N with fixed 0<epsilon<=f_N<=C_K, ||f_N'||<=C_K Q0, exact desired moments all j<Q0.

Apply the dense-segment comparator construction with Q0 instead of q: M=ceil(Q0^8) equal cells, round N f-cell masses to integer counts, fill each with centered equally spaced nodes step 2pi/(H N) for fixed H>max(2,C_K+1), adjust common phase for native determinant, then exact real sum-zero trig correction (correction Gram from f_N positive lower bound; moment error O(Q0/M+M/N+Q0/N), derivative correction o(1)). This gives the exact desired p'_d through Q0−1, spacing >=c_K/N, native determinant, generic tiny same-level independence if desired. As already proved, each segment's high-band phase increments avoid 0 mod 2pi, total variation o(1); summation by parts yields |p'_m|<=C_K M uniformly m/N∈[5/4,7/4], so canonical energy O(M²/N)->0. All p'_d satisfy |p'_d|<=N by actual comparison unitarity, for all d, not just high band. One can choose its eigenbasis literal; spectrum construction independent.

## 3. Recursive primitive phases realizing that entire unitary determinant

Set eta_gamma=1 for every primitive period <q. Then by native trace identity the resulting p_hat_d equals actual p_d for d<q, hence equals target p'_d. For d=q,q+1,... assign phases of the finitely many period-d primitives after all earlier ones fixed. Their repeat subtotal I_d exact from these earlier choices. For q<=d<q+K target p'_d=0, |I_d|<=S_d by (2),(3). For d>=q+K target arbitrary p'_d from the unitary comparison, |p'_d−I_d|<=N+|I_d|<=S_d by (4). Polygon disk gives eta_gamma unit phases on the period-d sides with
    Σ_{gamma:d} d eta_gamma Tr T_gamma = p'_d−I_d.
This realizes p_hat_d=p'_d exactly, induction through all positive integers (countably many finite choices; no continuity or physical parameter dependence claimed).

The reassigned Euler product
    D_hat(z)=prod_gamma det(I−z^{d_gamma} eta_gamma T_gamma)
is absolutely log-convergent in the same small neighborhood of zero as the actual W6 product, because all norms and trace-power absolute bounds unchanged. By repetition of the single reassigned primitive phase eta_gamma^k and trace identities from the induction,
    log D_hat(z)=−Σ_{m>=1} z^m p'_m/m
               =log det(I−z V_N)
as analytic germs, normalized at z=0. Thus its analytic continuation is the exact finite self-inversive characteristic polynomial of the unitary comparison, with all high-degree cancellations and determinant native as constructed. No formal inconsistent sequence of traces, no fake pole; this is an actual finite unitary spectrum supported by the reassigned primitive operator germ. It does not claim the reassigned monodromy comes from actual action S_d or any classical map.

## 4. Exact invariance of primitive matched sector and interpretation

For each primitive, ratio factor with formal marker xi becomes
   det(I−C^d xi eta_gamma T_gamma)/det(I−A^d xi eta_gamma T_gamma)
     =F_gamma(xi eta_gamma;A,C).
Its kth marker coefficient is multiplied exactly by eta_gamma^k; the negative conjugate ratio coefficient by its conjugate. Thus every equal-primitive-multiplicity matched product is unchanged term for term. The entire all-degree matched generating series (and any finite coefficient projection including triangular direct/reflected matched Abel and compact high-band calculation) is EXACTLY unchanged, not merely asymptotically. Also every same-geometric pair trace weight d² |Tr T_gamma^(m/d)|² invariant under eta_gamma, including repeats. All real stability weights, pressure, ground modulus, transverse ratios, and primitive amplitude estimates remain literal values. What changes is precisely the signed unmatched primitive action interference. The comparison has the same matched projected CUE contribution as actual while its total canonical energy tends0, so its unmatched contribution cancels that matched part at leading order. This demonstrates that the full actual W6 primitive weight library and exact finite determinant constraints, without action phase correlation input, do not force BGS or even positive canonical lower bound.

**Scope and audit:** eta_gamma independently chosen by a target-spectrum polygon recursion, not actual action increments and no claim of a physical perturbation/model. Does not preserve the actual phase identities among distinct orbits, which are the needed extra input; cannot be used as native numerical counterexample. Verify pressure-disk lower using actual Z_d, bound repeat subtotal uniform all d incl d≫N², extended zero Toeplitz prefix admissibility with O_K(1) total offdiag, exact Euler analytic germ and phase cancellation. No more primitive-weight-only argument can defeat this explicit comparison; one needs the true phase relations.

## 5. Stronger version preserving the marked W17 numerical repeat cap (but NOT its native action identity)

We can impose, simultaneously with exact first-trace matching, even the numerical signed repeat estimate W17 for every bare Wiener mark in its actual clock range. This substantially narrows the information barrier. It still does NOT preserve W17's exact identity relating the true repeated coefficient to b_(pN,d) at auxiliary integer dimension, nor any other distinct-orbit native phase relations. Independent phase assignments remain nonnative. The following performs probabilistic existence **only for the comparison phase reassignment**, not averaging the actual map.

Write ell0=(log lambda)/2 and c_W=ell0−.001. For each primitive gamma of period d, exact W6 ground eigenvalue alpha_gamma has |alpha_gamma|<=lambda^(-d/2)(1+.0002)^d from the per-step Gaussian ground bound (or uniform operator kernel bound). The transverse ratio to ground <=C(.175)^d, so for large d
   |Tr T_gamma|>=|alpha_gamma|/2,   |Tr T_gamma^k|<=C |alpha_gamma|^k,
   sum_(gamma:d) d |alpha_gamma|²<=C exp(Cd/N²).
The last is exact ground modulus Lambda_gamma^-1/2 exp(O(d/N²)) and stability sum. In particular for any k>=2
   sum_(gamma:d) d² |Tr T_gamma^k|²
       <= C d exp(Cd/N²) exp[−2(ell0−log(1.0002))(k−1)d].     (6)
Constants uniform k (transverse power bound no C^k loss) and d,N large.

At step d>=q of the phase recursion let a_gamma=d Tr T_gamma, S_d=sum |a_gamma| from (2); all a_gamma nonzero for d large. Choose a reserve subset by accumulating these lengths until total S_res first exceeds
   L_res=d² exp(C2 d/N²),
C2 a sufficiently large fixed constant for the first-moment variance below. This exists for every d>=q,N large since L_res/S_d<=C d² exp[−(P−C'/N²)d]=o(1) uniformly d>=q (maximum there at d approximately q once q large). Overshoot at most max single side, so L_res<=S_res<=2L_res and largest reserve side <S_res/2. Reserve has full polygon disk. Bulk S_bulk=S_d−S_res=(1−o(1)) S_d. Increasing fixed K in §1 if needed, target z=(p'_d−I_d)/S_bulk has |z|<=1/2 for all d>=q: for q<=d<q+K, p'_d=0 and I_d=O(1); beyond choose pressure radius >4(N+|I_d|), uniformly as before. All earlier phases already fixed; target deterministic for this stage.

For every bulk primitive choose independent unit complex xi_gamma with density (1+2 Re(z e^(−i theta)))/(2pi) on its angle. This is nonnegative, has mean z, and E xi_gamma^k=0 for every integer k>=2. Put eta_gamma=e^(−i arg a_gamma) xi_gamma. Then bulk first sum has mean exact target p'_d−I_d and variance <=sum |a_gamma|²<=C d exp(Cd/N²). Chebyshev makes probability its first-sum error exceeds L_res/2 at most O(d^-3), uniformly by C2 choice.

For each k>=2 and each bare character J of actual finite root label group G_d=Fix(S^(−d)), consider the marked primitive bulk sum
   Z_(d,k,J)=sum_(gamma bulk) eta_gamma^k Tr(T_gamma^k)
                                  sum_(X rooted on gamma) J(X).
Here the rooted coefficient at each actual root on gamma at repeat m=kd is Tr(T_gamma^k), by the exact repetition and cyclic kernel identity. |sum J|<=d. The independent complex summands have mean0 and modulus bounded by d |Tr(T_gamma^k)|. Real+imaginary Hoeffding gives
   Prob(|Z|>t)<=4 exp(−c t² / sum_(gamma:d) d²|Tr(T_gamma^k)|²).
Take threshold
   t_(d,k)=d exp(C3 d/N²) exp[−(ell0−.0005)(k−1)d],
C3 sufficiently large for (6). Since log(1.0002)<.0002, exponent ratio >=c d exp(.0006(k−1)d). Thus exceptional probability <=4 exp(−c d exp(.0006(k−1)d)). The finite bare group has cardinal |det(S^d−I)|<=C lambda^d by exact geometric conjugacy and bare root count, so exactly that many characters. Union over all its characters and every k>=2 still tends to zero as d→infinity, uniformly large N: sum over k is dominated by first superexponential term times a geometric factor (exp(.0006(k−1)d) grows at least linearly in k times exp(.0006d)). Combined with first-sum Chebyshev, there exists a bulk assignment satisfying ALL these bounds and first-sum error <=L_res/2. This is simultaneous over the whole character group, not just one chosen mark.

Fix this bulk assignment deterministically. Correct exact first-sum error by reserve polygon (radius >=L_res); all reserve phases unrestricted. For each k>=2 and any bare character J, its reserve higher-repeat absolute subtotal is at most
   Σ_(gamma reserve) d |Tr T_gamma^k|
      <= C S_res max_gamma |alpha_gamma|^(k−1)
      <= C d² exp(C2 d/N²) exp[−(ell0−.0002)(k−1)d].
Here use |Tr T_gamma|>=|alpha_gamma|/2 and d|Tr T^k|<=C d|Tr T| |alpha|^(k−1). This absolute estimate costs no number of characters. Since d>=q→infinity, fixed polynomial d factors absorb into exp(.0001(k−1)d) for sufficiently large N, and exp(C_i d/N²) also absorbs into exp(.0001(k−1)d) uniformly k>=2. Both bulk and reserve bounds therefore yield the exact simultaneous marked primitive cap
   |Σ_(X least period d) eta_(gamma(X))^k beta_(kd)(H_conj X) J(X)|
        <= C exp[−(ell0−.0008)(k−1)d],                     (7)
for every character J on G_d, k>=2, d>=q, N sufficiently large. Linearity then gives the same with factor ||J||_{A(G_d)} for every bare Wiener mark. The argument does not assert the actual phase kernel Wiener identity after reassignment.

Finally restore W17 on the full group G_d (least periods e|d), for m=kd in W17's genuine clock range and d<m. For long e>=q, apply (7) with k'=m/e≥2 and J restricted to G_e (a character restricts to a character; general Wiener norm cannot increase). Sum over e|d gives at most C exp[−(ell0−.0008)(m−d)]||J||, using sum over differences d−e bounded geometric; this is stronger than c_W and can be multiplied by kN≥1. For e<q, phases actual unchanged. Isolate primitive e by Möbius inversion over G_f, f|e, apply native W17 to each restricted mark at actual m (its genuine clock range). Summing all e|d,e<q costs at most
   C Σ_(f|d) (d/f)(m/f) N exp[−c_W(m−f)] ||J||
   <= C' (m/d) N exp[−c_W(m−d)] ||J||,
because d/f<=1+(d−f) and sum over all nonnegative differences of (1+d−f)^2 exp(−c_W(d−f)) finite. Thus the reassigned comparison satisfies the SAME W17 type numerical cap
   |Σ_(X in G_d) eta_(gamma(X))^(m/leastperiod X) beta_m(H_conj X) J(X)|
        <= C (m/d) N exp[−(ell0−.001)(m−d)]||J||_{A(G_d)}.    (8)
The constant uniform for sufficiently large N and actual W17 clock range. The unchanged-short plus rephased-long proof is direct. In particular the marked numerical repeat deletion and unmarked hard-core exclusions that use only this cap and phase-insensitive mass/trace-class bounds cannot by themselves defeat the comparison; any argument using exact native auxiliary-dimension equality or other signed *distinct* primitive correlations is still additional information and not matched here.

This enhancement replaces the arbitrary polygon choice in §3 by bulk random-existence plus exact polygon reserve at each d>=q. All earlier recursive target/determinant/matched-sector conclusions unchanged. 001 slack, and exact restriction/Mobius W17 scope. No assertion of equality of actual signed repeats or preserving native phases, only same numerical upper bound.
The reassignment is chosen separately at each dimension. In particular it need not have the form exp(2π i N ΔSγ) with dimension-independent action increment; it does not preserve the exact auxiliary-integer-dimension phase identity used in the actual W17 proof. Preservation of its numerical upper cap is strictly weaker. No actual-map assertion follows.
