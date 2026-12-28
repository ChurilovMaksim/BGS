# Exact generator-diagonal phase Brownian dynamics and a weighted Dyson integration-by-parts bridge

**Registry:** BGS-TRACE-1963. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Scope.** This is an exact finite-dimensional mechanism for the actual native generator-diagonal phase family, with a precise comparison criterion to circular Dyson integration by parts. It identifies the unresolved **two-eigenvector intensity Gram matrix** and the score term of a weak-law-transferable small phase ensemble. It does not assert a Brownian phase model for the literal fixed map, noncollision for all times, a DLR characterization from the resulting identity, or a proof of spectral universality. The scalar native parameter transport and high-rank diagonal weak-phase stability are previous inputs; the exact weighted spectral phase-family formula and its local comparison/score budget are the present subject.

Keep the exact literal \(U_N=e^{iN\tau A_N}M_N\), \(\tau=10^{-80}\), in its fixed exact generator eigenbasis. The genuine phase family of TRACE1450 is
\[
             U(d)=\operatorname{diag}(e^{id_1},\ldots,e^{id_N})U_N,
                                 \qquad d\in(\mathbb R/2\pi\mathbb Z)^N .
\]
Changing d retains the actual one-step modulus matrix and its centered singular gap, and its exterior Schur scattering is exactly \(\Omega_d S_0\) in the same basis (TRACE1450), \(\Omega_d(i,j)=e^{i(d_i-d_j)}\) for i≠j. None of these exact identities are replaced by a random unitary approximation.

At a phase with simple Floquet spectrum, use local real angular lifts \(\theta_a\) of its eigenvalues \(z_a=e^{i\theta_a}\) and orthonormal eigenvectors \(\psi_a\) in that generator basis. Put
\[
    p_{ia}=|\psi_a(i)|^2,\qquad
    C_{ab}=\sum_i p_{ia}p_{ib}.
                                                               \tag{1}
\]
The p matrix is doubly stochastic and real, and \(C=p^{\mathsf T}p\) is real symmetric positive semidefinite and doubly stochastic. It is the eigenvector intensity Gram in the generator basis, **not** the native one-step stochastic transition matrix \((|U_N(i,j)|^2)\).

The conclusions are:

* For independent standard real Brownian generator phases \(d_i(s)\) (modulo \(2\pi\)), started at a simple phase and stopped at collisions, the actual angular dynamics are
\[
 \begin{split}
 d\theta_a&=\sum_i p_{ia}\,dB_i+
      \frac12\sum_{b\ne a}C_{ab}\cot\frac{\theta_a-\theta_b}{2}\,ds,\\
 d[\theta_a,\theta_b]_s&=C_{ab}\,ds. 
 \end{split}                                                     \tag{2}
\]
After removing the common scalar angular Brownian motion \(N^{-1}\sum_i B_i\), the covariance is \(C-\boldsymbol1\boldsymbol1^{\mathsf T}/N\). Formula (2) is not interpreted at angular collisions.

* For any smooth periodic permutation-equivariant angular vector field \(F=(F_a)\), define on simple spectra the weighted Dyson divergence
\[
 {\cal R}_C(F)=
       \sum_{a,b} C_{ab}\partial_bF_a
       +\sum_{a<b} C_{ab}\cot\frac{\theta_a-\theta_b}{2}(F_a-F_b).
                                                               \tag{3}
\]
Suppose the phase family contains at least one simple phase, as the maintained literal spectrum does in TRACE1419 (the local identity itself does not need this global assumption). For any normalized C^1 nonnegative phase density \(\rho\) on the phase torus, (3) obeys the **justified integrated identity**
\[
 {\mathbb E}_\rho {\cal R}_C(F)
        =-{\mathbb E}_\rho\sum_i J_i\,s_i,\qquad
      J_i=\sum_a p_{ia}F_a,\quad
      s_i=\partial_{d_i}\log\rho .                              \tag{4}
\]
The right hand side is equivalently \(-\int\sum_i J_i\partial_i\rho\), with score defined only where \(\rho>0\). Uniform full phase density gives zero right hand side exactly. No identity for a point mass at the literal phase follows.

* Let \(C_*=(I+\boldsymbol1\boldsymbol1^{\mathsf T})/(N+1)\), the actual Haar expected Gram for a single orthonormal basis. If the vector field is common-rotation invariant, define the usual circular \(\beta=2\) divergence
\[
 {\cal R}_{\rm circ}(F)=\sum_a\partial_aF_a+
      \sum_{a<b}\cot\frac{\theta_a-\theta_b}{2}(F_a-F_b).
\]
Then \({\cal R}_{C_*}(F)={\cal R}_{\rm circ}(F)/(N+1)\). Hence
\[
 \left|{\mathbb E}_\rho\, \frac{{\cal R}_{\rm circ}(F)}{N+1}\right|
 \le
 \left|{\mathbb E}_\rho\sum_i J_i s_i\right|+
              {\mathbb E}_\rho{\cal E}_C(F),                   \tag{5}
\]
where the explicit nonnegative error is
\[
 {\cal E}_C(F)=
    \sum_{a,b}|C_{ab}-(C_*)_{ab}|\,|\partial_b F_a|
    +\sum_{a<b}|C_{ab}-(N+1)^{-1}|
          \left|\cot\frac{\theta_a-\theta_b}{2}\right|\,|F_a-F_b|.
                                                               \tag{6}
\]
In §4 we state precise microscopic tests and the local weighted overlap rate needed for this comparison. In §5 we bound the score of a phase ensemble **inside the previous diffuse weak-transfer regime**, identifying a further rate which is not established by that regime.

## 1. Exact differentiation and stopped Brownian equations

Let \(E_i=|i\rangle\langle i|\) in the fixed generator basis. The exact coordinate derivatives are \(\partial_i U=iE_iU\). At a simple eigenvalue, differentiate \(U\psi_a=z_a\psi_a\). The expectation against \(\psi_a\) gives
\[
                         \partial_i\theta_a=p_{ia}.
\]
The off-diagonal eigenvector derivative against \(\psi_b\), \(b\ne a\), is
\[
 \langle\psi_b,\partial_i\psi_a\rangle
           = \frac{i z_a}{z_a-z_b}\langle\psi_b,E_i\psi_a\rangle .
                                                               \tag{7}
\]
The component along \(\psi_a\) itself is a pure imaginary gauge and does not change expectations of Hermitian observables. Taking the derivative of \(p_{ia}=\langle\psi_a,E_i\psi_a\rangle\) therefore gives
\[
 \partial_i^2\theta_a=\partial_i p_{ia}
          =\sum_{b\ne a}|\langle\psi_b,E_i\psi_a\rangle|^2
                         \cot\frac{\theta_a-\theta_b}{2}.
\]
Indeed \(2\operatorname{Re}(i z_a/(z_a-z_b))=\cot((\theta_a-\theta_b)/2)\), and \( |\langle\psi_b,E_i\psi_a\rangle|^2=p_{ia}p_{ib}\) by the rank-one coordinate projection. Summing over i yields the drift coefficient. The phase-torus Brownian generator is \(\frac12\sum_i\partial_i^2\), so finite-dimensional Itô on every local simple spectral chart proves (2) up to its exit, and continuation proves it until the first collision. The circle lift seams are immaterial; choose local angular cut and continue lifts. Covariance is the direct gradient product \(\sum_i\partial_i\theta_a\partial_i\theta_b\). Summing the drift over a cancels each pair by symmetry of C and oddness of the cotangent. Also \(\sum_a p_{ia}=1\), so the common mean angular increment is \(N^{-1}\sum_i dB_i\). Since C has row and column sums one, subtracting this common scalar yields the claimed centered covariance. The first-variation results at degeneracies in the prior diffuse-phase theorem use full compressed blocks, not (7); we do not claim collision avoidance or an SDE at multiple eigenvalues.

For a complex Haar-distributed orthonormal basis, a single row is invariant under coordinate phase rotations and two-coordinate unitary rotations. Write \(A={\mathbb E}|u_1|^4\), \(B={\mathbb E}|u_1|^2|u_2|^2\) for a uniform unit vector in \(\mathbb C^N\). Normalization gives \(NA+N(N-1)B=1\). Invariance under replacing \(u_1\) by \((u_1+u_2)/\sqrt2\), using coordinate phase symmetry to eliminate the unequal powers, gives \(A=(2A+4B)/4\). Thus \(A=2/[N(N+1)]\), \(B=1/[N(N+1)]\). Summing N rows yields \(C_*\) above. This identifies a reference expected Gram, not an independence assumption on the actual eigenvectors or an assertion that its matrix is pointwise exact even in Haar.

## 2. Justification of weighted integration by parts at possible degeneracies

On the open simple spectral set a smooth permutation-equivariant vector field satisfies the pointwise chain rule
\[
          \sum_i\partial_iJ_i
            =\sum_{a,b} C_{ab}\partial_bF_a
                 +\sum_a F_a\sum_i\partial_i p_{ia}
            ={\cal R}_C(F).
\]
The last equality uses the preceding exact Hessian formula and pair antisymmetry. This pointwise formula alone would not justify averaging across singular angular discriminants, so we verify the required regularity.

For a fixed finite N, take F periodic and smooth on the angular \(N\)-torus, equivariant under any permutation of the labels. Swapping two equal phases forces \(F_a=F_b\) in every coincident cluster. At a degenerate unitary, a nearby simple cluster sum \(\sum_{a\ {\rm in\ cluster}}p_{ia} F_a\) therefore converges to the common cluster value times the diagonal entry of its full spectral projection. The projection is continuous under a small isolating contour around that spectral cluster (when the cluster is the whole space take the identity). This defines \(J_i\) continuously across all possible collisions, independently of label permutations or intra-cluster eigenvectors.

We also have bounded derivatives at all simple phases for fixed N. By (7) for arbitrary \(E_j\),
\[
 \partial_j p_{ia}
     =2\operatorname{Re}\sum_{b\ne a}
        \frac{i z_a}{z_a-z_b}
        (E_i)_{ab}(E_j)_{ba}.
\]
The pair a,b contributions to \(\sum_a F_a\partial_jp_{ia}\) combine into a coefficient \(F_a-F_b\), since \(i z_b/(z_b-z_a)\) is the negative complex conjugate of \(i z_a/(z_a-z_b)\), and the matrix elements for reversed a,b are conjugated. By periodic permutation equivariance, \(|F_a-F_b|\le C_F\,|\theta_a-\theta_b|_{\rm circ}\): swap the two angles and use the smooth field's Lipschitz bound in the torus metric. Their eigenvalue chord is at least \(2|\theta_a-\theta_b|_{\rm circ}/\pi\) for circular distance ≤π. Thus each combined pair term is bounded, including close to degeneracy. All derivatives hitting F itself are bounded by its smoothness and \(|p_{ia}|\le1\). The constants are allowed to depend on N and F here. This proves bounded \(\partial_j J_i\) on the whole simple set even near any collision. The cotangent pair product in (3) is bounded by the same cancellation (also explicit for local tests below).

The angular discriminant is a trigonometric polynomial in the phase coordinates, as the usual polynomial discriminant of the characteristic polynomial with matrix entries polynomial in \(e^{id_i}\). If some phase is simple, it is not identically zero. A nontrivial torus trigonometric polynomial has zero set of Haar measure zero; this follows by induction on the variable number from the finite one-variable root bound, separating its nonzero coefficient polynomial in the other variables. Thus on almost every line of a given phase coordinate the discriminant has finitely many zeros and is otherwise simple. On each such line, \(J_i\) is continuous and piecewise differentiable with bounded derivative, hence absolutely continuous on the period; its weak derivative is the above pointwise derivative almost everywhere. Ordinary one-variable periodic integration by parts against C^1 density, then Fubini, proves (4). This covers possible collision loci without asserting anything about Brownian hitting probabilities. Even without a global nonzero discriminant hypothesis, the pointwise formulas and integration by parts with densities supported inside simple charts remain valid with the appropriate support restrictions.

For comparison, integrating the ordinary circular divergence against density proportional to \(\prod_{a<b}|e^{i\theta_a}-e^{i\theta_b}|^2\) gives zero by ordinary torus integration by parts: its logarithmic derivative is \(\sum_{b\ne a}\cot((\theta_a-\theta_b)/2)\), while the density vanishes at collisions and the smooth periodic vector field gives no angular boundary term. This is the usual beta=2 circular log-derivative identity, not a proof that the actual phase ensemble obeys it. If F is rotation invariant then \(\sum_b\partial_b F_a=0\) for every a; substituting the reference Gram into (3) gives exactly the stated factor \(1/(N+1)\), and subtracting it from (4) proves (5)--(6).

## 3. What the actual high-rank diffusion says and does not say about C

At the literal simple unitary, the centered orthogonal commutant projection \(\mathcal C_N\) sends a centered generator-diagonal vector x into the Floquet-diagonal vector \(p^{\mathsf T}x\). Thus in ordinary Euclidean diagonal coordinates its compression \(P_N\mathcal C_N P_N\) is \(p p^{\mathsf T}-\boldsymbol1\boldsymbol1^{\mathsf T}/N\) on centered coordinates, whose trace equals
\[
      \operatorname{Tr}(P_N\mathcal C_N P_N)
          =\operatorname{Tr}(C-\boldsymbol1\boldsymbol1^{\mathsf T}/N).
\]
Here \(P_N\) is the centered generator-diagonal projection, not the stochastic matrix. The high-rank microscopic diffusion of TRACE1447/1450 gives only \(o(N)\) for this trace, since the stationary projector lies in each fixed microscopic arc around 1. It is consistent with the diagonal intensity sums both above or below the Haar scale, and does not imply \(C_{aa}=2/N+o(1/N)\), \(C_{ab}=1/N+o(1/N)\) locally or globally. For example, an exactly flat eigenvector basis (consider any unitary with Fourier eigenbasis and arbitrary simple eigenangles) has p entries \(1/N\), \(C=\boldsymbol1\boldsymbol1^{\mathsf T}/N\), centered covariance zero, and generically nonzero cotangent drift in (2). This example is not claimed to be the native model or to satisfy its stronger assumptions; it shows that even perfect eigenvector intensity equidistribution in a basis in the first-moment sense does not identify a beta=2 Brownian law. Actual pair-intensity fluctuation estimates, not merely the one-step stochastic gap, are necessary for the comparison argument (6).

## 4. Explicit microscopic vector fields and the remaining overlap criterion

Let \(f,\phi_1,\ldots,\phi_l\) be fixed real smooth compactly supported functions on the unfolded line and \(G:\mathbb R^l\to\mathbb R\) smooth bounded with bounded derivatives (of sufficiently many finite orders for the stated smooth torus field). Periodize them with period N in unfolded coordinates. For an angular uniform common origin u, define \(x_a=N(\theta_a-u)/(2\pi)\) modulo N and
\[
 F_a(\theta,u)= f_N(x_a)\,
                G\!\left(\sum_b(\phi_1)_N(x_b),\ldots,
                           \sum_b(\phi_l)_N(x_b)\right).
\]
Let \(F_a(\theta)\) in (3)--(6) be its uniform origin average. This is an explicitly smooth periodic permutation-equivariant and common-rotation invariant vector field on the angular torus, including configurations of arbitrary multiplicity. For all sufficiently large N relative to the compact supports, exact periodic changes of variable give
\[
       {\mathbb E}_{\rm org}|F_a(\theta,u)|\le C/N .
\]
Consequently \(|F_a(\theta)|\le C/N\). Differentiating under the origin integral, each angular derivative carries \(N/(2\pi)\), while a nonzero f or phi term has origin support measure O(1/N). The shared f and phi terms of a mixed derivative can overlap only if the two eigenangles have circular angular distance at most R/N for some fixed R. Thus, writing \(d_{ab}=|\theta_a-\theta_b|_{\rm circ}\),
\[
          |\partial_b F_a(\theta)|
                 \le C\big(\mathbf1_{a=b}
                                +\mathbf1_{N d_{ab}\le R}\big).
\]
For the cotangent term the G factor is common to both labels, so the exact periodized L^1 translation estimate for f gives
\[
 |F_a-F_b|\le C\min(1/N,d_{ab}),\qquad
 |\cot((\theta_a-\theta_b)/2)|\,|F_a-F_b|
             \le C\min(1,(N d_{ab})^{-1}) .                    \tag{8}
\]
This bound extends boundedly across a collision (interpret the right side as 1 at distance zero). In particular no inverse minimum spectral gap appears in the weighted error.

A completely explicit sufficient condition for the pair-intensity part of (5) at every such local field is, for each fixed R,
\[
 {\mathbb E}_\rho\left[
   \sum_{a,b}|C_{ab}-(C_*)_{ab}|(\mathbf1_{a=b}+\mathbf1_{Nd_{ab}\le R})
   +\sum_{a<b}|C_{ab}-(N+1)^{-1}|\min(1,(N d_{ab})^{-1})
                    \right]=o(1).                              \tag{9}
\]
This condition displays the required local and tail-weighted two-eigenvector information without a positive crowding assumption. It is not asserted from TRACE1447.

For an illustrative stronger sufficient version, suppose the phase ensemble has the positive microscopic occupancy bound \({\mathbb E}\sum_k n_k^2=O(N)\) for the N equal angular bins, as used in TRACE1419, and a deterministic uniform relative Gram bound \(\sup_{a,b}|N(C_{ab}-(C_*)_{ab})|\le\delta_N=o(1/\log N)\) on its spectra. Then all pairs at distance ≤R/N number O_R(N) in expectation by the bin Cauchy bound. Summing dyadically the tail weight in (8) costs O(N log N) in expectation: at radius \(2^j/N\) there are O(2^jN) expected pairs and each contributes at most \(2^{-j+1}\). Thus (9) holds. This is only one possible sufficient rate; direct signed or weighted averaged comparison might require much less. Neither this occupancy bound nor the stated pair-intensity accuracy has been proved for the actual phase ensemble here. Without any occupancy bound, the explicit (9) remains the appropriate conditional requirement.

## 5. Compact weak-transfer phase densities and their exact score term

Use the actual diffuse-phase rigidity setting: a permitted centered phase amplitude \(\epsilon_N=b_N/N\) (in particular its slowly super-Planck \(b_N=a_N\)), and independent real generator-diagonal phases with density \(\epsilon_N^{-1} w(d_i/\epsilon_N)\), where \(w\) is fixed nonnegative C^1, supported in \([-1,1]\), normalized to one, and has finite Fisher information \(I_w=\int_{w>0} (w')^2/w<\infty\). For example a normalized \(((1-x^2)_+)^2\) has these properties. It can be periodically extended at this shrinking scale since it vanishes with its derivative at its boundary. Centered entries may be chosen by taking w even. The product phase density is C^1 on its torus, so (4) applies. On its support define the real score \(s_i=\epsilon_N^{-1}w'(d_i/\epsilon_N)/w(d_i/\epsilon_N)\) almost surely. By the one-variable boundary vanishing, the independent scores have mean zero and variance \(I_w/\epsilon_N^2\); their unbounded pointwise values near the boundary cause no problem.

Replace the common-origin averaged field F by its centered version \(F'_a=F_a-N^{-1}\sum_bF_b\). In (3) the pair differences are unchanged; the derivative of its subtracted scalar has total angular derivative zero by rotation invariance and C's column sums one. Thus \({\cal R}_C\), and also \({\cal R}_{\rm circ}\), are unchanged by this replacement. The bound \(|F'_a|\le2C/N\) remains valid. The scalar phase score drops out since \(\sum_aF'_a=0\). Writing \(S=\operatorname{diag}(s_i)\), \(S^0=S-\operatorname{Tr}(S)I/N\), the score term in (4) is therefore bounded by
\[
 \left|{\mathbb E}_\rho\sum_i J'_i s_i\right|
       \le C\,{\mathbb E}_\rho\|\mathcal C_d S^0\|_{2,N},
\]
where \(\mathcal C_d\) is the exact centered commutant projection for U(d); this follows by averaging the diagonal expectations over a and Cauchy--Schwarz (or its full-block upper bound at degeneracies, a null phase set). Let \(H_N\le P_N\), \(E_N=P_N-H_N\), \(r_N=\operatorname{rank}E_N\) be the actual high-rank diffuse decomposition. Suppose its uniform stationary overlap along the admissible phase region is bounded by \(\eta_N\): \(\|\mathcal C_d H_N\|\le\eta_N\). This assumption controls the projection of **any** input in H_N and therefore also the score diagonal, which need not have bounded norm. The perturbing phase coordinates d themselves remain bounded by \(\epsilon_N\). Independence and the exact score covariance give
\[
 {\mathbb E}\|S^0\|_{2,N}\le\sqrt{I_w}/\epsilon_N,\qquad
 {\mathbb E}\|E_NS^0\|_{2,N}\le
                 (\sqrt{I_w}/\epsilon_N)\sqrt{r_N/N}.
\]
The second identity follows by tracing the diagonal covariance against E_N, which annihilates scalar matrices. Hence the exact small-density budget is
\[
 \boxed{\quad
   \left|{\mathbb E}_\rho\sum_i J'_i s_i\right|
       \le C\sqrt{I_w}\,
                    \frac{\eta_N+\sqrt{r_N/N}}{\epsilon_N}.
         \quad}                                                 \tag{10}
\]
There are no assumed correlations between the random commutant and scores here: the high-rank overlap is a uniform norm bound, and the exceptional component is bounded directly in its fixed deterministic projection before expectation.

Vanishing of this upper bound would require
\(\eta_N+\sqrt{r_N/N}=o(\epsilon_N)\), much stronger than the previous sufficient weak-law transfer condition \(N\epsilon_N(\eta_N+\sqrt{r_N/N})\to0\). In fact the current single-old-arc proof only gives \(\eta_N\le\beta_N+2b_N/R_N\), with a nontrivial arc radius \(R_N/N\le2\). Dividing this upper bound by \(\epsilon_N=b_N/N\) leaves a term \(2N/R_N\), which does not tend to zero in that regime. This says precisely that the currently available direct bound cannot demonstrate the density-score cancellation, not that the exact expected score cannot cancel. The stronger idealized multiscale overlap discussed in the previous rate analysis also does not by itself give (10) tending to zero. A new weighted cancellation or finer actual stationary-spectral estimate is needed.

## 6. Consequences and limits for the deterministic problem

The exact native phase family has a genuinely weighted Dyson-type generator: the local diffusion and cotangent pair repulsion in (2) are controlled by the same intensity Gram (1), and the exact torus phase integration by parts is (4), not the uniform CUE identity. A sufficient finite comparison at every common-origin local vector field would require both the pair-overlap error (9) and the phase-density score to vanish. Uniform full torus phase measure removes the latter term, but no theorem transfers full-torus local statistics to the actual literal phase. The weak-law-transferable small independent phase ensemble has a nonzero density score, and the existing diffuse proof supplies neither its cancellation nor the required two-eigenvector intensity overlaps. It does preserve the exact static phase factorization and the weak local/DLR residual transfer established earlier, so these are concrete remaining structural requirements, not a call for generic nonnative random matrix replacement.

Even if the scaled local circular Dyson residuals in (5) were shown small, passing them to a limiting DLR or point-process characterization would require appropriate tightness, singular-tail comparison and a uniqueness/identification argument; the present finite identity does not supply these steps. The already reviewed bounded full circular DLR resampling residual is a different test, whose transfer through small true phases is available but whose evaluation remains open. No original canonical pair-trace or unmarked Sine₂ conclusion is proved. The Brownian formula (2) should not be extrapolated through possible collisions or used as a claim of independent stochastic eigenangle motion at the literal deterministic pin.
