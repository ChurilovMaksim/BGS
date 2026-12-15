# Corrected crossed-quartic Ward localization at the actual midpoint chord

**BGS-TRACE-767.** This uses the [explicit corrected lift](physical_native_corrected_prequantum_bridge.md) and its [marked graph trace](physical_native_corrected_prequantum_marked.md). It proves collective cancellation for smooth tests supported a fixed distance from the *actual* marked chord resonance. No interpretation as a sharp bare-deck cutoff, evaluation of the resonant contribution, or claim about the full form factor.

## 1. Exact cut multiplier

Let h=1/N, ε=√h, and use ordinary-half Weyls W_d. In the split space guide W_d^♯ acts by exp(iπd·x) times u(x+hJd). For integer a introduce the physical multiplication by e(a·(x+hJd/2)), where e(t)=exp(2πit). It weights the marked midpoint x+hJd/2 without changing the map. Exactly
\[
 M_{e(a\cdot(\,\cdot+hJd/2))}W_d^\sharp
 = e^{i\pi h\sigma(a,d)} M_{e(a\cdot x)} W_d^\sharp
 = W_{d+a}^\sharp e^{\varepsilon S_a}.
\]
Here M_{e(a·x)}=W_a^♯ e^{ε S_a}; the Weyl composition supplies e^{-iπhσ(a,d)}, cancelling the prefactor. The mark is unchanged on the vertical variables. Thus, for fixed N,j,d,a, the same exact graph trace with this multiplication yields the same marked orbits with the Fourier midpoint multiplier. Absolute size of the graph-to-simplified stationary error is O(.54^j), uniformly in a,d, because the Fourier multiplier has modulus one on the real slice. For finite N,a the multiplication is bounded on both required spaces; the Fourier shift in the packet transform costs at most exp(Cε|a|). Thus arbitrary fixed N,a also satisfy the same heat comparison, without a uniform-in-a heat error. Write p_j^[a](d) for the normalized simplified corrected periodic trace with this midpoint harmonic, and p_j(d)=p_j^[0](d).

## 2. Auxiliary partial trace with no central dimension loss

Write H_δ=C^N⊗K_δ with auxiliary K_δ independent of N, and choose η=.001. The bare radius gain and the same Duhamel estimates as in TRACE-765 §D actually give E_ε,E_0:H_{−η}→H_η uniformly bounded, with difference O(ε) there: the bare result begins from H_{−.02} and enters H_{+.02}; starting beyond H_0 is not necessary for the kick hierarchy. The uniform contour bounds are used only on H_0. The band projector Π_ε maps H_0→H_η and H_{−η}→H_0, with difference from Π_0 O(ε) in both norms, by the two representations
\[
 \Pi_\varepsilon=\frac1{2\pi i}\oint_{\partial A} w^{-1}E_\varepsilon(w-E_\varepsilon)^{-1}\,dw
 =\frac1{2\pi i}\oint_{\partial A} w^{-1}(w-E_\varepsilon)^{-1}E_\varepsilon\,dw,
\]
where the annular I/w integral cancels. Set R_ε=Π_ε J(CΠ_εJ)^{-1}, L_ε=CΠ_ε and B_ε=Φ E_band Φ^{-1}, Φ=C|_band. Then R_ε:C^N→H_η, L_ε:H_{−η}→C^N, and their differences from R_0,L_0 are O(ε) in these same norms. The band power E_ε^jΠ_ε=R_ε B_ε^j L_ε and ||B_ε^j||≤C for cN≤j≤CN by the TRACE-765 identification \(U+O(N^{-2})\). No power expansion in ε on growing time intervals is used. The inner part factors E_ε(E_ε^{j−2}Q_ε)E_ε and is O(2^{−j}) from H_{−η} to H_η for j≥2.

For T:H_{−η}→H_{η/2}, viewed as a nuclear operator on H_0, let T_aux be its unnormalized auxiliary partial trace. If i_+:K_{η/2}→K_0 and i_-:K_0→K_{−η} are the fixed HS inclusions, and (g_r) any orthonormal basis of K_0, then for central x,y
\[
 \sum_r|\langle x\otimes i_+^*g_r,T(y\otimes i_-g_r)\rangle|
 \le \|x\|\|y\|\|T\|\|i_+\|_2\|i_-\|_2.
\]
Consequently ||T_aux||≤C||T||_{−η→η/2}; the C has no guiding N factor. Also Tr_{H_0}(W_d^♯ T)=Tr_{C^N}(W_d T_aux) by absolute convergence. The HS inclusion constants are fixed by the auxiliary packet kernels and vertical weights, not their product with C^N.

The real displacement e^{tS_a} shifts the Gaussian packet centers by O(|t||a|) exactly with unimodular factor; hence on any single admissible radius it costs ≤exp(C|t||a|). The differential generator S_a has size C|a| across any fixed positive radius gap, by the linear packet kernel bound. Integrating the Taylor remainder gives
\[
 \|e^{\varepsilon S_a}-I-\varepsilon S_a\|_{\eta\to\eta/2}
 \le C\varepsilon^2|a|^2 e^{C\varepsilon|a|}.
\]
Parity in the real transverse coordinate is unitary on all K_δ, commutes with E_0, and makes S_a odd. Thus the partial trace of S_a R_0 B_ε^j L_0 is zero for any central B_ε^j; we do not suppose E_ε^j is parity even. The two smoothed band-leg differences cost O(ε) each, with the other leg and B_ε^j uniformly bounded. This proves
\[
 \|[(e^{\varepsilon S_a}-I)E_\varepsilon^j]_{\rm aux}\|
 \le \frac{C(1+|a|)^2 e^{C\varepsilon |a|}}{N}
 \quad(cN≤j≤CN).
\]
The inner part was absorbed using the bilateral O(2^{−j}) bound and the exact displacement norm. The trace identity and normalized central Weyl Parseval now give the collective comparison
\[
 \| p_j^{[a]}(d)-p_j(d+a)\|_{\ell^2(d\bmod N)}
       \le \frac{C(1+|a|)^2e^{C|a|/\sqrt N}}{N}.            \tag{W1}
\]
A shift d+a may leave the chosen representatives; the resulting ordinary-half Weyl sign changes neither orthogonality nor the ℓ² estimate. The two simplified graph errors contribute only O(N·.54^j). This is an exact smooth-cut estimate before squaring, not an orbitwise Taylor expansion with uncontrolled total mass.

## 3. Ward shift of the signed quartet

Let v range over the centered full modular representatives. In the crossed quartet use k=floor(m/2), ℓ=ceil(m/2), j_i=(k,ℓ,k,ℓ), s_i=(-I,I,-R,R), R(q,p)=(q,−p), with the latter two traces conjugated. Write ε_i=(+,+,−,−), where exponents here indicate whether or not to conjugate, not reciprocals. Put d_i=s_iv. The raw flag signs (−1)^{d_{i,1}d_{i,2}} cancel in this quartet, so ordinary W notation is sufficient. For a quadruple of marked orbits, with x_i their exact midpoints, put
\[
 \Gamma=\sum_i \epsilon_i s_i^{T}x_i\bmod\mathbb Z^2.
\]
It is the exact crossed twist gradient by the marked stationary-action envelope identity. To avoid any endpoint-chart convention, take ψ a fixed C^1 cutoff in one integer-lift chart of v/N, extended periodically after vanishing near its boundary. The argument also allows ψ=1 since the pure chord is intrinsic modulo the lattice: changing a v lift by Nn changes the midpoint sum by (1/2) Σ ε_i s_i^T J s_i n=2 Jn, an integer.

Let Q_m^ψ[b] be the weighted sum over v and all corrected marked orbit tuples with cutoff ψ(v/N) and Fourier multiplier e(b·Γ). By §1 it is exactly the product of the four normalized cut traces p_{j_i}^[s_i b](s_i v), conjugating the latter two. Apply (W1) to replace them by p_{j_i}(s_i(v+b)). Their unweighted product is periodic in v+b: for d=(k,l), W_(d+N(r,s))=(-1)^{ks+lr+Nrs}W_d; s_i are only coordinate sign flips, and all four signs are equal modulo 2 so cancel. Reindexing recovers Q_m^ψ[0] with ψ((v-b)/N) instead of ψ(v/N).

For fixed b, the ℓ²-norm of each trace vector is O_b(1). Outside the sole exceptional modular v=−b, all shifted unweighted traces and all cut traces are o(1) in ℓ∞, uniformly in Heisenberg clocks, by the TRACE-766 off-zero Weyl bound and (W1). Telescoping the product on that complement costs o_b(1/N) by one ℓ² error and the ℓ² norm of the other three factors, bounding two by ℓ∞. At the exceptional label all shift traces are p_k(0) or p_ℓ(0), within O(1/N) of the physical z; (W1) is an error O_b(1/N) per label. Its product error is at most C_b/N (|z_k|²+|z_ℓ|²+N^{-2}) since |z|≤1. The actual Abel estimate on the half-clock sum O(N/logN) controls the total exception cost. For the reindexing cutoff difference use C_ψ min(1,|b|/N), and outside v=0 bound the quartet ℓ¹ by two ℓ² and two o(1) ℓ∞ norms. Its exceptional v=0 is controlled by the same scalar trace-energy estimate. Thus
\[
 \sum_{5N/4\le m\le7N/4}|Q_m^\psi[b]-Q_m^\psi[0]|=o_b(1). \tag{W2}
\]
Uniform domination for all b follows from ℓ² norms and (W1), without any offzero gain:
\[
 \sum_m |Q_m^\psi[b]-Q_m^\psi[0]|
 \le C_\psi(1+|b|)^8 e^{C|b|/\sqrt N}.
\tag{W3}
\]
For the cutoff reindexing use N min(1,|b|/N)≤|b|. For the fourfold product use the ℓ² error on the changed factor and ℓ² upper bounds (hence also ℓ∞ bounds) on the other three; one factor of 1/N from (W1) pays all clocks. Alternatively for very large |b| the trivial total bound e^{CN} holds independently of b, because each orbit coefficient has modulus O(5^{−j/2}) and its orbit count is ≤λ^j, and the Fourier midpoint multiplier is modulus one.

## 4. Genuine off-resonant collective cancellation

Suppose χ on the chord torus has Fourier decay |χ̂_b|≤C_χ exp(−c_χ |b|^β) with fixed β>2/3. Define Q_m^ψ[χ] directly as the signed orbit-tuple sum with multiplier χ(Γ). At each N the Fourier interchange is justified by absolute convergence against a finite orbit sum. For |b|≤N^{3/2}, we have |b|/√N≤N^{1−3β/2}|b|^β; for all sufficiently large N the exponential cost in (W3) is absorbed into half the Fourier decay. Thus (W2) and dominated summation apply here. For |b|>N^{3/2}, the uniform absolute orbit bound e^{CN} is beaten by exp(−c' N^{3β/2}). Therefore
\[
 \sum_{5N/4\le m\le7N/4}
   |Q_m^\psi[\chi]-\chi(0) Q_m^\psi[0]|=o(1).
\tag{W4}
\]
This handles every bounded clock weight and any fixed nontrivial chart localization ψ. Gevrey cutoffs with this property can have fixed compact support away from Γ=0: a standard elementary construction uses e^{-t^{-p}} for t>0, zero for t≤0, with p>2. On relative complex circles of radius ct, Cauchy gives derivative bound C^r r! sup_t t^{-r}e^{-c't^{-p}} ≤ C'^r (r!)^{1+1/p}, and periodic products of such bumps have Fourier decay with β=p/(p+1)>2/3 by optimizing repeated integration by parts. Such χ has χ(0)=0, so its entire signed nonresonant contribution is o(1).

No hard classifier in the *bare discrete deck* is estimated by (W4): Γ is the actual midpoint chord, although it is uniformly within O(τ) of the bare chord. No claim for shrinking chord windows, the resonant value of the crossed quartic, or the full form factor.

See the [finite verification receipts](../../evidence/research/20261215_corrected_prequantum/README.md). The replay does not test the operator-norm estimates, the Ward limit, or the resonant term.
