# A rare dense interval separates the canonical window from full pair convergence

**Companion to BGS-TRACE-1884.** Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


There exist simple deterministic N-label circular spectra (including along every odd N or N=41^n), with cyclic apertures if desired, for which the entire phase-annealed weak law is Sine₂ in the limit and the canonical energy tends to 8/3 at EVERY phase, while local squared counts are not uniformly integrable and some compactly supported continuous two-point factorial test does not converge to its Sine₂ value. This sharp nonnative example shows that the single-field UI in (D1)–(D3) is strictly weaker than local count-square UI, and why the positive upper ceiling (C3) cannot be promoted to all compact pair moments.

Start with deterministic simple labelled spectra with native-in-this-construction weak Sine₂ law and local square UI, hence canonical V→8/3. Such baseline arrays for each N are supplied by the independent-sine-block/repair probabilistic construction in the information-rigidity count-profile note; this use is for existence only and does not randomize or assert anything about the project's physical map. Fix nonnegative nonzero g∈C_c¹((0,1)). Write X_g=∫g dξ. Its baseline second moment converges to S(X_g²) by local UI.

Let K=⌊N^{1/4}⌋, L=⌊N/K²⌋, m=KL. Delete m old labels, then insert m distinct lattice points with spacing 1/K in one interval of length L. A generic translation of the inserted lattice avoids coincidences with every surviving point. The result has exactly N labels. As m/N→0, one common uniform origin sees a changed point in any fixed interval of width b with probability at most 2bm/N; therefore the weak limit is unchanged.

**Choose the deletions cheaply in two separate quantities.** Uniformly sample a subset of size m, only to prove existence of a deterministic choice. If S_j is the original jth trace and R_j the deleted sum, direct sampling without replacement gives
\[
 \mathbb E|R_j|^2=\frac{m(N-m)}{N-1}
       +\frac{m(m-1)}{N(N-1)}|S_j|^2 .
\]
Thus its expected normalized canonical energy is O(m/N)+(m/N)²V_old=o(1). For each T the removed g-statistic Y is nonnegative, ≤ X_g^{old}, and E_del Y=(m/N)X_g^{old}. Therefore the expected loss of E_T X_g² on deletion is at most 2(m/N)E_T(X_g^{old})²=o(1). Both losses are nonnegative, so there is a deterministic subset for which both are o(1).

**Suppression in the positive-frequency target.** At j/N=t∈[5/4,7/4], the absolute inserted exponential sum is bounded by 1/|sin(π t/K)|≤K/(2t) for all large K, independently of L. Its canonical energy is thus O(K²/N)=o(1). Weighted l² triangle inequality for the old, removed and inserted traces gives |√V_new−√V_old|=o(1). In particular V_new→8/3, without cancellation between the inserted and deleted sums.

**Large multiplicity-free local excess.** For a fraction (L−O(1))/N of common origins the full unit observation interval lies inside the dense patch. There it sees K−O(1) inserted points. Since K²L/N→1, the far tails of C_[0,1)² do not tend to zero. Moreover the grid Riemann sum on those interior origins is K(∫g+o(1)) uniformly in the grid translation. Hence E_T (X_g^{add})²≥(∫g)²−o(1). The retained and inserted g-statistics are nonnegative and their cross term cannot cancel. It follows that
\[
 \liminf_N E_T(X_g^{new})^2 \ge S(X_g^2)+(\textstyle\int g)^2 .
\]
For the test g⊗g subtract the diagonal E_T∫g²dξ=∫g² (unit intensity both before and after), so the same positive discrepancy holds for this continuous compactly supported factorial-pair statistic. The canonical window does not see the near-constant density on the long patch because it excludes frequency zero.

**Aperture compatibility with the actual hypothesis of (D1).** Initially choose the aperture along a single eigenvector. The rank-one phase moves only that one label; its common-origin local discrepancy rate is O(1/N) and its normalized Fourier-band trace difference is O(N^{-1/2}), uniformly in phase. Thus the annealed law is weak Sine₂ and every phase has canonical limit 8/3. If cyclicity is required, perturb that vector to e'=√(1−ε²)e+εu, ε=N^{-3}, where u has nonzero components along all other eigenvectors. For R_a(e)=I+(a−1)ee*, the trace norm distance ||R_a(e')−R_a(e)||₁≤4ε, so normalized canonical norm discrepancy is O(√Nε) by telescoping. For the weak law the Frobenius distance is ≤2√2 ε; Hoffman–Wielandt for normal unitaries matches the angular spectra with squared chord error sum ≤8ε². Since unfolded circular distance ≤N/4 times chord distance, the common-origin mean total travel divided by N is O(√Nε) by Cauchy–Schwarz. The smooth compact Lipschitz-translation proof then shows the weak discrepancy vanishes uniformly in phase. The undisturbed physical pin itself is identical under the aperture modification. No counterexample to the literal map is intended.
