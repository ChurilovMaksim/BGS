# Draft: sharp failure of harmonic-prefix inference even with bounded microscopic crowding

**Scope.** This is a deliberately nonnative comparison, not a result about the actual pre-Heisenberg harmonic energy. The native proof goal remains open. The comparison combines the complete available actual TRACE-651 logarithmic prefix, exact determinant, the native eigenbasis, bounded microscopic occupancies, and a vanishing canonical band, yet has pre-Heisenberg energy of the largest order allowed by these data. It is related to the guarded cell correction in TRACE-1594 and to the separate bounded-occupancy half-cell example in the new overcrowding note. No novelty is claimed for the exact-prefix inverse alone.

Let \(N=41^n\), with literal \(U_N\) and its normalized power sums \(z_j=\mathrm{Tr}U_N^j/N\). Use the actual TRACE-651 \(q_N\asymp\log N\) and \(b>0\) for which \(|z_j|\le C N^{-b}\) uniformly \(1\le j\le q_N\). Put \(q=q_N\). For any large level choose the smallest power \(d=41^a\) at least \(4q\), so \(4q\le d<164q\), \(d\mid N\), and set \(k=N/d\).

There is a simple unitary \(V_N\), diagonal in a chosen actual eigenbasis (with ordered phase matching), with
\[
 \det V_N=\det U_N,\quad
 \mathrm{Tr}V_N^j=\mathrm{Tr}U_N^j\ (|j|\le q),\quad
 \|V_N-U_N\|=O(1/\log N).
\]
Its Planck bins of width one on the circle unfolded to length \(N\) have occupancy at most three for all large \(N\), but
\[
 \sum_{1\le m<N/4}\frac{|\mathrm{Tr}V_N^m|^2}{m}
              \asymp\frac{N^2}{\log N},\qquad
 N^{-2}\sum_m w(m/N)|\mathrm{Tr}V_N^m|^2=O((\log N)^2/N)=o(1).
\]
The usual positive Abel logarithmic energy at \(r=e^{-1/N}\) is at least this order as well. This does not claim closeness to the exact native dynamics, actual higher-tensor hypotheses, analytic cover family of TRACE-1829, unchanged fixed Hamiltonian, or exact native microscopic law.

## Exact correction by small rigid cell shifts

Start with phases \(t_{h,s}=\alpha+2\pi h/d+\pi s/N\), \(0\le h<d,\ 0\le s<k\). The global angle \(\alpha\), with \(|\alpha|\le\pi/N\), can match the literal determinant, since rotating all phases changes that determinant by \(e^{iN\alpha}\). In every cell the successive unfolded spacings are \(1/2\), and adjacent cell gaps are \(k/2+1/2\). Before center correction all traces vanish for \(1\le j<d\) by finite orthogonality.

Define \(B_j=k^{-1}\sum_{s<k} e^{i\pi js/N}\) for \(1\le j\le q\). All angles in this sum have range less than \(\pi q/d\le\pi/4\), so \(|B_j|\ge\cos(\pi/4)>1/2\). We seek real cell displacements \(\delta_h\) such that
\[
 d^{-1}\sum_{h<d}e^{ij(2\pi h/d+\delta_h)}
       =\zeta_j:=e^{-ij\alpha}z_j/B_j,\qquad
 \sum_{h<d}\delta_h=0 .
\]
Here \(|\zeta_j|\le2C N^{-b}\). For \(u\in\mathbb C^q\) put \(a_h(u)=2\operatorname{Re}\sum_{\ell=1}^q u_\ell e^{-2\pi i h\ell/d}\). Then \(a_h\) is real, \(\sum a_h=0\) and \(\sup_h|a_h|\le2\|u\|_1\). Since \(2q<d\), normalized center-moment map
\[
 G_j(u)=d^{-1}(ij)^{-1}\sum_{h<d}e^{2\pi ijh/d}(e^{ij a_h(u)}-1)
       =u_j+E_j(u)
\]
has exactly the identity linear part, with no negative-frequency alias. Taylor's integral bound and the derivative of \(e^{ijt}-1-ijt\) give on a radius-\(R\) ball
\[
 |E_j(u)|\le2jR^2,\qquad
 |E_j(u)-E_j(u')|\le4jR\|u-u'\|_1 .
\]
The target \(A=(\zeta_j/(ij))_{j=1}^q\) has \(\|A\|_1=O(N^{-b}\log(2q))\), hence \(q^2\|A\|_1=o(1)\). Unless it is zero (in which case take zero shifts), \(u\mapsto A-E(u)\) is a contraction of the closed \(\ell^1\) ball of radius \(2\|A\|_1\) for large \(N\). Set \(\delta_h=a_h(u)\) at the fixed point. This exactly corrects all desired complex traces, negative ones by conjugation and zero by dimension. The determinant stays exact because each cell has \(k\) phases and the shifts sum to zero. Moreover \(d\max_h|\delta_h|=O(q N^{-b}\log(2q))=o(1)\), so adjacent cell gaps still exceed \(k/4\) unfolded units, including the wrap around zero. Distinct phases remain distinct; each half-open unit bin meets at most one cell, and at most three of its regularly spaced points. This verifies the actual occupancy property without a hidden loss due to the correction.

For each of \(V_N,U_N\) the standard finite Erdős--Turán discrepancy bound (the existing registry identity for 1948 Part I, Theorem III) and the exactly common short prefix give arc discrepancy \(O(1/q+N^{-b}\log(2q))=O(1/q)\), including endpoints. Matching sorted phases to the uniform quantiles therefore pairs the two lists within \(O(1/q)\) uniformly; assign the comparator phases to the corresponding actual eigenbasis. This proves the claimed operator distance, with no assertion about equality of long powers.

## Large harmonic energy despite bounded occupancy and a vanishing canonical band

After the shifts, at every integer \(m\),
\[
 \mathrm{Tr}V_N^m=e^{im\alpha}
        \left(\sum_{h<d}e^{im(2\pi h/d+\delta_h)}\right)
        \left(\sum_{s<k}e^{i\pi m s/N}\right).
\]
At \(m=d\), the first factor in parentheses has modulus \(d(1-o(1))\), since all \(d\delta_h\) tend uniformly to zero. The second has modulus \(\csc(\pi/(2k))=(2/\pi+o(1))k\) by the exact geometric sum. Consequently \(|\mathrm{Tr}V_N^d|=(2/\pi+o(1))N\), and the single term at \(d<N/4\) proves the lower harmonic bound.

For completeness the matching upper uses bounded occupancy and the common TRACE-651 prefix, not any spectral assumption. Define the peak-height \(N\) Fejér kernel \(F_N(t)=N^{-1}|\sum_{j=0}^{N-1}e(jt)|^2\) in turns. If two Planck bins have cyclic distance \(u\le1\), bound the kernel by \(N\); for \(u\ge2\) it is at most \(N/[4(u-1)^2]\). Summing over bin offsets and using \(\sum_i n_i n_{i+u}\le\sum_i n_i^2\) gives \(\sum_{a,b}F_N((t_a-t_b)/(2\pi))\le C N\sum_i n_i^2=O(N^2)\). By Fourier orthogonality this is \(\sum_{|m|<N}(1-|m|/N)|\mathrm{Tr}V_N^m|^2\); the tested positive prefix therefore has total unweighted mass \(O(N^2)\). Up to \(q\), the actual trace bound gives harmonic energy \(O(N^{2-2b}\log(2q))=o(N^2/q)\); after \(q\) the weight is at most \(1/q\). This proves the upper. It also shows that \(O(N^2/\log N)\) is the general best order even given bounded microscopic occupancies and the exact native short-prefix envelope, not merely a lower obstruction.

For \(5N/4\le m\le7N/4\), the second geometric factor has modulus at most \(1/|\sin(\pi m/(2N))|\le1/\sin(\pi/8)\). The first is at most \(d\), so the canonical weighted energy is \(O(d^2/N)=o(1)\). Thus even a vanishing canonical band supplies no missing constraint on the harmonic prefix in this tame comparator. The data used are strictly stronger than bounded Palm integrability: the latter alone does not force the harmonic prefix.

**Native boundary.** TRACE-113 gives only exponential absolute short traces and TRACE-651 only the logarithmic normalized saving and all-start block Gram estimate. The unregularized discriminant and the static interior transfer of TRACE-1548/1563 are exact reductions with no remaining energy bound. This comparator isolates why short-trace matching, bounded local counts and global native eigenbasis information are insufficient to establish \(E_{\rm pre}=O(N)\) or \(o(N\log N)\). A real native proof must exploit additional long-clock cancellation or actual complete analytic geometry.
