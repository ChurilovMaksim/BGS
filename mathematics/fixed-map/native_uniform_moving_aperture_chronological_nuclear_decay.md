# Uniform nuclear decay along arbitrary moving local quantum itinerary words

Inherit the literal native map and finite physical unitary, ordinary-half convention and exact one-step plane/comb intertwining, the true local chronological Hilbert--Schmidt proof, the mixed-endpoint trace-norm proof and its second-order long-duration refinement. Fix once a nonnegative smooth aperture shape supported in a sufficiently small Euclidean box of the torus, bounded by one; its translates \(\chi_j\) may be centered at **arbitrary** torus points, independently at every date. More generally the shapes may come from any fixed finite family with the same small support diameter and uniform fixed derivative bounds. Let \(A_j=\mathcal A_N(\chi_j)\) be the actual coherent effects, and let
\[
        K_{[0,n]}=A_n U_N A_{n-1}\cdots U_N A_0,
            \qquad \Lambda_*=5.5,\qquad q_*=\Lambda_*^{-1/2}.
\]
All norms below are the true finite matrix norms; centers and itinerary words need not be periodic or drawn from a probability distribution.

**Theorem.** For any fixed \(C_0<\infty\), uniformly for every word of translated apertures as above and integers \(n\) in the window
\[
              \lceil\log_{\Lambda_*}N\rceil+b\le n+1\le C_0\log N
\]
with fixed integer \(b\),
\[
 \|K_{[0,n]}\|_1\le C\left[\sqrt N\,\Lambda_*^{-n/2}
               +(1+n)^B q_*^n+\frac{1+n}{N^2}\right].      \tag{1}
\]
The constants are independent of every center and word. In this fixed logarithmic window the middle term is absorbed by the first for large \(N\). Thus the nuclear bound valid at a single fixed point extends to arbitrary moving local itineraries, with the uniform lower expanding factor instead of the point-specific Lyapunov multiplier. It includes words for which the marked classical path does not exist. This result is an actual quantum estimate, not the assertion that a particular sharp marked primitive coefficient equals its quantum trace.

## 1. Single lift at each date, including physically impossible words

Choose the aperture diameter so small that the lift of any source support box under one actual plane-map step has diameter less than \(1/10\), and each target box also has diameter less than \(1/10\). Therefore the lifted image can intersect at most one integer translate of a target support box. If such a translate exists, recenter the actual plane propagator at that date by the integer Weyl taking the target copy to the chosen local representative; if none exists, any representative can be chosen and the principal graph amplitude at that next marked date is identically zero. These integer recenterings induce only unit scalars on the exact odd zero-character comb, never fractional translations of the original finite sample lattice. Affine terms in the plane generating phase do not change its second or higher derivatives or the global horizontal graph cone. The periodic symbol agrees with its compact local copy wherever the marked graph amplitude or its local differential corrections can be nonzero. Even for a support touching the chosen torus seam a local lifted box is used, not a cut through its support.

The global horizontal graph proof of the earlier HS theorem does not use a fixed-point assumption: the actual map is uniformly close to the bare inverse cat, the graph slope remains in \([-1,0]\), after one step lies in \([-.73,-.65]\), and the position derivative after that first step is at least \(2.99+3.99(.65)>5.5\). All fixed graph and inverse-map derivatives are uniformly bounded by the same recurrence. Integer recentering at each date preserves these properties; all local support representatives can be taken in a fixed bounded enlargement of the fundamental square. The actual one-step spatial amplitude bounds, exact sampled Fourier calculus and stationary-phase remainder bounds therefore hold uniformly in the chosen moving representatives. In particular every finite-order WKB amplitude coefficient at date \(j\) is supported on graph points whose orbit visits each of the support closures up through date \(j\): leading multiplication and evaluation preserve this support, and a differential operator cannot enlarge the support of a smooth coefficient. The combined stationary-phase and aperture corrections retain both the old support transported by the graph and the new symbol support closure. If no true orbit visits all support closures, every terminal coefficient in the following finite expansion is zero. In that case the sampled remainder alone proves (1).

Hence for the remaining leading-kernel discussion choose any true reference orbit \(x_j^*=F^j x_0^*\) visiting all the support closures, with the uniquely consistent integer recenterings just described. It need not pass through the centers or lie in their plateaux. All other feasible paths use the same deck transitions, since these are unique for each pair of support boxes.

## 2. Uniform complex mixed-boundary trajectory around a moving reference

Use the single fixed bare linear eigenframe of \(L\), with expanding multiplier \(\lambda_b=3+\sqrt8\). Write the displacement from the reference at date \(j\) in these coordinates as \(z_j=(u_j,s_j)\). The true local map equation becomes
\[
     z_{j+1}=D_b z_j+f_j(z_j),\qquad D_b=\operatorname{diag}(\lambda_b,\lambda_b^{-1}),
     \quad f_j(0)=0.                                      \tag{2}
\]
All \(f_j\) are holomorphic on one fixed small complex neighborhood and \(\|Df_j\|\) is uniformly tiny there: subtract the bare affine map from the actual analytic kick followed by bare step, then subtract its value at the real reference point. The derivative perturbation remains \(O(\tau)\) on this fixed complex neighborhood, uniformly in the reference by periodicity. No nonlinear smooth linearization is required. The exact bare inverse and endpoint coefficients are fixed and have absolute margins; the literal tiny derivative perturbation is much smaller than the inverse bound below.

Prescribe initial physical momentum \(\eta\) near \(p_0^*\) and final physical position \(Q\) near \(q_n^*\). Their displacements impose exactly the linear mixed conditions in the earlier mixed-boundary proof, with the same fixed eigenframe coefficients, independent of the itinerary. Choose a fixed \(\lambda_b^{-1}<\theta<1\), e.g. \(\theta=1/2\), and set \(w_j=\theta^j+\theta^{n-j}\). The forced linear problem for (2) with \(f_j\) replaced by \(v_j\) has an inverse uniformly bounded in \(\max_j|z_j|/w_j\), by the two geometric Green sums of that proof. The two endpoint constants have uniformly bounded inverse (their off-diagonal entries are \(O(\lambda_b^{-n})\)). Since \(f_j(0)=0\), substituting \(v_j=f_j(z_j)\) is a contraction in this weighted norm: \(\sup_j\|Df_j\|\) times the fixed inverse norm is smaller than \(1/2\). For a fixed sufficiently small complex endpoint radius \(\delta_e\) this gives a unique holomorphic solution on the whole endpoint polydisk and
\[
              |z_j(Q,\eta)|\le C\delta_e w_j.                \tag{3}
\]
The aperture support diameter was chosen still smaller than this fixed endpoint radius. Thus the endpoint polydisk contains the full possible initial momentum and terminal position ranges of this itinerary, not only the feasible subset. On the real endpoints the unique mixed graph trajectory of the global horizontal cone is the solution just obtained; the strict monotone global position projection prevents a second solution on this lift. This also supplies a smooth extension through endpoints whose true mixed trajectory escapes some aperture support, where the corresponding leading product is simply zero.

## 3. Uniform derivative normalization relative to the reference horizontal expansion

Let \(P_n^*>0\) be the final physical position derivative with respect to the initial physical position, initial momentum fixed, along the reference trajectory. The global horizontal cone gives \(P_n^*\ge c\Lambda_*^n\) for all \(n\ge1\), with the first step absorbed in the fixed constant. Compare tangent slopes of the complex mixed trajectory to those along the reference. Both begin with slope zero; the ordinary slope update for the actual derivative matrix is the fractional linear map
\[
      s\longmapsto (F_{p,q}+F_{p,p}s)/(F_{q,q}+F_{q,p}s).
\]
On a fixed complex neighborhood of the compact real slope cone the denominator stays separated from zero (use the strict real lower bound above and reduce the fixed neighborhood), and its derivative in \(s\) is \(1/(F_{q,q}+F_{q,p}s)^2\), since the determinant is one. Choose a fixed contraction factor \(\vartheta<1\), valid in a small complex neighborhood of each real reference slope and along the short segment joining the two compared slopes. The dependence of the matrix on the displaced orbit is Lipschitz uniformly on the fixed complex strip. Induction, shrinking the endpoint radius if necessary, therefore gives
\[
 |s_{j+1}-s_{j+1}^*|\le\vartheta |s_j-s_j^*|+C|z_j|,
 \qquad\sum_{j=0}^{n}|s_j-s_j^*|\le C\sum_{j=0}^{n}|z_j|\le C\delta_e. \tag{4}
\]
This keeps the perturbed slope inside the prescribed complex neighborhood by the same inequality. Each ratio of the actual next horizontal derivative factor to the corresponding reference factor is \(1+e_j\), with \(|e_j|\le C(|z_j|+|s_j-s_j^*|)\). Their sum is bounded by \(C\delta_e\); take \(\delta_e\) so each is less than \(1/2\). Thus the products are uniformly comparable in modulus, also for the complex endpoints:
\[
          |\partial_Q q_0(Q,\eta)|\asymp (P_n^*)^{-1},
                    P_n^*\ge c\Lambda_*^n.                 \tag{5}
\]
The inverse derivative is legitimate because every complex horizontal factor is nonzero and the canonical mixed conditions give the inverse position map. On real endpoints it is positive. Since \(P_n^*\) is a fixed real constant for the chosen word/reference, Cauchy on a smaller endpoint polydisk gives bounded derivatives of every fixed order of \(P_n^*\partial_Q q_0\), and its positive real square root has the same bounds. All constants are uniform in the reference and the word.

The exact mixed generating phase \(S_n(Q,\eta)\) is the action critical value with the actual one-step generating functions and the integer recentering affine terms. The envelope identity gives \(\partial_\eta S_n=q_0\). Subtracting the two pure endpoint phases at \(q_n^*,p_0^*\) and integrating the mixed derivative as in the earlier fixed-point proof yields a residual phase \(R_n\) with
\[
                    \|R_n\|_{C^s}\le C_s(P_n^*)^{-1}.       \tag{6}
\]
In the window of (1), \(h^{-1}(P_n^*)^{-1}=O_b(1)\) for the actual plane \(h=(2\pi N)^{-1}\), so \(e^{iR_n/h}\) has uniformly bounded fixed derivatives.

## 4. Uniform joint amplitude: moving centers need no middle plateau

The principal amplitude is exactly the product of the actual aperture values on the mixed trajectory times the telescoped unitary half-density,
\[
       a_{n,0}(Q,\eta)=\left(\prod_{j=0}^n\chi_j(x_j^*+z_j)\right)
                          \sqrt{\partial_Q q_0(Q,\eta)},     \tag{7}
\]
up to the common unit phase. For moving supports the factors in the middle need not be equal to one. However (3) and Cauchy on a fixed smaller complex endpoint polydisk show that every positive-order endpoint derivative of \(z_j\), of any fixed order \(s\), is bounded by \(C_s w_j\). The derivatives of every local aperture shape are uniform, so each positive-order endpoint derivative of \(\chi_j(x_j^*+z_j)\) is also at most \(C_s w_j\), by the chain rule (all powers \(w_j^k\) are bounded by fixed constants times \(w_j\)). The undifferentiated real factor is at most one. For a fixed total derivative order, distribute it among the factors in (7). The sum of products of differentiated-factor bounds is at most a fixed constant times \((1+\sum_j w_j)^s\), which is bounded independently of duration. This proves uniform fixed joint derivatives of the product even for words whose reference touches aperture boundaries or does not hit a plateau. Combining with (5),
\[
                      \|(P_n^*)^{1/2}a_{n,0}\|_{C^s}\le C_s.  \tag{8}
\]
Use fixed smooth endpoint cutoffs covering the initial momentum and final position projections of the word, inside the smaller polydisk. The amplitude already vanishes outside these projections. Their centers may move but their derivative bounds do not. Periodize the resulting compact endpoint symbol times \(e^{iR_n/h}\) in the original physical coordinates; (6),(8) imply uniformly absolutely summable ordinary two-coordinate Fourier coefficients, by fixed-order integration by parts.

In the finite momentum-input and position-output bases the leading sampled matrix has entries \(N^{-1/2}a_{n,0}(q_i,\eta_j)e^{iS_n(q_i,\eta_j)/h}\). Remove the two endpoint phases by unitary row and column factors, and use the separated Fourier expansion just described. Each separated character matrix has sole singular value \(N\); sampling uses the exact original finite lattice, with integer lifts only. Thus the nuclear norm of this leading matrix is at most
\[
                              C\sqrt N(P_n^*)^{-1/2}
                              \le C\sqrt N\Lambda_*^{-n/2}.  \tag{9}
\]

## 5. Actual sampled correction and remainder uniformly in words

Apply the second-order fixed-symbol coherent expansion and two-order exact local WKB recurrence of the audited long-duration theorem at each moving date, with the actual finite effects and unitary used to telescope errors. Every step has the same uniform graph derivative bounds from §1, uniformly bounded one-step exact real-\(h\) amplitude coefficients and stationary Hessian separated from zero. The compact input support and bounded lifted momentum also give uniform summable far-position integration-by-parts tails as in the HS proof; local representatives are in a fixed bounded enlargement of the fundamental domain. The local periodized pseudo-differential action uses the actual full smooth Fourier moments, uniform for translated symbols. Thus the finite vector remainder at each step is \(O(h^3)\) in normalized \(\ell^2\) after retaining coefficients through order two. No growth of a prior error is incurred, since the actual aperture effects and unitary are contractions. The coefficient transports and correction differential operators have the same uniform estimates in output position as before. After the first date, their principal transport coefficient has sup norm at most \(q_*\), while all fixed derivative norms are uniformly bounded. The iterated principal transport product estimate and fixed number of correction insertions therefore give
\[
                     \|a_{n,j}\|_\infty\le C(1+n)^B q_*^n,
                                    \quad j=1,2.          \tag{10}
\]
The first step's constant is absorbed. This argument only uses uniform output-position amplitude derivatives and fixed-order differential corrections; a joint derivative of the correction kernels is not needed. It also proves the terminal support-closure assertion of §1 at all retained orders.

The sampled order-\(j\) matrix has each of its \(N\) actual momentum columns of norm at most \(C h^j(1+n)^B q_*^n\). Consequently its trace norm is at most \(N\) times this column bound, by two Hilbert--Schmidt/Cauchy--Schwarz inequalities, giving \(C(1+n)^B q_*^n\) for the sum over \(j=1,2\). The total true finite remainder has columns bounded by \(C(1+n)h^3\), hence trace norm at most \(C(1+n)/N^2\). Combining (9),(10) proves (1), uniformly even for impossible words (then all leading and correction terms are zero). No long-time stationary phase over an exponential number of winding branches was used: localization was applied at each exact sampled finite step and the only joint estimates concern the single mixed endpoint kernel of the retained local path.

This provides the stronger uniform nuclear input for time-dependent marked-transfer deletion of low-complexity families of moving orbit tubes. Such an application must still count compatible word unions and overcome their entropy; it is not supplied by the single-word statement alone. No sharp orbit-pattern indicator, arbitrary-entropy language, or complete deterministic BGS conclusion is asserted.
