# Exact order-size radial energy criterion via clipped circular rank geometry

A useful converse to the convex-minorant estimate in the reconstructed radial log-cost theorem is a two-sided comparison between positive radial energy and the entire clipped ordered Bregman budget. This is general, not a proof of an order-N upper bound for the physical pin. It avoids singular pair gaps and gives a geometric alternative to evaluating an interior determinant.

With all notation in the reconstructed radial proof fix a>0, L=max(2,a), define f_{r,N}(x)=-log|1-e^{-a/N}e^{2πix/N}| and its convex tangent minorant g_{a,N} at L and N-L. Put
B(g)=Σ_{i,s} B_g(v_{i,s}|s), s=1,…,N-1.
There are constants c_a,C_a>0, uniform for large N over all circular spectra including multiplicities, such that
**c_a [N+B(g)] ≤ E_{N,a} ≤ C_a[N+B(g)].** (1)
Moreover one can replace g by the purely geometric, a-independent-at-fixed-cutoff function h_N which equals -log(2 sin(πx/N)) on [L,N-L] and its tangent extensions to the endpoints. Thus order-N radial energy is equivalent to an order-N sum of clipped circular rank Bregman costs (including both compression and dilation, not merely a selected family).

The lower bound follows from B(g)≤E_{N,a}+C_aN in the reconstructed proof and the elementary universal E_{N,a}≥e^{-2a}N/4 from Fejér at frequency 2N (TRACE1846).

For the upper bound write the exact identity from radial Fourier expansion and cancellation of the linear tangent terms:
E_{N,a}=E_clock+B(g)+Σ_{i,s}(f(v_{i,s})-g(v_{i,s}))-N Σ_s(f(s)-g(s)).
The last sum is nonpositive when preceded by its minus sign. The residual f-g vanishes on [L,N-L] and is nonnegative bounded by C_a on the two endpoint intervals. Let S_0 be an integer > L exp(C_a'+1), with C_a' the uniform rank-charge constant in B_g(v|s)≥log(s/max(v,L))-C_a' when v≤N/2. Every ordered pair whose difference belongs to [0,L] or [N-L,N] may be reflected to the shorter spatial arc v≤L. For fixed starting label there are at most two labels per such shorter-arc rank. Hence pairs of reflected rank s<S_0 number O_a(N); all others carry B_g≥1. Their number is bounded by B(g), since reflection preserves the corresponding ordered Bregman entry exactly. The total residual is therefore ≤C_a(N+B(g)); the clock energy is O_a(N). This proves (1), with repeated-label pairs included.

Finally on [L,N-L] write u=sin²(πx/N), y=sinh²(a/(2N)). The ratio of the two second derivatives
g''(x)/h_N''(x)=[1-(y/u)cos(2πx/N)]/(1+y/u)²
lies between two positive constants, since large N gives y/u≤1/8 for x in this core (using L≥a and sin≥2 min(x,N-x)/N), and elsewhere both second derivatives vanish. Both functions are convex C¹, so integration of their curvature along the Bregman integrals gives c_a B(h_N)≤B(g)≤C_a B(h_N) for all spectra. The only parameter dependence of h_N is the chosen fixed cutoff; no pole at a repeated root is involved.

For the literal original U_N, TRACE1846 relates E_{N,a} to the exact native static exterior determinant at real radius e^-a/N up to O_a(N/logN). Thus the clipped rank cost criterion (1) is equivalent to an order-N actual static determinant log deficit. This is stricter than just bounded close-pair count and weaker than control of the unregularized discriminant. The missing problem is still estimating the true rank-cost sum at fixed coupling; the known native c log(N) trace envelope and rank-(N-1) Schur transfer do not provide this estimate.
