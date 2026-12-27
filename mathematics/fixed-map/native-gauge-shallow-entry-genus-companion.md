# Cumulative gauge strengthens the shallow-permutation entry and individual-genus corridor

**Companion to BGS-TRACE-1789.** Exact substitution of independently audited stronger harmonic-specific gauge rate into Bell filtration and entry relative-genus theorem; shallow depth/genus budget distinct from full all-permutation.

Separate exact scope corollary; the original proofs are unchanged. Combine `native-harmonic-shallow-entry-genus-corridor.md` SHA256 `8224badca148137baeda2da14fd0d5d0dba9b3bfd00e3db98235384c18baa312` and `heisenberg-harmonic-commutator-gauge-corridor.md` SHA256 `500fe11039be45daa18c45b0777322fd8dcd9d61781ddf8f4553535729d906d3`. Use the same literal native compatible endpoint law, real triangular weak β, N=41^n, X=Nβ², ordinary balanced mixed tensors; no strength fixed in physical τ and no deterministic pin conclusion.

Suppose
\[
 X\to\infty,\qquad \frac XN r^2 M_N(H_N)\to0,\qquad
 H_N=\sqrt N\max(r^2,r(1+n)^2),
\]
where \(M_N(L)=L^{4/5}+(1+n)^2\sqrt N+N^{1/4}L^{1/2}+(1+n)^{1/4}L^{3/4}\). The source's exact harmonic rate is \(C\exp[-c\beta^2d(m-1)]\) at every harmonic degree \(1\le d\le r\), with Haar zero there; in particular this is exactly the dynamical input to the audited Bell-filtration source, §§2–4. That filtration and its Casimir projection argument depend only on the group representation, not the strength corridor. The same-matrix partial insertion polar isometries therefore prove, with its notation and all four separately distinct index tuples unchanged, uniformly in compatible h and m≥aN,
\[
 |w_F-w_{F,H}|\le C_a\sum_{d=1}^r
 \sqrt{\binom{M_a}{r-d}\binom{M_b}{r-d}}
 N^{-(r-d)}e^{-c_aXd}.
\]
The matched-index bound and adjacent-genus relative residual are exactly the original (3),(4) with stronger gauge hypotheses. Under the gauge premise r=o(N^{1/6}), hence x_N=C_W r³/N²→0, and the same known adjacent-genus positive-tail correction applies. If \((K_N+G_N+1)\log N=o(X)\), uniformly for |π|≤K_N, G≤G_N and nonzero p_G, the individually normalized residual converges to one. The disjoint index case remains exp(−c_a Xr). No relative assertion for arbitrary signed combinations or whole all-permutation norm follows from this shallow-entry estimate.

Explicit range: for r=⌊N^γ⌋ with 0<γ<1/6, choose X=N^u and strictly positive u satisfying
\[
 u+\tfrac{18}{5}\gamma<\tfrac35,\quad
 u+2\gamma<\tfrac12,\quad u+3\gamma<\tfrac12,\quad
 u+\tfrac72\gamma<\tfrac58.
\]
Such u exists for every γ<1/6 by strict inequalities at u=0. This is precisely the four gauge envelope terms (with fixed powers of log N), because H_N=√N r² eventually. Taking K_N,G_N≤N^δ with 0≤δ<u meets the relative condition, even when u<γ. At X=(log N)^2 the same gauge premise holds for every γ<1/6 and fixed shallow lengths/genus, or any K_N+G_N=o(log N). No simultaneous all-permutation genus γ<1/6 is asserted: for K_N,G_N comparable to r the required X≫r log N returns the stronger gauge joint degree/genus γ<1/8 corridor. No full ordinary trace-norm vanishing, fixed τ Heisenberg scalar, or unaveraged pin law is inferred. This corollary adds only direct substitution and rational exponent gates already present in the two original audited inputs and `HarmonicGaugeFinite.lean` / `HarmonicShallowEntryFinite.lean`; no duplicate proof of the analytic core or imported new source.
