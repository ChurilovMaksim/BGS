# Exact native multiroot harmonic bound (without approximation) and quantitative conditional phase law

Keep the actual all-odd original W6 coefficients at N<m<2N, b_X=|β_X|, z_X=β_X/b_X, D_m=Σ b_X², and G=Fix L^m. Use the actual positive law of an arbitrary correlated displacement detector s on G^{k-1} with mass Z_s, as defined in the abstract criterion 7a829a43074037dbaf23b4b42438ae7b67f0046ba2b756cd979af854c0b4dc29. Set
\[
                  Q_s=\frac{Z_s}{N D_m^{(k-1)/2}\|s\|_2}.
\]
This is a nonnegative dimensionless foreground ratio. Let \(\mu_{\mathbf v}\) be the actual conditional law of any d selected phases given all displacements (d can be fixed while k grows; define arbitrarily at zero conditional mass).

**Exact harmonic theorem.** For every nonzero integer charge vector h on the whole k roots, let h_*=min_{i:h_i≠0}|h_i|. There are constants C,C' of the fixed physical map such that
\[
    \mathbb E_s\left|\int_{\mathbb T^d} z^{\mathbf h}\,d\mu_{\mathbf v}\right|
        \le C\,h_* e^{C'h_*}/Q_s.                                     \tag{1}
\]
Here d denotes any set containing the charged root indices, and uncharged coordinates may be omitted. On the left the expectation is over the actual displacement marginal. Same bound holds for every complex unit-bounded displacement test times the corresponding harmonic. All finite k and all integer harmonics are allowed (the bound can be trivial at huge charges). This improves the fixed-harmonic approximating premise by an **already proved exact** native Wiener transport input: no δ error and no constants that depend on the number of untested roots.

**Proof.** The checked original source physical_native_exact_wiener_sector_harmonics.md, BGS-TRACE-625, (W1),(W2), gives exact all-character sup
\[
 \sup_{\chi\in\widehat G}\left|\sum_{X\in G}\chi(X)b_X z_X^h\right|
       \le |h|N e^{C'|h|},\qquad h\ne0.
\]
The root phase is the original one with common winding phase; TRACE625 uses the exact real-Planck Wiener multiplier (W1) for the dimension |h|N including even harmonic. Negative h follows by conjugation. No approximation in the subprincipal phase is used. Because every f_h(X)=b_X z_X^h has squared counting norm D_m, reroot at an index with charge absolute value h_*. The exact multi-displacement Parseval formula in the general criterion now gives counting l2 bound |h_*| N e^{C'h_*} D_m^{(k-1)/2} for the full signed harmonic array. Cauchy against s times a unit-bounded test gives (1); choosing the phase of each conditional coefficient as the test realizes the integrated absolute value. This proves the claimed all-integer bound.

**Joint Haar consequence.** If Q_s→∞, the mean conditional discrepancy against products of d arbitrary circular arcs tends to zero for each fixed d, uniformly in the chosen d indices. Proof by finite trigonometric upper/lower ramps on fixed grids as in 886194b2, now directly from (1). In particular all these phases can be replaced by independent uniform circle variables jointly with arbitrary full displacement observations in angular weak sense. It is not conditional Haar for each displacement if Q_s is large only on average. Nor is it angular TV to Haar for discrete laws.

The exact formula explains why a single smallest nonzero frequency controls an arbitrarily high-dimensional coefficient; the number of charged or uncharged factors does not change their l2 norms. No bound on a sum of the actual unmarked pair correction or BGS process is inferred from this relative angular cancellation.
