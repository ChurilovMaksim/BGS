# Height-difference local fields: microscopic window truncation without escaped gauge or pair UI

This companion to e7e1a958 concerns inputs replaced by finite height differences of normalized local resolvent fields. It gives an actual common-origin tail bound using only the deterministic N-point total count and bounded positive fields on a compact good event, not an actual coherent current value.

For fixed positive heights s,t and z_s=e^-s/N e^-iΘ, z_t=e^-t/N e^-iΘ, let b_s(θ)=B_{z_s}(θ)/N. The exact resolvent difference formula and |z_s−z_t|≤C/N give

    |b_s(θ)−b_t(θ)| ≤ C (1+N dist(θ,Θ))^-2.

Indeed |1−z_s e^{iθ}|≥c(1/N+dist), and similarly t. The same holds for two fixed local real offsets at compact positive heights. This upper bound is dominated up to fixed constants by the normalized positive Poisson kernel at any one fixed positive height, since (1−|z|²)/(N|1−ze^{iθ}|²) is comparable to (1+N dist)^−2. For uniform common origin Θ, deterministic total count N gives

    E_Θ Σ_(dist(θ_i,Θ)>R/N) |b_s(θ_i)−b_t(θ_i)| ≤ C/(1+R),

by integrating the scalar tail for each eigenphase, with no count-rate or pair UI hypothesis. On a compact good event Ω with bounded normalized positive Poisson sums, all absolute sums of these difference fields are uniformly bounded. Therefore for any fixed q product of such difference-field inputs, and any gap weight of absolute value≤1 (including the star Gaussian χδ of e7e1a958), the averaged absolute difference between the full q-index sum and its restriction of EVERY input to the microscopic window |θ_i−Θ|≤R/N is O_q((1+R)^−1) on Ω: expand the union of missing indices, bound the other q−1 factors by their positive total sums, then use the deterministic first-moment tail bound on the omitted factor. A fixed other target product bounded on Ω may multiply this estimate unchanged. The result uses no cutoff manipulation after Fourier balancing. For fixed R and δN→∞, the star gap weight tends uniformly to 1 on this compact microscopic window, so replacing it by 1 there costs o(1) on Ω.

Applying the finite difference in every active input height of e7e1a958 cancels all explicit endpoint lower-degree terms exactly, because every lower term omits at least one active input variable. Thus these difference-field q-products have pure fixed-origin shrinking-gap localization, and the present theorem justifies genuinely compact microscopic truncations of them without an escaped imaginary Hilbert tail. It does NOT assert the same truncation for undifferenced Herglotz fields on Ω, nor any value/cancellation of the remaining compact microscopic product. Actual signed coherent response and full BGS universality remain open.
