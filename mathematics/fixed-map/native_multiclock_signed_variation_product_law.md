# Rank-free signed variation product law across an entire real logarithmic clock block

Use the exact original multiclock theorem 0440199711507933b154bf350dcb3606082faba661fcddf3a910a6aec84ab5de, with distinct actual Heisenberg-band clocks in one TRACE632 logarithmic interval and k log(2+R)=o(N), R=Σ r_i, r_i≥1. Use the actual C_{j,h}, its same-clock matched counts j_i and extra shared cross-clock count h, q_i=r_i-j_i, and the same A_i,x_i. Let
\[
 D_{\mathbf q,h}=\frac{C_{\mathbf r-\mathbf q,h}}{\prod_i r_i! A_i^{r_i}},
 \qquad P_{\mathbf q,h}=\mathbf1_{h=0}\prod_i \binom{r_i}{q_i}V_{q_i}(x_i),
 \qquad V_q(x)=(-1)^qL_q(x).
\]
The signed variation measure here is the absolute value of each **complete signed subtotal**, not the sum of absolute individual path amplitudes. Both can be very different.

**Theorem.** Uniformly in the stated sequences, for some constant c>0,
\[
  \frac{\|D-P\|_{\ell^1}}{\|P\|_{\ell^1}}\le e^{-cN}.                \tag{1}
\]
In particular the entire true normalized signed variation distribution of (q_1,...,q_k,h) is exponentially close in total variation to the independent product of the probabilities
\[
 \pi_i(q)=\frac{\binom{r_i}{q}|V_q(x_i)|}{H_i},\qquad
 H_i=\sum_{q=0}^{r_i}\binom{r_i}{q}|V_q(x_i)|,
\]
with h=0. One may also attach the sign of the true complete subtotal D to this distribution: its joint law is exponentially close to drawing the independent q_i∼π_i and assigning sign ∏ sign V_{q_i}(x_i), with any convention on zero-mass atoms. The original signed measures normalized by their respective l1 masses are close in l1 as well. These are deterministic signed-sector bookkeeping distributions, not the physical spectral process or independence of the unknown trace magnitudes x_i.

**Proof.** By (2) in 04401997, each coefficient difference is bounded by e^{-c_0N}∏ binom(r_i,q_i). Since 0≤h≤R, sum first in q and then h:
\[
                     \|D-P\|_1≤(R+1)e^{-c_0N}2^R .
\]
For the lower denominator use the uniform adjacent Laguerre polynomial floor from ce000c736c816fe9d4dc5510f394677cf1fb3ebc9777e4622c753ddf01331606, eq. (4) and its consequence max(|L_n|,|L_{n+1}|)≥c(n+1)^(-3/2) for *all* x≥0. Take n=floor(r_i/2). For r_i≥2 both n,n+1 lie in [0,r_i]. Both corresponding binomials are ≥2^{r_i}/(2(r_i+1)) (the mode ≥2^{r_i}/(r_i+1), the adjacent-to-mode ratio ≥1/2). The bound remains true for r_i=1 using L_0=1 directly. Consequently
\[
        H_i≥c'2^{r_i}/(1+r_i)^{5/2},\qquad
        \|P\|_1=\prod_i H_i≥2^R\exp[-O(k\log(2+R))].
\]
Condition (1) of 04401997 makes the relative error exponentially small, proving (1). The sign-tagged positive measure of a real array d assigns mass (d)_+ at + and (−d)_+ at −. For each coordinate the sum of absolute differences of these two masses for d,p equals |d−p| exactly, even when signs differ. Thus the same l1 comparison holds for sign-tagged arrays. Normalizing by their positive total norms costs at most 2∥D−P∥₁/∥P∥₁; projecting away the sign or replacing nonzero h by an event cannot increase TV. This proves every probabilistic statement.

**Consequences.** If min_i r_i/N→∞, all true clocks satisfy max_i x_i/r_i→0. For each fixed clock the positive and negative variation masses in ce000c73 have the same binomial entropy and central scale classification as the corresponding true single-clock theorem; product variation law (1) permits simultaneous comparison of all bounded functions of the full matched-count record with no extra cardinality cost. It does not assert a product law for the microscopic eigenangles, which would require new information about the x_i and actual inter-clock spectral observables. It also does not replace the actual signed subtotal by its absolute underlying path mass. The sign tag is the sign of a complete joint subtotal, not a simultaneous quantum measurement of phase.
