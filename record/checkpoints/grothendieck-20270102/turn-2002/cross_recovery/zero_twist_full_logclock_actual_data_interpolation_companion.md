# Extending the actual-data arithmetic comparison to a genuine logarithmic clock prefix

Companion to dab97166b91b5668c636ef10539cd764e1ca93e5af6a46071bda6f088747f018 and 4ee437f5257fe63ac82595d6484183458f9da8b05924a17fa6759d20a897cab3. Retain the actual input spectral interval discrepancy Delta_N<=C/log N, exact bare cat U_N^0 and literal algebraic coupling tau. The comparison can preserve all actual trace data through **L_N=floor(kappa log N)** for a sufficiently small fixed kappa>0, to arbitrary fixed inverse-power precision simultaneously, while retaining the same macro discrepancy rate, operator proximity to bare, qualitative algebraic exponential-polynomial nonattainment, and arbitrary prescribed finite canonical limit (8/3)c². It does not preserve the fixed nonlinear Hamiltonian or all-character W6 restrictions.

Use the same comparison bulk density rho_N=(N/M) V_L*(mu_N-sigma_N) with de la Vallee Poussin kernel V_L=2 F_(2L)-F_L and cluster mass r/N=O(N^-1/2). Instead of a crude sum of the low Fourier coefficients, use the sharper uniform density estimate

    ||rho_N-1||inf <= C' [ L Delta_N + L r/N ].

Indeed periodic Stieltjes integration by parts of the signed measure mu_N-u against V_L gives ||V_L*(mu_N-u)||inf <= Delta_N ||V_L'||_1, with the harmless normalization convention on angular length. The explicit normalized Fejer kernel F_L(theta)=sin²(L theta/2)/(L sin²(theta/2)) satisfies ||F_L'||_1<=C L. To check this, for |theta|<=1/L use its finite Fourier series and sum |m| to obtain O(L²) pointwise derivative. For 1/L<=|theta|<=pi, differentiate the displayed sine quotient and use |sin(theta/2)|>=c|theta|, giving O(theta^-2+L^-1 |theta|^-3). Integrating the two regions gives O(L). Thus the same derivative bound holds for V_L. Also ||V_L||inf=O(L), and the cluster's contribution after subtracting its constant mass is O(L r/N). This proves the claimed density estimate.

Choose kappa>0 so that C'C kappa is less than 1/64. For large N this ensures ||rho_N-1||inf<=1/32 and hence strict positivity. The same coefficient-support, bounded individual coefficient, and differentiation bounds give polylogarithmic norms at every fixed derivative order, so the bulk inverse CDF f and all its fixed derivatives have polylogarithmic bounds. The bulk quantile trapezoid rule in the primary source matches the actual traces through this entire logarithmic prefix to arbitrary inverse powers, since m<=L is logarithmic.

On the canonical band, M/N->1 and 1-1/32<=rho_N<=1+1/32 force every adjacent turn increment m(f(u+1/M)-f(u))/(2pi) inside [1.1,1.9] for sufficiently large N. The cyclic finite telescoping identity of the primary source therefore gives

    |p_m^bulk| <= C (m/M) ||f''||_1 <= (log N)^C'' = o(sqrt N)

uniformly over the full canonical band, even though rho_N' need not be uniformly bounded. The tiny cluster still contributes r+o(1), so the canonical limit remains (8/3)c². The arc discrepancy argument using ||V_L||_1<=3 is unchanged, and the exact bare algebraic commuting-generator construction is also unchanged.

At this fixed positive logarithmic fraction the weak local law need not equal a unit clock: rho_N need not converge to one uniformly. Nevertheless the bulk has uniformly bounded-below unfolded consecutive gaps, because f'=2pi/rho_N and M/N->1. A fixed microscopic observation centered at a uniform root sees the exceptional cluster with probability tending to zero. Consequently any subsequential weak law is supported on configurations with a fixed positive minimum gap (for example 1/2). This rules out Sine2, whose two-point intensity 1-(sin(pi x)/(pi x))² is strictly positive for every sufficiently small nonzero x; an open bounded local event containing a pair at separation below 1/2 has positive probability for Sine2. If instead L=o(log N) (e.g. floor(log N/loglog N)), the improved density estimate gives uniform rho_N->1, restoring the exact unit shifted-clock weak law of the primary source.

This is a deterministic information frontier through a genuine logarithmic trace prefix of the actual native data. It does not provide any new bound on the literal long-clock signed residual.
