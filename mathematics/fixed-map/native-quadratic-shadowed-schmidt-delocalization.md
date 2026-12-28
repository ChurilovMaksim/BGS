# Explicit growing effective Schmidt-rank gap by quadratic compression, uniform periodic shadowing, and cycle-averaged moduli

**Companion to BGS-TRACE-1814.** Separate exact companion improves fixed subspace leakage to η+N^{-κ/2}≥c K^{-3}λ^{-3K}/log N for every nonzero traceless subspace dim≤K, uniform constants; η≥c′ K^{-3}λ^{-3K}/logN for K≤κlogN/(12logλ). Arbitrary finite spectator effective cutoff K=ceil(4/||sqrtρ||_op²) yields K^{3/2}D+N^{-κ/2}≥same lower bound; true finite rank K₀ leakage c K₀^{-9/2}λ^{-3K₀}/logN in its range, fixed positive traceless weight included by normalized projection. Quadratic compression internal error, Hall matching, uniform periodic hyperbolic pseudo-orbit Green inverse and favorable cycle date averaged positive moduli; no growing physical holonomy words. D=o(log^-1 N) forces maximal Schmidt weight of the normalized traceless-factor projection →0 when that factor has uniformly positive traceless weight; inverse-power D forces O(1/logN) there with entropy floor (transfer to original two-copy marginals requires the separate complementary-state argument). Does not preclude diffuse high-rank genuine modes or yield arbitrary higher-copy joint/monitored gap or pin.

**Candidate refinement of two immutable sources; actual fixed literal τ, N=41^n.** Combine the exact quadratic compression mechanism of `native-bounded-schmidt-sharp-logarithmic-companion.md` SHA256 `348a9251b4054cf99ff2edd2b7ac26a02c0d2bac0a46a83099050dd8e2fb554f` with the arbitrary spectator/Schmidt cutoff and Hall matching from `native-quantitative-schmidt-delocalization-inverse-power.md` SHA256 `268ade603180823a259c20f9fa6c441254a3d508ef0bc7eb6c8fd93a1775783d`. The new improvement beyond their exact combination is uniform hyperbolic pseudo-orbit shadowing for finite character cycles without any λ^K rounding amplification, and an averaged modulus trace test at a freely chosen cycle date (no √K loss). Only fixed native holonomy words used. This is not a full arbitrary-rank higher-copy gap: completely diffuse Schmidt spectra remain a possible carrier of actual near-modes.

## 1. Statement

Use actual one-copy traceless operator HS space K^0, Q=Ad U_0, R_l=Ad W_l(0), fixed generating anchors l1=(7,0), l2=(0,1), B=((3,2),(4,3)), L=B^{-T} and λ=3+2√2. There are constants c,κ>0 independent of every dimension bound K≥1, N, and nonzero subspace S⊂K^0 of dim≤K, such that with P its projection and η=max_{T=Q,R_l1,R_l2} ||(I−P)TP||,

  η + N^{-κ/2} ≥ c K^{-3} λ^{-3K}/log N .                       (1)

In particular η≥c' K^{-3}λ^{-3K}/log N uniformly K≤κ log N/(12 logλ), for all large N. This is a fixed one-copy invariant-subspace necessary defect bound, with explicit dependence on growing K, and gives the sharp fixed-K logarithmic order. No dimension-dependent native word estimate is assumed.

For arbitrary finite spectator space E_N and arbitrary spectator unitaries V_Q,V_l, let X∈K^0⊗E_N be unit, let D be the sum of tested product defects at common unit phase ζ and anchors target1, and let ρ=Tr_E |X><X|. Put t=||√ρ||_op, K=ceil(4/t²). Then

  K^{3/2} D + N^{-κ/2} ≥ c K^{-3} λ^{-3K}/log N .                (2)

This applies without any actual rank cap on ρ. For Schmidt rank≤K_0 (K_0 in (1)'s range), the same extraction using s_1≥1/√K_0 gives D≥c K_0^{-9/2} λ^{-3K_0}/logN. Here and below constants may depend on fixed native input, not K_0. For a general collective tested vector with a chosen factor's traceless weight w>0, apply the same bound to normalized traceless-factor projection (operator rank not increased, residual divided by √w); the left D term in (2) is then K^{3/2}D/√w and t refers to the normalized traceless-factor reduced state. In particular with w uniformly positive and D=o(1/logN), t→0; with D≤C N^{-a} for any fixed a>0, t²≤C_a/logN. This strengthens the finite logarithmic-scale estimate and gives a quantitative effective Schmidt delocalization condition even at arbitrary actual rank, while not excluding diffuse large-rank modes. Orthogonality to the scalar tensor line for any r gives some factor w≥1/r; no claim of substantial w for every factor unless additional structure available.

## 2. Quadratic compression and fixed native words, absolute constants

Let J:S→K^0 be inclusion, d=dim S≤K. For every physical unitary T, forward/backward leakages coincide by singular values of the square compression. If a_U,a_V are forward leakages, then exact compression error

  J*UVJ−(J*UJ)(J*VJ)=J*U(I−P)VJ

has norm≤a_U a_V. Product leakage ≤sum of individual leakages, hence a fixed-word compression difference ≤sum pairwise leakage products. Polar of invertible square compression changes by ≤a_U² and actual physical intertwiner error ≤a_U+a_U². These are precisely the already proved quadratic formulas (3)–(5) of the sharp-log companion; constants depend only on word lengths, not d.

Use the fixed-word expression for primitive e1 from l1−3Bl2+9l2, e2=l2, and fixed native holonomy multiplication/inverse and exact covariances. All words used here and below are fixed: obtain basis R_ei, compare their commutator and Q-conjugations with the corresponding fixed words for Be_i, and generate l1=7e1, l2=e2. No B^j growing-period actual holonomy comparison required. Thus choose one absolute κ>0 and C such that the unitary polars q,u,v of actual compressions Q,R_e1,R_e2 have physical intertwining error ≤C(η+N^-κ), and **internal** commutator/covariance errors

  ||uv−vu||, ||q u q*−u³v⁴||, ||q v q*−u²v³|| ≤ ε=C(η²+N^-κ). (3)

When η is not small enough for polar or fixed-word leakage normalization, inequality (1) with inverse-power term already trivial for sufficiently small absolute c. In (3), native full operator errors compress with no increase, and fixed-product compression and polar errors are quadratic, not linear. This step is uniform in d, with the exact source proof as above.

## 3. Character cycles with only K³λ^{2K} stabilization factor

Diagonalize u; cluster eigenphases by connected edges chord distance≤√ε, cluster diameter≤K√ε and between-cluster distance>√ε. Replace each cluster phase by one representative, producing u' within K√ε of u. Cross-cluster entries of v have modulus≤√ε by commutator bound; erase (operator change≤K√ε), polar-normalize blocks to obtain exactly commuting u',v' with error O(K√ε). This requires K√ε small and follows under the later stronger smallness hypothesis. In common eigenbasis write characters x_i∈T²; covariance (3) then gives the two entrywise weighted mismatch bounds for q_{ji} with numerator ≤C K√ε as in prior sources.

Hall matching on edges |q_{ji}|≥1/(2d): if s columns had fewer than s neighboring rows, mass on those rows ≤s−1, mass on others ≤sd/(4d²)≤1/4, contradiction to column norm sum s. Hence a permutation π with every selected coefficient at least 1/(2d). Consequently

  dist_T²(x_{π(i)}, L x_i) ≤ C K²√ε .                            (4)

**Uniform periodic shadowing** replaces accumulated λ^K rounding. Fix a permutation cycle of length p≤K, take arbitrary real torus representatives x_j, j mod p, and integer n_j such that e_j=x_{j+1}−Lx_j−n_j has sup norm≤C K²√ε. Extend x,e,n periodically to all integer dates. Let e_j^s,e_j^u be the real stable/unstable projections for fixed hyperbolic L (bounded projection norm). Define periodic real corrections

  d_j^s=−Σ_{k≥0} L_s^k e^s_{j-1-k},
  d_j^u= Σ_{k≥0} L_u^{-k-1} e^u_{j+k},   d_j=d_j^s+d_j^u .

Geometric series converge absolutely with bound ||d_j||≤C_L max||e_j|| uniformly in p. Direct index shift gives d_{j+1}−L d_j=−e_j. Therefore y_j=x_j+d_j satisfies y_{j+1}=L y_j+n_j, including wrap, and descends to exact periodic y_j∈Fix(L^p) on torus, with distance≤C K²√ε to x_j. No λ^p error factor. This is an elementary finite hyperbolic difference equation, not an actual long-time Egorov estimate.

Each periodic center has rational coordinate denominators dividing |det(L^p−I)|=λ^p+λ^-p−2≤λ^K. Hence distinct members of E_K=⋃_{p≤K}Fix(L^p) have at least one circle coordinate separated by λ^{-2K}; chord separation ≥c λ^{-2K}. Every nonzero member has a primitive coordinate phase differing from 1 by at least c λ^{-K}. Replace the commuting matrices by U_y,V_y of assigned exact character phases, error O(K²√ε). Covariance products still have errors O(K²√ε), fixed monomial degree. For q_{ji} with y_j≠L y_i, one of two weighted mismatch coefficients is separated by ≥c λ^{-2K}; thus its entry≤C K² λ^{2K}√ε. Remove all such entries, changing operator norm by ≤C K³ λ^{2K}√ε. The retained blocks S_y→S_{Ly} are square from the exact selected permutation, invertible when this error is small, and blockwise polar gives exact unitary q' mapping these character spaces, within twice that norm error of q.

Together with (3), physical intertwiners are bounded by

  ||QJ−Jq'|| + Σ_i ||R_ei J−J C_{e_i,y}|| ≤ δ,
  δ=C K³ λ^{2K}(η+N^-κ/2).                                     (5)

If any smallness condition used above fails, δ exceeds a fixed positive constant (increase C), which already implies (1). Thus all estimates either hold or the desired lower bound follows. This explicit constant tracking does not depend on unknown Floquet eigenphase separations or actual Hilbert dimension.

## 4. Average the periodic modulus cost, choose a favorable date

Pick an occupied S_y and a unit eigenvector v for q'^p on S_y, p the exact period≤K, eigenphase ξ; F_j=J q'^j v unit traceless, F_{j+p}=ξF_j. Exact one-step intertwining gives QF_j≈F_{j+1} with error δ and primitive phased anchors at y_j=L^j y, uniformly all j. Generate original anchors by only fixed words, errors O(δ+N^-κ), absorb in δ. If y=0, p=1 and actual phase-uniform one-copy gap TRACE1551 gives δ≥c/logN (stronger than needed).

For y≠0, both physical matrix moduli sequences M_j=|F_j|, M'_j=|F_j*| are exactly periodic, HS norm one. The actual modulus Lipschitz bound and phase-independence of modulus give one-step temporal residuals Q M_j−M_{j+1} and unphased original-anchor residuals ≤C δ, similarly for M'. Project off the scalar line (commutes all tests), giving traceless Y_j,Y'_j. Normalize periodic DFT Ŷ_ω=p^-1 Σ_jω^-j Y_j, and similarly for Y'. Then (Q−ω)Ŷ_ω equals DFT of temporal residual, anchor residuals are DFTs of anchor residuals. Apply squared TRACE1551 to each frequency and sum, cyclic Parseval giving

  p^-1 Σ_j (||Y_j||²+||Y'_j||²) ≤ C (log N)² δ² .               (6)

This is the crucial average, **not** a bound at a prescribed j=0 with √p factor. Choose any date j where the summed squared moduli defect is no greater than this average. Every y_j on the nonzero orbit is nonzero, denominator≤λ^K, so the chosen date still has some primitive phase α with |1−α|≥c λ^-K. Positive Pythagoras replaces its two moduli by I/√N with error O(logN δ); Schatten Hölder then ||F_j F_j*−I/N||_1+||F_j*F_j−I/N||_1≤C logN δ. For W_ei corresponding to α, true primitive phased defect ≤δ; exact cyclic trace identity as in the two prior sources and actual normalized nonzero primitive trace bound b_*>0 yield

  c λ^-K ≤ |1−α| |Tr W_ei|/N ≤ C log N δ .                     (7)

No denominator loss √K, and no need any higher-copy gap. Combine (5),(7) (zero branch stronger), obtaining (1). Explicit absorption of N^-κ/2 for K≤κ logN/(12 logλ) uses RHS≥c K^-3 N^-κ/4/logN, much larger than N^-κ/2. Uniform constants independent K.

## 5. Arbitrary spectator and effective rank cutoff

For unit pure X∈K^0⊗E_N, identify with rectangular matrix from spectator to first factor. Modulus selfadjoint dilation and spectator unitary/scalar cancellation give ||T√ρ T*−√ρ||_HS≤√2 D for each test. Let σ=||√ρ||_op=t, K=ceil(4/t²). At most K eigenvalues of √ρ at least t/2, by HS norm one. In interval [t/2,t], divide at eigenvalues and endpoints; an open gap has length≥t/(2(K+1))≥c K^-3/2. Choose interior cutoff, projection nonzero of rank≤K. In basis of √ρ, off-block [√ρ,T] entries multiply T entries by these spectral gaps. Thus forward leakage op≤HS leakage≤C K^{3/2}D, independent ambient/spectator dimension; apply (1). This proves (2). For exact rank≤K_0, the simpler gap between consecutive s_j (including s_(K0+1)=0)≥1/(K_0√K_0); same calculation with K_0 works. If no rank cap and w>0 traceless projection on chosen factor, normalized projection commutes tested physical operators and has residual ≤D/√w; apply (2) to that law and its reduced-state σ.

If w≥w0>0 and D=o(logN^-1), any fixed positive lower bound on t forces bounded K and contradicts (2). For D≤C N^-a and uniform w≥w0, let a0=min(a,κ/2)>0. If t²≥C'_a/logN for sufficiently large C'_a, then K≤c_a logN with 3c_a logλ<a0/2. LHS of (2)≤O((log N)^{3/2}N^-a0), RHS≥c (log N)^-4 N^-a0/2, contradiction. Thus t²≤C_a/logN. Reduced von Neumann entropy at least −log max eigenvalue is then ≥loglogN−O(1). For two-copy true Haar complementary modes, scalar×scalar sector zero and one-copy gap controls scalar×traceless pieces O(logN D); as in prior quantified source, normalized traceless×traceless projection only changes reduced densities by o(1/logN) under inverse-power D, so the corresponding original maximal Schmidt weights satisfy same order in both opposite pairings.

**Boundary.** Arbitrary rank is allowed only in this concentration/entropy restriction. Flat high-rank reduced spectra (e.g. identity divided by a large dimension) do not furnish a useful small cutoff; the resulting exponential-in-effective-rank RHS is then tiny and does not prove a global collective gap. Model-independent pure states can have such marginals, and this calculation provides no physical exclusion of that regime. The novelty is explicit growing-rank leakage bound from quadratic compression + uniform periodic shadowing + averaged periodic modulus test; Hall threshold and arbitrary spectator cutoff already credited to 268ade60. No full higher-copy, fixed-pin BGS or growing-degree broad monitored theorem. Independent finite controls and Lean arithmetic to follow; exact analytic review required before adoption.
