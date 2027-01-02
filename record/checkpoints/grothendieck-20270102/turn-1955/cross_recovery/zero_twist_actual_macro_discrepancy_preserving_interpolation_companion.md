# Preserving the actual O(1/log N) macro discrepancy in low-trace arithmetic comparisons

Companion to dab97166b91b5668c636ef10539cd764e1ca93e5af6a46071bda6f088747f018. When the supplied low traces are those of any actual circular empirical probability mu_N with native angular interval discrepancy Delta_N=O(1/log N), one can strengthen its comparison spectrum to have **the same O(1/log N) discrepancy rate**. The target's exact bare path, algebraic-frequency properties, superpolynomial low-clock matching, arbitrary canonical limit and weak clock law all remain as in that source. This still does not preserve the fixed literal nonlinear generator or the native all-character W6 restrictions.

Use the same r=floor(c sqrt N) separated tiny cluster, M=N-r, and subprobability sigma_N=N^-1 Σ_cluster delta_eta. Let normalized Fejer kernels on the circle have Fourier coefficients F_L^(m)=(1-|m|/L)_+, so F_L>=0 and its mass is one. The de la Vallee Poussin kernel

    V_L=2 F_(2L)-F_L

has Fourier coefficient exactly one for every |m|<=L, coefficients zero for |m|>=2L, and L1 norm at most 3. Here L=floor((log N)^alpha), 0<alpha<1/3. Define the real bulk density relative to uniform angular measure by

    rho_N=(N/M) V_L*(mu_N-sigma_N).

Its integral is one. At every required positive clock m<=L,

    integral exp(i m theta) rho_N(theta) dtheta/(2pi)
      =(N/M) [p_m/N-C_m/N]=(T_{N,m}-C_m)/M.

For all retained nonzero frequencies |m|<2L, the native discrepancy gives |mu_N^(m)|<=C |m| Delta_N; sigma_N has total mass r/N. Therefore the same estimates as in the main source give

    ||rho_N-1||inf <= C(L² Delta_N+Lr/N)=o(1),
    ||rho_N'||inf <= C(L³ Delta_N+L² r/N)=o(1),

and polylog fixed derivative bounds. In particular rho_N is eventually strictly positive and admits the same smooth monotone quantile grid. While V_L itself can change sign, positivity of the actual resulting rho_N follows from this explicit near-one bound, not from positivity of that kernel.

For every circular arc I, let u denote uniform angular probability. The discrepancy is preserved because the signed kernel has bounded L1 norm:

    |(V_L*(mu_N-u))(I)|
       <= integral |V_L(y)| |mu_N(I-y)-u(I)| du(y)
       <= 3 Delta_N.

Similarly |(V_L*(sigma_N-(r/N)u))(I)|<=3r/N by positivity of the two measures of equal mass r/N. Thus the continuous bulk density has discrepancy at most

    (N/M)(3 Delta_N+3r/N).

The M-point equal-weight quantile grid of this positive density has discrepancy at most 2/M relative to that same density (including arc endpoints); adding the r-point cluster with its exact mass changes overall discrepancy by at most another r/N. Consequently the whole target measure has O(Delta_N+r/N+N^-1)=O(1/log N) discrepancy. The subsequent superpolynomial algebraic-frequency approximation changes discrepancy relative to uniform by at most O(N^(-log N)): any arc can be enlarged/shrunk by the maximum angular error at its two endpoints and the already established discrepancy bound. More precisely the resulting discrepancy is at most the pre-approximation discrepancy plus the total enlargement/shrinkage length under uniform measure, so the bound remains O(1/log N).

Apply sections 2–3 of the main source unmodified: the quantile grid matches all required low traces to arbitrary inverse powers, its canonical bulk trace is uniformly bounded because every increment avoids integer turns and has bounded total variation, and the tiny cluster realizes arbitrary canonical limit (8/3)c². The same algebraic commuting perturbation of exact U_N^0 has ||G_N||->0 and qualitative nonvanishing/transcendence at the literal tau.

This sharpened construction shows that exact same bare arithmetic, literal-coupling algebraic exponential-polynomial structure, true native O(1/log N) discrepancy and actual low traces through (log N)^alpha to superpolynomial precision, even together, cannot determine the canonical scalar plateau. It is an information barrier, not a physical counterexample or an inference about the original signed residual.
