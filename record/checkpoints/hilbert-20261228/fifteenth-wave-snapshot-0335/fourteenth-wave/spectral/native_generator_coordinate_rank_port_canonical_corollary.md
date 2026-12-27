# Native fixed generator-coordinate rank-port corollary of TRACE1380

Keep the exact native U_N at the literal coupling, and select independent uniformly random **rank-r coordinate ports in the fixed exact generator eigenbasis**, where r is fixed (1≤r<N); take independent uniform unit phases at these ports. This is the coordinate ensemble in native_weak_rank_port_anneal_exact_retention.md §2, now specialized to the actual maintained generator diagonal projection D. Its deterministic averaged adjoint channel is F(α)=(D+α(I−D))Q for Q=Ad U_N and α=1−2r(N−r)/(N(N−1)); exact independence yields E|Tr Y_m|²=Tr F(α)^m. Unlike the preceding arbitrary varying-basis rank estimate, the actual quantitative Abel comparison TRACE1380 (native_quantitative_all_clock_energy_diagonal_arc_escape_logarithmic_marker_rate.md, formula labelled eq:quantitative-abel-dephasing-comparison) applies:
\[
 \left|N^{-2}\sum_m w(m/N)
       \left[\mathbb E|\operatorname{Tr}Y_m|^2
                     -\alpha^m|\operatorname{Tr}U_N^m|^2\right]\right|
 \leq C_w(1-\alpha+1/\log N). 
\]
Thus rank one at every date gives an O(1/log N) additive comparison with known order-one attenuation on the physical Heisenberg band, much sharper than the generic basis error O(1).

Moreover for fixed r, replace w(x) by the nonnegative compensated family \(v_N(x)=w(x)\alpha^{-Nx}\), with the same fixed compact support. The TRACE1380 proof bounds its coefficient kernel by a constant depending on the sup norm and the total variation of the distributional second derivative of x v_N(x); these remain bounded uniformly in N for fixed r, since -N log α is bounded and w is the fixed piecewise quadratic compact test. Consequently
\[
 N^{-2}\sum_m w(m/N)\alpha^{-m}\mathbb E|\operatorname{Tr}Y_m|^2
                  =V_N+O_{w,r}(1/\log N).
\]
This is simply the physically explicit coordinate-port interpretation of the maintained actual dephasing comparison, not a new mixing estimate. It does not evaluate the auxiliary mean, and compared to independent isotropic Haar ports the eigenbasis and averaging mechanism are different. No arbitrary evolving coordinate basis, rapidly growing rank, unmarked limit or Haar law inferred.
