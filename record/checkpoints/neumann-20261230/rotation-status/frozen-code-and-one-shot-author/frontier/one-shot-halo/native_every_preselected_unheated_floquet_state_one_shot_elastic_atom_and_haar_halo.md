# The original unheated Floquet measurement after one frozen Planck impulse: an exact elastic fraction and a uniform angular halo for every prespecified eigenstate

Let U be the original fixed-coupling deterministic quantum map with its actual unheated eigenangles. Let H be its single centered Gaussian Planck field, μ the (atomless, non-Gaussian) one-site law of 31159233. For **any deterministic unit initial vector** ψ=ψ_N whose maximum coherent overlap \(d_\psi=\max_x|\langle g_x,\psi\rangle|^2\to0\), let \(\sigma_\psi(B)=\|{\bf1}_B(U)\psi\|^2\) be its unchanged Floquet spectral law. In particular every prespecified normalized vector in a shrinking true Floquet arc qualifies, with no restriction on the rank or location of the arc, and so does EACH individual actual unheated eigenstate, including at ties and even if selected by an arbitrarily rare condition on the deterministic spectrum; do not select ψ after observing H. For every fixed polynomial f or bounded complex f continuous μ-almost everywhere, put \(u=\mu(f),\ v=\mu(|f|^2)-|u|^2\). Then for the actual *same realization*,
\[
 \sup_{B\ {\rm circular\ arc}}\left|
   \|{\bf1}_{B}(U) f(H)\psi\|^2
       -|u|^2\,\sigma_\psi(B)-v\,{|B|\over2\pi}\right|
       \longrightarrow0                                                      \tag{1}
\]
in probability. Endpoints may be open or closed and B may be chosen after seeing H. For prescribed vectors with \(d_\psi=O((\log N)^{-\epsilon})\), in particular every prescribed individual Floquet eigenstate, (1) holds almost surely on the physical \(N=41^n\) tower under ANY coupling of the fields. The estimate is an absolute arc error, not a local-density approximation after division by |B|, nor pointwise matrix-element universality. Since test probabilities are discrete at finite N, replacing arcs by all subsets in total variation is false.

For the literal unitary impulse \(f(H)=e^{isH}\) at any fixed real s, a single incoming physical eigenstate at θ has the following FULL one-shot output angular law in arc distance:
\[
 |c(s)|^2\,\delta_\theta +(1-|c(s)|^2)\,{d\phi\over2\pi},
 \qquad c(s)=\int e^{isx}d\mu(x).
\]
For s≠0 the halo has strictly positive mass; this is not the Poisson cross-overlap linewidth of the *different deformed propagator* \(e^{isH}U\) at two strengths, and there is no refresh, phase average, Heisenberg calendar, or average over incoming states here. For a Lüders measurement of H and one prespecified outcome \(C\) with μ-null boundary and mass p>0, the actual outcome probability tends to p. Conditional on it, the subsequent unchanged Floquet measurement from ψ has angular law \(p\,\sigma_\psi+(1-p)\,d\phi/(2\pi)\) in the same arc metric. This conditions the actual output state, not just its classical label posterior. It still does not determine the unweighted microscopic spacing law.

## 1. A fixed-degree covariance channel has a smooth Planck-scale profile

Use the exact finite covariance \(H=N^{-1/2}\sum_d\gamma_d W_d\), \(\mathbf E\gamma_d\gamma_e=q_d{\bf1}_{e=-d}\), \(q_0=0,\ q_d=s_d^2,\ s_d=|\langle g,W_dg\rangle|^2\) off zero. Put \(u_N=\mathbf E\,{\rm Tr}f(H)/N,\ Z=f(H)-u_NI\). First f is a fixed polynomial. In the exact Weyl expansion \(Z=\sum_e z_eW_e\), its nonnegative covariance \(a_{N,e}=\mathbf E|z_e|^2\) is diagonal by Weyl translations. Thus for every deterministic B,
\(\mathbf E Z^* B Z =\sum_e a_{N,e}W_e^*B W_e\). We need more than the positive coefficient upper bound of e3e54734: there is a continuous \(a:\mathbb R^2\to\mathbb R\), bounded by \(C_f e^{-c_f|x|^2}\), for which, in centered representatives,
\[
           \sum_e |a_{N,e}-N^{-1}a(e/\sqrt N)|\longrightarrow0.             \tag{2}
\]
The deleted DC lattice slot must not be assigned a falsely uniform pointwise approximation at e=0.

Here is a direct proof. Expand the two finite words for the centered covariance by real Wick; no-cross pairings cancel exactly. In every remaining closed diagram with p chords, orient the l≥1 cross variables by their occurrence in the first word and select any one of them as the dependent variable. The summed displacement in that word is e, so this variable equals \(e-\sum_{h<l}d_h\) modulo N. Internal pairs do not enter this constraint. The second word in the covariance is adjointed. On a given collection of labels its two Weyl words have the same net exponent and their product after adjoint is scalar; the product of their individual coefficients equals the normalized trace of that CLOSED word. Commuting opposite chord partners in this trace leaves only products of exact commutation factors \(\exp(2\pi i\omega(d_i,d_j)/N)\) with integer signs. There are no residual half-characteristic or parity factors. Each term therefore is a sum with weight \(N^{-p}\) over its p−1 free displacements, times the product of p actual q's and a bounded symplectic quadratic phase.

One may first replace all \(q_d\) by the full centered-representative \(e^{-2\pi |d|^2/N}\), with error o(1) in the *sum over all e* of absolute coefficient differences: undo the e constraint, use telescoping products with normalized sums \(N^{-1}\sum q_d=O(1)\), and \(N^{-1}\sum |q_d-e^{-2\pi|d|^2/N}|=O(1/N)+O(Ne^{-cN})\) from 0dbb27fc. In particular this also covers the diagram with only ONE cross variable. For the new full Gaussian, for compact \(e/\sqrt N\), discard all large free \(|d_j|>D\sqrt N\); even after multiplying the coefficient by N the absolute omitted sum is ≤\(C_f e^{-cD^2}\), dropping the bounded dependent factor. For bounded variables the only permitted representative of the dependent one is its Euclidean sum for all sufficiently large N. The lattice Riemann sum for the p−1 free two-dimensional variables (each mesh \(N^{-1/2}\)) converges **uniformly** on compact parameters to a continuous Gaussian-weighted integral with the indicated symplectic quadratic phase, also for p=1 as a zero-dimensional integral. In the full limit the absolute density is bounded by the Gaussian l-fold ordinary convolution times the bounded masses from internal pairs, hence \(C_f e^{-c_f |x|^2}\). For the omitted global \(e/\sqrt N\) tail prior to the limit, use directly \(|e|_*>D\sqrt N\Rightarrow\) some cross label has norm >\(D\sqrt N/l\), and sum all constraints away; the tail costs \(O_f(e^{-c_fD^2})\). These arguments prove (2) with the full Gaussian and then for the actual centered field. No closed formula for a, radiality, or positivity of an individual Wick diagram is required. The total mass converges to v by one-site moments.

Let \(k_N(d)=s_d/N\) be the actual probability entering the true frame channel K of e3e54734. For every ε>0 there exist finitely many real-plane translations \(y_j\) and fixed complex coefficients \(\alpha_j\) such that, with \(h_{j,N}\) the nearest integer label to \(\sqrt N y_j\),
\[
 \limsup_N\sum_d |a_{N,d}-\sum_j\alpha_j k_N(d-h_{j,N})|<\epsilon.         \tag{3}
\]
Indeed the span of translates of \(G(x)=e^{-\pi|x|^2}\) is dense in \(L^1(\mathbb R^2)\): any bounded annihilator g would give \(\int g(x)e^{-\pi|x|^2}e^{2\pi z\cdot x}dx=0\) for every real z. The integral is entire in both variables (continue one variable at a time), hence its values at all imaginary z vanish, so injectivity of the Fourier transform on \(L^1\) gives g=0. Hahn--Banach proves density. Use this on the continuous Gaussian-tailed a. Finite shifts of the actual k_N differ in ℓ¹ by o(1) from the respective sampled translates of G/N, by the true Gaussian image bound, rounding and vanishing wrap tails. Riemann summation on compacta and the tails prove (3). The rank of the approximation and coefficients may depend on ε but not N; no positivity is asserted for those coefficients.

## 2. Original fixed-date returns remove every nonconstant Fourier mode of the centered mean

For each fixed nonzero integer m, the all-center packet estimate FM013 / 31159233 (5) gives
\[
  N^{-1}\sum_x|\langle g_x,U^m g_x\rangle|\le C_m.                          \tag{4}
\]
In fact the summands are ≤\(C_m e^{-c_m N\,\mathrm{dist}(F^m x,x)^2}+C_m N^{-3}\). The original hyperbolic \(F^m\) has finitely many nondegenerate fixed points: off their fixed neighborhoods the distance has a positive minimum and near each it bounds the ordinary distance to that point from below. Summing the resulting normalized torus-grid Gaussians costs \(O_m(1)\) since each Planck disk contains \(O_m(N)\) labels at mesh 1/N. Negative m use adjoints. This is a fixed-m fact, not a uniform semiclassical assertion on a growing calendar.

By (6) of e3e54734, \(K(U^m)=N^{-1}\sum_x \langle g_x,U^m g_x\rangle P_x\). Each translated kernel in (3) gives its unitary Weyl translate (the sign of the fixed translation is immaterial here). Conjugating ψ by a Weyl translation does not change \(d_\psi\). Hence for each such kernel,
\(\big|\sum_d k_N(d-h)\langle W_d\psi,U^m W_d\psi\rangle\big|\le C_m d_\psi\).
The remaining absolute error costs at most ε since \(U^m\) is unitary. Letting N→∞ and then ε→0 yields
\[
 \mathbf E\,\langle Z\psi,U^m Z\psi\rangle\to0\quad(m\ne0),\qquad
 \mathbf E\|Z\psi\|^2=m_N(|f|^2)-|u_N|^2\to v.                             \tag{5}
\]
The coherent cap at an eigenstate comes separately from the original prefix via 22361108; the first inequality above does not require ψ to be exactly stationary. The bound is uniform before sampling over prescribed inputs satisfying a common \(d_\psi\to0\) envelope.

## 3. Native vector concentration, not normalized trace concentration

For fixed polynomial f and **any deterministic sequence of contractions B**, the scalar \(\langle f(H)\psi,B f(H)\psi\rangle\) has variance
\[
            \le C_f(d_\psi^{1/3}+N^{-1});                                   \tag{6}
\]
the same is true with Z in place of f(H), with bounded N-dependent scalar subtractions. This single-state statement cannot be deduced from normalized trace concentration alone. We give all estimates.

Write \(H=\sum_\alpha\xi_\alpha B_\alpha\) in real independent standard Gaussians. The pathwise deterministic inequality for arbitrary (even presently random) vectors u,v is
\[
 \sum_\alpha|\langle u,B_\alpha v\rangle|^2
       =\langle u,\mathcal T(vv^*)u\rangle
       \le \|u\|^2 D(v),\quad D(v)=\max_x|\langle g_x,v\rangle|^2,
\]
because the true unnormalized covariance \(\mathcal T(A)=N^{-1}\sum q_dW_d A W_d^*\) is bounded on positive A by \(K(A)\), and \(K(vv^*)\le D(v)I\). Hermiticity allows interchanging the two vectors. For \(V_j=H^j\psi\), (7) of e3e54734 applied to \(\psi\psi^*\), with the deterministic scalar term added, gives \(\sup_x\mathbf E|\langle g_x,V_j\rangle|^2\le C_j d_\psi\); also \(\mathbf E\|V_j\|^2\le C_j\). The latter follows from the actual one-site moments. Scalar fixed-degree Gaussian fourth moments and \(\sum P_x=NI\) then give
\[
 \mathbf E\,A(V_j)\le C_j d_\psi,\qquad
 A(v)=N^{-1}\sum_x|\langle g_x,v\rangle|^4 .
\]
There is a deterministic Gaussian-frame interpolation
\(D(v)\le C (A(v)\|v\|^2)^{1/3}+C N^{-1}\|v\|^2\).
Indeed scale to \(\|v\|=1\) and maximize the coherent amplitude; where its maximum squared value is D≫1/N, the coherent projective translation modulus in e3e54734 keeps the squared amplitude ≥D/4 on ≥cDN neighboring labels. Otherwise the second term suffices. For arbitrary v, homogeneous scaling gives the display. Hölder, with \(\mathbf E\|V_j\|^4\le C_j\), gives \((\mathbf E D(V_j)^2)^{1/2}\le C_j(d_\psi^{1/3}+1/N)\).

Differentiate each monomial \(\langle H^i\psi,B H^j\psi\rangle\) in ξ. On every term one side of the differentiated \(B_\alpha\) is a vector \(H^a\psi\) (differentiate on either side of the single B), while the other is of form \(H^b B^{(*)}H^c\psi\). The latter has a uniform fourth norm moment even if B and the rest of the system have no commute relation: \(\|X\psi\|^4\le\langle\psi,(X^*X)^2\psi\rangle\); expand its expected Wick word. After pairing, every free displacement sum has total absolute mass \(\sum q_d/N\le1\); each remaining product of Weyls, B, B* has operator norm ≤1. Only a fixed pairing count remains. Consequently, by the displayed gradient inequality and ordinary Cauchy, summing squared derivatives in expectation costs at most \(C_f(d_\psi^{1/3}+1/N)\). The elementary finite-dimensional Gaussian Poincaré inequality (e.g. actual argument in 31159233 §3) proves (6) for the real and imaginary parts. Centered scalar tests have fixed Gaussian degree, so their 2p-th moments are ≤\(C_{p,f}(d_\psi^{1/3}+N^{-1})^p\) by the finite-chaos estimate of 06a448b2. For \(d_\psi=O((\log N)^{-\epsilon})\) choose p>3/ε on the physical tower; this proves almost-sure concentration for any countable list of fixed tests without independence between levels.

## 4. Uniform arcs, a possible atomic input, and sharp projections on H

For polynomial f, (5),(6) give weak convergence in probability of the positive residual measure \(\sigma_{Z\psi}(B)=\|{\bf1}_B(U)Z\psi\|^2\) to \(v\,d\theta/(2\pi)\) by all fixed Fourier modes on the compact circle (countable trigonometric tests for the almost-sure version). The limiting constant includes the possibility v=0. Its continuous CDF makes the convergence uniform over all arcs using finite fixed angular meshes.

For each fixed arc B the cross scalar \(\langle{\bf1}_B(U)\psi,Z\psi\rangle\) has mean zero, variance ≤\(C_f d_\psi\) by the covariance channel bound (2) in e3e54734 on \(\psi\psi^*\) (use the conjugate polynomial on the other side if needed). The same high-moment argument gives convergence in the claimed probability modes on each fixed mesh. For an arbitrary subarc J between mesh points, absolute cross mass is at most \(\|\mathbf1_J(U)\psi\|\|\mathbf1_J(U) Z\psi\|\le\sqrt{\sigma_{Z\psi}(J)}\). The already established uniform residual Haar bound sends this to zero as the mesh then shrinks, without ruling out atoms of the input law. Thus the cross term tends to zero uniformly over all arcs, including arcs selected after the realization and either endpoint convention. Decomposing \(f(H)\psi=u_N\psi+Z\psi\) proves (1).

For bounded μ-a.e. continuous f, let fixed polynomials p approximate in \(L^2(\mu)\); \(\mathbf E\|(f-p)(H)\psi\|^2=\int |f-p|^2 d\mu_N\to\int|f-p|^2d\mu\) by Weyl invariance and the one-site moment bounds. A contraction cannot enlarge this vector difference under *any* arc, and Cauchy controls differences of squared norms. This gives (1) in probability. On a prescribed physical tower with the stated power-log decay of \(d_\psi\), the actual spectral measure of H in ψ converges weakly to μ with convergence of all polynomial moments almost surely: apply e3e54734 to the rank-one ray (b≤d), fixed chaos high moments, and determinacy. Therefore along a countable approximation by p the individual squared errors converge almost surely to \(\mu(|f-p|^2)\), using uniform polynomial tail moments and the fixed μ-null discontinuity set. The same vector comparison proves (1) in that mode. With f an indicator the total mass tends to p and dividing gives precisely the conditioned formula. No total-variation statement over all output angle subsets, minimax claim after choosing ψ from the realized field, constant-density estimate on scales below the error, or BGS universality follows.

**Direct sources.** E3e54734 exact finite covariance domination, two geometry criteria, native rare spectral cap; 0dbb27fc exact centered Gaussian theta estimates; 31159233 §1–2 and FM013 true fixed-date all-center propagation/nondegenerate fixed points, one-site law and moments; 06a448b2 finite Gaussian-chaos bounds; 22361108 original coherent arc cap. The new input beyond the rare-code theorem is the full ℓ¹ Planck profile, its translated-frame approximation at fixed Fourier dates, and the quenched single-preparation contraction concentration. The observable is the original U's eigenangle distribution after one actual marked measurement or impulse, not the unperturbed eigenangle correlation function.
