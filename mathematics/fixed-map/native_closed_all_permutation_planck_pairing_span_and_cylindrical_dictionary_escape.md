# The closed native balanced map escapes the coherent span of all Planck pairing cores and arbitrary sparse edge cylinders

Use the genuine original \(U_N=e^{iN\tau A_N}M_N\), \(\tau=10^{-80}\), zero twist, on \(N=41^n\to\infty\), its single-copy adjoint \(Q\), and the actual balanced unitary \(V=U_N^{\otimes r}\otimes\bar U_N^{\otimes r}\), \(r\) fixed. In the physical bipartite graph of \(r\) positive and \(r\) negative legs, an edge \(e=(i,j)\) is a positive–negative pair. In this pair use its ordinary maximally entangled vectorized Weyls \(w_d=\mathrm{vec}(W_d)/\sqrt N\), with shortest centered norm \(u(d)\). Write \(P_A^e\) for the corresponding coordinate projection on the selected pair tensored with **the full spectator identity**. For a perfect matching \(\sigma\) put \(w_\sigma=\otimes_{e\in\sigma}w_0\) in the original order of legs, and \(G=\mathrm{span}_\sigma w_\sigma\). These are the exact permutation invariants, not an independently chosen physical charge. They need not be mutually orthogonal. All are fixed by \(V\).

There exist constants \(a,b,c,C>0\) (depending on \(r\) and the true map), such that for every sufficiently large \(N\) let \(R=a\sqrt N,\ L=\lceil C\log N\rceil\). At each date \(j\) and each of the \(r^2\) edges take an arbitrary list \(A_{e,j}\) of at most \(N^b\) **nonzero** Weyl labels. Let \(P_j\) be the orthogonal projection onto the **linear span**
\[
 \sum_{\sigma\ {\rm perfect}}{\rm Ran}\left(\prod_{e\in\sigma}P_{\{u\le R\}}^e\right)
           \ +\ \sum_{e}{\rm Ran}\,P_{A_{e,j}}^e.                                  \tag{1}
\]
The crossed matching cores and crossed edge cylinders are generally noncommuting. No restriction is imposed on the coefficients, correlations or cancellations in this sum. For every integer \(t\),
\[
 {1\over L}\sum_{j=t+1}^{t+L} V^{-j}(I-P_j)V^j\ \ge\ c\,\Pi_{G^\perp}.             \tag{2}
\]
Consequently for any *fixed* lists the projection \(P\) in (1) satisfies \(\|(I-P)v\|^2\ge c/4\) for every unit \(v\perp G\) with \(\|(V-z)v\|\le\sqrt c/(2L)\), \(|z|=1\); this includes all true phase-band vectors of that width on \(G^\perp\). There is no physical-rank or entanglement restriction, no averaging over dimension or initial vector, and no intermediate measurement. Each individual nonempty cylinder may have rank as large as \(N^{2r-2+b}\), and every one of the \(r!\) critical-scale pairing cores is kept. Time-dependent lists can be chosen after seeing the entire vector or trajectory. A missed fraction at every logarithmic block is meant, not at every single date of an arbitrary trajectory.

We also prove separately, for a single edge at arbitrary rank, the following uniform arbitrarily-small upper bound. For every \(\varepsilon>0\) there is \(b_\varepsilon>0\) such that any moving list \(A_j\) of at most \(N^{b_\varepsilon}\) nonzero labels obeys, on every above block,
\[
       {1\over L}\sum_j Q^{-j}P_{A_j}Q^j\le \varepsilon I .                        \tag{3}
\]
In particular subpolynomial lists have vanishing unmeasured mean on *every* such block. For an exact one-copy phase vector this is a uniform static-list bound, e.g. for every traceless part of every physical power \(U_N^m\) after normalization when nonzero. Allowing the scalar among the lists would make (3) false.

## 1. Short-time large labels through the missing moderate range

For every fixed \(h\ge1,\gamma>0\) there are \(D_{h,\gamma}<\infty,\kappa_{h,\gamma}>0\) such that
\[
  \sup_{u(d)>N^\gamma,\ e\ {\rm arbitrary}}
       |\langle W_e,Q^h W_d\rangle_{2,N}|
            \le D_{h,\gamma}N^{-\kappa_{h,\gamma}}.                               \tag{4}
\]
For \(u(d)>N^{1/2+1/16}\) this is precisely the genuine two-frame large-chord estimate (4) of 55564971, using TRACE1177 and the fixed-iterate coherent packet. We treat \(N^\gamma<u(d)\le N^{1/2+1/16}\), choosing centered representatives of all labels. The actual character HS Egorov proof of TRACE2484 §1/TRACE2498 §1 (ed030a9a (4)) gives the approximation of \(Q^hW_d\) by \({\rm Op}_N[e(d\cdot g_h(x))]\), \(e(y)=e^{2\pi i y}\). To check the extended moderate regime explicitly, its generator error before Duhamel is at most \(C N^{-2}(\|f\|_{H^3}+N^{-s}\|f\|_{H^{3+s}})\), for fixed \(s>2\), by the cubic sine remainder and normalized HS alias sum. Along each fixed physical classical prefix the single-character Sobolev norms grow at most \(C_{h,k}(1+|d|)^k\). Telescoping therefore costs \(O_h(N^{-2}(1+|d|)^3[1+N^{-s}(1+|d|)^s])=O_h(N^{-5/16})\) in the regime used here. The finite Weyl coefficient of the approximant differs from its single ordinary Fourier integral by \(O_{h,k}(((1+|d|)/N)^k)\), any fixed \(k>2\): every noncentral alias \(e+Nz\) has norm \(\ge cN|z|\); integration by parts of the smooth symbol and summation suffice regardless of midpoint alias phases.

For the Fourier integral let \(D=|d|+|e|\), \(\alpha=d/D,\ \beta=e/D\). Use local real lifts of \(\phi_{\alpha,\beta}(x)=\alpha\cdot g_h(x)-\beta\cdot x\). No phase on the compact parameter set \(|\alpha|+|\beta|=1\) is locally constant anywhere. In fact for the forward physical iterate \(F^h\), a constant phase would imply an affine scalar projection of \(F^h\) by analytic continuation. If \(\alpha\ne0\), this would force every chord \(x\mapsto F^h(x+s)-F^h(x)\) to have constant projection along \(\alpha\), contradicting the full-rank witness of TRACE1177 for any nonzero \(s\). If \(\alpha=0\) the nonzero linear phase is not constant. For the inverse physical iterate, compose an affine dependence with \(F^h\), exchanging the two coefficient vectors, giving the same contradiction. The ordinary-symbol physical pullback \(g_h\) uses that forward/inverse convention; fixed linear coordinate changes only transform the coefficient pair invertibly.

By real analyticity and compactness, finitely many parameter and coordinate patches have a fixed spatial direction and order \(1\le k\le k_h\) for which \(|\partial_\omega^k\phi|\) is bounded below on the patch. All requisite derivatives are bounded above. Use slightly smaller patches and a finite smooth partition of unity; it may be taken on the joint parameter/spatial compact set with uniform spatial seminorms, splitting coordinate patches into rectangles in the selected direction. A direct oscillatory estimate avoids invoking stationary phase at a possible degenerate critical point. For \(k\ge2\), the slice divided-difference argument in 55564971 §1 bounds the local set \(|\partial_\omega\phi|\le 2u\) by \(C_h u^{1/(k-1)}\); for \(k=1\) it is empty when \(u\) is small. Elsewhere use a smooth cutoff at derivative magnitude \(u\) and integrate once in direction \(\omega\), with normalized multiplier \(1/(2\pi iD\partial_\omega\phi)\). The cutoff derivative contributes at worst \(O_h(D^{-1}u^{-2})\), as do the other terms. With \(u=D^{-1/4}\) this gives \(O_h(D^{-\delta_h})\) for some \(\delta_h>0\) uniformly in all coefficient pairs; lift changes add only constant phases. Together with the two error bounds and \(D>N^\gamma\) this proves (4), with no polynomial rate asserted as \(h\to\infty\). It does not claim that a high source affine *coset* has the same operator rate.

## 2. Arbitrarily small occupation of small low disks plus unstructured lists

Let \(D_0\) project to \(0<u(d)\le N^\gamma\), where \(0<\gamma<1/4\) will be chosen small, fixed independently of \(N\). Use the actual hard nonzero compression \(S\), polynomial weights and shrinking exponential finite speed of TRACE2526 (1199cc10 (3)–(6)). There are system \(p>0,0<r_0<1,C_1,\eta>0\), independent of \(\gamma\) in that interval, for which
\[
 \|D_0 Q^k D_0\|\le C_1(1+N^\gamma)^{2p}r_0^k
              +C k e^{-c\sqrt{N N^\gamma}}
                 \qquad(0\le k\le \eta\log N).                               \tag{5}
\]
Indeed the proof of (5)–(6) there gives forward leakage from \(D_0\) outside the fixed hard aperture, and hence hard-vs-free telescoping, throughout \(k\le\lfloor\kappa\log(N/N^\gamma)\rfloor\) on the traceless subspace. Take \(\eta<\kappa/2\); shrinking that fixed \(\eta\) further is harmless. On the hard power both endpoint weights at \(D_0\) cost \(C(1+N^\gamma)^{2p}\). This is a true autonomous propagation comparison across a short log interval, not a long-time fixed-weight Egorov argument.

Fix system \(\Lambda>0\) with \(\Lambda|\log r_0|>2p+3\), then take \(\gamma\) small so \(\Lambda\gamma<\eta/8\). On every interval of \(J=\lfloor\eta\log N\rfloor\) dates, partition by residues modulo \(h_0=\lceil\Lambda\gamma\log N\rceil\). Within each class distinct lags are between \(h_0\) and \(J\); hence (5) makes their compression norms \(O_\gamma(N^{-2\gamma})\). Each class has \(O(1/\gamma)\) dates. By the block-Gram bound (or direct Cauchy on the synthesis \( (z_j)\mapsto\sum_jQ^{-j}z_j\)), its contribution to \(\sum Q^{-j}D_0Q^j\) has norm at most \(1+o_\gamma(1)\). A partial \(J\)-block satisfies the same bound after partition, with at most \(h_0\) classes. Covering the \(L=\lceil C\log N\rceil\) dates by \(\lceil L/J\rceil\) such blocks, where \(C\) is any one fixed sufficiently large constant, yields
\[
    \left\| L^{-1}\sum_j Q^{-j}D_0Q^j\right\|\le C_2\gamma+o_\gamma(1),             \tag{6}
\]
with \(C_2\) independent of \(\gamma\). Negative start times cause no change by unitarity. The scalar mode is crucially absent in (5).

For the part of \(A_j\) above \(N^\gamma\), choose any fixed \(H\ge2\). At separations \(1,\ldots,H-1\), the two arbitrary selected submatrices have norm at most \(D_{h,\gamma}N^{b-\kappa_{h,\gamma}}\) by (4) and \(\sqrt{|A_j|\,|A_{j+h}|}\). For \(0<b<\min_{h<H}\kappa_{h,\gamma}/2\) these are \(o(1)\). Partition all dates into \(H\)-blocks, including the final partial one. The same synthesis/Schur bound gives mean norm at most \(1/H+o(1)\). Combining with (6), and choosing first \(\gamma\) small and \(H\) large in terms of \(\varepsilon\), proves (3). All exponents, times and small fixed constants are chosen in the displayed order; no uniformity across a diagonal choice of \(H\) is needed.

## 3. Exact finite overlaps and coherent projection onto an incompatible union

For two distinct bipartite edges sharing an endpoint, let \(P_A,P_B\) be projections onto the spans of selected **maximally entangled unit vectors** on the respective pair, each family's vectors orthonormal, with ranks \(k,l\) *on that pair*. Then
\[
                         \|P_A P_B\|\le \sqrt{kl}/N .                           \tag{7}
\]
First take a single vector from each family. Contracting the common physical index between the two normalized unitary matrices gives a map of the unshared index equal to \(N^{-1}\) times a unitary (with harmless transposes/conjugates). The other legs are identities. For general lists, synthesize/contract by the two isometries from the coefficient index times the remaining spectator space; the \(k\times l\) blocks have norm \(1/N\), hence the displayed bound. This works also after propagating the two families by **different arbitrary dates**: the Choi vectors encode unitaries \(U^{-j}W_dU^j\) and remain orthonormal within each family. Disjoint edges commute at the same or different dates. No trace norm or Hilbert dimension of the spectator space enters (7).

We also need a finite projection fact. Suppose \(P_1,\ldots,P_s\) are orthogonal projections such that each pair either commutes **exactly** or has product norm at most \(\delta\). For \(s\) fixed and \(\delta\) sufficiently small, the orthogonal projection onto the span of their ranges obeys
\[
                P_{\rm span}\le (1+O_s(\delta))\sum_{j=1}^s P_j .                \tag{8}
\]
Proof by adding the last projection \(P\). Let \(E\) project on the old total span; by induction \(E\le C_{s-1}\sum_{i<s}P_i\). Let \(E_0\) project onto the span of the old ranges whose individual projections commute with \(P\). This span reduces \(P\), so \(E_0\) commutes with \(P\) and \(P E_0\le E\). Put \(P'=P(I-E_0)\), an orthogonal projection. For \(w\in{\rm Ran}P'\), the old commuting terms vanish and all others have \(\|P_iw\|\le\delta\|w\|\). Thus \(\|EP'\|\le\sqrt{C_{s-1}(s-1)}\delta=:d\). If \(d<1\), the two-range synthesis from \({\rm Ran}E\oplus{\rm Ran}P'\) has Gram bounded below by \(1-d\) (identity diagonal and off-diagonal norm \(\le d\)). Its range projection is therefore \(\le(E+P')/(1-d)\), and its range is exactly the desired total span. Since \(P'\le P\), \(C_s=\max(C_{s-1},1)/(1-d)=1+O_s(\delta)\) inductively from \(C_1=1\). This proves (8) even with arbitrary genuine intersections among the old commuting projections; an unqualified bound for merely approximately commuting projections would be false.

Put \(s_R=\#\{u(d)\le a\sqrt N\}\le(2a\sqrt N+1)^2\); write \(D_\sigma=\prod_{e\in\sigma}P_{\{u\le R\}}^e\). Two distinct matching cores have cross norm at most \(s_R/N\), even after **independent** conjugations by powers of \(V\): take a positive leg whose partners differ; each whole projection is contained in the corresponding one-edge projection, and apply (7). Two different list cylinders commute if disjoint and otherwise have product norm \(\le N^{b-1}\). A list edge belonging to \(\sigma\) commutes with \(D_\sigma\) at the same date because in that edge they are ordinary Weyl coordinate masks. A list edge not belonging to \(\sigma\) conflicts with an edge in \(\sigma\) and has product with the whole core of norm \(\le\sqrt{N^b s_R}/N\). Thus at every date the finite family in (1) satisfies (8) with \(\delta\le 4a^2+o(1)\) after \(b<1\) is fixed. The \(O_r(\delta)\) constant is uniform in \(N\), time and the lists. This is the step needed to control the actual coherent span rather than just a union bound for mutually inconsistent measurement outcomes.

## 4. Every matching at once, with its own true invariant subtracted

Take \(C\) in \(L=\lceil C\log N\rceil\) from TRACE2526 (1). For each matching separately, its one-body theorem tensored on its \(r\) edges and the indicator inequality for exterior product core give
\[
 L^{-1}\sum_j V^{-j}(I-D_\sigma)V^j
          \ge c_*\,(I-|w_\sigma\rangle\langle w_\sigma|)                        \tag{9}
\]
with \(c_*>0\) depending on the native constants and \(r\), **uniform** for \(0<a\le1\) fixed and \(N\) sufficiently large depending on \(a\). Indeed \(\log(N/R)/\log N\ge1/2\), and the sum of the traceless edge projectors dominates \(I-|w_\sigma\rangle\langle w_\sigma|\). Let \(D'_\sigma=D_\sigma-|w_\sigma\rangle\langle w_\sigma|\), a genuine orthogonal projection. Its own unmeasured mean norm is \(\le1-c_*\) on the whole Hilbert space, by (9) and exact stationarity of \(w_\sigma\).

To add the \(r!\) means without paying a factor \(r!\) on their leading unit term, define \(B_\sigma(z)=L^{-1/2}\sum_j V^{-j}z_j\) on the Hilbert direct sum of \(L\) copies of \({\rm Ran}D'_\sigma\). Its squared norm is at most \(1-c_*\). For \(\sigma\ne\sigma'\), every \((j,k)\) block of \(B_\sigma^* B_{\sigma'}\) has norm at most \(s_R/(NL)\) by the **different-date** version of (7) for mismatched cores above. Its operator norm is at most \(s_R/N\), by the block Schur bound. Apply the same bound to the \(r!\times r!\) Gram of the combined synthesis:
\[
 \left\|L^{-1}\sum_{\sigma,j} V^{-j}D'_\sigma V^j\right\|
             \le 1-c_*+(r!-1)s_R/N .                                            \tag{10}
\]
For an initial vector in \(G^\perp\), removing every \(w_\sigma\) has changed none of the individual core expectations at any date. In particular we did NOT identify the mutually nonorthogonal \(w_\sigma\)'s with orthogonal charge coordinates.

For lists choose \(\varepsilon>0\) in (3) so \(r^2\varepsilon<c_*/8\). On each edge tensor (3) with the full spectator identity, after the fixed leg permutation. All choices of \(b\) can be decreased to meet both (3) and \(b<1\). Combining (8), (10) and the \(r^2\) list means gives for a unit vector in \(G^\perp\) an upper bound on the mean of \(P_j\):
\[
 (1+O_r(4a^2+o(1)))\left(1-c_*+(r!-1)(4a^2+o(1))+r^2\varepsilon\right).
\]
Choose \(a>0\) sufficiently small for this to be at most \(1-c_*/2\) eventually (one may decrease \(c_*\) harmlessly). Every \(P_j\) contains each \(w_\sigma\) by (1), and \(V w_\sigma=w_\sigma\), so the averaged exterior vanishes identically on \(G\). This proves (2) as an operator inequality. The fixed-list nearphase consequence follows by \(\|V^jv-z^jv\|\le j\|(V-z)v\|\) and the direct-sum triangle on the first \(L\) dates.

One may allow even \(d=0\) in the cylinders if one restricts initial vectors to \(\bigcap_e\ker P^e_{\{0\}}\), a true reducing sector: every scalar-edge expectation then vanishes at all dates and the same projection-spanning bound applies. On the larger \(G^\perp\) this extension is generally *false* when \(r\ge2\), because a partial Bell contraction on one edge and a traceless remaining factor need not be a full permutation invariant. The proved regime is a sufficiently small fixed multiple of the Planck radius; it is not every fixed multiple, macroscopic relative pair neighborhoods, a total-charge aperture or a statement that all classical unpaired joint trajectories mix.

**Direct sources.** 55564971 §1 for the true fixed-iterate high-source chord control (TRACE1177 and actual comb envelope); TRACE2484/2498 actual single-character cubic HS derivation; TRACE2526 exact 1199cc10 (1),(3)–(6). The finite Bell recoupling, projection-span lemma, moderate Fourier cap, small-low-disk occupation and simultaneous pairing argument are proved above. No new external scientific contract. This geometric exclusion applies inside the *closed physical dynamics* before measuring, but does not by itself solve the full signed unweighted Heisenberg-time BGS/Sine problem.
