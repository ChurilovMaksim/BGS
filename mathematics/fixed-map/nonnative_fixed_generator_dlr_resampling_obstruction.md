# A fixed-generator, algebraic phase-independent obstruction to the circular determinant-resampling test

**Registry: BGS-TRACE-1562. Nonnative comparison theorem.** Retain the actual \(A_N\) and literal coupling \(\tau=10^{-80}\), on \(N=41^n\). Change only the other unitary factor. This is not a comparator preserving the actual bare \(M_N\), its exact Pell order, Egorov, the native short trace *values*, or the physical classical map. It cannot refute native BGS. It shows that the exact coupling flow, even strong microscopic velocity bounds, full projective arithmetic independence, strong short kick-basis mixing, and even a vanishing normalized discriminant deficit, cannot establish the bounded circular Gibbs residual in the conditional DLR route. Unlike the prior static comparison, it explicitly holds in a whole critical parameter corridor and gives a fixed positive resampling witness, without invoking DLR uniqueness. It uses only pinned kick algebra (FM-008 and TRACE-826 §3), the wall-scale argument of TRACE-826 §5.2, and elementary finite estimates. The generic middle argument below supplies its own monodromy separation, not the native middle's 5-adic calculation. No external priority is asserted.

## 1. Statement

Let \(\tau\) be the actual parameter and set \(t_N(u)=\tau+u\sqrt{\log N}/N^2\), for \(|u|\le U_*\), any fixed \(U_*<\infty\). For all sufficiently large tower levels there exist algebraic unitary matrices \(M'_N\), with \(\det M'_N=\det M_N\), all square minors in an algebraic \(A_N\)-eigenbasis nonzero, so that
\[
V_N(t)=e^{iNtA_N}M'_N
\]
has the following properties.

* For every nonzero real algebraic \(t\), its spectrum is simple, the eigenvalues raised to each fixed nonzero integer power are linearly independent over \(\overline{\mathbb Q}\), and its full projective phase vector is multiplicatively independent:
\(\prod_j\lambda_j(t)^{u_j}\in\overline{\mathbb Q}^{\times}\) for \(u_j\in\mathbb Z\) iff all \(u_j\) equal.
* At \(t=\tau\), in the native \(A_N\) eigenbasis, all Floquet eigenvectors have squared coordinate overlaps \(1/N+O(N^{-18})\). For \(P(h,t)_{ab}=|\langle\psi_a,V_N(t)^h\psi_b\rangle|^2\), simultaneously all \(1\le h<N\),
\[
\max_{ab}P(h,\tau)_{ab}\le C\log N/N,\qquad
\|P(h,\tau)-\mathbf1\mathbf1^*/N\|\le C\sqrt{\log N/N}.
\]
For every fixed \(0<\alpha<1\), the same centered norm tends uniformly to zero over the whole critical parameter corridor and \(h\le N^\alpha\), and the maximum entry is polynomially small there. At the pin the entire short trace prefix \(1\le h<N\) satisfies \(|\operatorname{tr}_N V_N(\tau)^h|\le C h N^{-20}\).
* Uniformly for \(|u|\le U_*\), the eigenangles can be matched to one rotated \(N\)-clock with unfolded error \(O(N^{-1/4})\). Every unfolded microscopic parameter velocity tends uniformly to zero:
\[
\max_j \left|\frac{d}{du}x_j(t_N(u))\right|=o(1).
\]
Thus the uniform-origin process has the translated lattice weak limit throughout the corridor, not Sine\(_2\). The normalized discriminant deficit is \(O(N^{-1/2})\), and by TRACE-795 the full canonical energy is \(O(N^{-1/2})\) there.
* For a fixed rational interval \(I=(0,1/2)\) and two fixed compact nonnegative Laplace functions, the maximum absolute full-circle determinant-resampling residual is bounded away from zero, uniformly in the same corridor. Explicitly, let \(g\in C_c^\infty(I)\), \(0\le g\le 2\), equal to at least one on a nonempty closed interval \(J\subset I\) and zero on another nonempty closed interval \(K\subset I\) of positive length. Put \(g_1(y)=g(y-1)\) and let \(R_{N,t}(f)=P_{N,t}(F_f-K_{I,N}^{\rm circ}F_f)\), with \(F_f(\xi)=e^{-\langle f,\xi\rangle}\). Then
\[
\liminf_N\ \inf_{|u|\le U_*}
\max\{|R_{N,t_N(u)}(2g)|,\ |R_{N,t_N(u)}(g+g_1)|\}>0 .
\]
This is a fixed bounded observable obstruction in precisely the weak-residual topology, not merely the already known singularity of exact finite conditional laws.

## 2. Generic algebraic middle preserving full projective phase independence

Use that the actual \(A_N\) has distinct algebraic real eigenvalues \(a_i\), and choose an algebraic orthonormal eigenbasis (solve its algebraic linear systems and normalize). The actual 41-power kick eigenvalues have no rationally affine-collinear triple by TRACE-826 §3. Choose an integral exponent representation \(a_i=\nu_i\cdot b\), \(b\) a rationally independent algebraic real basis after clearing denominators. The finite hyperplane arrangement \((\nu_i-\nu_j)\cdot w=0\) therefore has generic wall facets with only disjoint tied pairs and singleton groups.

For any middle \(M\) in this basis, the secular family is \(\operatorname{diag}(X^{\nu_i})M\). On the fixed-determinant unitary manifold, impose the following finitely many open conditions:
1. Every square minor of \(M\) is nonzero.
2. On each generic wall facet, for each tied pair \(e=(i,j)\) with higher-index set \(H\), its two-by-two Schur complement \(C_e\) from \(M\) has nonzero diagonal and off-diagonal entries and nonzero determinant. Orient the pairs so the relative exponents in a transverse integer wall direction are \(k_e>0\). Put \(r_e=c_{ii}/c_{jj}\), \(\rho_e=\det C_e/(c_{ii}c_{jj})\), and
\[
P_e(y)=(r_e y^{k_e}+1)^2-4\rho_e r_e y^{k_e}.
\]
Require \(\rho_e\notin\{0,1\}\) and every resultant \(\operatorname{Res}(P_e,P_f)\ne0\) for distinct tied pairs on the facet.

These conditions define a dense subset of the fixed-determinant unitary manifold. Indeed every condition is a rational-polynomial nonvanishing condition after clearing principal-minor denominators. A selected square minor is nonzero at an appropriate permutation matrix with common scalar adjusted to the prescribed determinant. To show that the discriminant and resultant conditions on any particular facet are not identically zero, use a block diagonal unitary with a nontrivial two-by-two rotation block on each tied pair and singletons otherwise. Choose rotation cosines and sines nonzero, so all principal minors are nonzero and the indicated Schur complements equal the corresponding blocks. They then satisfy the stated nondegeneracy. Multiply the two rows of each pair by independent opposite unit phases; this rotates \(r_e\), while \(\rho_e\) is unchanged. For each root of another fixed polynomial \(P_f\), the condition that it is also a root of \(P_e\) excludes only finitely many such phases, because it is a nonzero quadratic in \(r_e\). Choose these row phases successively to separate every pair of branchpoint sets. A common scalar fixes the prescribed determinant and changes neither \(r_e\) nor \(\rho_e\). Thus each rational condition has a witness on that connected manifold; its zero set has empty interior by real analyticity. There are finitely many relevant facets, higher sets and pairs, so their conjunction defines a dense open set. Algebraic unitaries of the prescribed algebraic determinant are dense: approximate columns by algebraic columns, Gram--Schmidt over the algebraic numbers and choose the algebraic common determinant-correcting root close to one. Hence our dense open set contains algebraic matrices arbitrarily close to any specified target of that determinant.

For such an algebraic middle, the exponential coordinates \(e^{iNt b_l}\) at every nonzero algebraic \(t\) are algebraically independent by Lindemann--Weierstrass. The nonzero principal minors separate the secular root modulus orders on every generic toric ray: the unique top-\(k\) term of the \(k\)-th elementary coefficient dominates, and between consecutive distinct weights Rouché gives exactly the corresponding number of roots inside. Therefore the generic secular discriminant is nonzero, and hence so is the physical discriminant at those exponential coordinates. For any algebraic \(c_j\) not all zero and integer \(m\ne0\), the symmetric product \(\prod_\pi\sum_j c_j\lambda_{\pi(j)}^m\) would transfer an exact zero to the phase torus (clear the determinant power for \(m<0\)). On a generic ray each factor has a unique largest modulus order among its nonzero coefficients; \(m<0\) just reverses the order. The product cannot vanish. This proves all-power linear independence.

For the projective claim, an algebraic multiplicative relation at the pin similarly becomes an identity among the algebraic secular branches by the algebraic-coordinate specialization isomorphism. Use the actual wall-scale Rouché and rescaled Schur-complement argument of TRACE-826 §5.2: at an isolated simple nonzero root of \(P_e\), the two branches of its tied group are exchanged by a local loop, the other scale groups do not exchange branches, and the other tied groups have no branchpoint there. Simplicity is ensured by \(\rho_e\notin\{0,1\}\) (the quadratic discriminant in the relative weight is \(16\rho_e(\rho_e-1)\)); the \(k_e\)-th power map is étale at each nonzero root. The finite-\(r\) monodromy remains this single transposition for sufficiently large real radial parameter, by the local convergence of the rescaled polynomial and the separation between other scale groups. This uses precisely the ordinary local complex argument of §5.2, not the special native middle's p-adic discriminant calculation. Compare the relation before and after the transposition: if the two exponents differ, a nonzero power of the ratio of these two branches equals one identically. Different modulus orders in either adjacent generic chamber exclude that. Thus the exponents on the exchanging pair are equal. Follow a generic path of toric weights from one chamber to its negative. Each rank cut must exchange at least once, since its top set changes from the initial top set to the reversed top set. Simultaneous disjoint tied pairs cause no problem since their branchpoint loops were individually isolated. Exponent values in rank order are unchanged at every swap of equal values. Hence every adjacent pair of rank coefficients is equal. The converse follows from the original centered generator and algebraic determinant. These arguments hold at every nonzero algebraic parameter, not only the literal pin.

## 3. Flat mixing target and an actual-generator critical flow

We use the following elementary permutation concentration fact (also used in the static comparator). If a complex function \(f\) of a uniform permutation changes by at most \(c_N\) under a transposition, revealing images consecutively gives conditional means whose range has diameter \(c_N\): completions given two next-image choices are coupled by a swap fixing the exposed prefix. Thus each martingale increment in either real component is bounded by \(c_N\). Azuma on both components gives
\[
\Pr(|f-\mathbb E f|>x)\le4\exp[-x^2/(4Nc_N^2)] .
\]
Taking \(x=C\sqrt{\log N/N}\) when \(c_N=O(1/N)\) makes a union of \(O(N^2)\) such exceptional events negligible.

Use the actual bounded centered generator: \(\|A_N\|\le C\), \(\operatorname{Tr}A_N=0\) for large \(N\), as in TRACE-428. Choose a permutation of its eigenvectors \(R\) so that, with \(F\) the unitary discrete Fourier matrix,
\[
B=F^*R^* A_N RF,\qquad B_{jj}=0,\qquad
\max_{i\ne j}|B_{ij}|\le C\sqrt{\log N/N}.
\]
Indeed \(B\)'s entries are the Fourier coefficients of a randomly permuted bounded centered real list, so have mean zero off the diagonal and transposition difference \(O(1/N)\). The preceding concentration gives a deterministic choice.

Independently choose a permutation of the exact \(N\)-clock eigenvalues multiplied by a common scalar \(\mu_N\) fixing their determinant to \(\det M_N\), and put \(\Lambda=\operatorname{diag}(\mu_N e(\pi(j)/N))\), \(V_0=RF\Lambda F^*R^*\). The eigenbasis is exactly flat against the kick basis. For every \(1\le h<N\) the empirical trace of this list to the \(h\)-th power vanishes. The Fourier coefficients \(u_b(h)=N^{-1}\sum_j \lambda_{\pi(j)}^h e(bj/N)\) have mean zero and transposition difference \(4/N\). The centered circulant stochastic eigenvalues \(a_l(h)=N^{-1}\sum_j\lambda_{\pi(j)}^h\overline{\lambda_{\pi(j+l)}^h}\), \(l\ne0\), have expectation \(-1/(N-1)\) and transposition difference \(8/N\). Apply the same permutation estimate simultaneously over \(h,b,l\). It gives a deterministic common permutation for which all \(P(h,0)_{ij}=|u_{i-j}(h)|^2\) in the kick basis satisfy \(O(\log N/N)\), and \(\|P(h,0)-\mathbf1\mathbf1^*/N\|=O(\sqrt{\log N/N})\) for every \(1\le h<N\), by exact normal circulant diagonalization. Here \(P(h,0)\) refers only to the reference \(V_0\), not to the physical coupling zero. Reordering the kick basis by \(R\) preserves the bounds.

The target middle \(M_0=e^{-iN\tau A_N}V_0\) has the prescribed determinant. Choose \(M'_N\) from the dense open algebraic class just proved with \(\|M'_N-M_0\|\le N^{-20}\). The comparator \(V_N(\tau)\) then differs from \(V_0\) by \(\le N^{-20}\). At the pin, \(|\operatorname{tr}_N V_N(\tau)^h|\le hN^{-20}\); the stochastic compression of the adjoint powers changes by at most \(2hN^{-20}\), and individual entry moduli by at most \(hN^{-20}\). Eigenprojectors of these simple, well separated clock roots differ by \(O(N^{-19})\), e.g. use Riesz circles of radius \(c/N\) and the resolvent identity. This proves the claimed pin overlap and stochastic bounds (with slack in the displayed exponent).

Write \(s=N(t-\tau)\). In the reference Floquet eigenbasis, \(V_N(t)=e^{isB}(\Lambda+E_*)\) with \(\|E_*\|\le N^{-20}\). For real \(|s|\le C\sqrt{\log N}/N\), the entrywise difference \(E=V_N(t)-\Lambda\) in this basis satisfies
\[
\max_{ij}|E_{ij}| \le |s|\max_{ij}|B_{ij}|+C s^2+N^{-20}
                  \le C\log N/N^{3/2}=:e_N .
\]
The remainder estimate follows by the exponential operator-norm Taylor remainder and bounded \(\|B\|\); no small-gap perturbation estimate was used.

For each reference clock root \(\lambda_j\) take the circle \(|z-\lambda_j|=N^{-5/4}\). It is disjoint from the other such circles, and
\[
\sum_k |z-\lambda_k|^{-1}\le C(N^{5/4}+N\log N)
\]
uniformly on it, because the other distances are at least \(c\,\min(|k-j|,N-|k-j|)/N\) after indexing roots in circular order. Thus the matrix sup row-sum norm \(\|E(zI-\Lambda)^{-1}\|_\infty\le e_N C(N^{5/4}+N\log N)=o(1)\). Along \(\Lambda+\sigma E\), \(0\le\sigma\le1\), no roots cross the contour by the Neumann inverse; the count inside remains exactly one. This proves simple spectra throughout the corridor and all unfolded angle errors \(O(N^{-1/4})\) from the same clock, since the true comparator at real \(t\) is unitary.

For a normalized eigenvector \(v\) of the comparator with eigenvalue \(\kappa\) in the disc about \(\lambda_j\), its equation on each \(k\ne j\) gives \(|v_k|\le e_N\|v\|_1/|\kappa-\lambda_k|\). Summing those coordinates,
\[
\sum_{k\ne j}|v_k|\le C e_N N\log N\,\|v\|_1
             =O(\log^2N/\sqrt N)\,\|v\|_1 .
\]
The coefficient tends to zero, so \(\|v\|_1\le(1+o(1))|v_j|\) and \(v\) differs from a phase times \(e_j\) in \(\ell^2\) by \(O(\log^2N/\sqrt N)\). Using \(B_{jj}=0\) and fixed \(\|B\|\), the expectation \(|\langle v,Bv\rangle|=O(\log^2 N/\sqrt N)\) uniformly. Exact ordinary eigenphase differentiation for the simple real unitary flow gives the unfolded velocity with the same scaling as TRACE-428:
\[
\frac{d x_j(t_N(u))}{du}=\frac{\sqrt{\log N}}{2\pi}\langle v,Bv\rangle=o(1)
\]
uniformly on the corridor. Also \(\|V_N(t)-V_0\|\le C\sqrt{\log N}/N\), so for \(h\le N^\alpha\) the power telescope shows \(\|P(h,t)-P(h,0)\|\le C h\sqrt{\log N}/N=o(1)\) and the individual amplitude errors obey the same bound. The asserted weak limit is the uniform translate of the clock because all unfolded differences from its nodes tend uniformly to zero. This is a comparator satisfying stronger global microscopic velocity and local tightness ceilings than the known native ones, not a proof of all the native geometric symbol estimates.

Finally, in TRACE-795's Bregman decomposition of the discriminant deficit \(D_N\), the rank-\(l\) forward distance of this near-clock is \(l+O(N^{-1/4})\) uniformly. On that distance interval the curvature of \(f_N(x)=-\log(2\sin(\pi x/N))\) is at most \(C/\min(l,N-l)^2\). Its Bregman remainder is consequently at most \(CN^{-1/2}/\min(l,N-l)^2\). Summing all ranks and nodes gives \(D_N/N=O(N^{-1/2})\), and TRACE-795 then gives the same order upper bound on the canonical squared-tent energy. Thus even a *vanishing* normalized discriminant deficit, much stronger than the DLR energy hypothesis, does not remove this obstruction.

## 4. Explicit bounded circular-resampling witness

Take \(I=(0,1/2)\). The reference uniform-origin clock has the same local law \(\mathbb Z-s\) at every sufficiently large \(N\). Choose \(g,J,K\) as in the statement and \(g_1(y)=g(y-1)\). Define
\[
F=(F_g-F_{g_1})^2=F_{2g}+F_{2g_1}-2F_{g+g_1}.
\]
This is bounded and nonnegative. It vanishes identically on every translated exact clock by its period one, and uniformly tends to zero on the unfolded near-clock comparators just constructed, since the two compact Lipschitz marks change by only \(O(N^{-1/4})\) from the corresponding reference translates (local counts are uniformly bounded).

Under the uniform origin, the probability of the reference clock having its single \(I\)-label \(x\) in \(J\) is \(|J|\). On these origins near-clock perturbations have exactly one actual \(I\)-label for large \(N\) (choose \(J\) closed in \(I\)). The reference circular determinant-resampler, conditional on that label \(x\) and its full exterior, has density for the new label \(y\in I\) proportional to
\[
|P_{\rm out}(e(y/N))|^2
=\left|\frac{e(y-x)-1}{e(y/N)-e(x/N)}\right|^2
=\left(\frac{\sin\pi(y-x)}{\sin(\pi(y-x)/N)}\right)^2 .
\]
The formula follows by factoring the exact clock polynomial \(z^N-e(x)\); the removable value at \(y=x\) is \(N^2\). For \(|y-x|\le1/2\), the sine inequalities \(2|t|\le|\sin\pi t|\le\pi|t|\) give the unsquared ratio between \(2N/\pi\) and \(\pi N/2\). Consequently its normalized density is at least \(32/\pi^4\) on the whole half-unit interval.

That uniform lower bound persists up to a factor \(1+o(1)\) for every one-label resampling of the near-clock on the selected origins. Indeed the outside labels match by perturbations of unfolded size \(O(N^{-1/4})\). The outside clock label at relative integer rank \(l\ne0\bmod N\) is at circular distance at least \(c\min(|l|,N-|l|)\) from every \(y\in I\), also after these small perturbations. The derivative of the logarithmic chord with respect to the displaced coordinate is \((\pi/N)\cot(\pi(u-y)/N)\) and has modulus at most \(C/\min(|l|,N-|l|)\) along each displacement. Summing this derivative bound over the outside labels gives a uniform log-density ratio error \(O(N^{-1/4}\log N)=o(1)\), before normalization. The normalized densities are therefore within \(e^{o(1)}\) factors. In particular use half the reference lower bound for all sufficiently large \(N\).

On these same origins the outside \(g_1\)-mark retains at least \(1-o(1)\) at the successor of the reference \(x\), while taking the resampled \(y\in K\) makes the inside \(g\)-mark zero. Hence the conditional expectation of \(F\) after full circular resampling, averaged over this set of origins and over \(y\in K\), is at least a fixed positive constant \(c_0\), for instance any constant strictly below \((16/\pi^4)|J||K|(1-e^{-1})^2\). Since the original \(P_{N,t}F=o(1)\), the bounded residual for the Laplace combination is at most \(-c_0+o(1)\). The residual for \(F_{2g_1}\) is exactly zero because it depends only on the preserved exterior (periodic copies are outside the compact supports for large \(N\)). Thus this residual equals \(R_{N,t}(2g)-2R_{N,t}(g+g_1)\), giving the claimed uniformly positive maximum of these two fixed Laplace residuals. This is a direct quantitative computation for the finite polynomial resampler, despite arbitrarily good algebraic independence and energy bounds.

**Scientific boundary.** The conclusion is an obstruction to deducing DLR from only these spectral and flow properties, not from all existing native estimates. It keeps the actual generator in the exact parameter flow and the determinant and qualitative phase arithmetic, but deliberately replaces the exact bare middle \(M_N\). A proof using the literal metaplectic covariance, exact chronology of its noncommutative kick factors, native pressure prefix values or additional comparable structure is not excluded. No actual literal limit or DLR inequality is proved. No external field-energy theorem is needed for this explicit witness.
