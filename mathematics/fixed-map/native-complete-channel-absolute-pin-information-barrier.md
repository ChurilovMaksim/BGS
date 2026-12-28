# Complete compatible Haar-channel norm bounds alone cannot improve the trivial absolute pinned trace bound

**Registry:** BGS-TRACE-1797. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Exact finite-dimensional incompatibility for the actual uniform compatible grid.** This is a direct synthesis of the true per-deck cardinality, the complete-channel frame potential (TRACE1760), and scalar point positivity. It excludes a particular strategy for obtaining even positive pin tightness from complete conditional Haar trace-norm mixing, not scalar signed trace cancellation, marked channels, phase-sensitive geometric information, or BGS itself. No weak-strength assumption, comparison model, or actual moment asymptotic is needed.

## 1. Exact no-gain theorem at every degree and clock

Fix actual N, m, any compatible deck h and the Δ_m genuine return unitaries V_x=B_m(x)W_{Jh} on that uniform fibre; Δ_m=λ^m+λ^(−m)−2 with λ=3+2√2. In balanced degree r ≥1 (no restriction r≤N) write on the normalized-HS representation space K_r=End((C^N)^{⊗r}), dimension d=N^{2r},

    R_r(V)=Ad(V^{⊗r}),
    Φ_r=Δ_m^(-1)Σ_x R_r(V_x),
    Π_r=E_Haar R_r(V),
    a_{N,r}=Tr Π_r=E_Haar |Tr V|^{2r}.

All superoperator traces and Schatten norms here are ordinary unnormalized operator quantities on K_r; the inner product normalization does not change eigenvalues or singular values. The conditional scalar trace-power moment is exactly M_r=Tr Φ_r=Δ_m^(-1)Σ_x |Tr V_x|^{2r}≥0. Each R_r(V_x) fixes Haar invariant vectors pointwise and their orthogonal complement is reducing by unitarity, so Φ_rΠ_r=Π_rΦ_r=Π_r. Hence Φ_r−Π_r is zero on Haar invariant space and an average of unitaries on its complement, with

    ||Φ_r−Π_r||_{op}≤1.                                      (1)

The full frame-potential identity is exact:

    ||Φ_r−Π_r||_{HS}²
       =Δ_m^(-2)Σ_{x,y}|Tr(V_x^*V_y)|^{2r}−a_{N,r}
       ≥ N^{2r}/Δ_m−a_{N,r}.                               (2)

Indeed the Hilbert-space representation is balanced conjugation, so trace of its unitary matrix on K_r is |Tr V|^{2r}; subtracting the orthogonal Haar block removes exactly rank a_{N,r}. Every pair term is nonnegative, and the Δ_m diagonal entries each contribute N^{2r}. This generalizes TRACE1760's r≤N writing with rank r! to the true Haar rank at every r. By (1), each singular value s lies in [0,1], so s≥s², and therefore

    t_r:=||Φ_r−Π_r||_1 ≥ ||Φ_r−Π_r||_{HS}²
                        ≥ N^{2r}/Δ_m−a_{N,r}.              (3)

In particular, for **any correct upper estimate** t_r≤E_r with E_r≥0 we have the exact deterministic constraint

    Δ_m(a_{N,r}+E_r) ≥ N^{2r}.                              (4)

Now consider the common absolute-moment pin strategy at h=0, where x=0 is one genuine sample point V_0=U_N^m. A complete-channel trace-norm bound would imply M_r≤a_{N,r}+E_r (using duality of trace with identity) and scalar positivity on the grid would give

    |Tr U_N^m|² ≤ [ Δ_m(a_{N,r}+E_r) ]^{1/r}.               (5)

But (4) says its right side is at least N², **the trivial physical unitary upper bound**, for every r, m, N and any achievable norm error E_r. Thus there is no nontrivial pointwise absolute trace bound obtainable by combining a complete Haar-channel trace-norm upper estimate with the single atom's uniform-grid positivity and ordinary trace duality alone. This is an exact *method obstruction*, even if one somehow knew the true complete trace-norm error t_r rather than a loose upper bound. It does not imply the complete channel is useless for other tests, nor say the scalar trace M_r is necessarily large: M_r can be much smaller than a_{N,r}+t_r due signed spectral cancellation of Φ_r−Π_r, which (5) ignores. If one manages to estimate the scalar signed trace directly, the sharper entropy pin envelope of the companion theorem becomes relevant.

A corresponding identity for general positive weights p_x is t_r≥N^{2r}Σ_x p_x²−a_{N,r}; at a designated point x*, trace duality and positivity give X_*≤[(a_{N,r}+E_r)/p_{x*}]^{1/r}. Uniform weights make the lower factor exactly N^{2r}. For nonuniform weights the lower bound is instead N^{2r}Σ p_x²/p_{x*}; it need not equal or exceed N^{2r}. This theorem is explicitly about the actual uniform compatible fibres, not an impossibility of all special positive marks. A geometric mark increasing the pin weight or a direct scalar/phase-specific estimate can avoid this exact obstruction, but must be proved separately on the native dynamics.

## 2. Strong relative complete Haar designs at linear degree are impossible on Heisenberg-size compatible grids

The exact Haar rank a_{N,r} satisfies 1≤a_{N,r}≤r! by Schur–Weyl character count. Moreover a_{N,r}/N^{2r}=E_Haar[(|Tr V|²/N²)^r] is nonincreasing in integer r, as its base scalar lies in [0,1]. Thus N^{2r}/a_{N,r} is nondecreasing in r.

Let m/N→c>0, H=log λ. For r_N/N→γ>0, Stirling gives

    log[N^{2r_N}/(Δ_m a_{N,r_N})]
       ≥ r_N log N − O_{γ,c}(N) = (γ+o(1))N log N → +∞.    (6)

Indeed log a_{N,r_N}≤log(r_N!)≤r_N log r_N and log Δ_m=O_c(N), while log(r_N/N)=O_γ(1) eventually. The assumption r_N/N→γ by itself does not give an O(N) remainder around γN log N. Consequently (3) implies t_{r_N}/a_{N,r_N}→∞, with at least this exponential lower scale minus one. In particular neither absolute trace-norm convergence nor even relative trace-norm error bounded by any fixed multiple of the Haar rank is possible at linear degree, for **any** collection of Δ_m return unitaries, actual or otherwise. This sharp obstruction is stronger than an HS lower bound alone because (1) converts HS squared into trace norm. It is an entropy/dimension fact, not a limitation of the weak-kick perturbation method. No claim is made that the scalar trace moments at those degrees cannot match Haar.

For absolute trace-norm error there is also a direct exact lower-degree check. For d≤r the isometric embedding J:K_d→K_r, J(X)=X⊗I^{⊗(r−d)} in normalized HS, intertwines every balanced representation and thus the actual mean and Haar mean for the same return law. Consequently J* (Φ_r−Π_r) J=Φ_d−Π_d, and trace norm decreases under this compression. Absolute trace-norm convergence at arbitrary growing r implies convergence at every d≤r, in particular any linear degree d=ceil(γN) if present, which is impossible by (6). This argument cannot be used to infer relative Haar-rank error at lower degree, because the two Haar ranks differ. The exact monotonicity below handles that stronger topology-appropriate question.

More generally suppose at a sequence r_N the relative error t_{r_N}/a_{N,r_N} is at most exp(o(N)). Then (3) gives

    N^{2r_N}/a_{N,r_N} ≤ Δ_m(1+t_{r_N}/a_{N,r_N}),
    log[N^{2r_N}/a_{N,r_N}] ≤ Hc N+o(N).                   (7)

For every fixed δ>0 take k_N=ceil((Hc+δ)N/log N). Since a_{N,k_N}≤k_N!,

    log[N^{2k_N}/a_{N,k_N}]
       ≥ 2 k_N log N−log(k_N!)
       = (Hc+δ)N+o(N).

If r_N≥k_N on a subsequence, monotonicity of N^{2r}/a_{N,r} contradicts (7), regardless of whether r_N is very large. Hence a necessary sample-size bound is

    limsup (r_N log N/N) ≤ Hc.                              (8)

This applies to absolute t_r→0 as a special case and also to subexponentially large relative errors. It is a necessary condition, not a design construction inside that range. The existing conditional growing-genus window uses much smaller r and is compatible with (8).

## 3. Relation to the scalar entropy envelope and actual missing property

The companion `native-conditioned-moment-entropy-pin-envelope.md` proves a different deterministic implication. If one obtains the **scalar** upper M_r≤a_{N,r}exp(o(N)) at r≈Hm∼HcN, then plain atom positivity gives |Tr U_N^m|²/N≤Hc+o(1), and uniformity across the canonical band yields genuine positive energy boundedness ≤4H. The preceding theorem shows that such scalar linear-degree control cannot be obtained by a complete-channel trace-norm approximation to Haar at relative error exp(o(N)) on the same uniform compatible grid: that complete approximation itself is geometrically impossible by (6)–(8). Even if supplied at allowable smaller degree, the naive trace duality bound (5) is vacuous exactly, not just asymptotically.

Consequently a credible analytic route to the pinned canonical observable must use more than complete conditional Haar-channel trace-norm contraction plus absolute moment atom readout. It may use a truly scalar trace argument exploiting cancellations invisible to complete norm, nonuniform phase-sensitive marked/conditional comparisons tied to the pin, or independent direct native spectral estimates. Neither this obstruction nor the entropy companion identifies such cancellations or the actual canonical limit 8/3. In particular they are compatible with the real possibility that complete conditional weak-operator Haar convergence holds and the pin obeys BGS despite absolute norm barriers; the matrix norm topology and the scalar spectral readout are genuinely different.

Inputs are only the exact true compatible-return fibre and balanced representations (TRACE522/1613), finite uniform frame potential (TRACE1760), already established Haar commutant rank identity and elementary inequalities. No new external theorem or probability model is invoked. Scope valid at literal fixed coupling and all other couplings because no kick approximation enters; conclusion is a rigorous method limitation, not failure of native universality.
