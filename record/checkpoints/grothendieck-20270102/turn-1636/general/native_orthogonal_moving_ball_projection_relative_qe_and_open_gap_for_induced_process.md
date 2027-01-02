# Actual orthogonal moving-ball aperture for quantum-induced local process equivalence

**Native theorem candidate for d297cef6.** On every odd N in the literal fixed native map choose any moving physical center, slow radius δ=(log^(5)N)^−1 (the audited fourth-log variant also), and a true orthogonal aperture P_N obtained by thresholding one positive anti-Wick ball. Its rank r≈N cδ² diverges, satisfies the relative time-average condition σ_N→0 of d297cef6 for T=⌊c logN⌋, and the true finite open compression Q U_N Q has no unit-circle eigenvalue, with spectral gap at least inverse polylog. Its exact induced r-dimensional return matrix on the same single uniform origin Θ thus has the original full common-origin weak point-process law iff the original U_N has it. No actual induced Sine₂ estimate is asserted.

## 1. Orthogonal aperture without hidden rank inflation
Use the true normalized positive coherent AW map A(f)=V^*M_f V with V isometry and normalized trace tr_N A(f)=∫f for the continuous resolution (or its uniform finite-grid sum; the actual smooth-symbol quadrature error is O(N^-D polylog) for any fixed D by Fourier aliasing). Take a small physical ball of radius R=cδ and a smooth bump f_η∈[0,1] equal one on radius R and zero beyond R+η, η=(logN)^−B with fixed B>12. Fixed derivatives cost powers of η^-1 (polylog). Let A=A(f_η), t_N=(logN)^−4, P=1_[t_N,1](A), Q=I−P. This is an exact orthogonal projection. The true ordinary AW product estimate gives

  tr_N(A−A²)=∫f_η(1−f_η)+O(h log^C N)=O(Rη+h log^C N),

with fixed C depending on B and h=N^-1. For λ∈[0,1], |1_{λ≥t_N}−λ|²≤t_N^-1 λ(1−λ), and |1_{λ≥t_N}−λ|≤2t_N^-1 λ(1−λ) for t_N≤1/2. Spectral calculus yields

  ||P−A||²_{2,N}=O(t_N^-1(Rη+h log^C N))=o(δ⁴),
  |r/N−∫f_η|=o(δ⁴).

Hence a=r/N=π R²+o(δ²) uniformly centers, without inflation from tiny threshold.

To compare with smooth classical averaging, take a COARSE bump f_c with same inner ball and outer transition width R⁴, fixed derivatives O_j(R^−C_j), which are (logN)^o(1). The exact AW HS contraction ||A(f)||²_{2,N}≤∫|f|² follows by V isometry compression and trace (for the finite-grid resolution use the discrete L² norm, with the same negligible quadrature error for these smooth bumps). Therefore

  ||A(f_η)−A(f_c)||_{2,N}≤||f_η−f_c||_{L²}=O(R^{5/2})=o(a).

Together ||P−A(f_c)||_{2,N}=o(a) and tr_N P−∫f_c=o(a). This two-scale step is important: the tiny threshold requires a thin boundary, but logarithmic-time mixing need not pay those large log derivative powers.

## 2. Actual relative time-average equidistribution
Use T=⌊c_1 logN⌋ with c_1 fixed sufficiently small for true logarithmic Egorov, as in TRACE1096(Q2) and `native_uniform_microscopic_subspace_quantum_ergodicity.md` Eq.(4) proof. That proof compares normalized HS time average of a smooth centered symbol to its classical area time average up to power-small error. Here the coarse symbol derivatives are only (logN)^o(1), so exactly the same fixed-order Egorov/toroidal HS alias estimate holds with a harmless subpower prefactor; reduce c_1 once using fixed orders and true map derivative growth. Exponential area mixing for actual smooth Anosov map, already used in that source and the mixing Gibbs/Markov coding of `weighted_periodic_equidistribution.md`, gives

  ||T^-1 Σ_{s<T}(f_c−∫f_c)∘F^s||²_L²≤ C R^-C'/T = o(a²)

since R^-C'=(log N)^o(1) and a≈R². Invariance of normalized HS norm under U conjugation, the triangle bound ||P−A(f_c)||₂=o(a), and the same mean estimate give

  a^-1 ||T^-1 Σ_{s<T} U^-s P U^s − aI||_{2,N}→0.

Also T/(Na²)=O(logN/(Nδ⁴))→0. All constants uniform moving center, using derivative bounds and the actual area mixing constants of the fixed map. No statement about individual eigenangle gaps, local counts, or form factor was used.

## 3. Exact no-dark-state and open gap for Q U Q
Choose the actual smooth observation bump B inside a much smaller buffered inner ball, uniform at this slow radius by f0f0c22a. The two-sided ordinary physical observation on an unmarked unitary word of J=O(logN) chronological dates gives Σ_j||B U^j v||²≥c_0||v||² (choose start at beginning rather than middle by unitary conjugation). AW positivity and fixed Weyl product estimate, since f_η=1 on this support, give for any u

  ||B u||²≤ C⟨u,A u⟩+O(h log^C N)||u||²≤C(||P u||²+t_N||u||²)+O(h log^C N)||u||².

If an eigenstate of U is in ker P then its observed energy is ≤CJ t_N+O(J h log^C)=o(1), contradiction. Equivalently the finite compression Q U Q on Q has spectral radius<1 (a unit-modulus compression eigenvector has zero projection loss and is a dark U eigenstate). More quantitatively, follow the damped trajectory u_j=Q U u_{j−1} from unit v, with pre-damping w_j=Uu_{j−1}; total squared loss E=Σ||P w_j||²=1−||u_J||². The same observation estimate on w_j bounds Σ||B w_j||²≤CE+CJt_N+O(Jh log^C). Compare to undamped U^j v: telescoping gives ||U^j v−w_j||²≤j Σ_{i<j}||P w_i||², hence sum ≤J²E. Since ||B|| bounded, undamped observation yields c_0≤C J² E+o(1), so

  ||(QU)^J||≤1−c_2/J².

Restricting to Q for the open A_open=QUQ gives ||A_open^n||≤C exp(-c_3 n/J³), including incomplete blocks. This exact finite Hilbert estimate uses no smooth-symbol claim for the threshold projection Q itself, just the smooth physical observation. The actual return matrix V(z)= z[PUP+z PUQ(I−zA_open)^−1 QUP] is unitary for |z|=1, with its Fourier return coefficient tail bounded in op norm by polylog times exp(-c n/log³N). Any sufficiently large polylog cutoff makes this tail superpolynomially small uniformly in θ. This is a true physical orthogonal aperture (not a soft renewal matrix purported to be orthogonal).

## 4. Consequence and remaining mechanism
Apply d297cef6 with this P and T. On the common single origin, original U_N local process at Θ and the genuine rank-r induced return V(e^-iΘ) local process at fixed target eigenangle zero converge together in probability, including arbitrary local weak subsequential laws. No separate random phase/ensemble or change of coupling. The induced matrix has an exact polylog return-time expansion (with superpoly tail), but its nontrivial return phases must still be analyzed. Neither a rank-r aperture nor open observability supplies those phases: the explicit cyclic-block comparator 2a56f255 already has an exact nilpotent open compression and perfectly equidistributed time average, yet a simple clustered spectrum and divergent canonical energy. Its induced V(z)=z^b V_0 illustrates why actual physical interacting return channels, beyond a single delay, are necessary. The theorem is weak local-process equivalence, not a transfer of uncontrolled second moments or a J₂ evaluation.
