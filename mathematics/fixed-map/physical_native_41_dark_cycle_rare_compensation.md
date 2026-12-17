# Exact dark-cycle compensation on the fixed-strength 41-adic map

**Registry anchor:** `BGS-TRACE-821`.

Let \(p=41\), \(N=p^n\), \(T=5p^{n-1}\), \(s=N10^{-80}\), and \(U=e^{isA}M\) be the original zero-character matrix, with \(\operatorname{tr}_N=N^{-1}\operatorname{Tr}\). Bare powers satisfy \(M^T=\gamma_N I\) for a scalar of modulus one. For a fixed integer \(h\ge1\) set \(d=p^h\) and \(H=N/d^2\), requiring \(n\ge2h\). A cell is the simultaneous character space of the exact rank-two torsion Weyl group \((N/d)(\mathbb Z/d)^2\); a bare cycle is one orbit of the induced \(M\) action on these \(d^2\) cells.

Use mutually orthogonal projections \(D_j\) onto individual selected bare cycles satisfying \(D_jAD_j=0\). The signed exit sum is
\[
 Z_{\rm exit}(m)=\gamma_N^{-k}\sum_j\operatorname{tr}_N
 \left[(D_jUD_j)^m-(D_jMD_j)^m\right],\qquad m=kT.
\]
It consists of original words for which all discrete step boundaries stay in one and the same specified cycle, but at least one internal generator position inside a kick leaves that cycle. Each original exponential is expanded at fixed \(N\) in its absolutely convergent matrix series and cell resolutions are inserted between individual generators. If there is no internal exit, the compressed generator is zero and only the bare contribution remains. Different choices of \(j\) are disjoint at the step boundaries. A word allowed to change cycles between steps is **not** included.

## 1. Two exact dark-cycle censuses

In split coordinates take \(\lambda=3+2\sqrt2\) with \(\sqrt2\equiv17\pmod p\). Since \(\lambda^5-1\) has valuation one, \(\langle\lambda\rangle\bmod d\) is the inverse image of the order-five subgroup modulo \(p\). The exact Zak cells are labelled \((x,\ell)\bmod d\), have rank \(H\), and transform under \(M\) as \((\lambda x,\lambda^{-1}\ell)\). As \(M^{T/d}\) acts by a scalar times the dilation \(1+\kappa N/d\bmod N\), with \(\kappa\) a unit, its phase-residue label on a cell is \(\kappa x\ell\bmod d\). The exact Zak action of a raw mark is \((x,\ell)\mapsto(x+u,\ell-v)\); all 32 literal nonzero rails have both split coordinates units modulo \(p\).

For **phase-dark** cycles, require there be no rail from any cell of the cycle to its own \(M^{T/d}\) phase class, whether or not the target is in the cycle. For a rail \((u,v)\) and a point \((x,\ell)\) on a bare cycle, a preserving start after dilation multiplier \(z\) solves
\[
 -vxz^2-vuz+u\ell=0,\qquad z\in\langle\lambda\rangle\bmod d .
\]
The complete base census gives 21 dark cells, 1620 cells with at least one admissible simple root, and 40 cells in eight five-cycles with one unique admissible tangent and no simple root. Base dark cells remain dark at all depths and a simple root always lifts. In a tangent class all \(x,\ell,u,v\) are units. For fixed \(x\) and uniform lifts of \(\ell\), the discriminant \((vu)^2+4vu x\ell\) is uniform in \(p\mathbb Z/p^h\); the lift is visible exactly when that discriminant is a square. Any square root then gives the required repeated residue \(z\bmod p\), because the leading coefficient is a unit. Thus the exact state mass is
\[
 \rho_h=\frac{21+40(1-S_h)}{1681},\qquad
 S_h=\frac{1+\tfrac{p-1}{2}\sum_{a=1}^{\lfloor(h-1)/2\rfloor}p^{h-2a-1}}{p^{h-1}},
 \qquad
 \rho_h\longrightarrow\frac{31}{861}.
\]
Here the numerator counts zero and all square valuations \(2a<h\). First exit from these cycles necessarily changes the refined phase label within that kick.

For **internally dark** cycles, require only that no rail link two cells in that same bare cycle. The base census gives 287 such cycles (one of length one and 286 of length five), 1431 cells; the 50 visible cycles have 250 cells. Nonunit \(x\) or \(\ell\) cannot be carried back into its cycle by a unit rail. If both are units, a preserving start is an internal edge precisely when the ratio \((x+u)/x\bmod p\) belongs to the order-five subgroup. At a tangent \(x=-u/2\), this ratio is \(-1\), excluded. Hence every internal hit at the base is simple and lifts, and no new hit can arise from an absent base hit. The exact mass at every depth is \(1431/1681\). This mass is maximal among partitions into \(M\)-reducing sums of these cells with zero compressed generator: such sums are unions of whole cycles, and a visible directed edge cannot cancel, since the 32 native shifts are injective modulo \(p\). Here an exit can change the bare cycle without changing the phase class.

## 2. Original fixed-strength asymptote

For each fixed refinement depth \(h\) each cycle projection is a fixed proper nonempty union of torsion-character spaces in the scope of [TRACE-803](physical_native_coarse_sector_escape_and_visits.md). Its compressed power trace is \(o(1)\) along every growing clock, in particular \(m=k_N T\) with arbitrary positive integer \(k_N\). Phase unwinding preserves this estimate. Therefore \(Z_{\rm exit}\to-\rho_h\) in the phase-dark case and \(Z_{\rm exit}\to-1431/1681\) in the internally dark case. This is the actual fixed-strength signed word subtotal. It does not identify a fraction of the full trace; \(1431/1681\) is a fraction of the bare state mass.

For any fixed \(h\), the TRACE-803 bound is uniform over \(m\ge T\): use the nonincreasing late survival energies at \(\lfloor T/2\rfloor\) and finitely many cycles. Diagonalizing those fixed-depth bounds gives some sufficiently slowly increasing \(h(n)\) with \(n\ge2h(n)\) and phase-dark subtotal tending to \(-31/861\). This is not a bound at the maximal refinement as \(n\to\infty\).

## 3. Exact literal attenuation at \(N=41^{33}\)

Let \(\Pi(X)=\sum_j D_jXD_j\), \(D=\sum D_j\), \(a=593/500\) the Fourier absolute-numerator bound, and \(a_2=66033/160000\) the exact squared coefficient mass. All norms in the following estimates are operator or normalized Hilbert--Schmidt as indicated. The compression \(\Pi(e^{isA})\) and \(D-s^2\Pi(A^2)/2\) are contractions on the range of \(D\) at the literal coupling, and their operator difference is at most \(|s|^3 a^3/6\) by the unitary integral Taylor remainder. Pinching is a contraction in normalized Hilbert--Schmidt norm and commutes with \(\operatorname{Ad}_M\).

Every noncentral net Weyl label in \(A^2-a_2 I\) satisfies \(|l|\le2, |b|\le18\), so at least one split component is a unit modulo \(p\). Over \(R=p^{22}\le T\) successive bare iterates each such label visits distinct norm-one orthogonal Weyls, even allowing unit Egorov factors. Thus
\(\|\sum_{j=0}^{R-1}\operatorname{Ad}_M^j\Pi(A^2-a_2I)\|_{2,N}\le a^2\sqrt R\).
Writing \(q=1-s^2a_2/2\) and \(\delta=s^2a^2/2\), the order-two and higher remainders for the ordered \(R\)-product and its scalar comparison are each bounded by \((R\delta)^2\), since \(R\delta<1/2\). The exact compression adds \(R|s|^3a^3/6\). Since \(R\mid m\), telescoping contractions gives normalized Hilbert--Schmidt error at most
\[
 m s^2a^2/(2\sqrt R)+2mR\delta^2+m|s|^3a^3/6
\]
from the scalar \(q^mM^m D\). Taking the trace gains the factor \(\sqrt{\operatorname{tr}_N D}\), not a count of cycles. Replacing \(q^m\) by \(\exp(-ms^2a_2/2)\) incurs at most \(m(s^2a_2/2)^2/(1-s^2a_2/2)\).

At \(m=13T\) this gives the following normalized phase-unwound exit disks by rational alternating Taylor enclosure:

| Exact sector | Center | Complex radius below |
| --- | ---: | ---: |
| Phase-dark, \(h=1\) | \(-0.001755967942662144258212\) | \(10^{-18}\) |
| Phase-dark, \(h=16\) | \(-0.005060850918647585832625\) | \(10^{-18}\) |
| Internally dark | \(-0.119656672664263258738176\) | \(2\cdot10^{-18}\) |

These are literal finite signed results, not extrapolated to fixed-strength infinite dimensions. Exact replays: [base census](../../computations/verification/replay_native_41_dark_cycle_census.py), [refined census](../../computations/verification/replay_native_41_refined_dark_sector_census.py), [rational attenuation](../../computations/verification/replay_native_41_dark_cycle_literal_attenuation.py). Neither the paths changing cycles between steps nor the complete physical trace are estimated here.
