# A nearly full-area two-dimensional Weyl frame for the literal quantum map

**BGS-TRACE-752.** All maps and Weyls use the unchanged fixed algebraic
kick τ=10^-80, zero boundary character and odd N. This is a true physical
statement, including the signed primitive-complement operator tested on
a noncommutative mark space; it does not determine the unmarked plateau.

Use the native label convention T=[[3,2],[4,3]], with
u(q,p)=q+p/√2, s(q,p)=q−p/√2, λ=3+√8, M(v)=||v||∞,
r(v)=max(|u|,|s|), and K(v)=(|u|+|s|)/2=max(|q|,|p|/√2).
For integer frequency radius R≥1 define
\[
  \Omega_R=\{0<M(v)\le R:\quad 1/5\le |u|/|s|\le5\}.
\]
It is the union of the two exact integer wedges
\(9p^2\le8q^2\) OR \(9q^2\le2p^2\), in the centered square, with
zero omitted. Its size is \(2\sqrt2\,R^2+O(R)\), corresponding to
fraction \(1/\sqrt2\) of the square. For any choice \(R=o(N)\) and
\[
 J=\left\lfloor\log_6\frac{N}{50(R+\lceil\log N\rceil)}\right\rfloor ,
\]
sufficiently large N has J≥1 and the Gram matrix of the J consecutive
translates of the physical HS-normalized Weyls in \(\Omega_R\) differs
from identity in operator norm by at most \(10^{-39}+o(1)\).
Here the tiny safe constant is not optimized. In particular every
angular arc of width \(1/J\) has compressed adjoint spectral
mass \(O(1/J)\), uniformly even for moving center, and the
normalized-HS projection of a commuting unit vector onto the cone
has squared norm \(O(1/J)\). Choosing \(R=N^{1-\eta}\) gives
order \(N^{2-2\eta}\) marks with \(J\asymp\log N\);
choosing \(R=N/\log^d N\) gives order \(N^2/\log^{2d}N\) marks
with \(J\asymp\log\log N\).

## Exact integer-cover transfer

Let Q be the native unitary on the integer Weyl cover from [TRACE-496](physical_native_weyl_null_deck_class.md),
with sine commutator generator, bare flight T and finite Fourier
increments of sup norm/radius at most 9; outgoing coefficient sum
at a label v is bounded by \(W M(v)\), \(W<50\). Thus at input v
the absolute a-insertion Taylor majorant is
\[
   \frac{(50|\tau|)^a}{a!}\prod_{i=0}^{a-1}(7M+9i).
\]
The bound and phases are exact native quantum (not Egorov). For weighted
comparisons put \(h(v)=e^{b(|s|-|u|)}\), b=1/16, \(H=\operatorname{diag}h\),
\(S=H Q H^{-1}\), \(S_0=H T H^{-1}\), \(\Delta=S-S_0\).
Work initially entrywise or on finite symmetric lattice compressions.
The bare exponent decrement is \(bD(v)\), where
\(D(v)=(\lambda-1)|u|+(1-\lambda^{-1})|s|\ge\max(.8M,2\sqrt2)\)
by [TRACE-501](physical_native_weyl_deck_eighty_percent.md). A shift costs at most \(e^{18b}\).
For \(z=50|\tau|e^{18b}<2\cdot10^{-78}\), the sum of all non-bare
weighted absolute columns is bounded columnwise by
\[
 e^{-bD(v)}\{(1-9z)^{-7M/9}-1\}.
\]
Indeed the rising factorial series has exactly this majorant.
The bracket is bounded by \(3\cdot10^{-77} M e^{3\cdot10^{-77}M}\)
using \(-\log(1-9z)\le18z\) and \(e^a-1\le a e^a\).
These estimates imply S and S0 have summable entries; in particular
they define trace-class bounded operators. Their nonzero-sector
operator norms are at most \(\rho=.9\), since \(S_0\) is a weighted
permutation of norm at most \(e^{-\sqrt2/8}<6/7\) and
\(\|\Delta\|\) is below the tiny bounds below.

## One-ended and direct cone estimates

Let P project onto \(\Omega_R\). The bare maps
\(A_0=S_0HP\), \(B_0=PH^{-1}S_0\) are contractions. For the input
map \(A_0\), \(h(Tv)\le1\) if v is in the cone;
for the output map \(B_0\), \(h(T^{-1}w)^{-1}\le1\)
if w is in the cone. The native bare dynamics multiplies
\(|u|/|s|\) by \(\lambda^2>25\), and hence has no nonzero
cone-to-cone return at any lag.

The perturbation operators \(\Delta\), \(\Delta HP\) and
\(PH^{-1}\Delta\), and the direct block \(PQP\), each have
operator norm at most \(\epsilon=10^{-42}\). This bound is purely
a sum of absolute coefficients, uniform in N and R.

* For \(\Delta\), use the weighted binomial bound above. For
  \(\Delta HP\), replace \(h(Tv)/h(v)\) by \(h(Tv)\) because
  the input endpoint has been unweighted. On the cone
  \(|u|\ge M/(3\sqrt2)\) implies
  \(\lambda|u|-\lambda^{-1}|s|\ge(\lambda-5/\lambda)|u|>M\).
  The column sum is again bounded by \(3\cdot10^{-77}M e^{-M/25}\)
  in either case. Sum over the at most 8M lattice sites per shell.

* For \(PH^{-1}\Delta\), the final weight has canceled. For
  \(|s|\ge6|u|\), the remaining input factor
  \(h(v)^{-1}\le e^{-bM}\), since
  \(|s|-|u|\ge(5/7)(|s|+|u|)\ge (5\sqrt2/7)M>M\).
  The same type of binomial upper bound works without charging
  any insertion weights. Otherwise \(|u|>2M/(7\sqrt2)\) and any
  Taylor word of a increments reaching the cone must satisfy
  \[
    54a\ge(\lambda-30/\lambda)|u|,\qquad a\ge M/450 .
  \]
  The first inequality is forced by
  \(|u(w)|\le5|s(w)|\) and at most 9a forcing in each eigencoordinate.
  The second follows, for example, from \(\lambda>29/5\),
  \(\sqrt2<10/7\). The case a=0 does not occur in the perturbation.
  For \(a\ge M/450\), the unweighted Taylor mass at order a is
  at most \(10^{-74a}\) by factorial and support bounds. Multiplying
  by \(h(v)^{-1}\le e^{2bM}\le e^{56.25a}<10^{25a}\)
  yields \(10^{-49a}\). Summing first over \(M\le450a\),
  with at most \(8M\) sites per shell, gives \(<3\cdot10^{-43}\).
  Together with the stable-input bound this is below ε.

* For \(PQP\), both endpoints unweighted, if v,w both belong
  to the cone, the same force inequality uses
  \(54a\ge(\lambda-25/\lambda)|u|\), hence \(a\ge M/160\).
  There is no bare term. The unweighted \(10^{-74a}\) tail
  and shell sum give a bound well below ε.

Use \(A=SHP,\ B=PH^{-1}S\) as bounded one-step end maps.
For \(k=n+2\), finite compressions telescope the weights
to identify the physical integer-cover entries of
\(P Q^k P=B S^n A\): Q compressions converge strongly with
bounded powers, S compressions converge in trace norm,
and the end maps stay bounded and converge strongly by their
explicit decomposition. Subtract the zero bare counterpart
\(B_0S_0^n A_0\). The bound is
\((2+\epsilon)\epsilon\rho^n+\epsilon n\rho^{n-1}\), with
second term taken as zero when n=0. Together with k=1,
the positive-lag norm sum is at most \(122\epsilon\) (use a
slightly larger harmless constant if desired). Schur over time
blocks gives the advertised microscopic Gram defect after the
finite-fiber transfer below.

## No-wrap comparison on logarithmic windows

Use [TRACE-690 (B9)](physical_native_cyclic_insertion_frame.md): at each centered input v truncate its ordered kick
following T at Taylor degree \(D(v)=\lfloor(.1r(v)+J_0)/9\rfloor\),
\(J_0=\lceil\log N\rceil\). The omitted column has absolute sum
\(\le2 e^{-18(.1r(v)+J_0)}\), on the integer cover and on the
physical finite zero-character fiber: exact aliasing sums
integer coefficients with unit modulus phases, so does not increase
the column upper bound. Summing squared column Euclidean bounds
gives operator perturbation \(O(N^{-18})\) in both spaces.
Their true propagators have norm one; thus at t=O(log N) the
power error is \(O(tN^{-18})\), uniformly in input coefficients.

Any retained path satisfies \(r(v_{i+1})\le6r(v_i)+J_0\).
From the chosen cone, \(r(v_0)<2R\), and for all \(t\le J\)
the resulting bound is below \(N/25\). All intermediate
labels (including each partial kick word) stay in the centered
fundamental square. Integer and finite truncated entries thus
coincide exactly on these input histories, with no phase aliases.
The small-t equality is not asserted at Heisenberg times.
Use the operator errors, not an entrywise dimension multiplier.
The negative-lag blocks are adjoints, and shifting the outside
origin does not affect the time frame.

## Genuine long-time signed complement on the large cone

Let P now denote the projection to the finite physical cone subspace.
For a unit vector there, the modulated short frame bounds the mass of
any \(1/J\)-arc in its adjoint spectral measure by \(C/J\), as a Fejér
peak estimate. The normalized symmetric Dirichlet multiplier of length
\(L\asymp N\) integrates in absolute value against this measure to
\(O(1/J+\log J/L)\): bound the central arc by its mass, and use the
\(J/(L r)\) kernel bound on the r-th arc shell. By polarization this is
an operator-norm bound on the compressed average of \(V^j\).
No classical or semiclassical comparison of \(V^j\) at \(j\asymp N\)
enters.

For the exact geometric distinct-primitive complement \(\mathcal C_k\)
of [TRACE-696 (G1)](physical_native_adjacent_dirichlet_operator.md), with \(k=m+1\), let
\(Y_k=U^{-k}-\overline{\tau_N(U^k)}I\), use canonical weights w_m, and set
\(G_N=N^{-2}\sum_m w_m P\mathcal M(\mathcal C_k)P\). Then
\[
  \big\|G_N-\sum_m w_m |P Y_k\rangle\langle P Y_k|\big\|_{\rm op}
       =O_\tau(1/J).
\]
The same sum estimate holds for arbitrary unit-nuclear test masks
on this HS-normalized dictionary, allowed to change with the
outside clock. It follows directly by applying the Dirichlet
bound inside G1, because the total outside scale
\(N^{-2}\sum_m w_m(2H_k+1)\) stays bounded. Here there is no
extra factor N: these Weyls are normalized in HS, unlike the
physical single-site P_x marks. The error from the exact selected
primitive geometry in G1 is exponentially small.

Consequently the compressed signed operator is bounded below by
\(-O_\tau(1/J)\), and a positive comparison operator has rank
at most \(N-1\) because all Y_k belong to the centered polynomial
commutant of U. Its trace is \(O_\tau(N/J)\), since the modulated
frame at the zero phase bounds \(\|P Y_k\|^2=O_\tau(1/J)\)
for every k. For each fixed δ>0, at most
\(O_{\tau,\delta}(N/J)\) eigenvalues can exceed δ (when J grows).
These are operator-norm and rank statements on a 2D
noncommutative mark space. They do not bound an unnormalized
trace over its growing dimension, do not include the scalar
plateau direction, and do not solve the signed CUE comparison.

Old TRACE-496/501 and the [anisotropic force-floor theorem](physical_native_anisotropic_force_floor.md) provide
the weighted Word bounds, and TRACE-690 B9 provides the degree-tail
tool; no priority for those inputs is claimed. The new steps are
the broad cone endpoint removal on the exact cover, its verified
finite no-wrap transfer for genuinely many consecutive copies,
and its use in the actual G1 signed block.

## Wider coverage at the same logarithmic and signed rates

One may instead use the wider cone \(1/33\le |u|/|s|\le33\).
Its exact lattice test is \(289p^2\le512q^2\) OR
\(289q^2\le128p^2\), excluding zero. In a centered square its
limiting area fraction is \(1-33\sqrt2/1088>0.95\).
Indeed the horizontal and vertical wedges have slopes
\(16\sqrt2/17\) and \(16/(17\sqrt2)\), respectively. The former
exceeds one so its fractional square area is
\(1-17/(32\sqrt2)\); the latter gives \(8/(17\sqrt2)\).
Lattice counting differs from area by \(O(R)\).

For this cone, one may retain the same weights and no-wrap
comparison. The two bare end maps are contractions, since
\(33<\lambda^2\). The bare compressed return can occur at the
first lag but not from the second onward, since
\(33^2<\lambda^4\). For all \(k\ge2\) the same end-factorization
argument gives a summably tiny cross-cone norm:
the unweighted input cone cap for \(\Delta H P\) uses
\[
 b(\lambda-33/\lambda)|u|>(1/3000)M;
\]
here \(|u|\ge\sqrt2 M/34\). For \(P H^{-1}\Delta\), if
\(|s|\ge1.01|u|\), then \(h(v)^{-1}\le e^{-M/3000}\).
These two radial margins with the rising-series factor give
absolute sums below \(10^{-65}\). On the remaining inputs,
to land in the wider cone a word must satisfy
\(306a\ge\lambda|u|-(33/\lambda)|s|>
(\lambda-33.33/\lambda)|u|\), so \(M<5000a\).
There is a useful endpoint bound independent of this last
constant: \(h(v)^{-1}\le \exp(b\,306a/\lambda)<e^{4a}\).
If \(|u|\le|s|\) it is trivial. Otherwise it follows from the
same forcing inequality and \(33/\lambda\le\lambda\).
Thus the absolute tail after unweighting is bounded by the
geometric series with base
\(50e|\tau|(7\cdot5000+9)e^4<10^{-71}\)
and summing shells \(M<5000a\) gives less than \(10^{-60}\).
The common perturbation outside both ends is as before.

Split the logarithmic time frame into even and odd dates:
within each subframe all nonzero lags are at least two,
and Schur gives \(1+O(10^{-57})+o(1)\). Combining the two
syntheses gives squared norm at most
\(2+O(10^{-57})+o(1)\). The modulated arc, Dirichlet,
commutant and actual signed estimates consequently retain
the same orders \(O(1/J)\) and \(O_\delta(N/J)\), now for
over 95 percent of any square of sublinear radius. The allowed
first-lag overlaps are why this version does not assert a
near-isometric full Gram. The narrower cone retains that sharper
Gram constant, and neither version includes the scalar.

The [finite verifier](../../computations/verification/replay_native_open_weyl_cone.py)
checks integer cone, counting, no-return and no-wrap majorants. These
computations do not certify the physical adjoint-G1 operator limit.

## General angular aperture by fixed end caps

There is a quantitative tradeoff between angular coverage and the frame
constant. For a fixed \(K\ge2\) take the cone \(\Omega_R(K)\) with
\(1/K\le |u|/|s|\le K\) and \(0<M\le R\), and let \(h\) be the
least positive integer with \(D=\lambda^h\ge2K\), so \(D<12K\).
If \(10^{20} h K^5|\tau|\le10^{-2}\), the same finite-fiber window
and its \(O(1/J)\) signed compression hold with frame bound
\[
  2h\{1+2\cdot10^{20}hK^5|\tau|+o(1)\}.
\]
The implicit constants in consequence statements may depend on fixed K.
For \(K\ge3+2\sqrt2\) the limiting fraction of the centered square
is \(1-\sqrt2 K/(K^2-1)\) (the two slopes are
\(\sqrt2(K-1)/(K+1)\) and \((K-1)/(\sqrt2(K+1))\)).
For example \(K=10^6\) qualifies at the literal kick and covers
over \(99.9998\%\) of each sublinear square. This is still a
vanishing fraction of the full modular square when \(R=o(N)\).

Here are bounds for the end-cap argument. Use \(b=1/(64K)\) in
the weight H, and \(A_h=S^hHP,\ B_h=PH^{-1}S^h\).
For a total of a insertions through h kicks, sum the multinomial
orders and bound each intermediate carrier by \(18D(M+a)\) in
sup norm, using the bound on each native shift and
\(\|T^i\|_\infty\le2D\) for \(0\le i\le h\).
The resulting unweighted word bound is
\([18Wh|\tau|D]^a(M+a)^a/a!\).
On the input cap the bare endpoint satisfies
\(h(T^h v)\le e^{-bM}\): \(|u|\ge\sqrt2 M/(K+1)\) and
the net margin is \(D-K/D\). The extra uncontracted weight
per insertion costs at most \(e^{9b(D+1)}<8\), since the
unstable increment grows by at most D and the stable one
by at most one. On the good output-cap inputs \(|s|\ge2|u|\)
the input inverse weight supplies \(e^{-bM/3}\).
Both good parts now sum against
\((M+a)^a/a!\le e^a\binom{M+a}{a}\),
which follows from \(M+i\ge i(M+a)/a\) and \(a^a/a!\le e^a\).
The resulting positive insertions give
\((1-q)^{-M-1}-1\), where
\(q\le259200 hK|\tau|\). Our smallness condition ensures
\(q\le b/100\). The good columns are at most
\(4q(M+1)e^{-bM/4}\).
Using \(\sum_{M\ge1}M^2e^{-bM/4}\le2(1+4/b)^3\)
and shell size 8M bounds their absolute sums by
\(16000q/b^3\).

For the remaining output-cap inputs \(|s|<2|u|\), any word
landing in the cone must satisfy
\(9(D+K)a\ge(D-2K/D)|u|\), hence \(M\le40a\).
The same argument before weakening \(|s|\) gives
\(9(D+K)a\ge D|u|-(K/D)|s|\);
since \(D^2>K\) this implies
\(h(v)^{-1}\le e^{9b(D+K)a/D}\le e^{80ba}<2^a\)
(using \(|s|\ge|u|\) trivially when appropriate).
The raw factorial bound now gives a tail with base at most
\(2.7\cdot10^6 hK|\tau|\), summable after the
\(O(a^2)\) shell count from \(M\le40a\).
These estimates bound either end-map perturbation by
\(1.4\cdot10^{16}h K^4|\tau|\).
The analogous one-step weighted middle perturbation is at most
\(1.7\cdot10^{11}K^3|\tau|\): its radial bound uses
\(D(v)\ge .8M\), insertion cost \(e^{18b}<2\),
and \(\sum M^2 e^{-bM/2}\le2(1+2/b)^3\).
Thus the middle contraction has radius at most \(1-b/2\),
while the bare end maps are contractions by the same sign
conditions. Bare returns are zero for lags at least \(2h\).
Telescoping \(B_h S^{k-2h} A_h\) at these lags and summing
the geometric series leaves total positive-lag norm at most
\(10^{20}hK^5|\tau|\). The residue-class split modulo \(2h\)
and the physical no-wrap error prove the stated frame bound.
The scalar always remains excluded.

## A near-optimal density bound for nearly isometric frames

Throughout this optional density and near-attainment section, assume \(R=R_N\to\infty\) as well as \(R_N=o(N)\). The preceding main frame and no-wrap estimates do not require growing R.

For the literal nonzero kick, a flux argument also bounds the density
of *any* time-frame subspace of the centered Weyl square
\(B=B_R\), not just an angular selector. Let \(P\le B\) be any
orthogonal projection of rank d, and suppose its J-translate synthesis
has squared norm at most \(C_{\rm fr}\) with \(J\to\infty\).
The projections and traces here are ordinary operators on HS space.
For every fixed \(L\le J\), with \(S=\operatorname{Ad}_U\) in
the physical finite Hilbert space, one has
\[
 d\le \operatorname{Tr}(B S^L B S^{-L})
       +C_{\rm fr}\operatorname{Tr}(B-SBS^*)_+ .
\]
Indeed \(B\le A+SBS^*\), with \(A=(B-SBS^*)_+\);
iterate L times and test against P. The sum of the L translated
projectors \(S^{-t}PS^t\) has norm at most \(C_{\rm fr}\) by
the frame assumption (change the time origin for negative shifts).
The last survivor term is bounded by the stated trace using \(P\le B\).

Both traces have elementary bounds on the **kicked finite** torus.
Fix a small \(\eta>0\), take \(r=\lfloor\eta R\rfloor\), and use
degree-r ordered truncation in each kick for a fixed number of
steps. On reachable columns with \(M(v)\le C\lambda^L R\)
the exact sine Taylor estimate, \(\eta>0\) fixed, gives
exponentially small column error in R when
\(10^5|\tau|\lambda^L/\eta<1/2\). Restrict each telescoping step
to the corresponding reached support: there are \(O_L(R^2)\)
columns, so the resulting operator error remains exponentially
small (with a possibly reduced constant). Since \(R=o(N)\)
and L is fixed, all retained paths stay inside the centered
finite grid, including their intermediate shifts. The counting
below is on the integer lattice for that reason, not a bare-map
replacement of the physical operator.

For flux, take \(P_{\rm in}\) on labels whose input p and
bare output second coordinate \((Tv)_2\) lie in
\([-(1-\eta)R,(1-\eta)R]\).
Their q and \((Tv)_1\) then lie in the same interval:
\(q=((Tv)_2-3p)/4\) and \((Tv)_1=(3(Tv)_2-p)/4\).
The lattice determinant in \((p,(Tv)_2)\) is 4.
Use a one-step truncation at degree \(\lfloor\eta R/10\rfloor\)
so all continued endpoints stay in \(B_R\) (max generator
shift 9), with the same exponential tail. Then
\[
 \operatorname{rank} P_{\rm in}
 =\tfrac14(1-\eta)^2 \operatorname{rank}B+O(R),
 \qquad
 \operatorname{Tr}((I-B)SP_{\rm in}S^*)=o(\operatorname{rank}B).
\]
With \(F=SP_{\rm in}S^*\le SBS^*\), trace monotonicity of the
positive part bounds flux by
\(\operatorname{Tr}(B-F)_+=\operatorname{rank}B-\operatorname{rank}F+
\operatorname{Tr}(F-B)_+\).
The last term is at most \(\|F-BFB\|_1\le
2\sqrt{\operatorname{rank}F\operatorname{Tr}((I-B)F)}\),
by expanding \(F-BFB=(I-B)F+BF(I-B)\).
This gives flux fraction at most \(1-(1-\eta)^2/4+o(1)\).

For survival after L steps, any retained endpoint in \(B_R\)
requires \(\|T^L v\|_\infty\le R+4\eta\lambda^L R\):
the sum of length-L propagated radius increments is at most
\(9\sqrt2\,\eta R(\lambda^L-1)/(\lambda-1)\).
For each initial p in \([-R,R]\), the second component
\((T^L v)_2\) is spaced by \((T^L)_{21}\) as q varies.
The survivor trace is bounded by the count of these labels,
plus \(o(\operatorname{rank}B)\) from truncated error. Thus its
fraction is at most \(1/(T^L)_{21}+6\eta+o(1)\), since
\((T^L)_{21}=\sqrt2(\lambda^L-\lambda^{-L})/2\).
With \(L=36,\ \eta=10^{-25}\), the tail condition has ample
margin at the literal kick, and \(1/(T^L)_{21}+6\eta<8\cdot10^{-25}\).
Consequently
\[
 \limsup_N \frac{d}{\operatorname{rank}B}
 \le (.75+5\cdot10^{-26})\,\limsup_N C_{\rm fr}
       +8\cdot10^{-25}.
\]
This is a fixed-map restriction on arbitrary candidate test subspaces,
not a result on the dimension of a spectral eigenspace or on the scalar
plateau. It is the relevant comparison when asking for a frame bound
near one, rather than a bounded constant such as two or a cap-length
multiple.

The bound is nearly attained by the exact cone construction.
Take \(K_*=\lambda(1-\varepsilon)\), \(\varepsilon=10^{-17}\).
Its angular fraction
\(1-\sqrt2 K_* /(K_*^2-1)\) is at least \(.75-\varepsilon\)
(by the derivative of this fraction on \(5<K\le\lambda\)).
The bare block never returns at a positive integer lag. At the direct
first-lag block,
\[
  9(K_*+1)a\ge (\lambda-K_*^2/\lambda)|u|
          =\lambda(2\varepsilon-\varepsilon^2)|u|
          \ge\varepsilon M ,
\]
using \(|u|\ge\sqrt2 M/(K_*+1)\).
Thus \(M\le63a/\varepsilon\) and there are at most
\((127a/\varepsilon)^2\) starting labels at this order.
The unweighted order-a mass is bounded by
\((7\cdot10^4|\tau|/\varepsilon)^a\), again by the factorial bound.
Summing gives first-lag norm at most
\(2.26\cdot10^9|\tau|/\varepsilon^3<2.26\cdot10^{-20}\).
For the other lags use \(b=1/16\) and the one-step end factorization
above: \(\lambda-K_*/\lambda>4\) and the input margin suffice;
for the output end split \(|s|\ge5|u|\) (giving
\(h(v)^{-1}\le e^{-M/20}\)) and its complement. In the latter,
\(9(K_*+1)a\ge(\lambda-5K_*/\lambda)|u|\) forces \(M\le350a\),
and the extra input weight \(e^{2bM}\) is absorbed into the same
tiny geometric word bound. These end perturbations are smaller
than \(10^{-46}\) and the middle contraction is unchanged.
The resulting squared frame norm is
\(1+4.6\cdot10^{-20}+o(1)\). Thus, at this near-isometry tolerance,
the uniform rank upper bound and the explicit physical lower frame
agree up to less than \(1.1\cdot10^{-17}\) in density.
Larger angular densities are possible at the larger frame
constants of the residue-class split.
