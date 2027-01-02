# Universal exponential proper-delay law for the exact physical quantum first-return matrix
**New native and general deterministic semiclassical theorem.** On the exact literal physical one-body U_N (ordinary odd Weyl, fixed τ), take a fixed generic physical center c (full area measure), and a shrinking ball ℒ_N=B(c,ρ_N), ρ_N equal to a fixed multiple of the f0f0c22a fourth/fifth-log radius. Write a_N=area(ℒ_N)=πρ_N², normalized torus area. Construct an exact orthogonal aperture P_N of rank r_N∼a_N N by thresholding a smooth positive anti-Wick ball. Its open complement has actual one-body power contraction on O(log³N) time. For the exact unitary first-return matrix V_N(e^{iθ}) on P_N and its positive Wigner–Smith proper-delay matrix G_N(θ)=-i V_N^*∂_θ V_N, prove
    ∫_(θ∈T) W_1( (1/r_N) Σ_{j=1}^{r_N} δ_{a_N λ_j(G_N(θ))}, Exp(1) ) dθ/(2π) → 0.      (1)
The result is a universal mean-one EXPONENTIAL LAW of proper delays, in mean Wasserstein-1 over the common uniform angle. It does not assert exponential eigenphase spacings, exponential partial delay velocities, or a Poisson/Sine law for the original spectrum. The proof uses a deterministic classical return law, short-time Egorov at o(logN), and an EXACT quantum total-delay budget which controls the remaining infinite quantum tail without any long-time semiclassical approximation.

## 1. Exact hard physical aperture and true one-body power gap
For readability suppress N. Let η=a^20. Choose fixed-profile smooth radial b∈[0,1] equal one on B(c,(1−η)ρ), zero outside B(c,(1+η)ρ), with transition derivative order j bounded by C_j(ηρ)^−j. Then ∫|b−1_ℒ|≤C aη and all fixed derivative/Fourier norms are N^{o(1)}, since the radius decreases only at iterated-log scales. Let E=AW_N(b) be the actual normalized coherent anti-Wick positive contraction, and P=1_[1/2,1](E), Q=I−P. Use tr_N=N^−1Tr, ||·||_{p,N}=N^−1/p||·||_{S_p}. The ordinary Weyl/AW symbol product and normalized trace estimates give
    tr_N E(1−E) ≤ C aη+N^−1+o(1),
    ||P−E||_{2,N}²≤tr_N E(1−E),    ||P−E||_{1,N}≤2tr_N E(1−E).
The last two inequalities hold pointwise on the scalar spectrum e∈[0,1] (threshold at 1/2). AW trace equals ∫b exactly, or with an arbitrary-power torus alias error. Consequently r/N=a+O(aη)+N^−1+o∼a.

Fix the actual smooth observation B_obs=Op_N(b_obs) inside radius ρ/4, using the moving-hole undamped two-sided result f0f0 §3 with its uniform c>0 and L_h=C log N. The ordinary Weyl/AW product law and plateau b=1 on the support imply ||B_obs(I−E)||≤N^−1+o. Since EQ=QE and ||EQ||≤1/2,
    ||B_obs Q|| ≤ ||B_obs Q E Q||+N^−1+o ≤ 1/2||B_obs Q||+N^−1+o.
Thus the hard Q captures the observation with error ≤2N^−1+o without assuming spectral-projector derivatives. Take J=2L_h+1 and any unit initial v. Undamped observation on dates 1..J follows by shift of middle vector in the exact undamped unitary word; its total squared norm is ≥c. Let w_j=(QU)^j v. The exact projection loss is Δ=1−||w_J||²=Σ_{j=1}^J||P U w_{j−1}||². The comparison with U^j v is ≤Σ_{i≤j}||P U w_{i−1}||≤√(JΔ). As w_j∈QH, observation has norm O(N^−1+o). Therefore c≤C J²Δ+o(1), so ||(QU)^J||≤1−c'/J². Iteration gives ||A^n||≤2^−floor(n/T) for A=QUQ on QH, T=O(log³N). This step is moderate observation, not an unjustified application of deep smooth FUP to a hard projector. All center constants are uniform. Rank r∼aN is exact aperture count.

## 2. Exact finite colligation, first-return matrix and quantum Kac budget
Relative to QH⊕PH write U=[[A,B],[C,D]], B=QUP, C=PUQ, D=PUP. Define analytic functions (resolvent extends across the unit circle by the preceding gap)
    X(z)=z(I−zA)^−1 B=Σ_{n≥1} z^n X_n, X_n=A^{n−1}B,
    V(z)=zD+z² C(I−zA)^−1 B.
V is an exact r×r inner matrix (unitary |z|=1): U(Xu,u)=z^−1(Xu,V u) on |z|=1, and norms give V*V=I. Differentiating this identity and pairing against its undifferentiated version gives V*∂_θV=i(I_P+X*X). Thus G(θ)=I_P+X(e^{iθ})*X(e^{iθ})≥I_P. Row unitarity AA*+BB*=I_Q and A^n→0 give the exact nonnegative Gramian identity
    Σ_{n≥1} X_n X_n*=I_Q,  Σ_{n≥1}||X_n||_HS²=N−r.                  (2)
In particular ∫Tr G(θ)dθ/(2π)=N exactly. This is the quantum analogue of Kac's mean-return law and not just an asymptotic trace formula. Also the exact Schur determinant gives det(I−zU)=det(I−zA)det(I−V(z)); original eigenphases (with sign reversal of θ) occur at crossings of V(e^{iθ}) through eigenvalue1, with exact multiplicities. There is no zero of the eliminated factor on the unit circle.

## 3. Classical return law and exact tail budget
Primary external input: J.-R. Chazottes and P. Collet, *Poisson approximation for the number of visits to balls in nonuniformly hyperbolic dynamical systems*, arXiv:1007.0171v2 (20 September 2011), Main Theorem and remark pp.2–3, Theorem 3.1 p.12, https://arxiv.org/pdf/1007.0171 . They prove total-variation Poisson approximation for the number of visits to shrinking metric balls on a rescaled time interval, under a Young tower with exponential return tails and one-dimensional unstable manifold, with exceptional center measure O(ρ^b), and explicitly include Axiom A attractors. The literal smooth area-preserving F is a mixing Anosov diffeomorphism of T², structurally conjugate to the hyperbolic mixing linear cat, entire torus is its basic attractor, one-dimensional unstable, invariant area is its SRB measure. The actual mixing finite Markov coding with fixed Gibbs potential from maintained weighted_periodic_equidistribution.md supplies exponential return tails to a reference Markov rectangle by the bounded connecting-word and conditional Gibbs prefix argument (probability ≥p>0 per fixed block); this is the usual Gibbs–Markov inducing tower with uniform contraction/distortion for the smooth Anosov map. Equivalently the authors explicitly list this class following their Main Theorem, with tower construction in their references [20,21] (L.-S. Young). No billiard-specific hypotheses are used.

For precision choose centers of the full-area set for which the theorem applies along ρ_k=exp(−√k): the exceptional center bounds are summable. Poisson no-visit convergence at fixed t follows there; since adjacent radii ratios tend to one and physical ball area is πρ², monotone sandwich of nested balls and their horizons gives the zero-hit limit for every sequence ρ→0 (first use rational t and monotonicity). Hence all fixed positive t suffice along our slowly shrinking radius. Let R(x)=min{n≥1:F^n x∈ℒ} for x∈ℒ, with conditional normalized area μ_ℒ. The exact first-return tower (sets F^j{x∈ℒ:R(x)>j}, disjoint and covering area up to null set) gives
    μ{future hitting time of ℒ>k} = ∫_ℒ (R−k)_+ dμ .
Thus E_{ℒ}(aR)=1 (k=0), and with k=floor(t/a),
    E_{ℒ}[(aR−t)_+]→e^−t .
The latter follows directly from Chazottes–Collet no-hit law, with discrepancy ≤a from the present-date convention/rounding. The convex tail-integral functions of nonnegative random variables determine their weak distribution (difference quotients recover the monotone tails at continuity points); together with the exact first moment it follows W_1(law_{ℒ}(aR),Exp(1))→0. In particular for each fixed t>0, L=floor(t/a),
    E_{ℒ}[min(aR,a(L+1))]→1−e^−t .                          (3)
Only a.e. FIXED center, not uniform arbitrary shrinking center, is claimed for the exponential law. At periodic centers a different classical clustered return law may apply.

## 4. Short quantum survivors are disjoint by their LAST physical visit
Fix t>0 and L=floor(t/a). It is o(logN), in fact a^-1 is iterated-log, so any fixed derivative of F^j for |j|≤L, of b∘F^j, and of finite products of ≤L of these factors is N^{o(1)} (fixed order Leibniz and the uniform derivative exponential bound for F^j). Fixed-order semiclassical calculus therefore gives operator Egorov and product errors N^−1+o uniformly through these times. More explicitly use exact metaplectic covariance of the cat and one-step ordinary Weyl Hamiltonian Egorov of the fixed smooth kick; each one-step error is O(h) times fixed symbol seminorms, iterate at most L true unitary conjugations. Ordinary torus Weyl normalized trace and HS identities give ∫f and ||f||_L² up to N^−M+o for any fixed M by Fourier alias tails. All estimates are for the unmeasured true one-body guide U, not a long-time WKB ansatz.

For n≤L, X_n=Q U Q U···Q U P (n copies of U). Write
    s_n(x)=b(x)∏_{j=1}^n[1−b(F^j x)], 
    σ_n(x)=1_ℒ(x)∏_{j=1}^n[1−1_ℒ(F^j x)].
Replacing each P,Q by E,I−E in the chronological product costs in normalized HS at most (n+1)||P−E||_{2,N}, since all other factors exact contractions. Moving U^n outside and applying the preceding short-time Egorov/products to the smooth factors yields
    ||U^−n X_n−Op(s_n)||_{2,N}≤C L√(aη)+N^−1/2+o.             (4)
Here smooth product telescoping uses ≤1+N^−1+o operator norms of real-slice [0,1] symbols; the number L=N^{o(1)} is harmless. No hard symbol calculus is used. Sharp s_n replacement differs only where some date belongs to transition annulus, of area ≤C L aη by invariance.

For n≠k, sharp output survivors F^n{σ_n=1} and F^k{σ_k=1} are disjoint: the most recent past visit to the ball would otherwise occur at both distinct dates −n and −k, contradicting no intermediate hit. Thus moving U^{k−n} by Egorov in X_n*X_k and applying the smooth product law, its smooth product symbol is zero outside a union of ≤2L transition annuli pulled back or pushed forward by the actual map. Its L² norm is ≤C√(L aη). The normalized trace-norm is bounded by the normalized HS norm, and replacing X factors by (4) costs controlled HS error since all exact X and smooth approximants have uniformly bounded operator norms. As a result
    Σ_{1≤n≠k≤L} ||X_n*X_k||_{1,N}
       ≤ C L³√(aη)+N^−1/2+o = o(1).                         (5)
This is the actual orthogonality of short-return histories by last physical visit; it is not an assumption that all return branches are quantum independent.

For the diagonal truncation Y_L=a(P+Σ_{n=1}^L X_n*X_n), viewed on PH, its full-space extension by zero satisfies
    ||Y_L−Op(f_L)||_{1,N}≤C a L²√(aη)+N^−1/2+o=o(a),
    f_L=a(b+Σ_{n=1}^L s_n²).
This follows from (4) and the smooth product of s_n with itself. Both operators have uniformly bounded norm ≤t+O(1). The sharp f_L is a 1_ℒ min(R,L+1), since σ_n exactly detects R>n; the L¹ discrepancy is ≤C_t L aη=o(a), by the same annulus union. Its moments also differ by o(a). Thus for every fixed integer j≥1, by trace-norm telescoping, fixed-order Weyl product estimate, and normalized trace,
    (1/r)Tr_{PH} Y_L^j = E_{ℒ}[min(aR,a(L+1))^j]+o(1).
For j=0 use probability mass one on PH. Compact moment determinacy and (3) give weak and W_1 convergence of the deterministic Y_L spectral measure on PH to min(Exp(1),t). In particular (1/r)Tr Y_L→1−e^−t. From exact (2) we recover the infinite tail inequality with no time cutoff assumption:
    (1/N)Σ_{n>L}||X_n||_HS² =1−(r/(aN))(1/r)Tr Y_L → e^−t.      (6)

## 5. True angle-dependent proper-delay distribution
Let X_≤L(z)=Σ_{n=1}^L z^n X_n. By (5), uniformly |z|=1,
    ||a(P+X_≤L*X_≤L)−Y_L||_1/r = o(1).
For the infinite remainder write X=X_≤L+X_>L. Parseval and (2),(6) give ∫||X||_HS²=N−r and ∫||X_>L||_HS²=(e^−t+o(1))N. The trace-norm product bound and Cauchy over θ show
    ∫ (a/r)||X*X−X_≤L*X_≤L||_1 ≤ (aN/r) (2√(e^−t+o(1))+e^−t+o(1)).
For selfadjoint matrices of equal rank, ordered eigenvalues couple their empirical measures with W_1 at most normalized trace-norm difference. Combine the two preceding inequalities with the deterministic Y_L limit and then let t→∞; min(Exp1,t) differs in W_1 from Exp1 by e^−t. This proves (1).

The theorem also shows the actual proper-delay matrix can in ANGULAR AVERAGED scaled trace-norm be replaced by the quantization of the classical return-roof observable, with two successive controlled limits N→∞ then t→∞. It is not a statement of operator-norm replacement, nor of simultaneous diagonalization with the exact induced unitary V. Proper delay eigenvalues are eigenvalues of G; partial eigenphase speeds are diagonal matrix elements of G in the V-eigenbasis and may obey a different law. The exact crossing criterion in §2 retains the entire original spectrum, but its relative eigenphase statistics and J₂ still require joint information about V and G. A scalar delay law alone cannot imply either Poisson or Sine₂ levels.
