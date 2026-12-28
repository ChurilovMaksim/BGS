# Dirac shift research checkpoint — 2026-12-28 (draft, not promoted)

Base: research stack PR #600, head `7378be3b9390f25f0136b165200f6b8442cef28c`, not the current main. This checkpoint preserves a candidate immediately; it is not a registry claim, CI pass, final mathematical audit, or assertion of BGS. Do not merge this draft.

## Candidate A — uniform sparse-superposition exclusion for fixed finite alphabet

Input: TRACE-2001 and its companion `mathematics/fixed-map/native_fixed_K_actual_discrete_observation_eliminates_individual_fourier_characters.md`. Let (K\ge3) be fixed, and (G=K_1 T_w^{1/K}K_1^{-1}) be the actual analytic period-(K) map of that companion, with its literal nonzero coupling. Write (G^j(z)=z+(j/K)Jw+\Delta_{j/K}(z)) on a periodic lift. The companion's first-jet displacement estimate applies for each nonzero (j\bmod K) using a signed representative (s\in[-1/2,1/2]\setminus\{0\}); the same estimate holds for physical translation conjugates. Its two unimodular nonzero Fourier stripes imply (d\cdot\Delta_s) is nonconstant for every real unit vector (d).

**Candidate theorem.** There are (C_K,\delta_K>0) such that, uniformly over translations conjugating (G), all nonidentity powers (j\bmod K), and integer frequencies (u,v) (using Euclidean norms),
\[
 |\langle e_u,e_v\circ G^j\rangle|\le C_K(1+\max(|u|,|v|))^{-\delta_K}.
\]
If (E_R\subset\mathbb Z^2) is any finite moving set of labels with \\(\min_{v\in E_R}|v|\ge R\\) and \\(|E_R|=o(R^{\delta_K})\\), and (P_E) projects onto its trigonometric span, then for every affine residue (c\bmod K) the corresponding discrete eigenspace projector (P_{G,c}=K^{-1}\sum_{j=0}^{K-1}e_K(-cj)\pi(G)^j) satisfies
\[
 \|P_E P_{G,c}P_E-K^{-1}P_E\|\le C_K |E_R|R^{-\delta_K}.
\]
This controls arbitrary coefficients in the sparse span, not merely individual characters. The same holds tensored with an arbitrary spectator carrying a period-(K) unitary, for the tensor-product eigenspace projector and (P_E\otimes I).

**Proof draft.** For fixed nonzero (j\bmod K), let (d=v/|v|). The periodic real analytic function (d\cdot\Delta_s) cannot be affine on an open set: analytic continuation would make it affine on the universal cover, periodicity would make that affine function constant, contrary to its two-stripe displacement estimate. Thus at every ((z,d)\in\mathbb T^2\times S^1) at least one derivative of order (r\ge2) in some real straight-line direction is nonzero (otherwise all homogeneous Taylor terms of degree at least two vanish). By compactness, take a finite chart-and-direction cover with orders (r\le M_K) and a positive uniform lower bound for the corresponding absolute derivative. Choose smooth partitions on the product, with uniformly bounded derivatives in (z), with supports in small coordinate neighbourhoods and directional line intervals where the derivative bound holds. In the phase ((v\cdot G^j(z)-u\cdot z)/|v|), derivatives of order at least two equal those of (d\cdot\Delta_s), independent of (u). One-dimensional van der Corput for order (r\ge2), integrated along the other coordinate, with the finite partition cutoffs, gives (O_K(|v|^{-1/M_K})); (v=0,u\ne0) is exactly zero. The same estimate in (u) follows by volume preservation and the inverse power (G^{K-j}). Finite union over (j) suffices. Translation conjugation introduces only unimodular factors in Fourier matrix elements. Each compressed nonidentity power has operator norm bounded by the maximum entry times (|E_R|) by Schur; tensor spectator entries have the same norm bound. The identity power contributes (P_E/K), giving the estimate. In particular any unit vector exactly in the discrete observation eigenspace has at most (1/K+o(1)) of its squared norm in such a sparse moving high-frequency set, by (|P_E P_{G,c}|^2=\|P_E P_{G,c}P_E\|).

**Boundary.** This does not control dense Fourier superpositions, prove a discrete pair gap, or remove the charge-support / pinned-word barriers in TRACE-2001. Requires independent analytic review and a targeted literal finite control; no new tests or Lean compilation claimed at this checkpoint. Search for duplication against prior mixed Weyl decay results before promotion.

