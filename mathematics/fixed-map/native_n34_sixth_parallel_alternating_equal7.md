# Negative alternating pure \(\pm7\) contribution at exact slope depths 10–13

This annex concerns the same finite unweighted Taylor comparison as
[BGS-TRACE-1008](native_n34_sixth_date_sectors.md), for the original zero-character
map of [FM-001](fixed_model_symmetry_theorem.md). It retains a specified signed
part of the **six-distinct-date** sector, not the whole sector. The
[exact replay](../../computations/verification/replay_native_n34_sixth_parallel_alternating_equal7.cjs)
and [reference stdout](../../evidence/research/native_n34_taylor_sectors/parallel_alternating_equal7_expected.txt)
verify the finite residue, word and directed-arithmetic statements below.

## 1. Statement and exact selector

Set \(p=41,\ N=p^{34},\ \beta=N10^{-80}\),
\(k=\lfloor(42000\beta^2)^{-1}\rfloor\), and \(m=5k\). Let \(A_j=M^jAM^{-j}\)
be the centered native kick transported to date \(j\). Set
\[
 K(\mathbf t)=\prod_{0\le j<m}^{\longrightarrow}e^{it_jA_j},\qquad
 K_0(\mathbf t)=e^{i\sum_{j<m}t_j A_j},\qquad
 \operatorname{tr}_N=N^{-1}\operatorname{Tr},
\]
where the arrow means increasing chronological order. In the homogeneous
sixth part of \(\operatorname{tr}_N((K-K_0)^*(K-K_0))\) use the exact monomials on
six distinct physical dates and put their six \(t_j\)'s equal to \(\beta\).
For each date keep only a raw label \((0,7)\) or \((0,-7)\); use three of
each. In the exact Weyl trace expansion retain only cyclic words in which
the six signs alternate, and require the six actual split slopes to have
exact common depth \(d\): all coincide modulo \(p^d\), but not all coincide
modulo \(p^{d+1}\). Let \(S_d\) denote this real signed contribution, including
the original weights, cutoff, and trace normalization.

**Finite theorem.** Each \(S_d\) in the following table is strictly between
the displayed endpoints:
\[
\begin{array}{c|rr}
d & \text{lower} & \text{upper}\\ \hline
10&-7.924\cdot10^{-12}&-7.922\cdot10^{-12}\\
11&-7.162\cdot10^{-11}&-7.160\cdot10^{-11}\\
12&-3.702\cdot10^{-13}&-3.700\cdot10^{-13}\\
13&-2.203\cdot10^{-16}&-2.200\cdot10^{-16}
\end{array}
\]
In particular
\[
 -7.99144203\cdot10^{-11}\;<\;\sum_{d=10}^{13}S_d\;<\;-7.989222\cdot10^{-11}.
\]
This theorem is restricted to the literal raw inverse pair, alternating
cyclic words, and those four exact depths. It does not estimate other
parallel or nonparallel terms, the sign of the whole six-date sum, the
all-order loss, or a spectral-statistics limit.

## 2. Words and exact physical reduction

Hermitian signed-rail marking justifies selecting words in the exact identity
\[
 \operatorname{tr}_N\big((K-K_0)^*(K-K_0)\big)
      =2-2\operatorname{Re}\operatorname{tr}_N(K_0^*K).
\]
For completeness, at each date replace each pair of opposite raw
amplitudes \(c,\overline c\) by \(c(x+iy),\overline c(x-iy)\) with independent
real \(x,y\), and put \(x=1,y=0\) only after coefficient extraction. The
generators stay Hermitian, and \(x+iy,x-iy\) are independent formal rail
markers over the complex coefficient field. The operation of conjugating
the trace reverses the word and reverses the raw signs; the stated selector
is invariant under this operation. With six distinct chronological
labels \(0,\ldots,5\), a term of \(\operatorname{tr}_N(K_0^*K)\) chooses
an arbitrary ordered prefix of \(q\) labels from the unordered exponential
and a chronologically increasing remaining suffix. After factoring out
\(i^6\), the prefix contributes \((-1)^q/q!\). Let \(c(w)\) be the sum of
these coefficients over the cyclic representatives of \(w\). The raw
coefficient of each selected tag is \(9/20\)
([TRACE-939](physical_native_bare_canonical_curvature.md)), so that the
overall prefactor, outside the real signed Weyl-word sum, is
\(2(9/20)^6\beta^6\); its sign is positive because \(i^6=-1\).

Write the native Cartan split as in TRACE-1008:
\(\sqrt2\equiv17\pmod p,\ \lambda=3+2\sqrt2,\ \rho=\lambda^5\),
\(\log\rho=p\epsilon\) with \(\epsilon\) a unit. The raw slope of the pair at
a date \(t\) is \(-\lambda^{2t}\), independent of the raw sign. The element
\(\lambda^2\) has order \(5p^{h-1}\) modulo \(p^h\), because it has order
five modulo \(p\) and its fifth power has principal logarithm of valuation
one. Thus depth exactly \(d\) requires one common date residue
\(r\pmod 5\), and a common high-clock class \(a\bmod L\), \(L=p^{d-1}\).
Write the six chronologically ordered dates as
\[
 t_i=5(a+L z_i)+r,\qquad
 0\le z_0<z_1<\cdots<z_5<H_a,\qquad
 H_a=1+\left\lfloor\frac{k-1-a}{L}\right\rfloor.
 \tag{1}
\]
Each of the \(L\) classes with \(0\le a<L\) is used, and depth is exact
precisely when the \(z_i\) are not all equal modulo \(p\). There are five
choices of \(r\); neither conditional closure nor the Weyl phase below
depends on which is chosen. Trace closure modulo \(p\) already forces
three raw signs of each kind, since all vectors differ by sign and
\(|\sum_i\sigma_i|\le6<p\).

In split coordinates the genuine six vectors are
\[
 \sigma_i(Xe^{p^d\epsilon z_i},Ye^{-p^d\epsilon z_i}),\qquad XY=-98.
\]
Write \(M_j=\sum_i\sigma_i z_i^j\), using integers for these power sums.
Since \(M_0=0\), the two components of vector closure modulo \(p^{34}\)
are equivalent to vanishing of the even and odd parts of
\(\sum_i\sigma_i e^{p^d\epsilon z_i}\). For \(10\le d\le13\) only the
quadratic even term and at most the cubic odd term survive:
all terms of degree at least four have valuation exceeding \(34\) at
these depths, even with the factorial denominator. Put \(P=p^{34-2d}\).
If \(d=10,11\), the odd equation first gives \(M_1=0\bmod p^{2d}\);
if \(d=12,13\), it gives \(M_1=0\bmod p^{34-d}\). In every case
\[
 |M_1|\le3(H_a-1)<\begin{cases}
     p^{2d}&d=10,11,\\
     p^{34-d}&d=12,13 .
 \end{cases}
\]
The strict inequality follows by substitution of \(k\) in (1), and is
checked by integer arithmetic. Consequently **\(M_1=0\) as an integer**.
The remaining equations are exactly \(M_2=0\bmod P\), and, at \(d=10,11\)
only, \(M_3=0\bmod p^{34-3d}\). No modular condition has been substituted
for the physical linear equality.

Let \(w\) be an alternating cyclic word, with the indices below in a
representative of that word. The raw Weyl law contributes the split
alternating form with multiplier \(\kappa=-1/(4\sqrt2)\), since the
half-wedge in the raw coordinates is transformed by determinant
\(-2\sqrt2\). The coefficient of \(z_i\) in the linear signed wedge is
\(\sigma_i\) times a constant independent of \(i\): in an alternating
representative the two sums of signs before and after the index differ
by the same number at each slot. Thus its linear phase vanishes exactly
by \(M_1=0\). The phase is \(1\) if \(d=12,13\); otherwise it is
\[
 e_{p^{34-3d}}\big(\gamma C_w(z)\big),\qquad
 C_w(z)=\sum_{i<j\ {\rm in}\ w}\sigma_i\sigma_j(z_i-z_j)^3,\qquad
 \gamma=\frac{49\epsilon^3}{6\sqrt2}.
 \tag{2}
\]
Here \(e_q(u)=\exp(2\pi i u/q)\), and \(\gamma\) uses the native residue
at the required precision. It is a unit (\(\gamma\equiv36\bmod41\)).
The reductions follow by expanding
\(2\kappa XY\sinh(p^d\epsilon(z_i-z_j))\) in each ordered wedge.

## 3. Exact gap chart and word weights

In chronological order put \(g_i=z_i-z_{i-1}\ge1\) for \(1\le i\le5\).
The linear equality is
\[
 \sum_{i=1}^{5} s_i g_i=0,\qquad s_i=\sum_{j=i}^5\sigma_j.
\]
If the tail sums have one sign, the equality is impossible: at least
one coefficient is nonzero and all gaps are positive. Otherwise,
up to reversing all tail signs and permuting the coefficients, their
list is either \((-1,0,1,1,2)\) or \((-1,0,0,1,1)\). Eliminate the unique
\(-1\) gap using the equality. Its value is positive automatically
and integral, because the other gaps are positive and some coefficient
on their side is positive. Consequently \(z_0\ge0\), the four retained
gaps are positive, and the remaining physical cutoff is a single
weighted simplex on these **five actual coordinates**, of weights
\((1,1,2,2,3)\) in type A or \((1,1,1,2,2)\) in type B, in an appropriate
order with \(z_0\) of weight 1. The respective continuous volumes at
height \(T\) are \(T^5/1440\) and \(T^5/480\). This is an exact elimination;
there is no independent bound on any retained positive gap.

Encode chronological signs by 1 for \(+\) and 0 for \(-\).
The ten feasible strings and their coefficients, in units of \(1/720\),
are as follows. The last column sums magnitudes of **individual**
alternating word coefficients, not the magnitude of their sum.
\[
\begin{array}{l|c|r|r}
\text{strings}& \text{type} &720\sum_w c(w)\ \text{per string}
                 &720\sum_w |c(w)|\ \text{per string}\\\hline
001110,\ 011100,\ 100011,\ 110001 & A &-720&720\\
010110,\ 011010,\ 100101,\ 101001 & B &-1200&1320\\
011001,\ 100110 & B &240&1440
\end{array}
\]
For an explicit finite computation, rotate each of the \(5!\) cyclic
representatives through its six possible prefixes, sum
\((-1)^q720/q!\) whenever the tail after the prefix of length \(q\) is
increasing, and retain the alternating representatives for each
sign string. This is exactly the word rule from §2. There are twelve
eligible cyclic representatives per feasible string. Combining the
signed and unsigned columns with their respective volume coefficients
gives
\[
 -\frac4{1440}-\frac6{480}=-\frac{11}{720},\qquad
 \frac4{1440}+\frac{4(1320/720)+2(1440/720)}{480}=\frac{19}{720}.
 \tag{3}
\]

## 4. Completed residue distributions

For a fixed chronological sign string and fixed alternating word,
consider the complete residues of its five free coordinates modulo
\(P\). The unit gap elimination makes this set bijective with residues
of the six \(z_i\) satisfying \(M_1=0\bmod P\). Keep \(M_2=0\bmod P\),
primitivity (not all equal modulo \(p\)), and the cubic condition if
applicable. Let \(R_d\) be the signed sum of (2) over these residues and
let \(B_d\) be their cardinality. Each can be computed without a
chronological cut. This is used only for the residue weights: in the
next section the exact chronological count for each such residue is put
back. For any one word, relabeling its plus slots and its minus slots
gives the canonical \(+\!-\!+\!-\!+\!-\) residue problem, since the
constraints are symmetric within each sign class. This does **not**
reorder the physical dates in (1).

At a primitive residue the differentials of \(M_1,M_2\) are independent
modulo \(p\). In fact their entries are \(\sigma_i\) and
\(2\sigma_i z_i\); proportionality occurs only at a common constant
\(z_i\) modulo \(p\). Each already chosen solution of both equations
therefore has exactly \(p^4\) lifts per additional digit: in six
coordinates the constraints on the new digits have rank two, or
equivalently one has rank one in the five free coordinates. Lower
modulus cubic constraints and phases remain fixed through these lifts.

**Depth 11.** Over \(\mathbf F_{41}\), the two triples of \(+\) and \(-\)
roots have equal power sums in degrees one, two, and three. Newton
identities (2 and 3 are units) make the monic cubics with their respective
roots identical. Hence the multisets agree. For three distinct roots
in ordered plus slots, five permutations in the minus slots have
cubic \(C=0\); the sixth has
\(C=6(a-b)(b-c)(c-a)\). This can be seen by expanding the six-cube
formula in (2), and also follows from the polynomial table checked in
the replay. In the repeated-root case (not all equal) every
permutation has zero cubic by the same expansion. There are
\(p(p-1)(p-2)\) ordered distinct plus triples. With a repeated root
there are \(3p(p-1)\) choices of an ordered plus triple and three
distinct minus arrangements. Thus \(C=0\) occurs \(334560\) times,
with \(398520\) total solutions. On the nonzero cases, simultaneous
scaling of the roots multiplies \(C\) by a cube; cubing is a bijection
on \(\mathbf F_{41}^\times\). Each nonzero exponent \(\gamma C\) therefore
occurs \(1599\) times. The exact cyclotomic sum is \(334560-1599=332961\),
since the nontrivial \(p\)-th roots of unity sum to \(-1\). Lifting from
\(p\) to \(P=p^{12}\) gives
\[
 R_{11}=332961p^{44},\qquad B_{11}=398520p^{44}.
\]

**Depth 10.** First work modulo \(p^4\). Newton identities again give
equality of the two monic split cubics. This time one must distinguish
polynomial equality from equality of root multisets over the residue
ring.

* If the plus roots are distinct modulo \(p\), their simple
  \(p^4\)-lifts in each root class are unique. The minus roots are thus
  an actual permutation of them. There are
  \(E=p(p-1)(p-2)p^9\) such ordered plus triples. The first five
  permutations in the preceding classification contribute \(5E\).
  The remaining polynomial \(6(a-b)(b-c)(c-a)\) is a unit. By the
  homogeneous identity \(3C=aC_a+bC_b+cC_c\) at least one derivative
  is a unit on each fixed primitive residue of this class. Summing its
  last digit on each fixed lower-digit fiber gives zero: shifting by
  \(p^3\) changes the normalized phase by a nonzero character of
  \(\mathbf F_p\). Thus the signed and absolute counts here are
  \(5E\) and \(6E\).
* Otherwise the common cubic has one double and one simple residue
  root (the triple-root case is not primitive). Fix the two slots of
  the simple roots, one in each triple. By uniqueness their simple
  roots coincide modulo \(p^4\); cancel that common monic linear
  factor. Write the two triples in the form
  \((u+x,u-x,u+z)\) and \((u+y,u-y,u+z)\), placing the simple entries
  in the chosen slots and the other entries in increasing slot order.
  Here \(p\mid x,y\), \(z\) is a unit, and equality of the remaining
  monic quadratics is exactly \(y^2=x^2\bmod p^4\).
  Expanding \(C\) after translating by \(-u\), using \(y^2=x^2\), gives
  the following table for simple-slot row and column \(0,1,2\):
  \[
     \begin{pmatrix}0&D&0\\0&0&-D\\-D_+&0&0\end{pmatrix},\qquad
     D=6(y-x)(z^2-x^2),\quad D_+=6(y+x)(z^2-x^2).
  \]
  The entries are identities of polynomials modulo the stated
  quadratic relation, not estimates of their phases. If \(v_p(x)=1\),
  the allowable \(y\) occupy the two classes \(\pm x\bmod p^3\) with
  \(p\) lifts each. If \(p^2\mid x\), the allowable \(y\) are exactly
  the \(p^2\) multiples of \(p^2\). In each of the three nonconstant
  entries the last \(y\) digit cancels on these sets, since the
  coefficient of \(y\) is a unit. For each of the nine slot placements
  the number of ordered assignments is
  \[
    D_0=p^4(p^4-p^3)\bigl(2p(p^3-p^2)+p^4\bigr).
  \]
  The factors count \(u\), \(z\), and \(x,y\), respectively.
  The oriented differences are determined by slot order even if
  zero, so no permutations of a repeated entry have been added.
  The contribution of this case is \(6D_0\) signed and \(9D_0\)
  absolute.

The signed and absolute residue values modulo \(p^4\) thus are
\(5E+6D_0=494490768986014452840\) and
\(6E+9D_0=710327130693265060920\), respectively. Lifting them to
\(P=p^{14}\) multiplies both by \(p^{40}\); the phase and the cubic
condition stay modulo \(p^4\).

**Depths 12 and 13.** Remove the common shift by subtracting \(z_0\).
On the five remaining relative times the single linear equation
leaves a four-dimensional hyperplane. The nondegenerate ambient
diagonal form has coefficients \(\sigma_1,\ldots,\sigma_5\), and its
orthogonal complement to that hyperplane is the all-ones vector,
whose norm is \(-\sigma_0\ne0\). Its restriction is therefore
nondegenerate. It is split: pair the two signs of the minority
among these five coordinates with two opposite signs, let paired
times coincide, and set the one leftover time to zero. This supplies
a two-dimensional totally isotropic plane. In a split basis count
zeros of \(ab+cd=0\) by fixing \((a,c)\): \(p^2\) when both are zero,
and \(p(p^2-1)\) for the other choices. Excluding the zero relative
time vector gives \(p^3+p^2-p-1\) primitive solutions. Each lifts
by \(p^3\) per extra digit in the four-dimensional relative hyperplane.
The common shift \(z_0\) contributes \(P\) independent residues.
Since the phase is 1, for \(d=12,13\) this gives
\[
   R_d=B_d=P(p^3+p^2-p-1)p^{3(34-2d-1)} .
\]

## 5. True lattice counts and signed error

Fix one modulus-\(P\) residue of the five coordinates
\((z_0,\text{four retained gaps})\), choosing representatives
\(r_0\) in \([0,P-1]\) and the four gap representatives in \([1,P]\).
All true completions in that residue have the form \(r+P u\) for
\(u\in\mathbf Z_{\ge0}^5\), with one weighted simplex constraint
\(w\cdot u\le\lfloor(H_a-1-w\cdot r)/P\rfloor\).
The weight sum is at most 9. Let \(T_a=\lfloor(H_a-1)/P\rfloor\).
The height of the true \(u\) simplex is consequently between
\(T_a-9\) and \(T_a\). The number of lattice points at a height \(H\)
lies between its continuous volume and the volume at height
\(H+9\): the unit cubes based at those lattice points contain the
original simplex by flooring its coordinates, and their union is
contained in the enlarged simplex. Thus the exact count in any one
residue class is between \(V(T_a-9)\) and \(V(T_a+9)\), where \(V\)
is the appropriate continuous volume from §3. These bounds are
uniform over the actual residue, the cyclic word and the sign string.

For that residue, multiply the count by its unit phase and its
actual word coefficient. The main term uses \(V(T_a)\); after
summing all residues of a word it has the exact signed multiplier
\(R_d\). For the error, keep absolute values on **individual**
words, and bound the complex error using \(B_d\) and
\(\Delta(T)=(T+9)^5-(T-9)^5\). No underlying phase needs to have one
sign. Applying (3), the five native time residues and the prefactor
of §2 gives the single rigorous formula
\[
 S_d =10(9/20)^6\beta^6
       \left[-\frac{11R_d}{720}\sum_{a=0}^{L-1}T_a^5+E_d\right],
 \qquad
 |E_d|\le\frac{19B_d}{720}\sum_{a=0}^{L-1}\Delta(T_a).
 \tag{4}
\]
Here \(E_d\) is the real part of the resulting complex error. This uniformly bounded error comes from the actual chronological
boundary, not a periodic or independent clock model.

To evaluate (4), write \(k=LH+b\), \(0\le b<L\).
Exactly \(b\) high-clock classes have \(H_a=H+1\) and the others have
\(H_a=H\). Thus each of the two sums is evaluated at at most the
two heights \(\lfloor(H-1)/P\rfloor,\ \lfloor H/P\rfloor\) with their
exact multiplicities. At the literal \(k\) the heights coincide,
respectively \(410600759,\ 16834631129,\ 690219876312,\ 28299014928811\)
for \(d=10,11,12,13\). The retained-factor normalization is entirely
rational:
\[
 \frac{10}{720}(9/20)^6\beta^6
       =\frac{10\,9^6N^6}{720\,20^6\,10^{480}}.
\]
An integer multiplication after clearing this denominator proves all
four strict intervals in §1 (and the combined interval by addition).
The residue count is a complete sum only at the arithmetic stage:
(4) reinstates every genuine class (1) with its exact cutoff and
bounds the discrepancy uniformly. The verifier uses no approximate
cosines, no sampling at times of order \(N\), and no truncation of the
actual matrix dimension.

The selected signed contribution is negative, but can be compensated
by terms outside the specified alternating raw-pair mask.
