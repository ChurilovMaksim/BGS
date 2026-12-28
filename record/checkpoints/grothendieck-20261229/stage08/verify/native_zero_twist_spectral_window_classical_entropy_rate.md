# A fixed physical instrument recovers the classical entropy rate inside shrinking Floquet windows

Let all hypotheses of the genuine one-body zero-twist instrument theorem
2d4da90de31bf0157291092ca26fc446faaddb8af5b7148cd62105dc511217e0 hold.
In place of its power-refining coarse observation grid, fix one sufficiently
large integer q and a single translate of the q by q grid on the structural
charge torus; do not change it with N. The corresponding actual physical
POVM is the true Gaussian anti-Wick quantization of the h-preimages of
these fixed measurable sets; at every date use the Lüders instrument.
The translate can be chosen from a set of full Lebesgue measure, once
for the whole exponential tower N=41^n. Choose the grid diameter smaller
than a fixed expansive scale for the hyperbolic toral L.

Let s_N=|I_N| be the normalized length of an arbitrary zero-twist
Floquet eigenphase arc I_N satisfying s_N log N→∞, and prepare
ρ_N=Q_{I_N}(U_N)/Tr Q_{I_N}(U_N), including all degeneracies. Full
tracial input corresponds to the full circle. For a schedule of r
observations among the signed dates allowed in 2d4da90d, the entire
reduced **coherent quantum record state** Ω for this preparation is at
half trace distance at most
$$ C rN^{-\nu}/\sqrt{s_N}
       +C/(s_N\log N)+O(N^{-\nu}) $$
from the diagonal state consisting of the classical record law of a
single continuous physical-area point x following h(F^s x), uniformly
in arc center and (possibly adaptive) schedule. As in 2d4da90d one
may decrease ν>0. The comparison before the spectral-to-area weight
change has the much smaller inverse-power error
C r N^-ν/sqrt(s_N), which will matter for entropy increments.

In particular let m=m_N→∞ be any integers with m≤(a/8)log_λ N in the
one-body theorem. Use the fixed consecutive schedule with record states
Ω_m at times 0,…,m−1 and Ω_{m+1} with the next reading also made.
For Shannon entropy H of the actually measured cell symbols X_s and
von Neumann entropy S of the coherent reduced record matrices (natural
logarithms), one has
$$
 H(X_m\mid X_0,\ldots,X_{m-1})\longrightarrow h_{\rm area}(F),
 \qquad S(\Omega_{m+1})-S(\Omega_m)\longrightarrow h_{\rm area}(F).
$$
The entropy on the right is the Kolmogorov–Sinai invariant of the
classical nonlinear physical map with its invariant area measure,
or equivalently of (L,ν_h) with ν_h=h_*area. These are limits for the
specified instrument in a joint large-dimension/large-time regime,
not the infinite-time entropy at fixed finite N, an entropy rate for
one individual eigenvector, or a full BGS result.

**Fix one apparatus and verify conditional classicality.** The proof of
2d4da90d applies unchanged to the fixed coarse mesh w=1/q. At each N,
the expected bad fine-cell weight over grid shift is at most an inverse
power, even after the whole O(log N) time union. Markov at its square
root and summability on 41^n show that for almost every fixed translate
this bad weight is inverse power for all sufficiently large n (elementary
first Borel–Cantelli). Such a choice can also avoid atoms on grid
boundaries of ν_h. Take the good fine projectors R_j and their combined
remainder R_* from that argument. The full physical tracial half-trace
of R_* is O(N^-ν) in the sense Tr R_*/N=O(N^-ν).
For y_N=Tr Q_{I_N}/N, 0a5d61a4 gives |y_N−s_N|≤C/log N; hence
y_N≥s_N/2 eventually. For the good fine projected weights p_j=Tr R_j/N,
the direct compressed arc inequality gives
$$|\mathrm{Tr}(\rho_N R_j)-p_j|
    \le p_j\,(C/\log N+|y_N-s_N|)/y_N.$$
The remainder weight ≤tr R_*/y_N. Hence the normalized sector's hidden
fine-label law is within O(1/(s_N log N)) in total variation of the
tracial one. The latter is already within O(N^-ν) at the level of all
potential coarse records from a uniform continuous point, by 2d4da90d.
These bounds create no product factor in the number of records.

The physical marginal of ρ_N is bounded by I/(Ny_N) relative to tracial
input. The normalized-HS history telescoping estimate of 2d4da90d thus
bounds the purified vector-norm error by C r N^-ν/sqrt(s_N).
Partial trace contracts trace distance. For **any** input the ideal
coherent record state is exactly diagonal: its (H,H′) entry is
Tr(F_H ρ_N F_H′), zero at H≠H′ by orthogonality and cyclicity. Therefore
the actual record is within the stated inverse-power trace distance of
the **diagonal hidden law for this actual spectral preparation**, before
changing its weights to the continuous-area classical law. The states
Ω_m are precisely ordinary reduced quantum history Gram matrices
with those physical Kraus operators; their measured records are their
diagonals. No independence of consecutive observations has been used.

**Entropy bounds at the correct dimension price.** Write Q=q². First
compare the two coherent record entropies for lengths i=m,m+1 against
the respective diagonal hidden *spectral* laws. The elementary finite
entropy continuity estimate at trace distance d0 gives an error at
most d0·i log Q+h_2(d0) in each entropy (or zero for identical laws).
For a primary reference see K.M.R. Audenaert, *A sharp continuity
estimate for the von Neumann entropy*, arXiv:quant-ph/0610146, Thm. 1,
changing to nats. The distance here is O((m+1)N^-ν/sqrt(s_N)),
so even with the whole dimension price both errors are o(1). The
same comparison holds for measured Shannon entropy after dephasing.
Thus each target increment equals, up to o(1), the corresponding
one-step conditional entropy of the ideal hidden spectral law, which
is a consistent classical process under this consecutive schedule.

Now compare that classical conditional entropy against the classical
area process using the potentially only o(1) distance δ_N
=O(1/(s_N log N)+N^-ν) between their total laws. Do NOT pay an
additional factor m here. For any two joint laws on (Y,Z) at TV δ
with |Y|=Q, their conditional entropies differ by at most
δ log Q+h_2(δ): split both laws into identical common mass 1−δ plus
their δ remainders; by conditioning on or forgetting this Bernoulli
mixture flag, each conditional entropy lies between its weighted
component average and that average plus h_2(δ). Apply to Y=last
symbol and Z=all previous ones. This proves an o(1) conditional
entropy error even for very slowly diverging s_N log N.

Finally, the partition is generating for L: its distinct bi-infinite
atoms cannot contain two different points by expansivity, and the
diameters of its finite two-sided cylinder atoms tend uniformly to zero
by compactness (use the closed-cell diameter strictly below the
expansive threshold). Thus its finite joins generate the Borel sigma
algebra. More explicitly any finite measurable partition can be
approximated in conditional entropy by a finite two-sided join, by
regularity and finite disjoint compact cores. The chain rule and
invariance bound the entropy rate of this arbitrary partition by that
of the generating grid plus the approximation error, proving the
generator characterization of metric entropy here. Classical stationarity
gives H(Y_m|Y_0,…,Y_{m−1}) decreasing to the generating partition
entropy rate (the block entropy rate is the Cesàro average of these
increments). Conjugacy with the invariant area system identifies its
value and proves both limits.

**Context and credit.** The logarithmic-time connection between quantum
dynamical entropy and KS entropy is not a new general principle.
F. Benatti, V. Cappellini, M. De Cock, M. Fannes and D. Vanpeteghem,
*Classical Limit of Quantum Dynamical Entropies*,
[arXiv:quant-ph/0308069v2](https://arxiv.org/abs/quant-ph/0308069),
Theorems 7.1/7.2, treat CNT/ALF entropy under their dynamical-localization
hypotheses and discuss quantized hyperbolic toral automorphisms. Here we
have derived a fixed actual nonlinear charge-instrument conclusion,
including conditional single-step limits inside uniform shrinking spectral
windows and whole-record trace distance for adaptive observations.
Those earlier theorems are cited for context, not applied as a substitute
for the genuine native localization estimates.
