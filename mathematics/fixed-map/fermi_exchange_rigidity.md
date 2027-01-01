# A one-budget inverse Fermi-sea theorem in the complete closed Fourier-occupation class

**Status.** General theorem, with a conditional native consequence. The original matrix is neither replaced by a Slater determinant nor assumed to be a determinantal ensemble. No unheated native Sine2, J2 or half-clock closure is claimed. All lengths are unfolded; Fourier characters are exp(2πitx). Source of the precise native budget: BGS-TRACE-2599, `native_positive_half_heisenberg_budget_quantitative_stability.md`, including the constants A=18/5, b=5/56. TRACE-2621 already compares arbitrary fermionic states to an independently known nearly filled *fixed* sea. Here the sea itself, up to arbitrary boost and case-by-case for a classical mixture, is recovered quantitatively from a single positive pair measurement. No input kinetic-energy bound, prior tightness, number of bands, uniform support cutoff or choice of boost is needed.

## 1. What the one-dimensional inverse estimate sees

Let 0≤f≤1 on the momentum line have integral 1; let a be the autocorrelation of the normalized canonical window ω=6(1−4|t−3/2|)_+². Put I=[0,1],

    J(f)=∫∫ a(x−y) f(x)f(y) dx dy,    D=J(1_I)−J(f).

For the determinantal Fourier gas of symbol f the structure factor is 1−∫f(s)f(s+h)ds. Its a-weighted budget equals b+D. In fact J(1_I)=∫a(h)(1−|h|)_+dh=1−b and ∫a=1. The integral is for a unit-density gas, so there is no disconnected Fourier atom in this expression.

**Quantitative inverse.** D≥0. There is c∈R for which

    ‖f−1_[c,c+1]‖₁ ≤ C√D.

Moreover the total mass of pairs of independent f-draws at separation ≥1+η is ≤C D/min(η,1) for every η>0. The order √D is sharp for occupation recovery; it is not asserted sharp for local point-law distances. No high-frequency support constraint on f is used.

**Proof.** Write q(u) for the increasing quantile, 0<u<1. The cap f≤1 implies q(v)−q(u)≥v−u for u<v, by applying the Lipschitz bound to the CDF at the quantiles. Thus g(u)=q(u)−u is nondecreasing. Exact identity

    D=2∫_{u<v}[a(v−u)−a(v−u+g(v)−g(u))]du dv.                 (1)

The autocorrelation is even, nonincreasing for positive arguments and strictly decreasing on (0,1/2), with slope bounded strictly below zero on every compact subinterval there. Indeed layer-cake represent the symmetric translate of ω by uniformly weighted centered intervals of halfwidth in (0,1/4); the intersection of two such intervals decreases with slope −1 whenever their halfwidths R,S satisfy |R−S|<x<R+S. Each compact neighborhood of any x∈(0,1/2) admits a common open set of such radii with positive layer mass. Compactness gives a finite covering. In particular for 2/64≤s≤5/64, z≥0,

    a(s)−a(s+z) ≥ c₀ min(1,z).

For small z integrate the slope on [2/64,6/64], and for larger z use monotonicity. The function d(u,v)=min(1,|g(u)−g(v)|) is a pseudometric. Partition (0,1) into 64 equal cells, joining indices differing by 3 or 4. The graph is connected: 0→4→1, 1→5→2, etc., joining consecutive indices except at the upper end where the reversed paths work. On every edge s∈[2/64,5/64]. For any two cells, choose a finite path between them (for one cell choose a path to a neighbor and back). Apply the triangle inequality along independent uniform points in the respective path cells, including independent endpoints. After expectation, each edge average is at most 64² D/(2c₀) by (1). Thus

    ∬d(u,v)du dv≤C D.                                            (2)

Choose v with ∫d(u,v)du≤2CD (at D=0 take an a.e. good v); c=g(v). Except on a set of measure ≤2s+2CD/s, s∈(0,1), both s≤u≤1−s and |g(u)−c|≤s, hence c≤q(u)≤c+1. The L¹ distance equals twice the mass outside the unit interval; optimize s, with the trivial bound 2 for large D. If q(v)−q(u)≥1+η then g(v)−g(u)≥η, so (2) also proves the tail. For 0<t<1/2 take f=1_{[−t,0]∪[t,1]}. Every unit interval misses at least t of mass (either touches only one component, or contains the entire separating gap of size t). The quantile correction g is −t on the first t of labels and 0 otherwise. In (1) only cross pairs occur, and Lipschitz a implies D≤2 Lip(a)t². This and the proved inverse lower estimate establish sharpness. The bare scalar minimization is consistent with the classical Riesz rearrangement inequality; no general priority claim is made for rearrangement stability.

## 2. Finite position law of arbitrary diagonal Fourier occupations, with drifting momentum

On the circle of length N, choose any N-element set S⊂Z, with **any** probability distribution. Measure the positions of its plane-wave Slater state; equivalently, conditional on S the law has rank-N projection kernel K_S(x,y)=N⁻¹∑_{s∈S}exp(2πis(x−y)/N). This includes any N-fermion mixed state *diagonal* in the momentum occupation basis (not general quantum coherences). Exact density 1 and factorial densities ≤1 by Hadamard, uniformly even conditionally on S. For h≠0 the two-point determinant gives

    E_S |p_h|²=N−#(S∩(S+h)),  where p_h=∑_x exp(2πihx/N).

Write ω_m=w(m/N)/∑w(j/N), a_N,h=∑ω_mω_{m+h} and L_N=(2/N)∑_{h>0}a_N,h|p_h|² as in TRACE2599. The filled sea S₀={0,…,N−1} has finite-CUE budget b_N=(2/N)∑_{h>0}a_N,h min(h,N)→5/56. If s₁<…<s_N are the occupied integers, then exactly

    D_N(S)=E_S L_N−b_N=(2/N)∑_{i<j}(a_N,j−i−a_N,sⱼ−sᵢ) ≥0.       (3)

Here subscripts on a denote a single difference, i.e. a_{N,j−i} minus a_{N,sⱼ−sᵢ}. This sign uses monotonicity, proved by discrete layer cakes for the sampled ω: all its nonempty level sets are concentric lattice intervals centered at 3N/2 (a possible half integer). No claim that every *individual* mode has the sign. Embed S by f_S=1 on the union of cells [s/N,(s+1)/N]. Uniformly in all positions and gaps,

    |D_N(S)−D(f_S)|=O(1/N).

Indeed a_N,h=N⁻¹a(h/N)+O(N⁻²) uniformly by bounded variation Riemann sums and the denominator normalization; shifting either cell endpoint in the double integral costs O(1/N) after total mass normalization. Terms i=j cancel in the comparison to S₀. Consequently the minimum fraction m_S/N of labels to remove to reach N consecutive occupied momenta (meaning m_S=N−max_k #([k,k+N)∩S)) is O(√(D_N(S)+1/N)); rounding the optimizing real endpoint costs ≤2/N in mass. All bounds ignore absolute carrier location. For the physical high test V_N=N⁻²∑_{h>0}w(h/N)|p_h|²,

    0≤v_N^CUE−E_S V_N≤C(D_N(S)+1/N),   v_N^CUE=N⁻¹∑ w(h/N).

Proof: the difference is N⁻²∑_{i<j} w((sⱼ−sᵢ)/N); any nonzero term has separation ≥5/4, hence every pair in the two embedded cells has separation ≥1+1/8 for N≥8. Apply (2). The bound is linear, not square root. Conversely the high test alone does not force low-budget saturation: two intervals of mass 1/2 very far apart have no differences in [5/4,7/4], yet have strictly positive D. An arbitrary high sea boost always leaves the position law unchanged.

Given any bounded position interval W, the total variation distance on W to the finite CUE law conditional on S is at most 2|W|m_S/N. For completeness use the common projection on the shared modes with the best length-N consecutive interval. Inclusion of projection subspaces gives stochastic domination of the projection DPP by either larger one; a monotone coupling adds m_S points in expectation globally, with mean m_S|W|/N on W by homogeneity. The triangle inequality gives the stated two errors. Only this known domination fact is used for TV (Lyons, *Determinantal probability: basic properties and conjectures*, arXiv:1406.2707, Theorem 3.8, printed p.16, PDF index 15; already admitted as EXT-LYONS-2014-DPP-DOMINATION). Alternatively all weak conclusions follow directly by comparing kernels after gauge: their sup norm difference is at most 2m_S/N; expand compactly supported multiplicative tests into determinants and use multilinearity row-wise, with the Fredholm series absolutely dominated by Hadamard (or first truncate at fixed order). This does not require the domination result. All inequalities extend to arbitrary classical mixtures by expectation and concavity of the square root.

## 3. Closed-mixture inverse principle for the literal data; no extra UI assumption

Define the class C of all subsequential local weak limits of the finite mixtures in §2, along arbitrary N→∞ and unlimited momenta. This is a structural class, not the assertion that the literal law lies in it. It allows arbitrary probability mixtures, multibands and center escape, e.g. separated Fermi packets; no momentum compactness is implicit. Every law in C has unit intensity and factorial moment densities bounded by 1. Finite reference mixtures on a different subsequence/dimensions are allowed for a given weak limit. Let a deterministic sequence have N levels on the circle of length N, common uniform origin, and limsup L_N≤5/56+δ. Suppose **all its subsequential weak laws belong to C**. Then for each such law Q, relative to unit Sine₂, the local TV distance on W is ≤C |W|√δ, and the complete unmarked canonical statistic obeys limsup |V_N−8/3|≤C_w δ. At δ=0 there is weak Sine₂, compact square-count UI, V_N→8/3, and full native J₂→−4/3 if applied to the literal map. This does not imply the complete all-order factorial trace comparison without the higher count-tail controls.

Detailed transfer: exact finite distinct-pair identity ∫K_N dμ_N=L_N+Na_N,0−1, K_N=|∑ω_m exp(2πimx/N)|²; K_N≥k₀>0 on a fixed neighborhood of zero. Uniformly translated pair bounds, fixed compact first-count UI, extraction of μ=μ_Q+σ with σ a nonnegative positive-definite pair defect, K_N tail ≤C(1+|x|)^−4 and ∫G dσ≤C_w∫K dσ in absolute value for G=∫w(t)cos(2πtx)dt are exactly the elementary arguments of TRACE2599 §§2–3: they use positivity and equality of first intensities, not Ward, nor a Sine mixture ansatz. Here the first intensity of Q equals one automatically from C, also from the finite L_N cap and first UI. For a finite reference sequence representing Q, factorial densities ≤1 imply convergence of compact pair/second moments (uniform exponential compact count moments) and uniform tails for K_N and G_N, hence its E L_N converges to b+D_Q and its E V_N to V_Q. This defines D_Q from the two-point law alone in C. (3) shows D_Q≥0. Equality of the pair decompositions gives D_Q+∫K dσ≤δ, and the high-band bound gives 0≤8/3−V_Q≤C D_Q. Thus the claimed high-band estimate. The local TV bound follows from the finite couplings and lower semicontinuity under joint weak limits of the restricted point laws; fixed interval boundaries have zero probability of a point. At δ=0 the defect vanishes by the translated triangle argument TRACE2599 (7)–(8). For bounded windows the second moments then converge as well, hence their squares are UI. Conditional on the still-unproved class membership this supplies a distinct sufficient route from one native scalar budget, without bounded marked Ward or kinetic/Fisher saturation. A converse for v_N^CUE alone or for untested physical class membership is not asserted.

**Literature context.** The filled interval as the sine projection is classical. Cunden, Majumdar and O'Connell, *Free fermions and α-determinantal processes*, J. Phys. A 52 (2019), 165202, DOI 10.1088/1751-8121/ab0ebd, arXiv:1811.11556, derives superpositions from selected separated occupied shells, including the circular discussion; the present inverse does not claim that construction. Full fixed-map membership and the numerical value of its limiting positive budget remain open.
