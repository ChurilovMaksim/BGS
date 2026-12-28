# BGS: one short interleaved link and the triple overlap (2026-12-12)

**BGS-TRACE-592 (scoped).**

This note concerns the original fixed physical family at the literal kick. The overlap uses periodic Anosov shadowing; the signed asymptotic uses the geometric sector and marked-periodic inputs below. Each signed coefficient is for a prescribed rooted schedule and a specified window. No unrestricted once-counting, uncut form factor or Sine₂ law is asserted.

## Geometry and exact overlap

Write F for the original physical orbit map, p an m-periodic root, m comparable to odd N. In cyclic order take cuts A=0, B=k, C, E=C+k, D, and arcs W=[A,B), X=[B,C), W′=[C,E), Y=[E,D), Z=[D,m). Set T₁=XW′, T₂=Y, T₃=ZW, lengths n₁,n₂,n₃ each at least m/10. Assume |X|, |Z| ≥ m/20 (automatic for logarithmic k, large N). Use the same letters for cut points. Double swaps (AC)(BD) have cyclic itinerary Y X W Z W′; the triple cycle (B E D) has itinerary T₂T₁T₃=Y X W′ Z W. These differ only in exchanging two length-k blocks.

If d(A,C),d(B,D)≤δ and max_{0≤j≤k} d(F^j A,F^j C)=o(1), with δ=o(1), both cyclic pseudowords have o(1) defects and their aligned sup distance tends to zero. By uniform periodic shadowing and expansivity they determine exactly the same rooted q when aligned at Y. In particular this holds for δ=O(√(log N/N)) and k≤c log N with c log Lip F<1/2. Their original β(p) conjugate(β(q)) agrees exactly; there is no intrinsic minus sign from merging. A negative multiplicity correction is inclusion–exclusion, not a phase identity.

## Signed expansion for the double, including its short link

Use Hölder determinant-one hyperbolic frames (eᵘ,eˢ) with eᵘ unit, DF(z)=diag(r₁(z),1/r₁(z)) in moving frames, r₁≥5, r=r_k(A)=JᵘF^k(A). Use shortest torus displacements U=C−A=(x,y) at A, V=D−B=(v,t) at B; here temporarily unscaled. Take α∈(0,1] sufficiently small for the frames and physical amplitude marks. Then the double satisfies, up to simultaneous conjugation convention, the principal action difference mod 1
\[
 A(q)-A(p)=-xy-vt+vy/r+O(\delta^{2+\alpha}+\delta^2\,5^{-m/20}).
\]
This holds independently of the size of k as long as |X|,|Y|,|Z|≥m/20.

Indeed write w=q−p along each permuted unbroken arc, including its incoming endpoint before the jump. Shadowing gives sup |w|≤Cδ, with w_{j+1}=DF(p_j)w_j+O(|w_j|²). Solving stable forward and unstable backward on that interval gives a geometric Green bound; raising to α≤1 and summing yields ∑|w|^α≤Cδ^α+Cδ^α∑|w|^α, hence O(δ^α). In particular ∑|w|³=O(δ³). Across an arc of length h the stable incoming endpoint coordinate equals r_h^{-1} times the stable outgoing start plus O(δ²); the analogous backward formula holds for the unstable start from the unstable endpoint. Across a jump d=b−a, w⁺=w⁻−d in a common lift; switching frames costs O(δ^{1+α}). The four jumps −V,−U,+V,+U have following arc lengths |X|,k,|Z|,k+|Y|. Thus w⁺ equals, in order, (0,t), (v/r,y), (0,y/r−t), (0,−y), up to O(δ^{1+α}+δ5^{-m/20}).

Use the exact level-one prequantum deck action including the odd sign, with connection primitive p dq and area form dq∧dp. The action difference sums ribbons between F of the straight tracking segment and the straight image-endpoint segment (area O(∑|w|³)), plus triangles a→b+w⁺→b→a of signed connection integral −ω(w⁺,d)/2. The remaining links a→b backtrack in each transposition, so their deck holonomies cancel exactly. Substituting the four w⁺ gives the displayed expression. At the classical level the only short interaction is −U followed k steps later by +V. For the duplicate triple, E−B=(r x,y/r)+O_k(δ²) at fixed k, giving the same quadratic form.

Use the physical input in [the physical primitive-diagonal expansion](physical_primitive_diagonal_phase_modulus_joint_20261208.md), (1)–(5). Its scalar b and log γ₀ are Hölder in physical coordinates: finite kernel jets through order two in the square-root parameter are Lipschitz there by analytic Gaussian bounds and [the Gaussian cocycle](../spectral_research/proofs/research_continuation_2026_10_20/gaussian_cocycle_and_modulus.md), §§4, 7. Graph contraction q₀<.172 and M=Lip(F⁻¹) allow q₀M^α<1; iterate the C^α seminorm bound C+q₀M^α[f]α for the zeroth section, and solve each jet (I−T)u=g by the same estimate [Tu]α≤q₀M^α[u]α+C‖u‖∞. Use ∑|w|^α=O(δ^α) to compare the reordered products without dropping an O(m/N) absolute subprincipal phase.

## Integrated graph law, not a local unitarity sign

Now scale (x,y,v,t) by √(2πN), take δ=O(√(log N/N)), and multiply by a fixed Gaussian G_R=exp(−(x²+y²+v²+t²)/(2R²)), optionally times an even nonnegative cutoff g(x)g(v) supported in a≤|x|≤2a. A sufficiently large constant in the logarithmic truncation costs O(N^{-P}) for any prescribed fixed P by the diagonal mass bound. For each fixed schedule, sum rooted β(p) conjugate(β(q)) times that weight. After multiplication by N², its main term, up to conjugation, is
\[
 C_k(g)=\int_{\mathbb T^2}\int_{\mathbb R^4}
 e^{i(-xy-vt+vy/r_k(A))}G_R g(x)g(v)\,\frac{dx\,dy\,dv\,dt}{(2\pi)^2}\,dA.
\]
At p-level the relative complex error is O(δ^α+Nδ^{2+α}+Nδ²5^{-m/20}+N⁻¹). To preserve this power after summation apply the marked-periodic law also to a positive envelope of integral O(N⁻²). The physical positive reference is e^{-S_m φ}, not a global absolute O(1/N) replacement. For k≤C log N the three marks A,C,D are macroscopically separated and B=F^k A is a polynomial-cost graph. The frame change is determinant one, so dC dD gives exactly the scaled Jacobian. A sharp g=1_{[a,2a]}(|x|) may be sandwiched by polynomially narrow boundary envelopes whose integral error is O(N^{-2−ε}). The graph estimates therefore leave O(N^{-ε′}) after normalization for some ε′>0, uniformly for k≤C log N, with C fixed.

For completeness, a direct marked transfer proof: use the mixing Markov code from the physical primitive-diagonal note §3, transferring the physical unstable-Jacobian measure to area. The periodic boundary discrepancy is exponentially small. Normalize the one-sided real Ruelle operator L by its leading eigenfunction so L1=1 and ‖L^h−1⊗μ‖≤Cq^h; the normalization is a periodic coboundary. Approximate bounded polynomial-Hölder H of ℓ marks by centered b=2a′+1 symbol blocks with a′=C_{P,H}log N; shift all by a′ to one-sided times by cyclic invariance. For tuple w₁,…,w_ℓ choose z∈[w₁], and use
\[
 [L^{g_\ell}M_{w_\ell}\cdots L^{g_2}M_{w_2}L^{g_1}1_{[w_1]}](z),
\]
where M is cylinder multiplication and g_i cyclic gaps ≥b. Each preimage shares m+b symbols with the corresponding periodic future and has exactly those marks. Relative weight distortion O(θ^b) sums against bounded periodic mass. The rank-one product is ∏μ[w_i]; the spectral error summed over tuples is O((A₀/θ)^{ℓb}q^{min g}), for alphabet bound A₀ and Hölder scale θ. Choose b for any desired power and then gaps sufficiently large multiples of log N; macro gaps allow all fixed polynomial costs. No replacement of the potential itself is needed.

For g≡1 the Gaussian determinant gives C_k=∫[1+(2+r_k(A)⁻²)R⁻⁴+R⁻⁸]^{-1/2}dA, strictly BELOW the independent coefficient C∞=(1+R⁻⁴)^{-1}. But for nonzero even g≥0 supported on a≤|x|≤2a, Ra≥2, stable integration and sign pairing give short/independent integrand ratio exp(−w/2) cosh z, z=R²|xv|/r, w=R²v²/r²≤min(2z/5,z²/4). For z≥1, log cosh z≥z−log 2>z/5; for z≤1, log cosh z≥log(1+z²/2)≥z²/3. Hence C_k(g)>C∞(g) strictly. The same interaction has opposite excess signs depending on the mask. In both cases the difference is O_R(25^{-k}) after sign pairing, by Taylor in 1/r. Thus the sum of the excess over 1≤k≤c log N converges to the absolutely convergent kernel series if the above uniform error is used. Neither sign is a negative bare pair amplitude.


### Removing exceptional roots at a fixed schedule

The same coefficient holds if both orbits must be primitive and distinct. The exact geometric weights obey \(\left|\beta(p)\beta(q)\right|\le C\exp[-m(\log\lambda-.002)]\) from the physical diagonal expansion and the small native potential. Nonprimitive sources cost at most \(Cm\lambda^{m/2}\) roots by conjugacy to the linear map. The same count applies to nonprimitive targets: for a fixed schedule the map to the rooted shadow is injective by inverse permutation and expansivity.

For a rotation of the source as target, the three long tracks on \(X,Y,Z\) have distinct offsets modulo \(m\), before adding any common rotation. At least one forces a nonzero-offset self-track of length at least \(m/20\). To count these, pull back to the linear map \(L\) and choose a sufficiently small fixed shadow tolerance so the lift difference stays on the same integer branch. For the track's initial difference \(w=(L^d-I)x\), its unstable and stable coordinates are \(O(\lambda^{-m/20}),O(1)\). With \(g=\gcd(d,m)\le m/2\), the map \(\sum_{j=0}^{m/g-1}L^{gj}\) sends \(w\) to an integer vector, with side bounds \(O(\lambda^{m-g-m/20}),O(1)\) in the eigenbasis. A unit-cube enlargement counts \(O(1+\lambda^{m-g-m/20})\) points; each has at most \(C\lambda^g\) preimages, the kernel of \(L^d-I\) on \(\mathrm{Fix}\,L^m\). Summing starts and offsets only costs a polynomial. The resulting weight is exponentially small, including after any polynomial number of schedules. This exclusion does not count how many different schedules can represent one surviving ordered pair.

**Literature context.** The reconnection schemes themselves are classical; see [Müller et al., 2005](https://arxiv.org/abs/nlin/0503052). The point here is exact shared shadows and a site-dependent short-link kernel of the particular original map. The overlap cannot be assigned a second phase or an independent negative weight. A full nonovercounting formula across arbitrary short and long links remains open.
