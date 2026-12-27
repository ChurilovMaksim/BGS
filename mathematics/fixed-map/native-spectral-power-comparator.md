# Arbitrarily precise near-native spectral powers with incompatible canonical energies and exactly the same spectral field

**Companion to BGS-TRACE-1776.** Independent nonnative spectral-power comparator; actual spectral field retained, prescribed chronology not retained.

**Structural obstruction, not a BGS counterexample.** The two perturbed one-step matrices below are actual positive *powers* of the original fixed-coupling matrix, times algebraic scalars. They are not the prescribed one-step chronology of the literal generator. This distinction matters: the new full symmetric secular monodromy and exact multiplicative independence determine strong algebraic properties but not quantitative canonical energy.

Set \(N=41^n\), \(U=U_N=e^{iN10^{-80}A_N}M_N\), \(T=5N/41\), \(q_m(X)=N^{-1}\operatorname{Tr}X^m\) and
\[
 {\cal V}_N(X)=\sum_{m\ge1} w(m/N)|q_m(X)|^2,\qquad
 w(t)=16(1-4|t-3/2|)_+^2 .
\]
Use the literal projective phase independence TRACE-1005, and the newly proved full native secular \(S_N\) monodromy. Let \(Q_N\ge1\) be *any* arithmetic stride, \(H_N=O(\log N)\) any positive short clock horizon, and \(B_N\ge1\) any finite sequence of prescribed maximum rare multipliers (no uniform upper restriction). Then there exist positive integers \(k_N^\pm\equiv1\bmod Q_N\) and algebraic unit-modulus scalars \(\xi_N^\pm\) such that
\[
                  W_N^\pm=\xi_N^\pm U_N^{\,k_N^\pm}
\tag{1}
\]
satisfy all the following:

1. \(\det W_N^\pm=\det U_N\), \(\|W_N^\pm-U_N\|_{\rm op}=O(\log N/N)\); their eigenspaces and commutant are **exactly** the original ones. Both have simple all-power spectra.
2. Both have the **same actual secular splitting field** as \(U_N\) over the joint algebraic exponential frequency field, not just an abstract isomorphic Galois group. The analytic spectral-polynomial families \(W_N^\pm(s)=\xi_N^\pm U_N(s)^{k_N^\pm}\) retain full \(S_N\) secular monodromy; their charge-pattern irreducibility, individual projective independence, relative independence to every other *unchanged* combined native boundary/Galois family, and cross-level projective independence are exact. These claims do not assert independence between \(W_N^\pm\) and their own source \(U_N\).
3. Their entire actual short trace prefix agrees to \(o(1)\) **in unnormalized trace**:
\[
         \max_{|m|\le H_N}|\operatorname{Tr}(W_N^\pm)^m-\operatorname{Tr}U_N^m|=o(1).
\tag{2}
\]
Thus leading fixed-time semiclassical and short mixed word information persists under the same operator-norm telescoping used in TRACE-1347. 
4. The two complete original weighted canonical energies have incompatible outcomes:
\[
                    {\cal V}_N(W_N^-)\longrightarrow 8/3,
           \qquad {\cal V}_N(W_N^+)\ \ge c\,\log N\longrightarrow+\infty .
\tag{3}
\]
Moreover \(W_N^+\) can approximate the entire specified finite family of actual folded propagators \(U_N^{jT}\), \(|j|\le B_N\), to *arbitrarily prescribed positive operator-norm accuracy*, even if \(B_N\) grows extremely fast. This last assertion is numerical proximity, not exact equality of any nontrivial rare power.

There is also a fixed-gap variant of \(W_N^+\) at operator distance \(O(1/N)\), with \(\liminf {\cal V}_N\ge35648/1681>21.2\), by the simpler prior TRACE-1347 rounded target. It need not preserve the stronger divergent-comparator short-prefix/folded data.

## 1. Two inherited spectral targets, with determinant and prefix

The main novelty is the lift to actual **spectral powers in the exact original splitting field**, not the previous eigenangle target constructions.

**High target.** Choose \(L=41^{\lfloor\log_{41}\log N\rfloor}\asymp\log N\) for all sufficiently large n, so \(L\mid T\) and \(L\log N=o(\sqrt N)\). By [TRACE-1089 §§1–4](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/exact_native_pell_lift_barrier_and_intertwiner.md), there is a determinant-preserving same-eigenbasis root reassignment \(V_+\) with
\[
 V_+^T=U^T,\quad
 \|V_+-U\|_{\rm op}=O(L/N),\quad
 \max_{1\le m\le H_N}|q_m(V_+)-q_m(U)|=O(H_N^2L^2/N^2),\quad
 {\cal V}_N(V_+)\ge cL .
\tag{4}
\]
These are the source's stronger balanced short-prefix rounding estimates, not the unconstrained nearest-root estimate. For clarity, its weighted divergence uses the retained actual unfolded folded angles \(T\theta_j=2\pi h_j+\phi_j\) in radians. All but one reassigned tooth lie at multiples of L, so at actual integer clocks \(m=kT/L\),
\[
 q_m(V_+)=\int e^{i(k/L)\phi}\,d\mu_N(\phi)+O(1/N),\quad
 \mu_N=N^{-1}\sum_j\delta_{\phi_j},\quad \phi_j\in[0,2\pi].
\]
The complete nonnegative canonical sum dominates these selected clocks. Their weighted Riemann sum is L times
\(\int w((5/41)x)|\widehat\mu_N(x)|^2dx+O(1+L/N)\) with a uniform lower bound on the integral: compactness of probability measures on \([0,2\pi]\), continuity under weak convergence, and the identity theorem for their entire characteristic functions forbid vanishing throughout the nonempty canonical support while \(\widehat\mu_N(0)=1\). This is the exact source's robust weighted argument, independent of the actual folded traces' signs or sizes. Since \(H_N,L=O(\log N)\), the unnormalized prefix difference in (4) is \(O(H_N^2 L^2/N)=o(1)\).

**Low target.** [TRACE-1347](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/native_two_way_canonical_spectral_jitter_rounding_obstruction.md) proves the same-eigenbasis deterministic \(O(\log N/N)\) jitter target with canonical energy tending to \(8/3\), by independent Gaussian phase perturbations. Here we retain two more properties needed for the paired comparison: exact determinant and the unnormalized logarithmic short prefix.

In that proof the raw independent real Gaussian shifts \(\delta_j\) of the actual radian angles have variance \(\sigma_N^2/N^2\), \(\sigma_N^2=C\log N\), for large fixed C. The source establishes \(\max_j|\delta_j|=O(\log N/N)\) with probability tending to one and canonical concentration at \(8/3\). Briefly
\[
 E\,|\operatorname{Tr}U_\delta^m|^2
  =N+e^{-\sigma_N^2(m/N)^2}(|\operatorname{Tr}U^m|^2-N);
\]
disjoint ordered gap terms have covariance zero, one-label overlaps are exponentially suppressed in \(\sigma_N^2\) by their two unique labels at clock magnitudes \(m,n\asymp N\), and the identical/reversed overlaps yield the \(O(1/\sigma_N)\) clock-sum variance bound in the source. Subtract the common sample mean \(\bar\delta=N^{-1}\sum_j\delta_j\) from all shifts. This restores the determinant exactly, does not change any trace intensity, and at most doubles the angle displacement. Let \(V_-\) have these centered shifted phases. If \(S_m=\sum_j(\lambda_j^m-q_m(U))\delta_j\), then \(E|S_m|^2\le C\sigma_N^2/N\) by independence and the unit-modulus coefficients. Taylor's inequality for real phases gives
\[
 |\operatorname{Tr}V_-^m-\operatorname{Tr}U^m|
     \le |m|\,|S_m|+\tfrac12 m^2\sum_j(\delta_j-\bar\delta)^2 .
\]
The centered sum of squares is at most \(\sum\delta_j^2\), whose second moment is \(O(\sigma_N^4/N^2)\). Hence
\[
 E\max_{1\le m\le H_N}
 |\operatorname{Tr}V_-^m-\operatorname{Tr}U^m|^2
 \le C\big(H_N^3\sigma_N^2/N+H_N^4\sigma_N^4/N^2\big)=o(1).
\tag{5}
\]
There are simultaneous deterministic realizations with exact determinant, \(O(\log N/N)\) op displacement, the short-prefix property and \({\cal V}_N(V_-)\to8/3\), by the high-probability source properties and (5). Negative clocks follow by conjugation. No assumption on the actual literal canonical energy was used for the target construction.

## 2. Approximate any same-basis, same-determinant target by algebraic scalar multiples of genuine powers

Fix a dimension, let a target V have eigenvalues \(\nu_j\) in the original eigenbasis and determinant \(\det V=\det U\), and prescribe a positive tolerance \(\epsilon<1\). TRACE-1005 states that no nonconstant integer charge product of the original eigenvalues is algebraic. In particular \((\lambda_j/\lambda_N)_{j<N}\) has a dense orbit on the full projective torus, even when restricted to the positive progression \(k=1+Q_N\ell\), \(\ell\ge0\). This follows by the character criterion: a nonzero character raised to \(Q_N\) cannot be one. Equivalently its Cesàro character averages vanish. The progression has infinitely many points in any nonempty open box.

Choose such a positive k so that
\[
             \max_{j<N}\left|
               (\lambda_j/\lambda_N)^k-\nu_j/\nu_N\right|<\epsilon.
\]
Let \(\alpha_0=\nu_N/\lambda_N^k\). Then every ratio \(\alpha_0\lambda_j^k/\nu_j=e^{it_j}\) has a principal argument \(|t_j|\le(\pi/2)\epsilon\). Set
\[
                  \xi=\alpha_0\exp(-iN^{-1}\sum_j t_j).
\tag{6}
\]
Its modulus is one, and multiplying those N ratios shows
\(\xi^N\det U^k=\det V=\det U\). The original centered kick gives the algebraic determinant \(\det U=\det M_N\); hence \(\xi^N=(\det U)^{1-k}\) is algebraic and **\(\xi\) is algebraic**, even though \(\alpha_0\) or the targets' phases need not be. By the argument bound
\[
                    \|\xi U^k-V\|_{\rm op}\le (1+\pi/2)\epsilon<3\epsilon .
\tag{7}
\]
Thus approximate both \(V_-\) and \(V_+\) by (1), with a tolerance as small as necessary. This step uses no explicit or reasonable clock bound on k: a Roy-type effective discrepancy could provide an enormous one, but the comparator needs only exact density.

For any signed integer m, unitary telescoping gives \(\|(W^\pm)^m-V_\pm^m\|\le3|m|\epsilon\). Hence choose the tolerance (depending on N) so \(3T B_N\epsilon\) is below the prescribed rare-power accuracy, and also \(N^2\epsilon=o(1)\), \(NH_N\epsilon=o(1)\). Then (2) follows from (4)–(5); the whole weighted energy changes by at most
\[
 \left|{\cal V}_N(W^\pm)-{\cal V}_N(V_\pm)\right|
 \le 6\epsilon\sum_m |m|w(m/N)=O(N^2\epsilon)=o(1)
\tag{8}
\]
because the normalized traces have modulus at most one. This proves (3). The op-distance and determinant assertions follow from (6)–(7) and the target properties. The desired rare approximation follows from \(V_+^{jT}=U^{jT}\). It cannot be made into equality for a nontrivial positive power k with these phase relations: equality of \(W^T\) and \(U^T\) would make every \((\lambda_i/\lambda_j)^{(k-1)T}=1\), impossible for \(k\ne1\).

## 3. Exact algebraic data retained, and what is deliberately not retained

On the original (or joint) phase torus, let \(K=\overline{\mathbb Q}(X_1,\ldots,X_r)\) and let \(L/K\) be the actual Floquet secular splitting field, of group \(S_N\) by native-full-symmetric-wall.md. The new family \(W(X)=\xi{\cal U}(X)^k\) has Laurent-polynomial entries over \(K\), because k is a positive integer and \(\xi\) algebraic. Its \(N\) roots are exactly \(\xi\lambda_i(X)^k\). These are all distinct: any equality would imply a root-of-unity relation of two distinct original eigenvalues, contradicted by evaluating at the actual nonzero algebraic pin. The action of \(S_N=\operatorname{Gal}(L/K)\) on these powered roots is faithful: fixing each one forces each label fixed because the roots are distinct. Hence their splitting subfield of L has trivial fixing subgroup and is **exactly L**, preserving the full actual group and every permuted charge-orbit degree. This statement remains true at the physical algebraic pin under the frequency-field specialization isomorphism. It is not merely the assertion that generic synthetic simple phases have a large field.

Every integer product of new physical eigenvalues is
\(\xi^{\sum u_i}\prod_j\lambda_j^{ku_j}\). Since \(\xi\) is algebraic and k nonzero, a nonconstant charge remains nonconstant; all exact projective independence and full all-power simplicity persist. The same argument applies to the complete-relative-phase-independence theorem against any other *unchanged* combined alternative (replace its original charge by \(ku\)), and TRACE-1474's cross-level joint independence (multiply each level's charge by its own positive k). This also preserves the corresponding exact late orbit laws. Furthermore every eigenspace and commuting observable is exactly the original one, and any fixed bounded operator word with changed U factors differs by at most its number of such factors times \(O(\log N/N)\): telescoping gives preservation of the previously stated qualitative fixed-time and logarithmic-time semiclassical laws.

These spectral powers are deterministic integer-time functions of the **actual** fixed matrix, but they are not the original one-step operators. In particular \(W(s)=\xi U(s)^k\) is not asserted to factor for all s as \(e^{is A_N}M'\) with a fixed algebraic bare \(M'\). The exact one-step generator/chronology, physical winding and long evolution controls remain essential possible distinctions. No native full-deck equalities at fixed positive coupling are inferred for W. The only new structural statement is that even the *exact shared spectral field, full \(S_N\), all exact projective and relative phase arithmetic, eigenvectors, determinant, near-native short data, and arbitrarily precise finite folded readouts*, at operator scale \(O(\log N/N)\), are insufficient to determine the high-band canonical statistic. The target constructions TRACE-1089 and TRACE-1347 already proved nonnative spectral perturbation obstructions; replacing their targets by true spectral powers within the identical full symmetric splitting field is the stronger exact arithmetic aspect here. It cannot be used to infer either (3) for the prescribed physical one-step pin itself.
