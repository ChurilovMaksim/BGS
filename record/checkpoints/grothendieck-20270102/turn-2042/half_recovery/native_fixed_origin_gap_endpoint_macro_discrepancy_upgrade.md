# Macro-discrepancy upgrade of all-fixed-order fixed-origin gap endpoint localization

Companion to547d98c3/e7e1a958. This replaces the exponential short-trace bound in the fixed-origin endpoint proof by a deterministic uniform arc discrepancy estimate, allowing nearly inverse-log angular gap windows for the literal native spectrum. It gives the same explicit lower-degree polynomial, not a microscopic same-band bound.

Let μ_N=N^-1Σ_i δ_(θ_i) and d_N=sup_I |μ_N(I)−|I|/(2π)| for circular arcs (actual maintained d_N=O(1/log N)). For any C¹ periodic function f, integrate its derivative against a distributional cumulative error on a chosen circular cut: signed total mass zero and cumulative discrepancy≤d_N give

    |∫ f d(μ_N−haar)|≤d_N ∫_0^(2π)|f'(θ)|dθ.

For analytic Dirichlet polynomials D_k(θ)=Σ_{j=1}^k e^{ijθ}, their θ derivative satisfies ||D'_k||L¹≤C k log(k+2). Indeed the explicit geometric derivative yields pointwise min(Ck²,Ck/|sin(θ/2)|+C/|sin(θ/2)|²). Integrate dist(θ,0)≤1/k by first bound and complement by second. For radially weighted polynomials Σ_{j=1}^k r^j e^{ijθ}, Abel summation of the derivative partial sums and monotonicity of r^j gives the same bound uniformly in 0<r≤1. For negative exponent weights r^-j, the total variation and maximum are O(1) provided k≤N^γ with fixed γ<1 and r=e^-s/N at a fixed positive height. Angular rotation and bounded microscopic offsets do not change the L¹ bound. Haar mean of each nonzero endpoint power is zero, so the exact normalized endpoint errors in e7e1a958 satisfy, uniformly in the chosen origin,

    |E_{i,k}|≤C d_N |k| log(2+|k|),       0<|k|≤N^γ.

Here E_{i,k} excludes the exact zero-clock term b(k)=1_{k<0} as before. No bound on individual long short-prefix traces beyond discrepancy is assumed.

Take normalized periodic heat gap profile χδ and fixed q as in e7e1a958. Require δ→0 and

    d_N δ^-1 log(2+δ^-1) →0,
    δ² N^{2γ}/log N →∞                                           (1)

for some fixed γ<1. The second just pays the polynomial crude tail. For iid Gaussian lattice labels k_1,...,k_(q−1) with dependent k_q=−Σ, fixed moments of |k_i| log(2+|k_i|) are O_q(δ^-r log^r(2+δ^-1)) in power r: compare the normalized lattice Gaussian sums with integrals, and use |k_q|≤Σ|k_i|. Thus on any compact event Ω of bounded actual |m_i|, the finite product expansion of the shifted resolvent endpoint formulas has weighted sum error o(1) by (1), including products with several endpoint errors by Cauchy/Hölder or direct Gaussian moments. The common-origin cancellation of ∏ z_i^-k_i leaves the height factor 1+O(Σ|k_i|/N) for all |k_i|≤N^γ, which costs o(1) in the same weighted estimates. The omitted labels have Gaussian tail exp(−c_q δ² N^{2γ}), safely dominating the polynomial N^q crude normalized resolvent product; no signed trace estimate is used in this discarded far Fourier tail. This recovers exactly the fixed-origin polynomial identity (2) of e7e1a958 under the weaker width condition (1), including its explicit sign-pattern lower-degree coefficients. Original compact good-event cutoff is retained pointwise.

For actual d_N=O(1/log N), one may choose δ=(log N)^−b for any fixed b<1, or δ=(loglog N)^(1+ε)/log N for fixed ε>0. The near-band reduction is therefore stronger than the short-trace Gaussian completion condition δ^-2=o(log N). In particular all height differences still cancel the explicit endpoint polynomial lower terms exactly before applying the signed compact-event limit. This proves an actual almost inverse-log gap localization, not a microscopic cutoff at 1/N. The main coherent same-band spectral current remains open; no BGS conclusion is inferred.
