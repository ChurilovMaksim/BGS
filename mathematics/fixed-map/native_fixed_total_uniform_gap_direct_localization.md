# Direct fixed-band uniform gap, including a one-step singular gap at exact total zero

**Registry:** BGS-TRACE-1283.

**Theorem.** Fix any finite total bandwidth R_0. Let P_t be arbitrary actual hard total-label projections supported in this fixed bandwidth and containing total w=0, and Q the literal native four-copy adjoint strobe. On the orthogonal complement of the two exact permutation invariants W, every consecutive actual product of M_{R_0} projected steps has norm <=1-eta_{R_0} for all sufficiently large N, with M_{R_0}<infty and eta_{R_0}>0 independent of N and of the masks. The length M_{R_0} can be taken to be a finite classical block gap length from native_classical_all_fixed_total_band_finite_block_gaps for the common full fixed band. In particular at R_0=0 one may take M_0=1 by the intrinsic one-step difference gap of native_classical_difference_markov_strict_gap. Hence the exact full zero-total unistochastic Markov matrix has an actual **uniform one-step singular contraction on the complement of its two invariants**:

              ||P_0 Q P_0-P_pi||_{ran P_0} <=1-eta_0.

The arbitrary fixed-band words satisfy ||P_m Q ... Q P_0-P_pi||<=C_{R_0}exp(-c_{R_0} m). These strengthen fixed-band mixing; constants depend on the literal map and fixed band and are not numerically quantified. There is no estimate for growing R from this argument, and no conclusion about the broad Green or full unmarked BGS limit.

This is a simpler proof of the stronger fixed-band norm conclusion, superseding the slow-scale diagonal contradiction in native_all_fixed_total_band_uniform_quantum_norm_gap §§1–4. It uses actual polynomial-scale soft pairing residence, the exact slow log-radial commutator, and the intrinsic classical fixed-band finite-block gap. No free-cross estimate, diagonal block or hard Gram is needed in this proof.

## 1. Full common fixed-band comparison for a low relative cutoff

Let P_R be the common full exact fixed total bandwidth containing all the actual P_t (ordinary or the exact bare-conjugated finite set in the other strobe convention). Write C_R=P_R Q P_R. We use the actual finite classical centered H³ comparison

       ||Q J_N f-J_N U_cl f||<=C N^-2 ||f||_{H³}

for arbitrary torus L² Fourier functions in H³, already independently verified in native_critical_cross_free_escape_classical_bandlimited_alternate §1, with U_cl the actual two-center classical Koopman and J_N ordinary centered individual-label Fourier truncation. The inverse or reversed bare/kick ordering has the same estimate by composing its exact separate bare relabel and fixed-time kick Duhamel estimates in that order.

Let Pi_R be classical common-center Fourier projection onto exactly the same fixed finite total-frequency set. For a truly centered finite individual label vector, the finite total is the modular sum of the two individual labels. The discrepancy P_R J_N - J_N Pi_R can only occur when a modular sum equals a retained small total but its ordinary sum differs by a nonzero coordinate multiple of N. Then some ordinary individual label has magnitude >=cN (since each centered coordinate has magnitude <=(N-1)/2 and the retained total coordinates are bounded independently of N). Thus

       ||(P_R J_N-J_N Pi_R) h||<=C_R N^-3 ||h||_{H³}                 (1)

by the high Fourier tail. This compares the actual total projection, not a folded two-center map. At R=0 there is no such discrepancy because centered sums cannot equal ±N.

Given f in the classical fixed common-center band, propagate by its actual K_R=Pi_R U_cl Pi_R. For the fixed finite length M=M_R supplied by the classical theorem, its H³ norms are bounded by C_{R,M}||f||_{H³}: the fixed smooth classical pullback is bounded on H³, and the ordinary common-frequency projection does not enlarge that Fourier Sobolev norm (fixed integral label coordinate changes only cost constants). Sum the true one-step comparison and (1) at these profiles using finite contractivity. If J_N f initially lies in P_R (as for the central low-supported inputs below), this yields

              ||C_R^M J_N f-J_N K_R^M f||
                       <= C_{R,M} N^-2 ||f||_{H³}.                  (2)

For clarity this follows by telescoping the identity on band profiles: for h=Pi_R h,
 P_R Q P_R J_N h differs from P_R Q J_N h by at most the P_R alias-input tail (1), then the true Q comparison gives P_R J_N U_cl h, then (1) on U_cl h gives J_N Pi_R U_cl h. Each error is <=C_R N^-2||h||H³. Thus no assumption on intermediate low relative support is made.

Fix the polynomial reference radius r=N^.53 of the actual global soft pairing residence. Choose fixed exponents .53<beta_1<beta_2<2/3. Let q=q_N(u) be a smooth ordinary diagonal cutoff in the first relative label u=v1, one on |u|<=N^beta_1 (therefore one on every hard A support of radius Cr), zero beyond N^beta_2, with logarithmically slow transition |grad q(u)|<=C/((1+|u|)log N). The exact global commutator proof in native_complete_zero_total_hard_trace_two §1 gives

                          ||[q,Q]|| <= C/log N.                    (3)

Recall it uses first-label sine generator coefficients <=C|u+k| times fixed integer shifts, whose cutoff difference costs C/((1+|u|)log N), second-label shifts commuting exactly, and the bare fixed integer relabel with bounded ordinary norm ratio when either cutoff is nonzero (otherwise both vanish); periodic seams cost nothing since cutoff vanishes there. This is a global exact bound for every total w, not only w=0. The diagonal q commutes with every actual total mask.

For a finite vector v in P_R, q v has central individual labels |v_i|<=C N^beta_2 (since |w| bounded and the other label is w-u in its ordinary lift there). It is exactly J_N f for an ordinary two-center Fourier polynomial f in Pi_R. On any v orthogonal to the exact scalar identity vector, q v remains orthogonal to that vector by diagonality (zero frequency), so f has mean zero. Its H³ norm is at most C N^(3 beta_2)||q v||. By the actual classical gap ||K_R^M|mean-zero||=theta_R<1, (2) consequently gives the uniform bound

             ||C_R^M q v|| <=(theta_R+o(1))||q v||                  (4)

for every such v. Since beta_2<2/3 the error tends to zero independent of the entire input sphere. For exact R=0 take M=1 by the classical one-step theorem.

## 2. Slow cutoff stays with any nearly norm-preserving actual trajectory

Fix a unit initial psi_0 in the first actual mask range, orthogonal W. Define its true trajectory for exactly the above fixed M steps by
   psi_(t+1)=P_(t+1) Q psi_t,  e_t=(I-P_(t+1))Q psi_t,
   ell_t=||e_t||²,  Delta=sum_{t<M}ell_t=1-||psi_M||².
All states remain in ran(P_R) and W-perp; the total loss equality is exact Pythagoras. The q cutoff commutes all P_t. At each time,

   q psi_(t+1)-C_R q psi_t
       =q(P_(t+1)-P_R)Q psi_t + P_R[q,Q]psi_t.

The first term has norm <=sqrt(ell_t) since P_(t+1)<=P_R, and the second at most C/log N by (3). The exact difference telescope with contractive C_R yields

    ||q psi_M-C_R^M q psi_0|| <= sqrt(M Delta)+CM/log N.             (5)

Moreover
   q psi_(t+1)=Q q psi_t+[q,Q]psi_t-q e_t,
so true unitarity implies ||q psi_(t+1)||>=||q psi_t||-C/log N-sqrt(ell_t). Summing gives

          ||q psi_M||>=||q psi_0||-sqrt(M Delta)-CM/log N.           (6)

Because M is fixed, combine (4)–(6), using theta_R bounded strictly below one, to conclude with a fixed constant depending only on R and M that

                  ||q psi_0|| <= C_R (sqrt(Delta)+1/log N).        (7)

The whole exact right-swap commutes with Q and every actual total projection, preserves W, and takes this trajectory to another with identical discarded norms and initial unit W-perp vector. Applying (7) to that trajectory gives the identical bound for ||q S psi_0||. These steps do not require invariant spectral subspaces or any assumption about a classical typical trajectory.

## 3. The actual whole-space soft residence makes small loss impossible

Use the actual audited global residence theorem at its original polynomial radius r=N^.53, with the true fixed total bandwidth P_R, and the same positive H=a²+c b² c, a²+c²=I, g=1-c, b=S a S. Its whole-sphere bound, using P_1<=P_R, gives

   <psi_0,H psi_0> >=1-C||(I-P_R)Q psi_0||²-O(N^-beta)
                   >=1-C ell_0-O(N^-beta)
                   >=1-C Delta-O(N^-beta).                         (8)

The smooth masks a,g are bounded contractions supported in the actual hard A pairing aperture at radius Cr, on which q=1 identically for large N since beta_1>.53. Thus ||a psi_0||,||g psi_0||<=||q psi_0||. The corresponding b=S a S satisfies ||b psi_0||<=||q S psi_0||. Using c=I-g, the exact positive norm expansion and (7) give

   <psi_0,H psi_0>
       =||a psi_0||²+||b c psi_0||²
       <=||q psi_0||²+(||q S psi_0||+||q psi_0||)²
       <= C_R'(Delta+(log N)^-2).                                 (9)

No hard union projection or noncommuting monotonicity is used. This directly compares the actual smooth residence to the two localized low-pair norms. Combining (8),(9) yields

             1-O(N^-beta)-C_R'(log N)^-2 <=(C+C_R') Delta.

For all sufficiently large N this forces Delta>=c_R>0 uniformly over the entire initial W-perp unit sphere and every actual mask sequence of the fixed length M. This is the stated uniform finite-block squared norm loss. At R=0 the sole mask is P_0 and M=1, giving the claimed strict singular contraction in one step. Iterate exact blocks on W-perp and subtract the exact permutation projector to obtain the full uniform exponential norm theorem; no finite radial mask was ever applied to the actual monitored trajectory (q was used only as an auxiliary localization estimate).

The fixed-radius signed occurrence consequence follows as in the preceding fixed-band theorem §5: fixed block and fixed Cauchy radius allow a fixed positive missing-density fraction with true exponential complementary error, and exact permutation contribution only at the all-active count. This result uses the intrinsic classical gap stronger than base mixing, the verified actual polynomial-scale soft residence, and a slow auxiliary cutoff commuting almost with the literal generator. No additional assumptions on the true microscopic dynamics.


**Prior internal result clarified.** BGS-TRACE-659 (mathematics/fixed-map/physical_native_raw_uniform_chord_gap.md, G1–G2, inspected) already proves precisely the one-step uniform singular gap of the exact zero-total matrix ℘_{r,s}=|tr(W_r^* U_N W_s U_N^*)|² off identity and swap, and identifies it with the common full Weyl twirl compression of Ad(U_N)^⊗2. It additionally proves the finite odd-N extension except N=7. Therefore the R_0=0 one-step conclusion in this note is an independently derived alternate proof, not a new scientific claim. The genuine additional theorem is uniform fixed finite NONZERO total bandwidth, including arbitrary time-varying supported total masks; the intrinsic all-fixed-total classical/tangent block theorem and the new direct localization argument also provide independent mechanisms for that extension. No claim of improving the finite-size onset/exceptions of TRACE-659 is made.

## Part II: intrinsic classical finite total-band gap

**Theorem.** Let F be the actual literal native area-preserving mixing Anosov torus map, in either consistent forward or inverse/bare-conjugated orientation. In difference and common-center variables \((b,x)\), \(b=\theta_1-\theta_2,\ x=\theta_2\), the actual classical two-copy pullback on \(L^2(\mathbb T^2_x\times\mathbb T^2_b)\) is
\[
  (U f)(x,b)=f(F(x),F(x+b)-F(x)).
\]
Let \(\Pi_R\) denote the ordinary orthogonal Fourier projection in common center x onto \(|w|_\infty\le R\) for any fixed finite R. On \(L^2(\mathbb T^2_x\times\mathbb R^2_v)\) let \(U_{\rm tan}f(x,v)=f(F(x),DF(x)v)\) be the actual tangent-lift pullback (equivalently its exact determinant-one cotangent lift under the fixed symplectic rotation); use the same \(\Pi_R\) in x. Then
\[
 \|(\Pi_R U_{\rm tan}\Pi_R)^{m_R}\|<1,\qquad
 \|(\Pi_R U\Pi_R)^{M_R}|_{\perp1}\|<1
\]
for finite positive integers \(m_R,M_R\), on their actual projected ranges. No uniformity in growing R is claimed. The first gap concerns the whole noncompact radial tangent space, not only a bounded annulus; the second includes every relative b scale on the torus and all nonscalar states in the fixed common-center band.

This extends the independently checked scalar difference/tangent one-step gaps at R=0 in native_classical_difference_markov_strict_gap. The new argument uses compact projective invariant probability with a finitely bandlimited common-center marginal **as a measure-valued family**, ruling out preservation of a fixed band for arbitrarily long tangent trajectories. Actual chord regularity transfers the finite-block tangent gap to the full classical difference compression. No statement about finite native quantum \(P_R\) or broad Green/unmarked statistics is made here.

### 1. Hyperbolic projective compactification and finite x bandwidth

The exact derivative relative group for the literal F generates all \({\rm SL}_2(\mathbb R)\), by the three explicit Fourier coefficients, derivative curves and inverse function argument independently verified in native_classical_difference_markov_strict_gap §1. Hence no nonzero constant line is invariant under every \(DF(x)\): otherwise every relative derivative matrix would preserve it. The same holds in the inverse/bare-conjugated orientation (inverse relatives generate all by conjugation; a fixed linear relabel conjugates the group). The actual stable/unstable line fields are continuous and uniformly separated, and admit uniformly bounded continuous oriented determinant-one basis fields \(e_s,e_u\) with exact reciprocal multipliers as in the audited cotangent-limit theorem. The expansion multiplier \(\rho(x)\) satisfies \(1<\rho_0\le\rho(x)\le\rho_1\); these bounds follow by taking frame fields close to the bare eigenvectors for this fixed tiny perturbation and determinant normalization. The determinant-one cotangent cocycle is conjugate to it by the constant symplectic rotation in dimension two, so the same conclusions hold in either convention.

Let \(\Psi(x,[v])=(F(x),[DF(x)v])\) on the compact \(\mathbb T^2\times\mathbb P^1(\mathbb R)\). Every \(\Psi\)-invariant probability is supported on the stable and unstable projective graphs. Off both graphs, write \(v=Ue_u(x)+Ve_s(x)\) with both U,V nonzero. The real log ratio \(\log|U/V|\) increases by \(2\log\rho(x)\), bounded below by a fixed positive constant at every forward step. Each bounded-ratio set \(|\log|U/V||\le k\) is left permanently in finitely many forward steps. By recurrence of a finite invariant measure it has zero mass. The countable union covers the complement of the two graphs.

We claim that no invariant probability \(\nu\) of \(\Psi\) can have finite x Fourier support \(|k|_\infty\le2R\) as a measure-valued family in direction, meaning
\[
            \int e(-k\cdot x)\varphi(d)\,d\nu(x,d)=0
                   \quad (|k|_\infty>2R,\ \varphi\in C(\mathbb P^1)).    \tag{1}
\]
Define the complex coefficient measures \(d\nu_k(d)=\int e(-k\cdot x)\,d\nu(x,d)\); their total variations are bounded by directional marginal \(\nu_0\). The finite sum
\[
                  \mu_x=\sum_{|k|_\infty\le2R}e(k\cdot x)\nu_k
\]
is continuous in x in total variation norm. Equation (1) and uniqueness of Fourier coefficients against continuous directional tests give \(\nu(dx,dd)=dx\,\mu_x(dd)\): integrate trigonometric functions in x times continuous directional functions, whose linear span is dense in continuous functions of both variables. For any nonnegative continuous directional test its scalar integral against \(\mu_x\) is continuous in x and nonnegative almost everywhere by positivity of \(\nu\), hence everywhere. Conjugate symmetry makes \(\mu_x\) real, and the preceding test proves positivity at every x. Its total mass is the continuous trigonometric-polynomial density of the base marginal. Invariance under F and ergodicity of physical Haar force this density equal to one almost everywhere, thus everywhere.

The graph support result gives for almost every x
\[
                   \mu_x=p(x)\delta_{[e_u(x)]}
                              +(1-p(x))\delta_{[e_s(x)]}.
\]
Restrictions of \(\nu\) to each invariant graph project to the F-invariant absolutely continuous measures \(p(x)dx\), \((1-p(x))dx\); ergodicity makes p constant almost everywhere. The right side is now weakly continuous in x by continuous line fields and agrees with weakly continuous \(\mu_x\) almost everywhere, hence everywhere. But total variation continuity forces every positively weighted line field in this formula to be locally constant: if \(p>0\), for y near x its stable line is separated from the unstable line at x; whenever the unstable line at y differs from the unstable line at x, evaluating on that singleton gives TV difference at least p. Continuity forbids this in a small enough neighborhood. The same reasoning applies if \(1-p>0\). At least one line is constant on the connected torus, contradicting the exact derivative relative group. This proves the claim, with no differentiability of invariant line fields assumed.

### 2. Uniform finite-block tangent gap via an empirical projective law

Let \(D_{\rm tan}=\Pi_R U_{\rm tan}\Pi_R\) on the projected range. It contracts by exact unitarity of the tangent pullback (base and fibre volume preservation). If every positive integer power had norm one, choose \(m_n\to\infty\) and unit \(f_n\) in that range with
\[
                     \|D_{\rm tan}^{m_n} f_n\|^2\ge1-m_n^{-4}.
\]
Let \(v_j=D_{\rm tan}^j f_n\), \(e_j=(I-\Pi_R)U_{\rm tan}v_{j-1}\). Exact Pythagoras gives \(\sum_{j=1}^{m_n}\|e_j\|^2\le m_n^{-4}\). The true unitary free-versus-projected telescope therefore gives
\[
                  \sup_{0\le j\le m_n}
                     \|U_{\rm tan}^j f_n-v_j\|
                                  \le\sqrt{m_n m_n^{-4}}\to0 .
\]
For vectors of norm at most one, the TV norm of the difference of squared densities is at most twice their \(L^2\) difference, by Cauchy-Schwarz. Push free squared norm to the compact base-projective product, ignoring the zero fibre point (measure zero). The empirical average
\[
        \nu_n=\frac1{m_n}\sum_{j=0}^{m_n-1}
               (x,v\mapsto x,[v])_*
                         \big(|U_{\rm tan}^j f_n(x,v)|^2\,dx\,dv\big)
\]
has a weak subsequential probability limit \(\nu\). It is invariant under \(\Psi^{-1}\) and hence \(\Psi\): the free squared density evolves under pushforward by the inverse tangent map, which preserves volume and factors to \(\Psi^{-1}\); the empirical difference under this map is just the two endpoints divided by \(m_n\), of TV norm at most \(2/m_n\).

Every \(v_j\) has only common-center x Fourier frequencies of modulus at most R, hence its squared density has support at most \(2R\) in x for almost every v. Integrating any bounded direction test preserves this support. Uniform TV closeness to free densities implies (1) for their empirical weak limit. This contradicts §1. Thus some finite power \(D_{\rm tan}^{m_R}\) has norm \(\theta_R<1\) on the whole tangent range. There was no spectral compactness assumption on the noncompact radial fibre.

### 3. Actual classical matrix difference compression is compact off coincidence and tangent-close in norm on all small radial scales

Fourier series \(f(x,b)=\sum_{|w|\le R}f_w(b)e(w\cdot x)\) identify \(K_R=\Pi_R U\Pi_R\) with a finite orthogonal sum of copies of \(L^2(\mathbb T^2_b)\). Its exact matrix entries are
\[
  (K_R)_{w,w'} f_{w'}(b)=
   \int e(w'\cdot F(x)-w\cdot x)f_{w'}(H_x(b))\,dx,
                 \qquad H_x(b)=F(x+b)-F(x).
\]
Tangent compression entries have the same fixed smooth unit-modulus x weight with \(DF(x)b\) in place of \(H_x(b)\). Every \(H_x\) is itself an area-preserving torus diffeomorphism fixing zero, with uniform forward and inverse Lipschitz bounds.

The exact native every-chord and every normalized tangent-direction regularity (TRACE-1177, native_all_fixed_powers_every_chord_regularity) supplies nonidentically-zero analytic Jacobian determinant in x for every nonzero chord and normalized tangent direction. The independently checked norm compactness/tangent convergence argument of native_classical_difference_markov_strict_gap §3 applies to each finitely many weighted matrix entries, as follows.

For separated output b, the compact parameter family gives arbitrarily small uniform x-mass \(\eta\) where the x Jacobian determinant has modulus below a sufficiently small fixed cutoff. Cauchy-Schwarz with that small bad mass and the unit-modulus weight, followed by area-preserving change of b for each x, bounds the restricted bad operator norm by \(\sqrt\eta\). The good part has bounded compactly supported density kernels using finitely many local changes of variables from \((b,x)\) to \((b,H_x(b))\), Jacobian bounded away from zero. Its separated-output restriction is Hilbert-Schmidt. Thus that restriction is compact.

Near zero use output normalized annulus \(b=r v\), \(1/2\le|v|\le1\), and the short real lift \(H_{x,r}(v)=[F(x+r v)-F(x)]/r\). This converges smoothly on compact sets to \(DF(x)v\); each is a one-to-one determinant-one map in v on the relevant chart, with images in a fixed larger annulus by uniform bi-Lipschitz bounds. The same smooth Jacobian good/bad cutoff of the tangent limit is used in both averages. Both bad operator norms are at most \(\sqrt\eta\) by the same argument. Good inverse branches on finitely many compact supports converge, giving convergence in \(L^2\) of their bounded changed-variable kernels (compact weights vanish near inverse-patch boundaries). The common smooth x weight just composes with these inverse branches, preserving convergence. Therefore the restricted rescaled averages converge in ordinary operator norm, uniformly over the finite matrix entries. This is the actual uniform tangent approximation on arbitrary annular L² functions, not just smooth fixed test profiles.

Let \(\mathcal P_e\) be the diagonal projection to a sufficiently small relative-coordinate ball \(|b|\le e\), identified by zero extension with the same ball of \(\mathbb R^2_v\). It commutes with \(\Pi_R\). Decompose the ball into dyadic annuli. Each operator's block from annulus j to i vanishes unless \(|i-j|\le J\) for fixed J by the bi-Lipschitz bounds. Rescale each neighboring block by the output annulus radius (unitary factor r in dimension two) and use the preceding uniform operator-norm convergence, then restrict its input. The banded block norm bound (Cauchy-Schwarz over each finite neighbor list and sum) gives
\[
    \|\mathcal P_e K_R\mathcal P_e-\mathcal P_e D_{\rm tan}\mathcal P_e\|
                                               \longrightarrow0\ (e\to0).
                                                                         \tag{2}
\]
No finite annular truncation is used. The remainder \(K_R-\mathcal P_e K_R\mathcal P_e\) is compact: separated output is compact as proved, and the part from complementary input into the ball vanishes at \(|b|<e/C\) by the uniform Lipschitz bound (so again has separated output). Finite matrix summation preserves compactness and norm convergence.

The inverse-orientation compression is exactly the adjoint of the forward one by the area-preserving substitution \((x,b)\mapsto(F(x),F(x+b)-F(x))\), and similarly for the tangent compression; hence the inverse conclusion needs no second regularity theorem. Bare linear conjugacy merely transforms the fixed finite x frequency set to another finite set; the entire proof works for any such fixed set containing zero, using a finite bounding square for bandwidth support in §2.

### 4. Essential block gap and exclusion of a nonscalar infinite band-resident orbit

We cannot insert radial projection monitors into the tangent gap by monotonicity. Instead let \(v_j=\mathcal P_e D_{\rm tan}v_{j-1}\) from a unit starting vector in \(\mathcal P_e\). If after the fixed \(m_R\) steps its squared norm is \(1-\Delta\), the sum of squared \(\mathcal P_e\) discarded vectors is at most \(\Delta\), since \(D_{\rm tan}\) itself contracts. The exact difference telescope comparing with free powers of this contraction bounds the terminal difference by \(\sqrt{m_R\Delta}\). The true tangent gap gives
\[
                   \sqrt{1-\Delta}\le\theta_R+\sqrt{m_R\Delta}.
\]
It forces \(\Delta\ge c_R>0\) uniformly in e. Thus some \(\theta'_R<1\) bounds \(\|(\mathcal P_e D_{\rm tan}\mathcal P_e)^{m_R}\|\) uniformly. Use (2) and the difference-of-powers telescope for contractions to get \(\|(\mathcal P_e K_R\mathcal P_e)^{m_R}\|<1\) at one sufficiently small fixed e. The compact remainder proved above implies \(K_R^{m_R}\) is the sum of an operator of norm strictly less than one and a compact operator, by finite power expansion (all terms containing at least one compact factor are compact).

The constant 1 and its orthogonal complement reduce \(K_R\), because the original product Koopman is unitary preserving constants and \(\Pi_R\) fixes them. If all powers on this nonscalar range had norm one, choose unit meanzero \(f_n\) with \(\|K_R^n f_n\|\to1\), and weakly convergent subsequence to f. The fixed essential-block bound means \(f\ne0\): weak limit zero would make the compact contribution tend to zero in norm, forcing fixed \(m_R\)-power norm limsup below one, contradiction. For each fixed j, positivity of \(I-K_R^{*j}K_R^j\) and \(\|K_R^j f_n\|\to1\) imply \(\|(I-K_R^{*j}K_R^j)^{1/2} f_n\|\to0\). Weak convergence gives norm equality \(\|K_R^j f\|=\|f\|\) for every j. Each step uses an orthogonal projection after a true unitary, so norm equality at all dates forces every free iterate to remain exactly in band, \(K_R^j f=U^j f\).

The actual F mixes for physical area; its product map also mixes (first factor tensor-product test correlations, then extend by L² density and unitarity). The difference coordinate change is measure-preserving. Since f is meanzero, \(K_R^j f=U^j f\) tends weakly to zero. Apply the fixed essential-block estimate to this sequence: the compact part tends to zero in norm and the remainder is bounded by \(\theta''_R\|f\|\) with \(\theta''_R<1\). But the actual \(m_R\)-power norm on this sequence is \(\|f\|\) exactly, contradiction. Hence some finite classical power has strict norm below one on the entire nonscalar fixed total band, as claimed.

## Part III: independent slow-scale diagonal proof and fixed-density signed occurrence

**Theorem.** Fix a finite R_0. For the literal native map Q at fixed tau=10^-80, consider any consecutive actual hard total-label masks P_t supported on |w|<=R_0 and containing the total-zero sector. The P_t may vary arbitrarily with t. There exist an integer B_{R_0}<infty and a constant eta_{R_0}>0, independent of N and of the masks, such that for all sufficiently large N the true B_{R_0}-step monitored product on the orthogonal complement of the two exact permutation invariants has operator norm <=1-eta_{R_0}. In particular with their orthogonal projector P_pi,

  ||P_m Q P_{m-1} ... Q P_0-P_pi|| <= C_{R_0} exp(-c_{R_0} m).         (1)

This is an N-uniform finite block and exponential power norm mixing theorem on every fixed microscopic total band, including the exact zero-total Markov compression. It includes varying masks, not just a constant compression. Constants are existential and may be extremely unfavorable for the literal tiny coupling. No uniformity in growing R_0, broad Green aperture, or unmarked BGS statistic is asserted. The previously proved polylogarithmic mixing theorem remains the uniform result for sufficiently small growing polynomial bandwidths.

The proof uses the independent native_classical_all_fixed_total_band_finite_block_gaps theorem (intrinsic strict finite-block L² gap of the exact classical common-center compression on meanzero, as well as the tangent gap). It refines the already audited global soft pairing residence, direct free-cross, and actual pathwise smooth OR intertwining by choosing a relative profile radius only *arbitrarily slowly* above sqrt N. A diagonal contradiction then yields the fixed block. No estimate at a bounded effective product scale, and no inverse hard Gram, is needed.

### 1. Uniform soft pairing residence at an arbitrarily slowly supercritical radius

For any sequence A_N→infty with A_N<=log N, put r=sqrt N A_N (integer rounding harmless). Choose the same exact smooth paired label profile a,c,g=1-c,b=S a S and H=a²+c b² c as in native_complete_micro_total_soft_pairing_residence. Let P_R denote the common full hard total bandwidth at fixed R=R_0 (or a fixed finite bounding set in the exactly bare-conjugated convention); all actual masks are supported inside it. We claim along every such sequence the global residence proof remains valid in the form

       <psi,(I-H)psi> <= C||(I-P_R)Q psi||²+o(1)||psi||²           (2)

for every psi in ran(P_R), with C fixed and errors uniform along the sequence on the entire unit sphere. The estimate applies to all masks' inputs. Here enough margin for o(1) is essential, not any inverse power of N.

Track exactly the previous proof:
* The even one-label reduction c_A→C(u) costs O(R/r)=o(1) with R fixed. The true global commutator of a radial label multiplier of scale t and a smooth swapped multiplier of scale r is O(N/(rt)) by the exact outer signs/chirps cancellation and ordinary cyclic shift moment. Thus all needed scale-t>=cr cross commutators cost O(N/r²)=O(A_N^-2), with geometric sum O(A_N^-2) over radial scales r_j=2^j r. The fixed physical macro partitions have the same or smaller error.
* On each central radial sandwich both end labels are central, so the exact ordinary half-chirp difference from the Fourier symbol costs O(R/r). Summing over O(log N) relative scales gives O(R log N/r)=o(1), including the ordinary Fourier alias tails by the smooth scaled Schwartz bounds. The exact one-label swap phases at macros are not rounded (the earlier global smooth commutator handles these).
* The smallest effective both-near product at a given radial scale r_j is L_{jk}=r_j beta_k>=c r_j r/N>=c 2^j A_N², since the Fourier center complement starts at cr/N. The fixed-R polynomial local-density guards hold uniformly for all these scales: their minimum tends to infinity, so the output inside-mask region contains the fixed inverse-bare total aperture, and the fixed normalized center/relative compact guard conditions are as in the previous proof. The reviewed effective calculus is uniform for arbitrarily slowly diverging L (it explicitly does not require N bounded by a power of L). The output AW loss and input sandwich errors at scale L_{jk} are O(L_{jk}^-1/4) or smaller with fixed constants. The dyadic center sum at each j is geometric, bounded by C (2^j A_N²)^-1/4. The *sum over j is also geometric*, hence O(A_N^-1/2)=o(1). In particular do not pay a separate log N factor against this arbitrarily slow scale. Macro-center tests give geometric sum O(r^-1/4). The bounded radial and center overlap in the earlier positive output operator estimate is unchanged, so all their output losses still sum to a fixed constant times the *same* true total loss of psi, even on its arbitrary global support.
* The exact smooth central-macro split uses fixed products of original/swap radial multipliers, with the already tracked O(A_N^-2) commutation error. The both-macro test has fixed physical scale and uses the independent macro local-density theorem with R fixed, with inverse N errors.

This verifies every bound in the full global soft residence proof for this slower scale, with overall o(1). There is no assertion about bounded A_N or bounded L, and no shell hypothesis on psi. This is an actual global positive estimate at all radial scales.

### 2. Free smooth cross escape at a logarithmically slow clock

Let j_N=ceil(c_0 log A_N) with one sufficiently large fixed c_0, and let s_N=N^-1/2 A_N² be the physical center lowpass radius. The true classical-bandlimited free-cross proof (native_critical_cross_free_escape_classical_bandlimited_alternate §§1–4, and the smooth-mask extension in native_smooth_pairing_OR_restricted_intertwining_micro_total §1) works at these scales as follows.

All exact hard source and enlargement radii are O(r) (the O(log N) addition is negligible). Fourier grid rounding on the explicit central support costs O(r/N)=o(1). The pre-left smooth A mask vector after the exact swap transform is in the finite relative Fourier band of physical radius O(r/N)=o(s_N). The commutator with a smooth lowpass at s_N costs O(1/(r s_N))=O(A_N^-3) by its absolute first Fourier moment and the smooth A-mask derivative, so the same-pair source is genuinely localized at center difference O(s_N) up to o(1). Its continuous-center norm localization follows from finite Parseval and smooth ordinary high Fourier tails exactly as in the prior proof (s_N N→infty).

At j_N, hyperbolic thin tube width after the actual signed classical flow is
     W(v,j)=C[v rho^-j+Lambda^(2j) v²]
for fixed rho>1 and uniform derivative growth bound Lambda. The local-bandlimited L² density bound, including actual mapped-grid sample cells, is C r W(v,j). With v=s_N this is at most
     C[A_N³ rho^-j + N^-1/2 A_N^5 Lambda^(2j)] ->0
by choose c_0 log rho>3 and A_N<=log N (fixed multiplicative constants or the integer floor only change constants). The smaller opposite-pair output center radius v=Cr/N has the same bound. All geometric guards Lambda^j s_N=o(1), r Lambda^j/N=o(1), s_N N→infty hold with strict N margins. The direct actual finite/classical free H³ comparison costs
     C N^-2 r³ Lambda^(3j)=O(N^-1/2 A_N³ Lambda^(3j)) ->0,
by its proven arbitrary centered Fourier-input bound and the chain rule. High Fourier tails can be cut at N^.75 (for large N every needed fixed Sobolev growth is bounded by N^(.6 q) at order q, since A_N and Lambda^j are polylogarithmic); the finite grid alias and inner half-modulation rounding errors on this support tend to zero using a sufficiently high fixed derivative order as before. The classical same-pair duality against any hard-A bandlimited test uses the stated small tube density; the opposite output uses the exact relative Fourier band conversion and mapped-grid density.

Therefore for every fixed needed smooth static/dynamic cross X and its adjoint, uniformly on the whole finite unit sphere, we obtain

       ||A_hard Q^±j_N X||+||B_hard Q^±j_N X||=o(1).         (3)

S covariance gives both pair orientations. The exact expansion of H gives the equivalent needed bound ||X Q^-j_N H||=o(1) by the opposite signed adjoint. This uses only actual free powers, not a Gram. The exponent c_0 and cutoff profiles are fixed independent of the arbitrarily slow sequence.

### 3. Fixed-step external individual pair gaps inside the common fixed total band

Use the full common fixed-band compression C_R=P_R Q P_R in the external comparison, rather than Q without a total mask. All exact smooth multipliers a,b,c,g commute with the common total projector P_R. Define F(x,y)=a x+c b y, calE(x,y)=a x+b y on the external orthogonal sum of the actual hard A and B ranges intersected with ran(P_R). Their outputs belong to ran(P_R), FF*=H on this physical subspace, and the ordinary bounded norm identities persist. Set

          D_0,R=diag(a C_R a,b C_R b).

The independently verified native_classical_all_fixed_total_band_finite_block_gaps theorem gives ||K_R^M|mean-zero||<theta_R<1 for a fixed M and the actual classical common-center Fourier compression K_R=Pi_R U_cl Pi_R, in the correct ordinary or bare-conjugated/inverse convention (it applies to any fixed finite frequency set containing zero). Inserting the soft contraction a before/after every step of K_R does not automatically contract by monotonicity; instead use the true discarded-loss telescope. If a K_R a preserves norm up to squared loss Delta in M steps, the sum of squared discarded vectors from its 2M a factors is <=Delta since (1-a)^2<=1-a² and K_R contracts, while all states remain meanzero (a fixes the constant and is selfadjoint). Removing these a factors by the exact chronological contraction telescope costs at most sqrt(2M Delta). Hence sqrt(1-Delta)<=theta_R+sqrt(2M Delta); this forces a fixed positive loss independent of r. Repeating a fixed number of these M blocks gives an arbitrarily small fixed contraction, say 1/40, on the entire nonscalar hard A range.

The actual one-step a C_R a comparison to its classical a K_R a on that hard support costs O(N^-2 r³)=o(1) by the verified global centered H³ formula. This includes the actual total mask exactly on that output: since left and right a support individual labels at O(r)=o(N), their ordinary sum equals its centered total representative, and hence the actual total condition and classical fixed Fourier condition agree there. The classical a restricts the ordinary finite Fourier support to the same central labels; no high-frequency alias in this output. The comparator is on identical finite hard-supported input space and output space, so the fixed power telescope applies without a dimension factor. Thus for one fixed L=L_{R_0}, independent of N and A_N, the actual D_0,R has

          ||D_0,R^L (I-P_0^ext)|| <=1/20,                 (4)

where P_0^ext is the rank-two external scalar/swap invariant projector. The B block follows by exact S commuting with both Q and P_R. Each individual fixed vector is in the retained hard support, smooth a or b equals one there, and its orthogonal complement reduces the corresponding contraction. The external I and normalized Swap are orthogonal because they are in separate external summands.

### 4. Pathwise intertwining and diagonal contradiction establish a uniform fixed finite block

Take any actual chronological word of hard total masks P_t<=P_R containing w=0, and a unit initial psi_0 in ran(P_0) orthogonal to the two exact physical permutations W. Write psi_{t+1}=P_{t+1}Q psi_t and ell_t=||(I-P_{t+1})Q psi_t||². The total squared norm loss through any T steps is exactly Delta=sum ell_t. All actual states stay orthogonal to W and in P_R. At each time the common full-band loss of Q psi_t is <=ell_t, so (2) gives uniform
          ||(I-H) psi_t|| <= C sqrt(ell_t)+o(1),
and the same bound for its square root. The error is uniform and independent of the actual masks and vector. No sequence of rates in A_N needs to be compared with the word length below because we use only a fixed number L of intertwining dates.

Set T=L+j_N+2. For each t<=L the actual free telescope to the future state gives
      ||psi_t-Q^-j_N psi_(t+j_N)|| <= sqrt(j_N Delta).
Using (3) in its adjoint H form and the residence at that future time yields, for every needed static/dynamic cross,
      ||X psi_t|| <= o(1)+C sqrt(ell_(t+j_N))+sqrt(j_N Delta)
                   <= o(1)+C sqrt((j_N+1)Delta).
The same for XQ psi_t follows from Q psi_t=psi_(t+1)+actual discarded vector. This estimate is vectorwise, not a near-unit Schur assumption. Because L is fixed, the sum over the L intervening times costs only a constant C_{R_0} times the displayed error.

Use the exact algebra of the proved smooth OR pathwise intertwining, with Q replaced by C_R in the external definitions Z=F*C_R F and Z0=calE*C_R calE. All the same static crosses appear, and a dynamic cross a1 C_R b1 on physical P_R inputs equals P_R a1 Q b1 there (masks preserve P_R), so its norm on the vector is bounded by the original actual cross. Likewise b g C_R H psi_t is bounded by b g Q psi_t and (I-H)psi_t exactly as before. The final identity is now
    F*psi_{t+1}-Z F*psi_t
       = F*(P_{t+1}-P_R)Q psi_t+F*C_R(I-H)psi_t,
whose first term is bounded by sqrt(ell_t) because P_{t+1}<=P_R. Thus the verified pathwise algebra and fixed L telescope give
    ||F*psi_L-D_0,R^L F*psi_0||
                    <= o(1)+C_{R_0} sqrt((j_N+1)Delta).       (5)
No projection not already in the actual chronology was inserted into a free bridge.

The initial external scalar overlap is exactly zero; its external swap overlap is at most ||g Swap||<=C(1+r)/N=o(1), from g's hard A support and the exact normalized uniform Weyl expansion of Swap, as in the proved microscopic mixing argument. Hence (4) implies ||D_0,R^L F*psi_0||<=1/20+o(1). The final residence at L gives
     ||F*psi_L||²=<psi_L,H psi_L> >=1-Delta-C ell_L-o(1)
                                          >=1-C' Delta-o(1).           (6)
Thus along any such sequence A_N, true words of length T=L+j_N+2 with initial unit W-perp vector cannot have Delta→0 and j_N Delta→0 simultaneously.

Now suppose the claimed N-uniform finite block gap were false. Then for each positive integer n there exist arbitrarily large dimensions and some actual mask word of n steps within the fixed total bandwidth, and unit initial vector orthogonal W, whose final squared norm is at least 1-n^-3 (or arbitrarily close, since finite-dimensional norm attainment). Choose a strictly increasing subsequence N_n and corresponding words and vectors. Set A_{N_n}=min(n,log N_n), enlarged harmlessly for small n; it tends to infinity and is <=log N_n. Then r=sqrt(N_n) A_{N_n} is an allowed arbitrarily slow scale in the preceding proof, j_{N_n}=O(log A_{N_n})=O(log n), and T=L+j_{N_n}+2<n for large n. The first T steps of each actual word have total loss Delta<=n^-3 by exact monotone norm losses. Hence both Delta and j_{N_n} Delta tend to zero, contradicting (5),(6).

This proves there exist some fixed B_{R_0}, eta_{R_0}>0 and N_0 such that every allowed actual B_{R_0}-step word on the complement has norm <=1-eta_{R_0} for N>=N_0. Repeat these uniform blocks with any varying later masks and leftover contraction; because all masks and Q fix W and its orthogonal complement, subtracting P_pi restricts exactly to the complement. This gives (1). The diagonal argument never invoked estimates at fixed A_N or bounded effective product L; it used only the already audited arbitrarily slowly diverging effective-scale estimates.


### 5. Fixed-density signed microscopic occurrence corollary

At fixed R_0, the just-proved uniform block also upgrades the exact signed occurrence argument of native_complete_microscopic_total_non_autonomous_norm_mixing §3 to a fixed density threshold and true exponential error. For arbitrary masks P_t as above, expand the actual chronological polynomial
    P_m(z)= (zP_m+I-P_m) Q ... (zP_1+I-P_1) Q = sum_{k=0}^m z^k C_k.
It equals z^m I_W on the permutation span and reduces its orthogonal complement. On the circle |z|=Rcal>1 the normalized individual factors contract. In a block of B_{R_0}+1 factors the all-active normalized complement word contracts by at most 1-eta_{R_0}: its first Q and P put the vector in the first actual total range, then the B_{R_0} true projected steps are covered by the fixed block theorem. The complete norm sum of other patterns is at most (1+Rcal^-1)^(B_{R_0}+1)-1, by their exact polynomial expansion and contractivity. Choose a sufficiently large **fixed** Rcal (depending only on B_{R_0},eta_{R_0}) so this is <eta_{R_0}/2. Repeating complete blocks gives the normalized complement polynomial norm <=C e^(-c m) uniformly on the circle. Exact Cauchy extraction bounds any coefficient on W^perp by C Rcal^(m-k)e^(-c m). Summing geometrically over any subset K of k>=(1-delta)m with fixed 0<delta<c/(2 log Rcal) yields

   ||sum_{k in K} C_k - P_pi 1_{m in K}|| <= C' e^(-c' m).

Thus every such complete high-density microscopic-total selected signed union, including arbitrary varying actual masks, has signed trace 2 if its count set includes m, zero otherwise, up to O(N^4 e^(-c' m)) at Heisenberg times. This is a fixed positive missing-density allowance and true exponential error, not the slowly shrinking allowance of the growing polynomial-band theorem. It still does not show actual unrestricted unmarked histories satisfy that high incidence. No additional analytic input.
