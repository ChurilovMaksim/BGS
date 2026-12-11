# Signed sharp-versus-soft itinerary verification

**Exact replay.** The standard-library program checks all 823543
seven-letter assignments and recovers precisely 98 padded forbidden
words. It checks all seven components of the integer Dirichlet elimination,
all 65536 indicator selections on sixteen overlapping starts, phase-aware
cyclic seams on 27 distinct block lengths, and native seven-cut indexing.
At N=17 and 19 it builds the actual cyclotomic polynomial of the closed
bare word 0000340 at six steps. Not all coefficients are equal, and no
nonzero polynomial of degree <p except a multiple of 1+...+X^(p−1)
can vanish at zeta_p. The norm, a nonzero integer, gives the printed
outward lower bound using H^(p−2) for the other conjugates; the bare
prefactor is p^(−3). Since the cut/native Jacobi matrices have op norm
less than 2 by absolute row sums, six unitary replacements cost at
most 12 p² 10^−80 on the unnormalized trace. Both true signed words
are therefore nonzero at these finite dimensions. This guards against
mistaking the asymptotic suppression for exact word vanishing.

**Independent matrix diagnostic.** The numeric.json receipt reports double-
precision singular values/nuclear norms and traces from cropped bare
metaplectic Fourier matrices, across N=71,...,4001. The accompanying
native/cut perturbation bounds are analytical; they are smaller than
floating-point resolution in these finite cases, not a way to resolve
the literal kick. At N=4001 the single-word nuclear norm is about
0.08384 and two bad words bridged by one genuinely free step about
0.00001524. These finite outputs do not prove the N-limit.

**Lean, fixed 4.33.1.** Integer elimination, padded margin, 98 unique
generated words, all residue guards, and common initial/final cell
are checked. Exact axiom reports are in lean.txt: elimination uses
standard propext and Quot.sound; allGuards uses propext; the three
other lemmas report no axioms. No sorry or extra axioms are declared.
The operator estimates, symbolic calculus, Cauchy limit and all-order
soft corollary are mathematical proofs, not fully formalized here.

No auxiliary Bloch/coupling/time average enters either large-deviation
deletion theorem. The single-word rms corollary, explicitly labeled,
uses clock averaging. No full CUE/Sine2 result follows. At a fixed
Heisenberg clock discarding a complex subtotal of size epsilon changes
the complete unnormalized squared trace by at most 2N epsilon+epsilon²;
the sharper bound for an individual cross term does not follow from the
single-prescribed-word O(1) estimate.
