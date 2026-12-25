# Exact spectral revival with every fixed-power finite total band asymptotically mixed: a nonnative information obstruction

**Registry:** BGS-TRACE-1288.

**Theorem.** At the same dimensions N=41^n and bare metaplectic Pell clock T_N=5N/41 as the native problem, there exists a deterministic sequence U_N^c unitarily conjugate to the exact bare M_N such that for the actual modular Weyl total-label projections P_R (|total w|∞≤R), every fixed integer k≠0 and fixed R,
[
 \|P_R(\operatorname{Ad}U_N^c)^{\otimes2,k}P_R-P_{\pi,N}\|\longrightarrow0.\tag{1}
]
Here the notation means Q_c^k=(Ad (U_N^c)^k)^{⊗2}, and P_{π,N} is the exact orthogonal projection onto the two standard pairing invariants. For each R the convergence is in operator norm (not just matrix elements), and there exists a slowly growing R_N and clock cutoff K_N such that (1) is simultaneous for R≤R_N and 0<|k|≤K_N. Hence every nonzero fixed-time compressed step on that complete band loses all complementary norm asymptotically, and arbitrary chronological monitored words in any fixed finite collection of positive clocks and supported subprojections containing the two invariants mix. Nevertheless (U_N^c)^{T_N} is exactly scalar, so |Tr (U_N^c)^{T_N}|=N and the unmarked tensor trace is N^4 at the target Pell scale. The same obstruction persists with simple spectrum and rationally independent projective eigenphases after an arbitrarily small deterministic eigenphase perturbation, yielding |Tr (U_N^c)^{T_N}|/N→1 rather than exact revival.

There is also a stronger translated-block statement: for every fixed k and any possibly N-dependent centers w,w'∈(Z/N)^2, if (w,w')≠(0,0), the norm of a single center-to-center block P_{w',0}Q_c^kP_{w,0} tends to zero in probability for Haar conjugation. The expectation bound used here is uniform over all such choices. We do not claim simultaneous polynomially many centers by this qualitative argument.

This is deliberately NONNATIVE; it does not preserve the physical map or Egorov and in no way gives a native BGS counterexample. Its role is to exclude an inference from all fixed-power strong microscopic mixing, including translated block spreading and generic projective phase simplicity, to an unmarked Heisenberg-time result. No repo edits.

## 1. Arithmetic and the needed primary theorem

Let M_N implement the exact native bare Pell cat symplectic covariance C modulo odd N. For fixed j≠0,
[
 |\operatorname{Tr}M_N^j|^2=\operatorname{Tr}(\operatorname{Ad}M_N^j)
 =\#\ker(C^j-I\bmod N)\le |\det(C^j-I)|.
]
The first equality is the tensor trace identity; the second follows because the ordinary modular Weyl labels are exactly permuted by this quantization, with no phase for the stated native bare convention. The inequality follows from the integer Smith form; hyperbolicity makes C^j-I nonsingular. Thus the unnormalized trace of every fixed nonzero power is bounded independently of N, and its normalized trace tends to zero. The previously exact Pell covariance at T_N gives M_N^{T_N} scalar by irreducibility.

More generally take any deterministic V_N with unitary spectrum, \operatorname{Tr}V_N^j=O_j(1) for every fixed j≠0. Let H_N be Haar on U(N), U_N=H_NV_NH_N^*. Use the primary theorem: James A. Mingo, Piotr Śniady, Roland Speicher, *Second order freeness and fluctuations of random matrices: II. Unitary random matrices*, Adv. Math. 209 (2007), 212–240, DOI 10.1016/j.aim.2006.05.003, arXiv:math/0405258 (direct primary PDF https://arxiv.org/pdf/math/0405258). Specifically Theorem 3.15 asserts asymptotic second-order freeness of independent families A_N and H_N B_N H_N^* when both families have second-order limit distributions and are independent of Haar H_N. Definition 3.5 gives convergence of all first normalized moments, second unnormalized trace cumulants, and vanishing all higher cumulants; Definition 2.5(3) gives the cyclic reverse-orientation spoke formula for second cumulants of centered cyclic alternating words. These exact three provisions have been checked in the primary PDF (Theorem 3.15 p.26, definitions pp.8,13 in the manuscript PDF's printed numbering). Only this theorem, not a numerical random-matrix conjecture, is used.

Let W_v denote ordinary symmetric Weyl matrices, normalized Hilbert-Schmidt orthonormal, W_0=I, W_v^*=W_{-v}. Fix k≠0. For v,u≠0 define the unnormalized complex coefficient
[
 Z_{vu}=\operatorname{Tr}(W_v^* U_N^k W_u U_N^{-k}),
 \qquad a_{vu}=Z_{vu}/N.
]
The a-array is the unitary matrix of Ad U_N^k acting on the full Weyl operator space for normalized HS inner product.

For any bounded finite list of possibly N-dependent Weyl labels, subsequentially all deterministic normalized trace moments of the corresponding W's and adjoints converge: each fixed monomial is uniformly bounded in normalized trace, hence use compactness and a countable diagonal. As deterministic matrices, all their trace cumulants of order≥2 vanish identically. The second family V_N^k,V_N^{-k} has all normalized trace moments convergent to the Laurent Haar moments by the arithmetic above, and all higher cumulants zero. The two deterministic families and H_N satisfy the primary theorem exactly. In their second-order limit distribution the W_v^*, W_u, U^k, U^{-k} are individually centered, and alternating across the two algebras.

The unnormalized means actually vanish uniformly: conjugation invariance makes E Ad U_N^k scalar on the traceless matrices (the irreducible adjoint representation of U(N), or the elementary matrix-unit commutant argument). The scalar there is (|Tr V_N^k|²−1)/(N²−1), from the full Ad trace after subtracting the identity line. Therefore E Z_{vu}=N δ_{vu} (|Tr V_N^k|²−1)/(N²−1)=O_k(1/N).

For the covariance with conjugation, cyclically rewrite \overline{Z_{v'u'}} as Tr(W_{v'} U_N^k W_{u'}^* U_N^{-k}); in the reverse-orientation spoke pairing only one matching of the two alternating algebras survives, because the other matching pairs U^k to U^k and U^{-k} to U^{-k}, whose normalized traces vanish. The surviving pairing equals tr_N(W_v^*W_{v'}) tr_N(W_u W_{u'}^*)·1·1. For the covariance without conjugation the same argument pairs W_v^* to W_{v'}^* and W_u to W_{u'}, giving opposite labels. Precisely, along the deterministic-label subsequence,
[
 E Z_{vu}\overline{Z_{v'u'}}-\delta_{vv'}\delta_{uu'}\to0,
 \quad
 E Z_{vu}Z_{v'u'}-\delta_{v,-v'}\delta_{u,-u'}\to0.\tag{2}
]
One may further pass to a subsequence with these finitely many discrete delta conditions constant. All mixed cumulants of order≥3 for the Z's and their conjugates tend to zero by Definition 3.5. Thus the limiting joint moments of any finite list are exactly centered complex Gaussian Wick moments with (2). In particular a family of distinct pairs modulo simultaneous negation, none self-opposite, has independent circular complex Gaussian limits of variance 1. Every nonzero modular label is distinct from its opposite since N odd.

These assertions hold **uniformly** over all choices of the given finite number of labels: otherwise choose a violating sequence of labels and N, extract the deterministic trace moment subsequence and constant discrete delta conditions as above, and obtain convergence contradiction. Even moments of any fixed order of individual Z are uniformly bounded by the same argument; Hölder gives uniform bounds on mixed absolute moments. This uniformity is not a claim of an explicit convergence rate.

## 2. Exact zero-total block: fourth Schatten moment

Let d=N²−1 index all nonzero Weyl labels. In the exact total-zero block, basis vectors W_v⊗W_{-v} give
[
 (P_{0,0}Q_c^kP_{0,0})_{vu}=|a_{vu}|²
]
since Ad preserves the adjoint operation. The v=u=0 entry is isolated 1. On the nonzero labels the matrix P=(|a_{vu}|²) is exactly doubly stochastic, by unitarity of Ad and its isolated scalar line. Its constant vector is the second pairing invariant (the nonzero part of the full Casimir). Let J_d=d^{-1}11^*.

Use the Schatten fourth moment:
[
 E\operatorname{Tr}((P^*P)^2)=N^{-8}\sum_{v,v',u,u'\ne0}
 E|Z_{vu}|²|Z_{vu'}|²|Z_{v'u'}|²|Z_{v'u}|².\tag{3}
]
For generic choices v'≠±v and u'≠±u, the four coefficient pairs are distinct modulo simultaneous negation, so their joint limit comprises four independent circular normals and the product of squared moduli has expectation tending uniformly to 1. The exceptional set has O(d³) choices (fix the other labels, at most two choices for v' or u'), each expectation uniformly bounded by the eighth moments in §1. Since N^{-8}d^4→1, (3) tends to 1. Exact stochasticity gives P=J_d+(I−J_d)P(I−J_d), hence
[
 E\|P-J_d\|^4\le E\operatorname{Tr}((P^*P)^2)-1\to0.
]
This proves the nonzero block's norm mixing, including the exact two physical invariant lines rather than only entrywise mixing.

## 3. Every translated center block

The Weyl block from total label w to w' has entries indexed by v,u∈(Z/N)^2:
[
 B_{vu}^{w',w}=a_{vu}a_{w'-v,w-u}.
]
This is an exact tensor identity, with the same normalization as §2, not a random-sign approximation. The only exceptional scalar-leg rows are v=0,w' and columns u=0,w. Since Ad fixes the scalar line, when one center is zero but not the other these rows/columns vanish; when both centers are nonzero, they are isolated corresponding diagonal entries of magnitude |a_{w',w}|, which tend to zero in mean fourth power uniformly by §1. (The zero-to-zero case was handled in §2.) Remove these at most two rows and columns.

For (w,w')≠(0,0), write Tr((B^*B)^2) as the sum of B_{vu}\bar B_{vu'}B_{v'u'}\bar B_{v'u} (equivalently its conjugate), over the remaining four labels. On replacing each B by its pair of Z factors divided by N², this is N^{-8} times a sum of eight complex factors with conjugations.

The genericity count is uniform over w,w'. In the row list v,v',w'−v,w'−v', require that all indices be distinct modulo sign except the forced opposite partners when w'=0. In the analogous column list u,u',w−u,w−u' impose the same condition. Any nonforced equality or opposite equality either determines one of the two free labels from the other, or constrains a free label by 2v=w' (or 2v=−w', etc.), with at most one solution because 2 is invertible modulo odd N; forced identities are only the stated opposite partners. Thus at most O(N^6) of O(N^8) quadruples are exceptional, uniformly even at prime-power composite N. Removing scalar rows and columns also costs O(N^6).

On the generic set, all eight ordered coefficient pairs are distinct modulo simultaneous negation: crossing between two rectangle corners would violate one row/column distinctness condition; within each corner the two factors are not equal or simultaneously opposite because at least one of w,w' is nonzero. Consequently the joint limit of the eight distinct coefficients is independent centered circular Gaussian, and their product (each variable appears once with either conjugation) has expectation 0, uniformly by §1. Exceptional expectations are uniformly bounded by Hölder and eighth moments. Therefore
[
 E\operatorname{Tr}((B^*B)^2)\to0
]
uniformly over all nonzero center pairs after removing the scalar rows/columns; the latter have mean fourth norm tending to zero already. The operator norm is bounded by this Schatten fourth moment to the power 1/4. This proves the advertised uniform expectation and probability bound for every single translated block, no assertion of joint control of all N^4 block pairs.

## 4. Deterministic sequence; all fixed powers and bands; robust revival

The finite fixed centered band P_R is the exact orthogonal sum of (2R+1)^2 total centers for sufficiently large N. Its compression of Q_c^k is a finite block matrix; its complement to P_{π,N} has norm bounded by the sum of the finitely many block norms controlled in §§2–3. Hence for each fixed R and k this norm tends to zero in probability over H_N. The same holds for any fixed finite list of possibly N-dependent arbitrary centers, using the uniform block statement, with the invariant projection only if the zero center is included.

For each positive integer j, consider all 0<|k|≤j and 0≤R≤j. The finite union probability that any of these norms exceeds 1/j tends to zero. Choose increasing deterministic thresholds n_j such that for every n≥n_j this union probability is less than 1/2. At each N=41^n choose one Haar-group element H_N in the nonempty complementary good event for the largest j with n_j≤n (choose n_j strictly increasing to infinity). This deterministic selected sequence proves (1), with cutoffs K_N=R_N=j(N)→∞; no uniform polynomial speed is asserted. Negative k could also be obtained by adjoints. If a monitored projection W lies in P_R and contains both invariants, compression WQ_c^kW on the invariant orthogonal complement has norm bounded by the P_R estimate. Similarly W'Q_c^kW for two such projections. Thus arbitrary products of fixed-clock factors and such monitors exponentially contract the complementary norm, for sufficiently large N, without need to choose random histories.

With V_N=M_N, U_N^c=H_NM_NH_N^*, the bare Pell scalar revival remains exact, independent of the choice of H_N. The unmarked tensor trace at T_N equals |Tr(U_N^c)^{T_N}|^4=N^4 in the exact finite system. This is the same scale T_N~N as the native obstruction clock.

For optional simple and projective phase-independent spectrum, choose V_N diagonal in a bare eigenbasis with every eigenangle shifted by <N^{-3} from the bare one. The shifts can be chosen so 1 and the N−1 projective phase differences divided by 2π are rationally independent: the forbidden countably many affine hyperplanes cannot fill any open box, and equality of eigenphases is among the forbidden relations. Then \|V_N−M_N\|≤N^{-3}; normal functional calculus (or a telescoping power estimate) gives \|V_N^j−M_N^j\|≤|j|N^{-3} and the unnormalized trace difference ≤|j|N^{-2}. All assumptions in §1 still hold. The same deterministic selection argument gives (1), now for a simple spectrum with no nontrivial exact projective rational relations. At the actual Pell clock \|V_N^{T_N}−M_N^{T_N}\|≤T_N N^{-3}=O(N^{-2}), hence the normalized trace modulus tends to 1. Thus even global eigenphase genericity interpreted only qualitatively at each N cannot repair the missing uniform-time inference.

**Scope:** this is an isospectral (or asymptotically isospectral) comparison sequence chosen using a global Haar change of basis. It is not generated by the native fixed Hamiltonian, does not assert its Egorov/holonomy/phase structure, and cannot falsify native spectral universality. It proves an information barrier specifically for all *fixed clocks* and bounded total-band operator mixing plus arithmetic dimensions and qualitative phase independence, no matter how complete that microscopic mixing. A growing clock as large as the unmarked target, or genuinely native phase information, is indispensable.
