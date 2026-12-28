# Collective signed cancellation at a total half-dimensional order over a real logarithmic Heisenberg-clock block

Use the exact original multiclock matched-multiplicity and complete signed variation distribution of 04401997 and d7573030. In particular k distinct actual clocks m_i in one interval of length ℓ=floor(log N/(2P)) within (N,2N), r_i≥1, R=Σ r_i, k log(2+R)=o(N), A_i=m_i(1+O(e^-cN)), x_i=|Tr U_N^{m_i}|²/A_i. Let
\[
 D_{\mathbf q,h}=\frac{C_{\mathbf r-\mathbf q,h}}{\prod_i r_i! A_i^{r_i}},\qquad
 \mathcal V=\sum_{\mathbf q,h}|D_{\mathbf q,h}|,\qquad
 \mathcal R=\sum_{\mathbf q,h}D_{\mathbf q,h}=\prod_i\frac{x_i^{r_i}}{r_i!}.
\]
These are complete actual signed strata and their algebraic total, not path moduli. Write m_*=min_i m_i.

**Theorem.** For every fixed δ>0 there exists c_δ>0 such that, if
\[
                      R\ge(1/2+\delta)N^2/m_* ,                       \tag{1}
\]
then at **every** such true block and arbitrary allocation of its degrees,
\[
                    0\le \mathcal R/\mathcal V\le e^{-c_\delta R}.   \tag{2}
\]
In particular one may spread a total order comparable to N over an entire logarithmic block, with each individual order only of size N/log N. This is unconditional in the values of the actual pinned traces and does not require the density-one restriction of the single-clock sublinear theorem. It does not evaluate any fixed-order trace statistic.

**Proof.** From the genuine consecutive-clock HS Gram bound TRACE632 C4 (as already proved in 04401997), using A_i≥(1-o(1))m_*,
\[
                  \sum_i x_i\le(1+o(1))N^2/m_* .
\]
Select fixed θ with (1/2+δ)^(-1)<θ<2. Let G={i:x_i/r_i≤θ}. Positivity of x_i and (1) imply
\[
      \sum_{i\notin G}r_i\le \theta^{-1}\sum_i x_i
         \le [\theta(1/2+\delta)]^{-1}(1+o(1))R .
\]
Therefore Σ_{i∈G}r_i≥γ_δ R for some fixed γ_δ>0. Since k≤ℓ=O(log N) and R≳N, choose M_N→∞ slowly with k M_N=o(R), for example M_N=floor √(N/log(2N)). Discard i with r_i<M_N; the remaining good clocks G' still have Σ_{i∈G'} r_i≥γ_δ R/2.

Define the scalar diagonal-symbol absolute variation H_r(x)=Σ_q binom(r,q)|V_q(x)|. The scalar Laguerre part of the proof of 36f06f92 (weighted oscillation and saddle phase diagram) derives **without any native clock input** that for every sequence r→∞, x/r→ξ∈[0,θ], r^-1 log H_r(x)→log2+ξ/2. Meanwhile the exact algebraic residual of the diagonal symbol is x^r/r!, with log-rate 1+log ξ for ξ>0 and −∞ for ξ=0. The gap log2+ξ/2−1−log ξ is strictly positive on (0,θ], with positive minimum at θ. A compact-subsequence argument gives c_θ>0 and r_θ such that **uniformly** for r≥r_θ and 0≤x/r≤θ,
\[
                   \frac{x^r/r!}{H_r(x)}\le e^{-c_\theta r}.
\]
At x=0 the numerator is zero, and for all r,x≥0 the ratio is ≤1 by the exact diagonal polynomial identity and triangle inequality. These are scalar deterministic inequalities; we are not applying a native asymptotic result uniformly without inspecting its proof.

By d7573030, \(\mathcal V=(1+O(e^{-cN}))\prod_i H_{r_i}(x_i)\), a **relative** estimate even for extreme size of R. The algebraic residual \(\mathcal R\) is the exactly factored actual product of traces, not a coefficient approximation. Thus for large N
\[
 \frac{\mathcal R}{\mathcal V}
 \le (1+O(e^{-cN}))\prod_i\frac{x_i^{r_i}/r_i!}{H_{r_i}(x_i)}
 \le (1+O(e^{-cN}))\exp[-c_\theta\sum_{i\in G'}r_i]
 \le e^{-c_\delta R}.
\]
No additive coefficient error has been compared with the vastly smaller e^{-cR}; the exact residual and relative denominator are the reason this also holds for superlinear R. This proves (2). In ordinary units positive and negative signed variation masses differ by the exact total and hence their ratio is 1+O(e^{-c_δ R}).

**Scope.** The conclusion concerns the high-order signed sector organization of the original fixed U_N across several genuine Heisenberg clocks. Asking for independent eigenangle correlations, the actual microscopic two-point limit or the original −4/3 value still requires an independent breakthrough. The result gives no stochastic independence across the fixed-clock trace magnitudes, and the threshold 1/2 is sufficient, not asserted necessary for every physical block.
