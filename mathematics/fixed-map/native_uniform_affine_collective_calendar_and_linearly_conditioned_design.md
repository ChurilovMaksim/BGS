# Actual uniform affine total-hop calendar gap and arbitrarily linearly conditioned phase-marked design

**Registry:** BGS-TRACE-1939. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**General-order extension of the reviewed balanced logarithmic collective gap and unbalanced fixed-order gap.** Use the exact literal native odd-dimensional \(U_N\), \(\tau=10^{-80}\), elementary phase \(Z=W_{(0,1)}\), and native classical period-one group triple \(G_j^s\). The earlier exact total-hop theorem handled zero-phase projection. We now allow **every affine residue independently at every observed date**, retaining a uniform two-step gap except the exact permutation invariant directions. This lets one impose an arbitrary growing collection of surjective linear constraints on the independently phase-marked product while preserving all fixed moments. It is not a theorem about fully specified zero marks or the original fixed U_N^d.

For fixed nonnegative tensor degrees p,q with p+q≥1 let \(\mathcal K_{p,q,N}=(\mathbb C^N)^{\otimes p}\otimes(\overline{\mathbb C^N})^{\otimes q}\), \(W=R_{p,q}(U_N)=U_N^{\otimes p}\otimes\overline U_N^{\otimes q}\), \(D_0=R_{p,q}(Z)\), with additive character \(e_N(c)=e^{2\pi i c/N}\). For any centered representative \(c\in\mathbb Z/N\mathbb Z\) put
\[
 P_c=\frac1N\sum_{m=0}^{N-1} e_N(-cm)D_0^m .
\]
These are exact orthogonal projections on the eigenphase \(e_N(c)\), of rank \(N^{p+q-1}\), by the single affine modular total-phase coordinate equation (coefficient ±1). If p=q=r, identify the space with the r-copy physical adjoint operator space by normalized vectorization, and let \(\mathscr P\) be the permutation span of rank r!, \(\Pi\) its orthogonal projector, as in the earlier all-r gap. Permutations fixed by all W,Y and D0 imply \(P_0\) identity and \(P_c\) zero on that span when c≠0; the complement reduces all these operators.

**Theorem 1 (local affine triples).** For every fixed (p,q) there are sufficiently large odd N and constants independent of all three residues \(c_0,c_1,c_2\) such that:
* if p≠q, \(\|P_{c_2}W P_{c_1}W P_{c_0}\|\le\rho_{p,q}<1\), uniformly for all three residues;
* if p=q=r, \(\|P_{c_2}W P_{c_1}W P_{c_0}|_{\mathscr P^\perp}\|\le1-c_r/(\log N)^2\), uniformly for all three residues. When any c_j≠0 the same bound holds on the **full** space, since the permutation span is annihilated; when all three vanish, exactly that permutation span remains fixed.

Theorem 1 generalizes the actual zero-total-hop norm proofs without claiming any gap for a general coarse union of residues, whose operator may have interference between different residues. No dependence on tensor orders growing in N is claimed.

**Theorem 2 (conditional ensemble).** Fix a clock d=d_N≥1 and let m=(m_0,…,m_{d-1}) initially uniform independently in \(\mathbb Z/N\). For any integer linear map \(\Lambda:(\mathbb Z/N)^d\to(\mathbb Z/N)^k\) that is surjective, and any target t, condition this uniform mark vector on \(\Lambda m=t\). Form the actual product \(Y=(Z^{m_{d-1}}U_N)\cdots(Z^{m_0}U_N)\). For p=q=r denote the resulting conditional expectation of \(R_{r,r}(Y)\) by \(M_{r,\Lambda,t}\). Then uniformly over **all** such maps and targets,
\[
 \|M_{r,\Lambda,t}-\Pi\|
        \le N^k\exp\left[-c_r\lfloor(d-1)/2\rfloor/(\log N)^2\right],    \tag{1}
\]
where \(\Pi\) is the Haar balanced projector from the earlier all-r proof. For p≠q,
\[
 \|\mathbb E[R_{p,q}(Y)\mid\Lambda m=t]\|
        \le N^k\rho_{p,q}^{\lfloor(d-1)/2\rfloor}.                         \tag{2}
\]
The corresponding mixed trace moments equal \(\mathbf1_{p=q}p!\) up to the same right side multiplied by \(N^{p+q-1}\) (p=q=0 is exactly 1). In particular if \(d/(\log N)^3\to\infty\) and \(k=o(d/(\log N)^3)\), all fixed mixed moments converge to those of a centered standard circular complex Gaussian, and the conditional trace law converges weakly to it, uniformly in the conditional experiment along any sequences of such maps/targets. This includes \(k=o(N/(\log N)^3)\) arbitrary exact linear constraints at fixed positive Heisenberg bands d\(\asymp N\). It allows, for example, fixed or growing independent mark-sum constraints and individually fixed sparse marks. These are balanced and unbalanced moment statements for an explicit mark experiment, not full total-variation mixing or the deterministic unmarked word. Conditioning all d marks remains outside this bound.

## 1. Affine loss, limiting charge relation, and uniform unbalanced gap

For a unit x∈ran P_{c0}, put x_1=P_{c1}Wx and x_2=P_{c2}Wx_1. Let L=1−||x_2||² be the sum of the two squared orthogonal discarded norms ℓ_1²+ℓ_2². For j=0,1,2 define \(D_{-j}=W^{-j}D_0W^j\). Since \(x_j\) is exactly in the c_j phase space, while \(\|W^j x-x_j\|\le\ell_1+\ell_2\le\sqrt{2L}\), for every integer m
\[
          \|D_{-j}^m x-e_N(c_jm)x\|\le2\sqrt{2L}.                        \tag{3}
\]
This is the actual full-power **projective fixing** estimate; there is no m-fold accumulation. On operator Hilbert space use the same formula after vectorization. In physical expectation of any observable, the scalar phase cancels, so (3) yields the same invariance estimates as literal fixing, for every fixed product of the original subgroup elements.

Suppose a sequence of affine triples and unit near-survivors has L_N→0. Pass to a Husimi weak limit on the p+q physical endpoint coordinates, with transpose quantization on incoming legs. The one-point actual full-power Egorov (finitely many fixed kicks surrounding the bare power) and fixed-degree tensorization yield invariance under all diagonal \(G_j^s\). Pass further to a subsequence so the fractional centered initial residues c0/N converge in the torus to s0. Exact P_{c0} state condition implies that the norm square of the collective phase operator minus \(e_N(c_0)I\) on x is zero. Its fixed smooth symbol is phase \(e^{2\pi i v_0\cdot\sum_a n_a z_a}\), charges +1 for each outgoing, −1 for each incoming, and \(v_0=(0,1)\). Thus the limiting probability satisfies
\[
             e^{2\pi i v_0\cdot\sum_a n_a z_a}=e^{2\pi i s_0} .            \tag{4}
\]
The constant on the right need not be 1. The proof of the earlier charge-variance rigidity needs only a constant: restrict to each invariant exact equality pattern and normalize. One-point invariant law is Haar by the product-with-Haar argument from actual distinct-pair invariant uniqueness; each distinct representative pair has product Haar law. Differentiating (4) under exact G1 (rational-times countable intersection and continuity) gives \(\sum_C b_C F(y_C)=0\), with class charges b_C and the literal nonconstant real \(F=v_0\cdot J\nabla\theta_1\) (direct stripe k*=(7,−5), nonzero native coefficient and v0·Jk*=7). Pairwise product Haar implies its variance is \(\operatorname{Var}_m(F)\sum_C b_C^2\), hence every class charge vanishes. If p≠q this is impossible because the total charge is nonzero. Compactness contradiction proves the local unbalanced norm gap uniformly across residues, not just for each individual sequence of them. If p=q=r it implies exact multiset pairing support in the limit and also forces right side of (4) equal to 1; the latter is not needed below. Distinct representatives have the same pair product law conditional on each exact equality pattern. No higher-order joint law hypothesis appears.

## 2. Uniform twisted classical gap including arbitrary phase triples

For r fixed and balanced use \(H=L^2(M,m)=\mathbb C1\oplus H_0\). Let \(\pi_j^s\) be the one-point unitary pullback representation of the exact groups. For three centered integer residues c_j, now regarded as integers for the classical circle spectrum, define the positive self-adjoint twisted average
\[
       T_{r,\boldsymbol c}=\tfrac13\sum_{j=0}^2 \int_0^1
                         e^{-2\pi i c_j s}(\pi_j^s)^{\otimes r}\,ds.     \tag{5}
\]
Each term is the exact orthogonal spectral projection of that periodic one-parameter unitary group onto its integer c_j frequency: idempotency via group convolution, self-adjointness via s→−s, and positivity as an orthogonal projection. The three integers may differ. The earlier **stable** classical gap argument from actual pair L² gap γ is unchanged under arbitrary scalar phases, as can be checked directly. On any nonconstant centered tensor block write a unit ξ as a Hilbert--Schmidt map B from the conjugate auxiliary tensor into H0, and W_B=(BB*)^{1/2} a unit HS operator on H0. For a particular j,s the phase-twisted transformed map is \(B'=e^{-2\pi i c_j s}\pi_j^s B\overline\sigma_j^s{}^*\); the scalar and spectator cancel in \((B'B'^*)^{1/2}=\pi_j^s W_B(\pi_j^s)^*\). Applying the self-adjoint HS dilation modulus inequality of the earlier all-r proof to B,B' gives
\[
 \|W_B-\pi_j^s W_B(\pi_j^s)^*\|_{\rm HS}^2
       \le2\|B-e^{-2\pi i c_j s}\pi_j^s B\overline\sigma_j^s{}^*\|_{\rm HS}^2.
\]
The left averaged over the three full subgroups is at least 2γ by the *untwisted* actual classical pair gap on H0⊗bar H0. The right equals four times the twisted Dirichlet form (positive average). Therefore on each nonconstant tensor block norm of (5) ≤1−γ/2 uniformly in all integers. The phase factors need not themselves define a single character of the generated group; the pointwise dilation comparison uses only unit modulus per subgroup element. On the constant line this positive average acts by \(\#\{j:c_j=0\}/3\). Hence whenever at least one centered c_j≠0,
\[
                    \|T_{r,\boldsymbol c}\|\le q_*:=\max(2/3,1-\gamma/2)<1.\tag{6}
\]
When all three vanish the usual centered gap applies instead and constants are fixed. Uniform Sobolev bounds of (5) of any fixed finite order follow by triangle over the fixed smooth group compositions, since phase weights have modulus one. Thus those bounds are independent of the integer twists, including twists growing with N.

## 3. Uniform full-power quantum low-Weyl comparison for arbitrary centered twists

The quantum self-adjoint positive twisted average is
\[
 T_{r,N,\boldsymbol c}=\tfrac13\sum_{j=0}^2\tfrac1N\sum_{m=0}^{N-1}
                                      e_N(-c_jm) D_{-j}^m.              \tag{7}
\]
In the balanced operator interpretation D_-j acts by conjugation by the collective chronologically conjugated Z, and each summand group spectral average is an orthogonal projection. The previous all-r alias/Duhamel estimate for the actual grid full powers is unchanged on weighting by unit phases; the only additional issue is comparing the weighted grid to the weighted integral uniformly even for large c_j. We do not differentiate the rapidly oscillating phase in a grid Riemann sum. Instead for a smooth f on \(M^r\), put \(F_j(s)=(\pi_j^s)^{\otimes r}f\), a smooth 1-periodic H^b-valued function. Its Fourier coefficient at integer u satisfies
\[
        \|\widehat F_j(u)\|_{H^b}\le C_{r,b}(1+|u|)^{-2}\|f\|_{H^{b+2}}\tag{8}
\]
for every fixed integer b≥0 by integrating by parts twice in s, using the fixed smooth group generator first-order derivative and uniform bounded composition. The Fourier series converges absolutely in H^b. The exact weighted grid average is the sum of coefficients with index c_j+kN, k∈Z, by finite character orthogonality; the integral is the single coefficient at c_j. For centered c_j, |c_j+kN|≥N|k|/2 for k≠0. Equation (8) thus gives the **uniform** grid comparison
\[
      \left\|\tfrac1N\sum_m e_N(-c_jm)F_j(m/N)
                    -\int_0^1 e^{-2\pi i c_j s}F_j(s)ds\right\|_{H^b}
                  \le C_{r,b}N^{-2}\|f\|_{H^{b+2}}.                     \tag{9}
\]

Fix an integer a>r for the alias bound \(\|Q_N f\|_{HS}\le\|f\|_2+C_r N^{-a}\|f\|_{H^a}\) from the reviewed all-r proof. Its grid full-power residual is \(O_r(N^{-2}(\|f\|_{H^3}+N^{-a}\|f\|_{H^{a+3}}))\), from the exact finite Weyl sine error and fixed finite kicks as before. Quantize (9) with b=0,a and combine. Uniformly in every centered triple,
\[
 \|T_{r,N,\boldsymbol c}Q_N f-Q_N T_{r,\boldsymbol c}f\|_{HS}
       \le C_{r,a}N^{-2}(\|f\|_{H^3}+N^{-a}\|f\|_{H^{a+3}}).          \tag{10}
\]
Here H² grid error is absorbed in H³, all constants independent of integer twists. There is no assumption of small fractional c_j/N or of Nτ small. Uniform Sobolev composition bounds independent of twists and (6) allow exactly the earlier telescoping through \(n=\lfloor b_r\log N\rfloor\) artificial average iterations at low cube \(K=\lfloor N^{3/5}\rfloor\): choose b_r tiny so Sobolev growth B_r^n≤N^1/20. For any f supported on the centered cube (now not necessarily centered in mean), provided some c_j≠0, we obtain
\[
                  \|T_{r,N,\boldsymbol c}^n Q_N f\|_{HS}
                            \le C_r N^{-\eta_r}\|f\|_2                  \tag{11}
\]
with η_r>0 independent of the affine residues. Indeed telescoped (10) is at most C n N^-3/20, and final quantum alias correction ≤C N^-a B_r^n K^a, while classical norm decays as q_*^n. The low-cube quantization is isometric.

Equation (3) implies \(\|(I-T_{r,N,\boldsymbol c})X\|\le2\sqrt{2L}\) in the balanced operator space. By positivity/self-adjointness and (11), test against any low-cube input f to bound its full low projection:
\[
             \|L_{K,r,N}X\|\le C_r(\log N\sqrt L+N^{-\eta_r})            \tag{12}
\]
without requiring X⊥I, since (6) removed constants too. Right multiplication by any tensor permutation R_π commutes with all D_-j, W and every affine P_c, preserving the projective losses and phases. Thus (12) applies to every XR_π, simultaneously for fixed r. In the case all c_j=0 we instead use the prior centered estimate on the permutation complement. No orthogonality assumption on the low-cube test is needed for nonzero triples.

## 4. Log-distance contradiction and the complete affine calendar estimate

Suppose the balanced full norm bound fails on a sequence of triples with at least one nonzero residue. The failure yields unit X_N with L_N log²N→0, without a permutation-complement assumption. The exact projective all-power bound (3), with each scalar phase cancelling in physical expectation, gives the same fixed group-word expectation drift bound as the reviewed all-r log-distance proof. In particular with the same sixteen fixed native shear words F_a, r! physical pairing radii R_π, capped logs a_δ at δ=K/(C_1N) and same fixed scaled Fourier/Egorov and Gaussian AW bounds, the positive Husimi probability obeys
\[
             \int(\tfrac1{16}\sum_a a_\delta(F_a^{\times2r}z)-a_\delta(z))
                                               d\nu_N(z)=o(1).           \tag{13}
\]
To be explicit, if the quantum word consists of finitely many subgroup factors each of which fixes X up to its designated phase and O(√L) by (3), the word fixes X up to the product phase and the sum of those errors. Expectation difference of observable norm O_r(logN) does not see this scalar; hence (13) with the same o(1) bound. All smooth scaled symbol estimates and finite coherent-frame identities depend only on actual group words and fixed r, not on their observed phases.

By (12) in every chart, the exact paired Weyl/ambiguity convolution gives \(\nu_N\{R_\pi\le B\delta\}\le\|L_{K,r,N}(XR_\pi)\|^2+C_r N/K^2=o(1)\), union over all r! charts. By §1 the weak limiting probability is multiset paired and every distinct class representative pair has product Haar law conditional on its equality pattern. Thus upper-transition bad mass O_r(B²r_0²) as in the reviewed proof: outside this event, all nonzero diagram distances exceed 2B r0, at least one diagram vanishes. The open good set has each chart distance <r0/(2B) or >B r0, with at least one small. After discarding the lower caps, every small chart remains in exact-log middle under each word and average stretch ≥g; every large chart contributes zero; outside good set drift bounded below by −r! log B. The all-r proof's same estimate gives liminf ≥g/2 after reducing fixed r0, contradictory to (13). This proves the balanced uniform norm gap for every sequence of nonzero affine triples; combined with the prior all-zero-permutation-complement theorem proves Theorem 1. For any nonzero c_j, the initial/bulk permutation vectors are killed by that projection, so the bound is on the full product. The proof treats even triples whose residues vary arbitrarily with N or approach zero as fractions.

For a chronological calendar c=(c_0,…,c_{d−1}) form
\[
             M(c)=P_{c_{d-1}}W\cdots P_{c_0}W .                            \tag{14}
\]
Starting with its first projection, there are d−1 internal edges, and pair adjacent internal edges into \(\lfloor(d-1)/2\rfloor\) triples (adjacent triples may share a boundary date, with an idempotent midpoint projection; the norm product estimate is valid). All factors preserve the permutation complement in the balanced case. Theorem 1 bounds the product on that complement by \(e^{-c_r\lfloor(d-1)/2\rfloor/\log^2N}\), uniformly for *every* residue calendar, regardless of how many nonzero phases or how they are spaced. On permutation span M(c) is identity if every c_j=0, otherwise zero. In the unbalanced case full M(c) norm ≤ρ^floor((d−1)/2). The range of every calendar is contained in the last affine projection, so rank at most N^{p+q−1}; for all-zero balanced calendar the same bound holds for its difference from \(\Pi\). This is a deterministic actual phase-labelled transfer statement, not an absolute sum over calendar weights or an estimate for arbitrary unions of residues per date.

## 5. Fourier conditioning on any surjective linear family

For a surjective linear map Λ as in Theorem 2, the original uniform m assigns probability N^-k to each fiber, by equal fiber sizes. Exact character orthogonality on the finite module gives
\[
 \mathbb E[R_{p,q}(Y)\mid\Lambda m=t]
        =\sum_{\xi\in(\mathbb Z/N)^k} e_N(\xi\cdot t)\,M(\Lambda^{\mathsf T}\xi).\tag{15}
\]
Indeed multiply each product by \(\sum_\xi e_N(\xi\cdot(t-\Lambda m))\), the inverse-probability normalized fiber indicator. Independence of the original marks then lets each weighted expectation at a date be exactly its affine projector P_{c_j}W, \(c=\Lambda^{\mathsf T}\xi\). This uses finite groups also for composite N; surjectivity makes the transpose injective because if Λ^T ξ=0 then ξ·y=0 for every y attained by Λ, so ξ=0 modulo N. Thus only ξ=0 in (15) has identically zero calendar. On balanced permutation span (15) acts exactly as identity, and on complement triangle over N^k terms with the uniform affine calendar estimate of §4 proves (1); in the unbalanced case full triangle proves (2). For the trace difference, take the trace of each calendar separately, bounding by its rank N^{p+q−1} times the corresponding norm error; this also handles the sum whose rank need not itself be that small. Vectorization identity \(\operatorname{Tr}R_{p,q}(Y)=(\operatorname{Tr}Y)^p\overline{(\operatorname{Tr}Y)}^q\) gives the promised conditional mixed moments. At fixed p,q, if d/log³N→∞ and k=o(d/log³N), the exponent k log N plus (p+q−1)log N is o(d/log²N), so all errors tend to zero. The same higher even moment tightness/uniform integrability and Gaussian characteristic-function Taylor argument as the independently reviewed unbalanced theorem gives weak circular Gaussian trace law along every such sequence of Λ,t. No independence of marks after conditioning is assumed in the calculation; all algebra uses exact insertion of fiber indicator into the original independent mark average.

**Scope and remaining barrier.** The uniform affine triple/calendar gap is an actual norm theorem, stronger than the zero-phase gap and allowing exact arbitrary residues. Its Fourier conditioning consequence handles a growing number of arbitrary independent linear constraints at a Heisenberg clock but not a fully prescribed word, where the N^k weight would overwhelm the gap. Broad apertures, arbitrary coherent unions of many residue calendars, the all-zero deterministic chronological trace U_N^d, signed BGS factorial trace cancellation and local level statistics remain unresolved. The result is a fixed-order conditional phase-marked design and trace law of the specified native auxiliary experiment, not a proof of unmarked BGS.
