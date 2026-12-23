# Endpoint limits of sparse soft defects on the actual Pell product

**Claim:** `BGS-TRACE-1082`.


Keep the literal \(Q_j=M^jKM^{-j}\), \(P_{\varnothing}=\prod_{j<m}Q_j\), \(U^m=P_{\varnothing}M^m\) at fixed tau. The exact sparse-soft theorem controls actual modified words with many independently randomized translation defects. The facts below test whether it can recover the *literal* endpoint. They use the actual letter and gauge where indicated. No unmodified trace estimate is asserted.

## 1. Quantitative boundary condition for the soft method

Let \(J\) have size \(L\), and use common bias \(p=p_{N,L}\in[0,1/2]\) on these dates. The same soft proof gives its vanishing averaged normalized trace-square if \(Lp\to\infty\), even allowing \(p\to0\). This follows without needing a growing moment estimate in the actual relative unitary. On a good date its spectral law tends weakly to Haar by fixed-moment convergence on the doubled unitary. The \(L\)-th singular value moment of the soft factor after pulling out the deterministic unitary is
\[
 \int (1-4p(1-p)\sin^2(\theta/2))^{L/2}\,d\mu_j(\theta).
\]
Outside a fixed arc \(|\theta|<\eta\) this is at most \(\exp(-c Lp\eta^2)\); inside the arc use an upper continuous bump of Haar integral \(O(\eta)\) and uniform fixed-moment convergence. The bad dates are \(o(L)\) as before. Let \(L p\to\infty\) and then \(\eta\downarrow0\) in the normalized trace Hölder product.

Conversely, if \(Lp=O(1)\), that trace Hölder upper bound **cannot tend to zero** for any choices of actual unitary relative factors: their smallest soft singular values are at least \(1-2p\), so the bound is at least \((1-2p)^L\), bounded from below. This is a lower bound on the proved upper-bound mechanism, not on the physical signed trace. The actual scalar mean-square is also at least \((1-p)^L|\operatorname{tr}_N U^m|^2\) by its literal no-defect atom. Thus the regime where the polynomial coefficients provably suppress is exactly separated from the one where the literal atom has fixed positive weight. A similar argument works with variable biases and bounded total expected defect count, using product first factors on the dates with individually small bias.

## 2. Analytic endpoint boundary layer and exact all-translation symmetry

Let \(a_{N,L,k}\in[0,1]\) be the arithmetic mean of the squared normalized word traces over all masks of cardinality k in J. The common-bias observable is the exact Bernstein polynomial
\[
 F_{N,L}(p)=\sum_{k=0}^L \binom Lk p^k(1-p)^{L-k} a_{N,L,k},
 \qquad a_{N,L,0}=|\operatorname{tr}_N U^m|^2 .
\]
For \(p=s/L\) on any compact complex s set, after diagonal subsequence extraction of the fixed-k coefficients,
\[
 F_{N,L}(s/L)\longrightarrow e^{-s}\sum_{k\ge0}a_k s^k/k!
\]
locally uniformly. The limit follows by the Poisson formula and uniform binomial tail domination on compact sets; the elementary bound \(|F(z)|\le(|z|+|1-z|)^L\) gives only a scale-\(1/L\) endpoint continuation. Infinite expected defect count suppresses this profile as \(s\to+\infty\) along the positive real axis, but hardly determines \(a_0\). In particular \(a_0 e^{-s}\) is entirely consistent.

At actual Pell clocks \(m=kT\), when the mask covers the full set of possible dates and \(M^m\) is scalar, the two deterministic endpoints are exactly conjugate via \(D_\delta\). More generally \( \operatorname{tr}_N U_{\mathrm{mask}(\delta)}=\operatorname{tr}_N U_{\mathrm{complement\;mask}(-\delta)}\), by global conjugation, up to the harmless common terminal scalar. If one symmetrizes \(\delta\) and \(-\delta\), then \(a_{N,L,k}=a_{N,L,L-k}\) exactly (here \(J\) is the entire word or the external choices are complemented with it). This does not close either analytic endpoint: the positive symmetric polynomial \(a_0[(1-p)^L+p^L]\) has both exact equal endpoint values and every proved interior suppression. This paragraph is a necessary-information obstruction, not the claim that arbitrary such polynomials are realized by the literal product.

Even the fixed-count adjacent orientation variant cannot prescribe \(k=0\): all its samples have the designated positive altered count. The following literal operator obstruction is stronger than extrapolating a class of polynomials.

## 3. Literal terminal-blind reconstruction is norm-unstable

The soft trace proof works with **any prescribed deterministic terminal unitary**, not only \(M^m\), since that factor is only used through its operator norm. Use this with the literal endpoint as test in normalized Hilbert--Schmidt space:
\[
 c_0(\mathrm{mask})=\langle U^m,U_{\mathrm{mask}}\rangle_{2,N}
   =\operatorname{tr}_N(U_{\mathrm{mask}}(U^m)^*).
\]
Apply the same doubled Hölder argument with terminal \(M^m(U^m)^*\) and its conjugate. For \(L\to\infty\) in the nontrivial soft regime,
\[
 \mathbb E|c_0|^2=o(1),\qquad c_0(\varnothing)=1 \ \text{exactly}.
\]
This holds equally for fixed-count adjacent orientations. At Pell clocks the other global-conjugacy endpoint \(U_{\mathrm{all}}=D_\delta^*U^mD_\delta\) likewise satisfies \(\mathbb E|\langle U_{\mathrm{all}}, U_{\mathrm{mask}}\rangle|^2=o(1)\), by changing the deterministic test, while its own endpoint overlap is 1 and its ordinary trace equals the literal trace.

Consequently any linear reconstruction \(\|U^m-\mathbb E[a(\mathrm{mask}) U_{\mathrm{mask}}]\|_{2,N}\le\epsilon<1\) requires
\[
 \|a\|_{L^2(\mathrm{mask})}\ge (1-\epsilon)/(\mathbb E|c_0|^2)^{1/2}\longrightarrow\infty.
\]
The same is true for the fully conjugated endpoint. This is a norm obstruction for **actual literal coefficients**, not an impossibility of a highly ill-conditioned exact algebraic reconstruction or of an estimator exploiting extra scalar phase data. In particular compensating a mask by the exact reverse word always recovers the endpoint, but invalidates the independent-factor product formula at precisely the compensating terminal. An uncontrolled division by soft probabilities would need an error estimate below this divergent condition number.

## 4. One literal defect, Weyl frame, and the hidden coherent scalar

For a single altered date j let \(z=S^{-j}\delta\) on the grid. Cyclicity of the physically ordered interaction word gives the exact normalized trace
\[
 f_j(z)=\operatorname{tr}_N(K_z K^* U^m), \qquad K_z=D_z^*KD_z .
\]
Indeed the modified literal product is \(U^j K_z M U^{m-j-1}\), not a different time clock. Write \(K=\sum_v\kappa_v D_v\), \(p_v=|\kappa_v|^2\). The Fourier coefficients of \(f_j\) on the translation group are exactly \(\kappa_v\operatorname{tr}_N(D_vK^*U^m)\), with the choice of symplectic-character sign. The latter matrix coefficient vector has ℓ² norm one. Therefore the grid average of the squared modified trace is at most \(p_*\) for every \(m\) exactly, even with no asymptotic relative-Haar theorem. Yet the unshifted value can remain large.

More specifically the coherent scalar component \(U^m=q_m I+Y\) contributes \(q_m\widehat p(z)\) exactly to \(f_j(z)\), whereas \(f_j(0)=q_m\) and the residual at zero is exactly zero. Native complete-deck estimates make \(|\widehat p(z)|\to0\) uniformly as \(N d(z)\to\infty\); those are exactly the offsets used in the soft proof. The actual scalar signature is therefore intrinsically minimized on the sampled good offsets. If \(B_z=K_zK^*\), their normalized Weyl frame Gram is \(\langle B_z,B_{z'}\rangle=\widehat p(z'-z)\) and \(B_0=I\). Reconstructing \(I\) to normalized HS error \(\epsilon<1\) as \(\sum a_z B_z\) from a high-conductor set requires
\[
 \sum |a_z|\ge (1-\epsilon)/\sup_z|\widehat p(z)|\longrightarrow\infty
\]
by testing against \(I\). More generally exact recovery with all other finite grid z can remove a known zero coefficient by a discrete Fourier identity, but the coefficients of that identity need not have bounded ℓ¹ norm. Again this directly uses the actual Weyl coefficients, not a phase-removed comparison.

## 5. An exact endpoint-conjugate coboundary obstruction for the class of soft input hypotheses

This is a nonnative return family but is built from the **same literal K and M** and uses their exact global translations; it is not an arbitrary spectral comparator. Set
\[
 K_{\rm cb}=K M K^*M^{-1},\qquad U_{\rm cb}=K_{\rm cb}M=K M K^* .
\]
Then \((U_{\rm cb})^m=K M^m K^*\), and at Pell clocks the literal no-defect return has normalized trace of modulus one. Translating every interaction-frame kick is still exact global conjugacy at the same endpoint, with identical trace. The whole sparse soft theorem holds in this family as well: write \(\widetilde K=M K M^{-1}\), so \((K\widetilde K^*)^*(K\widetilde K^*)_z\) is a four-stage relative word. Its leading periodic mixed phase divided by \(\tau\) is \((g-\widetilde g)_z-(g-\widetilde g)\), \(\widetilde g=g\circ S\), up to a uniform analytic \(O(\tau d(z))\) error. This follows by the same four-stage short-stage chart argument in the fixed-defect-count theorem: the relative word is identity at \(z=0\) exactly, then Cauchy in the complex z strip gives the linear gain in the error. Both coordinate fundamentals of \(g-\widetilde g\) equal those of \(g\), because the preimages \((3,-4)\) and \((-2,3)\) under \(S^\mathsf T\) lie outside its native Fourier support. Thus this relative map is nonidentity, with fixed point by the extremum of its real periodic mixed phase. Away from zero the analytic fixed-set and finite-order obstruction for every fixed power apply; near zero the fixed-r composition linearized phase is r times the initial nonconstant directional phase. Periodic stationary phase gives fixed relative moments tending to Haar uniformly for \(N d(z)\to\infty\), exactly as for the original two-stage word. The orbit-radius counting and soft product argument are unchanged. This provides a model with the precise global-conjugacy endpoint symmetry, the same native-style relative phase and physical τ, and soft mean-square suppression but maximal unmodified Pell return. It is not the literal map: its exact coboundary generator/word differs, and the classical native nonconjugacy theorem distinguishes it.

Together these facts locate the missing additional input: an identity or estimate coupling the literal coherent scalar to phase-sensitive, well-conditioned observations that do not destroy its direction. Current soft observations are provably almost orthogonal to that direction, and the known literal deck itself explains why high-conductor defect taps miss it. Recovering the actual e=0 return is open.
