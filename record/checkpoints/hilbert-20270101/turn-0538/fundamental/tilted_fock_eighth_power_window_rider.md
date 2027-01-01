# The tilted-Fock true heat comparison holds at every exponent below one eighth

This is a sharper parameter choice for **one** combined result, not a second registry claim for the same conclusion. Keep all notation, actual finite heat, one output angle, and source classes of `../signed/tilted_fock_cut_join_controls_full_unitary_heat_at_power_times.md` SHA `83a5884c7fe3070be337623465cfc00b2747db3b17ba7689d769f4fd7082205a`, together with the underlying repeated column proof `../root/mesoscopic_every_source_projective_heat_comparison.md` SHA `3f5a74202b467a1818b632964eb25d0ad344654f0606657ef22d12afe12c8df3`. Both true complete-law absolute L¹ likelihood comparison on bounded whitened fourth energy and the arbitrary-source projective TV comparison against Haar or the equally heated clock hold uniformly for N^{-ε}≤t≤T whenever 0<ε<1/8. This does not claim optimality of 1/8 or permit equality.

Write σ=min(1,t), L=log N, and keep K=floor(L⁴/σ²), H=ceil(L²/σ), R=ceil(L/σ), Dmax=NL⁵/σ². The sharper proof needs just two changes.

1. Choose a fixed κ>0 with 2κ+4ε<1/2 and put η=(1/4−κ)t in the Cauchy elementary determinant bound. One may require κ<1/8. With j₀=ceil(2L/t), below j₀ sum M^{1/4}exp[(1/4+κ)tj]/sqrt j; above j₀ sum N exp[−(1/4−κ)tj]/j. Dropping the elementary denominators gives
```
 S_N=Σ e^{-ηj}|p_j|/j ≤ C_{M,T,κ} N^{1/2+2κ}/σ,    |e_h| ≤ exp(ηh+S_N).
```
The squared characters pay 2η per deleted box. Each chosen whole column ℓ has true linear Casimir cost ≥tℓ/2, leaving at least 2κtℓ after payment. For the other deletions each nontall horizontal box still leaves (1−2δ−1/2+2κ)t>0, take δ=1/32, and tall exceptional boxes cost at most t/2 each. Up to Dmax there are O(L⁵/σ²) surgeries and O(L¹⁰/σ⁴) exceptional horizontal boxes. The logarithm of the cumulative Cauchy cost is O(N^{1/2+2κ}L⁵/σ³)=o(Nt) by 1/2+2κ+4ε<1. The log branch count is O(sqrt(N)L⁸/σ³)=o(Nt) since 4ε<1/2. The residual short-shape diagonal penalty N^{4δ}/σ=o(Nt), and the exceptional cost t L¹⁰/σ⁴=o(Nt), both with room. The thus retained positive multiple of tδN gives exponential suppression. Large-D and low-height bounds elsewhere are unchanged; in particular 4δ+2ε<1. No macroscopic term is estimated by L¹ absolute Schur coefficients here.

2. In the planted L¹ estimate (3) of the signed source, *retain* both the physical t^r in the Taylor multiplier and r!≥(r/e)^r. For 1≤r≤R this yields
```
 (t/(2N))^r ||B_K^r F||₁/r!
       ≤ [C_{M,T} t K^{7/2} σ^{-3/2} sqrt(R+1)/N]^r
       ≤ [N^{-1+8ε+o(1)}]^r.
```
Indeed t≤max(T,1)σ, K=O(L⁴/σ²), R=O(L/σ); the net σ power is 1−7−3/2−1/2=−8. The sum tends to zero. The same convergent geometric sum handles the additional generator Q_K in the dependent determinant-angle shift at additive prefactor O(K²σ^{-1}(R+1))=N^{6ε+o(1)}=o(N). Stationary multiplier Taylor remainder uses b=O_T((K+H)²/N)=N^{-1+4ε+o(1)}=o(1). The degree/charge derivative tails retain their exp(−cL³/σ) cutoff slack against O(L²/σ) logarithmic cost, as in the signed proof. Growing Haar–Gaussian on K≤N^{1/4} still holds for ε<1/8, and hypercontractive/stable-moment exceptional loss exp(O(K)) is negligible compared with exp(−c sqrt N). The L¹ tiny-angle estimate integrates the absolute derivative over a deterministic arc bigger than the realized random shift; no false independence is required.

Finally the divergent-energy genuine radial couplings from the signed source require 9ε/4<1/2 and 4ε<1, both weaker than ε<1/8; the first-crossing drift remains o(sqrt σ) since J=O(L/σ) and at most N^{1/4}+O(sqrt J L²) enters those earlier modes. In using a moving radial or modulus clock statistic, apply the *same direct Euclidean coupling* also to the true clock (all its initial modes through 2J<N vanish), not just an abstract two-sided equivalence of experiments. This completes the stated improvement at every fixed strict exponent. None of these estimates compares two arbitrary escaping sources with one another; the one-cut counterexample shows that such a broader claim would be false even at fixed time.
