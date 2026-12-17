# BGS-TRACE-811: Signed resummation of T22 mixed parent-ball words by block Jacobi chirps

Literal p=41,N=p^33,s=N·10^-80,w=9s/20,k≤14, T22 unmodified effective ordered product, common scalar removed. A projected ball always refers to the unsigned representatives x of the dominant ±7 native rail: include both signs on one class x≡x0 mod p^d and no other raw labels. The total once-counted subtotal of all words confined to one such ball is denoted J_d; the empty word is counted once. This treats common parent groups, not words spanning multiple parent groups or other rails.

Strict bounds for the ENTIRE signed chronological subnetworks:

    |J_11−1| <10    (k=13: <9.20),
    |J_10−1| <15.47    (k=13: <14.4),
    |J_9−1| <278.

In particular J_10−J_11 equals the exact sum of words using more than one mod-p^11 color but a single common mod-p^10 parent ball, and it has modulus <26 for all k≤14 and <24 at k=13. This is a true mixed-ball cancellation on this selected parent network; complete competition among distinct p^10 parent balls or different native rails is still missing, and no global rare trace lower bound is inferred.

## 1. Regrouping within each parent, via a normalized nuclear bound

Let 9≤d≤11, e=33−d, P_d=p^d, T_e=T/P_d, T_d=5p^(d−1), and q=p^(11−d)=T_e/T22. Group q consecutive T22 projected exponentials into a T_e macroblock. For a fixed ball there are \(M_{22}=p^{22-d}\) visits in each elementary T22 block; each occurs with its exact opposite, all at distinct native labels, so the normalized HS norm squared of the skew exponent equals \(2w² M_{22}\). Repeated use of the skew two-factor comparison
\[
 \|e^Ue^V-e^{U+V}\|_{1,\mathrm{norm}}
 \le \frac12\|[U,V]\|_{1,\mathrm{norm}}
 \le\|U\|_{2,\mathrm{norm}}\|V\|_{2,\mathrm{norm}}
\]
gives cost at most \(2w² M_{22}\binom q2\) per complete group (expand the commutator with the already-summed generator). All compared products are unitary, so telescope kP_d macroblocks and sum over T_d different balls. Since T_d P_d q M22=T, total cost is exactly bounded by

    (q−1) k T w².

This step is rigorous even for d=9,10 when the differences of two projected Weyl labels are not themselves a commuting subgroup. It does not approximate the FULL T22 product after dropping other balls; it only compares the projected product for each fixed marked ball, retaining its exact Taylor word sum.

## 2. Block (nonabelian internal) Jacobi covariance

In the macro model e=33−d, slow drift is S^T_e=I+p^e A, whose increments in the split basis are opposite modulo p^d. For h(x)=h0+δ with x in the fixed d-ball, every δ has both coordinates divisible by p^d. Consequently S^T_e fixes δ exactly, and the shifted label on macro time t is h0+δ+t Z, where \(Z=(S^{T_e}-I)h_0=p^e η(x_0,-y_0)\), η a unit. Projected raw differences need NOT commute with each other for d<11, but W_Z commutes with every W_δ since d+e=33. Thus decompose only by the coarse character χ of the single unitary U=W_Z, whose exact order is P_d. Its eigenspaces have equal dimension N/P_d by the normalized Weyl trace. The shift D=W(h0) permutes these coarse fibers cyclically with primitive step e_N(ω(h0,Z)) (valuation e because bracket of h0 with (x0,−y0) is −2x0 y0, a unit). In each fiber, fixed W_δ can be genuine matrices. The forward hopping block of the skew projected macro exponent X=is B is the fiber-preserving sum of their exact phase-weighted coefficients followed by the unitary D to the neighboring fiber. Backward hopping is negative adjoint. No reduction of the internal dimension, diagonalization of the W_δ, or assumption of commutation among them is used.

At macro time t, forward hopping on a coarse edge is its time-zero block multiplied by \(\rho_n^t\) where \(\rho_n=\chi_n(Z)e_N(\pm\omega(h_0,Z)/2)\) with whichever next-index/midpoint convention is used consistently. The ratio \(\rho_{n+1}/\rho_n\) is primitive P_d-order. Multiplying the P_d edge phases yields 1, so a diagonal-in-coarse-fibers quadratic chirp G with g_(n+1)/g_n=ρ_n exists, scalar on each fiber, G^P_d=I. Exact chronological macro product for the ball becomes (e^X G)^(kP_d). A unitary holonomy around the chain in the internal fiber does not affect G or edge norms.

Let M=T_e/T_d denote the number of visits to the ball within one macroblock. The squared normalized HS norm of every forward hop block, normalized by dimension of its source fiber, is *exactly* w²M. Indeed for a character projector \(P_\chi=P_d^{-1}\sum_{a=0}^{P_d-1}\overline\chi(a)W_{aZ}\), a cross term in the norm of the raw difference sum can survive the normalized trace against \(P_\chi\) only if δ_i−δ_j∈⟨Z⟩. This implies equal first split coordinates modulo p^e, impossible for two distinct raw dates in the interval of length T_e. The exact Cartan order modulo p^e is T_e. Thus every distinct-label cross term has zero conditional trace, even though its operators acting on the internal fibers need not commute. For the diagonal raw terms each conditional trace contributes precisely w². Consequently full \(\|X\|_{2,\mathrm{norm}}²=2w²M\), and conditional Cauchy across different block hops enjoys a uniform second moment with no factor of the internal dimension.

## 3. Sharp fixed-ball rare trace bound

Split X into \(X_r\) and \(X_o\) retaining respectively the exactly resonant edges ρ=1 and others. Solve \(K-GKG^{-1}=X_o\) by dividing its forward hop block by 1−ρ on each nonresonant edge (and skew adjoint backward), zero at resonance. K can be arbitrarily large in operator norm; only its trace-norm commutators will matter. Factor
\[
 e^{-K}e^X G e^K=e^{-K}e^X e^{K-X_o}G.
\]
Use the unitary two-factor comparison first for e^{−K}e^X and then for e^{X−K}e^{K−X_o}. The second commutator is exactly \([X,X_r]-[K,X_r]\) by algebra. Thus compared with e^{X_r}G the one-macro error is bounded by one half the sum of norms of [K,X], [X,X_r], [K,X_r]. This sharpening avoids an extra full [K,X] cost.

For any block-weighted cyclic shift, normalized trace norm is the average across source fibers of each block's trace norm normalized on that fiber. This follows by composing with a unitary cyclic shift: absolute value becomes block diagonal. Products of block-weighted shifts are of the same kind even with a nontrivial holonomy. For each of the four terms in KX and XK, normalized conditional block Hölder gives ≤w²M times the mean inverse spacing \(A_{P_d}=P_d^{-1}\sum_{j=1}^{P_d-1}|1-e^{2\pi i j/P_d}|^{-1}\). Hence half [K,X] costs \(4w²M A_{P_d}\).

For \([X,X_r]=[X_o,X_r]\) and \([K,X_r]\), same-edge forward/backward products vanish since the resonant and nonresonant supports are disjoint. Only products of adjacent edges remain (two shift orientations in each product). The source frequencies allowing those products occur with fraction 1/P_d. Without the denominator this gives half [X,X_r] cost ≤2w²M/P_d. With K, the nonresonant neighboring edge to a resonant one has primitive ratio, so its spacing is ≥4/P_d; hence half [K,X_r] costs ≤w²M/2. All estimates use matrix conditional normalized trace Cauchy, not a scalar-product shortcut. Overall per-step nuclear cost is

    w²M [4 A_(P_d) + 1/2 + 2/P_d].

The touched endpoints of resonant edges span a G-invariant subspace of rank ≤2N/P_d. Outside it e^{X_r}G=G with G^P_d=I. The rare trace differs from 1 by at most 4/P_d there for the projected rank contribution. Exact unitary telescope adds kP_d times the foregoing nuclear error.

## 4. Sum and exact scope

The different unsigned d-balls are disjoint; no word has two parents (apart from the empty word). The native plus and minus supports on the dominant rail are distinct torus cosets, so this unsigned assignment is well-defined. Summing the foregoing per-ball bounds, then restoring the original T22 product in each ball with Section 1, gives

\[
 |J_d-1|\le \frac{20}{p}+ kT w²\left[4A_{P_d}+\tfrac12+\frac{2}{P_d}+(p^{11-d}-1)\right].
\]
The right-hand side is rationally bounded via \(A_{P_d}\le\frac12 + H_{(P_d-1)/2}/\pi\le\frac12+(1+\log(P_d/2))/\pi\). For \(0<u≤\pi/2\), the bound csc u≤1/u+1 follows from \(\sin u≥u−u³/6≥u/(1+u)\). Use π>3 and log(P_d/2)<3.73d, whose rational exponential guard e^(373/100)>41 follows by a finite partial sum. This yields the stated numerical intervals. J10−J11 is exactly a disjoint mixed selector, not a difference of two nominal approximations: J10 includes all d11-confined words, and both counts use the same original effective chronological Taylor coefficients. Subtract the sharp centered bounds to get its absolute modulus <26 for k≤14 and <24 at k=13. The same-ball huge positive/negative sectors from earlier with arbitrary outside bath are not fully contained; the bare same-ball low-order subclasses are contained. Neither this bound nor J10−J11 isolates the unrestricted mixed-parent trace. There is still no controlled extrapolation to d far below 9 (the explicit grouping cost grows like p^(11−d)), and no finite rare true lower follows.



## 5. Positive subclass within the mixed selector

At k=13 the mixed selector J10−J11 contains a single positive degree-eight primitive class of size >2.12·10^17, so its all-order <24 bound forces comparably enormous negative mass within it. Take four positive dominant-rail roots x_i agreeing mod p^10 with four distinct colors mod p^11, and negatives z_i=x_i+p^17 a_i, a_i units modulo Q=p^16. Put x_i=x0(1+p^10 u_i), with u_i distinct mod p. Exact closure (2·10≥16 for the reciprocal expansion in the deep net) is Σa_i=0 mod Q and Σu_i a_i=0 mod p^6. No-opposite-pair primitive exclusion is imposed. Its ordered root/lift count before primitive exclusion is

    D=T(p−1)(p−2)(p−3)·p^(3·22) · (p−1)(p−3)·p^(2·5+3·10).

The root count is the native orbit size times three different deeper color choices and p^22 lifts per color. The unit rank-two kernel has (p−1)(p−3) choices mod p since its four forbidden coordinate lines are distinct; lift five more digits for the two equations and ten further digits with sum exact. To exclude a zero proper subset it suffices to exclude the three opposite pair partitions, each costing fraction ≤p^-10 by varying one high lift inside and one outside to preserve total; the low two-equation constraints remain fixed. Thus ≥D(1−3/p^10) choices survive.

Choose eight increasing distinct full turns and put both endpoints of each chunk adjacent in the marked chronology, positive first, four consecutive chunks. There are exactly binom(13,8) such choices per ordered root/lift list. Cross brackets of the deep net charges vanish. Although the general arbitrary alternating order phase need NOT be one at depth 10 (3·10<33), in this specific contiguous-chunk order the phase is e_Q(C Σ a_i/x_i)=1 by the exact linear closure: x_i^−1=x0^−1(1−p^10 u_i) mod Q and p^10 Σu_i a_i=0 mod Q. Thus this exact real degree-eight contribution is ≥binom(13,8)D(1−3/p^10)w^8>2.12·10^17. Distinct p^11 colors identify the four net pairs without double-counting, and imply each word lies in one parent d10 ball but not in a d11 ball. It is an actual once-counted subclass of J10−J11 for the effective T22 ordering, without outside-bath terms or separate tracker markers. Therefore the remaining words in the same mixed selector have real signed contribution <24−2.12·10^17. This rigorously exhibits cancellation across the genuinely mixed selector. It does not give the partner word partition achieving that balance or control words spanning distinct d10 parents.

## 6. Cancellation within the pure selector

Take d=11 and four deep primitive chunks as in the audited d-four-core theorem: all plus roots in one ball, distinct deeper colors, negative companions shifted by p^17 unit increments, exact rank-two closure. Its total ordered count with all-unit lifts is \(D=T(p-1)^2(p-2)(p-3)^2p^{3(32-d)+2(15-d)+3d}\). Primitive deletion proportion ≤\(3p^{-4}\) (matched two-set condition is already rarer), and if desired remove any equal slow residues with cost ≤\(1000/P\) by the earlier finite root-grid coupling. Require no bath at all. Choose 8 distinct chronological turns in \(\binom{13}{8}\) ways; place four matched pairs contiguously, each plus first, in any of 4! permutations. The 4! cancels the ordered-set denominator, and each placement has distinct slow times even before the optional residue cut. The exact core phase is one by the alternating primitive bracket calculation, and \(i^8=1\). Thus the positive real subclass Q is at least
\[
 D w^8 \binom{13}8(1-3p^{-4}-1000/P)>1.2663\cdot10^{14}.
\]
It is genuinely inside the same pure projected S, unlike a dressed marked class with arbitrary outside-ball bath. The full pure-ball pairable scalar minus the empty word has absolute value ≤\(T_d(e^{k^2w^2q}-1)<1.94\) at k13: every full label pair in a ball is distinct and visited once per period; summing its absolute balanced factorials gives a separate factor bounded by \(e^{k^2w^2}\), independent of how slow ties were ordered. Consequently the other pure-ball **nonpairable** terms alone have real sum \(<9.20+1.94-Q<-1.2663\cdot10^{14}\). This identifies the location (same pure-ball projection), not the mechanism or individual partner of the cancellation.

Numerical bounds can be replayed by exact Fraction arithmetic, with no simulation at dimension \(41^{33}\). The scope is projected algebra and the pure subtotal only. It must not be used to replace the full physical trace, an unrestricted effective bath, or a full canonical statistic.



## 7. Nonpairable compensation inside the mixed selector

At a fixed raw date each sign occurs once per turn, so the absolute
weight of all balanced opposite-label multiplicities, including the
empty word, is bounded by the exponential of the one-date pair mass
\(k^2w^2\). The precise argument uses
\(\sum_{r\ge0}(kw)^{2r}/(r!)^2\le e^{k^2w^2}\); expanding the independent
chronological exponentials preserves these absolute factorial bounds
even when several raw labels share an effective time. Raw transported
dominant labels are all distinct up to sign, so a pairable full-label
word is exactly of this type. Multiplying over \(p^{33-d}\) raw dates
and summing over \(T_d\) disjoint balls bounds the nonempty pairable
absolute sum by \(T_d(\exp(k^2w^2p^{33-d})-1)\).
At \(k=13,d=10\) this is less than 1.94 by the exact guard.
Since the mixed selector is a subset of the \(d=10\) subtotal and
does not contain its empty word, the mixed pairable part satisfies
the same absolute bound. After subtracting the positive subclass
of Section 5, the rest of the mixed *nonpairable* contribution has
real part less than \(-2.128\times10^{17}\) by the exact guard.
This complements, rather than replaces, the signed bound on the
whole mixed selector. Contributions joining distinct parent balls,
the other native rails, and the full physical trace are not covered.
