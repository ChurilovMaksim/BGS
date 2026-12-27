# Bilateral conditional entropy yields near-cubic actual logarithmic monitor singular rank with diffuse area joining

**Companion to BGS-TRACE-1817.** Actual TRACE1293 equal-sum joining, positive relative entropy h_rel=2χ−hσ≥2χ−H*. Self-contained conditional information L1 via martingale uniform exponential tails, chain and finite-generator addition, exact bilateral shift distribution; boundary-good cylinder combinatorial cap at physical Gaussian radius N^-1/2+ε with h Hölder, actual TRACE958 Gaussian Gram Schur. Trim incoming mass o(1) preserving qualitative diffuse law and actual positive power estimates, covariance op≤Cβ N^-2-β for β<min(1,bτ(2χ−H*)/H*), numerical β=1−10^-69 by actual TRACE1307 entropy bound. Uniform phase linear near-common rank≥cβ N^{2+β}/logN and no-phase true almost-lossless 2H monitor singular rank≥cβ N^{2+β}; only fixed logarithmic clock, not near-phase eigenvalues, no untrimmed conditional rate or exact pure same-sign quantum flatness, no polylog extension/full BGS.

**Stronger companion; no untrimmed uniform conditional Frostman assumption.** Retain exact TRACE1817 `native-logarithmic-nonpair-packet-filter-high-rank-quasimodes-final.md` SHA56d22155… and the separate phase-uniform/unfiltered/qualitative-purity companion `native-logarithmic-packet-filter-uniform-phase-and-purity-companion.md` SHA75e68f06…. Here a direct conditional entropy proof and bilateral geometric cylinder cap permit trimming a set of incoming packet mass o(1) from the distinguished actual TRACE1293 joining while producing a **polynomial** upper bound on the positive packet covariance. This gives almost cubic genuine complementary logarithmic-time singular rank and a correspondingly large joint near-phase subspace, without changing the proof of quantitative logarithmic residuals, subcritical holonomies, and all-date broad survival. No quantitative rate for untrimmed conditional measures, no claimed exact same-sign pure quantum marginals, and no super-logarithmic lower barrier or pinned BGS law.

## 1. Statement and numerical exponent of the actual map

Let μ=h_*m_area, H_*=log λ, λ=3+2√2. In linear conjugacy coordinates let T=L×L, probability m=μ⊗μ, additive factor s(x_1,x_2)=x_1+x_2, σ=s_*m, and conditional probabilities κ_t of m over t=s(y). The distinguished four-arm joining of TRACE1293 is ν_h=∫κ_t⊗κ_t dσ(t), physically ν=(h^-1)^{×4}_*ν_h. Let χ=h_μ(L)=h_area(F) be the actual area entropy, equal to the area unstable Lyapunov mean by the actual geometric equilibrium and P_L(-φ)=0. TRACE1307's explicit pressure jet gives χ=H_*−V tau²/2−R'(1), 19331<V<19332 and |R'(1)|≤4[.06·10^-183/(1−10^-61)] at tau=10^-80. In particular 0<H_*−χ<10^-155, so the positive relative entropy

    h_rel := h_m(T)−h_σ(L) = 2χ−h_σ(L) ≥ 2χ−H_* >0 .      (1)

Here factors share no assumed smoothness of σ; topological entropy of L is H_*, product entropy h_m(T)=2χ by product mixing, all actual inputs as in TRACE1293/1307. Put b=b_tau=1/(1+10^-70), actual uniform Hölder exponent of h (TRACE1307 grid-coupling bound, underlying native holonomy/Hölder theorem). For **any fixed** exponent

    0<β<min{1, b(2χ−H_*)/H_*}                                (2)

there is a deterministic subprobability ν_N^good≤ν with lost mass o(1) such that its actual rounded product coherent packet covariance satisfies

    ||Ω_N^good||_op ≤ C_β N^{-2−β},    tr Ω_N^good=1−o(1).   (3)

For example β=1−10^-69 meets (2) at the literal coupling, since b>1−10^-70 and 2χ/H_*−1>1−10^-155 (the pressure bound above and H_*>1). All limits are asymptotic, constants and finite onset may be extremely large. No rate of lost mass asserted.

Applying the exact packet filter and positive spectral-projector mechanism of TRACE1817 and its phase companion to this subprob covariance yields for every unit phase z, uniformly, an actual complementary near-phase linear subspace of dimension at least c_β N^{2+β}/log N on which every vector (unit normalized) has common phase and true broad quasimode error O(1/log N), summed growing subcritical holonomy residual squares inverse power, and true monitor almost lossless at all dates ≤2H with H=c log N as before. In particular at least that many singular values of (PQP−z I_E)≤C/log N (not eigenvalues). Without common phase requirement, the unfiltered positive covariance yields at least c_β N^{2+β} genuine complementary broad singular values ≥1−C N^-γ at clock 2H (and corresponding linear subspace with growing subcritical holonomy residual control at its free dates), for constants γ>0 of the unchanged packet proof. Thus at the literal tau one can take ranks near N^{3−10^-69}/log N and N^{3−10^-69}, respectively. These lower bounds are at a fixed small multiple of log N, not at polynomial clocks; no contradiction to strict subcubic upper bounds at much longer clocks (TRACE1318) or to a polylogarithmic half-gap. Selected Gaussian-filtered pure vectors can still realize ν in the same qualitative sense and retain TRACE1817's joint error rates, physically flat individual single-leg marginals and polynomial operator-Schmidt rank, while same-sign full quantum pair flatness of each pure vector is not claimed.

## 2. Self-contained relative conditional information limit

We prove the conditional Shannon-McMillan-type fact needed here directly, rather than invoke an unverified conditional dimension theorem. Work on X=(T²)^2 with T=L×L, invariant mixing probability m=μ⊗μ. The factor σ-algebra \(\mathcal F=s^{-1}\mathcal B(\mathbb T^2)\) is invariant in both time directions, and its conditional measures are κ_t. Choose a finite rectangular grid partition P of X, with every atom of sufficiently small diameter below the expansivity constant of T and boundary m-null. Such a grid exists by shifting its finitely many coordinate faces generically (Fubini on offsets gives zero boundary mass). Likewise choose a finite small rectangular grid partition Q_0 of factor torus with boundary σ-null and diameter below expansivity for L, and let Q=s^{-1}Q_0 on source. Both are finite generators in their respective systems because two-sided identical names keep entire orbits within the expansivity distance, forcing equality. The Borel σ-algebra generated by their two-sided shifts is the full respective one modulo null sets: small atoms and hyperbolic two-ended lifts imply diameters of names on [-m,m] tend uniformly zero, hence ordinary Borel balls are measurable in their generated σ-algebra. In particular \(\mathcal F=\bigvee_{i\in\mathbb Z} T^{-i}Q\) mod null sets.

Write P^[0,n−1]=∨_{j=0}^{n−1} T^{-j}P and define the past P_{past,j}=∨_{i=1}^j T^i P. For y∈X let f_j(y) be conditional information of its single P atom given \(\mathcal F\vee P_{past,j}\): if y∈C∈P, f_j(y)=−log m(C|\mathcal F∨P_{past,j})(y) using a conditional expectation version. Each f_j finite almost everywhere on its actual atom: points in C where the corresponding conditional expectation is zero have m measure zero (integrate 1_C against the zero-expectation event). Martingale convergence for the increasing conditioning σ-algebras gives f_j→f_∞ almost everywhere. Also uniformly in j and u≥0,

    m{f_j>u} ≤ |P| e^{-u}.                                    (4)

Indeed for any atom C and q_C=m(C|conditioning) measurable in that conditioning, m(C∩{q_C<e^{-u}})=∫_{q_C<e^{-u}}q_C dm≤e^{-u}; sum over atoms. The same holds for the limiting conditional expectation. Tail integration gives uniform integrability of f_j, hence convergence in L1. The finite conditional chain rule on actual P names, applied with invariant \(\mathcal F\), gives almost everywhere

    −log κ_{s(y)}(P^[0,n−1](y))=∑_{j=0}^{n−1} f_j(T^j y).       (5)

This is the usual elementary product of conditional probabilities of each next slot given prior slots and the factor; conditional probabilities zero on actual slots occur only on null sets. Invariance of conditioning under T gives the exact index shift to the past at date j. The L1 norm of n^-1Σ_j (f_j−f_∞)∘T^j is bounded by the Cesàro sum of L1 errors→0. Ergodic averages of integrable f_∞ converge in L1 to its integral (ordinary ergodic theorem with bounded truncation and invariant probability). Thus the left information in (5) divided by n tends in L1 to E f_∞. This proves relative conditional information convergence without requiring a pointwise triangular ergodic theorem.

For precision we identify E f_∞ by the finite-generator entropy addition argument, rather than assuming it. Standard Kolmogorov-Sinai generator formula gives rates h(T,P)=h_m(T), h(T,Q)=h_σ(L), h(T,P∨Q)=h_m(T), because P generates source and Q generates factor (or compare by finite entropy approximation of measurable partitions by their finite two-sided names). The finite chain rule therefore gives

    lim_{n→∞} n^-1 H_m(P^[0,n−1] | Q^[0,n−1])
                          = h_m(T)−h_σ(L) = h_rel.           (6)

Since \(\mathcal F\) contains all Q names, H_m(P^[0,n−1]|\mathcal F)≤the numerator in (6). From (5) and L1 convergence, E f_∞≤h_rel. For reverse inequality extend Q window to Q^[-m,n−1+m] for any fixed m≥1. Additional conditioning costs at most 2m log|Q| in entropy, so H(P^[0,n−1]|Q^[-m,n−1+m]) has the same limit rate h_rel. By its own conditional chain rule, stationarity and restriction of conditioning,

    H(P^[0,n−1]|Q^[-m,n−1+m])
               ≤∑_{j=0}^{n−1} H(P | P_{past,j}∨Q^[-m,m]).     (7)

Indeed shifting each date j to zero turns its available Q window into [-m−j,n−1+m−j], containing [-m,m], and earlier P slots into exactly P_{past,j}; replacing a conditioning σ-algebra by smaller one increases entropy. For fixed m, martingale convergence of conditional probabilities and bounded entropy of finite P imply the Cesàro mean on the right tends to H(P|P_{past,∞}∨Q^[-m,m]). Let m→∞; the conditioning increases to P_{past,∞}∨\mathcal F, hence the entropy limit equals E f_∞ (or use (4) for its information integrals). Thus h_rel≤E f_∞, proving equality. This supplies all needed relative entropy addition at these finite generators, not a cited general conditional-SMB theorem. Only elementary martingale convergence, ordinary ergodic theorem and standard finite-generator entropy formula are used.

Consequently for any η>0, the condition

    κ_{s(y)}(P^[0,n−1](y))≤exp[−n(h_rel−η)]                 (8)

holds on a set of m measure→1. We need the **bilateral** version: P^[-n,n]=T^n P^[0,2n]. Equivariance of conditional measures under T and stationarity of m imply the random information −log κ_{s(y)}(P^[-n,n](y)) has exactly the same distribution as the forward 2n+1 name information evaluated at T^-n y. Thus the convergence in L1 of normalized information (and hence measure convergence of high-information good-event) also holds for this bilateral window. No new ergodic theorem for changing starting points is needed. Similarly empirical frequency of visits to a fixed boundary-neighborhood set in [-n,n] has the same distribution as the forward frequency length 2n+1, which converges in L1 to its m mass by ergodicity.

## 3. Trimmed conditional near-ball upper bound at the Gaussian packet scale

Fix β as in (2). Choose fixed small ε>0, entropy slack η>0, and a time coefficient θ>0 with θ<b(1/2−ε), plus boundary bad-frequency u>0 sufficiently small that

    (2θ/H_*) (h_rel−η−u log|P|) > β.                          (9)

Possible because β<b h_rel/H_* (and 2θ can approach b from below). Choose a fixed positive boundary tolerance δ_b such that the m mass of its closed δ_b-neighborhood of ∂P is <u/2, by boundary-null and regularity. Put physical packet-comparison radius r_N=N^{-1/2+ε} and n_N=floor(θ log N/H_*). Both n_N→∞ and r_N→0. Define good incoming linear pair set G_N of points y satisfying BOTH:

 (i) κ_{s(y)}(P^[-n_N,n_N](y))≤exp[−(2n_N+1)(h_rel−η)];
 (ii) their number of visits to the δ_b-neighborhood of ∂P within dates [-n_N,n_N] is at most u(2n_N+1).

These are measurable using the conditional probability of each finite partition name, and m(G_N)→1 by §2 bilateral conditional information and boundary frequency convergence. In particular the property (i) of a name is fixed given t and that name: every y in the same P^[-n,n] atom with s(y)=t has that atom's conditional probability. Conditional measure versions outside σ-null exceptional t are arbitrary. Put κ^good_{t,N}=κ_t restricted to G_N, an unnormalized positive conditional subprobability.

For a retained y in the fibre s(y)=t and any other physical pair y' of that same fibre (using h^-1 in each of two coordinates) of physical distance ≤C r_N from y, uniform Hölder of h gives linear pair distance ≤C' r_N^b. Under either signed iterate |j|≤n_N of T=L×L the distance remains ≤C'' λ^{n_N} r_N^b≤C'' N^{θ−b(1/2−ε)}→0 by linear hyperbolic operator bound in the fixed eigenframe. For large N this is <δ_b/2. Therefore at every date where y avoids the boundary neighborhood, y' lies in the same P atom (for rectangular grid cells, torus short path stays in the corresponding component). The remaining at most u(2n_N+1) dates can have arbitrary |P| names, so at most |P|^{u(2n_N+1)} possible bilateral names for y' in this ball. If a candidate name contains any retained y' on the same fibre t, condition (i) bounds the full κ_t probability of that name by exp[−(2n_N+1)(h_rel−η)]. Hence uniformly on retained y and σ-a.e. t,

    κ^good_{t,N}{ y' : dist_physical(h^-1 y,h^-1 y')≤C r_N }
       ≤ exp[−(2n_N+1)(h_rel−η−u log|P|)] ≤ C_β N^-β .     (10)

We have used no quantitative rate of conditional information or boundary frequency convergence: the mass retained tends to one, and on that retained set the conditional local bound is a deterministic polynomial cap. Both time directions essential in obtaining exponent β close1 rather than near1/2. There is no uniform bound on discarded κ_t points or on the full untrimmed conditional probability.

## 4. True coherent Gram Schur bound and physical packet covariance

For the actual normalized rounded product coherent vector Ψ_{in,N}(y) (physical h^-1 coordinates, conjugate for incoming), use the exact finite torus Gaussian overlap bound TRACE958, `physical_native_center_frame_gluing.md`, |<ψ_x,ψ_y>|≤C exp[−c N dist_T(x,y)^2] on one grid factor. This is the actual periodized Gaussian frame, not a smooth-symbol assumption on the unknown conditional measures. On two physical pair coordinates, the overlap is the product of those bounds (or just one separated factor), so at physical pair separation >C r_N near the radius in §3, the rounded grid points still have separation ≥c r_N in at least one endpoint, and the absolute packet overlap is at most C exp[−c N^{2ε}], faster than every power for fixed ε>0. Rounding error O(1/N) negligible compared to r_N. Within the radius use absolute overlap≤1.

Let

    D^good_{t,N}=∫ |Ψ_{in,N}(y)><Ψ_{in,N}(y)| dκ^good_{t,N}(y).

Use the synthesis map from L²(κ^good_{t,N}) into the actual incoming pair matrix Hilbert space, with C f=∫f(y) Ψ_{in,N}(y)dκ^good(y). Then D^good=CC* and C*C is Gram integral kernel <Ψ(y),Ψ(y')> (with the matching conjugacy convention). By (10) the integral of its absolute value in either row or column on the retained fibre is ≤C_β N^-β+C exp(−cN^{2ε})≤C'_β N^-β, uniformly t. The ordinary Schur test on this positive subprobability measure gives

    ||D^good_{t,N}||=||C*C||≤C'_β N^-β,                     (11)

including empty retained fibre trivially. This is a true positive conditional density norm cap at nearly the coherent radius, not an estimate of pointwise conditional density on the full untrimmed torus.

Now in ν_h=∫κ_t⊗κ_t dσ choose to trim the incoming pair y only by G_N (outgoing x untouched). Since original inbound pair marginal is m=μ⊗μ, retained total mass is exactly m(G_N)→1. The resulting subprobability ν_N^good physically pushed by h^-1 is dominated by original ν, with lost mass o(1). Given exact outgoing pair, incoming law is the corresponding κ_t restricted to G_N by genuine relative independence; conditional incoming packet mixture has cap (11) uniformly. Group exact outgoing points by their nearest physical pair grid cells w; original probability p_w=1/N⁴ exactly due outgoing area-product marginal. The retained Ω_N^good is thus sum of each positive outgoing |Ψ_w><Ψ_w| tensor the unnormalized average D^good of incoming conditional, weighted by original p_w. Each conditional average ≤C_β N^-β I. Using exact one-pair coherent resolution gives

    0≤Ω_N^good≤Ω_N,
    Ω_N^good≤C_β N^-β(Σ_w p_w |Ψ_w><Ψ_w|)⊗I
                    =C_β N^{-2−β} I,
    tr Ω_N^good=m(G_N)→1.

This proves (3). No point-dependent quantum gauge inserted; physical rounding, ordinary product coherent vectorization and actual positive subprobability mixture remain exactly as TRACE1817. The near-cubic norm exponent derives from *both* temporal entropy directions and the actual Haar coherent width, not from heuristic dimension counting.

## 5. Apply actual log packet filter and monitor rank theorem with no new rate loss

The packet localization, explicit short return cap, actual physical hard/broad margin and all-date subcritical winding estimates of TRACE1817 are uniform positive or absolute integrand bounds on the **original** invariant ν law, and thus remain true after integrating over the retained subprobability ν_N^good≤ν. In particular every relevant d up to 2H and j up to H stays in the same 3H (≤4H) true log corridor; p0,κ,a,η of TRACE1817 remain fixed (reduce as needed), and the power-small bounds on all-date exterior, fixed/growing-winding product defects and absolute cross-time overlaps persist at least as well. The diagonal coherent test expectation at any shifted date differs from the original ν expectation by at most sup norm times lost mass o(1), uniformly over these dates, using original ν-invariance; no invariance of the trimmed law and no rate of mass loss required. The same is true for diagonal reduced density expectations in trace norm by positive missing mass and trace contraction. Consequently single-leg mean flatness after filter still holds o(1), spectator three-leg op cap≤H/N² by positive domination, and full Gaussian test/partial-trace concentration proof is at least as strong using improved covariance norm. Clock residual at the selected sine phase z (any |z|=1) uses diagonal expectation ≤original one plus absolute cross bounds, so expected squared defect remains O(H^-2) even without a rate of trim mass loss.

For phase-constrained statement choose the exact sine filter F_z(Q) as in phase companion. Then covariance Λ^good=F_z Ω_N^good F_z* has op cap C_β H N^{-2−β} and trace m(G_N)+O(H N^-κ)=1+o(1) uniformly z, because diagonal weight sum one and off-diagonal absolute packet overlap estimates. The Haar and exterior projections preserve op cap and lose inverse-power mass (true positive expected bounds). Write Λ^{c,good}=J_E Λ^good J_E on E=ran P∩Π^⊥ with J_E=P(I−Π), trace1+o(1). All joint clock/growing-anchor and true monitor loss expectation bounds of TRACE1817 §7 hold, so the same positive compressed form

    B_E=H² (Q−z)*(Q−z)|_E
          +N^η Σ_{|l|≤N^a}(R_l−I)*(R_l−I)|_E
          +N^η [I_E−(A^{2H})*A^{2H}], A=PQP|_E,

has trace against Λ^{c,good} ≤C0. Its spectral projection onto values≤4C0 retains covariance trace≥1/2 eventually. Thus dimension≥c_β N^{2+β}/H from op cap. Every unit vector in that spectral subspace has exact actual full-space residuals bounded by positive forms, including phase defect≤C/H and summed subcritical anchor squared errors inverse-power, and true monitored survival at 2H near one. As before no eigenvalue count, no simultaneous phase sum, and no claim every vector has diffuse joining. Separately selected Gaussian-filtered X_{N,z} can realize ν weakly with all TRACE1817 quantitative defects and polynomial Schmidt rank; the proof remains valid with positive subprobability inputs, as just verified. No claim improved individual Schmidt rate from this full covariance cap is needed.

For unfiltered covariance Ω_N^good, omit sine filter and common clock condition, use exactly §2 positive unfiltered monitor form of the phase/purity companion (including all-date growing subcritical winding tests). Its projected covariance trace1+o(1), op cap C_β N^{-2−β}. The positive form B_un expected o(1), and the spectral projection B_un≤1 retains trace1−o(1), yielding dimension≥c_β N^{2+β}. Every vector there survives true monitor at full 2H with inverse-power loss and free all-date winding-residual control. Both near-cubic lower rank statements concern ordinary singular values at actual fixed small logarithmic clock, not the much longer polynomial-time rank in TRACE1318. The only N-dependent trims are classical point selection in the auxiliary coherent covariance, not deletion of actual Floquet eigenvalues or modification of U_N, A, or masks.

## 6. Scope and verification

New mechanism: bilateral conditional information convergence from finite partitions and invariant factor, a small-good-cylinder plus boundary-name combinatorial cap yielding uniform retained conditional small-ball power, then actual initial coherent Schur bound near the isotropic quantum scale, pushing covariance exponent almost three. This is stronger than qualitative conditional atomless purity alone; it does not prove a uniform Frostman cap on full κ_t or a rate on discarded mass. Entropy lower χ and actual h exponent b, product linear hyperbolicity, Gaussian overlap and conditional independence are explicit genuine inputs; no unstated SRB dimension formula, full conditional SMB theorem as black box, or new local absolute-continuity hypothesis. Standard elementary ergodicity, martingale convergence and finite-generator entropy chain used with full added entropy derivation. No new specialized external leaf essential; credit standard conditional SMB/relative entropy theory (proved needed statements here). Numerical value β=1−10^-69 has astronomically weak margins/onset but asymptotic rigorous. Does not extend actual logarithmic construction to longer super-log time, control full polynomial one-design frame, force eigenphase local universality or compute canonical energy. Finite tests should verify conditional chain/shift index ranges, combinatorial good-cylinder cap, exponent margins, Schur/trim average algebra and covariance trace/rank arithmetic, not pretend to formalize the entropy or actual semiclassical results.
