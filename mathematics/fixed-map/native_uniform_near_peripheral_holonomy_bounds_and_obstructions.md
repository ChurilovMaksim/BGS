# Quantitative actual holonomy criteria and obstructions at small winding

**Registry:** BGS-TRACE-1290.

## Dimension-uniform near-peripheral resonances force approximate simultaneous physical holonomy invariance

**Theorem.** Use the actual finite Bloch bundle, linear dual base B, literal native fixed coupling, and the unitary k-copy tensor adjoint cocycle \((\operatorname{Ad}V_\xi)^{\otimes k}\) for a fixed positive integer k. Work in a fixed sufficiently weak symbolic Hölder exponent for the normalized future transfer L, as in the audited exact pressure and holonomy theorems. There are fixed constants r0<1, a>0, C>0, independent of large odd N, such that every eigenvector f of L of eigenvalue z, r0<=|z|<=1, normalized in L² of the scalar Parry probability, gives a genuine physical measurable tensor section F on the dual torus of norm one. Set delta=1-|z|². For every integer j>=1 and every dual winding l in Z²,
\[
 \left\| \big((\operatorname{Ad}W_l(\xi))^{\otimes k}-I\big)F(\xi) \right\|_{L^2(d\xi)}
 \leq C |z|^{-j}\{ j\sqrt{\delta} + \min(1,[(1+|l|)\lambda^{-j}]^a)\}.
 \tag{1}
\]
Here W_l is the exact physical dual homoclinic unitary loop, not a truncated semiclassical approximation. The same bound applies to covariance under any real displacement of size at most |l| along either of the two dual eigenlines, using its corresponding true stable or unstable holonomy and comparing F at the translated base point. In particular if delta_N tends to zero and log(1+R_N)=o(delta_N^-1/2), then the supremum of the left side over all |l|<=R_N tends to zero; take j proportional to log((1+R_N)/delta_N). For delta=0 the left side is exactly zero. Thus near-peripheral tensor resonances of Heisenberg-scale moduli must be approximately invariant under a simultaneously superpolynomially large library of actual holonomy matrices (in fibrewise averaged norm). This is a quantitative necessary condition, not a tensor transfer gap or higher-moment estimate: a uniform second- or higher-design type inequality for those true matrices is still needed. Exact fixed-N holonomy SU(N) density alone does not give that inequality.

## 1. Uniform symbolic regularity and physical translation modulus

Use the fractional Weyl trivialization and exact unitary comparison of native_dual_bloch_holonomy_cross_spectral_multiplicity.md §§1–2. The same fixed finite Markov cover and centered-cylinder chart choices can be made for all N, since the base B is fixed. In these charts the actual one-step matrices have local Lipschitz bound O(tau+1/N), by exact translated finite Fourier Hamiltonian and unitary Duhamel. On compact bounded lifts, changes of chart are fixed Weyl matrices times scalar phases; scalar phases disappear in the adjoint and tensor adjoint. Thus the pulled-back two-sided tensor adjoint cocycle A has a Hölder bound with constants and exponent independent of N for each fixed k: when sufficiently many central symbols agree the same domain and arrival charts apply and the coding map has fixed Hölder modulus; otherwise use the trivial norm-difference bound two. The exact stable future normalization of native_exact_quantum_modulus_pressure_zero_bloch_transfer.md §3 then likewise has uniform Hölder constants and a uniform weakened exponent. Indeed compare finite products of the first floor(r/2) dates for sequences agreeing on a centered r-window by unitary telescope, and sum the uniform geometric stable tails. Denote the unitary gauge by C(x), its future cocycle by A^+(x). All constants below may depend on this fixed k and actual map.

On the fixed weaker Hölder space the normalized predecessor transfer satisfies [Lf]<=theta[f]+C||f||_infty with theta<1 independent of N (same matching predecessor lists and scalar Parry weights; use the uniform cocycle bound). Fix r0 strictly between theta and 1. For an eigenvector f with |z|>=r0, it follows that [f]<=C'||f||_infty. If f has L² norm one, its supremum is uniformly bounded: at a point maximizing its norm, all points in a fixed sufficiently long future cylinder have norm at least half the supremum by this uniform relative Hölder bound. The minimum Parry mass of such fixed-length nonempty cylinders is positive. Integrating over that cylinder gives ||f||_infty<=C''. Consequently both the sup norm and Hölder seminorm are uniform for these normalized eigenvectors.

Undo the future gauge C in the two-sided coding and then the chosen unitary fibre chart. Almost everywhere the coding is one-to-one (the invariant Markov boundary union is Haar-null), and the Parry measure projects to Haar. This defines the physical section F with L² norm one, uniform essential sup bound, and uniform symbolic Hölder modulus in common chosen charts. We now need a **physical** L² translation estimate despite the possibility of coding boundaries. For real t with |t| small, let T_t denote the exact fractional Weyl map between the two fibres. Use a fixed polygonal Markov partition of the linear toral automorphism B with boundaries finitely many straight stable and unstable segments; or use its fixed finite refinement used in selecting charts. If the points xi and xi+t have the same centered itinerary on [-r,r], r sufficiently large for chart labels to agree, their fibre values identified by T_t differ by O(theta_1^r), theta_1<1 uniform, from the preceding uniform symbolic Hölder bounds. In a common real-lift fractional chart this identification acts as identity on the tensor adjoint up to a scalar which cancels, by the exact Weyl product. The exceptional base set has Haar measure at most C|t| lambda^r: if any itinerary differs, for some |s|<=r the point B^s xi lies within C lambda^{|s|}|t| of a partition boundary. Haar invariance, the elementary linear-segment neighborhood area O(epsilon), and the geometric sum give the bound (a large bound is harmless). On this exceptional set use the uniform essential sup bound. Take r=floor((1/2)log_lambda(1/|t|)) and adjust constants for moderately large t. It follows, for a fixed a in (0,1), that
\[
 \|F(\xi+t)-(\operatorname{Ad}T_t)^{\otimes k}F(\xi)\|_{L^2(d\xi)} \le C\min(1,|t|^a).
 \tag{2}
\]
No differentiability across coding boundaries or pointwise regularity at a distinguished twist is assumed. The same estimate holds for any real lift t, using the trivial bound for |t| not small.

## 2. Exact covariance residual and long true holonomy comparisons

All norms below are actual fibre Hilbert norms (normalized Hilbert–Schmidt after the fixed tensor adjoint identification), and all fibre maps in the comparisons are unitary. On the future coding Lf=z f gives the exact conditional-expectation/Jensen identity
\[
 \|A^+(x)f(x)-z f(\sigma x)\|_{L^2(\mu)}^2
 =1+|z|^2-2\Re(\overline z,\langle Lf,f\rangle)=1-|z|^2=\delta .
\]
Here the Hermitian pairing is linear in the first argument, and the predecessor weights are the exact scalar conditional probabilities. This identity does not assume a pointwise covariance equation when |z|<1. Undo the unitary future gauge and coding to get, on the physical dual torus,
\[
 \|A(\xi)F(\xi)-z F(B\xi)\|_2=\sqrt{\delta},
 \qquad A(\xi)=(\operatorname{Ad}V_\xi)^{\otimes k}.
 \tag{3}
\]
The physical base Haar measure is invariant. Unitary forward telescope of (3), using |z|<=1, gives ||A^{(j)}F-z^j F\circ B^j||_2<=j sqrt(delta). Backwards from (3) gives ||A^{(-j)}F-z^{-j}F\circ B^{-j}||_2<=j |z|^{-j}sqrt(delta); expand the corresponding shifted/inverted residual with powers z^-1.

Take any real displacement b along the stable eigenline. In the exact fractional chart conventions the finite true stable comparison is
\[
 S_j(\xi,b)=V^{(j)}_{\xi+b}{}^* T_{B^j b} V^{(j)}_\xi ,
\]
on the two actual fibres. Its limit S_b has operator tail <=C tau |b|lambda^-j by the exact unitary translated-kick comparison, uniformly in large N, base and real displacement. The tensor-adjoint tail is <=C_k times this; also use the trivial difference bound two if larger. Compare the tensor action of S_j on F(xi) to F(xi+b): multiply both by the arriving fibre A^{(j)}(xi+b), an isometry. The two forward residuals in (3) telescope to total error <=2j sqrt(delta); for the remaining terms use (2) on B^j xi with displacement B^j b and factor |z|^j<=1. Therefore
\[
 \|(\operatorname{Ad}S_b)^{\otimes k}F(\xi)-F(\xi+b)\|_2
 \le C\{j\sqrt{\delta}+\min(1,(|b|\lambda^{-j})^a)\}.
 \tag{4}
\]
The tail is absorbed by decreasing a to <=1 and adjusting C. All norms are over Haar in the departing base, so translating or applying B^j to that base changes none of the estimates. For an unstable eigenline displacement the identical argument with backwards return gives (4) with the right side multiplied by |z|^-j; the exact backward holonomy tail and eigenline contraction are as in the same dual comparison. This uses true long return products, not long-time Egorov.

For l in Z² take the two real displacements b_s=P_s^B l and b_u=-P_u^B l. They have the same endpoint modulo Z² and norm bounded by C|l|, and their exact two holonomies are the S_l,U_l of the full dual holonomy proof. Subtract the two approximate transport identities and transport back by S_l^*. The actual homoclinic loop is W_l=S_l^*U_l, yielding (1). No scalar ambiguity survives the genuine tensor adjoint. Every estimate is uniform for the entire chosen winding range; no union bound and no pointwise comparison at a single special twist are used.

For the asymptotic assertion with delta>0, let j=ceil(C_1 log((2+R_N)/delta_N)) for sufficiently large fixed C_1. The second term in braces is O(delta_N) uniformly over |l|<=R_N. Since log(1+R_N)=o(delta_N^-1/2), j sqrt(delta_N) tends to zero, and |z|^-j=(1-delta_N)^(-j/2) tends to one. When delta=0, instead take j to infinity for each l; exact zero follows from (1). For example if 1-|z|²<=N^-c for fixed c>0 (positive delta), every library |l|<=exp(N^{c/2-epsilon}) for fixed 0<epsilon<c/2 has error tending to zero (choose j directly proportional to log(2+R_N)+log N if necessary, to make a uniform power upper bound). The expression in (1) also applies directly to polynomial libraries and gives error O(log N sqrt(delta)+N^-A) with j a sufficiently large fixed multiple of log N.

**Scope.** The actual holonomies in (1) have exact irreducibility and fixed-dimension SU(N) generation, and one-copy marked tight-frame laws were proved separately. No uniform coercive tensor commutant estimate follows from exact generation or a one-design Gram alone. The new condition shows precisely what simultaneous quantitative holonomy test suffices to exclude near-peripheral higher-tensor eigenvalues, and gives uniform access to winding scales beyond polynomial. It does not prove such exclusion, a full broad Green gap, or a distinguished single-twist Heisenberg BGS limit. No repo edits.


## 3. Uniform physical regularization and a pointwise almost-holonomy-commutant at the distinguished zero twist

In fact the averaged statement (1) implies a uniform **pointwise** version for a suitably regularized section. Put
\[
 L_\delta=1+\log(1/\delta), \quad \epsilon_\delta=\sqrt{\delta}\,L_\delta,
 \quad \eta_\delta=\delta^{1/4}L_\delta
\]
for sufficiently small positive \(\delta\), and give all these error quantities except \(L_\delta\) their value zero at \(\delta=0\). There is an actual continuous physical section \(F_*\) of the same tensor bundle with
\[
 \|F_*-F\|_2\le C\epsilon_\delta,\qquad
 \sup_\xi\big|\|F_*(\xi)\|-1\big|\le C\delta^{1/4}L_\delta^2.
 \tag{5}
\]
For all \(j\ge1\) and all \(l\in\mathbb Z^2\), it satisfies
\[
 \sup_\xi
 \|((\operatorname{Ad}W_l(\xi))^{\otimes k}-I)F_*(\xi)\|
 \le C |z|^{-j}\left[j\eta_\delta+
       \omega\big((1+|l|)\lambda^{-j}\big)\right],
 \quad \omega(t)=\min(1,t(1+\log_+(1/t))),\quad\omega(0)=0 .
 \tag{6}
\]
Constants remain dimension independent for fixed k. In particular a complementary eigenvalue with \(\delta_N\le N^{-c}\), \(c>0\), produces at the distinguished twist 0 a unit vector in the orthogonal complement of the permutation invariants which is almost fixed by every actual loop \(|l|\le \exp(N^{c/4-\varepsilon})\), \(0<\varepsilon<c/4\), with a uniformly vanishing error. This is a necessary condition in a **single physical fibre**, rather than only an averaged approximate invariance with changing base points. It still requires a quantitative incompatibility of these actual tensor loop matrices to prove a spectral gap.

**Uniform short holonomy regularity.** On the universal real lift of the dual torus use the actual fractional Weyl trivialization \(T_\xi:E_0\to E_\xi\). In tensor adjoint coordinates all scalar Weyl cocycles drop out. The unwrapped one-step unitary \(A_0(\xi)\) on the fixed tensor fibre is globally smooth with first and second derivative norms bounded independently of N and of the real lift: in the fundamental one-copy matrix before taking tensor adjoints the bare part is constant by exact metaplectic covariance, and the kick is obtained by multiplying the fixed finite Fourier Hamiltonian coefficients by the characters linear in \(B\xi/N\). The first derivatives of that Hamiltonian in the real lift are \(O(N^{-1})\), the second \(O(N^{-2})\). The exact first and iterated second derivative Duhamel formulas for its exponential \(e^{iN\tau H(\xi)}\), using only unitary factors at real \(\xi\), bound the derivatives respectively by \(C\tau\) and \(C(\tau/N+\tau^2)\). The finite adjoint tensoring keeps uniform bounds. Negative time uses \(A_0(B^{-1}\xi)^*\), also uniform. Write
\[
 A_{0,j}(\xi)=A_0(B^{j-1}\xi)\cdots A_0(\xi).
\]
The exact finite stable tensor holonomy in the fractional coordinates is \(H_j(\xi,b)=A_{0,j}(\xi+b)^*A_{0,j}(\xi)\), for stable \(b\). This follows from the exact middle fractional transport \(T_{B^j b}\); it identifies the two middle lifted charts up to a scalar which disappears in the tensor adjoint. Its increment is exactly
\[
 H_{j+1}-H_j=A_{0,j}(\xi+b)^* E(B^j\xi,B^j b) A_{0,j}(\xi),
 \qquad E(X,d)=A_0(X+d)^*A_0(X)-I .
\]
Uniform first and second derivative bounds show \(\|E(X,d)\|\le C|d|\), \(\|\partial_X E(X,d)\|\le C|d|\), and \(\|\partial_d E(X,d)\|\le C\). The middle estimate follows by differentiating \((A_0(X+d)^*-A_0(X)^*)A_0(X)\) and the mean value theorem. For stable b, \(|B^j b|\le C|b|\lambda^{-j}\). The outer product difference under \(\xi\to\xi+t\) is bounded by \(C\lambda^j|t|\) by exact unitary telescope and the base growth, with no long-time Egorov. Thus the difference of each increment under \(\xi\to\xi+t\) is at most \(C|b||t|\): use the middle derivative estimate times \(|B^j t|\), and the outer difference times the increment norm. The increment itself has norm at most \(C|b|\lambda^{-j}\). Summing the minimum of these bounds proves the uniform log-Lipschitz base modulus \(C_{b_0}\omega(|t|)\) for the limiting true short holonomy, for any fixed \(|b|\le b_0\). The dependence on the bounded stable displacement b is uniformly Lipschitz: comparing b,c on this eigenline, the middle d difference is \(O(\lambda^{-j}|b-c|)\), and the outer product difference \(O(|b-c|)\) because \(\sum_{t<j}|B^t(b-c)|\le C|b-c|\). Summing the resulting geometric increment differences proves the claim. Exactly the same proof with negative times gives the joint base log-Lipschitz/displacement Lipschitz modulus for true unstable short holonomies. These bounds are in the explicit fractional charts and hence respect the constant unitary transition conjugations of the tensor adjoint bundle; no globally periodic scalar gauge is assumed.

**Actual regularization.** Fix a small compactly supported smooth nonnegative probability density \(\rho(s,u)\) on two real parameters along the fixed stable and unstable eigenvectors \(e_s,e_u\) of B. For \(b=s e_s+u e_u\), let \(H_{\mathrm{path}}(\xi;s,u)\) denote the tensor adjoint of the actual parallel transport first along the true dual stable holonomy of displacement \(s e_s\) from \(\xi\), then the true unstable holonomy of displacement \(u e_u\) from \(\xi+s e_s\). Define intrinsically on the true fibre
\[
 F_*(\xi)=\int_{\mathbb R^2}\rho(s,u)
       H_{\mathrm{path}}(\xi;s,u)^*F(\xi+b)\,ds\,du .
 \tag{7}
\]
The adjoint returns the value to the departing physical fibre. This is a globally well-defined section, independent of lift; its essential sup norm is uniformly bounded. For bounded stable and unstable shifts, (4) and its backward version with \(j\) a sufficiently large constant multiple of \(L_\delta\) give a uniform \(L^2\) transport error \(C\epsilon_\delta\). Successive two-leg transport, exact unitary and Haar translation, then integration in (7) prove the first bound in (5). For \(\delta=0\) take \(j\to\infty\), with exact equality of sections in \(L^2\).

In the real-lift fractional trivialization (7) is an integral against a kernel indexed by the arriving real point \(y=\xi+s e_s+u e_u\), since the change of variables has fixed nonzero determinant. When \(\xi\) varies by t keep y fixed and vary the two displacement parameters accordingly. The compactly supported smooth density, extended by zero, and the just proved joint uniform holonomy moduli give an integrand kernel difference at most \(C\omega(|t|)\), with support in a common bounded area (for small t). Integrate against the uniformly bounded measurable F in the arriving fractional chart. This proves a uniform pointwise physical log-Lipschitz modulus for \(F_*\) in departing fractional charts, including across the coding boundaries; the global identification remains the actual one in (7). In particular it is continuous on the bundle. It also improves (2) for F itself to \(C(\epsilon_\delta+\omega(|t|))\) by two applications of the \(L^2\) approximation and the uniform pointwise modulus. No uncontrolled symbolic seam appears in this improved estimate.

**Pointwise covariance residual.** The physical residual
\[
 G_*(\xi)=A(\xi)F_*(\xi)-zF_*(B\xi)
\]
in the arriving fibre has \(L^2\) norm at most \(C\epsilon_\delta\) by (3),(5) and unitary covariance. Its physical log-Lipschitz constant is uniform by the preceding modulus and uniform one-step derivatives. A section with sup norm v and such a modulus has norm at least v/2 on a torus ball of radius \(c v/(1+\log_+(1/v))\) about a maximizing point (adjust constants using the uniform sup bound). Haar area of this ball is at least a fixed constant times its squared radius. Hence its \(L^2\) norm is at least \(c v^2/(1+\log_+(1/v))\). Inverting this elementary inequality for sufficiently small \(\epsilon_\delta\) gives
\[
                   \|G_*\|_\infty\le C\eta_\delta.
 \tag{8}
\]
For example \(v=C'\sqrt{\epsilon_\delta(1+\log(1/\epsilon_\delta))}\) with sufficiently large fixed \(C'\) makes the lower bound exceed the known \(L^2\) bound, and \(v\le C\delta^{1/4}L_\delta\). For \(\delta=0\) continuity and zero \(L^2\) norm give zero everywhere. The same computation can be made entirely in common local fractional charts, since norms themselves obey the same scalar modulus.

Apply the proof of (4) now pointwise to \(F_*\), using its uniform physical log-Lipschitz modulus and residual (8) in place of the averaged residual and (2). Forward telescoping gives \(j\eta_\delta\) and backward \(j|z|^{-j}\eta_\delta\); the endpoint small-translation error is \(C\omega(C|b|\lambda^{-j})\), and the true holonomy tail is absorbed in the same modulus. Compose the two comparisons for \(b_s=P_s^B l\), \(b_u=-P_u^B l\) to get (6), uniformly over the entire base. For bounded real eigenline displacements this gives pointwise transport error \(C\delta^{1/4}L_\delta^2\), by the same \(j\asymp L_\delta\) choice. Any two points on the base torus can be joined by a stable and unstable real displacement of a fixed bounded size: choose a shortest real lift of their difference and decompose it into the two transverse fixed eigenlines. Thus the **norm** of \(F_*\) varies by at most \(C\delta^{1/4}L_\delta^2\) globally. Its \(L^2\) norm is \(1+O(\epsilon_\delta)\), proving the second assertion of (5), including exact norm one at zero residual.

Finally the physical sections given by the place-permutation operators are invariant under every tensor adjoint of every fibre map. For a complementary future eigenvector its scalar projections on an orthonormal basis of this invariant subspace vanish. Indeed they satisfy the scalar normalized transfer eigen-equation with the same eigenvalue z. Increase the fixed \(r_0<1\), if necessary, to exceed the nontrivial scalar spectrum in our chosen Hölder space: the primitive finite-state Parry chain and Hölder cylinder approximation give the usual uniform exponential scalar mixing (approximate by a first-\(\lfloor j/2\rfloor\)-cylinder value, then use the fixed finite Markov transition gap for the remaining dates). If \(z\ne1\) these scalar components are identically zero; if \(z=1\) and the eigenvector is chosen \(L^2\)-orthogonal to the known invariant subspace, the constant scalar components are again zero. Undoing the future gauge and the average (7) both preserve this orthogonality exactly, because all transports fix the permutation subspace. In particular \(F_*(0)\) is truly in the invariant orthogonal complement and has norm tending to one by (5). Divide by its norm and use (6) with \(j\) a sufficiently large fixed multiple of \(\log(2+R_N)+\log N\). For \(\delta_N\le N^{-c}\) and \(R_N\le\exp(N^{c/4-\varepsilon})\), the right side tends uniformly to zero: \(\eta_\delta\le C N^{-c/4}\log N\), \(j\eta_\delta=o(1)\), \(|z|^{-j}\) stays near one and the modulus term tends to zero. The exact unit-modulus case is included by taking \(j\to\infty\). This proves the pointwise distinguished-fibre reduction.



## 4. Quantitative finite-matrix holonomy criterion would directly imply the actual Heisenberg all-Bloch tensor moment (no resolvent loss)

The preceding pointwise reduction also gives a precise sufficient quantitative **finite-dimensional** test for a dimension-uniform periodic moment, without requiring estimates on a nonnormal infinite-dimensional transfer resolvent. For fixed \(k\), let \(\mathcal P_N\) be the two-copy or higher-copy invariant permutation span in the actual tensor adjoint Hilbert space at twist zero (for large N, dimension \(k!\)). Define
\[
 g_{N,R}^{(k)}=\inf_{\substack{\|X\|=1\\ X\perp\mathcal P_N}}
          \ \max_{\substack{l\in\mathbb Z^2\\|l|\le R}}
          \|((\operatorname{Ad}W_l(0))^{\otimes k}-I)X\|.
 \tag{9}
\]
Suppose along the literal tower one could prove
\[
 g_{N,R_N}^{(k)}\ge c_0 N^{-\gamma},\qquad
 \log(2+R_N)=O(N^\eta),\qquad 4(\gamma+\eta)<1,
 \tag{10}
\]
with fixed \(\gamma,\eta\ge0,c_0>0\). For polynomial \(R_N\) replace the log condition by \(O(\log N)\) and take \(\eta=0\) in the strict inequality. Then for every fixed compact band \(0<c_- \le m/N\le c_+<\infty\) the genuine normalized all-periodic-twist tensor moment would satisfy
\[
  D_m^{-1}\sum_{\xi\in\operatorname{Fix} B^m}
           |\operatorname{Tr}U_{\xi,m}|^{2k}
                         =k!+o(1),
 \tag{11}
\]
uniformly in that band. Assertion (10) is **not proved here**. This criterion is for actual all-Bloch moments, not a distinguished fixed-twist moment or the canonical BGS limit.

Here are details addressing the finite approximation and nonnormality, to avoid inferring a useful rate merely from a true infinite-transfer spectral gap. Use the exact future unitary cocycle \(A^+\) and the finite approximant \(A_v^+\) taking its actual representative value on each length-v future cylinder, as in the audited pressure proof. By §1 the approximation is uniformly \(O(e^{-b v})\) in supremum norm for fixed \(b>0\), and both \(A_v^+\) and \(A^+\) have uniformly bounded Hölder seminorms in the fixed weaker exponent. All approximant matrices are exactly unitary and preserve the permutation subspace pointwise; no nonunitary approximate cocycle is used. The corresponding finite transfer preserves the space \(\mathcal E_v\) of functions constant on length-(v−1) cylinders, of dimension at most \(N^{2k}k_0^v\), with fixed alphabet size \(k_0\). It acts there as a direct sum of the true scalar finite-state predecessor transfer on the permutation directions and the remaining tensor block. The scalar transfer on these word functions has the sole peripheral eigenvalue 1, simple per direction, and all other eigenvalues lie in a fixed disk \(r_s<1\), uniformly v. For example the same scalar Hölder mixing argument at the end of §3 bounds all its nonconstant eigenvalues by one fixed rate (its Hölder power prefactor for any particular eigenvector need not be uniform); or observe its finite-memory form has no nonzero spectrum beyond the original fixed primitive transition matrix.

Take any eigenvector \(f_v\) of the complementary finite block with \(|z|\ge r_0\), normalized in scalar Parry \(L^2\). The uniform Lasota inequality applied to the full Hölder transfer with cocycle \(A_v^+\) gives the uniform sup and Hölder bounds of §1, exactly as before, since \(f_v\) is a Hölder function in the invariant word space. Jensen first gives the exact residual \(\sqrt{1-|z|^2}\) for \(A_v^+\); replacing it by \(A^+\) costs at most \(Ce^{-b v}\) in \(L^2\) because \(\|f_v\|_2=1\). Undo the **true** future gauge to obtain a true physical section satisfying (3) with residual upper bound
\[
                  \sqrt{\widetilde\delta}
                   =\sqrt{1-|z|^2}+Ce^{-b v}.
\]
For sufficiently near-unit eigenvalues and large v this is small. All arguments in §§1–3 work with this upper bound in place of \(\sqrt{\delta}\). Indeed they use the normalized Hölder bounds, true physical covariance residual, and \(|z|^{-j}\) factors from inversion, and the latter can harmlessly be bounded by \((1-\widetilde\delta)^{-j/2}\) when \(\widetilde\delta<1\). Orthogonality to the permutation span is preserved, since the vector lies in the complementary finite block and the true future gauge and all physical holonomies fix the permutation subspace. Therefore the resulting unit vector \(X\) at twist 0 obeys the same estimate (6) with \(\widetilde\delta\), up to the uniformly bounded normalization factor from (5).

Choose a fixed exponent \(c\) strictly between \(4(\gamma+\eta)\) and 1. Take \(v=\lceil C_1\log N\rceil\), with \(C_1\) sufficiently large (chosen below). If any complementary finite-block eigenvalue had \(1-|z|^2\le N^{-c}\), then \(\widetilde\delta=O(N^{-c})\). Choose \(j\) a sufficiently large constant multiple of \(\log(2+R_N)+\log N\), so the small translation term in (6) is \(O(N^{-A})\) for any prescribed fixed A. The first term is \(O((N^\eta+\log N)N^{-c/4}\log N)=o(N^{-\gamma})\), and the polynomial case has simply \(O(N^{-c/4}\log^2 N)\). Also \(|z|^{-j}\) is uniformly bounded, since \(c>\eta\) (in the polynomial case \(c>0\)). This contradicts (10) by the definition (9); all these chosen eigenvalues are therefore inside \(|z|^2<1-N^{-c}\) for sufficiently large N. Eigenvalues below \(r_0\) satisfy the same bound automatically after increasing N.

We now need only the finite trace, not norms of powers or Jordan block bounds. The trace of the mth power of a finite linear operator is the sum of the mth powers of its eigenvalues counted algebraically. The permutation scalar contribution is \(k!+O(N^{O(1)}r_s^m)\) by its fixed gap; the complementary block is at most
\[
           N^{2k} k_0^v\,(1-N^{-c})^{m/2}
\]
in absolute trace, tending to zero uniformly \(m\asymp N\). The dimension is polynomial because \(v=O(\log N)\); there is no multiplication by an uncontrolled resolvent prefactor. The finite word trace identity in the exact periodic-pressure proof identifies this trace with the normalized symbolic periodic tensor word sum. Replacing every approximant unitary word by the true \(A^+\) word costs at most \(Cm N^{2k}e^{-b v}\) in that normalized sum, by exact unitary telescope and the fixed scalar symbolic periodic count \(O(\lambda^m)\). Choose the constant \(C_1\) above so this tends to zero (and so the residual approximation is negligible compared to \(N^{-c/2}\)). The geometric periodic boundary correction is at most \(CN^{2k}e^{-b' m}\), by the fixed Markov coding's exponential avoidance estimate and the genuine unitary tensor trace cap. Finally \(D_m/\lambda^m=1+O(\lambda^{-m})\). This proves the conditional (11), with no supposition of normality of the transfer, and isolates exactly a dimension-uniform coercivity test on actual loop matrices as the remaining input.



## 5. Stronger conditional finite criterion restricted to actual approximate Floquet eigenvectors

The max-gap over **all** complementary vectors in (9) is unnecessarily strong. The pointwise reduction already yields an actual approximate Floquet eigenvector in the distinguished fibre, not merely a common almost-holonomy-invariant there. Write \(Q_{N,0}^{(k)}=(\operatorname{Ad}U_0)^{\otimes k}\) for the literal tensor adjoint at zero twist. Define the joint test
\[
 \widetilde g_{N,R}^{(k)}
   =\inf_{\substack{\|X\|=1,\ X\perp\mathcal P_N\\|\zeta|=1}}
   \left(\|(Q_{N,0}^{(k)}-\zeta)X\|
        +\max_{|l|\le R}\|((\operatorname{Ad}W_l(0))^{\otimes k}-I)X\|\right).
 \tag{12}
\]
Then the sufficient actual Heisenberg all-Bloch moment criterion of §4 remains true with \(g_{N,R}^{(k)}\) replaced by \(\widetilde g_{N,R}^{(k)}\) in (10), with exactly the same exponent threshold \(4(\gamma+\eta)<1\), or \(4\gamma<1\) for polynomial libraries.

Indeed (8) evaluated at the true fixed dual base \(\xi=0=B0\) gives
\[
 \|(Q_{N,0}^{(k)}-z)F_*(0)\|\le C\eta_\delta.
\]
Since \(\|F_*(0)\|=1+o(1)\), take the same normalized complementary vector X used in (6), and \(\zeta=z/|z|\) (always well defined in the tested near-peripheral range). Replacing z by \(\zeta\) costs \(1-|z|\le 1-|z|^2=\delta\), so the additional first term of (12) is at most \(C(\eta_\delta+\delta)\). The proof remains valid for the finite cylinder approximants in §4 using the true covariance residual upper bound \(\sqrt{\widetilde\delta}\) there; the same \(\zeta=z/|z|\) costs no more than \(\widetilde\delta\). For a hypothetical complementary finite eigenvalue of deficit \(\le N^{-c}\), \(4(\gamma+\eta)<c<1\), both terms in (12) on the constructed X are \(o(N^{-\gamma})\) by exactly the same j choice and \(\widetilde\delta=O(N^{-c})\). This contradicts the proposed joint lower bound. The rest of the genuine normalized periodic trace proof is identical, including polynomial approximant dimension and actual word/twist boundary errors. No additional normality or resolvent assumption is used.

This refinement matters because the new actual small-winding obstruction in native_smooth_weyl_holonomy_large_polynomial_gap_obstruction uses a fixed smooth Weyl tensor complementary vector for which every small-winding loop approximately fixes it; it does **not** place that vector near an eigenstate of the actual zero-twist Q. Thus that uniform max-gap upper bound is not an obstruction to proving the joint criterion using the additional dynamical constraint. Conversely neither the exact full microscopic total-band mixing nor the existing selected broad trapped quasimodes presently establish a quantitative lower or upper bound on (12) at the desired power. In particular no claimed joint coercivity or actual fixed-twist BGS conclusion follows from this conditional refinement alone.


## Actual coherent common almost-invariants for small polynomial winding holonomies

**Theorem.** In the literal native fixed-coupling dual Bloch problem, at the actual distinguished fibre 0, let W_l(0) be the exact unitary homoclinic loops, and define the k-copy holonomy coercivity gap g_{N,R}^{(k)} as in native_uniform_near_peripheral_transfer_polynomial_holonomy_constraints §4. For every fixed k≥1 there is C_k independent of all sufficiently large odd N such that
[
       g_{N,R}^{(k)}\le C_k(1+R)N^{-a_*},
       \qquad a_*={\log(3+2\sqrt2)\over 2\log7}>0.45.       \tag{1}
]
This is an **actual upper bound**, not a nonnative comparison. The same single rank-one coherent state yields the estimate simultaneously for all loops in the library. In particular for a polynomial radius R_N≤N^β with β<a_*−1/4, the lower bound g≥c N^-γ with γ<1/4 required by the current sufficient all-Bloch Heisenberg tensor-moment criterion is impossible, since a_*−β>1/4. This identifies a real scale obstruction to proving that criterion using only low-winding holonomies, even though the full set generates SU(N) at each fixed N. Larger libraries, especially around or above critical physical winding √N, are not excluded. It does not refute a tensor transfer gap or any actual BGS limit. No repo edits.

The mechanism is elementary exact finite Weyl localization propagated without long-time Egorov, and relative translated-kick Duhamel on that localized vector. The geometric shrinking along a dual stable leaf beats the growth of ordinary wavepacket localization up to a suitable logarithmic clock.

## 1. Exact finite packet localization under the literal unitary

Use the ordinary-half unwrapped Weyl family W_v=Op_N(e(v·z)), v∈Z², in the native torus convention. It has the exact Weyl product with phase e(±[v,w]/(2N)), W_v^*=W_{-v}, and the ordinary metaplectic covariance for the actual bare C≡I mod2 (equivalently physical L and its dual labels). A global orientation change of v and its physical coordinate does not affect the norm arguments. On the zero fibre define, for every unit vector ψ and physical point z∈T²,
[
 d_i(z,\psi)=\|(W_{e_i}-e(e_i\cdot z))\psi\|,\qquad
 D_z(\psi)=(d_1^2+d_2^2)^{1/2}.                             \tag{2}
]
For every integer v, use fixed powers of the two axes and the exact Weyl scalar:
[
 \|(W_v-e(v\cdot z))\psi\|
  \le |v_1|d_1+|v_2|d_2+C|v_1v_2|/N.                      \tag{3}
]
Indeed each positive or negative axis power differs from the corresponding scalar power on the original vector by at most its absolute exponent times the axis defect, by unitary telescoping. Joining the two axes costs the explicit Weyl phase distance ≤π|v_1v_2|/N. This remains valid for unwrapped indices even if a residue crosses a seam; we never discard an alias phase.

For the physical bare map L (or inverse), the exact ordinary covariance and (3) for its two fixed axis images give
[
             D_{Lz}(M_N\psi)\le\sqrt{38}\, D_z(\psi)+C/N. \tag{4}
]
In detail the component coefficient matrix consists of absolute entries of L or L^T, depending on the fixed Weyl covector convention; its Euclidean norm is at most its Frobenius norm sqrt(3²+4²+2²+3²)=sqrt38. L^-1 has exactly the same absolute entries. Fixed alias/Weyl phase errors are C/N. Equation (4) does not use a semiclassical derivative approximation.

Write G=Op_N(g), K_s=e^{iNsG}, 0≤s≤τ, corresponding physical classical kick Φ_s. For either sign of s, exact differentiation gives the operator identity in the vector ψ
[
 {d\over ds}\big(K_s^* W_e K_s-e(e\cdot\Phi_s z)I\big)\psi
 =K_s^*\big(iN[W_e,G]-{d\over ds}e(e\cdot\Phi_s z)I\big)K_s\psi.
]
For each of the two fixed axis indices e the commutator is a finite Fourier sum: its coefficients contain the exact sine multiplier 2N sin(π[e,v]/N) times a fixed sign, and the classical differentiated character has exactly the corresponding linear multiplier 2π[e,v]. This is the ordinary one-kick Weyl commutator identity (see native_all_fixed_powers_every_chord_regularity and physical_native_midpoint_holonomy_symbol J8, with whichever consistent pullback sign). The sine-linear coefficient error is O(N^-2) since the g support is fixed. All resulting indices e+v are fixed, so (3) applied to the unit vector K_s ψ at point Φ_s z bounds the right side by
[
                        C D_{\Phi_s z}(K_s\psi)+C/N.
]
Thus the integral inequality for the two defect components and Gronwall give
[
 D_{\Phi_s z}(K_s\psi)\le e^{C|s|}D_z(\psi)+C|s|e^{C|s|}/N.\tag{5}
]
The estimates are uniform in N,z,ψ. The constant in the linear term may be taken conservatively <10^6: sum of absolute g coefficients <2, |v|_1≤10, axis commutator magnitude ≤2π|v|, and (3) for resulting index ≤11 bounds each integrand in terms of D with at most 2π·10·11 times the coefficient sum plus the two-component norm factor. The tiny literal τ=10^-80 leaves ample margin.

Combining (4),(5), for the exact full U_0=K_τM_N and its inverse, each step of the true physical F=Φ_τ L (or inverse) obeys
[
 D_{F^{\pm1}z}(U_0^{\pm1}\psi)\le 7D_z(\psi)+C/N,            \tag{6}
]
because sqrt38 e^{10^6 τ}<7. Choose a single normalized coherent ψ_N centered at zero, for example the normalized periodized discrete Gaussian ψ(x)=c_N∑_{j∈Z} exp(-π(x+jN)^2/N) on Z/N. Then D_0(ψ_N)=O(N^-1/2): the position clock defect is bounded by C |x|/N in centered reps and the Gaussian's squared mean of |x| is O(N); the shift defect follows by integrating the squared derivative of the periodized smooth Gaussian over [0,N], using Cauchy on each unit interval, then dividing by its discrete squared norm comparable to sqrt N. More explicitly, the derivative L² integral is O(N^-1/2) by the Gaussian derivative scaling and exponentially small period overlaps. These bounds also follow from the standard native normalized coherent packet frame. No nontrivial temporal observation is needed initially. The finite geometric iteration of (6) gives, for every integer j (also when the right side trivially exceeds the diameter),
[
                    D_{F^j0}(U_0^j\psi_N)\le C 7^{|j|}/\sqrt N.\tag{7}
]
The proof is an exact operator norm on one wave packet, not a claim of whole-space Ehrenfest Egorov.

## 2. Relative translated kick acts as a scalar on any localized vector

A physical Weyl translation by d∈R² shifts the fixed Fourier generator coefficients by unit characters: G_d=Op_N(g(·+d)) up to the consistent sign. In this formula d denotes a physical displacement, so no factor of N is hidden. Every coefficient of G−G_d is bounded by C_v |d| using the exact character difference; finite support gives, by (3), for any unit vector η at physical center x,
[
 \|(G-G_d-(g-g(·+d))(x)I)\eta\|
                   \le C|d|(D_x(\eta)+N^{-1}).              \tag{8}
]
The scalar symbol here is real. It is immaterial if the translated symbol instead uses −d. Put K_{d,s}=exp(iNsG_d). The exact relative unitary Y_s=K_{d,s}^* K_s has derivative
[
 Y'_s=iN,Y_s K_s^*(G-G_d)K_s.
]
Choose real scalar b_s=N(g-g(·+d))(Φ_s z) with the same sign as (8). Then by differentiating Y_s times exp(-i∫_0^s b_t dt) on the original unit vector ψ, exact unitarity and (8),(5) give
[
 \|(K_{d,τ}^*K_τ-c(d,z))\psi\|
    \le Cτ N|d|(D_z(\psi)+N^{-1}),\qquad |c(d,z)|=1.       \tag{9}
]
This is valid even if the translated kick's operator distance from the original is not small; no truncated Taylor in Nτ was used. For the reversed relative product K_{d,τ}K_τ^*, write it as K_τ(K_τ^*K_{d,τ})K_τ^*, and apply (9) to K_τ^*ψ at Φ_τ^-1 z, using (5) and the adjoint of the relative operator. This gives the same bound with a possibly different scalar phase. The normalized physical inverse kick appears in exactly this latter order. Constants again independent of d,N; for large d the bound simply becomes weak.

## 3. Apply to the actual stable and unstable normalized holonomies

Use the exact fractional lift chart and scalar cancellation from native_uniform_dual_holonomy_wiener_marked_trace_control §§1–3. At base 0 its normalized local unitary is
[
 V_{\rm loc}(b)=T_{-Bb} V T_b=K_{d(b),τ}M_N,
 \quad |d(b)|\le C|b|/N,
]
where d(b) is the fixed symplectic quarter-turn of Bb/N dictated by fractional Weyl conjugation. There is no arbitrary interpolated basis. For stable b=P_s^B l, the normalized stable approximant is exactly P_J(b)^* U_0^J, P_J(b)=V_{loc}(B^{J-1}b)⋯V_{loc}(b). Write A_J^s=P_J(b)^*U_0^J and A_0^s=I. Then algebraically
[
 A_{j+1}^s=A_j^s E_j,\qquad
 E_j=U_0^{-j}(V_{loc}(B^j b)^* U_0)U_0^j.
]
The inner relative is M_N^* K_{d(B^j b),τ}^* K_τ M_N. Its displacement is ≤C |l| λ^-j/N. On U_0^j ψ_N apply M_N first (which costs at most a fixed factor by (4),(7)), and then (9). Unitary return gives a scalar c_j of modulus one for which
[
                       \|(E_j-c_j)\psi_N\|
      \le Cτ |l| \lambda^{-j} 7^j/\sqrt N.                 \tag{10}
]
In particular the bound is for the **original** ψ_N for each full conjugated relative factor.

For the unstable normalized backwards approximant, b=-P_u^B l, the inverse local factor at backward date j is V_{loc}(B^{-j-1}b)^*. Its comparison to U_0^-1 has relative order V_{loc}(B^{-j-1}b)U_0^-1=K_{d(B^{-j-1}b),τ}K_τ^*. Its displacement is again ≤C|l|λ^-j/N. Exact negative-time (7) and the reversed relative estimate from §2 give the same (10) for its conjugated factor with U_0^j and U_0^-j interchanged. Thus both directions are covered in the true dual lift, not only the expanding positive one.

For any ordered unitary factors E_j and scalars c_j of modulus one, replacing the factors by scalars one at a time gives
[
 \|(\prod_j E_j-\prod_j c_j)\psi_N\|
                    \le\sum_j\|(E_j-c_j)\psi_N\|.
]
This follows by telescoping with replaced scalar factors on the right; all remaining left factors are unitary. No error vector needs its own localization control. For the stable and unstable products up to J this bound is at most Cτ |l| N^-1/2 (7/λ)^J, by (10).

The true normalized holonomies A_s,A_u differ from their finite approximants at most Cτ |l|λ^-J in operator norm by the exact geometric tail of the already-audited dual holonomy definition. Choose J=floor(log N/(2log7)). Then both contributions are O(|l|N^-a_*), with a_* as in (1): indeed 7^J/√N≤1 and λ^-J≤λ N^-a_*; the sum bound is also bounded by that quantity because 7/λ>1. Both A_s and A_u thus act on ψ_N as scalar phases with error C|l|N^-a_* simultaneously for all l.

The exact loop relation is W_l=γ_l A_s^* V_l^0 A_u, with V_l^0 the physical finite Weyl of unwrapped index equal to l or its fixed signed quarter-turn according to the global convention, and γ_l a fixed scalar. By (3) and initial D, the Weyl itself acts as a scalar on ψ_N with error C|l|/√N+C|l|²/N. For |l|≤√N this is ≤C|l|N^-a_* (a_*<1/2). For |l|>√N the claimed loop estimate is automatically true by the unitary difference cap two, since |l|N^-a_*≥1. For the adjoint A_s^*, its defect on ψ_N from the inverse phase equals that of A_s by unitarity. The exact product telescope once more gives for all l a suitable phase ζ_l
[
             \|(W_l(0)-ζ_l I)\psi_N\|
                        \le C |l|N^{-a_*}.                  \tag{11}
]
The constants in (11) do not depend on l or N. In particular one and the same coherent packet is a simultaneous approximate eigenvector of every low-winding genuine loop, not merely a separate optimized vector per loop.

## 4. Complementary tensor almost-invariant and scale obstruction

Use unnormalized Hilbert–Schmidt for this argument, equivalent by one global constant normalization to the physical normalized tensor Hilbert space. Let P=|ψ_N><ψ_N| have norm one, and X=P^{⊗k} be its k-copy tensor operator also of norm one. Equation (11) and the rank-one operator triangle imply
[
 \|(\operatorname{Ad}W_l)^{\otimes k}X-X\|_{HS}
                       \le 2k C |l|N^{-a_*}.
]
Indeed the scalar phases drop out of the rank-one projector and its Hilbert-Schmidt difference is bounded by twice the vector difference; tensoring and telescoping costs k. For fixed k, the exact place-permutation subspace \mathcal P_N has projected norm of X equal to O_k(N^-k/2). Each permutation P_σ has normalized HS norm one after division by N^{k/2}; its inner product with X is exactly N^-k/2 because each P_σ fixes ψ_N^{⊗k}. Their finite Gram (k! fixed for N≥k) has diagonal 1 and off-diagonal entries N^{#cycles(σ^-1τ)-k}=O(1/N). Its inverse norm is uniformly bounded, proving the projection estimate. All holonomy tensor adjoints fix the permutation span pointwise. Thus X_perp=(I-P_{\mathcal P_N})X/\|(I-P_{\mathcal P_N})X\| has norm one and is complementary, with exactly the same defect bound up to a factor tending to one. Taking the maximum for |l|≤R proves (1).

The exponent a_*=log(3+2sqrt2)/(2log7)>0.45 (elementary fixed constants). For any R_N≤N^β with β<a_*−1/4, (1) gives g≤C N^{-(a_*−β)}, in conflict with any lower bound c N^-γ with γ<1/4. This rules out the previously stated sufficient criterion for such libraries, not the desired spectral moment itself. Its quantitative issue is an actual coherent localization effect of the physical finite dual loops; one must access a larger winding window or a transfer criterion that does not require a uniform pointwise max-gap on all tensor vectors. No claim that a large-window gap fails is made.



## 5. Adapted defect norm sharpens exponent to arbitrarily near the coherent scale

The coarse factor 7 was used only to avoid a coordinate-dependent constant. In the two component inequalities of (4), the positive coefficient matrix A is the entrywise absolute value of L, or its transpose according to the axis convention. This is **exactly the same matrix for L and L^-1**. It has Perron eigenvalue λ=3+2√2. Choose its fixed positive left eigenvector p, for example (1,√2) for A=[[3,4],[2,3]], or (1,1/√2) for the transpose. Use instead the scalar defect D^* = p_1 d_1 + p_2 d_2, uniformly equivalent to (2). Multiply the component inequalities by p_i. The bare bound is now precisely
[
                 D^*_{L^{\pm1}z}(M_N^{\pm1}\psi)
                              \le \lambda D^*_z(\psi)+C/N.
]
The same integral component commutator proof gives (5) with D^* and a fixed linear constant ≤10^6 (the axis weights are between 1/√2 and √2, so the earlier explicit crude bound still has room). Fix \Lambda=\lambda^{1+10^{-70}}; λ e^{10^6τ}<Λ at the literal τ=10^-80. Hence (6),(7) hold instead with Λ replacing 7 and D^* replacing D, and any constants from geometric summation depend only on the literal fixed Λ. The entire relative-kick argument uses equivalent D^*, so (10) has Λ^j in place of 7^j. Sum the geometric ratio Λ/λ>1 (its reciprocal margin is tiny but fixed). Choose J=floor(log N/(2logΛ)). The stable and unstable scalar defects are then O(|l|N^{-a_τ}), where
[
             a_\tau={\log\lambda\over2\log\Lambda}
                         ={1\over2(1+10^{-70})}.
]
All remaining steps are unchanged, since a_τ<1/2. We have the stronger asymptotic bound g_{N,R}^{(k)}≤C_k(1+R)N^{-a_τ}, with an enormous but N-independent permissible constant and no quantified practical onset. Thus the obstruction holds for all β<a_τ−1/4, almost the full quartic-root winding range. The weaker exponent a_* above has much simpler fixed constants and remains valid. This is still a small-library obstruction only, not a bound for critical √N or larger winding radii.



## 6. Stronger obstruction: smooth noninvariant Weyl operators survive all winding libraries below nearly N^{3/4} for the current criterion

The wavepacket argument can be strengthened substantially by using a *smooth operator* rather than a localized rank-one projector. In fact for every fixed tensor degree k≥1,
[
       \boxed{\quad g_{N,R}^{(k)}\le C_k(1+R)N^{-b_\tau},
             \qquad b_\tau={\log\lambda\over\log\Lambda}
                       ={1\over 1+10^{-70}}.\quad}           \tag{12}
]
Here Λ=λ^{1+10^-70} is the same literal constant of §5. Consequently no polynomial library R_N≤N^β with β<b_τ−1/4 (essentially β<3/4) can satisfy the lower bound with γ<1/4 in the current sufficient criterion. This excludes even the critical √N library for that particular max-gap criterion. The conclusion leaves higher winding and alternative transfer estimates fully open. This is an actual finite native estimate in operator norm, not a statement about abstract SU(N) density or a comparison spectrum.

### Exact propagation of an operator commutator seminorm

For any finite matrix A on the zero fibre, set
[
   d_i(A)=\|[W_{e_i},A]\|_{\rm op},\qquad
   \mathfrak d(A)=p_1 d_1(A)+p_2 d_2(A),
]
with p the positive left Perron weights of §5, including the same fixed convention-dependent transpose. For *any* unwrapped integer v the Weyl product and elementary product commutator telescope give the exact bound
[
          \|[W_v,A]\|_{\rm op}\le |v_1|d_1(A)+|v_2|d_2(A).  \tag{13}
]
The Weyl central scalar cancels in norm and introduces **no additive alias error**, even for negative or large v. Exact bare covariance hence implies
[
             \mathfrak d(M_N^{\pm1}A M_N^{\mp1})
                               \le \lambda\mathfrak d(A).   \tag{14}
]
The entrywise absolute matrices are the same in both clock orientations, as in §5.

For the literal kick K_s=e^{iNsG}, A_s=K_s A K_s^*, and C_e(s)=[W_e,A_s], differentiate by the Jacobi identity:
[
        C_e'=iN[G,C_e]+[iN[W_e,G],A_s].
]
Conjugating by K_s^*, K_s removes the homogeneous term exactly. The finite Fourier expression iN[W_e,G] has fixed index support e+supp(g) and coefficient moduli ≤2π |[e,v]| |g_v|, by the exact sine. Equation (13) bounds the commutator of each such term with A_s by its fixed index norm times the defect components of A_s. Thus in the adapted weighted norm the integral inequality and Gronwall give, for all matrices A and both time signs,
[
         \mathfrak d(K_s A K_s^*)\le e^{C|s|}\mathfrak d(A).\tag{15}
]
The finite Fourier and weight constants allow C≤10^6 exactly as before (axis weights comparable within factor 2). Crucially (15) is homogeneous in the seminorm, with no O(1/N) remainder and no smoothness requirement on the intermediate matrix. The commutator evolution is exact, rather than Egorov with growing symbols.

Combining (14),(15) at the literal τ gives
[
            \mathfrak d(U_0^j A U_0^{-j})
                         \le \Lambda^{|j|}\mathfrak d(A)    \tag{16}
]
for every integer j, where λ e^{10^6τ}<Λ. Choose A=W_b with a fixed nonzero primitive axis index b, e.g. e_1. By exact Weyl law,
[
                 \|A\|_{\rm op}=1,\qquad
                 \mathfrak d(A)\le C/N.                    \tag{17}
]
This fixed smooth operator supplies the full extra half power compared with the coherent packet.

### Relative translated kick commutator: exact inhomogeneous equation

For the physical displacement d and translated generators of §2, the fixed Fourier coefficient differences of G−G_d are O_v(|d|). By (13), for every matrix B,
[
                 \|[G-G_d,B]\|\le C |d|\mathfrak d(B).     \tag{18}
]
No approximation to the generator exponential is used. Put Y_s=K_{d,s}^*K_s, B_s=K_s^*(G-G_d)K_s, so Y_s'=iN Y_s B_s. For a fixed matrix A write D_s=[Y_s,A]. Then exactly
[
                D_s'=iN D_s B_s+iN Y_s[B_s,A],\qquad D_0=0.
]
The homogeneous right-ordered propagator is unitary because B_s is Hermitian, and Y_s is itself unitary. Thus variation of constants in operator norm, followed by (18),(15), gives
[
        \|[K_{d,τ}^* K_τ,A]\|
            \le N\int_0^τ\|[B_s,A]\|ds
            \le Cτ N|d|\mathfrak d(A).                     \tag{19}
]
Indeed [B_s,A] has the same norm as [G−G_d,K_s A K_s^*]. The reversed relative order K_{d,τ} K_τ^* is K_τ(K_{d,τ}^*K_τ)^*K_τ^*. For the commutator with A, conjugate A by K_τ^* and use (19),(15) and \|[Y^*,B]\|=\|[Y,B]\| for unitary Y. This proves (19) in that order as well, with uniform constant. This argument is stronger than control only on a chosen localized state.

### Exact normalized loop factors and large truncation

Take the same genuine stable and unstable factor recursions of §3. At positive date j, the relative inside E_j is M_N^* K_{d_j,τ}^*K_τ M_N with |d_j|≤C |l|λ^-j/N. Commutation with A from (17) reduces by unitary conjugation first to commutation of the relative kick with M_N U_0^j A U_0^{-j}M_N^*. By (14),(16),(17),(19),
[
                  \|[E_j,A]\|\le Cτ |l|\lambda^{-j}
                                               \Lambda^j/N.\tag{20}
]
At negative date the relative is K_{d_j,τ}K_τ^*, and the exact negative-time (16) and reversed (19) give the identical bound. For any ordered unitary product, its commutator is the sum of individual commutators with unitary factors on the left and right. Hence the finite normalized stable and unstable product commutator costs at most Cτ |l| Λ^J λ^-J/N up to a fixed geometric factor, since Λ/λ>1. The true normalized holonomy tails are O(τ|l|λ^-J) in operator norm; because A is unitary their commutator cost is at most twice those tails. Choose now the *larger* J=floor(log N/logΛ), so Λ^J/N≤1 and λ^-J≤λ N^-bτ. Both normalized exact infinite holonomies therefore have commutator norm with A at most C|l|N^-bτ for all l. This uses true exact product algebra even at J≈log N/logλ; there is no erroneous beyond-Ehrenfest smooth-symbol norm estimate.

In the exact loop W_l=γ_l A_s^* V_l^0 A_u, the finite physical Weyl V_l^0 satisfies \|[V_l^0,W_b]\|≤C |l|/N directly by the exact Weyl scalar (the fixed signed rotation of the index has bounded norm). Also \|[A_s^*,A]\|=\|[A_s,A]\| by unitarity. The exact product commutator telescope yields
[
                   \|[W_l(0),W_b]\|_{\rm op}
                                     \le C |l| N^{-b_\tau}. \tag{21}
]
The estimates remain valid if |l| exceeds the power scale, in which case the right side may simply be large; no restriction to centered labels or alias-free l was made. Constants are fixed independently of l,N and an explicit asymptotic onset is not claimed.

### Exact orthogonality to permutation invariants

Use normalized Hilbert–Schmidt on End((C^N)^{⊗k}), and let X=W_b^{⊗k}; its norm is one. For every permutation operator P_σ of the k factors, the standard exact tensor trace identity gives
[
 \operatorname{Tr}(P_σ^* W_b^{\otimes k})
       =\prod_{c\in\mathrm{cycles}(σ)}\operatorname{Tr}W_b^{|c|}=0
]
for all N>k, because b is an axis and each integer 1≤|c|≤k<N is a nonzero Weyl label. Thus X is **exactly** in the orthogonal complement of the entire permutation subspace; no approximation or projection loss occurs. Conjugation by W_l then differs on one factor by a normalized HS norm at most (21). Tensor telescoping (all individual factors have normalized HS norm one) proves
[
 \|((\operatorname{Ad}W_l)^{\otimes k}-I)X\|_{HS,norm}
                                     \le C k |l| N^{-b_\tau}.
]
Taking the maximum over the actual winding library proves (12). For β<b_τ−1/4 the exponent b_τ−β is >1/4 and contradicts any positive lower bound c N^-γ with γ<1/4 in the current sufficient all-Bloch criterion. In particular a winding radius of order √N, or any fixed polylogarithmic enlargement thereof, still fails that lower-bound requirement. This establishes a genuine scale limitation of that *uniform max-gap criterion*, not a claim of failure of actual tensor Haar at Heisenberg time. A new argument has to use larger winding matrices or exploit the additional transfer-eigenvector constraints so this smooth operator test vector is excluded.


## Averaged holonomy coercivity on a positive measure twist set suffices for Heisenberg moments; actual square-root winding obstruction

**Conditional theorem.** Fix tensor degree k. Let \rho_N(W)=(Ad W)^{⊗k} on the actual tensor fibre, and \mathcal P_{N,\xi} the invariant permutation space. Suppose there exist deterministic probability weights p_{N,l} supported on actual homoclinic windings |l|≤R_N, a measurable twist set G_N⊂T² with Haar measure ≥c_0>0, and fixed γ,η≥0 such that
[
 \sum_l p_{N,l}\|[\rho_N(W_l(\xi))-I]X\|^2
    \ge c_1 N^{-2\gamma}\|X\|^2
 \quad(\xi\in G_N,\ X\perp\mathcal P_{N,\xi}),            \tag{1}
]
where log(2+R_N)=O(N^η) and
[
                           2(\gamma+\eta)<1.               \tag{2}
]
For polynomial R_N one may take η=0 and log R_N=O(log N). Then the genuine normalized periodic all-Bloch moment obeys D_m^-1∑_{B^mξ=ξ}|Tr U_{ξ,m}|^{2k}=k!+o(1) uniformly on every fixed band m~N. No claim of the actual lower bound (1) is made. This improves the exponent threshold 4(γ+η)<1 of the distinguished-fibre uniform max-gap criterion of native_uniform_near_peripheral_transfer_polynomial_holonomy_constraints §4; it requires only quantitative averaged coercivity on a positive-measure set of twists, not at the distinguished zero fibre. The weight p_{N,l} is common across twists, so the stated inequalities may genuinely be averaged.

**Actual upper bound/obstruction.** For the literal map and every fixed k, at **every** twist ξ there exists a normalized complementary vector X_{N,ξ} (a fixed physical smooth Weyl tensor) satisfying
[
 \sup_{|l|\le R}\|[\rho_N(W_l(\xi))-I]X_{N,\xi}\|
                   \le C_k(1+R)N^{-b_\tau},\quad
                b_\tau=1/(1+10^{-70}).                      \tag{3}
]
Consequently for any polynomial R_N≤N^β with β<b_τ−1/2, even the improved conditional averaged criterion (1)–(2) cannot hold, for any p or G as stated. The actual obstruction is essentially the square-root winding scale; larger libraries remain available to this criterion. The earlier zero-fibre max-gap criterion is obstructed up to almost N^{3/4} by its stricter exponent requirement. Neither obstruction is a counterexample to the desired Heisenberg moment itself, nor to pinned BGS. No repo edits.

## 1. Averaged finite-cylinder argument and improved threshold

Use the exact future unitary cocycle A^+, uniform Hölder constants, and genuine finite cylinder unitary representative approximation A_v^+ from the independently audited §§1–4 of native_uniform_near_peripheral_transfer_polynomial_holonomy_constraints. In particular choose v=ceil(C log N) with C large fixed, so its finite word space has dimension ≤N^{2k} k_0^v polynomial, the sup approximation error e^-bv is an arbitrarily high inverse power of N, each approximant fixes the invariant permutation subspace, and exact scalar Parry predecessor masses give normalized finite trace identity.

Let f_v be an eigenvector of the complementary finite block with eigenvalue z, |z|≥r_0, normalized L²=1. Uniform Lasota inequality and the fixed-cylinder lower mass give uniform sup and Hölder norms of f_v as in that source. Jensen gives residual sqrt(1−|z|²) for A_v^+; replacing by A^+ and undoing the true future gauge yields a genuine physical section F(ξ) of norm one in L² Haar, complementary pointwise, with covariance residual ≤sqrt(1−|z|²)+Ce^-bv, denoted eps. All the exact L² holonomy estimates of §§1–2 of that source apply with eps in place of sqrtδ (the proof uses only this residual, uniform normalized section amplitude and Hölder constants, and true geometric holonomy tails).

We need positive L² mass of F on the possibly N-dependent G_N. Here this follows even without the pointwise regularization of that source. Write h=||f_v|| on the scalar future coding. It is nonnegative, L² norm one and uniformly Hölder/sup bounded (norm is 1-Lipschitz in fibre). Unitarity and the covariance residual for the approximant imply ||h−|z|h∘σ||_2≤sqrt(1−|z|²)≤eps. Therefore ||h−h∘σ||_2≤eps+(1−|z|)≤2eps, and integer telescoping on the invariant scalar Parry measure gives ||h−h∘σ^j||_2≤2j eps. The primitive finite Markov chain and Hölder cylinder approximation give uniform exponential scalar correlation decay for such uniformly Hölder/sup functions: approximate h by its first floor(j/2) cylinder value and mix the remaining Markov chain dates (exact argument of §3 in the source). Thus |∫ h(h∘σ^j)−(∫h)^2|≤C θ^j for fixed θ<1. It follows that
[
  1-(\int h)^2\le C\theta^j+2j\,\mathrm{eps},
]
by Cauchy-Schwarz and ||h||_2=1. Choose j~1+log(1/eps), or send j→∞ if eps=0. Since h≥0, this proves ||h−1||_2→0 uniformly as eps→0. The two-sided coding projects to Haar and the true gauge is unitary, so h is exactly the physical norm ||F(ξ)|| almost everywhere through the coding. Hence \int_{G_N}||F||²≥c_0/2 for sufficiently small eps, uniformly over all G_N with that measure (use ||h−1||_2→0 and triangle on its restriction). No exceptional coding boundary matters because it is Haar-null.

Now assume a complementary eigenvalue with 1−|z|²≤N^-c for some fixed c satisfying 2(γ+η)<c<1. With v=C log N as above eps=O(N^-c/2). The exact true L² holonomy estimate is
[
   \|(\rho_N(W_l(\cdot))-I)F\|_{L²}
       \le C |z|^{-j}\{j\mathrm{eps}
                          +\min(1,[(1+|l|)\lambda^{-j}]^a)\}.
]
Choose j a sufficiently large constant multiple of log(2+R_N)+log N. Uniformly over |l|≤R_N the right side is
O((N^η+log N)N^-c/2+N^{-A})=o(N^-γ) for any needed fixed A, and |z|^-j is bounded since c>η. Averaging its square with the common probability p_{N,l} still gives o(N^-2γ), because the bound is uniform and weights sum to one. But applying (1) pointwise to F and integrating over G_N gives at least c_1 N^-2γ·c_0/2. This is a contradiction.

All complementary finite eigenvalues therefore have |z|²<1−N^-c, including those below r_0 for large N. Use exactly the finite-dimensional algebraic trace argument of the audited §4: invariant scalar block contributes k!+O(N^{O(1)}r_s^m) for fixed r_s<1, complementary trace ≤N^{2k} k_0^v(1−N^-c)^{m/2}=o(1) for m~N because c<1. The dimension is polynomial, so no nonnormal resolvent bound is needed. Exact unitary telescope replacing finite cylinder words by true words costs ≤CmN^{2k}e^-bv in the normalized periodic sum, vanishing by the chosen C. The fixed geometric Markov coding boundary correction is ≤CN^{2k}e^-b'm as in that same audited proof; D_m/λ^m=1+O(λ^-m). This closes the conditional averaged moment assertion with the strictly weaker threshold (2).

## 2. Uniform actual smooth-Weyl upper bound at every twist

Use the exact homogeneous commutator seminorm proof of native_small_winding_holonomy_coherent_gap_obstruction §6. We spell out why its stronger exponent extends from 0 to arbitrary actual twist. In the fractional chart T_ξ:E_0→E_ξ, a fixed global physical axis Weyl W_b^ξ corresponds to the ordinary fixed W_b on E_0 times a harmless scalar character of ξ. Thus one may use its fixed representative W_b in every unwrapped chart. Its ordinary Weyl commutator seminorm mathfrak d is O(1/N) uniformly, and all scalar chart transitions cancel in adjoint actions.

At positive dates the actual unwrapped product is P_j(ξ)=V_loc(B^{j−1}ξ)⋯V_loc(ξ), with every V_loc(y) a translated finite kick K_{d(y),τ} times the same bare M. All homogeneous seminorm propagation bounds (14)–(16) of §6 are uniform in the translated kick's physical center, since translation merely changes phases of the fixed Fourier coefficients. Thus for any base real lift ξ,
[
 \mathfrak d(P_j(\xi) W_b P_j(\xi)^*)\le C \Lambda^j/N
]
with the same Λ=λ^{1+10^-70}. This also holds for the inverse product through true negative dates; bare inverse and translated reverse-kick order have the same estimates.

For stable b_s=P_s^B l, the normalized stable product is exactly P_j(ξ+b_s)^*P_j(ξ). Its factor recursion uses the original P_j(ξ)^* conjugation of the one relative factor V_loc(B^j(ξ+b_s))^*V_loc(B^jξ). The latter is M^* K_{d_1,τ}^*K_{d_0,τ}M with displacement difference ≤C|l|λ^-j/N. The relative right-ordered commutator Duhamel equation (19) of §6 applies equally to any translated reference generator g(·+d_0), by the same Fourier coefficient labels/moduli and differences. Combining it with the translated product seminorm gives individual commutator ≤Cτ |l|λ^-j Λ^j/N. Negative-time unstable comparison has the reversed relative kick and identical proof. These are exact lift computations, not a smoothness assumption on an arbitrary global fibre gauge.

Sum the finite products by the unitary commutator telescope and the already-uniform geometric holonomy tail through J=floor(log N/logΛ). This is exactly the argument for (21) in §6 and proves the same bound uniformly in ξ for each normalized stable/unstable holonomy. The loop factor contains only those two normalized holonomies and an actual physical finite Weyl V_l^ξ with unwrapped label l up to fixed signed rotation; its chart scalar and the fixed Weyl central phase disappear from the commutator norm. The ordinary Weyl product bound ||[V_l^ξ,W_b^ξ]||≤C|l|/N remains exact. Therefore
[
                 \|[W_l(\xi),W_b^\xi]\|_{op}
                                     \le C |l| N^{-b_\tau}
]
uniformly in the entire true twist torus and every l, with b_τ=logλ/logΛ. No constant depending on ξ or the size of a chosen real lift is introduced.

Set X_{N,ξ}=(W_b^ξ)^{⊗k} normalized HS. As in §6 the exact trace pairing with every permutation factors into nonzero axis Weyl traces Tr((W_b^ξ)^j)=0 for 1≤j≤k<N (the global chart only adds scalar phases). Thus X is exactly complementary and unit norm in every fibre. Tensor telescoping of the one-factor commutator proves (3). For any weights, the mean-square left side of (1) evaluated on this vector is ≤C_k² (1+R)² N^-2bτ at **every** ξ. If β<bτ−1/2 this contradicts a lower bound c N^-2γ with γ<1/2, as required by (2). This is a true high-rank smooth-test limitation of the uniform weighted gap method, though the test vector itself need not be a near-eigenvector of the actual transfer. A criterion restricted further to those actual near-eigenvectors may evade the obstruction.


### Charge coercivity from the actual tight frame

The full polynomial tight holonomy library constructed above does give a strong uniform gap on certain physically determined subspaces. Fix a unitary eigenbasis $e_i$ of $U_0$, with eigenvalues $\nu_i$. The exact projective phase-independence theorem implies that a matrix unit $|e_I\rangle\langle e_J|$ in degree $k$ has eigenvalue of $Q_{N,0}^{(k)}$ precisely determined by its integral charge $$q_i=\#\{a:I_a=i\}-\#\{b:J_b=i\},\qquad \sum_iq_i=0 .$$ Distinct charges have distinct eigenvalues $\prod_i\nu_i^{q_i}$; the zero-charge space nevertheless has many nonpermutation elements. Denote the exact charge space by $E_q$.

::: theorem
[]{#thm:native-charge-coercivity label="thm:native-charge-coercivity"} Use the actual polynomial tight library with error $\epsilon_N=O_D(N^{-D})$ for arbitrary prescribed fixed $D>0$ and weights $p_l$. Set $d(X)^2=\sum_l p_l\|\rho(W_l(0))X-X\|^2$. For each nonzero $q$ and every $X\in E_q$, $$d(X)^2\ge \left(2-2\sqrt{k(1+\epsilon_N)/N}\right)\|X\|^2 .
                                                                    \tag{10}$$ More generally, let $\mathcal C$ be a set of nonzero charges, and $H\subset\{1,\ldots,N\}$ meet the support of each $q\in\mathcal C$. On the sum of these charge spaces the same assertion holds with $k$ replaced by $2k|H|$ (or $k|H|$ if each charge is hit with the same sign). For arbitrary unit $X$ one has $$\|P_{E_\mathcal C}X\|
   \le \sqrt{2k(1+\epsilon_N)|H|/N}+d(X),                        \tag{11}$$ with the same one-sign refinement. For any one nonzero exact charge the bound in (11) holds with $2k|H|$ replaced by $k$. These are actual uniform inequalities, rather than bounds conditional on the relative eigenphase spacing.
:::

::: proof
*Proof.* The complete unnormalized Weyl trace coordinates $w_l$ of the actual loop matrices satisfy $\|\sum_l p_l w_lw_l^*-I\|_{\rm op}\le\epsilon_N$. In ordinary Hilbert--Schmidt orthonormal matrix-unit coordinates these vectors equal $\sqrt N$ times a fixed unitary change of the standard $\operatorname{vec}(W_l)$, since the Weyl basis itself has Hilbert--Schmidt norms $\sqrt N$. Thus the actual Choi matrix of the averaged conjugation channel $\Phi(T)=\sum_l p_l W_l(0)T W_l(0)^*$ satisfies $$(1-\epsilon_N)I/N\ \le\
 J_N=\sum_l p_l\operatorname{vec}(W_l(0))\operatorname{vec}(W_l(0))^*
 \ \le (1+\epsilon_N)I/N.                                     \tag{12}$$ The depolarizing channel $T\mapsto \operatorname{Tr}(T)I/N$ has Choi matrix $I/N$. With row as outgoing and column as incoming coordinates, for a positive trace-one matrix $T$ and a rank-$r$ projection $P$, $$\operatorname{Tr}(P\Phi(T))
   =\operatorname{Tr}((P\otimes T^{\mathsf T})J_N)
   \le (1+\epsilon_N)r/N .$$ The conjugate channel obeys the same inequality. In fact (12) gives the corresponding completely positive order inequalities.

Vectorize the degree-$k$ tensor operator as $k$ outgoing and $k$ incoming conjugate factors. Use ordinary normalized vector norm after this identification (any prior HS norm convention is related by one constant rescaling). Its reduced density on each factor is positive trace one for unit $X$. Partial trace is natural under the action $W_l^{\otimes k}\otimes\overline W_l^{\otimes k}$, so extending a rank-$r$ one-factor projection $P$ by identity gives $$\sum_l p_l\|P^{(j)}\rho(W_l(0))X\|^2\le(1+\epsilon_N)r/N .
                                                                    \tag{13}$$ No independence or product-state assumption is needed.

If $q_i>0$, every basis matrix unit in $E_q$ has $e_i$ on at least one outgoing factor; negative charge similarly requires $\overline e_i$ on an incoming factor. For one nonzero charge choose such an index and its sign, and take the union projection $P_{\rm hit}$ of the corresponding $k$ one-factor tests. They commute, so their union is $I-\prod_j(I-P_j)$ and is bounded by $\sum_jP_j$. Then $P_{\rm hit}X=X$ on the indicated charge space and (13) bounds averaged squared hit mass after transport by $a_N=k(1+\epsilon_N)/N$. For a family with transversal $H$ the same argument uses all $2k$ tests of the rank-$|H|$ projection, or just $k$ for a common sign. For unit $X$ in the hit space, $$\sum_l p_l\Re\langle X,\rho(W_l(0))X\rangle
   \le \sum_l p_l\|P_{\rm hit}\rho(W_l(0))X\|\le\sqrt{a_N}.$$ The unitary difference identity gives (10). For general $X$, the triangle inequality in the weighted Hilbert sum over $l$ gives $\|P_{\rm hit}X\|\le\sqrt{a_N}+d(X)$, since the second summand is bounded by the full weighted difference norm. This proves (11). ◻
:::

A consequence for approximate Floquet eigenvectors is immediate. For $|\zeta|=1$, chord width $h_N>0$, and $|1-\zeta|>h_N$, let $\mathcal C_N$ contain all charges whose eigenvalue lies within chord distance $h_N$ of $\zeta$. The exact spectral theorem gives $$\|P_{E_{\mathcal C_N}}X\|^2
      \ge1-\|(Q_{N,0}^{(k)}-\zeta)X\|^2/h_N^2.$$ If this family admits a transversal of sublinear size, (11) excludes $d(X)=o(1)$ simultaneously with $\|(Q_{N,0}^{(k)}-\zeta)X\|=o(h_N)$. In particular this holds if the cluster has $o(N)$ distinct nonzero charges. No such general transversal bound for the actual near-spectrum is established here. Exact phase independence does not give arbitrary quantitative separation of products. The zero-charge component also remains to be treated separately.

An exact ordinary Weyl one-design in an abstract position basis illustrates why (12) alone is insufficient at zero charge: the equal-index projector on the span of $e_i\otimes e_i$ is fixed by all doubled monomial Weyls and the doubled adjoint of any diagonal Floquet unitary. It does not lie in the span of identity and swap for $N>1$. This comparison is not an assertion about the true loops. The next theorem uses the literal dynamics to exclude precisely this obstruction, including coherent near-resonant variants.

### Actual exclusion of repeated-index resonances

::: theorem
[]{#thm:native-holonomy-repeat label="thm:native-holonomy-repeat"} Let $W=W_{e_1}(0)$ be the fixed primitive actual holonomy. In the literal Floquet eigenbasis, $$\frac1N\sum_{a,i}|W_{ai}|^4\le1-\frac1{16}.                    \tag{14}$$ For $k=2$ the whole exact stationary repeated-index block $$\mathcal D_N=\operatorname{span}
       \{|e_i\otimes e_i\rangle\langle e_i\otimes e_i|\}$$ has a uniform order-one squared-defect lower bound for the actual polynomial library enlarged by this single fixed loop, with half of the weights on the original library and half on this loop.

More strongly, for any fixed $k\ge2$, choose any two outgoing factors (or any two incoming factors) in the vectorized tensor space. Let $P_D=\sum_i|ii\rangle\langle ii|$ project onto equal labels there and act by identity elsewhere. For any unit $X$, any $|\zeta|=1$, write $$s=\|(I-P_D)X\|^2,\quad r=\|(Q_{N,0}^{(k)}-\zeta)X\|,\quad
 e=\|\rho(W)X-X\| .$$ Then $$\label{eq:native-repeat-near-resonance}
 e+2\sqrt{s}\ \ge\
 \sqrt{\left(\frac3{64}-s-2d(X)-\epsilon_N-15r\right)_+}.$$ Consequently any sequence of actual approximate joint resonances with $r,d(X),e\to0$ has $\liminf s\ge3/320$ for every selected same-sign pair. No hypothesis on exact charge or phase separation is required for this last assertion. Mixed-sign pairings are not excluded, because the genuine permutation invariants may be supported there.
:::

::: proof
*Proof.*

#### Physical nonmonomiality.

At a fixed winding $l$ the true stable and unstable holonomies differ from the corresponding fractional Weyls by $O(\tau |l|)$ in operator norm: sum the exact translated-kick norm comparisons over the contracting real stable or unstable displacements. The fractional Weyl product gives $$W_l(0)=c_l T_{-l}+O_{\rm op}(\tau |l|),\qquad |c_l|=1,        \tag{15}$$ with $T_{-l}$ the actual ordinary finite Weyl at integer twist displacement. The fixed constants are small enough at the literal coupling: $\sum|g_v|<2$, $|v|_1\le10$, the relative one-kick norm bound for a dual displacement is at most $40\pi\tau|b|$ in a fixed norm (enlarged by a fixed $\|B\|$ factor when shifting dates). The stable and unstable projectors are bounded by 3 and their geometric sums by 3. All labels used below, $l=e_1$, $Bl$, $B^2l$, and the ensuing fixed Weyl labels, have bounded sizes, with $\|B\|<7$. Even the generous constant $10^{12}$ in the resulting comparisons suffices at $\tau=10^{-80}$. No growing winding estimate follows from (15).

Exact covariance at zero gives $V=U_0 W U_0^*W^*=W_{Bl}(0)W_l(0)^*$, so by (15) and the Weyl product $V=cT_v+O_{\rm op}(\tau)$ with $v=-(B-I)l$. Bare covariance and the exact finite Fourier sine commutator give $U_0 T_vU_0^*=T_{Bv}+O_{\rm op}(\tau)$: the $N$ times elementary fixed-index kick commutator has bounded norm by the stated Fourier support and Duhamel gives this estimate. Since $Bv\ne v$ and both are fixed integer labels, their finite Weyls are orthogonal for sufficiently large odd $N$. In normalized one-copy HS norm this gives $$\|U_0 V U_0^*-V\|_{2,n}>\!1 .$$ Writing $p_{ai}=|W_{ai}|^2$, the diagonal of $V$ is $V_{aa}=\nu_a\sum_i p_{ai}\overline{\nu_i}$. Set $s_a=\max_i p_{ai}$. The length of the row-weighted phase mean is at least $2s_a-1$ when this is positive, hence $1-|V_{aa}|^2\le4(1-s_a)\le4(1-\sum_i p_{ai}^2)$. Unitarity of $V$ gives $$\|V-\operatorname{diag}V\|_{2,n}^2
       \le4\left(1-\frac1N\sum_{a,i}|W_{ai}|^4\right).$$ The diagonal commutes with $U_0$, so the left side is strictly larger than $1/4$ by the commutator bound and unitary triangle. This proves (14).

#### Marginal uniformization and the exact stationary block.

For a unit $X$ let $M_X$ be any one-factor marginal of its vector density. The trace norm of the difference of two unit-vector rank-one densities is at most twice the norm of their vector difference (expand into two rank-one terms). Partial trace contracts trace norm on Hermitian matrices by the dual operator-norm variational formula. Thus (12) and weighted Cauchy--Schwarz give $$\label{eq:native-one-factor-uniformization}
 \|M_X-I/N\|_1\le 2d(X)+\epsilon_N .$$ Indeed $\|M_X-\Phi(M_X)\|_1\le2d(X)$ and Choi order bounds $\Phi(M_X)$ between $(1\pm\epsilon_N)I/N$; the incoming conjugate channel has the same property.

For unit $X\in\mathcal D_N$ write $X=\sum_i f_i|ii\rangle\langle ii|$, $\sum_i|f_i|^2=1$. The outgoing pair marginal is diagonal with weights $t_i=|f_i|^2$ on $|ii\rangle$, since the repeated incoming vectors are orthogonal. Its first marginal has $\sum_i|t_i-1/N|\le2d(X)+\epsilon_N$ by [\[eq:native-one-factor-uniformization\]](#eq:native-one-factor-uniformization){reference-type="eqref" reference="eq:native-one-factor-uniformization"}. After the primitive loop the outgoing repeated mass is $\sum_i t_i\sum_a|W_{ai}|^4
 \le1-1/16+2d(X)+\epsilon_N$. Since the original vector is entirely outgoing repeated, $e^2\ge1/16-2d(X)-\epsilon_N$. If $d(X)\ge1/128$, its square already gives a uniform gap; otherwise $e^2$ is bounded below by a positive constant for large $N$. This proves the enlarged-library assertion.

#### Doubled-phase spread.

To avoid relying on exact charge or diagonal pair marginals, use the different fixed product $V_2=U_0^2 W U_0^{-2}W^*=W_{B^2l}(0)W_l(0)^*$. The same argument with $v_2=-(B^2-I)l$ gives $\|U_0V_2U_0^*-V_2\|_{2,n}>1$: $v_2$ and $Bv_2$ are fixed distinct integer labels, and the same finite Fourier bounds apply. Its diagonal entries are $\nu_a^2\sum_i p_{ai}\overline{\nu_i^2}$, so $$\frac1N\sum_{a,i,j}p_{ai}p_{aj}
               (1-\Re(\nu_i^2\overline{\nu_j^2}))
     =\|V_2-\operatorname{diag}V_2\|_{2,n}^2>\frac14.         \tag{16}$$ The weights $N^{-1}p_{ai}p_{aj}$ form a probability. Where the chord $|\nu_i^2-\nu_j^2|<1/2$, the quantity in parentheses is below $1/8$, and everywhere at most 2. The event of chord distance at least $1/2$ thus has mass at least $1/16$. With $K_J(w)=J^{-1}\sum_{h=0}^{J-1}w^h$, take $J=16$. Then $|K_J|\le1$ everywhere and it is at most $1/4$ on that separated event by the geometric sum. Therefore $$\frac1N\sum_{a,i,j}p_{ai}p_{aj}
          |K_J(\nu_i^2\overline{\nu_j^2})|
       \le 1-\frac3{64}.                                     \tag{17}$$

#### Finite-time dephasing of a coherent repeated marginal.

Let $R$ be the reduced density of $|X\rangle\langle X|$ on the two chosen outgoing factors and $A=U_0\otimes U_0$. The full approximate eigenrelation and partial trace give $\|ARA^*-R\|_1\le2r$ (the phase $\zeta$ cancels in the rank-one density). Put $M=P_DRP_D\ge0$, $\operatorname{Tr}M=1-s$. Since $P_D$ commutes with $A$, the same bound holds for $M$. The positive time average $M_J=J^{-1}\sum_{h=0}^{J-1} A^hMA^{-h}$ satisfies $\|M_J-M\|_1\le(J-1)r=15r$ by direct telescope. In the repeated basis let $m_{ij}=\langle ii|M|jj\rangle$ and $t_i=m_{ii}$. Then the $M_J$ entry is $m_{ij}K_J(\nu_i^2\overline{\nu_j^2})$. Positivity gives $|m_{ij}|\le\sqrt{t_i t_j}\le(t_i+t_j)/2$. After the chosen holonomy $A_W=W\otimes W$, the repeated outgoing mass therefore obeys $$\begin{aligned}
 \operatorname{Tr}(P_D A_W M_J A_W^*)
 &=\sum_{a,i,j} W_{ai}^2\overline{W_{aj}^2}\,
                   m_{ij} K_J(\nu_i^2\overline{\nu_j^2})\\
 &\le\sum_{a,i,j} p_{ai}p_{aj}t_i
                      |K_J(\nu_i^2\overline{\nu_j^2})|.
\end{aligned}$$ The first line is real nonnegative; the second uses the AM--GM bound and the $i,j$ symmetry of the nonnegative coefficients. For fixed $i$ the coefficient of $t_i$ is at most $\sum_a p_{ai}\sum_jp_{aj}=1$. If $u_i=\langle i|\operatorname{Tr}_2R|i\rangle$, then $u_i\ge t_i$ by positivity of $R$, and $\sum_i|u_i-1/N|\le2d(X)+\epsilon_N$ by [\[eq:native-one-factor-uniformization\]](#eq:native-one-factor-uniformization){reference-type="eqref" reference="eq:native-one-factor-uniformization"}. Replace $t_i$ by $u_i$, then $u_i$ by $1/N$ at the latter error cost and apply (17); replacing $M_J$ by $M$ costs at most $15r$. This gives $$\operatorname{Tr}(P_D A_W M A_W^*)
       \le1-\frac3{64}+2d(X)+\epsilon_N+15r .$$

Finally decompose $X=Y+Z$ with $Y=P_DX$. Its unnormalized pair marginal is exactly $M$ and $\|Y\|^2=1-s$. The genuine transported outgoing loss of $Y$ is at least $3/64-s-2d(X)-\epsilon_N-15r$. On the other hand $$\|(I-P_D)\rho(W)Y\|
 \le \|(I-P_D)\rho(W)X\|+\|Z\|\le e+2\sqrt s .$$ This proves [\[eq:native-repeat-near-resonance\]](#eq:native-repeat-near-resonance){reference-type="eqref" reference="eq:native-repeat-near-resonance"}. The incoming version follows by complex conjugation. Passing to a subsequence that attains $\liminf s$ when the three defects vanish gives $4s\ge 3/64-s$ if $s<3/64$, and the bound is trivial otherwise. This proves the stated uniform nonconcentration, even for coherent repeated-label states and near-eigenvalue clusters. ◻
:::

The conclusions above isolate several actual barriers and gaps, but the complete complementary near-charge clusters, especially general distinct-pair components, have not been controlled. Thus no dimension-uniform higher-tensor gap for the full all-twist return has been inferred, and the full unweighted zero-twist Heisenberg comparison remains open.
