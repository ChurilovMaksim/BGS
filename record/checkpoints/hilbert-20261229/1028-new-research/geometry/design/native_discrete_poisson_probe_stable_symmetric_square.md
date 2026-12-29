# Discrete Poisson phase probes embed the symmetric square: the actual two-date adjacent native quantum 2-design gap for every odd alphabet at least nine

## Theorem and the new obstruction that must be overcome

Keep exactly \(D,E,E'=Z^{-1}EZ,\ U_N,\ K\mid N,\ K\ge9\) odd and arbitrary affine characters and offsets of the three-channel first-adjoint expander. Its uniform constant norm deficit for the three affine projector average extends to **every** \(R_{p,q}(V)=V^{\otimes p}\otimes\bar V^{\otimes q}\) with \(0\le p,q\le2,\ p+q>0\). For \(p=q\) restrict to the exact Haar-permutation complement when all residues are zero. On the permutation span the average is the fraction of zero residues, so the complete space is covered otherwise. For \(p\ne q\) use the whole space. The native coupling, fixed alphabet (notably 41) and the genuine additional adjacent bit are unchanged.

Point features separating a single torus point do **not** by themselves distinguish unordered pairs. Even perfect elementary probes \(e(p+kq)\) have zero sum on \((p,q),(p+1/2,q)\) for every \(k\), for arbitrary \(q\). We instead differentiate constraints by **actual finite relators**, synthesize quadratic features of a faithful point embedding, and prove a global stability theorem for sums on the symmetric square *including arbitrarily close double points*. This is a true four-physical-endpoint norm bound, not a perturbation statement only off the collision set.

## 1. Linear spaces of constraints, not linear spaces of gates

Work after the exact common \(Z^b\) conjugation removing the low offset. The adapted coordinates, \(a=(-3,4),b_*=(-1,0)\), \(A_t(z)=z+ta,\ B_s(z)=H(H^{-1}z+sb_*)\), and \(\tau=10^{-80}\) are those of the first-adjoint theorem. Set \(d_{uv}=(u a+v b_*)/K\). The actual commutator phase \(f_{s,t}\) from that theorem has real norm \(<3000\tau\), and the operators \(F_\ell\) below refer to its **true functions** defined there, not to their Fourier jets. Choose an oriented basis of labels
\[
  \ell_1=(1,0),\ \ell_2=(1,1)\quad(K\ge11);
  \qquad
  \ell_1=(1,6),\ \ell_2=(1,7)\quad(K=9).
\]
In each case \(\det(\ell_1,\ell_2)=1\) and each basis label and its negative is alone in its residue class of the nonzero-momentum support. Both momentum-time and zeroth-observer difference factors may be chosen at least \(\sqrt3\) for each signed label as before. In the least favorable \(K=9,\ k=6\) case the bare Hamiltonian coefficient modulus is \(1/800\).

For a putative countersequence, let \(\nu_N\) denote its physical Husimi probabilities on the \(p+q\) endpoints, and let \(\mathscr S f=\sum_{i\le p}f(x_i)-\sum_{j\le q}f(y_j)\) on the endpoint space. The projective defect under every bounded-length genuine word is \(o(1)\), uniformly over all its allowed letters; in a conjugate of the original cancelling six-letter commutator, the phases cancel. The estimate \((p+q)3000\tau<1/4\) and the fixed-symbol comparison applied to its tensor therefore give
\[
 \|\mathscr S(f_{s,t}\circ G)\|_{L^2(\nu_N)}=o(1)
\]
uniformly over grid times and every actual smooth classical comparison word \(G\) of any prescribed bounded length. This follows by the nonnegative \(2-2\operatorname{Re} e(\mathscr S f)\) test before unwrapping. Fixed-word families are smoothly bounded; no variable high-frequency input is compared in operator norm. Thus any complex linear combination of these functions with total absolute coefficients bounded independently of \(N,K\) yields the same vanishing. Limits of the coefficients or of the number of grid terms are not required. In particular all \(F_{\pm\ell_1},F_{\pm\ell_2}\) and their pullbacks by fixed-length words qualify; for negative labels take conjugates. All future linear combinations and finite differences are made in this *space of tests*, never as purported physical unitaries.

## 2. First-order difference operators of actual group words

Use the genuine relator \(R=A_tB_sA_{-t}B_{-s}\) and \(R_{uv}=(A_{u/K}B_{v/K})R(A_{u/K}B_{v/K})^{-1}\). In the sign convention \(X_h=\pm J\nabla h/(2\pi)\), its first variation is the translate by \(d_{uv}\) (field evaluated at \(z-d_{uv}\)) of the Hamiltonian field with coefficients
\[
    c'_k=c_k[e(-t\,k\cdot a)-1]\,[1-e(-s\,k\cdot b_*)].
\]
This follows by differentiating the word at the identity kick; see the true grid steering theorem §2. For each of the four signed basis modes \(\ell\), choose the actual \(s,t\) for it as above, so that \(|c'_\ell|\ge3/800\); the momentum-zero row is killed. Define
\[
 \mathcal D_{\ell}g(z)=
  \frac1{K^2\,\tau c'_\ell}\sum_{u,v\bmod K}e(\ell\cdot d_{uv})
                              [g(R_{uv}z)-g(z)] .
\]
This operator sends the space of constraints just described into itself: it adds a bounded number of group letters and multiplies the coefficient-sum bound by at most \(1600/(3\tau)\), finite and independent of the alphabet. Its classical target is \(X_{e_\ell}\cdot\nabla g\), by exact finite Fourier orthogonality using \(|\det(a,b_*)|=4\) and the singleton residues. None of the \(R_{uv}\) or the phase observations is replaced by a first jet in the *exact constraints*.

Here are explicit analytic norms to justify differentiating more than once at fixed nonzero \(\tau\). Use strip sup norms \(\|\cdot\|_\rho\) on \(\max(|\Im p|,|\Im q|)<\rho\), maximum norm on complex-vector coordinates. The native ordinary \(h\) has Fourier mass \(<4\), support \(|k|_1\le9\), hence \(\|X_h\|_{.06}<2000\) (use \(4\cdot9\,e^{2\pi\cdot9\cdot.06}\)). Translations are real. With \(\eta=.001\), on strips at distance at least \(\eta\) from this outer edge the derivative operator norm is \(<4\cdot10^6\) by Cauchy. A composition of at most eight signed translated time-\(\tau\) kicks starting at \(\rho\le.05\) moves at most \(16000\tau\) during its path. Integration of the vector fields along the path bounds its deviation from the sum of its first displacements by
\[
   \tfrac12(4\cdot10^6)(2000)(8\tau)^2 <10^{12}\tau^2 .
\]
Existence in the strip follows from the complex ODE and this distance-to-boundary bound. Any bare relator translate above factors exactly as at most eight such kicks with net translation zero, so the same estimate holds for \(R_{uv}\); the two-kick translated step \(B_s\) has the same bound after removing its bare translation. For any holomorphic \(g\) on \(\rho+\eta\), first and second directional Cauchy bounds in the inner \(\eta/2\) neighborhood are at most \(4000\|g\|_{\rho+\eta}\) and \(10^8\|g\|_{\rho+\eta}\). Taylor along the straight segment of displacement at most \(16000\tau\), the relator remainder, and Fourier orthogonality give for \(.02\le\rho\le.04\)
\[
 \|\mathcal D_\ell g\|_\rho\le 2\cdot10^{10}\|g\|_{\rho+\eta},
 \qquad
 \|\mathcal D_\ell g-X_{e_\ell}\cdot\nabla g\|_\rho
              \le10^{19}\tau\|g\|_{\rho+\eta}.                      \tag{1}
\]
Indeed \( (800/3)4000\cdot16000<2\cdot10^{10}\), and
\((800/3)(4000\cdot10^{12}+\tfrac12 10^8(16000)^2)<10^{19}\).
The complex-strip starting error in the actual initial point probes is
\(\|F_\ell-e_\ell\|_{.04}<10^{16}\tau\): in the proof of (1) of the first-adjoint theorem replace the real \(C^1\) step by the strip displacement just bounded. Taking the two differences of \(d\cdot B_s\), \(|d|_1=7\), costs at most \(14\cdot10^{12}\tau\) after division by \(\tau\). Translating its first field by \(A_{u/K}B_{v/K}\) rather than the bare shift costs at most \(7\cdot4\cdot(4\cdot10^6)4000\tau\) there, and dividing by the original \(|y_\ell|\ge3/400\) still gives the stated bound. Conjugate real-slice functions extend holomorphically as \(g^*(z)=\overline{g(\bar z)}\).

On a character \(e_j\), \(X_{e_\ell}\cdot\nabla e_j=\lambda_{\ell,j} e_{\ell+j}\), with \(\lambda_{\ell,j}=\mp2\pi\det(\ell,j)\). Only nonzero determinants are used. Normalize each application of the true \(\mathcal D_\ell\) by this known nonzero scalar. The following frequencies are obtained with at most three such steps, starting from the signed basis probes:
* \(\ell_1+\ell_2,\ \ell_1-\ell_2\) from \(\pm\ell_2\) by \(\ell_1\);
* \(2\ell_1\) from \(\ell_2\) by the steps \(\ell_1,\ell_1,-\ell_2\);
* \(2\ell_2\) by interchanging the roles of the basis modes.
The last brackets are nonzero of determinant modulus two; no illegal self-bracket is used. At intermediate stages \(|j|_1\le24\) and \(\|e_j\|_{.04}<1000\). With one .001 strip loss per step (1) bounds the current approximation error by \(E_{n+1}\le2\cdot10^{10}E_n+10^{22}\tau\), starting from \(E_0\le10^{16}\tau\); after three steps \(E_n<10^{47}\tau=10^{-33}\) on the remaining strip. Two Cauchy derivatives to the real torus show that the real \(C^2\) error of every constructed observable \(g_j\) is \(<10^{-27}\), including the derivative norm constants for two variables. Together with the two primitive modes this supplies true additive constraints \(\|\mathscr S g_j\|_{L^2(\nu_N)}=o(1)\) for six approximate Fourier characters. Each error is fixed but small; in the next step it is absorbed *relatively*, not dropped as \(N\to\infty\).

## 3. Stable additive embedding of an unordered pair, even at coincident points

In torus angle coordinates \(u=\ell_1\cdot z,\ v=\ell_2\cdot z\) define the real faithful embedding
\[
 \phi(z)=(\cos2\pi u,\sin2\pi u,\cos2\pi v,\sin2\pi v)\in\mathbb R^4 .
\]
The real and imaginary parts of the six ideal modes, together with the constant one, linearly express every coordinate of \(\phi\) and every entry of \(\phi\phi^T\). The usual sine and cosine product identities use at most two terms of absolute coefficients at most one; the constant is harmless when comparing two pairs. Substitute the corresponding true \(g_j\) to produce the real-point feature family \(\widetilde\phi,\widetilde Q\) close to \(\phi,\phi\phi^T\) coordinatewise. We do not set \(\widetilde Q=\widetilde\phi\,\widetilde\phi^T\); that product need not be an accessible additive constraint.

For clarity each coordinate error, viewed on the embedded torus, extends to \(\mathbb R^4\) with first and second derivative norms \(<10^{-15}\). In \((u,v)\) coordinates the inverse integer linear change has matrix norms below 20, so the real \(C^2\) torus errors are \(<10^{-23}\). Extend an error \(e(u,v)\) by evaluating it at the arguments in turns of the two plane components, multiplied by radial cutoffs, each equal to one for radius between \(3/4\) and \(5/4\) and zero outside \([1/2,2]\). A \(C^2\) cutoff with gradient and Hessian bounds \(<300\) follows by rescaling \(6s^5-15s^4+10s^3\) on the two transition intervals and zero extension; angle first and second derivatives are bounded by five there. Chain rule then costs \(<10^8\), including the product of the cutoffs. The standard branches glue since the torus errors are periodic. This global extension allows comparison along arbitrary straight line segments, even if a segment itself is not on the torus.

For embeddings \(x_1,x_2\) set \(m=(x_1+x_2)/2,\ d=(x_1-x_2)/2\); for \(y_1,y_2\) write \(m',d'\), choosing the sign of \(d'\) so that \(d\cdot d'\ge0\). Define
\[
 \mathscr D=|m-m'|+\|d d^T-d'd'^T\|_{\rm F}.
\]
It vanishes exactly for equal unordered pairs of points. The difference in the two ideal first-moment means is \(m-m'\); their second-moment means are \(mm^T+dd^T\) and its primed version. Since \(|m|,|m'|\le\sqrt2\), the sum of the norm of the ideal mean difference and the Frobenius norm of the ideal second-mean difference controls \(\mathscr D/4\). For any extension error \(e\) above let \(E(m,d)=(e(m+d)+e(m-d))/2\). Its derivative in \(m\) is bounded by \(10^{-15}\); its derivative in \(d\) has norm at most \(10^{-15}|d|\), by cancellation and the Hessian bound. Also
\[
 (|d|+|d'|)|d-d'|
         \le 2\|dd^T-d'd'^T\|_{\rm F}.
\]
Indeed the matrix is the symmetric part of \((d+d')(d-d')^T\); its Frobenius squared is at least \(|d+d'|^2|d-d'|^2/2\), and the sign choice gives \(|d+d'|\ge(|d|+|d'|)/\sqrt2\). Thus each error in a summed feature mean changes by at most \(2\cdot10^{-15}\mathscr D\) between the two pairs. Even after summing all vector and matrix coordinates this costs less than \(\mathscr D/8\). The *exact true* summed-feature differences therefore bound \(\mathscr D\) with an absolute constant. In particular no pair of distinct unordered pairs has precisely the same accessible feature vector. This is stronger than treating near-collisions as uniformly negligible.

For \(p=q=2\), the six exact test constraints imply that the expected square of \(\mathscr D\) tends to zero. There are only two choices of angle-coordinate basis; pass to a fixed choice along a subsequence. Every weak limit is consequently supported on the union of the two true balanced matching charts, because \(\mathscr D\) is continuous and vanishes exactly there. In the unequal cases with \(\max(p,q)\le2\), no such law exists. For example when two positive points face at most one negative point, write \(z_1,z_2\) for their first unit character and \(w\) for the negative one or zero. Then
\[
  2=|2z_1z_2|
     \le 3|z_1+z_2-w|+|z_1^2+z_2^2-w^2|.
\]
Approximating the two modes by the accessible \(\ell_1,2\ell_1\) tests changes the RHS by less than \(10^{-24}\) even pointwise, contradicting their defects tending to zero in \(L^2\). The reversed signs are identical, and a single unopposed endpoint is already excluded by the first-adjoint theorem.

## 4. Extracting a genuine exact pair

In degree \((2,2)\), positive limiting collision mass occurs on some fixed opposite physical pair. Its reduced density is approximately invariant under the true diagonal \(D,E\) pair powers in trace norm, since all other actions are unitary and phases disappear on the rank-one density. The mixed sublinear-chord lemma at every odd \(K\ge9\) (two-grid density self-copy theorem §2) says the full mass of that physical diagonal is carried by the exact normalized one-pair identity \(E_0\). The insertion \(J\) of \(E_0\) in this chosen pair commutes with every collective action (as an intertwiner from the remaining legs), and so with all the exact affine projection comparisons. On a subsequence \(\|J^*x_N\|\) is bounded away from zero. The normalized extracted vector is still in the true lower-degree permutation complement, since inserting any lower matching gives an actual original permutation. It has vanishing three-projector loss, contradicting the first-adjoint theorem. This completes the uniform proof by exclusion of a countersequence; if a character is nonzero, the full permutation span itself has gap at least \(1/3\). No single deterministic full-spectrum correlation is asserted.

**Dependencies and boundary.** True bounded phase and first-adjoint proof; actual finite-grid relator formula and angular coincidence lemma; TRACE2043 §2, TRACE2049 and TRACE2056. The extras here are true finite-difference Poisson probe synthesis with a quantitative analytic strip budget and relative moment-embedding stability on the symmetric square. Finite and Lean controls cover the algebra, frequency schedules, error margins and selected native numerics, not the limiting microlocal proof.
