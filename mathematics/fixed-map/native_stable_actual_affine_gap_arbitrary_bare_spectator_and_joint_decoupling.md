# Actual stable affine monitor gap with arbitrary-dimensional bare spectators and joint operator-moment decoupling

**Registry:** BGS-TRACE-1975. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**General native strengthening.** The actual mixed nonlinear/bare charge-commutator theorem gave the uniform strict affine gap in fixed unbalanced actual tensor degree. We now prove a stable version retaining the full actual balanced gap with **arbitrary-dimensional** quantum bare spectators, including arbitrary growing bare tensor degrees. This gives operator-norm decoupling of actual Haar moments from the entire simultaneously marked bare representation, uniformly across all exact affine mark calendars and arbitrary surjective mark conditioning. The mechanism uses an actual-only phase-commutator test and a genuinely operator-valued low-Weyl comparison with properly re-centered spectator spectral twists. It does not assert Haar behavior of the bare factor or the deterministic unmarked word.

## 1. Statement: a stable abstract spectator class

Keep literal odd N, actual \(U_N=e^{iN\tau A_N}M_N\), \(\tau=10^{-80}\), elementary modulation Z, and fixed actual tensor degrees p,q with p+q≥1. Put \(V_A=R_{p,q}(U_N),D_A=R_{p,q}(Z)\), with \(R_{p,q}(U)=U^{\otimes p}\otimes\bar U^{\otimes q}\). Let \(\mathscr B_N\) be any finite-dimensional spectator Hilbert space, with unitaries V_B,D_B such that \(D_B^N=I\) and the group commutator of \(D_B\) and \(V_B^{-1}D_BV_B\) is scalar. Their arbitrary powers then have scalar commutators as well. This class includes \(V_B=R_{s,t}(M_N),D_B=R_{s,t}(Z)\) for **any** bare tensor degrees s,t (not required fixed), since the precise bare modular Weyl covariance gives pairwise scalar Weyl commutators and tensoring powers retains that property. No bound on spectator dimension, scalar commutator or its dependence on N is imposed.

Use \(V=V_A\otimes V_B,D_0=D_A\otimes D_B\) and exact affine projections \(P_c=N^{-1}\sum_{m\bmod N}e_N(-cm)D_0^m\). They have rank \(N^{p+q-1}\dim\mathscr B_N\): for each spectator eigenphase, actual D_A has equal rank in all residues since one coordinate enters with coefficient ±1. The theorem is uniform in all c_0,c_1,c_2 and all spectators just defined:
\[
 \begin{array}{ll}
 p\ne q:&\|P_{c_2} V P_{c_1} V P_{c_0}\|\le\rho_{p,q}<1,\\
 p=q=r:&\|P_{c_2} V P_{c_1} V P_{c_0}|_{\mathscr P_{r,N}^\perp\otimes\mathscr B_N}\|
                       \le1-c_r/(\log N)^2 .
 \end{array}                                                       \tag{1}
\]
Here \(\mathscr P_{r,N}\) is the actual rank-r! collective tensor permutation span under normalized operator vectorization of the actual r-copy factors. On \(\mathscr P_{r,N}\otimes\mathscr B_N\) the operators are exactly identity on the actual span tensored with the spectator operators and affine spectator projections; the actual span and its complement reduce every factor. Constants depend only on fixed p,q and the literal native map, not on the spectator. The balanced result is a gap on the full actual complement even when some affine residues nonzero; on the actual invariant tensor spectator may of course survive nonzero affine projections.

## 2. Actual-only marginal invariant laws and pairing support with no spectator semiclassics

For unit x in ran P_{c0}, use x_j=P_{cj}Vx_{j−1} and L=1−||x_2||². Exact squared-loss telescoping from TRACE1939 gives for j=0,1,2 and every integer m
\[
       \|(D_{-j,A}^m\otimes D_{-j,B}^m)x-e_N(c_jm)x\|\le2\sqrt{2L},
\quad D_{-j,a}=V_a^{-j}D_aV_a^j .                                  \tag{2}
\]
A fixed finite product of these subgroup elements therefore fixes x up to the product scalar phase with error O(√L). Assume a sequence N→∞ and L→0, allowing arbitrary spectator Hilbert spaces, unitaries and residues. Take the positive Husimi probabilities of the actual p+q physical endpoint coordinates using the marginal density of x after tracing out B; transpose convention on incoming legs exactly as TRACE1932/1939. Along a subsequence they converge weakly to a probability ν on the fixed actual physical torus dimension. Actual full-power fixed-time Egorov gives ν invariant under each common actual G_j^u on all its endpoints: in testing actual observables tensored with I_B the spectator cancels exactly, and (2) cancels the affine scalar. No spectator semiclassical representation or dimension estimate is used.

To extract actual charge balance we do **not** assume the pure actual initial affine constraint. Use the actual commutator word \(F(u)=G_0^vG_1^uG_0^{-v}G_1^{-u}\), fixed v=1/14, as in the actual–bare theorem. For fixed real u use round-to-grid powers (same signed powers for inverse factors) and call the exact corresponding mixed quantum unitary \(\mathcal F_N=F_{A,N}\otimes F_{B,N}\). By the spectator assumption F_{B,N} is scalar, whereas the actual F_{A,N} has the fixed-time physical commutator action. By (2), \(\mathcal F_N x\) is within O(√L) of a unit scalar times x. Since the initial D_0 eigenrelation is exact, it follows that
\[
 \begin{split}
 \| (\mathcal F_N^*D_0\mathcal F_N-D_0)x\|&\le O(\sqrt L),\\
 \|[(F_{A,N}^*D_AF_{A,N}-D_A)\otimes I_B]x\|&\le O(\sqrt L).        \tag{3}
 \end{split}
\]
For the second identity factor the unitary D_B on the spectator, using its scalar F_B. The bound is independent of that scalar, the affine phases, and the spectator degree. The first line is simply the eigenrelation and two uses of the same unit-vector movement bound.

The actual smooth collective character symbol is \(f(z)=e(v_0\cdot\sum_i n_i z_i)\), with n_i=+1 on outgoing and −1 on incoming legs; D_A is its exact physical character quantization. For any fixed rational u near zero, the fixed-word Egorov limit for the actual difference in (3) and its squared norm gives \(f(F(u)^{\times(p+q)}z)=f(z)\) ν-a.e. In using a squared norm, fixed smooth symbol multiplication tends to its pointwise product by ordinary finite Weyl calculus (first truncate absolutely summable fixed Fourier coefficients; the finite Weyl phase tends to one). Use the countable rational u intersection and continuity, then differentiate in local torus lifts at u=0. As in the reviewed mixed actual–bare commutator proof, this yields
\[
                         \sum_i n_i F_*(z_i)=0\quad\nu\text{-a.e.},   \tag{4}
\]
where F_* is the real nonconstant native derivative \(v_0\cdot[(G_0^v)_*Z_{\theta_1}-Z_{\theta_1}]\). The literal stripe k*=(7,−5) has nonzero coefficient at τ, its pairing v0·Jk*=7 is nonzero, and shift v=1/14 changes its coefficient by −1. Thus F_* has positive Haar variance. This is precisely the previously checked nonconstant stripe, now with no spectator variable in the support relation. The right of the undifferentiated equality need not be constant as a function of actual z: it is enough that it remains unchanged under this commutator.

The actual marginal is invariant under every genuine actual group, hence so are its restrictions to the finite exact equality pattern strata. On each positive-mass stratum distinct class representatives have pairwise product Haar by the reviewed actual distinct-pair invariant uniqueness; each one-point marginal is Haar by taking its product with Haar (the diagonal then has zero mass), as in TRACE1932. Conditional pairwise Haar is sufficient: the variance of (4), rewritten as Σ_C b_C F_*(y_C)=0 with b_C=Σ_{i∈C}n_i, is exactly Var(F_*)Σ_C b_C². Hence every equality class is balanced. If p≠q this contradicts total actual charge; the first line of (1) follows uniformly by compactness, allowing the entire sequence of spectators to vary. If p=q=r, this instead proves ν supported on the union of actual permutation diagrams, and distinct representatives in each actual equality pattern still have conditional pairwise Haar. This holds regardless of all affine residues and spectators.

## 3. Stable operator-valued low-Weyl delocalization, with correctly re-centered spectral lifts

For actual balanced degree r identify R_{r,r} vectorization with the actual r-copy Weyl operator Hilbert space (normalized Hilbert–Schmidt), tensored with the spectator. Write H=L²(M,m), H_0=1^⊥ for bare physical torus with normalized Haar. The previous all-r proof establishes stable actual pair gap: for any unitary spectator actions and any scalar per-group phases, the classical positive full-subgroup average on H_0 tensored with all spectators has norm ≤q=1−γ/2<1. For completeness, identify a vector with a Hilbert–Schmidt map B from the conjugate spectator space to H0. Its transformed map is scalar times π(g)Bσ(g)*; the positive modulus (BB*)^1/2 transforms by π(g) alone. Self-adjoint HS dilation and the elementary inequality \(|||D|-|D'|||_{HS}≤||D-D'||_{HS}\) give the squared-difference budget with factor 2. The actual pair gap on H0⊗bar H0 gives the stable positive average gap after integrating. This proof works regardless of spectator dimension or whether the three scalar/spectator group choices extend jointly to a group representation. Only each full subgroup average must itself be an orthogonal projection. Decompose H^{⊗r} into constant/centered choices of every factor: every block except the actual constant line has at least one centered factor, and all other factors and B are arbitrary spectators in this argument.

For each j let \(E_{j,b}\) be the spectral projections of the exact bare subgroup generator D_{-j,B} (order dividing N), with b modulo N. Let c_j be a centered integer representative of its affine target, and **define effective centered twists**
\[
              a_{j,b}=\operatorname{center}(c_j-b\bmod N).          \tag{5}
\]
In the continuous-time comparison the jth spectator group is \(S_{j,c}(s)=\sum_b e((c_j-a_{j,b})s)E_{j,b}\), a unitary period-one group whose grid values equal D_{-j,B}^m at s=m/N. Choosing these lifted frequencies is essential: the difference of two naïvely centered integers need not be centered. Define the quantum and classical positive averages
\[
 \begin{split}
 T_N&=\tfrac13\sum_j\tfrac1N\sum_{m=0}^{N-1}e_N(-c_jm) D_{-j,A}^m\otimes D_{-j,B}^m,\\
 T_c&=\tfrac13\sum_j\int_0^1 e(-c_js)(\pi_j^s)^{\otimes r}\otimes S_{j,c}(s)\,ds .\tag{6}
 \end{split}
\]
Every term is a spectral projection of an actual discrete or continuous subgroup representation, so both averages are self-adjoint positive contractions. The classical stable argument gives norm ≤q on the whole actual-centered space (actual constants tensored with arbitrary B removed); there is no restriction on c_j,b or their joint dependence on N. The constant/centered decomposition reduces these averages. Uniform spatial Sobolev composition bounds for T_c on \(H^a(M^r;\mathscr B_N)\) follow by triangle, since S_{j,c}(s) is unitary on the spectator and independent of spatial variables; we never differentiate that potentially high-frequency time dependence.

Apply the scalar actual TRACE1939 low-Weyl estimate to each orthogonal block E_{j,b}, where the effective twist is precisely the centered integer a_{j,b}. The scalar estimate is uniform over all centered integers and holds for the whole scalar source Sobolev space. Tensoring that operator estimate with the identity on the block preserves its Hilbert norm; sum the **squares** over orthogonal E_{j,b}. Thus on the full B-valued function f, for any fixed integer a>r,
\[
 \|T_N(Q_N\otimes I)f-(Q_N\otimes I)T_c f\|
          \le C_{r,a}N^{-2}(\|f\|_{H^3}+N^{-a}\|f\|_{H^{a+3}}),    \tag{7}
\]
where Q_N is actual Weyl quantization. The constants are independent of spectral multiplicities, ranks and the number of phase blocks. The actual smooth-map/finite Fourier sine Egorov and temporal alias estimates underlying (7) are exactly those of TRACE1939 for the centered twist; re-centering (5) makes them applicable even when b is near an opposite modular endpoint from c_j. The Weyl alias bound \(||(Q_N\otimes I)f||≤||f||+C N^{-a}||f||_{H^a}\) and low cube exact isometry tensor similarly. All comparisons are dimension-free in B; no time derivatives of S_{j,c} enter.

Put K=floor(N^{3/5}), n=floor(b_r log N) with b_r small fixed so the finitely many Sobolev composition growth constants of T_c obey B_r^n≤N^{1/20}. On actual-centered low-cube f with arbitrary B-valued coefficients, the same log-iteration of (7) as in TRACE1939 gives
\[
           \|T_N^n(Q_N\otimes I)f\|\le C_r N^{-\eta_r}||f||       \tag{8}
\]
for fixed η_r>0. Indeed telescoped N^-2K³ B_r^n and alias terms decay, and the purely classical actual-centered norm is ≤q^n. This uses exactly the spatial derivatives in the fixed actual dimension, not the spectator dimension or a derivative of its lifted phases.

From (2), \(||(I-T_N^n)x||\le C n\sqrt L\). Self-adjointness, (8), and testing arbitrary **B-valued** low-cube centered f give actual-centered low-mode projection bound \(C_r(\log N\sqrt L+N^{-\eta_r})\). Now take x in \(\mathscr P_{r,N}^\perp\otimes\mathscr B_N\). Right multiplication by any actual tensor permutation R_π on the operator factor (identity on B) commutes with every mixed subgroup, W and P_c, preserving all losses and phases. Its transformed state x_π is orthogonal to the entire actual identity tensor B, exactly because x is orthogonal to every permutation tensor B. Hence for the actual low-Weyl projector L_K (including the identity mode)
\[
            \|(L_K\otimes I_B)x_\pi\|
                       \le C_r(\log N\sqrt L+N^{-\eta_r})\quad\forall\pi\in S_r .\tag{9}
\]
This is the full entangled spectator version of the previous low-mode estimate. There is no need to remove spectator constants or require a nonzero affine residue. On the actual invariant span itself we do not claim a gap, since the residual spectator can carry any of its own affine phases.

## 4. Actual projected complement log gap and affine-calendar decoupling

Suppose the second line of (1) fails uniformly. Take unit x in that complement with L_N log²N→0, allowing arbitrary spectators and affine residues. Use the exactly same sixteen fixed actual shear group words, pairing radii R_π on actual 2r physical endpoints, capped logs a_δ with δ=K/(C_1N), and scaled Fourier/operator and coherent-frame test bounds of TRACE1932/1939. They are actual-only observables; tensor each with I_B. From (2) the mixed words fix x projectively up to O_r(√L); conjugating the test by a mixed word conjugates only its actual factor. Thus their operator expectation drift tends to zero as before, since ||Op_N(a_δ)||=O_r(log N), and the actual Egorov/AW errors N^-2δ^-3+N^-1δ^-1+N^-1/2δ^-1 all vanish. The induced actual Husimi law has
\[
               \int(\tfrac1{16}\sum_a a_\delta(F_a^{\times2r}z)-a_\delta(z))\,d\nu_N=o(1).\tag{10}
\]
No pure-actual movement estimate on x is asserted: it is the mixed projective fixing that controls the actual-only expectation. For the lower caps, the prior paired Weyl/ambiguity convolution inequality holds on arbitrary actual marginal positive density by linearity in the density (or writing x in an orthonormal spectator basis and summing the homogeneous pure-state estimates). It gives
\[
      \nu_N\{R_\pi\le B\delta\}\le\|(L_K\otimes I)x_\pi\|²+C_r N/K²=o(1),\tag{11}
\]
by (9). The weak limit is actual multiset-paired by §2. Distinct representatives have pairwise Haar within every invariant actual equality pattern, so all nonzero diagram distances are bounded away from the upper cap scale except for mass O_r(B²r_0²), exactly as the reviewed drift proof. Small nonzero radii away from lower caps experience a fixed positive average log stretch under the sixteen actual words; upper diagrams beyond transition remain zero; outside the good set each summand is bounded below by −log B. Reduce fixed r_0 and use the union over r! diagrams. The same quantitative liminf positive contradiction to (10) as TRACE1932/1939 therefore yields the second line of (1), uniformly across arbitrary spectators. Every estimate is on fixed actual dimension, including the Husimi compactness and log distance test; entanglement with the spectator never has to be approximated by a factorized state.

For arbitrary fixed deterministic affine calendar c=(c_0,…,c_{d−1}) form \(\mathcal M(c)=P_{c_{d-1}}V\cdots P_{c_0}V\). The internal d−1 edges group into floor((d−1)/2) affine triples, sharing exact idempotent boundary projections; the complement in (1) reduces every factor. In the balanced case let Π be the actual Haar rank-r! projector. On Π tensored B the calendar acts exactly as \(\Pi\otimes M_B(c)\), with M_B(c) using the spectator-only D_B affine projections and V_B. Thus
\[
     \|\mathcal M(c)-\Pi\otimes M_B(c)\|\le
              \exp[-c_r\lfloor(d-1)/2\rfloor/(\log N)^2],          \tag{12}
\]
whereas in unbalanced actual degree the full norm is ≤ρ_{p,q}^{floor((d−1)/2)}. The last projection bounds the rank of the balanced difference or unbalanced calendar by N^{p+q−1}dim B.

For independent uniform scalar marks b_t define actual \(Y_b=Z^{b_{d-1}}U_N\cdots Z^{b_0}U_N\), spectator \(Y_{B,b}=D_B^{b_{d-1}}V_B\cdots D_B^{b_0}V_B\), and condition b on any surjective linear map Λ onto (Z/N)^k and target t. The exact normalized conditional indicator inserts the Fourier sum over all N^k characters, giving mixed chronological calendars c=Λ^Tξ with coefficients e_N(ξ·t). In every term (12) splits off its exact spectator calendar, and their Fourier sum is precisely the **conditioned spectator moment**, not an unconditioned surrogate. Therefore
\[
 \boxed{\left\|\mathbb E[R_{r,r}(Y_b)\otimes Y_{B,b}\mid\Lambda b=t]
              -\Pi\otimes\mathbb E[Y_{B,b}\mid\Lambda b=t]\right\|
     \le N^k e^{-c_r\lfloor(d-1)/2\rfloor/(\log N)^2}.}            \tag{13}
\]
If p≠q the corresponding full expectation norm is ≤N^k ρ_{p,q}^{floor((d−1)/2)}. This uses no Fourier rank structure beyond surjectivity; affine targets and shifts may vary independently at every time. The spectator representation is the same at every date as specified in the theorem, while its affine phase projectors change freely. Op-norm decoupling is independent of spectator dimension, including arbitrary growing bare tensor orders. Taking a full trace yields mixed trace estimates with factor N^{p+q−1}dim B termwise; such trace statements require tracking that possibly growing factor. Alternatively taking any deterministic unit matrix coefficient on the spectator *before* taking actual trace avoids the spectator dimension entirely (safe bound N^{p+q} times the op-norm error). This is genuine neutral/charged joint conditional moment decoupling of the simultaneously marked actual and bare paths, and also of any spectator in the stated class, not simply uncorrelated fixed trace scalar observables.

For actual balanced order fixed, d/log³N→∞ and k=o(d/log³N) suffice for (13) and actual trace against any spectator unit matrix coefficient to converge to the Haar-projected value. Unequal actual trace moments with such coefficient already decay under the corresponding stronger constant-gap condition. This result imposes no claim on the bare balanced invariant classification, time-varying spectator dynamics beyond the stated fixed pair, or arbitrary whole-path scalar weights (unless represented by this controlled spectator). Marking all d dates deterministically, broad union of affine calendars, and the signed unmarked W6 pin remain fundamentally separate. Full BGS/Sine₂ is not inferred.

**Dependencies.** Reviewed actual native TRACE1917 distinct-pair invariant and literal nonconstant stripe; TRACE1932 all-fixed-order stable pair gap, actual shear words, low cap and log-distance drift; TRACE1939 exact affine all-power fixing, centered scalar Fourier alias and uniform full-power Egorov; [native mixed actual bare affine gap and closed gauge complex gaussian](https://github.com/ChurilovMaksim/BGS/blob/main/mathematics/fixed-map/native_mixed_actual_bare_affine_gap_and_closed_gauge_complex_gaussian.md) SHA d2df440d97cdb5581d02480f8695dfd8606910443b2fb50ac9dfafb6ad6a2072 for the actual commutator derivative. New arguments are the spectator-free marginal phase relation (3), the re-centered operator-valued comparison (5)–(8), and stable joint conditional operator decoupling. Finite tests/Lean kernels certify narrow finite phase, spectral-block and factorization identities, not the native semiclassical proof itself.
