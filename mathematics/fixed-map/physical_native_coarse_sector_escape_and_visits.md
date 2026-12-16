# Signed escape from proper coarse sectors on the physical map

**Claim:** BGS-TRACE-803. **Date:** 16 December 2026.

## Result and physical input

Let \(U_N\) be the original zero-character matrix at \(\tau=10^{-80}\), and \(V_N=U_N^a\) for a fixed positive integer \(a\). Write \(\operatorname{tr}=\operatorname{Tr}/N\) and use the normalized Hilbert--Schmidt norm \(\|\cdot\|_2\). Fix a torsion depth and a coarse projection resolution \(P_1,\ldots,P_p\) into character eigenspaces of a fixed-order commuting Weyl subgroup. On \(N=41^n\) one may take \(a=41\) and the oldspace cyclic sectors given by the spectral projections of \(T((N/41)e)\), with \(e\) the corresponding primitive coordinate vector. At the physical \(13T\) clock, \(T=5N/41\), the blocked evolution then has \(m=13T/41\) steps. Cyclic sectors on the \(7\)-power tower are included as well.

Three conclusions hold for every sequence of growing blocked clocks \(m=m_N\), not just on a density-one set.

1. For any fixed \(K\), the signed normalized trace subtotal of words that visit any one of the coarse sectors fewer than \(K\) times is \(o(1)\). This holds with no restriction on the number of switches. In particular the entire trace can be restricted to words visiting all coarse sectors at these clocks with \(o(1)\) error.
2. Giving a real factor \(z\) to each intersector switch, the resulting signed normalized trace tends to zero if \(0\le z=z_N<1\) and \(m(1-z_N)\to\infty\). At \(z=1-b/m\), first taking \(N\to\infty\) for fixed \(b\), its limsup magnitude is \(O(b^{-1/2})\) as \(b\to\infty\).
3. For words with exactly two intersector switches, an exact finite-clock two-sided estimate controls their signed subtotal by the *difference* of two late survival energies, rather than a square root of one survival energy. This sharpens the sufficient smallness condition but does not estimate the original late loss at the required scale.

These are filters of the actual chronological trace: the coefficients, coupling and zero character are unchanged. The undamped trace at \(z=1\) and the full form factor are not evaluated.

For completeness, a rank-two torsion subgroup of the form \(\Gamma=(N/d)(\mathbb Z/d)^2\) is commuting for \(d^2\mid N\) with \(d\) fixed; restriction of the odd modular Weyl cocycle is trivial. The one-coordinate subgroup only needs \(d\mid N\). Character projections are finite Weyl averages, resolve the identity, and each has normalized rank \(1/|\Gamma|\), since nonidentity Weyl operators have trace zero. The same holds for any fixed grouping of those projections, with the appropriate normalized ranks. Every nonzero centered label in the averages has length at least \(N/d\).

The actual [fixed-lag Weyl transfer, §1](physical_uniform_centered_all_clifford_2026-12-04.md) gives \(\operatorname{tr}(U_N^hT(v_N)U_N^{-h}T(-w_N))\to0\) at each fixed \(h\ne0\) if either label diverges. Expanding the fixed-sector projections therefore gives
\[
 \operatorname{tr}(P V_N^t Q V_N^{-t})-\operatorname{tr}(P)\operatorname{tr}(Q)\to0
 \qquad(t\ne0\text{ fixed})
\]
for any fixed sums of coarse sectors. It follows that, for \(r_P=\operatorname{tr}P\) and fixed \(R\),
\[
 A_{P,R}=R^{-1}\sum_{t=1}^R V_N^{-t}PV_N^t,\qquad
 \eta_{P,R}^2:=\|A_{P,R}-r_P I\|_2^2\longrightarrow r_P(1-r_P)/R.                \tag{1}
\]
This is the only dynamical input below. It is not a growing-lag covariance estimate.

## 1. Proper subsets: escape at every growing clock

For a fixed proper nonempty sum \(P\) of sectors, set \(B=PVP\) on the range of \(P\), \(B^0=P\), and \(S(l)=\|B^l\|_2^2\). In the rest of the proof \(V=V_N\). The exact one-step loss is
\[
 S(l)-S(l+1)=\|(I-P)VB^l\|_2^2.
\]
It is nonincreasing by right multiplication by the contraction \(B\), and is at most \(r_P/(l+1)\) by summing the earlier losses. Thus for \(Y=B^l\), telescoping and Cauchy--Schwarz give
\[
 \|V^tY-B^{l+t}\|_2^2\le t[S(l)-S(l+t)]\le r_P t^2/(l+1).
\]
Since \(0\le YY^*\le P\), its norm is at most \(\sqrt{S(l)}\). Apply (1) to it and average the leakage \((I-P)V^tY\). This yields
\[
 (1-r_P)S(l)\le r_P R^2/(l+1)+\sqrt{S(l)}\,\eta_{P,R}.
\]
Take \(N\to\infty\) along any \(l_N\to\infty\) at fixed \(R\), then \(R\to\infty\). We get \(S(l_N)=o(1)\), and \(|\operatorname{tr}B^m|\le S(\lfloor m/2\rfloor)\) by Hilbert--Schmidt Cauchy--Schwarz and contraction. This trace is precisely the exact signed subtotal of cyclic words confined to \(P\). Finite inclusion--exclusion over proper subsets handles all words missing a sector. It also recovers the no-switch conclusion at the literal rare clocks. This is a signed sum, not a bound for the sum of absolute word weights.

## 2. Real marker on switches

Put \(B=\sum_iP_iVP_i\), \(C=V-B\), and \(V_z=B+zC=(1-z)B+zV\). Then \(\operatorname{tr}V_z^m\) is the cyclic signed generating function with one factor \(z\) for each switch, including the edge closing the cycle. For \(0\le z<1\), write \(D_z(X)=\|X\|_2^2-\|V_zX\|_2^2\). The exact convexity identity is
\[
 D_z(X)=(1-z)\left[\sum_i\|(I-P_i)VP_iX\|_2^2+z\|CX\|_2^2\right].
\]
The two parts of \(VP_iX-P_iV_zX=(I-P_i)VP_iX-zP_iCX\) land in orthogonal output spaces, so the sum over \(i\) of their squared norms is at most \(D_z(X)/(1-z)\).

Set \(Y_j=V_z^{l+j}\), \(S_z(l)=\|V_z^l\|_2^2\). Contraction implies that the losses \(D_z(Y_j)\) decrease and that \(D_z(Y_j)\le1/(l+j+1)\). It follows by telescoping that
\[
 \sum_i\|V^tP_iY_0-P_iY_t\|_2^2
 \le \frac{t[S_z(l)-S_z(l+t)]}{1-z}
 \le \frac{t^2}{(1-z)(l+1)}.
\]
Apply (1) to \(P_iY_0Y_0^*P_i\) and sum over \(i\). With \(r_*=\max_i r_{P_i}<1\),
\[
 (1-r_*)S_z(l)\le\frac{R^2}{(1-z)(l+1)}
                   +\sqrt{S_z(l)}\left(\sum_i\eta_{P_i,R}^2\right)^{1/2}.
\]
First \(N\to\infty\), then \(R\to\infty\), proves the claimed vanishing whenever \(l(1-z)\to\infty\).

For the critical-layer envelope use the improved loss bound \(D_z(Y_j)\le C S_z(\lfloor l/2\rfloor)/l\), by summing the preceding decreasing losses. Young's inequality now yields
\[
 S_z(l)\le C\frac{R^2 S_z(\lfloor l/2\rfloor)}{(1-z)l}
             +C\sum_i\eta_{P_i,R}^2 .
\]
For \(z=1-b/m_N\) put \(F_b(t)=\limsup_N S_z(\lfloor t m_N\rfloor)\). At fixed \(b,t\), after taking \(N\to\infty\), choose the fixed integer \(R\) on the order of \(\epsilon\sqrt{bt}\) when \(bt\) exceeds a fixed constant. Small fixed \(\epsilon\) gives \(F_b(t)\le\gamma F_b(t/2)+C/\sqrt{bt}\) with \(\gamma\sqrt2<1\). Iterate to bounded \(bt\), where \(F_b(t)\le1\) suffices. At \(t=1/2\) this gives the claimed \(O(b^{-1/2})\) envelope. These ordered limits do not control the endpoint at \(b=0\) or provide a rate for growing lags at \(z=1\).

## 3. Complex visit markers

For any fixed nonempty subset of sectors \(J\), put \(G(w)=V\sum_i w_i P_i\), where \(w_i=1\) for unmarked sectors. On the fixed polydisk \(|w_i|\le\rho<1\) for \(i\in J\),
\[
 D(X)=\|X\|_2^2-\|G(w)X\|_2^2
      =\sum_{i\in J}(1-|w_i|^2)\|P_iX\|_2^2,\qquad
 \|(V-G(w))X\|_2^2\le\frac{1+\rho}{1-\rho}D(X).
\]
For \(Y_j=G(w)^{l+j}\) the same contraction estimates give \(\|V^tY_0-Y_t\|_2^2\le C_\rho t^2/(l+1)\). For any marked \(i\), \(\|P_iY_t\|_2^2\le[(1-\rho^2)(l+t+1)]^{-1}\). The squared norm \(\|P_iV^tY_0\|_2^2\) is bounded by twice the sum of these bounds. Apply (1) to \(Y_0Y_0^*\) and take the same two limits: \(\sup_w|\operatorname{tr}G(w)^m|=o(1)\) on that polydisk.

This trace is precisely the multivariate polynomial counting cyclic visits to each marked sector, one factor \(w_i\) per visit. Cauchy's formula shows that each coefficient of any fixed tuple of visit counts is \(o(1)\). Summing finitely many coefficients and using inclusion--exclusion for the event that at least one sector has fewer than \(K\) visits proves part 1. No assertion about a proportional visit cutoff follows, and an unmarked factor must equal one, not an arbitrary complex phase. For any fixed depth the same proof applies; only diagonalization gives a slowly increasing depth or count threshold, with no numerical rate.

## 4. Two exits from a long dwell

Let \(B_i=P_iVP_i\), \(C_{ji}=P_jVP_i\) for \(j\ne i\), and \(S(l)=\sum_i\|B_i^l\|_2^2\), with \(B_i^0=P_i\). For \(m\ge2\) set
\[
 q=\left\lfloor\tfrac12\left\lceil(m-2)/2\right\rceil\right\rfloor,\qquad
 Q=\left\lceil(m-2)/2\right\rceil+1.
\]
The exactly two-switch normalized subtotal satisfies
\[
 Z_2(m)=\frac{m}{2}\sum_{l+k=m-2}\sum_{i\ne j}
       \operatorname{tr}(C_{ji}B_i^l C_{ij} B_j^k),
 \qquad
 |Z_2(m)|\le 2m[S(q)-S(Q)].                                        \tag{2}
\]
The coefficient \(m/2\) counts the possible cyclic roots after marking a switch, with each word marked at either of its two switch edges. By symmetry of the two dwell lengths, sum on \(l\ge k\) and double, allowing half weight at equality. Split the long dwell into \(l=a+b\) with \(a=\lfloor l/2\rfloor\), \(b=\lceil l/2\rceil\). The absolute individual trace is at most
\(\|C_{ji}B_i^a\|_2\|B_i^b C_{ij}\|_2\), since \(\|B_j^k\|\le1\). Summing over \(i\ne j\), Cauchy--Schwarz and the arithmetic-geometric mean bound give at most \(\tfrac12[\Delta S(a)+\Delta S(b)]\): column and row unitarity identify the two energies with the corresponding exact losses. Over the allowed \(l\), each index occurs at most four times between \(a,b\), all in \([q,Q-1]\). The losses telescope, proving (2). In particular a sufficient late loss for \(Z_2=o(1)\) at the rare clocks is \(S(q)-S(Q)=o(1/m)\). The qualitative escape in §1 does not provide that rate.

The fixed-lag covariance is prior; the new steps are its application to the actual chronologically restricted powers and to the exact signed switch and visit polynomials. The [finite rational replay](../../computations/verification/replay_native_coarse_sector_markers.py) checks identities and inequalities on finite orthogonal matrices; it does not sample the actual quantum canonical form factor.
