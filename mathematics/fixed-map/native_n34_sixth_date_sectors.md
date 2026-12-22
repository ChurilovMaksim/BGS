# Opposite signs of the native three- and four-date sixth coefficients

**Claim:** BGS-TRACE-1008.
## Statement and normalization

Use the zero-character quantum map and its raw modular Weyl convention from
[FM-001](fixed_model_symmetry_theorem.md). Put
\[
  p=41,\qquad N=p^{34},\qquad \beta=N10^{-80},\qquad
  m=5\left\lfloor(42000\beta^2)^{-1}\right\rfloor .
\]
Let \(A_j=M^j A M^{-j}\), where \(A\) is the original centered kick. Use real formal variables \(t_j\). The
[increasing chronological product](frozen_spectral_flow_controls.md#powers-are-ordered-products-of-conjugated-kicks)
and its unordered comparison, with a formal variable at each date, are
\[
 K(\mathbf t)=\prod_{0\le j<m}^{\longrightarrow}e^{it_jA_j},
 \qquad K_0(\mathbf t)=e^{i\sum_{j<m}t_j A_j},
 \qquad E=K-K_0.
\]
Write \(E_d\) for the homogeneous Taylor coefficient of degree \(d\).
All norms here use \(\operatorname{tr}_N=N^{-1}\operatorname{Tr}\).
In the degree-six polynomial
\[
  \operatorname{tr}_N(E_3^*E_3)+2\operatorname{Re}\operatorname{tr}_N(E_2^*E_4)
\]
retain exactly the monomials with three distinct dates, and then set each
retained variable to \(\beta\).

**Finite theorem.** This entire three-date part is strictly less than
\(-9.88\cdot10^{-15}\). In particular the part with two opposite Weyl labels
at each of the three dates is nonpositive term by term after summing the
eight orientations. This assertion is about a specified part of the
**unweighted** sixth coefficient. The four-date theorem is stated below;
neither result evaluates five or six dates, any projected variant, the full
sixth coefficient, or any asymptotic spectral statistic. The arithmetic and word enumeration are covered by
the [exact verifier](../../computations/verification/replay_native_n34_sixth_date_sectors.cjs)
and its [reference stdout](../../evidence/research/native_n34_taylor_sectors/sixth_expected.txt).

## Exact factor for three opposite pairs

The raw coefficient table is that of [TRACE-939](physical_native_bare_canonical_curvature.md):
there are 32 nonzero rails; the total absolute coefficient mass is less
than \(1.151\), the sum of squared moduli is \(6603300/4000^2\), and opposite
coefficients are complex conjugates. For three increasing dates \(i,j,l\),
choose one unordered opposite pair of labels at each date. Denote the
representative labels after free evolution by \(u,v,w\), their coefficient
product in squared modulus by \(a\), and set
\[
 x=\cos\!\big(2\pi\omega(u,v)/N\big),\quad
 y=\cos\!\big(2\pi\omega(u,w)/N\big),\quad
 z=\cos\!\big(2\pi\omega(v,w)/N\big).
\]
Here \(\omega\) is the modular Weyl symplectic form. The contribution in
which the chosen labels occur with opposite signs at their two occurrences,
including all eight orientations, equals
\[
  -\frac43a\,(1-y)\,[\,4-(1+x)(1+z)\,].
\]
Both bracketed factors are nonnegative.

For clarity, the following is an exact word-enumeration derivation. For a
degree-\(d\) word on three dates, the chronological coefficient after
removing \(i^d/d!\) is \(d!/\prod_r n_r!\) for its single ordered word,
and zero for other words of counts \(n_r\). Subtract one for the reference
exponential in every case. In the first trace above reverse the left word;
the phase factors from \(i^3\) cancel. In the second trace reversing the
left word and using \(2\operatorname{Re}\) includes the minus sign from
\(\overline{i^2}i^4=-1\). Each interleaving of distinct opposite pairs
produces the corresponding signed wedge angle. Averaging over the eight
choices of the first occurrence signs gives the product of the cosines for
the interleaved pairs in the real trace. If all three pairs interleave, the
extra product of three sines is purely imaginary. The resulting polynomials
for the two terms are, respectively,
\[
 \frac{8a}{36}(36-12x-12z+6xz-6xy-6yz-6xyz),
 \qquad 4a[(x-1)+(y-1)+(z-1)] .
\]
Their sum factors as stated. The companion exact replay enumerates the words
and checks these coefficients. This step uses exact physical Weyl phases,
not an independence hypothesis.

## Quantitative actual lag bound

Let \(S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\) be the bare
linear action on the raw shift/modulation labels. By the
[Cartan lifting identity](physical_native_41power_two_clock_weights.md#primitive-labels-and-exact-last-mark-saving),
choose \(\sqrt2\equiv17\pmod p\) and put \(\lambda=3+2\sqrt2\),
\(\rho=\lambda^5\), and \(\log\rho=p\epsilon\) with \(\epsilon\) a unit.
Thus the period at depth \(v\ge1\) is \(5p^{v-1}\). At depth 34 all raw
rails have both split coordinates units.

Suppose that a fixed split vector has minimum split valuation \(v<8\);
pair it against an evolving primitive raw rail. On each of the five clock
residues remove the constant, divide the phase by \(p^{v+1}\), and complete
the interval modulo \(p^r\), where \(r=33-v\). Including the additive
Fourier frequency \(h\), a completed sum has phase
\[
 F(j)=\frac{a\rho^j+b\rho^{-j}-(a+b)}p+h j\pmod {p^r},
\]
with at least one of \(a,b\) a unit. Reverse the clock variable if necessary
so \(a\) is a unit. Put \(d=\lfloor(r-2)/3\rfloor\). Partition the complete
clock period into its classes modulo \(p^d\). On such a ball, with
\(z=\rho^j\), write \(q(z)=a z^2+(h/\epsilon)z-b\),
\(v_1=v_p(q(z))\), and \(v_2=1+v_p(zq'(z)-q(z))\). These are the valuations
of the first and second phase derivatives. On a step of size \(p^d\), every
term of degree at least three has valuation at least \(3d+2\):
its exponential coefficient has valuation at least
\(j-1-v_p(j!)\) at degree \(j\), before multiplication by \(p^{dj}\).
If \(v_1<\min(d+v_2,2d+2)\), the phase on the ball, after removing its
constant and dividing by \(p^{d+v_1}\), is an affine unit times a bijective
integral polynomial lift of the linear variable. Indeed the remaining
coefficients are divisible by \(p\); bijectivity modulo every power of \(p\)
follows by lifting one digit at a time. Since \(d+v_1<r\), the complete ball
sum vanishes.

If there is no first root, every class cancels. If the first root is simple, the surviving condition is \(q(z)=0\) modulo
\(p^{d+1}\), giving at most one class. For a double first root let
\(z_*=-h/(2a\epsilon)\) and \(s=v_p(z-z_*)\). For \(s\le d\), a class with
\(v_1\le s\) cancels by the preceding test. Otherwise \(v_2=1+s\), and
survival requires \(v_1\ge d+s+1>2s\). The squared-center parameter of
\(q/a\) must then have precisely valuation \(2s\); after division by
\(p^{2s}\), its at most two unit square roots give at most two classes
modulo \(p^{d+1}\) in \(z\). If such classes exist, the central ball
\(s\ge d+1\) has \(v_1=2s_0\le 2d\), where \(s_0\) is the fixed depth of
the noncentral roots. There \(v_2\ge1+\min(d+1,2s_0)\), so \(d+v_2>v_1\)
and the same cancellation test applies. Otherwise at most this central
class can remain. The clock variable modulo \(p^d\) is equivalent to \(z\bmod p^{d+1}\)
on its principal subgroup. The completed sum is therefore bounded by
\(2p^{r-d}\le2p^{23}\).

The normalized Fourier \(\ell^1\) cost of an interval shorter than one
period is at most 127: the centered bound \(\min(1,(2|h|)^{-1})\) gives at
most \(2+r\log41<127\) by the harmonic series. Include full periods separately, use \(p^r\ge p^{26}\),
and sum the five clock residues. For all physical intervals of length at
most \(m\) the resulting bound is
\[
 B_0=10p^{23}\left(127+\frac{m+4}{5p^{26}}\right).
\]
This completion bounds the original incomplete clock sum; it does not
replace its time window by a complete one.

## Summation and the other three-date words

Let \(S_0=6603300/(2\cdot4000^2)\), the total squared coefficient mass of
unordered opposite pairs. Put \(Q_3=\binom m3\) and \(Q_2=\binom m2\).
For every nonconstant crossing monomial in the factored polynomial above,
the absolute value of its signed sum over the actual ordered dates is at most
\[
 D_0=Q_2 B_0+m^2\left(1+\frac{m}{5p^7}\right).
\]
To see this, freeze two dates and apply the lag bound to the remaining
cosine. Products of the two cosines that depend on the last date are
split into half the sum of the sum- and difference-phase cosines. The
resulting fixed vector is \(S^i u_0\pm S^j v_0\), for primitive raw
\(u_0,v_0\). For each fixed \(i\) and either sign, undervaluation fails only
when this vector is zero modulo \(p^8\); the unit split coordinate of \(v_0\)
then fixes \(j\bmod 5p^7\). There are at most \(m(1+m/(5p^7))\) such ordered
pairs per sign. The factor \(1/2\) compensates the two signs. Charge their
remaining dates by \(m\). All other cases satisfy the lag estimate. A
cosine depending only on the first two dates is handled by freezing the
first and third instead.

The constant term of the factor is \(-4a\), and its nonconstant coefficient
absolute sum is \(12a\). Hence the paired three-date contribution is at most
\(-4S_0^3 Q_3+12S_0^3 D_0\).

For every other three-date word with a degree distribution \((4,1,1)\)
or \((3,2,1)\), choose a singleton date. In an unpaired \((2,2,2)\) word
choose a date with a nonzero raw sum: each raw summed coordinate has
absolute value less than \(p\), so this is a primitive vector modulo \(p\).
For a fixed choice of raw rails and the other two dates, trace closure
fixes at most one occurrence of that selected date. One unit split
coordinate already has period at least \(5p^{32}>m\), even modulo \(p^{33}\).
Thus there are at most \(Q_2\) chronological triples per word and rail
assignment. The coefficient absolute sum of \(E_2\) on three dates is at
most \(3\) (the explicit pair commutator); the sums for \(E_3,E_4\) are
bounded by \(9,27/4\) using the two exponential majorants. Multiplying out
both sixth terms, the total possible absolute error of these words is at
most \((243/2)\,1.151^6Q_2\).

The exact rational replay gives, with the original integer \(m\),
\[
 \beta^6\left[-4S_0^3Q_3+12S_0^3D_0+(243/2)1.151^6 Q_2\right]
    < -9.88\cdot10^{-15}.
\]
It certifies this arithmetic and the finite word factorization. It does
not numerically construct an \(N\)-dimensional matrix or certify any of the
other date-count contributions.

## Adjacent aliases and the full four-date contribution

The same unweighted coefficient restricted instead to four distinct dates
is positive; at the physical scale its value lies in
\[
  (4.998\cdot10^{-19},\,5.060\cdot10^{-19}).
\]
A separate directed bound gives a combined three- plus four-date result
strictly below \(-9.8802046\cdot10^{-15}\), hence below
\(-9.88\cdot10^{-15}\). This uses the unrounded rational estimates, not the
two individually rounded intervals. This section evaluates only the two stated date
counts, not the five- or six-date contributions.

### Closure outside the adjacent alias

Use the raw norm integer \(q(a,b)=a^2-2b^2\), scaled by the same unit
\(-1/(2\sqrt2)\) for every split product. The twelve different integers
in the literal support,
\[
 -162,-128,-127,-98,-97,-72,-71,-50,-8,-2,-1,1,
\]
are distinct modulo \(41\). All single raw letters have two unit split
coordinates. For the degree distribution \((2,2,1,1)\), fix the two
double dates; for \((3,1,1,1)\), fix the triple date and any one specified
singleton. The two remaining singleton labels must sum to a specified
split vector \((s,t)\). At fixed split-product tags \(\kappa_a,\kappa_b\) (the raw integers scaled
by \(-1/(2\sqrt2)\)), the first remaining position \(x\) must satisfy
\[
 t x^2+(\kappa_b-\kappa_a-ts)x+\kappa_a s=0,\qquad y=s-x.
\]
Once \(x\) is fixed, both dates are determined within the allowed period.

For a primitive target with \(t\) a unit, completing the square gives at
most \(2p^{17}\) possibilities modulo \(N\): two root classes of precision
at least \(p^{17}\) suffice, including the double-root case. If \(t\) is not
a unit, \(s\) is a unit; the first digit equation is linear with a unit
slope or is impossible. If \(1\le v=\min(v_p(s),v_p(t))\le7\), unequal
norm tags are impossible at the first digit for unit \(x\).
For equal tags and unequal valuations of \(s,t\), division by \(p^v\) gives
a unit constant or leading term alone at the first digit, again impossible.
With equal valuations \(v\), the same division gives a quadratic with unit
leading and constant terms, simple at any unit root since its linear term
is divisible by \(p\). There are then at most two roots modulo \(p^{34-v}\), hence at most
\(2p^v\) roots after lifting back to the full modulus.

If instead the target is zero modulo \(p^8\) and both fixed raw sums are
nonzero, each has at least one unit split coordinate. The raw sums have at
most three terms and their nonsplit coordinates have absolute values at
most 3 and 27. Choose a unit coordinate of the moving kept sum. For each
other fixed date, the moving date then lies in at most one residue class
modulo \(5p^7\). After one arbitrary
singleton date the last is again fixed. A single zero fixed raw sum
cannot give a high-valuation target. This leaves only the case when both
fixed sums vanish, which can occur only in \((2,2,1,1)\). It is isolated in
the next paragraph. The number of all other closures for every fixed
six-letter assignment is at most
\[
 2p^{17}Q_2+m^2(1+m/(5p^7)).
\]
On four formal dates, the respective coefficient absolute sums of
\(E_2,E_3,E_4\) are at most \(6,64/3,64/3\).
Thus the remainder is bounded in absolute value by the displayed count
times \((6400/9)1.151^6\).

### The leading positive contribution with both double dates balanced

If both fixed sums vanish, the two singleton labels must be exact opposites.
The literal equal-norm orbit calculation in
[TRACE-939](physical_native_bare_canonical_curvature.md) and
[TRACE-809](physical_native_41_n33_T22_pairable_reduction.md#2-once-counted-pairable-trace)
forces the two singleton dates to be adjacent. Up to changing both signs,
the only effective rail is \(S^j(1,1)\): the aliases are
\(S(1,-1)=(-1,-1)\) and \(S(-1,1)=(1,1)\).
The period \(5p^{32}>m\) rules out any other lift.
The raw coefficients at the first singleton date are
\(c_\pm=(-6\mp8i)/4000\), and at the second singleton date their roles are
reversed. Restrict both singleton kicks to these two selected inverse
Weyl rails, with independent marked coefficients for extracting this patch.
Only these restricted adjacent factors commute and can be merged; the
original full kicks need not commute. The unordered comparison has the
same restricted merge. The coefficient of
\(t_jt_{j+1}\) in the new opposite mass is
\[
 (t_jc_++t_{j+1}c_-)(t_jc_-+t_{j+1}c_+) \ \longmapsto\
 c_+^2+c_-^2=-56/4000^2 .
\]
This sign reverses the three-date factor. In particular these alias terms
are nonnegative pointwise after orientation averaging.

There are \(C_{\rm a}=(m-1)\binom{m-2}{2}\) assignments of the marked
adjacent pair and of the other two dates. Compare with all \(3Q_3\) marked
triples; the number omitted is \(D_{\rm a}=3Q_3-C_{\rm a}\).
The constant mean of the three-date polynomial is \(-4\) after dividing
out the positive masses, and its maximum absolute value is \(32/3\).
Using the lag bound for each of the three marked positions, and removing
the \(D_{\rm a}\) choices, gives the leading amount and its signed error:
\[
 \frac{56}{4000^2} S_0^2\,4C_{\rm a},
 \qquad
 |{\rm error}|\le\frac{56}{4000^2} S_0^2
       \bigl(36D_0+(44/3)D_{\rm a}\bigr).
\]
At the physical scale the exact replay bounds the shape/count error by
\(1.342\cdot10^{-22}\) and the entire nonleading part above by
\(2.865\cdot10^{-21}\). This proves the claimed finite interval. No
fundamental inference about the rest of the chronological expansion is
made from the small positive size of this sector.
