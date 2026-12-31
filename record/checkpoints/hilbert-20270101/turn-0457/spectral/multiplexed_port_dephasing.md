# Stable multiport tomography, then subpower-length programmable basis dephasing

This is a finite consequence of the actual all-base complex tangent gap in `uniform_tangent_tomography.md` (cd10dafc…), not a new random-matrix assumption. Throughout the Hilbert space on unknown A has norm ||A||²_{2,N}=tr_N A*A, and the unknown scalar component is invisible. Choose any s orthonormal ports v₁,…,v_s fixed before drawing w, 1≤s≤N. At a fixed actual base use the same genuine winding-control word on all ports. Define the rms response by

    ||T_w^{(s)} A||² = s^-1 Σ_j ||(I−v_jv_j*)w*Aw v_j||².

The native all-port lower bound gives E (T_w^{(s)})*T_w^{(s)} ≥κ_N I and the upper expectation ≤(1+o(1))I. Deterministically

    0≤(T_w^{(s)})*T_w^{(s)}≤(N/s) I,

because the total squared column norm on the s orthogonal input vectors is at most the ordinary Frobenius norm squared of A, unchanged by conjugation. Thus the same independent positive-matrix Chernoff calculation as in the one-port proof now costs N/s rather than N. For any fixed δ>0, m≥C_δ (N/s) log(2N)/κ_N independently drawn genuine words give, with probability ≥1−N^-δ, the simultaneous two-sided empirical frame bounds κ_N/2 and 3 for all traceless complex A. A common list works for any prescribed polynomial set of bases and port configurations by a union bound, without assuming independent outputs within a configuration. Each word supplies at most s(N−1) complex amplitudes, so exact injectivity implies ms≥N+1. The setting-port budget is therefore optimal in its N-exponent, uniformly for all s, including s=N. More generally, for a prescribed weighted collection with density γ₀=Σ_j π_j v_jv_j*, the deterministic op cap is N||γ₀||op; the same proof gives a stable sample cost C_δ N||γ₀||op log(2N)/κ_N.

For a complete orthonormal basis B (s=N), its normalized total responses have the exact physical reading

    ||T_w^{(N)} A||² = ||A−D_{wB}A||²_{2,N},

where D_{wB} is the trace-preserving dephasing channel (orthogonal projection in matrix Hilbert space) into the diagonal algebra of the true rotated basis wB. Therefore only m=O(log N/κ_N)=N^o genuine settings suffice, with the same probability, for the empirical averaged dephasing Φ_B=m^-1Σ_i D_{w_i B} to obey

    ||Φ_B−Δ||_{2→2} ≤ 1−κ_N/2.

Indeed Φ_B is positive selfadjoint as a Hilbert-space operator and fixes scalars; I−Φ_B has the proved Rayleigh floor. Independently reusing these same settings in a *programmed nonselective measurement* realizes the exact averaged channel Φ_B^k. For k≥C_D log(2N)/κ_N its diamond distance to Δ is O(N^-D) by contraction and ||·||diamond≤N||·||_{2→2}. The setting family and repeated measurements are a controllable procedure, not present in the original deterministic coherent trace. One unperturbed reference basis used without rotating has every diagonal observable in its kernel. No universal Frobenius-small-to-op stability of arbitrary approximate block factors is asserted.
