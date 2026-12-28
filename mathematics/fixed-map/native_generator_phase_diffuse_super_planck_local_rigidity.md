# Actual high-rank generator-phase local spectral rigidity beyond the Planck scale

**Registry:** BGS-TRACE-1953. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**New use of the native high-rank microscopic diffusion theorem inside the exact generator-diagonal phase family.** The previous Planck-rounding countermodel perturbs in a commuting Floquet eigenbasis and leaves the exact generator phase family. Here actual kick phase changes in a high-dimensional subspace of the exact generator diagonal, even with amplitude a slowly diverging multiple of \(1/N\), cannot change the weak common-origin local point-process law. Random independent small generator phases satisfy the same statement. This is a true stability route to a weak-law transfer from a nearby structured ensemble, not a proof of its Sine₂ law or of the canonical pair-trace moment. The earlier smooth-generator velocity and random-origin coupling mechanisms are not claimed new: TRACE1419 and the subprincipal-stability proof (§5, also fixed_spectrum_crowding_20261127.md) already develop them. The new input is the actual high-rank diffusion for arbitrary generator-diagonal directions, yielding the slowly super-Planck and growing-dimensional random phase regime without smooth-symbol assumptions.

Let \(U=U_N\) be the actual literal odd-dimensional native map. Fix the exact generator eigenbasis used in TRACE1450. Let \(P_N\) denote the orthogonal projection (normalized Hilbert--Schmidt operator space) onto **centered diagonal operators** in that basis. The native high-rank microscopic overlap theorem used in TRACE1450 supplies \(H_N\le P_N\), \(E_N=P_N-H_N\), \(r_N=\operatorname{rank}E_N=o(N)\) and, for every fixed \(C>0\),
\[
 \sup_{|\zeta|=1}
   \|H_N 1_{\{|\lambda-\zeta|\le C/N\}}(Q_N)\|\to0,\qquad
                   Q_N=\operatorname{Ad}U_N|_{I^\perp}.        \tag{1}
\]
For an N-by-N matrix use \(\|B\|_{2,N}=N^{-1/2}\|B\|_{\rm HS}\). All projections and operator norms on that matrix space use this normalized inner product.

**Theorem 1.** There is a deterministic \(a_N\to\infty\), \(a_N/N\to0\), depending only on the actual native diffusion sequence, such that for every fixed \(C_1>0\) and every real generator-diagonal Hermitian \(D_N\) with \(\|D_N\|_{\rm op}\le C_1a_N/N\), the actual phase-family unitary \(V_N=e^{iD_N}U_N\) has a matching of real continuous lifted eigenangles with those of \(U_N\), centered by the common scalar shift \(\bar d_N=\operatorname{Tr}D_N/N\), satisfying
\[
  \left(\frac1N\sum_{j=1}^N|\theta_j(V_N)-\theta_j(U_N)-\bar d_N|^2
  \right)^{1/2}
  \le \epsilon_N\|D_N-\bar d_N I\|_{2,N}
         +\|E_N(D_N-\bar d_N I)\|_{2,N},                         \tag{2}
\]
where \(\epsilon_N\) is uniform for this class (for fixed \(C_1\)) and \(a_N\epsilon_N\to0\). There is no assumption of a simple spectrum along the path or at its endpoints.

In particular, if \(N\|E_N(D_N-\bar d_N I)\|_{2,N}\to0\), the centered RMS angular displacement is \(o(1/N)\). This holds for every such centered D in \(\operatorname{ran}H_N\), a real diagonal subspace of codimension at most \(2r_N+1=o(N)+1\). It also holds in probability and in mean RMS for the following actual phase ensemble: independent real diagonal entries \(d_i\), of common mean zero, bounded by \(C_1a_N/N\) almost surely (not necessarily identically distributed). Their sample scalar mean is absorbed into the common origin; no independence after this centering is required.

For every fixed smooth compactly supported local test \(f\), couple the two unfolded point processes with the same uniform origin after scalar centering. The expected absolute difference of \(\langle f,\xi\rangle\) tends to zero (also annealed over this phase ensemble). Hence bounded Lipschitz distance for a compatible vague metric tends to zero and the weak common-origin local law transfers in either direction, without assuming any microscopic factorial-moment UI or original crowding cap. In particular Sine₂ for such a phase-perturbed family or ensemble in precisely this regime would imply Sine₂ for the literal family. Uniformly for \(0\le m\le bN\), with b fixed, the normalized complex traces also satisfy
\[
 \left|N^{-1}\operatorname{Tr}V_N^m
                 -e^{im\bar d_N}N^{-1}\operatorname{Tr}U_N^m\right|=o(1) ,
                                                               \tag{3}
\]
under the same displacement assumption (in probability/mean in the random case). This is only normalized trace stability, not stability of trace fluctuations of order one, nor of the normalized weighted sum of squared unnormalized traces.

**Explicit literal parameter corollary (Theorem 2).** For the original one-parameter family \(U_N(t)=e^{iNtA_N}M_N\) and its literal \(\tau\), the weak common-origin local law and (3), with the corresponding scalar phase shift, transfer uniformly over every window
\[
                          |t-\tau|=o(\sqrt{\log N}/N^2).         \tag{4}
\]
This window is wider than the fixed \(C/N^2\) smooth perturbation window of the existing TRACE1419 parameter QE estimate. No new quantitative canonical stability is asserted from (4). In particular (4) does not assume or establish a successful parameter-averaged BGS proof.

## 1. Slowly growing diffusion radius, uniform in all small generator phases

By a diagonal choice of the fixed radii in (1), choose \(R_N\to\infty\), \(R_N\le\sqrt N\), for which
\[
 \beta_N:=\sup_{|\zeta|=1}
     \|H_N1_{\{|\lambda-\zeta|\le R_N/N\}}(Q_N)\|\to0.
\]
For example choose each integer radius on a sufficiently large tail where the corresponding norm is below its reciprocal, increasing the thresholds also to ensure \(R_N\le\sqrt N\). Set
\[
 a_N=\min\{\beta_N^{-1/2}, (r_N/N)^{-1/4},
                    R_N^{1/4}, N^{1/4}\},
\]
with a zero denominator interpreted as +infinity. Then \(a_N\to\infty\) and
\[
 a_N\beta_N\to0,\qquad
 a_N^2/R_N\to0,\qquad
 a_N^2 r_N/N\to0,\qquad a_N/N\to0.                               \tag{5}
\]
All these quantities are independent of the perturbation.

Write \(D^0=D-\bar d I\); the scalar shift is exact, and its adjoint action is trivial. On the analytic unitary path \(U(s)=e^{isD}U\), \(s\in[0,1]\), the centered adjoints \(Q(s)\) all satisfy
\(\|Q(s)-Q_N\|\le 2\|U(s)-U\|\le 2 C_1a_N/N\).
For a unit vector x in the centered commutant of \(U(s)\), \(Q(s)x=x\), so
\(\|(Q_N-I)x\|\le2C_1a_N/N\).
The old spectral theorem, with the arc of radius \(R_N/N\) about 1, therefore gives
\[
 \|H_Nx\|\le \beta_N+2C_1a_N/R_N.
\]
Consequently the centered orthogonal commutant projection \(\mathcal C_s\) has
\[
 \|\mathcal C_s H_N\|=\|H_N\mathcal C_s\|\le
                 \epsilon_N:=\beta_N+2C_1a_N/R_N,\qquad
                              a_N\epsilon_N\to0                 \tag{6}
\]
uniformly in every permitted D and s. This uses the exact stationary commutant, not one-dimensional eigenstate projectors; it includes multiple eigenvalues. The norm bound is the same even for arbitrary full-unitary perturbations of this size, but the next step restricts the derivative generator to the exact original diagonal.

## 2. Finite-dimensional eigenangle velocity, including all degeneracies

For completeness the velocity estimate can be proved without assuming simple spectra. Locally on the finite real parameter interval choose an angular cut missing the spectrum at a given time; by continuity it still misses nearby spectra. The corresponding Hermitian logarithm \(K(s)=-i\log U(s)\), with branch in the chosen angle interval, is real analytic locally by matrix holomorphic functional calculus. Its ordered real eigenvalues are locally Lipschitz by Hermitian min--max since \(K(s)\) is differentiable. At almost every parameter all of them are differentiable.

At a time s, for a repeated eigenvalue \(\theta\) of K with orthogonal projector B onto its eigenspace, the first-order eigenvalue velocities within this block are the eigenvalues of \(B K'(s) B\) on the block (as a multiset at differentiability times). One direct justification: write \(K(s+h)=K(s)+hK'(s)+o(h)\) in norm, split the \(\theta\) block from the finitely many distinct complementary eigenvalues, and use an anti-Hermitian off-diagonal matrix L solving
\([K(s),L]_{B,B^\perp}=-K'(s)_{B,B^\perp}\);
it exists by the nonzero complementary angle gaps. Conjugation by \(e^{hL}\) removes the off-diagonal first-order blocks and leaves the B block \(\theta I+h BK'(s)B\). Hermitian min--max bounds the eigenvalue errors by the o(h) residual. There is also no issue if the block is the whole space, in which case the same first-order expansion is already diagonal-block form. This proves the multiset velocity identity for almost every parameter without a nonzero discriminant hypothesis.

The exact unitary derivative is \(U'(s)=iDU(s)\). Differentiating \(U(s)=e^{iK(s)}\) gives the finite Duhamel formula; compression on the \(\theta\) eigenspace B gives \(B U'(s)B=i e^{i\theta} BK'(s)B\) since all exponentials are scalar on this block. By the actual unitary derivative it also equals \(i e^{i\theta} BDB\). Thus the first-order angular velocities are the eigenvalues of the Hermitian compression \(BDB\), with an instantaneous orthonormal eigenbasis realizing them. Subtracting the scalar shift velocity \(\bar d\), their squared sum divided by N is exactly \(\|\mathcal C_s D^0\|_{2,N}^2\): the centered commutant projection is the direct sum of all the blocks \(BD^0B\).

A finite local-cut cover of [0,1] admits a finite partition subordinate to it. On each interval the ordered angular eigenvalues are Lipschitz; at successive cut boundaries match the equal eigenvalue multisets on the circle, relabel and add multiples of \(2\pi\) to continue the real lifts. This gives continuous piecewise Lipschitz (hence absolutely continuous) matched branches over the whole interval. The a.e. RMS velocity bound is unaffected by any such relabeling or integer lift. By Minkowski integration and (6),
\[
 \begin{split}
 \left(\frac1N\sum_j|\theta_j(1)-\theta_j(0)-\bar d|^2\right)^{1/2}
 &\le \int_0^1\|\mathcal C_s D^0\|_{2,N}\,ds\\
 &\le \epsilon_N\|D^0\|_{2,N}+\|E_ND^0\|_{2,N},
 \end{split}
\]
since \(D^0=P_ND^0=H_ND^0+E_ND^0\). This is (2). The bound remains uniform for every endpoint \(s\in[0,1]\), with the corresponding common scalar shift \(s\bar d\).

The real centered diagonal subspace of \(\operatorname{ran}H_N\) has real codimension at most \(1+2r_N\) inside all real diagonal coordinates: trace zero costs one, and orthogonality to each of r_N complex exceptional directions costs at most two real linear constraints. Thus the deterministic diffuse directions have genuinely growing near-full dimension, even without requiring H_N to preserve the Hermitian involution.

For the independent random entries, \(E_N\) annihilates scalar matrices, so \(E_ND^0=E_ND\). In the unnormalized Euclidean diagonal coordinate identification, independence and zero means give diagonal covariance \(\Sigma\le C_1^2 a_N^2 N^{-2}I\). The orthogonal projection E_N may be complex but is Hermitian, and its trace is r_N, so
\[
 \mathbb E\|E_ND^0\|_{2,N}^2=N^{-1}\operatorname{Tr}(E_N\Sigma)
                      \le C_1^2 a_N^2 r_N/N^3 .
\]
Hence \(N\|E_ND^0\|_{2,N}\to0\) in L² and in probability by (5). The other term of (2) is deterministically \(o(1/N)\) because \(\|D^0\|_{2,N}\le2C_1a_N/N\) and \(a_N\epsilon_N\to0\). This establishes all random and deterministic displacement assertions. No exchange of the dimension limit with a fixed-width noise ensemble occurs.

## 3. Weak local-law coupling and normalized trace

Let \(\delta_j=\theta_j(1)-\theta_j(0)-\bar d\) be the matching displacements in radians and \(\sigma=(N^{-1}\sum_j\delta_j^2)^{1/2}\). In unfolded units the displacements are \(\varepsilon_j=N\delta_j/(2\pi)\). Couple the exact uniform common origin on the interval [0,N) with both spectra, subtracting the scalar shift in the second one (which does not change its marginal law). Periodic lifts of the finite spectra define locally finite point configurations on the line. For \(f\in C_c^1(\mathbb R)\), periodic integration over the uniform origin and summation over the matching labels give
\[
 \begin{split}
 \mathbb E_{\rm org}|\langle f,\xi_1\rangle-\langle f,\xi_0\rangle|
 &\le N^{-1}\sum_j\|f(\cdot+\varepsilon_j)-f\|_{L^1}\\
 &\le \|f'\|_{L^1}N^{-1}\sum_j|\varepsilon_j|
 \le \frac{\|f'\|_{L^1}}{2\pi}N\sigma .
 \end{split}                                                     \tag{7}
\]
This exact change-of-variables estimate, already present in prior smooth subprincipal work, needs no maximal displacement bound. For a countable smooth compactly supported family generating the vague topology on nonnegative Radon measures (choose a dense family on each compact interval together with positive bump cutoffs), the metric
\( d(\xi,\zeta)=\sum_{j\ge1}2^{-j}\min(1,|\langle f_j,\xi-\zeta\rangle|)\)
is compatible with that topology. Equation (7) and dominated summation make its expectation tend to zero in the coupled laws. Each law has exact intensity one and is locally tight by Markov on compact windows. Hence bounded Lipschitz test laws differ by o(1), and any weak local point-process limit agrees in both directions. The same proof after averaging the phase ensemble uses \(\mathbb E(N\sigma)\to0\) from §2. No conditional or annealed higher factorial-moment equivalence is inferred; weak stability alone needs no such assumption.

Similarly by the scalar exponential Lipschitz bound and matching,
\[
 \left|N^{-1}\operatorname{Tr}V_N^m-e^{im\bar d}N^{-1}\operatorname{Tr}U_N^m\right|
             \le |m|N^{-1}\sum_j|\delta_j|\le |m|\sigma,
\]
establishing (3) uniformly on bounded positive Heisenberg bands (indeed also negative times). This is not a bound after removing the normalization by N.

## 4. Explicit scalar parameter width from the actual quantitative smooth QE

For \(U_N(t)=e^{iNt A_N}M_N\), the actual centered smooth kick generator \(A_N\) has bounded operator norm and zero normalized area mean (its finite Fourier symbol has no constant mode, so normalized quantum trace is also zero for all sufficiently large N). TRACE1419's actual logarithmic-time argument gives
\[
 \left\|L^{-1}\sum_{j=0}^{L-1} U_N(\tau)^{-j}A_NU_N(\tau)^j
             \right\|_{2,N}^2=O(1/\log N),
                    \qquad L=\lfloor b_0\log N\rfloor
\]
with fixed small \(b_0>0\), by native logarithmic Egorov and summable centered classical correlations. This is the norm bound underlying that source's parameter QE, stronger than using individual diagonal entries only. Uniformly for \(|t-\tau|\le B_N/N^2\), with \(B_N=o(\sqrt{\log N})\), the actual unitary differs in operator norm by \(O(B_N/N)\). Telescoping the j-th powers changes the finite Cesàro average in normalized HS by at most \(O(L B_N/N)=o((\log N)^{-1/2})\). Thus the same \(O((\log N)^{-1/2})\) norm bound holds throughout the parameter window. The orthogonal projection onto the **entire** commutant of \(U_N(t)\) fixes the conjugates of A_N after projection and contracts the normalized HS norm, so its projection of A_N obeys that same bound; this is valid even with arbitrary spectral degeneracies.

Using §2 with the actual constant derivative generator \(N A_N\) in t, the RMS angular velocity is therefore \(O(N/\sqrt{\log N})\). Integrate over the parameter interval to obtain matched centered RMS displacement \(O(B_N/(N\sqrt{\log N}))=o(1/N)\). Equations (7) and (3) prove the explicit corollary (4). If a nonzero constant generator mean were retained instead, subtract its deterministic common scalar rotation.

This corollary also makes the remaining limitation quantitative: it permits averaging over an actual parameter window larger than \(1/N^2\) by any \(o(\sqrt{\log N})\) factor, while preserving weak local law; it does not automatically dephase all generic path histories. Each generator phase change in that window is only \(O(B_N/N)\), and a generic signed charge of small count has almost no oscillation. The proof does not provide Gaussian statistics in the ensemble, nor a canonical unweighted pair cancellation bound.

**Conclusion.** Exact generator-diagonal phase perturbations on near-full-dimensional diffuse directions, and their independent bounded random versions, have genuine spectral stability even at a slowly diverging super-Planck scale, in contrast to the generic O(1/N) co-Floquet rounding countermodel. The specific scalar native parameter has the explicit weak-transfer window above. A successful weak-law proof in a structured phase ensemble inside these regimes would transfer to the literal model; no such ensemble limit or unmarked canonical claim is asserted here.
