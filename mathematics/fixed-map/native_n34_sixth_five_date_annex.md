# Exactly five dates in the unweighted native sixth coefficient at level 34

**Claim:** BGS-TRACE-1009.
This annex continues [BGS-TRACE-1008](native_n34_sixth_date_sectors.md), whose verified main revision is [fefc15de](https://github.com/ChurilovMaksim/BGS/commit/fefc15debd1f00a76d60d9eea26a1a82aff96c51). It uses the same fixed map, zero character, original chronological time cut and global normalized matrix trace. The arithmetic companion is [the exact verifier](../../computations/verification/replay_native_n34_sixth_five_date_annex.cjs), with [reference stdout](../../evidence/research/native_n34_taylor_sectors/five_expected.txt). No spectral projection is used.

## 1. Statement

Let \(p=41,\ N=p^{34},\ \beta=N10^{-80},\ k=\lfloor(42000\beta^2)^{-1}\rfloor,\ m=5k\), and \(R=p^{33}\). The original centered kick is \(A\), the bare propagator is \(M\), and \(A_j=M^jAM^{-j}\). Put
\[
 K(\mathbf t)=\prod_{0\le j<m}^{\longrightarrow}e^{it_jA_j},\qquad
 K_0(\mathbf t)=e^{i\sum_{j<m}t_jA_j},\qquad E=K-K_0,
 \qquad\operatorname{tr}_N=N^{-1}\operatorname{Tr}.
\]
Write \(E_d\) for the homogeneous Taylor part of degree \(d\), and \(F_d\) for the part of
\[
 \operatorname{tr}_N(E_3^*E_3)+2\operatorname{Re}\operatorname{tr}_N(E_2^*E_4)
\]
with exactly \(d\) distinct dates, evaluated at \(t_j=\beta\).

**Finite theorem.** Decompose \(F_5=P_5+U_5\), where \(P_5\) retains the internally opposite-balanced double date and four singleton dates forming two literal adjacent inverse dimers. Then
\[
 -8.533\cdot10^{-24}<P_5<-8.527\cdot10^{-24},\qquad
 |U_5|<2.663\cdot10^{-16}.
\]
In particular
\[
 -2.662108\cdot10^{-16}< F_5 <2.662108\cdot10^{-16},
 \qquad
 F_3+F_4+F_5<-9.6139\cdot10^{-15}.
\]
The two-sided \(F_5\) estimate uses the individual rational majorants below, not the convenience bound \(2.663\cdot10^{-16}\). No sign for \(F_5\) alone is asserted. The result does not estimate the six-date sector, other date counts not displayed, the complete sixth coefficient, higher orders, projected/Zak versions, or any spectral limit.

## 2. Hermitian markers and exact disjoint decomposition

Use the Weyl basis and covariance of [FM-001](fixed_model_symmetry_theorem.md). Write \(W_u\) for the raw Weyl label, \(W_u^*=W_{-u}\), \(c_{-u}=\overline{c_u}\), and \(S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\) for the bare label action. At each date \(j\) and for each representative \(u\) of an unordered pair of opposite raw rails introduce **two independent real variables** \(x_{j,u},y_{j,u}\). Before any formal cancellation replace \(A_j\) by
\[
 {\cal A}_j=\sum_{u}\left[
     c_u(x_{j,u}+iy_{j,u}) W_{S^j u}
    +\overline{c_u}(x_{j,u}-iy_{j,u}) W_{-S^j u}\right].
\]
The two marked products are formally unitary because these generators are Hermitian. Over the complex coefficient field the invertible change from \(x,y\) to \(x+iy,x-iy\) makes the two signed raw rails independent monomial markers, with involution exchanging them. Hence one can select exact signed-raw occurrence counts *after* applying the formal identity
\[
 \operatorname{tr}_N[(K-K_0)^*(K-K_0)]
 =2-2\operatorname{Re}\operatorname{tr}_N(K_0^*K).
\]
Here \(\operatorname{Re}B=(B+B^*)/2\) in the formal ring (and conjugation on the scalar trace). Each sector below is invariant under simultaneous reversal of all raw signs with conjugation, so its monomial selector commutes with the real part. Since the marked \(E\) starts at degree two, the degree-six coefficient on the left is precisely the expression in §1. Set \(x=1,y=0\) only after selecting the raw and date monomials. Thus the product cancellation does not erase any selected word, and a balanced doubleton is not confused with two occurrences of the same raw sign.

Exactly five dates have degree pattern \((2,1,1,1,1)\). A doubleton is **balanced** if its two raw labels are exact opposites. Otherwise its raw sum \(D\ne0\) has components bounded by \(2,18\) and remains nonzero modulo \(p\). If the doubleton is balanced, trace closure forces the four singleton vectors to sum to zero. At the residue level, one opposite pair in this quartet forces the other pair. At the actual level, the same statement holds modulo \(N\). The following are therefore disjoint and exhaustive:

1. Balanced doubleton, both literal singleton inverse pairs: \(P_5\).
2. Balanced doubleton, no opposite singleton pair already modulo \(p\).
3. Balanced doubleton, opposite singleton pairs modulo \(p\), but not literally paired.
4. Nonopposite doubleton, without a restriction on singleton residue pairability.

## 3. Raw tags, interval completion and elementary root facts

### 3.1 Native split tags

Use \(\sqrt2\equiv17\pmod p,\ \lambda=3+2\sqrt2,\ \rho=\lambda^5\), with \(\log\rho=p\epsilon\) and \(\epsilon\) a unit. The order and original Weyl normalization are those in [BGS-TRACE-1008](native_n34_sixth_date_sectors.md#quantitative-actual-lag-bound). In split coordinates a tagged rail, with a fixed date residue \(r\in\{0,\ldots,4\}\), is
\[
 (X\rho^a,Y\rho^{-a}),\qquad 0\le a<k,\qquad j=5a+r.
\]
We use coordinates \(X=u+\sqrt2v,\ Y=u-\sqrt2v\) at residue zero and their actual diagonal Cartan transports. A common unit in the alternating form is unchanged by these transports. The split product \(XY=u^2-2v^2\) will be called the raw norm. Both split coordinates of every singleton rail are units. In particular its first split coordinate fixes its high clock at the required precision whenever the modulus of that clock exceeds the physical interval. The matrix \(S\) has exact order \(5\) modulo \(p\), and \(\rho\) generates the principal units at all displayed levels; a principal congruence modulo \(p^j\) is a high-clock congruence modulo \(p^{j-1}\).

For complete reproducibility, put \(r(b)=4,2,-1,-2,-1\) at \(|b|=0,1,6,7,8\), respectively, and zero otherwise. For \(-1\le u\le1,\ -9\le v\le9\), the raw numerators \(4000c_{(u,v)}\) are
\[
 \begin{cases}
 -3r(v)-4iu\,r(v), &u\ne0,\\
 2000\,1_{|v|=7}+100r(v)-400\,1_{v=0}
     +5i[r(v+1)-r(v-1)],&u=0.
 \end{cases}
\]
Zero numerators are removed. This is the literal table from [TRACE-939](physical_native_bare_canonical_curvature.md) in the convention of TRACE-1008. There are 32 rails and
\[
 S_0:=\sum_{\{u,-u\}}|c_u|^2={6603300\over2\cdot4000^2},
 \qquad \sum_u|c_u|<1.151.
\]
A residue tag means a raw rail **and** a date residue; there are 160 singleton tags, with 150 distinct split residue vectors. When computing positive weights, the verifier uses the exact rational upper \(\lceil10^6|4000c_u|\rceil/(4000\cdot10^6)\), found by integer square root.

For an actual fixed vector that is nonzero modulo \(p\), the [incomplete lag estimate of TRACE-1008](native_n34_sixth_date_sectors.md#quantitative-actual-lag-bound) at minimum split valuation zero gives the directed bound
\[
 B_*=10p^{23}\left(127+{m+4\over5R}\right).
\]
This particular formula uses the exact period \(p^{33}\) in each of the five clock residues. It applies to every actual consecutive time interval of length at most \(m\).

### 3.2 Affine high-digit interval upper

This lemma is used with \(P=p^r,\ 1\le r\le16\). Suppose a source clock and a target clock lie in prescribed integer intervals. Split the source into \(a=a_0+P t\), and suppose at the required coarser modulus \(P^2\) its unique target graph has the form
\(G(a)\equiv G(a_0)+P v(a_0)t\bmod P^2\).
Suppose each corresponding source/target high-digit interval has length at most \(L<P\). There are at most \(n_0\) eligible base residues \(a_0\bmod P\), and no slope \(v(a_0)\bmod P\) occurs more than \(\mu\) times among them. The number of graph points in the original intervals is at most
\[
 \frac{n_0 L^2}{P}+\mu\left(P\,61^2+16L\,61\right).                 \tag{1}
\]
To prove this, fix \(a_0\); the two high-digit indicators are intervals in \(\mathbb Z/P\), up to a translate. Unnormalized interval Fourier coefficients have modulus at most \(f(0)=L,\ f(h)=\min(L,P/(2|h|_P))\) for \(h\ne0\), by the geometric series and \(|\sin(\pi h/P)|\ge 2|h|_P/P\). Completion of the affine high-digit relation gives the upper \(L^2/P+P^{-1}\sum_{h\ne0} f(h)f(hv)\), independent of the affine intercept. For \(g_h=\gcd(h,P)\), multiplication by \(h\) hits each multiple of \(g_h\) exactly \(g_h\) times, so
\[
 \sum_{v\bmod P}f(hv)\le g_h L+61P.
\]
Indeed the nonzero part of the harmonic sum on the progression is at most \(P(1+\log P)<61P\); \(1+16\log41<61\). The same harmonic estimate gives \(\sum_{h\ne0}f(h)\le61P\). Splitting by \(v_p(h)=0,\ldots,r-1\) gives \(\sum_{h\ne0}g_h f(h)\le r\cdot61P\): on each such class the factor \(g_h\) cancels the scale in \(P/(2|h|_P)\). Summing over base residues and using \(r\le16\) proves (1).

In the smooth branches below a target high clock is the principal logarithm of its first split coordinate relative to its tag, divided by \(\log\rho\). The ordinary Hensel implicit solution on the principal disk has integral Taylor coefficients before this one log division, apart from the usual logarithm denominators. Composition with \(\rho^a\) gives a coefficient of degree \(n\ge1\) of valuation at least \(n-1-v_p(n!)\): this follows from expanding in the natural log first (its \(n\)-th formal derivative is integral), and inserting \(p\epsilon\). In particular all terms of degree at least two in the increment \(P t\) vanish modulo \(P^2\). The first derivative is integral, and if the second natural-log jet of the target log is a unit, then \((G'(a)-G'(0))/p\) reduces to an affine unit times \(a\) modulo \(p\). Its remaining power-series terms are \(p\)-divisible after this division. Digit-by-digit lifting, or the contraction after subtracting its linear part, gives a bijection modulo every power of \(p\). Thus the original slopes fill one mod-\(p\) coset with multiplicity \(p\) on the base residues modulo \(P\), and (1) may be used with \(n_0=P,\mu=p\). For the second-root branch below we instead bound multiplicity explicitly. All applications count original clocks in original intervals; discarding finer congruence digits increases only a positive upper.

### 3.3 Pair equations and quadratic root counts

If two target split vectors with norms \(a,b\) must sum to \((s,t)\), their first coordinates satisfy \(x+y=s\) and
\[
 t x^2+(b-a-ts)x+as=0.                                             \tag{2}
\]
It follows from \(a/x+b/(s-x)=t\). We use it only where the actual first coordinates are units. When \(t\) is a unit, completion of the square gives discriminant \(\Delta=(st-a-b)^2-4ab\).

Here are the exact root-neighborhood rules used below. In modulus \(p^n\) a square equation with nonzero discriminant valuation \(2e<n\) has no roots or unit-normalized roots in at most two classes modulo \(p^{n-e}\). This follows by dividing the unknown by \(p^e\) and Hensel lifting the unit square roots. An odd valuation below \(n\) gives no roots, and vanishing modulo \(p^n\) gives one central class modulo \(p^{\lceil n/2\rceil}\). Equivalently, if two exact roots are already known and their difference has valuation \(v<n/2\), the roots of the product equation modulo \(p^n\) lie within \(p^{n-v}\) of one of them: away from both such neighborhoods the smaller root distance is at most \(v\), and the valuations cannot add to \(n\). At coalescence both candidates belong to the same central ball. These rules also bound roots of a unit-leading quadratic modulo \(p^{2j}\) by at most two classes modulo \(p^j\). Passing from a first-coordinate class modulo \(p^j\) to high clock reduces its exponent by one, by §3.1. The second target is then uniquely determined if physically present.

## 4. Balanced doubletons: word collection and the literal paired face

Fix the four distinct singleton dates in increasing order and name their letters \(A,B,C,D\) in that order. Write \(X\) for the doubleton date. All uses of these symbols in this section denote formal date letters, not new kicks. In the expansion of \(2-2\operatorname{Re}\operatorname{tr}_N(K_0^*K)\) let \(b\) be the occurrence counts in the chronological suffix \(K\), and \(a=(1,1,1,1,2)-b\) those in the \(K_0^*\) prefix. For each distinct ordered prefix of multiset \(a\), followed by the single increasing suffix of counts \(b\), the real-trace coefficient multiplied by \(720\) is
\[
 {1440(-1)^{|a|}\over |a|!\prod_i b_i!}.                            \tag{3}
\]
Indeed \((-i)^{|a|}i^{6-|a|}=-(-1)^{|a|}\), and the loss has outer factor \(-2\). The formula uses the real part of the full complex raw-weighted trace, not just of its Weyl phase.

An internally balanced \(X\) has labels \(u,-u\) and fixed positive scalar mass \(|c_u|^2\) per unordered pair before the two orientations are collected. If the two \(X\)'s are cyclically adjacent, delete them as inverse Weyls and rotate the remaining word to start at \(A\). Otherwise rotate similarly, and record the subset of singleton letters enclosed by the two \(X\)'s. The additional exact Weyl phase is the character of the wedge of \(S^j u\) with the sum of those labels, in the convention of TRACE-1008. To verify the normalization, in the half-sum of ordered Weyl wedges the interposed subset contributes the same signed term from both \(u\) and \(-u\); the other singleton labels do not change this phase because their total is the negative of that subset total. Exchanging the two orientations replaces the subset by its complement, hence conjugates this additional phase. The singleton scalar product may be complex. We do not identify a cyclic order with its reversal.

Thus the exact adjacent coefficients are collected by cyclic singleton order, and crossed coefficients by cyclic singleton order **and subset**. Enumerating all \(0\le b_i\le (1,1,1,1,2)_i\), all distinct prefix permutations and the two orientations in (3) gives the following absolute masses, with denominator \(720\):
\[
\begin{array}{c|rrrrr}
\text{position of }X\text{ among the singletons}&0&1&2&3&4\\ \hline
\text{adjacent}&2880&6240&6480&6240&2880\\
\text{crossed}&11280&12720&12960&12720&11280
\end{array}
\]
The verifier implements exactly this collection: it adds twice (3) to the adjacent cyclic-word key if the enclosed subset is empty or full, otherwise it adds (3) separately to the subset and complement keys. In particular the adjacent maximum is \(9\), the crossed maximum is \(18\), and the sum of crossed masses over the five gaps is \(254/3\). The five admissible interval cuts for \(j\) are disjoint.

### Literal aliases and \(P_5\)

The exact raw tag replay checks all \((u,v,r)\) with \(S^r u\equiv v\bmod p\) for \(r=0,\ldots,4\). There are 32 actual shifts of size zero and two each of sizes \(1\) and \(-1\); each congruence has exactly one such integer shift of the indicated residue. Together with the principal order and unit split coordinate from §3.1 this list forbids all other aliases in the time window \(m<5p^{32}\). Negating a raw rail gives another raw rail. Consequently if two distinct singleton dates are exact opposite Weyls they are adjacent physically. Pairing the four chosen singleton dates by adjacent dimers is unique: the smallest singleton date must pair with its successor. At the two edges where \(S(1,-1)=(-1,-1)\) and \(S(-1,1)=(1,1)\), the two orientations yield the exact opposite-mass coefficient
\[
 {(-6-8i)^2+(-6+8i)^2\over 4000^2}=-w,\qquad w={56\over4000^2}.
\]
This is the alias computation in [TRACE-1008](native_n34_sixth_date_sectors.md#the-leading-positive-contribution-with-both-double-dates-balanced).

Keep only the two effective inverse rails at **each** of the two dimers when extracting this marked monomial. The two retained Hermitian adjacent factors commute, so they merge in the ordered product and in the comparison exponential. The two mergers are simultaneous and do not require commuting unrelated factors, even if the dimers are consecutive. The coefficient linear in both original date variables at a dimer is obtained by expanding the opposite mass of that merged factor. A balanced doubleton at the remaining date is unchanged. The balanced three-date kernel from [TRACE-1008](native_n34_sixth_date_sectors.md#exact-factor-for-three-opposite-pairs) is therefore multiplied by \(w^2S_0>0\). Its sign is pointwise nonpositive after orientation averaging.

The exact count of dimer pairs on the nonperiodic path is \(\binom{m-2}{2}\): for starts \(i<j\) there is the condition \(j\ge i+2\), so compress the second start by one. The free double date supplies \(m-4\) choices. Set
\[
 C_5=(m-4)\binom{m-2}{2},\qquad D_5=3\binom m3-C_5=3(m-2)^2.
\]
Use the first date of each dimer for the effective time. This embeds the configurations into triples with a mark at the original free double date; the omitted number is exactly \(D_5\). Define the public TRACE-1008 upper parameters
\[
 B_0=10p^{23}\left(127+{m+4\over 5p^{26}}\right),\qquad
 D_0=\binom m2 B_0+m^2\left(1+{m\over 5p^7}\right).
\]
The orientation-averaged three-date kernel has constant part \(-4\), nonconstant coefficient absolute sum \(12\), and absolute supremum \(32/3\). On all marked triples the signed shape discrepancy is at most \(36D_0\) by [the public lag summation](native_n34_sixth_date_sectors.md#summation-and-the-other-three-date-words), uniformly in the chosen types of the three rails. Removing the omitted triples adds at most \((32/3+4)D_5\). After multiplying by \(\beta^6\), the center and error interval for \(P_5\) are thus
\[
 -4\beta^6w^2S_0 C_5,\qquad
 \bigl|\mathrm{error}\bigr|\le
  \beta^6w^2S_0\left(36D_0+\frac{44}{3}D_5\right).                 \tag{4}
\]
This proves the paired interval in §1 once the rational constants are checked.

## 5. Balanced doubleton with no opposite singleton residues

Every proper nonempty subset of the four singleton residue vectors is nonzero modulo \(p\): a triple is negative of the fourth, and the two-element case is the hypothesis. Thus the crossed extra Weyl phase in §4 is an actual primitive lag phase. At fixed four singleton dates and raw assignment, apply \(B_*\) separately to the actual consecutive interval in each of the five gaps; the grouped subset coefficients and cyclic singleton phase are constant on that interval. The adjacent part is bounded by the maximum \(9\) times at most \(m\) remaining dates. No sign hypothesis on the singleton scalar product is needed.

We require a positive count of eligible singleton quadruples with literal closure. The residue replay retains tag multiplicity and uses equal sums of two tagged vectors, negating the second pair. It finds 283,440 ordered tags with four slopes, 177,000 with three slopes, and 8,880 with one slope; there are no two-slope rows in this class. Here slope is \(Y/X\). The 469,320 tagged rows correspond to 15,650 sorted unordered residue multisets.

**Nonparallel rows.** For every three- or four-slope row the verifier finds an ordering of its labels as \(u+v=g+h\), the last two sign changed, with a simple target root and nonzero log curvature. The explicit test is as follows. After diagonal rescaling by the first source coordinate, the first source coordinates are \(1,y\) and the target coordinates \(z,1+y-z\). With respective norms \(q_a,q_b,q_c,q_d\), (2) reads
\[
 F(y,z)=(q_a y+q_b)z^2+
 \bigl[(q_d-q_c)y-(q_a y+q_b)(1+y)\bigr]z+q_c y(1+y)=0.
\]
Check \(F_z\ne0\bmod p,\ z_y=-F_y/F_z,\
 z_{yy}=-(F_{yy}+2F_{yz}z_y+F_{zz}z_y^2)/F_z\), and
\[
 (y\partial_y)^2\log z
 ={y z_y\over z}+{y^2 z_{yy}\over z}
       -\left({y z_y\over z}\right)^2\ne0\bmod p .
\]
This is a finite exhaustive check on raw residue vectors, not on model samples of physical clocks. The simple root gives a unique Hensel target in its prescribed residue; the actual relative-clock source and target intervals have length at most \(2k+3\) after freezing the first source date. Use \(P=p^{16}\) and \(L=2k/P+4\). The other target is unique if present. Equation (1) gives a per-tag quadruple upper
\[
 C_{\rm good}=k\left[L^2+pP\,61^2+16pL\,61\right].                  \tag{5}
\]

**Parallel rows.** For each of the two tagged pairs, count the collisions of its own two-vector sum modulo \(R\); Cauchy--Schwarz controls the paired meeting count by the geometric mean of these two self-energies. The source pair sum has both coordinates units, because the two residues have the same unit slope and are not opposites. At fixed source pair \(X,Y\), equation (2) has one known root \(X\). The difference from its second root, up to a unit, is \(q_bX^2-q_aY^2\): indeed the derivative of (2) at \(X\) is \((q_a/X+q_b/Y)(X-Y)+q_b-q_a=(q_bX^2-q_aY^2)/(XY)\). If that gap has valuation \(v\), capped at 16, §3.3 at modulus \(R=p^{33}\) gives at most two neighborhoods for the alternative first-coordinate root modulo \(p^{33-v}\), with the central coalescent ball included. Hence there are at most \(2(1+kp^v/P^2)\) alternative high dates; the other is unique. For any \(j\le16\), the condition \(q_bX^2-q_aY^2\equiv0\bmod p^j\) fixes \(Y\) to at most one class within its specified unit residue, by the simple unit square root. At fixed first source date this gives at most \(1+k/p^{j-1}\) second source dates. Summing \(p^v=1+\sum_{j=1}^v(p^j-p^{j-1})\) shows
\[
 \sum p^v\le 641 k^2+(P-1)k.
\]
Therefore each pair self-energy, and so the matching parallel row, is at most
\[
 C_{\rm par}=2k^2(1+641k/P^2+1/P).                                 \tag{6}
\]

Let \(W_{\rm good},W_{\rm par}\) be the upper weighted sums of products of the four tag magnitudes, as defined in §3.1. The residue replay verifies \(W_{\rm good}<2.883429,\ W_{\rm par}<0.017843\). The weighted increasing quadruple bound is
\(C=(W_{\rm good}C_{\rm good}+W_{\rm par}C_{\rm par})/24\).
Indeed the original weighted set with distinct singleton dates has a free permutation action on the four slots; divide that exact symmetric count by \(4!\) before enlarging to all tagged copies for the positive upper, not each individual fixed row. Combining the actual gap bounds gives
\[
 |U_{5,\mathrm{no\ opp}}|
 \le\beta^6 S_0\bigl(9m+(254/3)B_*\bigr) C
 <1.866\cdot10^{-16}.                                              \tag{7}
\]
The crossed part alone is less than \(1.086\cdot10^{-21}\). This stationary bound is not used for crossed subsets of nonprimitive residue in the next section.

## 6. Balanced doubleton with opposite singleton residues, excluding literal pairs

By §4 the exact inverse aliases have already been counted in \(P_5\). If the two singleton opposite pairs modulo \(p\) lie on distinct slopes, choose one source of each slope, and negate the target pair to solve a sum equation. The actual negatives of the two sources are in the prescribed target residue disks. The determinant for the two first coordinate variables is a unit since the slopes are distinct. Hensel uniqueness says that these are the only exact target values in the disks, so this row either supplies a literal pairing or has no physical solution. It has no residual contribution. No enlargement of the time cut is needed for this exclusion.

Only parallel tagged quartets remain. Choose one source of each norm if their norms differ; if the norms agree, choose two of the same sign of the first residue (the residues under that norm on its slope differ only by sign). Then the sum is primitive, with both split coordinates units. Freeze the first source date and normalize its first coordinate to 1. Let \(y\) be that of the other source, \(a,b\) the two norms, and \(z,1+y-z\) first coordinates of the targets after negation, in the same norm order. Equation (2) now has the exact roots
\[
 1,\qquad z_2(y)={ay(1+y)\over ay+b}.
\]
The denominator is a unit because \(b\equiv ay^2\bmod p\) and \(1+y\) is a unit. The unit \(c\) with \(c^2=b/a\) in the prescribed \(y\) class is uniquely defined. The root separation has valuation \(s=v_p(y-c)\ge1\), using
\(z_2-1=(ay^2-b)/(ay+b)\).
With \(s_c=\min(s,17)\), §3.3 gives at most two target balls modulo \(p^{34-s_c}\) in split coordinate, hence the clock modulus \(p^{33-s_c}\). For each \(j\ge1\) and fixed first source date, \(s\ge j\) restricts the second high clock to at most one class modulo \(p^{j-1}\), thus at most \(1+k/p^{j-1}\) physical values.

**Equal norms.** Both exact roots give literal paired quartets (the second root is \(y\)). In a prescribed target tag the exact counterpart of its corresponding source occurs within one physical date, by the alias replay. Its high date is therefore in \([-1,k]\), including when the counterpart is outside the physical interval. Near one root the number of *nonzero* congruent changes of high date is at most \(2(k+1)p^{s_c}/R\); the factor two allows either side of the excluded counterpart. Use both root neighborhoods and the threshold sum
\[
 \sum p^{s_c}\le
 p k^2+\sum_{j=2}^{17}(p^j-p^{j-1})\,k(1+k/p^{j-1})
 \le681k^2+kp^{17}.
\]
This gives \(C_{\rm eq}\le4(k+1)(681k^2+kp^{17})/R\) for the residual row. Coalescence does not invalidate this upper.

**Unequal norms, \(s\ge4\).** Keep both roots for an upper. The analogous count from depth four is at most \(k(1+k/p^3)\) source pairs, with weighted \(p^{s_c}\) sum at most \(561k^2+kp^{17}\) by the same telescoping beginning with \(p^4 k(1+k/p^3)\). Thus
\[
 C_{\rm deep}\le 2k(1+k/p^3)+(2k/R)(561k^2+kp^{17}).               \tag{8}
\]
For \(s=1,2,3\) the first root is literal, and its nonzero congruent changes have period at least \(p^{30}>k+1\), so none are physical. Only the second-root branch remains.

For \(s=1,2,3\), write \(P_s=p^{\lfloor(33-s)/2\rfloor}\) and \(L_s=2k/P_s+4\). The source and target relative high clocks are restricted to actual intervals of length at most \(2k+3\). Retain the target congruence modulo \(P_s^2\), weaker than the native clock congruence; the target slope in the source high clock is
\[
 D(y)=1+\frac{(b-a)y}{(1+y)(ay+b)}.
\]
It follows from logarithmic differentiation of \(z_2(y)\). Let \(F(y)=(1+y)(ay+b)\). Direct subtraction gives
\[
 D(y)-D(y')=\frac{(b-a)(y-y')(b-ayy')}{F(y)F(y')}.
\]
The prefactors are units (unequal native norms are distinct already modulo \(p\), checked from the twelve classes), and the roots \(y,c^2/y\) are separated at valuation \(s\). If \(r=\log_pP_s>2s\), the two root-neighborhood argument puts \(y'\) in two balls modulo \(p^{r-s}\); each yields at most \(p^s\) residues modulo \(P_s\). A \(y'\) residue has at most \(p\) preimages in the base high-clock residues modulo \(P_s\). Thus slope multiplicity is at most \(2p^{s+1}\), uniformly with the actual depth restriction. The latter is constant on base residues modulo \(P_s\), and at most \(P_s/p^{s-1}\) of them are eligible. Applying (1) with these counts gives
\[
 C_s\le k\left[\frac{L_s^2}{p^{s-1}}
       +2p^{s+1}P_s\,61^2+16\cdot2p^{s+1}L_s\,61\right].           \tag{9}
\]
The division in the nonoscillatory term is by actual eligible bases, not by an independence assumption.

The parallel opposite-pairable residue replay finds 900 equal-norm and 5,880 unequal-norm ordered rows, with upper raw masses \(W_{\rm eq}<1.230403,\ W_{\rm une}<0.093318\). It also counts the excluded 9,000 mixed-slope equal-norm and 80,520 mixed-slope unequal-norm tagged rows. Set \(C_{\rm une}=C_{\rm deep}+\sum_{s=1}^3 C_s\). The weighted increasing quadruple bound is
\((W_{\rm eq}C_{\rm eq}+W_{\rm une}C_{\rm une})/24\), by the same free permutation argument as in §5. The word masses in §4 give \(27\) as an absolute bound at each remaining double date. There are at most \(m\) of those dates, so
\[
 |U_{5,\mathrm{opp\ residue}}|
 \le\beta^6 S_0\,27m\,
       {1.230403\,C_{\rm eq}+0.093318\,C_{\rm une}\over24}
 <2.015\cdot10^{-18}.                                              \tag{10}
\]

## 7. Nonopposite doubletons

The doubleton is now one effective vector \(D=u+v\ne0\) at its date, with an ordered raw pair fixed. Its residue tag consists of that ordered raw pair and its date residue. Treat it as one date in the closure count, not as an independently placed second label. The modulus of the word phases is one; we bound positive literal closure counts in three disjoint cases.

### 7.1 Singleton slopes not all parallel

Choose independent singleton target vectors \(z,w\); both their split coordinates are units. The unknown target first coordinates have unit implicit Jacobian. Among the three remaining source vectors (the other two singleton vectors and the doubleton), at least one choice of varying source has nonzero log curvature for one of the two targets.

Indeed vary the Cartan parameter of a source \(v\) before inserting the factor \(\log\rho\). The first log derivatives \(t_z,t_w\) of the target first coordinates obey
\(t_z z+t_w w=-v\), since the common derivative involution \((X,Y)\mapsto(X,-Y)\) cancels. If both second log derivatives vanish modulo \(p\), the second derivative of closure gives \(t_z^2 z+t_w^2 w=-v\). Independence forces \(t_z,t_w\in\{0,1\}\). The source is nonzero modulo \(p\), so its possible values in that event are \(-z,-w,-z-w\). If this happened for all three choices, their multiplicities \(i,j,\ell\) in this list would satisfy \(i+\ell=j+\ell=1\) by total closure, but also \(i+j+\ell=3\). Their magnitudes are less than \(p\), so these cannot hold even modulo \(p\). This proof remains true when the doubleton has only one unit split coordinate: its varying parameter is the Cartan time, not the logarithm of its first coordinate.

Freeze the other two sources (at most \(k^2\) choices). Keep the original intervals for the varied source and the selected curved target, each of length at most \(k\); the other target is unique if admissible. With \(P=p^{16},\,L=k/P+4\), (1) now gives the per-row bound
\[
 C_{\rm np}\le k^2\left[L^2+pP\,61^2+16pL\,61\right].               \tag{11}
\]

### 7.2 Parallel singleton slopes, with actual separation depths 1, 2 or 3

The doubleton must have the same unit slope modulo \(p\), since the total residue is zero and its vector is nonzero. Its two split coordinates are therefore units. For an actual closed tuple set \(\ell=\min_{i,j}v_p(\eta_i-\eta_j)\), where \(\eta_i=Y_i/X_i\) are the five actual slopes. Here \(\ell\in\{1,2,3\}\). Split each high clock \(a_i+p^\ell t_i\) with \(0\le a_i<p^\ell\), and write \(X_i,Y_i\) for its split coordinates at \(a_i\). The slope residues modulo \(p^{\ell+1}\) are unchanged by this split. Fix one low clock (\(p^\ell\) choices). A common slope modulo \(p^\ell\) determines the other low clocks modulo \(p^{\ell-1}\), by the order of \(\rho^{-2}\) in the principal units. Each has one remaining base-\(p\) digit. The first coordinate closure modulo \(p^{\ell+1}\) fixes one of those four digits: its coefficient in that congruence is a unit times \(p^\ell\), and its dependence at this precision is linear. So there are at most \(p^{\ell+3}\) low tuples.

Choose a common slope lift \(c\bmod p^\ell\), put \(\kappa=p^{\ell+1}\epsilon\), and use the necessary closure congruences
\[
\begin{split}
 F_1(t)&=p^{-\ell-1}\sum_i X_i e^{\kappa t_i}
                  \equiv0 \pmod{p^{33-\ell}},\\
 F_2(t)&=p^{-2\ell-1}\sum_i
      \bigl(Y_i e^{-\kappa t_i}+cX_i e^{\kappa t_i}\bigr)
                  \equiv0 \pmod{p^{33-2\ell}}.                    \tag{12}
\end{split}
\]
If one of the constant numerators fails its divisibility, the low tuple cannot contribute. Otherwise both series are integral. The linear part of the second numerator gains \(p^\ell\) from \(cX_i-Y_i\); higher terms have their required divisibility from \(v_p(\kappa^j/j!)=j(\ell+1)-v_p(j!)\). We may solve both equations at the common smaller modulus \(p^{33-2\ell}\).

The effective gradient columns modulo \(p\) are \(\epsilon w_i\), with
\[
 w_i=\left(X_i,\ (cX_i-Y_i)/p^\ell\right).
\]
Their sum vanishes by the two constant congruences, and at least two directions differ because the actual separation depth is exactly \(\ell\). Two independent columns must be singleton columns, since otherwise the doubleton alone would be off the common singleton line, contradicting the zero sum. Thus the two singleton targets are analytic high-clock functions of the three free high clocks, by an invertible linear reduction and Hensel lifting. The physical clock length \(K_\ell=\lceil k/p^\ell\rceil\) is less than the solving modulus, giving at most one target pair.

There is genuine curvature on this rescaled graph. Modulo \(p^2\), the equations (12) are affine plus \(p\) times a quadratic. After division by \(p\), the diagonal second derivatives modulo \(p\) are zero for \(F_1\) and \(2c\epsilon^2X_i\) for \(F_2\); cross derivatives vanish. On the tangent kernel \(\mathcal K=\{v:\sum_i w_iv_i=0\}\), of dimension three, the quadratic form \(\sum_i X_i v_i^2\) cannot be identically zero. It is induced by a nondegenerate diagonal form in dimension five, so polarization would place \(\mathcal K\) inside its two-dimensional orthogonal complement. Consequently in the tangent directions of the three free coordinates, a free coordinate direction or the sum of two of them gives a nonzero quadratic evaluation. The implicit differentiation of (12) then gives some target's second derivative divided by \(p\) a unit. Equivalently, solving the affine plus \(p\) times quadratic system modulo \(p^2\) gives a target affine plus \(p\) times a quadratic, with this second jet. Along the chosen free line its slope fills a mod-\(p\) coset with multiplicity \(p\), as in §3.2.

For a coordinate line there are at most \(K_\ell^2\) values of the frozen free variables; for a sum of two coordinate directions freeze their integer difference (fewer than \(2K_\ell\) possibilities) and the other free variable. The actual source interval is an intersection of original high-clock intervals and has length at most \(K_\ell\). The target interval has the same length upper. With \(P_\ell=p^{16-\ell}\), \(L_\ell=K_\ell/P_\ell+4\), applying (1) through the modulus \(P_\ell^2\) yields
\[
 C_\ell\le 2p^{\ell+3}K_\ell^2
       [\,L_\ell^2+pP_\ell\,61^2+16pL_\ell\,61\,].                 \tag{13}
\]

### 7.3 Parallel depths at least four, including exact coincident slopes

Choose a nonopposite singleton pair modulo \(p\) as targets. Such a pair exists because there are four nonzero residues in odd characteristic. Among the three remaining source vectors choose a nonopposite pair of residues to freeze; the third source has unit first coordinate \(y\). Nonopposition of a parallel pair implies both split coordinates of its sum are units. Since the slopes are congruent modulo \(p^4\), conditional on the first frozen date each other date is in a specified high-clock class modulo \(p^3\). With \(J=1+k/p^3\), there are at most \(kJ\) frozen pairs and at most \(J\) initial choices of the third source date.

Write \((S_1,S_2)\) for the target sum and \(a,b\) for the target norms. Both target sums are units from the chosen pair. The discriminant of (2) is
\(\Delta=(S_1S_2-a-b)^2-4ab\).
As a polynomial in \(S_1S_2\) its relevant root modulo \(p\) is simple: it is a root since the target residues are parallel, and the derivative is \(2(S_1S_2-a-b)\ne0\bmod p\) since \(ab\) is a unit. Thus \(\Delta\equiv0\bmod p^{2j}\) fixes \(S_1S_2\bmod p^{2j}\) in its specified residue class. With two sources frozen the product \(S_1S_2\) has the exact form \(A y+B/y+C_0\) with both \(A,B\) units, because the frozen source sum has two unit coordinates and the remaining source has unit norm. Multiplication by \(y\) gives a unit-leading quadratic. By §3.3 there are at most two classes modulo \(p^j\) in \(y\), hence at most two high-clock classes modulo \(p^{j-1}\). If \(e=\min(\lfloor v_p(\Delta)/2\rfloor,17)\), for a fixed frozen pair the weighted sum over eligible third dates is bounded by
\[
 \sum p^e\le p^4J+
        2\sum_{j=5}^{17}(p^j-p^{j-1})(1+k/p^{j-1})
 \le 2p^{17}+1081k.
\]
For each source triple equation (2) gives at most \(2(1+kp^e/R)\) first-target dates by the root-neighborhood rule at \(p^{34}\); the second target is then unique. This includes the central ball at zero discriminant. Thus
\[
 C_{\infty}\le
 kJ\left[2J+\frac{2k}{R}(2p^{17}+1081k)\right].                    \tag{14}
\]

### 7.4 Weighted coefficient bound

The 32 rails produce 992 ordered nonopposite raw pairs, and hence 4,960 doubleton tags. The replay verifies 630 distinct effective doubleton residue vectors and 80 tags with one split coordinate zero, all in §7.1. Convolve the exact upward-rounded singleton weight array four times and the doubleton array once at zero in \((\mathbb Z/p)^2\); for the parallel part carry out the same convolution separately on each slope line. This gives
\[
 W_{\rm all}<14.782059,\qquad W_{\parallel}<0.494754,\qquad
 W_{\rm np}<14.287306 .
\]
The nonparallel weight is the difference of the two **exact sums of the same rounded positive array**, not a subtraction of upper inequalities.

For fixed formal counts \(d=(2,1,1,1,1)\) and fixed ordered raw pair, assign its labels to the two occurrences in order. The absolute factorial sum of all the real-trace terms for that assignment is
\[
 2\prod_{i=1}^{5}\sum_{a_i+b_i=d_i}\frac1{a_i!b_i!}
   =2\prod_i\frac{2^{d_i}}{d_i!}=64 .
\]
This follows from (3), since the number of distinct prefix words is \(|a|!/\prod_i a_i!\). It includes placements of both repeated labels on either shore. Both orders of two distinct raw labels are already present in the ordered tag weight; a repeated identical label has one order. The chronological singleton action is again free, giving \(1/24\). The doubleton was an independent date in the five-clock count, so no additional sum over a doubleton gap is made. We obtain
\[
 |U_{5,\mathrm{unbalanced}}|\le
 \beta^6\frac{64}{24}\Bigl[
 W_{\rm np}C_{\rm np}
   +W_{\parallel}(C_1+C_2+C_3+C_\infty)\Bigr]
 <7.761\cdot10^{-17}.                                              \tag{15}
\]

## 8. Exact recombination and reproduction

Add (7), (10) and (15) in exact rational arithmetic and use (4) with directed endpoints. Denote the resulting unpaired upper by \(U\). The companion replay checks
\[
 U<2.662108\cdot10^{-16},\qquad
 -0.000000000000000266210789748868
       \le F_5\le
  0.000000000000000266210772689251 .
\]
The displayed endpoints are rounded outward on a decimal grid of step \(10^{-30}\). In particular \(F_5\) may have either sign on these estimates. The directed upper for \(F_3+F_4\) is recomputed from the public [TRACE-1008 verifier](../../computations/verification/replay_native_n34_sixth_date_sectors.cjs) formulas, using the unrounded \(B_0,D_0\), its three-date nonopposite error and its complete four-date alias and other-term upper. Adding the present directed five-date upper gives
\[
 F_3+F_4+F_5\le-0.000000000000009613993851000491
              <-9.6139\cdot10^{-15}.
\]
Neither a weighted projection nor a lower bound for the full signed remainder is involved.

Run **node computations/verification/replay_native_n34_sixth_five_date_annex.cjs** from the repository root and compare its output with the linked reference stdout. The verifier derives the finite raw tag ledger, alias classes, curvatures, and word coefficient masses; uses integer cross-products for all inequalities; and renders final interval endpoints outward. Its role is to reproduce the finite arithmetic used above, not to simulate the \(N\)-dimensional map or prove an all-order Taylor remainder.
