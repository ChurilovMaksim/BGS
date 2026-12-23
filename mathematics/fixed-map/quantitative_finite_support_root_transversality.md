# Quantitative rigidity of nearby finite-Weyl kick generators against Pell root lifts

**Claim:** `BGS-TRACE-1093`.

Use original \(N=41^n\), \(U=e^{iN\tau A}M\), \(\tau=10^{-80}\), zero characteristic, ordinary midpoint \(A=\operatorname{Op}_N(g)\), and \(T=5N/41\). Let \(E\) be the fixed real, mean-zero trigonometric-polynomial space whose frequencies belong to the physical \([-9,9]\times[-1,1]\) rectangle (or any subspace, including the actual finite Fourier support). Throughout, \(\|\cdot\|_{2,N}\) is normalized matrix Hilbert--Schmidt norm and \(\|\cdot\|_2\) on symbols is the area \(L^2\) norm.

**Theorem.** There are \(c,\epsilon_0>0\), independent of large N, such that for any real \(f\in E,\ \|f\|_2=1\), and \(0<\epsilon\le\epsilon_0\), the actual finite-support perturbed kick
\[
 V=e^{iN\tau\operatorname{Op}_N(g+\epsilon f)}M
\]
obeys
\[
       \|[V,U]\|_{2,N}\ge c\min(1,N\epsilon).                \tag{1}
\]
The perturbation coefficients need not be algebraic. No dynamically arbitrary changes to the quantum map are asserted to obey (1). As the exact literal \(U^T\) is simple, a different \(V\) in this fixed classical generator neighborhood cannot have **exactly the same power matrix** \(V^T=U^T\). If its power is only approximately equal, the elementary consequence is
\[
 \|V^T-U^T\|_{2,N}\ge (c\,\Delta_{T,N}/4)\min(1,N\epsilon),
 \qquad
 \Delta_{T,N}=\min_{a\ne b}|\lambda_a^T-\lambda_b^T|>0,        \tag{2}
\]
where \(\lambda_a\) are the native eigenvalues of \(U\). There is no useful uniform lower bound on \(\Delta_{T,N}\) here. Formula (1) instead supplies an unconditional comparison obstruction in the original matrix norm, detailed below.

## 1. Analytic nonconstant infinitesimal relative phase

Let \(K_\epsilon=e^{iN\tau\operatorname{Op}(g+\epsilon f)}\), \(K=K_0\), \(B_\epsilon=K_\epsilon K^*=VU^*\), and \(C_\epsilon=B_\epsilon^*U B_\epsilon U^*\); then \(\|[V,U]\|_{2,N}=\|C_\epsilon-I\|_{2,N}\). The exact relative kick derivative and fixed Egorov give, uniformly in the compact normalized \(f\) family and \(|\epsilon|\) in a fixed small interval,
\[
  (\partial_\epsilon B_\epsilon)B_\epsilon^*
       =iN\operatorname{Op}(b_{\epsilon,f})+O_\tau(1)
       \quad\text{in operator norm},\qquad
 b_{0,f}=\tau\int_0^1f\circ H_g^{\pm s\tau}\,ds.              \tag{3}
\]
Here \(H_g^t\) is the corresponding classical kick flow with the Weyl Hamiltonian normalization; the sign is determined by the Egorov convention and does not matter to the assertions. Indeed (3) follows by differentiating \(K_\epsilon\) with unitary Duhamel; its Hermitian integrand is the conjugation of \(\operatorname{Op}(f)\) by the short kick flow, fixed seminorms, and the \(O(N^{-1})\) Egorov error is multiplied by \(N\). At \(\epsilon=0\) all these analytic symbols are centered by volume preservation.

On \(E\), \(\|\nabla f\|_\infty\le 2\pi\,10\sqrt{57}\) at \(\|f\|_2=1\), and the native bounded kick velocity in the ordinary midpoint convention is \(\le400\) even before its \(2\pi\) normalization. Thus \(\|b_{0,f}-\tau f\|_2\le C_E\tau^2\) with \(C_E<10^6\). In particular \(b_{0,f}\) is nonconstant and the map \(f\mapsto b_{0,f}\) is injective on the real centered finite-dimensional space. Let \(F\) be the actual torus map in \(U^*\operatorname{Op}(a)U=\operatorname{Op}(a\circ F)+O(N^{-1})\) convention. The initial generating Hamiltonian of \(C_\epsilon\) is, up to an x-independent constant in its mixed phase,
\[
                       c_f=b_{0,f}\circ F^{-1}-b_{0,f}.       \tag{4}
\]
This follows either by first-order composition of the two reciprocal classical graphs, or by the conjugation in (3) at their identity initial position. If \(c_f=0\), continuity and the dense orbit supplied by the actual topological Anosov conjugacy force \(b_{0,f}\) constant, contradiction. Also \(c_f\) has zero area mean, so it is nonconstant. By continuity and compactness of the normalized \(f\) sphere,
\[
                         \inf_{\|f\|_2=1}\|c_f\|_2>0.        \tag{5}
\]
Topological transitivity for continuous invariants suffices; no stronger dynamical measure assumption is used in this part.

## 2. Macroscopic quantum parameter: uniform mixed WKB

Write \(\widetilde K_\epsilon=M K_\epsilon M^*\), \(\widetilde K=MKM^*\). The exact relative word has six short kick factors:
\[
      C_\epsilon=K\,K_\epsilon^*\,K\,
                       \widetilde K_\epsilon\,\widetilde K^*\,K^*.
\]
Exact metaplectic covariance expresses the two tilded generators by the corresponding fixed \(S\) or \(S^{-1}\) transform of the finite symbol. Every stage is thus an actual short kick of a fixed finite trigonometric support with uniformly controlled analytic seminorms; all the six stage times are \(\pm\tau\), not long times. For \(|\epsilon|\le\epsilon_0\le1\), the characteristic inversion and finite-shift transport from the two-stage mixed-WKB proof apply successively: on a generous fixed narrow complex strip all mixed position projections stay near the identity and the underlying periodic phases and amplitudes are uniformly analytic/smooth in \(x,\epsilon,f\). This follows by the same small velocity/variational constants used for \(g\) and its fixed \(S\)-image; the bounded \(E\)-unit sphere enlarges constants by finite coefficient bounds, still negligible compared with \(\tau=10^{-80}\). At each stage carry the prior phase and amplitude into the next transport; residual \(O_\tau(N^{-1})\) holds per input plane wave, and unitary Duhamel adds these six errors. Thus the normalized trace is the double-grid integral of \(e^{iN\Phi_{\epsilon,f}}a_{\epsilon,f}\) plus \(O_\tau(N^{-1})\). In particular no O(\(\epsilon\)) Egorov error is used to approximate this trace at fixed \(\epsilon\). The identity at \(\epsilon=0\) makes that initial generating phase constant. Differentiating the classical mixed graph gives (4), modulo a constant, and keeps uniform analytic dependence. Constants have no effect on the following oscillatory bounds.

At every base point of every \(c_f\) some derivative of positive order is nonzero, or analytic continuation would make \(c_f\) constant. Compactness in x and f and directional polarization give a finite maximal derivative order J, finite directions, and a uniform positive margin on finitely many local patches. Shrink the fixed \(\epsilon_0\) so \(\Phi_{\epsilon,f}/\epsilon\) inherits those bounds (after ignoring the fixed initial phase constant). The zero Poisson alias is bounded by directional van der Corput, or by integration by parts on first-derivative patches, by \(C_\tau(1+N\epsilon)^{-1/J}\). The noncentral grid aliases are rapidly decreasing by periodic integration by parts because the entire mixed phase has small gradient and uniformly smooth higher derivatives. Hence
\[
 |\operatorname{tr}_N C_\epsilon|
      \le C_\tau(1+N\epsilon)^{-1/J}+O_\tau(N^{-1}) .
\]
This proves (1) for \(N\epsilon\) above a sufficiently large fixed bound, using \(\|C_\epsilon-I\|_{2,N}^2=2-2\Re\operatorname{tr}_N C_\epsilon\).

## 3. Bounded and small quantum parameters

Put \(h=N\epsilon\). For \(h\) in a bounded interval, use the actual operator ODE (3) over \([0,h/N]\), not the large-parameter approximation. Its generator \(b_{\epsilon,f}\) is Lipschitz in \(\epsilon\) with fixed seminorms, so unitary Duhamel gives
\(B_\epsilon=e^{ih\operatorname{Op}(b_{0,f})}+O_{\tau,h}(N^{-1})\) uniformly in f. Fixed semiclassical product calculus and the fixed unitary Egorov step give \(C_\epsilon=\operatorname{Op}(e^{ih c_f})+O_{\tau,h}(N^{-1})\), pinning the phase constant as well. If h stays in a compact interval bounded away from zero, these traces converge uniformly to \(\int e^{ih c_f}\). This integral has modulus strictly less than one for each such h and f: equality implies the continuous unit-modulus phase is constant, and the connected domain then makes \(c_f\) constant. Compactness gives a uniform gap on that h interval.

For h small, first-order Duhamel directly gives
\[
      C_\epsilon-I=ih\operatorname{Op}(c_f)+O_\tau(h^2+h/N)
\]
in operator norm. The \(h/N\) error comes with h because the perturbing derivative is integrated over length \(h/N\); no independent \(N^{-1}\) error is spent. Normalized HS norm of \(\operatorname{Op}(c_f)\) converges uniformly to \(\|c_f\|_2\) by finite-symbol Weyl orthogonality and uniformly summable analytic Fourier tails. Thus (5) gives \(c h\) for all sufficiently small \(h\) and large N. Together the three regimes prove (1).

For (2), put \(P=U^T\). In a native eigenbasis, \([V,P]_{ab}=(\lambda_b^T-\lambda_a^T)V_{ab}\), while \(|[V,U]_{ab}|\le2|V_{ab}|\). This gives \(\|[V,P]\|_{2,N}\ge(\Delta_{T,N}/2)\|[V,U]\|_{2,N}\). Also \([V,P]=[V,P-V^T]\) and its norm is at most \(2\|P-V^T\|_{2,N}\).

## 4. Quantitative exclusion of near-unitary comparator roots

Allow any centered \(g'\) in the same fixed Fourier space with \(\|g'\|_2\le10\), a deliberately bounded classical coefficient class containing the actual \(g\). If \(\epsilon=\|g'-g\|_2\ge\epsilon_0\), the actual single short-time kick flows generated by \(g'\) and \(g\) differ. Their lift difference is
\[
   \tau(X_{g'}-X_g)+O_E(\tau^2\epsilon)
\]
in \(L^2\) (including the same Hamiltonian normalization): use the flow integral equations, the uniform derivative bound on this fixed coefficient ball, and Gronwall with the difference of the vector fields and their first derivatives \(O_E(\epsilon)\). The mean-zero normalized trigonometric \(f=(g'-g)/\epsilon\) obeys \(\|\nabla f\|_2\ge 2\pi\), so literal \(\tau\) makes the leading difference strictly dominant. The flow lifts are near identity and are not separated by any whole deck jump. The resulting two-stage relative canonical graph is nonidentity and real analytic. Its fixed set has zero area, uniformly in the parameter via compactness when \(\epsilon\ge\epsilon_0\). The same fixed-time Egorov/smooth square-partition trace argument used for the relative-kick Haar moments gives \(\operatorname{tr}_N(VU^*)\to0\) uniformly on this compact separated set: disjoint-image patches cost \(O_{\mathrm{patch}}(N^{-1})\), and intersecting patches lie in the shrinking fixed-set sublevel with arbitrarily small area. Consequently \(\|V-U\|_{2,N}\) is bounded below away from zero there.

For \(\epsilon\le\epsilon_0\), plain unitary Duhamel gives \(\|V-U\|_{2,N}\le C\min(1,N\epsilon)\), while (1) gives a proportional commutator lower bound. If \(W_N\) commutes exactly with \(U_N\) and \(\|W_N-U_N\|_{2,N}\to0\), then for every bounded centered finite-support generated \(V\) and all sufficiently large N,
\[
                    \|W_N-V\|_{2,N}\ge c'\|W_N-U_N\|_{2,N}.
\]
Indeed in the local coefficient ball \(\|[V,U]\|_{2,N}\le2\|V-W_N\|_{2,N}\) and the upper bound for \(\|V-U\|_{2,N}\) gives the result by triangle inequality. Outside that ball the relative trace separation just proved suffices directly. This quantitative obstruction applies in particular to the near-U exact shared-\(U^T\) root-lift comparators, which commute with the native U by simplicity. It is not a bound for one physical power trace and does not eliminate non-generator-class comparators from abstract data that omit that class.
