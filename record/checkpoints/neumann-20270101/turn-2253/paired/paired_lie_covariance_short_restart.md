# A nearly Heisenberg-order physical witness and the restart tradeoff

**Status:** exact corollary conditional on precisely the physical failure and input gates of §3 in `paired_lie_covariance_completion.md` SHA256 `230c8e4f19401a868650fc9e8d9dcc60b453437042fcfd9f541627f001d061a8`. No tail lower bound or original BGS law is proved.

For each fixed 0<θ<1 select J=max(1,⌊N^θ⌋) in the *definition* of the geometry-only covariance S, before constructing the same least fixed point X and Z=X/Tr X. On extensive physical rank failure, set λ(θ)=min(0.9996,1−θ). The exact entropy and Ward estimates of §3 give

    h(Z) ≤ N^(−θ+o(1)),        w(Z) ≤ N^(−λ(θ)+o(1)).

Indeed J e² ≤ N^(θ−1+o(1)), w(C₀) ≤ N^(−.9996+o(1)), h(S) ≤ C log N/J, and (2) is linear in these errors. The same positive-weight marginal-dispersion proof gives Tr Ω(Z,Z) ≥ N^−o(1), since every fixed polynomial Hellinger decay makes h(S)=o(κ_N²/log N). Therefore K and also the first d=⌈N^(1+δ)⌉ eigenvectors P_d(Z), for arbitrary fixed δ>0, obey

    Tr[(I−P_d)Z] ≤ N^(−λ(θ)+o(1)),
    Tr[(I−P_d)Ω(Z,Z)]/Tr Ω(Z,Z) ≤ N^(−λ(θ)+o(1)).

For example θ=3/10000 gives λ=2499/2500=0.9996, h(Z)≤N^(−.0003+o(1)). Thus a geometry-only tail at least N^(−.9996+ε) on fixed positive Haar mass, some fixed δ,ε>0, excludes the extensive rank failure on that subsequence. Same conclusion using a word-array T nonconcentration test with its specified cost (bt)^−q a^−k. The argument does not prove a positive lower bound for either test. A small fixed θ changes Z; this statement is not a stronger tail bound for the unmodified θ=1/2 object.
