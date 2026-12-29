# Independent scoped review of TRACE2003 and TRACE2004

Reviewed the full maintained proofs, their direct dependencies and exact boundaries on
the current integration tree. SHA256 source inventory provides the actual input bytes;
nothing below substitutes a finite control for an analytic proof.

## TRACE2003
PASS within stated hypotheses. Fix the actual weights and degrees before sending N to
infinity; signed orientation of each term in the growing echo follows from i
difference quotients and one oriented time integration. Analytic strip losses and the
fixed-weight constants are absorbed because J log J=o(log K) for gamma>1/2.
The effective harmonic after the finite character filter is b(k·e), not k·e. Thus
normalized derivatives at exact retained frequencies leave the single factor b;
nonunit weights require no modular inversion (the congruence may have no solutions).
Aliases have Fourier magnitude exponentially small on a fixed positive strip.
The target stripe is nonzero only where needed: selecting q*=7|a0| isolates its
positive variance using pairwise Haar of distinct equality classes. No independence
of the entire classical tuple is needed. Repeating for every weight on a common
finite residue subsequence forces charge balance separately. The remaining paired
short-chord argument must use the prior weighted classical gap, same-weight chord
reduction and squeezed-chart estimates, not mere weak Haar convergence. The
K^{-5} per-letter error is compatible with K^{2+o(1)} letters and the original
logarithmic word budgets. The marked bridge uses surjectivity only of the base
constraints, exact invariant trace factorials, and an unrestricted **bare** scalar
spectator for Fourier conditioning. The cocycle scales by a² via bilinearity and
odd modular half, even for nonunits. Fixed mixed trace moments yield joint
Gaussianity conditional on the base marks/phase; their uniform estimates dominate
the stated sparse-anchor and phase-subset cost. No claim on a deterministic high
word, variable weight/clock, or full unmarked statistic.

## TRACE2004
PASS within stated varying-coupling scope. On each cut, deleting one nearest
source tooth per depth gives rank at most 16(n+1), since each of the removed
Hermitian source/adjoint terms costs at most twice a rank-eight projector. The
remaining grid has next distance at least p^r/2 (ties allowed), hence its
cotangent sum is at most C N p^{-r} log(2N) uniformly in cut; the singleton
leaves no far source. Depth orthogonality remains after diagonal bare pencil
weights because the depth and tooth projections commute. Cubic block mass
p^{-r}p^{-2(n-2r)_+/3} times p^{-r} sums O(N^{-2/3}); the tail for 2r>n
is bounded by the same convergent geometric majorant. Weighted HS square
O(N^{4/3} L_epsilon²) multiplied by (u/N)² has exponent -2/3. Congruence
preserves inertia and rank; threshold-one Hermitian truncation plus rank
interlacing works even at equality/zero pivot. The previously summed remainder
bounds any individual cut and the normalized cut mean separately. For nonnegative
defects, maximum-to-mean interpolation gives k-th moment bound; 2k times
the proposed exponent is 1+2(k-1)/3 and 6a-3<=-1/2, so the error terms vanish
with fixed epsilon first. The previously established pole-inclusive arrival count
and occupancy Hölder/Young argument, not weak convergence alone, transfers
factorial tests; canonical pair readout uses the continuous representative of the
summable Fourier weight as now clarified in TRACE1977/1984. Each fixed order is
separate. At fixed tau, u grows as N², outside the window; not a fixed-pin theorem.

## Replay coverage
Independent exact finite arithmetic: effective stripe normalized coefficients,
character-sum multiplicity over nonunits, quadratic cocycle and linear gauge,
sparse nearest-grid deletion, mass exponent and max-mean interpolation. Registered
verifiers replayed and optimized-mode rejection checked. These tests are
constituent controls, not formalization of the asymptotic conclusions. The
existing Lean files are recorded without claiming fresh full analytic proofs.
No fatal downstream defect identified.
