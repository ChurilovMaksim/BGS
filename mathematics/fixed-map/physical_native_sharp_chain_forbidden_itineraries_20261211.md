# The signed native sum discards positive-density classically impossible sharp-chain itineraries

**BGS-TRACE-551 (scoped).**

## Scope and main result

Use the unchanged physical odd-dimensional matrix
\(U=e^{iN10^{-80}A_N}M_N\). Let \(V=e^{iN10^{-80}A_N^{\rm cut}}M_N\)
be its [exact zero-marked-hop matrix](frozen_seven_cut_reduction.md):
erase only the seven Jacobi bonds nearest to the sevenths in the *bond*
coordinate. The metaplectic factor is retained and is not block diagonal.
Write \(W=U\) or \(V\) throughout. The seven sharp projectors \(P_k\)
on the resulting position intervals have centers \(k/7\) modulo one,
\(k\in\mathbb Z/7\), with endpoint changes of at most \(2/N\). Indeed
s_j is nearest to jN/7 and the physical row is s_j minus the modular
half h=(N+1)/2. Cells fill the circle; no smooth replacement of these
position readings is made in the statement.

Resolve each unitary product at its consecutive coordinates. A label
word \(k_0,\ldots,k_m\) has actual coherent kernel
\(P_{k_m}W P_{k_{m-1}}\cdots W P_{k_0}\). Summing all words gives
\(W^m\). Reading a cyclic trace with all sliding starts is allowed by
the boundary convention below. For seven consecutive labels, put
\(s_j=k_{j-1}-6k_j+k_{j+1}\pmod7\), \(1\le j\le5\). Call the word bad if
\[
 s_1=s_2=s_4=s_5=0,\qquad s_3=3\ \text{or}\ -3\pmod7.                 \tag{1}
\]
There are 98 distinct words, all with the same initial and final label;
examples are 0000340 and 0000430. Count *all sliding occurrences*,
including overlaps; write \(K_{m,r}^W\) for the kernel summed over all
position words with exactly r occurrences. Endpoint readings can be
omitted if the associated count is not defined there.

**Theorem.** For every \(\alpha>0,D>0\), uniformly at all
\(aN\le m\le bN\) with fixed \(0<a<b\), for all sufficiently large odd N,
\[
              \sum_{r\ge\alpha m}\|K_{m,r}^W\|_1\le e^{-Dm}.          \tag{2}
\]
The norm is unnormalized and is taken *after* coherent addition inside
each exact count sector. This is a fixed physical coupling statement:
there is no Bloch, random-phase, clock or coupling average. It covers
the actual original paths as well as precisely the Jacobi zero-hop
sector. A single prescribed bad window with unrestricted remaining
times already has nuclear norm O(1) and unnormalized trace O(1) at
each Heisenberg clock. On every growing consecutive clock subwindow
its unnormalized trace has rms o(1) (§4). Two disjoint prescribed bad
words with at least one free propagation step between their nearest
endpoints, and only a fixed number of intervening prescribed sharp
readings, have nuclear norm o(1) if the separating length is fixed;
opaque outer contractions may be arbitrary.

In particular it suffices to retain words with o(m) bad starts, along
a sufficiently slowly chosen threshold. Their number is bounded by
\[
      \exp\{[\tfrac17\log(7^7-98)+o(1)]m\},
            \qquad \tfrac17\log(7^7-98)<\log7.                      \tag{3}
\]
Thus an exponentially predominant class of unconstrained symbolic
itineraries does not contribute on the signed Heisenberg scale. This
does NOT control the interference among the surviving words, which
remain exponential in number, or establish Sine2, CUE or a ramp.

## 1. The actual classical map forbids (1) with a quantitative margin

Use the [ordinary midpoint symbol and conventional Egorov map](fixed_model_symmetry_theorem.md),
\(F=\Phi_g^{-\tau/(2\pi)}\circ S^{-1}\), trace\((S)=6\),
\(S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\).
From the explicit trigonometric formula (1) there,
\(\|X_g\|_\infty<100\) (use \(0\le r\le4\) and
\(|r'|\le32\pi\)). Lifts of successive states satisfy
\(y_{j+1}=S^{-1}y_j+e_j\) modulo \(\mathbb Z^2\), \(\|e_j\|_\infty<100\tau\).
Since \(S+S^{-1}=6I\),
\(q_{j-1}-6q_j+q_{j+1}=e_{j,1}-(S e_{j-1})_1\pmod1\),
with absolute residual \(<800\tau\). Suppose all seven positions are in
the inflated cells \(|7q_j-k_j|_{7\mathbb Z}\le51/100\). Choose
\(t_j=7q_j-k_j\pmod7\) in this interval and put
\(h_j=t_{j-1}-6t_j+t_{j+1}\). Then
\(h_j=d_j+\eta_j\), \(d_j\in- s_j+7\mathbb Z\),
\(|\eta_j|\le w=5600\tau\). At the four zero residues
\(|h_j|\le8(51/100)<7-w\), hence \(d_j=0\); at the center
\(|d_3|\ge3\). Direct elimination gives
\[
       35h_3=t_0+t_6-198t_3-h_1-6h_2-6h_4-h_5 .
\]
It would follow that \(105\le 200(51/100)+49w<105\), a contradiction.
This uses the native physical classical map, not the unperturbed cat
in its place. The number 98 follows from the arbitrary first two
labels and choice of center sign: the other five are forced.

## 2. A sharp-window commutator is a finite boundary wave modulo a trace-norm tail

Write \(\mathrm{Op}_N(a)\) for ordinary midpoint Weyl quantization.
The native inputs are the [fixed-time Egorov and Fourier product estimates,
(10)](frozen_seven_cut_reduction.md) and [physical short-power
flatness](fixed_power_plane_comb_flatness.md). For fixed times Egorov
has op error \(O_a(N^{-2})\); the ordinary Weyl product has its
pointwise leading symbol, first-order Poisson bracket divided by N,
and remainder \(O_{a,b}(N^{-2})\) in op norm. The latter follows directly
by expanding the exact character multiplication phase through first order
and summing smooth Fourier coefficients with their polynomial weights.
Negative times follow by applying positive-time Egorov to the inverse
classical pullback. Every fixed power of V differs from the corresponding
U power by \(O(\tau/N)\) in **nuclear** norm by the seven-cut Duhamel
bound. Thus fixed Egorov and product uses for V below have an additional
o(1) nuclear error; no smooth symbol for the sharp cut is postulated.

For any sharp cyclic grid interval P and smooth a,
\[
 \|[P,\mathrm{Op}_N(a)]\|_1\le2\sum_{k,\ell}|\ell|\,|\widehat a(k,\ell)|.
                                                                        \tag{4}
\]
Each Weyl shift by \(\ell\) crosses only two boundaries, on at most
\(2|\ell|\) rows, and its individual nonzero singular values equal one.
For any \(\epsilon>0\) truncate the Fourier sum at a fixed radius K to
incur nuclear error at most \(\epsilon\), uniform in N. The retained
commutator is supported in both its rows and columns on a bounded number
of native sites within K of the endpoints of P. A union of a fixed
number of intervals only changes the boundary constant.

For one fixed forbidden word \(i_0,\ldots,i_d\) (here d=6), choose
smooth position bumps \(0\le\chi_j\le1\) equal to one on the sharp
cells for N large, whose *closed* supports are contained in the padded
cells of §1. Define \(Q_j=W^{-j}P_{i_j}W^j\),
\(T_j=W^{-j}\chi_j W^j\). Then \(Q_jT_j=Q_j\), while
\(T_d\cdots T_0=o_1(1)\). Indeed the principal symbols have empty
common support. Both their pointwise product and every first-order Weyl
term vanish, since derivatives are supported in the same closed supports;
the op remainder \(O(N^{-2})\) is \(O(N^{-1})\) in nuclear norm, with
the preceding extra cut error. Write
\(Q_d\cdots Q_0=Q_d T_d\cdots Q_0 T_0\) and slide all smooth T's to the
right, retaining the relative order of T's and of Q's. The error is a
finite sum with one commutator \([T_j,Q_t]\) singled out in each term.
In frame t this is \([\mathrm{Op}_N(a),P_{i_t}]\) modulo o(1)
nuclearly, for a fixed smooth a. After left multiplication by \(W^d\),
(4) gives an O(1) bound in nuclear norm for the full single forbidden
word, without a smoothness assumption on its sharp windows.

## 3. Localizing BOTH ends of the diffracted wave

Here a dictionary with at most C native coordinate sites may move with N;
C is fixed once the approximation accuracy is fixed. With
\(B=P_{i_d}W\cdots W P_{i_0}\), for every \(\epsilon>0\) there are
a finite \(J_\epsilon,C_\epsilon\), independent of N, and vectors with
at most \(C_\epsilon\) native sites each and bounded norms, such that
\[
 B=\sum_{a\le J_\epsilon} W^{d-t_a}|u_a\rangle\langle v_a| W^{t_a}
                      + E_{N,\epsilon},\qquad
 0\le t_a\le d,\quad \limsup_{N\to\infty}\|E_{N,\epsilon}\|_1\le\epsilon .
                                                                        \tag{5}
\]
Here t_a is the time of the commutator in §2. We detail why external
sharp measurements do not defeat this statement.

First apply (4) and truncate as just proved. Decompose each retained
operator at t into boundedly many rank-one matrix units with bounded
coefficients. Outside that localized commutator the sharp Q factors
remain in their original chronological order; smooth T factors may
be reordered only modulo the explicit commutators already displayed.
In physical coordinates starting from t every remaining T at any
position of the product is a smooth Weyl operator transported by a fixed
time, hence another smooth Weyl operator modulo o(1) in op norm. To
either side of the rank-one insertion, the vector undergoes finitely
many monotone forward (or backward for the adjoint end) W propagations,
with smooth insertions and sharp P readings. At any stage s times from
t it admits a uniform-in-N approximation, with any prescribed positive
accuracy, by \(W^{\pm s}v\) with v supported on a bounded dictionary:
* initially the vector is a basis element;
* a smooth operator can be pulled back by fixed-time Egorov and then
  Fourier-truncated in op norm, enlarging the dictionary by only finitely
  many shifts;
* a sharp position reading at s=0 preserves a native dictionary. At
  s>0 approximate its interval by a fixed smooth bump differing only in
  a strip of width \(\delta\) near its endpoints (a bounded number of
  endpoint grid corrections is harmless). On \(W^{\pm s}v\) the norm
  lost in this replacement is \(O_s(\|v\|\sqrt{|\mathrm{supp}v|\delta})+
  o_N(1)\) by the entry flatness \(\max|(U^{\pm s})_{xy}|\le C_0^s/\sqrt N\)
  and the fixed-power U–V op comparison. Choose \(\delta\) AFTER the
  previous finite dictionary has been chosen, then handle the smooth bump.
Uniform operator bounds propagate all vector errors through finitely many
remaining steps; choosing their accuracies in advance with these bounds
makes the nuclear error in the boundedly many rank-one terms as small as
desired. Restoring the monotone powers on the left and right gives (5).
No estimate uniform in \(\epsilon\) is needed.

## 4. Two motifs, including intervening sharp symbols

Let two disjoint bad windows be separated by a positive propagation
length g between the nearest endpoints. Fix g and any extra readings
within that gap, each an arbitrary one of the seven projections or the
identity. The product of the two bad words and intervening readings is
o(1) in nuclear norm. Indeed use (5) at both ends. Error terms are small
in nuclear norm since the true words and intervening operators are
contractions, and each approximant differs from its word by at most
\(\epsilon+o(1)\) in op norm. Every surviving inner matrix element
propagates a finite-dictionary vector a positive total time
\(d-t_1+g+t_2\) to another finite dictionary. The same monotone
approximation argument as in §3 absorbs the intermediate sharp readings
into finite support before that propagation. Native fixed-power entry
flatness then gives o(1). Since the number of approximate terms is fixed
while N tends to infinity, and the vector approximation accuracy for
the intermediate readings can be made arbitrarily small *after* fixing
those terms, letting both tolerances decrease proves the assertion.
Additional prescribed sharp/unitary factors outside retain the bound.
There is no uniform-growing-g assertion with arbitrary extra readings.

With no intermediate readings the same conclusion is uniform for
\(1\le g\le c\log N\) for c sufficiently small: the intervening
matrix entry is a single power, bounded by \(C_0^{g+2d}/\sqrt N\)
for U, with the additional op error \(O((g+2d)\tau/N)\) for V.
For the single-window trace with remaining time unrestricted, cyclicity
turns the finite sum in (5) into \(\sum_a\langle v_a,W^m u_a\rangle\).
For a finite native dictionary and consecutive \(R=\lfloor c\log N\rfloor\)
time shifts, the Gram matrix of its transported vectors has norm at
most 2 for N sufficiently large, by the same entry bound and row sums
(the bounded norms of test vectors are factored out). Bessel on each
R-block, including any translated starting time, now bounds the rms
of each matrix element over H consecutive clocks by
\(C_\epsilon (H^{-1/2}+R^{-1/2})\).
The trace of the remainder has size at most \(\epsilon+o(1)\).
First send N and H to infinity, then the tolerance to zero. This proves
the single prescribed-window rms statement without testing any individual
Heisenberg kernel for flatness.

## 5. All sliding occurrences: fixed-length blocks first, dimension second

Give each completed bad start a scalar z, and let T_m(z) be the kernel
weighted by \(z^{\#\mathrm{bad}}\); this is exactly
\(\sum_r z^r K_{m,r}^W\). We prove for any fixed R>1 that, for
\(m\asymp N\),
\[
       \limsup_{N\to\infty} {1\over m}\log
          \sup_{|z|=R}\|T_m(z)\|\le0 .                              \tag{6}
\]
Take a block of h consecutive position vertices (h>24 fixed);
propagators between adjacent blocks stay intact. Its first and last six
labels may be fixed. Internally expand each occurrence weight as
\(1+(z-1){\bf1}_{\rm bad}\). The empty subset of flagged starts,
after summing all unspecified labels, has norm at most one. For each
fixed flagged subset, enumerate only labels within its seven-site
windows and the boundary conditions, leaving other times unrestricted.
All terms with two selected starts at distance at least seven have
norm o(1) by §4: fix the finitely many required labels in all the other
selected windows before taking N to infinity. Even for a fixed large h
the finite sum may be enormous; no uniformity in h is claimed or needed.
Every remaining nonempty selected subset fits in a cluster of at most
seven starts, with at most thirteen involved labels. There are at most
\(2^7h\) such subsets, at most \(7^{13}\) local assignments each,
uniformly bounded factors \((1+R)^7\), and arbitrary fixed edge labels
only impose extra contractions. The entire internal kernel, for each
fixed boundary labeling, therefore has op norm
\(\le 1+C_R h+o_{N,h,R}(1)\), uniform on the z-circle.

Partition the full path into blocks of h positions plus at most one
short remainder. Freeze and sum the first/last six labels per block
(at most \(7^{12}\) choices per block). All cross-seam seven-letter
occurrences are then determined exactly; their weights cost at most
\(\max(1,R)^6\) per seam. The remainder block costs a constant depending
only on h,R. The same construction handles wraparound for cyclic traces:
fix both end labels and the at most six crossing occurrence weights,
then identify the two trace endpoints; equivalently use m cyclic
vertices and put one remaining W edge in the trace. It changes no
exponential bound. Thus the limsup in (6) is bounded by
\(h^{-1}\log[7^{12}\max(1,R)^6(2+C_Rh)]\). Now send h to infinity.
This order of limits is crucial; we used no long-time sharp Egorov theorem.

Cauchy on \(|z|=R\), with \(\|X\|_1\le N\|X\|\), gives a geometric
tail \(N\exp(o(m))R^{-\alpha m}/(1-1/R)\). Choose R after \(D,\alpha\)
to obtain (2). The same proof works with a fixed finite set of forbidden
patterns given separate indeterminates, grouping only by their count
vector. Arbitrary reweighting *within* a count sector is not asserted.
A diagonal choice of positive thresholds tending to zero slowly retains
an exponentially small error. On \(\lfloor m/7\rfloor\) disjoint words,
at most o(m) can be bad; binomial counting with 98 bad and \(7^7-98\)
good choices gives (3). Equivalently any fixed small positive rate below
\((98/7^7)/7\) already gives a strict entropy deficit in this count.

**Generality and boundary.** The proof through (6) applies to any fixed
finite family of sharp arc readings with finitely many boundary points,
any fixed finite list of words for which the closed inflated symbolic
cylinders have no classical orbit, and an underlying finite unitary family
with fixed-time Egorov through first order and fixed positive-clock native
entry flatness o(1). The optional growing-gap and rms conclusions use
the stated stronger native short-power control. Exact vanishing at
finite N is not claimed (see the cyclotomic witnesses). The result is a
true *signed* elimination; it supplies no absolute variation bound for
individual fine paths, and no spectral law for the survivor amplitudes.
