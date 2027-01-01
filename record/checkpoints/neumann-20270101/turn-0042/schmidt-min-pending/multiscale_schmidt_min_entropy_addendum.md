# The full Schmidt profile and min-entropy from the absolute Bott boundary

Binding quantitative corollary of native_multiscale_bott_schmidt_dimension.md, SHA256 3441f6b97bdcc758db950074794a98b81776cc6065f40ebc3e551948762a03c7, on the true positive 13|24 cut only. Let d0=ceil(N^(2s)), s=.0001 as there, and D=floor(N/100), for sufficiently large N. Section 1 of that source explicitly permits this D: for every 1≤d≤D the dyadic upper sqrt(N/(16d)) is ≥2, the selected a=k²/N satisfies c/max(d,d0)≤a≤1/(16d), divided-difference radius depends on dE≤c0 only, and k stays below N^(.5−s). Thus for the very same law and every rank d≤D, the *unnormalized* boundary d ε(P) is at least β min(d/d0,1), β=c N^(−2ζ)/log(2N).

For an arbitrary normalized four-slot pure ψ, let b_1≥⋯≥b_n be the eigenvalues of its physical 13 marginal (squared Schmidt coefficients), n=N², t(ψ)=E_g||(R_g−I)ψ||². In an eigenbasis put T_ij=E|<i,U_g j>|². Then every k≤D satisfies

    Σ_(i≤k) b_i ≤ max(k,d0) [ 1/(D+1) + C sqrt(t(ψ))/β ].               (A)

Indeed set TV=Σ_ij T_ij |b_i−b_j|. The one-side dilation energy from 3441 §3 and bistochastic Cauchy with sqrt(b_i)+sqrt(b_j) bound TV≤C sqrt(t(ψ)). Conversely discrete layer cake, using the *exact rank-d boundary at every threshold* and bistochasticity, gives

    TV ≥2β Σ_(d=1)^D (b_d−b_(d+1)) min(d/d0,1)
       =2β [d0^−1 Σ_(i≤d0) b_i−b_(D+1)].

The equality telescopes and is uniform even at repeated eigenvalues. Now b_(D+1)≤1/(D+1), b_j≤d0^−1Σ_(i≤d0)b_i for j>d0. This proves (A). Simply minimizing earlier fixed-D Cheeger would give a weaker largest coefficient.

In the same native subcode C of 3441 §3, t≤N^−.99. Thus its maximum single Schmidt weight on 13|24 is ≤N^(−.495+2s+2ζ+o(1))=N^(−.4948+2ζ+o(1)) for *every* unit vector. Normalized pure states there have min-entropy at least (.4948−2ζ−o(1))log N, and therefore their negativity is at least (N^(.4948−2ζ−o(1))−1)/2 from (Σ√b_i)^2≥1/max b_i. The latter is not a mixed-state negativity estimate by convexity. For the normalized code projector P_C/dim C and every product unit ray z_13⊗z_24 (entanglement within either pair allowed),

    <z,P_C z>/dim C ≤ N^(−.4948+2ζ+o(1))/dim C.

This pointwise product-observer bound extends by linearity to every separable positive trace-one test on that cut. It uses both near-maximal mean control of the actual code and the physical sign of the curvature index, and resolves a stronger worst-Schmidt observable than an entropy lower alone. The terminal statistic of raw 04f42149d3ec8cda649b9f629240b00deef1940384dfdcacf29d9d5bf38f9b0a §1 is instead the ordinary trace against the closing swap on the two End fibres with the full chronological product. A product *unitary* on 13|24 can have expectation one in a highly entangled state, so (A) is not a signed trace evaluation.
