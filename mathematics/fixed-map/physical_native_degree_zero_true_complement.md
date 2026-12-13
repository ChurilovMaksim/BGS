# The actual complementary degree-zero band is signed negligible

**BGS-TRACE-702.**
Use the original zero-boundary physical map \(U=KM\), with
\(\tau=10^{-80}\), the actual traceless insertion
\(A=U^*-\overline{z_1}I\), \(z_1=\tau_N(U)\), and \(k=m+1\)
as in [R1–R8](physical_native_adjacent_translated_ramp.md).
The claim is about the term obtained by setting Lie order to zero
in the k dynamical flights, **leaving the exterior insertion A
unchanged**, and then taking the actual geometric pair set in (R1).
It is not a bound for the full physically kicked band.

For the literal Heisenberg band, define R0 to be the once-counted
set left after deleting every imprimitive shore, every same-primitive
orbit pair, and the translated family R1. Its signed degree-zero
band is \(O(N^{-\epsilon})\) for some \(\epsilon>0\) along dimensions
supported on any fixed finite set of odd primes, including \(7^n\).
The same holds for the translated and same-orbit sets
separately. This establishes cancellation **after** the geometric
deletions; an unsupported shortcut would be to use only the deck
classes whose unrestricted aggregate is nonzero, because a zero
class aggregate can become nonzero after deletion.

## C1. Degree zero in the fixed-deck identity

Replace the kick in each flight by the bare one, keeping A fixed.
The same comb and Bloch reading used to prove (R3) gives its exact
fixed-deck identity with \(\mathcal V_0 e_v=e_{Tv}\) and bare
displaced components \(\beta^{n,0}_{k,X}\). Equivalently this is the
constant coefficient on both shores with a common auxiliary
kick strength in the flights only. The bare Gaussian displacement
formula gives
\[
  \beta^{n,0}_{k,X}=c_n e(n\cdot X)\beta^{0,0}_{k,X},\qquad
 |c_n|=1,\quad |\beta^{0,0}_{k,X}|=|G_k|^{-1/2}.
\]
The Hessian is unchanged by displacement at zero coupling and the
remaining critical action is a real scalar for each n. Thus
\(\alpha_X^0=\sum_n a_n\beta^{n,0}_{k,X}\) satisfies
\(|\alpha_X^0|\le N|G_k|^{-1/2}\).
The total unrestricted signed band is \(O((\log N)^{-1})\)
by (J1), or by (L1)–(L5) on the seven-power tower.

## C2. Translated-family cancellation, with the old physical insertion

For each whole strip \(1\le j\le H_k\), execute (R3)–(R6)
with the bare flight. The deck escape proof is simpler:
the two internal dates in the long segment have bounded centered
label \(r(v_i)\) by the same forced recurrence with D=0.
Between them the flight is \(T^\ell\) with \(\ell\asymp k\).
A nonzero integer label cannot remain bounded at both dates, since
\(|u(v)s(v)|\ge1/2\) and its unstable coordinate expands by
\(\lambda^\ell\). The bare long segment is therefore its
zero-label projection in the indicated shifted diagonal; exterior
and short-segment folding are exact. Consequently the selected sum
at a fixed j, before exclusions, is
\(\rho_j=\langle A,Q^j A\rangle_{\tau_N}\) or its complex conjugate,
where \(Q=\operatorname{Ad}_M\). Unlike the full physical argument,
the old A does not commute with the bare M, so the answer is
not the invariant-vector contribution one. Its short correlations
are
\[
 \rho_j=\tau_N(K\operatorname{Ad}_M^j(K^{-1}))-|z_1|^2
\]
up to reversing the sign of j, which is immaterial here.
For \(J=\lfloor c\log N\rfloor\) let
\(A_J=J^{-1}\sum_{h=0}^{J-1}Q^h A\).
Equations (L5)/(J10) give \(\|A_J\|_{\tau_N}^2\ll1/\log N\).
Indeed the finite number of short lags costs O(1/J); the remaining
ones are uniformly power-small, and centering cannot increase the
squared averaged norm.

For a consecutive lag interval \(I\) of length H,
\(\sum_{j\in I}\langle A_J,Q^j A_J\rangle\) is the double
average of translates of \(\sum_{j\in I}\rho_j\) by shifts
of absolute size ≤J. Since \(|\rho_j|\le1\), this changes
that sum by O(J) only. Hence
\[
       \left|\sum_{j=1}^{H_k}\rho_j\right|
            \le H_k\|A_J\|_{\tau_N}^2+O(J)
            \ll k/\log N+\log N.
\]
Use the exact (R7) collision count, applicable with the *bare*
root bound from C1, to pass to once-counted primitive distinct
orbits at exponentially small signed cost, apart from the zero
offset rows handled in C3. Dividing by \(N^2\) and summing
O(N) clocks gives the claimed \(O(1/\log N)\) band.
Weights may be bounded independent of N.

## C3. Same orbit and all imprimitive shores

At deck zero, a bare R3 word at lag j closes only if
\((T^k-I)v=n'-T^{k-j}n\). With the inserted n,n' centered,
this gives \(|u(v)|\le C N\lambda^{-j}\) and \(|s(v)|\le CN\).
A nonzero integer v contradicts the invariant product
when \(j>C'\log N\). Then \(n'=T^{k-j}n\);
applying the same invariant to n shows \(n=n'=0\) when
also \(k-j>C'\log N\). Those terms are absent because \(a_0=0\).
For each remaining O(log N) lag, Cauchy bounds the bare sum
by the zero-lag deck-zero subtotal. That subtotal is
\(\sum_n|a_n|^2\le1\): at j=0 the same argument applies
directly to \((T^k-I)t=n'-n\), now with t after the left
insertion; it forces t=0 and n=n'. Thus all rotations cost
O(log N) before normalization. Multiple counting from short
orbits has exponentially small cost by C1 and the number
\(O(k\lambda^{k/2})\) of imprimitive labels.

For unrestricted imprimitive shores one needs a signed estimate,
not the preceding geometric collision bound. For each divisor
\(d\mid k\), \(d<k\), and \(p=k/d\), the bare repeat character
or the bare specialization of (W17) gives, with a scalar
of modulus one,
\[
 \sum_{X\in G_d}\beta^{n,0}_{k,X}
  = c_{n,d}\sqrt{\frac{|G_d|}{|G_k|}}
        \sum_{X\in G_d} e(n\cdot X)\beta^{0,0}_{d,X}(pN).
\]
Here the repeat multiplies the bare action and Maslov factor
by p, and leaves the character label n fixed. The all-character
bare comb at pN has trace bounded by pN, including even pN.
It follows, also after the N upper bound for
\(\sum |a_n|\), that this shore is polynomial times
\(\lambda^{-(k-d)/2}\). Möbius inclusion–exclusion over proper
periods gives an exponential bound for the signed imprimitive
shore. The opposite unrestricted shore is a finite dimension-N
trace with A and hence bounded by N. Removing all pairs with at
least one imprimitive shore therefore costs exponentially little.
The remaining pair sets partition the bare signed sum. C1–C3
prove the complementary claim.

## C4. A power saving in the translated portion and hence in the true complement

Equation (P2) in
[the midpoint theorem](physical_native_degree_zero_midpoint_modes.md)
strengthens the full unrestricted signed band to \(O(N^{-\epsilon_0})\)
by the zero Fourier mode. Here we upgrade C2 to a power saving
without a small-lag approximation. Take a coarse divisor
\(q\asymp N^\delta\), \(q^2\mid N\), for \(\delta>0\) chosen below,
and let \(Q_N=N\prod_{p\in\mathcal P} l_p\) be the common scalar clock
from (J2), \(L_0=Q_N/q\). Then \(T^{aL_0}=I\bmod N/q\)
for every \(0\le a<q\). Thus \(M^{aL_0}\) commutes exactly with all
raw Weyls \(D_{qv}\). The modular symplectic annihilator of these
labels is \(H=(N/q)(\mathbb Z/q)^2\); covariance under conjugation by
\(D_{qv}\) shows the whole Weyl coefficient array of \(M^{aL_0}\)
is supported on H. Its normalized Hilbert--Schmidt norm is one,
so its Weyl coefficient \(\ell^1\) norm is at most \(q\).

Expand both \(M^{aL_0}\) and its adjoint in
\(\tau_N(K M^{aL_0}K^{-1}M^{-aL_0})\).
When the first Weyl label is nonzero, (P3) applies; when only the
second is nonzero the trace is exactly zero. The all-zero term is
\(|\tau_N(M^{aL_0})|^2\). The bare Weyl supertrace and (P6)
bound it by \(C(\gcd(a,q)/q)^2\): indeed
\(\gcd(aL_0,N)/N=\gcd(a\prod l_p,q)/q\).
Therefore
\[
  \frac1q\sum_{a=0}^{q-1}|\rho_{aL_0}|
      \ \lesssim_{\mathcal P}\ q^{-1}+q^2(N/q)^{-\epsilon}.
\]
Here the small scalar subtraction has no effect on the estimate,
and the mean of the squared gcd ratio is
\(\le q^{-1}\sum_{d\mid q} d^{-1}=O_{\mathcal P}(q^{-1})\).
This works without any split hypothesis.

The positive spectral measure of \(Q=\operatorname{Ad}_M\) on A
has indices t in the centered clock of length \(Q_N\). Eigenvalues of
\(Q^{L_0}\) group by \(r=t\bmod q\). Fourier projection on this
q-clock shows that every such group has mass at most
\(C(q^{-1}+q^2(N/q)^{-\epsilon})\).
For centered residue r we have \(|t|\ge|r|\), and since \(Q_N\asymp N\)
the normalized geometric lag sum satisfies
\[
       N^{-1}\left|\sum_{j=1}^{H_k}e(jt/Q_N)\right|
                    \le C/(1+|r|).
\]
Summing by residue gives the \(O(\log(2q)
[q^{-1}+q^2(N/q)^{-\epsilon}])\) bound for each normalized signed
lag subtotal in C2. Choose \(\delta>0\) sufficiently small, e.g.
\(2\delta<\epsilon(1-\delta)\).
Combining this power saving with (P2) at the zero mode and C3
proves the complementary degree-zero band is power-small.
No estimate has been derived here for general Lie degree
or for the full physically kicked band.

## C5. The sharp balanced classes in the method-obstruction theorem

For a fixed Boolean combination of the axis cuts of (Z1),
the signed degree-zero band after the actual translated and
primitive exclusions is also power-small. The proof does not
replace a geometric mask by its absolute weights.

Write \(z\) for centered \(T^h t\bmod N\), and regard each cut
as a predicate on \(u(z/N)\) or \(s(z/N)\). Both lists of
projections have minimum spacing \(\gg N^{-2}\): for a nonzero
integer difference d of centered points,
\(|u(d)s(d)|\ge1/2\) and each coordinate is \(O(N)\).
For a sharp threshold move it, preserving the predicate on every
sample, into the interior of a gap of width \(\gg N^{-2}\).
This also handles exact sample equality by choosing the appropriate
side. Regard the one-dimensional step as periodic on a fixed
interval strictly longer than the range of all sampled projections.
Smooth it in the gap at scale \(cN^{-2}\), and at the remote
periodic reset. It agrees exactly on the samples. Its Fourier
coefficients are bounded by a common majorant
\[
 C(1+|j|)^{-1}(1+|j|N^{-2})^{-2}.
\]
Indeed bounded total variation gives the first factor, and
three integrations by parts across the smoothed transition give
\(CN^4|j|^{-3}\) for the tail. The constants are independent
of a fixed or varying threshold within the sampled range.

Each real plane wave in the sampled coordinates has modular
Weyl character DFT \(\ell^1\) norm \(O((1+\log N)^2)\):
in each coordinate the finite geometric-series coefficient is
bounded by one at the closest grid frequency and by C divided
by distance in rank from it elsewhere. Thus the sampled step
has \(\ell^1\) Fourier norm \(O((1+\log N)^3)\), with a common
coefficientwise majorant if the threshold varies with the clock.
The same is true with a larger fixed power of the logarithm for
a fixed finite Boolean combination, by convolution of majorants.

For every individual Fourier character the normalized signed
degree-zero subtotal is (P1), with a uniform power saving after
summing over the canonical clocks. Multiplying by the mask
coefficients, taking a common coefficientwise majorant if needed,
and summing yields \(O(N^{-\epsilon_2})\) for the signed sharp mask.
The canonical class representatives in (Z2) determine z uniquely
for every reachable degree-zero class. For example the retained
\(|u(z)|,|s(z)|\ge\eta N\) labels in (Z1) therefore describe
exactly such a hard mask, with O(N²) reachable nonzero classes.
If the threshold is instead applied to the slightly displaced
centered representative in (Z2), the error is exponential and
can alter only O(1) projected labels per boundary; each carries
word mass at most one by (Z3). Their total band cost is O(1/N).

Finally, intersect this mask with the polynomial set of actual
degree-zero reachable classes. If the Boolean mask includes deck zero,
remove that class at \(O(1/N)\) cost by C3. For each remaining class
in this specified polynomial-size family
the R5/Z2 primitive and translated collision estimates, now
applied using the bare root bound C1, make the signed replacement
by its true complementary pairs exponentially small. We do not
erase exponentially many canceled classes or claim that arbitrary
class masks have small signed energy. This gives simultaneous
divergent absolute mass (Z1) and power-small signed band on the
*same* explicit sharp balanced family.

## C6. Hard midpoint masks on the entire geometric pair set

The power bound extends from the polynomially many reachable classes
in C5 to **all classes after the actual pair exclusions**, including
those whose unrestricted degree-zero aggregate vanishes. The issue
is that their individual terms need not vanish after the exclusions.

Use the same \(h=\lfloor k/2\rfloor\) and \(B=(T^k-I)T^{-h}\) as
in Z1. The centered quotient variable on an ordered pair is exactly
\[
  \{B^{-1}w\}_{\rm cen}=\{J L^h(Y-X)\}_{\rm cen},
       \qquad [w]=\iota(Y-X).                                     \tag{C6}
\]
Apply any fixed finite Boolean combination of upper or lower thresholds
on either \(u\) or \(s\) of this variable. Thresholds, with any
equality convention, may depend on the clock but the number of cuts
is bounded. These include the sharp cuts on the scaled eigencoordinates
of \(w_{\rm can}\), since B acts diagonally in those coordinates.
For such masks the degree-zero signed subtotals on the full pair set,
the translated family, the same-primitive-orbit family, and the true
complement each satisfy the power bound after summing the **absolute
values of the clock subtotals** divided by \(N^2\).
Here and below the same mask on the midpoint difference is used for
every pair of a given clock; a lag-dependent selection is not asserted.

The unrestricted claim is already C5, **before** its last replacement:
the unrestricted signed aggregate vanishes outside the reachable
classes by (Z2), and the tiny displacement of the representative was
accounted for there. We estimate the exclusions directly.

### Polygon Fourier bounds

Let \(D=|G_k|\). The argument of the mask belongs to
\(D^{-1}\mathbb Z^2/\mathbb Z^2\). Choose a smooth periodic function F
equal to the exact mask on this **entire** grid, with values in \([0,1]\).
Indeed take the fundamental square with seams moved slightly to the
left of \(-1/2\), by \(cD^{-2}\), preserving every centered sample.
As in C5, the two axis projections on the centered grid have spacing
\(\gtrsim D^{-2}\); move each threshold to leave clearance \(cD^{-2}\)
from every sample, preserving its truth values. The modified set is a
union of a bounded number of polygons. Convolve periodically with a
nonnegative smooth compactly supported unit-mass bump of radius
\(cD^{-2}/3\). For nonzero \(\ell\in\mathbb Z^2\),
\[
 |\widehat F(\ell)|\le
 \frac C{|\ell|}\,(1+|\ell|/D^2)^{-3}
                  \sum_e(1+|\ell\cdot t_e|)^{-1},                   \tag{C7}
\]
where \(t_e\) is a unit tangent to edge e, including square edges.
This follows by the divergence theorem in the frequency direction
and direct integration along each segment, then the bump estimate.
All constants are uniform even for short edges.

For any set of frequencies separated from one another and from zero
by at least \(R_0\ge1\), the sum of (C7) over the set is
\(O((1+\log D)^2/R_0)\). Indeed in dyadic ranges
\(|\ell|\asymp R\gtrsim R_0\) and
\(1+|\ell\cdot t_e|\asymp U\lesssim R\), the count is
\(O((1+R/R_0)(1+U/R_0))\) by disjoint disks. Divide by \(RU\)
and sum the ranges with the displayed decay. In particular
\(\|F\|_{\mathcal A}=O(k^2)\).

### Exact support separation in a translated strip

For the forward strip at date j, write \(Y=L^j(X+Z_a)\),
\(a\in\mathcal W_j\); allow all roots and include zero offset.
We also use the zero-offset strip alone. For a character at
frequency \(\ell\) in (C6), put \(p_\ell=-T^{-h}J\ell\).
It multiplies by \(e(p_\ell\cdot(Y-X))\), hence shifts n and n'
in (R3) to \(n+p_\ell,n'+p_\ell\), up to constants of modulus one
by C1. The bare identity in C1 for any integer insertion follows
directly by completing the same translated quadratic, without
a size restriction on the translation. The unrestricted integer
lifts in (R3) are likewise valid at every fixed frequency.
Thus the contribution for each \(a,n,n'\) is zero unless
\[
 N a+n'-T^{-j}n+(I-T^{-j})p_\ell
                            \in(T^k-I)\mathbb Z^2,                   \tag{C8}
\]
and has modulus at most \(|a_{n'}a_n|\) if supported:
the bare path is unique. Here \(a_n\) are the original physical
coefficients of A. Equation (C8) uses \(T^{k-j}\equiv T^{-j}\)
in the integer quotient.

For \(1\le j\le k/2-20\log_\lambda k\), the set of supported
frequencies, augmented by zero, is \(k^8\)-separated for all large k.
Indeed subtract two solutions, including the dummy zero solution
\(a=n=n'=\ell=0\) if needed. If \(0<|\Delta\ell|\le k^8\),
the unstable coordinate of the difference on the left of (C8)
is \(O(N+\lambda^{-h} k^8)=O(N)\), while the stable coordinate
is \(O(N\lambda^j+\lambda^{h+j}k^8)\). Their product is
\(o(\lambda^k)\). Every nonzero vector in \((T^k-I)\mathbb Z^2\)
has absolute coordinate product \(\gtrsim\lambda^k\) by the
integer quadratic norm. Hence the difference must vanish. But the
stable coordinate of \((I-T^{-j})p_{\Delta\ell}\) has magnitude
\[
       (\lambda^j-1)\lambda^h |s(J\Delta\ell)|
                                  \gtrsim\lambda^{h+j}/k^8,
\]
again by the quadratic norm. This dominates the \(O(N\lambda^j)\)
rest, a contradiction.

For fixed frequency the total tested modulus after summing the
admissible triples is at most one. To see it fix n and compare
two solutions: \(N\Delta a+\Delta n'\) has coordinate product
\(O(N^2\lambda^j)\), hence vanishes by the same lattice test.
Centered representatives imply \(\Delta n'=\Delta a=0\).
Interchanging n and n' gives \(N\Delta a-T^{-j}\Delta n=0\)
and the same uniqueness by unimodularity. Thus the admissible
pairs form a partial permutation with unique a; apply Cauchy and
\(\sum |a_n|^2\le1\).

Consequently each such strip with its mask differs from its unmasked
subtotal times \(\widehat F(0)\) by \(O(k^{-6})\) before normalization.
The transpose uses \(F(-\,\cdot\,)\), with the same mean. For the
translated family \(j\le H_k\), the separation range holds eventually
since \(1/2-H_k/k\ge10^{-50}\). As in C2, the absolute collision
and primitive corrections still cost exponentially little, and
subtract the zero offsets by the zero-offset strip estimate.
The mean term has the power bound from C4 and C3. For rotations
outside the translated range, reflect dates longer than k/2 and
use the same zero-offset argument. The remaining \(O(\log k)\)
middle dates, including their masks, cost at most one each by
Cauchy and C3; the identity date has the same bound.

Finally, on unrestricted imprimitive shores each Fourier character
factors into two single-shore characters. The C3 repetition estimate
is uniform in any such extra bare character by the all-character
bound. The opposite full shore has modulus at most \(N\sum|a_n|\)
by the same bound; use inclusion-exclusion for the two bad shores.
The Wiener cost \(O(k^2)\) is absorbed. These estimates prove the
assertion by the partition into the deleted families and the actual
complement, without inferring support after any deletion.
