# Fixed-support CMV feasible-domain entropy, low-depth density, and a sharp-radial coherent clock counterexample

Scope: deterministic circular spectra and finite CMV arrays. The identities apply to every simple native dimension and its Gaussian cyclic seed, but the explicit coherent-clock array is nonnative and its weights are not claimed to be Gaussian. Neither the native low-frequency budget B nor the native marked Ward limits are established. These arguments rule out a sharp radial-only CMV shortcut and isolate hard feasible-domain dependence.

## 1. Exact half-depth conditional law for a frozen spectral support

Let N=2K+1, with distinct z_i on the unit circle, Delta(z)=prod_{i<j}(z_j-z_i), and w_i=E_i/sum E_i for independent mean-one exponentials. Use m_j=sum_i w_i z_i^j, 1<=j<=K, and Verblunsky parameters alpha_0,...,alpha_{K-1}. The map from the N-1 independent weights to the K complex moments is affine invertible. Its real absolute Jacobian is 2^{-K}|Delta(z)|: the full matrix with rows 1,Re z,Im z,...,Re z^K,Im z^K is obtained from the complex Laurent Vandermonde with powers -K,...,K by row changes each of absolute determinant 1/2, plus permutations. The Laurent determinant differs from Delta by the unit factor prod z_i^{-K}. Subtracting the last column from all earlier columns and expanding the constant first row gives exactly the independent-weight determinant.

The triangular moment-from-Verblunsky map (on the open positive moment cone) has real absolute Jacobian prod_{j=0}^{K-1} h_j^2, h_j=prod_{l<j}(1-|alpha_l|^2). Indeed the monic Szego recurrence Phi_{j+1}=z Phi_j-conj(alpha_j)Phi_j^* and orthogonality against 1 show that the coefficient of m_{j+1} in conj(alpha_j) is 1/h_j, all other terms depending only on previous moments. Here the denominator is integral Phi_j^*(z) dmu=h_j: use Phi_j^*=z^j conj(Phi_j) on the circle, and orthogonality of Phi_j against the lower powers in z^j-Phi_j. Thus the real Jacobian of the last complex coordinate is h_j^2. The standard positive finite Toeplitz moment cone and recurrence give a unique triangular inverse; alternatively positivity of the Gram matrices ensures each h_j>0. All the weights considered are strictly positive.

Write D_z for the image of the open simplex in these first K alpha-coordinates; it is a subset of the open K-polydisk. The exact density relative to K complex Lebesgue area coordinates is

 f_z(alpha)=(N-1)! 2^K / |Delta(z)| * 1_{D_z} * prod_{j<K}(1-|alpha_j|^2)^{N-3-2j}.      (1)

In particular ALL phase dependence conditional on the support is in the hard feasible-domain indicator. It is not permissible to discard that indicator just because the radial factors look explicit. Common rotation of the support rotates alpha_j by the corresponding frequency j+1 (up to conjugation convention), and rotates D_z accordingly; it does not erase the indicator automatically.

Compare with the reference independent CUE Verblunsky law for the first K coordinates,

 g(alpha)=prod_{j<K}[(N-1-j)/pi * (1-|alpha_j|^2)^{N-2-j}].

Writing ell_j=-log(1-|alpha_j|^2), the exact KL divergence is

 D(f_z||g)=log[K!(2pi)^K/|Delta(z)|] + E_w sum_{j<K}(j+1)ell_j.       (2)

This follows from (1), including j=K-1, where the exponent in (1) is zero. It is an extended nonnegative identity, finite for the stated fixed simple support: the last sum is controlled by a constant depending on the support times the integrable -log w_i through the full Cauchy-Binet determinant lower bound and nonnegative ell_j. For instance D_N(w)=|Delta|^2 prod_i w_i, and each ell_j occurs with positive coefficient in -log D_N. If the support has discriminant deficit D_N^0/N -> 1-gamma and the weighted sharp radial clock Q(u)->-log(1-u) up to half depth in mean, then division of (2) by N tends to (log pi-gamma)/2 + log 2 - 1/2 >0. The first term uses Stirling and log|Delta|=(N log N-D_N^0)/2; the second is integral_0^{1/2} u/(1-u)du. Even the constant term itself has positive limit at the discriminant benchmark. There is therefore no general vanishing total specific KL divergence of this conditional half-depth law toward independent coefficients, even under the ideal radial/energy data. This does not preclude more local phase-current estimates.

## 2. A sharp radial Gram curve forces broad density (but not second-count UI)

Let G_j^0 be the unweighted time-Krylov Gram, entries p_{r-s}/N, 0<=r,s<j. Trace G=j, and L_j^0=-log det G>=0. For a positive Gram its eigenvalues lambda have mean one. The exact scalar inequality x-1-log x >= (x-1)^2/[2(x+1)] follows by differentiating the difference: its derivative is (x-1)(x^2+x+2)/[2x(x+1)^2], so the minimum is zero at x=1. Thus

 (1/j)||G-I||_1 <= C sqrt(L_j^0/j).                                  (3)

Indeed sum|lambda-1| <= [sum (lambda-1)^2/(lambda+1)]^{1/2}[sum(lambda+1)]^{1/2}. With v_theta=j^{-1/2}(1,e^{i theta},...,e^{i(j-1)theta}), its quadratic form v*Gv is exactly the normalized Fejer-smoothed original spectral density X_j at uniform angle (consistent sign choice), and integral v v*=I/j. Therefore

 E|X_j-1| <= (1/j)||G-I||_1.                                         (4)

If a frozen Gaussian seed satisfying the simultaneous lower Gram estimate of the previous native source (5) has sharp CUE weighted integrated curve F(c)=c+(1-c)log(1-c), then L_floor(cN)^0/N <= F(c)-h(c)+o(1), h(c)=(1+c)log(1+c)-c. Now F(c)-h(c)=c^3/3+O(c^5), so (3)-(4) give

 limsup_N E|X_floor(cN)-1| <= C c, c down to zero.                    (5)

This entails the original broad-density criterion D: along any weak local subsequence the fixed-c Fejer statistic converges by uniform integrable inverse-square kernel tails and exact prelimit unit first intensity; its nonnegative limit has absolute deviation expectation at most Cc by Fatou. The line Fejer kernels are positive approximate broad averages as c down to zero; on fixed stationary finite-intensity limit their integrals converge in L1 to conditional component intensity (approximate fixed integrable Fejer profile by mixtures of interval indicators, use the stationary mean ergodic theorem, and control expected tails by the first moment). Thus every limiting component has intensity one. In particular this recovers D without a second-count moment assumption. This uses sharp integrated radial data only at a sparse sequence c down to zero, not the general CMV marked current tests. It does NOT control the second moment of X_j or the sharp zero-frequency slope B: a few large Gram eigenvalues can have negligible normalized trace-distance but nonnegligible squared trace. The native upper bound on L_j^0 required here is not proved.

## 3. Exact CUE radial profile with deterministic CLOCK weak spectrum

For each N take alpha_j=(N-j)^(-1/2)>0, 0<=j<=N-2, and any final alpha_{N-1} of modulus one. Finite CMV/paraorthogonal theory supplies a simple N-point spectral measure with positive weights. The exact nonterminal radial profile satisfies

 sum_{j<floor(cN)} |alpha_j|^2 -> -log(1-c),  max_{j<cN}|alpha_j|=O_c(N^-1/2),

 and normalized integrated Gram curve -> F(c) by the Szego recurrence. Despite these ideal data its unweighted full common-origin weak law is the uniformly shifted unit clock, not Sine_2.

Proof. Use B_0(z)=z, B_{j+1}(z)=z (B_j(z)-a_j)/(1-a_j B_j(z)) for these real a_j=alpha_j. On z=e^{i theta}, the step is a disk automorphism represented by

 M(a,theta)=(1-a^2)^(-1/2) [[e^{i theta/2}, -a e^{i theta/2}],[-a e^{-i theta/2},e^{-i theta/2}]].

For theta in a fixed [delta,2pi-delta], sufficiently small a>=0 has a unique near-zero interior fixed point eta(a,theta), smooth with |eta|<=C_delta a and bounded a-derivatives. This follows directly by implicit differentiation of a eta^2+(e^{i theta}-1)eta-a e^{i theta}=0 at a=0. The disk automorphism S mapping 0 to eta conjugates M to a rotation R, and S=I+O_delta(a) in SU(1,1) matrix norm, with bounded a-derivative. The conjugated rotation acts by e^{i phi(a,theta)}, with phi(a,theta)=theta+O_delta(a^2) and partial_theta phi=1+O_delta(a^2): its multiplier is the derivative e^{i theta}(1-a^2)/(1-a eta)^2 at the fixed point, and eta and its theta derivative are O_delta(a). All estimates are uniform on the fixed compact theta interval by smoothness.

For k=floor(cN), c<1 fixed, the a_j up to k are increasing and uniformly small. Insert the exact diagonalization M_j=S_j R_j S_j^{-1} in the ordered product. Adjacent S_j^{-1}S_{j-1} differ from I in norm by O_delta(|a_j-a_{j-1}|), whose total is O_c,delta(N^-1/2). The product rotations are ordinary unitary diagonal matrices, so telescoping and product norm bounds exp(sum errors) show the product differs from R_{k-1}...R_0 by O_c,delta(N^-1/2), including the exterior S factors. The induced Möbius action on the unit circle has the same uniform error, since a matrix this close to a unitary diagonal has denominator bounded below. Hence continuously lifted phases of B_k on the compact theta interval differ by O_c,delta(N^-1/2) from theta+sum_{j<k}phi(a_j,theta), modulo a single fixed multiple of 2pi. For fixed real x>=0 the relative lifted phase is therefore

 psi_k(theta,x):=arg B_k(e^{i(theta+x/N)})-arg B_k(e^{i theta})
              = c x + O_{c,delta,x}(N^-1/2),

 uniformly in theta within that compact interval with a harmless endpoint margin. Indeed the derivative of the comparison phase is k+1+O_delta(sum_{j<k}a_j^2)=k+1+O_c,delta(1). Since theta is uniform and delta may be arbitrarily small, psi_k -> c x in probability.

The integer floor floor(psi_j/(2pi)) is nondecreasing in depth j for each x>=0: each circle automorphism has an increasing lift F with F(t+2pi)=F(t)+2pi, so an input phase difference at least 2pi l stays at least 2pi l, and the extra angle difference x/N is nonnegative. Given any unfolded interval length s>1 (x=2pi s), choose c<1 with c s>1. With probability tending to one the depth-k phase span exceeds 2pi, thus the full span of B_{N-1} exceeds 2pi. A final paraorthogonal level B_{N-1}=constant is attained in any such interval, independent of the final unit phase. Therefore the original unweighted void probability tends to zero on every interval of unfolded length s>1. Tightness uses exact first intensity one. Any weak subsequential stationary limit, with intensity at most one, almost surely has a point in every rational open interval of length>1 (pass counts at deterministic endpoints, which are a.s. unoccupied). It is unbounded both ways and all consecutive distinct-support gaps are at most one. For each fixed length-one open interval the count is consequently >=1 a.s. because deterministic endpoints have no atoms; its expected count is <=1. For a countable dense family of translates these counts equal one, forcing a simple translate of Z with every gap exactly one. Stationarity gives uniform phase modulo one. This proves the claimed weak clock law.

Thus the full ideal deterministic radial profile and the exact fixed-depth shortness cap are consistent with maximal non-Sine clock rigidity. This comparator is a coherent phase obstruction, separate from the earlier exact short-native-prefix comparator that had a nonsharp radial profile. It is not the literal kick and does not establish a failure for randomly Gaussian-optimized weights. In particular the actual current-state signed tests cannot follow from abstract radial assumptions alone.

Attribution: Killip--Nenciu, Matrix models for circular ensembles, arXiv:math/0410034, Proposition 4.2 (4.4), printed p.15 / PDF page 15, supplies the independent CUE Verblunsky law (beta=2); their (4.7) gives the familiar full angle-and-weight Jacobian, not the half-depth fixed-support one in (1). The standard finite CMV and OPUC recurrences/paraorthogonal simple-root fact are also the same as in the maintained deterministic CMV terminal and Gaussian-depth sources; no priority is claimed for them or for CUE independent-coefficient law. The exact fixed-support Jacobian and entropy, Fejer consequence, and explicit monotone coherent-array proof are the stated additions.
