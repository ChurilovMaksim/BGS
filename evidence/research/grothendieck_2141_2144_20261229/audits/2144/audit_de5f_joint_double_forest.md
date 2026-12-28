# Independent scoped audit: all-charge Parseval and two true incidence forests

**PASS**, exact source SHA256
de5fcb93c27ff6f22f57ea1e190f99a4f3c7feb0c6aab968c75d1d5ab2a64d91.
I inspected the complete source, its single chronological-word Hilbert norm
input b09bde59 and bounded-gap input fb1e1efd, and the actual arithmetic
radical/diagonal canonical relation TRACE1958.

1. For a finite quotient \(Q\), with unnormalized character transform,
   \(\sum_{a,w}|B(a,w)|^2=|Q|^{-1}\sum_\chi\sum_w|\widehat B(\chi,w)|^2\).
   Each full sum over words on the right is bounded by the previously
   established genuine all-deck-character norm squared. No supremum is
   pulled separately through the word sum. Identity quotient reduces exactly
   to squared moduli of roots times their own word-collision probabilities.
   The latter factor is mandatory; the plain root modulus-square sum is
   order one. Conjugate shores only replace a character by its inverse.
2. On fixing the visible tuple satisfying its actual root tests, the
   hidden sums genuinely regroup by whole charge/word cells. The conditional
   label graph can depend on that visible tuple: on each connected component
   remove leaves at cost \(\sqrt D\,\|v\|_2\) until one edge remains and use
   the two-sided degree Schur bound \(D\) there. Thus no isolated vertex
   is left unpriced and the factor is \(D^{k/2}\). The second use of this
   forest bound is on the independent *root* graph with positive \(u_i\),
   after the first incidence contraction, not on the original raw amplitudes.
   Arbitrary root dependence at a hidden vertex would invalidate the first
   step; the written hypothesis prohibits it. Whole-cell mixtures charge only
   \(\sqrt{J_i}\) at hidden coordinates, not the full number of cells.
3. At unequal clocks the geometric-root neighbor count is at most the
   parent's least period \(\le BN\); bare equality \(Nx=Ny\) gives at most
   \(N^2\) neighbors by a single translated torsion fiber, regardless of
   whether all are on the second clock grid. These are row *and* column bounds.
   On common clocks and already distinct geometry, zero displacement is
   impossible; all arithmetic classes different means the desired exclusion
   of nonzero radical. The two equivalence relations need not be independent.
   For a fixed admissible label functional, each equality-only score sums the
   same functional over coarser exact pairs of partitions. Product-poset
   inversion gives the two factorials: cycle partitions of permutations on
   the original blocks account for their absolute Möbius weights. Summing
   selected pairs of patterns costs at most Bell(k)^2; this remains negligible
   in the exponential rate only with the stated \(\log k=o(N)\). Masks
   cannot be changed between the different terms of that inversion.
4. Testing a homomorphism of the *product* charge group against any character
   only attaches genuine individual characters to the already proven graph
   estimates; normalized Parseval gives the claimed squared, not full
   variation, bound for all its displacement classes. The canonical signed
   residual is real at trivial twists by swapped conjugate symmetry.
   The uniform upper bound on \(-R_m/m\) is \(1+o(1)\) since \(|p_m|^2\ge0\),
   with geometric \(m+o(m)\) and absolute nonzero radical. Duration weights
   \(mw(m/N)/\sum m w\) form a probability, the denominator normalized by
   \(N^2\) tends to 4, and the asserted target would give mean \(1/3\).
   On its strict complement \(-R_m/m<v\), so mean \(\le v+(1-v+o(1))P\),
   without any lower bound on that variable. At \(v=1/6\) the resulting
   lower duration load is \(1/5\), not a calendar counting fraction. The
   conditional target and residual sign are not claimed as proved.

Independent finite supplement: verify_joint_charge_network_independent.py and
joint_charge_network_independent.json test exact Walsh quotient and true-root
laws, conditional two-forest estimates with visible-root-dependent edges,
double partition inversion with correlated geometric/arithmetic partitions,
and sharpness controls for the stated duration weighting. These do not replace
the physical chronological transfer theorem or evaluate the residual.
