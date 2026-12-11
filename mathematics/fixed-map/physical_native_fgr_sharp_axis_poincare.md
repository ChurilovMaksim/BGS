# The compatible fourth-return FGR form has sharp all-vector scale N⁻²

**BGS-TRACE-541 (scoped).**

This is about the weighted **relative-label** graph in the compatible-twist FGR, not the spectral gap of the native pinned U_N. Let N≥3 be odd. Center integer coordinates of Λ=(Z/N)² around zero and fix any complex f with f(0)=0 and zero mean on Λ without the origin. Put

    E(f)=Σ_(x,y) 4 sin²(πy/N)|f(x+1,y)−f(x,y)|²
                    +4 sin²(πx/N)|f(x,y+1)−f(x,y)|².

Then, uniformly through all odd N,

    ||f||₂² ≤ 3108 N² E(f) < 3200 N² E(f)   (if f≠0),
    inf_(f nonzero) E(f)/||f||₂² ≤ 8 sin²(π/N).                              (1)

Thus the N power of this uniform comparison is sharp. All coordinates with nonunit common factors are included.

## Dyadic proof with a spread endpoint

Let b=(N−1)/2, R₀=b and R_(j+1)=⌊R_j/2⌋ until reaching zero. Write A_j={R_(j+1)<max(|x|,|y|)≤R_j} for the nonempty shells. For a finite region B denote by V(B) its unnormalized variance relative to its own counting mean, and by E(B) the energy of edges with both endpoints in B (we will not need any wrap edges). Both for B=A_j and B=A_j∪A_(j+1), write R=R_j. Each starting point in B has max-coordinate >R/4, also when the final inner radius is zero.

Choose a common endpoint (a,b′) uniformly on the square of integer coordinates [⌊R/2⌋+1,R]². If |y|≥|x|, travel horizontally along row y to column a, then vertically along that column to row b′. Otherwise transpose the rule: first go vertically on column x, then horizontally on row b′. Use straight nonwrapping coordinate segments in [−R,R]. The first-leg transverse coordinate has magnitude >R/4; the second has magnitude >R/2. Every path stays in B and avoids the origin. Its length is at most 4R. Each used edge has weight 4 sin²(πk/N)≥16k²/N²>R²/N² by concavity of sin on [0,π/2].

For one undirected edge, summed over all starting points and averaged over the random endpoint, the first-leg load is ≤2R+1≤3R, since the originating row or column is specified. A second-leg passage requires the independently uniform corresponding endpoint coordinate to equal that edge's row or column. Its probability is at most 2/R for each of at most (2R+1)²≤9R² starts; its load is ≤18R. Thus the total average load is ≤21R. Cauchy along each path, followed by averaging, gives

    V(B) ≤ Σ_(v∈B) E_endpoint |f(v)−f(endpoint)|²
         ≤ (4R)(21R)(N²/R²) E(B)=84 N² E(B).                               (2)

The first inequality also follows by the variance minimization property for each fixed endpoint. Spreading the endpoint over order R separate rows/columns, instead of routing the whole shell down one thin line, removes a dimension factor.

Let m_j and w_j be the shell mean and cardinality. One has w_(j+1)≤w_j/2: for R=2d or 2d+1 the outer shell has at least (4d+1)²−(2d+1)²=12d²+4d points, while the next shell has at most (2d+1)²−1=4d²+4d. For d≥1 their ratio is at most 1/2. Therefore

    Σ_j w_j |m_j−m₀|² ≤ 12 Σ_j w_(j+1)|m_(j+1)−m_j|²
                         ≤ 18 Σ_j V(A_j∪A_(j+1)).                         (3)

For the first inequality telescope the means, multiply by √w_j, then use convolution on the nonnegative indices with the sequence 2^(−k/2), k≥0. Its squared ℓ¹ norm is (1−1/√2)⁻²<12, giving (3) by Young's inequality (or weighted Cauchy and summation). For the second, the two-block variance contains the positive term w_j w_(j+1)/(w_j+w_(j+1)) |m_(j+1)−m_j|²≥(2/3)w_(j+1)|m_(j+1)−m_j|². Finally bound ∑|f|²≤∑|f−m₀|² by the global zero mean, decompose the latter into shell variances and (3), and insert (2). Single-shell energies use an edge at most once and adjacent-shell union energies at most twice. The constant is 84(1+36)=3108.

For the other direction of (1) take f(x,y)=sin(2πx/N), which satisfies both constraints. Then ||f||²=N²/2 and E=4N²sin²(π/N) by one elementary Fourier orthogonality identity. This proof includes the cases N=3 and a last shell of radius one.

## Consequences for the actual compatible transfer

Use the notation of [the absolute FGR](physical_native_bloch_peripheral_fgr.md) and [the relative fourth-mixing theorem](physical_native_bloch_uniform_fourth_mixing.md), with β=Nt. For g=Σ_v f_v W_v⊗W_(-v) normalized in the ordinary fiber HS norm, I(g) is the score squared from all singleton base Fourier orbits. Both signs of each coordinate step occur with native modulus ≥1/200; their graph energies coincide under translation. The exact commutator identity gives

    I(g) ≥ E(f)/20000 ≥ ||g||²/(64000000 N²),
    −Re⟨g,S(z)g⟩ ≥ I(g)/2  for every |z|=1.                                (4)

The N scaling of the worst all-vector form itself is sharp as well: for the sine test in (1), a translated finite difference by (k,c) has squared norm 4sin²(πk/N)||f||². Thus ||Kg||²/||g||²≤16Σ|g-hat_(k,c)|² sin²(πk/N)≤C/N² with an absolute constant for the native fixed Fourier table. There is only one possible positive lag between the 32 native base modes. By ordinary unitarity, |Re⟨g,S(z)g⟩|≤(3/2)||Kg||². This gives a matching upper bound on the infimum over all g for every |z|=1. It does **not** show that any actual transfer eigenvalue or the physical mixing time saturates the bound: in particular the test need not be a bare D eigenvector.

For the original absolute Schur constants, (4) makes 0<|t|N³≤10⁻¹⁵ a sufficient window without the later relative argument. In the squared-norm contradiction normalize by β²/(128000000 N²); the cubic error is ≤14·10⁶·128000000·10⁻¹⁵=1.792<2 and the squared remaining error is <10⁻⁶ from the same condition and |β|≤10⁻¹⁵. This contains the older |t|N⁴≤10⁻¹⁶ condition, but its N-range is still weaker than the subsequent relative proof.

More importantly, retaining the relative theorem's original nonzero 0<|β|≤10⁻³² gives the stronger actual single-clock estimate

    |a₂(m;t)−2| ≤ 7100 N² exp(−β²(m−1)/(10⁹N²))
                 = 7100 N² exp(−t²(m−1)/10⁹).                              (5)

To check the change rather than merely substitute N² into the announced bound, rerun its relative Schur proof in 1−η≤|z|≤1 with η=β²/(10⁹N²). The bare 30/50 resolvent bounds remain valid because η<0.01. Its relative coefficient factor is still at most 2·10²¹(30000η+2·10⁶|β|+4·10⁸β²)<1/2. Thus the actual eigenvector would obey 1−|z|²≥β² I(g)/(2||g||²)≥β²/(128000000 N²), contradicting 1−|z|²≤2η. The inherited trace norm ceiling <7100 N² and the same trace-class eigenvalue bound give (5). These formulae use the compatible-twist average at the clock's own grid. At t_N=b/N for fixed 0<|b|≤10⁻³² they give convergence for m/(N²log N)→∞, whereas a single pinned boundary or m≈N is not controlled. For the named fixed t=10⁻⁸⁰ the stated finite window is N≤10⁴⁸; no N→∞ result at that fixed t follows from this window. The constant in (5) is deliberately coarse.
