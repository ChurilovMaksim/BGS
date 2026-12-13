# Physical exponential suppression of relinked grid-translation partners

**BGS-TRACE-680 (scoped).** The nonzero exact grid-offset partners,
including time rotations and a fixed finite set of odd primes,
are exponentially suppressed in absolute mass at the literal
nonzero strength. A broader soft version suppresses arbitrary
piecewise grid-translation tracks and signed block exchanges over
long blocks, sparse defects, and all track choices made separately
for each pair. The largest class proved here uses prescribed finite
prime support and blocks at least \(\exp(A(\log N)^{2/3})\). The
full signed physical sum and short or off-grid tracks remain open.

The earlier [arithmetic-radical theorem](physical_arithmetic_radical_suppression_20261204.md)
covers arbitrary odd denominators with a logarithmic loss in the
exponent for exact offsets. The prime-lifting and short-block
arguments below explain why that loss can be removed in the stated
arithmetic families. The soft-family proof uses the prior
[near-affine shadow theorem](physical_near_affine_shadow_partner_suppression_20261202.md)
only through its uniform concentration and expansivity mechanism.

## Exact pair shifts in the seven-power tower

Use the actual fixed
\(\tau=10^{-80}\), zero-boundary-phase quantum family, \(N=7^n\),
\(T_N=3N/7\), \(m\) any positive multiple of \(T_N\).
The bare cat \(L=S^{-1}\) acts on \(G_m=\operatorname{Fix}(L^m)\).
Write \(G[N]=(N^{-1}\mathbb Z/\mathbb Z)^2\subset G_m\).
Use the literal periodic-root amplitudes \(\beta_m\); more generally
\(\beta_m^{k}\) may include any one modular Weyl charge \(k\) (take representatives
in a fixed compact scaled box).
Then, uniformly in nonzero \(v\in G[N]\), \(j_0\bmod m\), and modular charges \(k,k'\),
\[
 \sum_{X\in G_m}
 |\beta_m^k(X)\,\beta_m^{k'}(L^{j_0}X+v)|\le C e^{-cm}.
\]
In particular the union of all nonzero exact \(N\)-grid offsets and
all temporal rotations is exponentially negligible, with a possibly
smaller \(c>0\). Constants depend on the specified fixed coupling,
not the dimension or chosen modular shift. This removes a selected
literal off-diagonal class in the signed echo, not the other periodic-root pairs
and not the actual raw trace. No conclusion in the unperturbed case \(\tau=0\).

## Uniform mismatch through the entire period, including shifts tending to zero

Let \(z_*= \int e(-e_1\cdot x)d\nu(x)\ne0\) for the actual Gibbs area
in bare coordinates. Exact nonvanishing at the fixed pin is already
proved in [physical affine normalizer, §1](physical_affine_normalizer_partner_suppression_20261202.md)
and [rational correspondence rigidity, §1](rational_correspondence_rigidity_20261202.md).
Let \(v\) have order \(7^s\), \(1\le s\le n\). In the split chart
from TRACE-674 the exact period average of \(e(e_1\cdot L^j v)\)
is the complete Kloosterman sum on \(H_{7^s}\) with a primitive
coefficient pair: the original first coordinate reads
\(a=(x-2dy)/2\) in split coordinates, whose two coefficients are units,
and the reduced split shift has at least one unit coordinate.
The cyclic orbit is full \(H_{7^s}\) with uniform multiplicity when
averaged over \(j\bmod m\) (if one coordinate is zero, the exponential
formula still uses the full block of consecutive powers of \(u\)).
For \(s\ge2\) its modulus is at most \((7/3)7^{-s/2}\le1/3\).
For \(s=1\) the sharp bound is \(\sqrt{5+4\cos(2\pi/7)}/3<1\),
because the two phase differences among the three tame classes are
an invertible linear transform of the primitive coefficient pair.
Both are from the complete-period calculation in [TRACE-678](physical_native_sparse_split_orbit_echo.md). Consequently for an absolute \(\kappa<1\), uniformly
in **all** nonzero \(N\)-torsion shifts (including ones tending to zero),
\[
 \sum_{j=0}^{m-1}
  |z_*(1-e(-e_1\cdot L^jv))|^2
       \ge 2(1-\kappa)|z_*|^2 m .
\]
This is the new ingredient versus fixed nonzero offset: the fixed-denominator
argument has no uniform bound allowing arbitrary moving offsets that
stay small for most dates. Here the exact full-period congruence rules those out.
The same input applies for \(m\) any complete multiple of \(T_N\).

## Uniform absolute-mass removal

Let \(\pi_m(X)=\Lambda_m(HX)^{-1}/Z_m\) as in the
[separated Gibbs-time concentration proof](physical_affine_normalizer_partner_suppression_20261202.md#3-from-different-centers-to-a-physical-absolute-mass-bound),
with \(Z_m=O(1)\). It is invariant under every bare rotation \(L^{j_0}\).
Set \(D_j=z_*(1-e(-e_1\cdot L^j v))\).
The displayed gap and deterministic bound \(|D_j|\le2|z_*|\) give
a linear fraction of indices at which \(|D_j|\) exceeds a fixed
positive threshold depending only on the map. Thin to a fixed separated
cyclic set of size \(\gg m\). On that set use
\(\operatorname{Re}\sum_j \overline D_j e(-e_1\cdot L^j y)\).
Its two equilibrium centers under \(y\) from \(\pi_m\) and
\(y=X+v\) with \(X\) from \(\pi_m\) differ by
\(\sum |D_j|^2\gg m\), uniformly. The weighted observables and thresholds
are uniformly Lipschitz and bounded. Separated concentration (with explicitly
uniform coefficients) and Cauchy--Schwarz give Hellinger affinity
\(\sum_X\sqrt{\pi_m(X)\pi_m(X+v)}\le C e^{-c m}\).
Using invariance, the same holds with \(L^{j_0}X+v\).

The prior literal all-period modulus cap is
\(|\beta_m(X)|\le C e^{C m/N^2}\Lambda_m(HX)^{-1/2}\).
By [the macroscopic chord reconstruction, §§O1–O3](physical_native_raw_macroscopic_chord.md),
one Weyl pulse merely multiplies that root weight by phases of unit modulus
and the amplitude quotient \(R_{s,m}\) with a uniform algebra norm
bound (scaled pulse in a compact real box). Thus all the charged
weights satisfy the same cap, uniformly, and \(e^{2Cm/N^2}\)
is absorbed for sufficiently large N. Union over rotations and
N²−1 exact nonzero grid shifts costs \(mN^2\), again absorbed.
The Weyl-character echo expression may sum additionally over a
polynomial number of charges \(k\) with unit scalar phases;
the same class is absolutely negligible after that sum.

At \(m=T_N\) many off-grid differences remain. In particular localized
coherent packets match positions only up to \(N^{-1/2}\), not an exact
difference in \(G[N]\) at mesh \(1/N\). The estimates above do not
honestly control those near-pairs; the phase derivative of the
displaced action coincides with the existing packet-center matching
constraint, so it is not an extra first-order oscillation on them.

## Exact partners on finite odd prime supports

The exact-offset estimate actually holds for **all** odd dimensions
supported on a fixed finite set of primes, and all \(m>0\) for which
the chosen nonzero offset \(v\) belongs to \(G_m[N]\). The complete
effective orbit period divides \(m\), no assumption \(T_N\mid m\)
is then necessary. For \(\mathbb Z_p\) with p odd the two reciprocal
eigenvalues of L are distinct modulo p, so on every nonzero vector
modulo p the order equals \(r_p=\operatorname{ord}_p L\): in a splitting
field either a single eigenline or both components see eigenvalues
having the same order. Also \(p\nmid r_p\). Write
\(L^{r_p}=I+p^{a_p}B_p\) with maximal \(a_p\ge1\). The matrix
\(B_p\) is invertible modulo p. Indeed every integral power has form
\(\begin{pmatrix}b&-2c\\-c&b\end{pmatrix}\), \(b^2-2c^2=1\);
since \(b+1\) is a unit at p when \(b\equiv1\bmod p\),
one has \(v_p(b-1)=2v_p(c)\) and the offdiagonal entries dominate.
In particular p-adic binomial lifting shows every primitive offset
of order \(p^s\) has period \(d_p=r_p p^{\max(s-a_p,0)}\).

For p-primary order \(s>a_p\), put \(d=d_p\).
For \(w=(L^{d/p}-I)v\), one has exact order p and
\((L^{d/p}-I)^2v=0\) in the torsion module. Along each p-term suborbit
\(L^{j+i d/p}v=L^j v+i L^j w\). Its first coordinate character sum
is zero when the first coordinate of \(L^j w\) is nonzero.
Two adjacent base times cannot both have that coordinate zero
because \(L_{12}=-4\) is a unit modulo the odd prime. There are at
least \(\lfloor(d/p)/2\rfloor\) good base times, and \(d/p\ge r_p\ge2\)
(the matrix \(L-I\) is invertible mod odd p). At least one third of
the p-term suborbits therefore cancel. For \(s\le a_p\), the finitely
many nonzero offsets have a positive uniform mismatch; if the first
coordinate of all iterates vanished, two adjacent times would force zero.
This proves the requisite \(\kappa<1\) without Fourier estimates.

For fixed finite odd prime support \(\mathcal P\), let \(d_p\) be
the period of the p-primary component of \(v\), and \(d=\mathrm{lcm}\,d_p\).
If some \(s_p-a_p>\max(0,\max_{\ell\ne p,\,\ell\in\mathcal P}v_p(r_\ell))\),
then \(d/d_p\) is prime to p and all other component periods divide
\(d/p\). Thus the same p-term suborbit proof works unchanged in the
full torus: only the p component of \(w\) is nontrivial. If no such
prime exists, all component denominators are bounded in terms of
\(\mathcal P\), and again the finite set of offsets gives uniform
positive mismatch. The same Gibbs and amplitude argument gives the
fixed-track bound. To union over compatible offsets even when \(m\ll N\),
note that \(p^{s_p}\le C_p d_p\le C_p m\), so their total number
is \(O_\mathcal P(m^{2|\mathcal P|})\). Additional independent
sums over all \(N^2\) charges cost powers of N; absorption follows
when \(m\gg \log N\), as in the actual Heisenberg band.

## Soft partners with signed block relinking

Fix
\(\tau=10^{-80}\), \(N=7^n\), fixed constants \(A,C_*>0\), and \(\gamma\in(0,1]\).
Set \(H_n=\lceil \exp(A n^{2/3})\rceil\).
Take any \(H_n\le m\le N^{C_*}\), including physical Heisenberg bands.
Use bare root group \(G_m=\operatorname{Fix}(L^m)\).
For a partition of the m-date circle into consecutive intervals I_b of
length at least \(H_n\), choose a permutation \(\sigma\) of the m dates
which is a translation or a reversal on each interval onto a disjoint
interval of the same length, and choose offsets \(v_b\in (N^{-1}\mathbb Z/\mathbb Z)^2\).
Require at least \(\gamma m\) dates in nonzero-offset intervals. A pair
\(X,Y\in G_m\) is related if, apart from at most \(\delta m\) arbitrary dates,
\[
 d_0(L^jY,\ L^{\sigma(j)}X+L^j v_{b(j)})\le\varepsilon.
\]
There are positive constants \(\varepsilon,\delta,c,C\) independent of
N,m, all tracks and all modular Weyl pulse charges \(k,k'\), so that
the union of these related ordered pairs over all such prescriptions satisfies
\[
  \sum_{\text{related union}} |\beta_m^k(X)\beta_m^{k'}(Y)|
      \le C e^{-cm}.
\]
It is a result in bare conjugacy labels, not arbitrary coincident physical
observations. It does not cover short piecewise matches on the scale of
\(\log N\), arbitrary off-grid offsets, or a full unmarked trace conclusion.

## Fixed positive frequency gap in every nonzero block
Let \(k_*=e_1\) and \(z_*= \nu(e(-k_*\cdot x))\ne0\) from the physical
affine normalizer notes. For any nonzero N-grid offset \(v_b\), its exact
7-order determines a split primitive pair \((A',B')\) in the phase
\(e(k_*\cdot L^j v_b)\) since both entries of the split dual \(e_1\)
are units. If the order exponent s tends to infinity, use the scalar
Fourier estimate behind TRACE-678 §5. Its proof gives a strict
bound \(\exp(-c_A)<1\) already on lengths comparable to
\(\exp(A s^{2/3})\), before asking the error to tend to zero:
at these lengths the degree R is comparable to \(s^{1/3}\),
the saved exponent before the Ford–Korobov root is at least
\(c sR\), and the root is \(O(R^4)\). The boundary term tends to
zero. Partition any length at least \(H_n\) into lengths within a
factor two of \(\exp(A s^{2/3})\) and use the same gap, slightly
reduced. For bounded effective orders, complete periods give a
uniform modulus \(\kappa<1\) by the exact Kloosterman profile and
the incomplete remainder tends to zero locally uniformly.
For a wrapping source block use its longer linear part, losing
at most a factor two of the nonzero date budget; its length is
at least \(H_n/2\), for which the same proof with any smaller A
is valid. Thus a single uniform constant \(\kappa'<1\) bounds
these mean moduli for all nonzero offsets, blocks and starting dates at
large N. Consequently \(D_j=z_*(1-e(-k_*\cdot L^j v_{b(j)}))\) obeys
\(\sum_j |D_j|^2\ge 2\gamma(1-\kappa')|z_*|^2m\).
Select informative dates with \(|D_j|\) exceeding a fixed threshold:
their number is \(\gg_\gamma m\). Thin greedily to a fixed separated set,
removing neighbors in both the original and the \(\sigma\)-permuted calendar.
Each selection removes only a bounded number because \(\sigma\) is a
bijection; throw out a bounded boundary neighborhood first if the
Gibbs lemma is stated with a wrap-around gap. The resulting number
\(q\ge a_\gamma m\), and both lists support separated periodic Gibbs concentration.

## Actual mass and the union of possible tracks
As in the existing near-affine shadow theorem, compare
\[
 Y_*(Y)=\Re\sum_j \overline{D_j}e(-k_*\cdot L^jY),\qquad
 X_*(X)=\Re\sum_j\overline{D_j}
       e(-k_*\cdot L^jv_{b(j)}) e(-k_*\cdot L^{\sigma(j)}X).
\]
The two equilibrium centers differ by at least a constant times \(q\).
Uniform separated concentration (applied with the x-list sorted and its
deterministic coefficients carried along) gives atypical mass \(O(e^{-c_0q})\)
on each side. On related pairs the difference of the two statistics is
bounded by \(O(\varepsilon q+\delta m)\); choose both constants sufficiently
small after fixing \(a_\gamma,c_0\). Thus every related pair has an atypical endpoint.
For a fixed prescription the graph has either degree at most
\(\sum_{i\le\delta m}\binom mi K^i\), with K a fixed finite cell count at
expansivity scale: fix the other endpoint, encode bad dates and target
cells there, and use periodic expansivity. For the column direction the
coded times \(\sigma(j)\) run over the entire period, so the same proof
works even with block interval reversal. Cauchy--Schwarz weighted by the
actual inverse-multiplier probabilities bounds total fixed-track mass
by the degree times \(O(e^{-c_0q/2})\). Choose δ small enough that the
binary entropy plus \(\delta\log K\) costs less than \(c_0a_\gamma/4\).
The literal modulus and bounded Weyl-pulse amplitude quotients then give
\(C e^{-cm}\), uniform in the whole prescription.

There are at most \(B=\lfloor m/H_n\rfloor\) blocks. For each block count
b, an upper bound is \(m\binom{m-1}{b-1}\) for the circular partition,
\(m\,b!\,2^b\) for the rearrangement of lengths, initial image
position and orientations, and \(N^{2b}\) for offsets. Therefore the
logarithm of the number of prescriptions (after summing b) is
\[
 O(\log m)+m\,\mathrm H(1/H_n)
       +O\!\left(\frac{m}{H_n}(\log m+\log N)\right)=o(m)
\]
uniformly for \(H_n\le m\le N^{C_*}\).
An arbitrary choice of track separately for each pair is therefore
covered by this union. Extra sums over polynomially many Weyl charge
insertions do not affect exponential negligibility.
This argument combines the recent exact short-sum controls with
existing near-affine Gibbs and degree tools but uses neither averaging
the physical map nor an assumption of independent orbit phases.

## Finite-prime-support version of the short-block gap

In the same theorem one may allow any fixed finite set
\(\mathcal P\) of odd primes, arbitrary odd N, and only offsets
whose order divides N and has prime support in \(\mathcal P\);
write \(H_N=\lceil\exp(A(\log N)^{2/3})\rceil\).
The counting, Weyl modulus cap and Gibbs part are unchanged.
Here are the changes in the scalar short-sum input, including
the inert primes where there is no split chart over \(\mathbb Z_p\).

Let \(Q=\prod_{p\in\mathcal P}p^{s_p}\) be the actual offset order
and \(w\) a primitive vector modulo Q representing that offset.
Assume Q tends to infinity and a chunk length H is comparable to
\(\exp(A(\log Q)^{2/3})\).
Put \(R=\lceil 4\log Q/\log H\rceil\),
\(b_p=\lceil s_p/R\rceil\),
\(M=\prod p^{b_p}\), and
\(D=M\,\mathrm{lcm}_{p\in\mathcal P}\operatorname{ord}_p L\).
Then \(M^R\) is divisible by Q,
\(\log M=(\log Q)/R+O_\mathcal P(1)\), and \(L^D=I+M\Theta\) with
\(\Theta\) integral. The cost of the same shift averaging is
\(O(DM^2/H)=O_\mathcal P(H^{-1/4})\).
In the product variable \(xy\) expand
\[
 e_1^T L^{j_0+Dxy}w
 \equiv \sum_{j=0}^{R} M^j h_j {xy\choose j}\pmod Q,
 \qquad h_j=e_1^T\Theta^j L^{j_0}w.
\]
At a dominant \(p\), with \(s_p\log p\ge(\log Q)/|\mathcal P|\),
Pell lifting gives \(\Theta=p^c\Theta'\) locally, \(c\) fixed
in terms of \(\mathcal P\), with \(\Theta'\bmod p\) a nonzero
scalar times the invertible off-diagonal Pell matrix.
The two rows \(e_1^T\) and \(e_1^T\Theta'\) span modulo p. Thus in
each pair of consecutive indices, at least one
\(e_1^T(\Theta')^j L^{j_0}w\) is a unit. At those indices the
monomial numerator after multiplying by \(R!\) and extracting
\(M^j\) has valuation \(cj+v_p(R!/j!)\): every higher index
has the extra factor \(M\), with \(b_p\gg R\).
Consequently for at least \(R/25\) middle indices
\(j\in[0.6R,0.7R]\) the exact denominator satisfies
\[
 Q^{0.28/|\mathcal P|}\le q_j
 \le R!\prod_{p\in\mathcal P}p^{\max(s_p-jb_p,0)}
 \le Q^{0.42}
\]
for large Q. The Korobov product saves a factor
\(Q^{-0.1/|\mathcal P|}\) per such index. Apply Ford Theorem 3,
first part, with a fixed sufficiently large coefficient in
\(k=\lceil C_\mathcal P R^2\rceil\) to make its exponent defect
at most \(0.001R^2/|\mathcal P|\). Its prefactor is
\(\exp(O_\mathcal P(R^3\log R))=\exp(o(R\log Q))\).
The normalized bound after rooting is \(\exp(-c_\mathcal P A^3)<1\)
up to a vanishing boundary error, as in the split proof.
Subdivide arbitrary larger H into chunks comparable to
\(\exp(A(\log Q)^{2/3})\). For the bounded-order remainder take
complete periods; the exact finite-prime-support mismatch
follows from the lifting proof in the grid-partner note or
merely from finiteness and \(L_{12}\) being odd-prime invertible
when the order is bounded. This proves the claimed uniform short-block gap.
