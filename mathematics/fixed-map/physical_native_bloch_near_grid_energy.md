# Near-grid-scale equidistribution of positive compatible Bloch return energy

**BGS-TRACE-502 (scoped).**

Fix the original native model, literal \(\tau=10^{-80}\), odd \(N\ge3\), \(m\ge N\). Set \(T=S^T\), \(\lambda=3+2\sqrt2\), and let
\[
 \Theta_m=\{\theta\in\mathbb T^2:(T^m-I)^T\theta=0\pmod{\mathbb Z^2}\},\qquad
 M=|\Theta_m|=\lambda^m+\lambda^{-m}-2 .
\]
At every compatible boundary twist \(\theta\) the physical \(m\)-step return is an inner automorphism of that finite matrix fiber; let its positive adjoint trace be \(F_{N,m}(\theta)=|\operatorname{Tr}V_{\theta,m}|^2\), independent of the scalar phase chosen for its implementing unitary. At \(\theta=0\) this is exactly \(|\operatorname{Tr}U_N^m|^2\). Define positive measures
\[
    \mu=M^{-1}\sum_{\theta\in\Theta_m}F_{N,m}(\theta)\delta_\theta,\qquad
    \nu=M^{-1}\sum_{\theta\in\Theta_m}\delta_\theta .
\]
They are a positive energy measure and the uniform compatible counting measure; \(\mu\) is not artificially normalized by its total mass.

* With \(R=\lfloor e^{4m/5}/(3N)\rfloor\), the normalized product Fejér-weighted mean of \(F_{N,m}\) of bandwidth \(R\), at **every** center \(\theta_0\in\mathbb T^2\), equals \(1+O(e^{-m/20})\). The denominator at every center is exactly one in the counting normalization \(\nu\).
* For every sequence of axis-parallel twist rectangles whose **two side lengths** both grow relative to \(m N e^{-4m/5}\), their ordinary, sharply restricted mean of \(F_{N,m}\) tends to one uniformly in the center. In particular for every fixed \(\kappa<4/5\), this holds uniformly for all side lengths at least \(e^{-\kappa m}\). These rectangles still contain many compatible points.
* The global average is \(1+O(e^{-22m})\). The considerably finer statement above distributes that energy at exponentially short *boundary-twist* scales, not at a spectral frequency window within a single untwisted quantization.

No assertion is made for one grid point, for \(F_{N,m}(0)\) pointwise, or for a fixed choice of nonzero twist under every clock. Compatibility and the return implementer depend on \(m\). A rough lattice mesh scale is \(M^{-1/2}\asymp e^{-(\log\lambda)m/2}\), with \((\log\lambda)/2\approx0.881\), finer than the windows here. The result is not CUE, Sine-kernel convergence, nor an interpretation of the coherent subset as probabilities of individual Weyl paths.

## Derive the Fourier relation on the correct fibers

Use the integer Weyl algebra with generators \(E_v\) and product \(E_v E_b=e^{-\pi i\sigma(v,b)/N}E_{v+b}\), \(E_v^*=E_{-v}\). On summable coefficient sequences its product is defined by absolutely convergent twisted convolution. The physical adjoint automorphism is
\[
   \mathfrak A(E_v)=e^{iN\tau A}E_{Tv}e^{-iN\tau A},\qquad A=\sum_n\widehat g_n E_n .
\]
It preserves involution, and the lattice map preserves the product since \(\det T=1\). Its coefficient matrix after iteration is precisely the [integer unitary cover](physical_native_weyl_small_deck_classes.md), as follows by expanding the true exponential commutator. For a real lift of \(\theta\) use the matrix representation
\[
       \pi_\theta(E_v)=e(\theta\cdot v/N)W_v,qquad
       \pi_\theta(E_{Nn})=(-1)^{N n_1n_2} e(\theta\cdot n) I .
\]
Changing the lift of \(\theta\) by an integer alters the representation by an inner Weyl conjugation, or equivalently leaves its central character unchanged. The quotient by these central values is exactly \(M_N(\mathbb C)\): all generators reduce to a single residue label times the scalar from the central relations, and the resulting \(N^2\) ordinary Weyl matrices are linearly independent. The same coefficient folding is continuous for the summable series used here.

Since \(\mathfrak A^m(E_{Nn})=E_{NT^m n}\) and \(T\equiv I\pmod2\), precisely \(\theta\in\Theta_m\) preserves this specified central character. Then \(\mathfrak A^m\) and its inverse descend to a unital star-automorphism of the finite matrix quotient, hence are implemented by a unitary up to scalar. This last finite-dimensional fact also follows by mapping orthogonal rank-one matrix units to matrix units and choosing their basis phases consistently. At zero twist the automorphism is the actual \(\operatorname{Ad}(U_N)^m\). This derives the relevant return directly, in line with the earlier [plane/Bloch winding dictionary](winding_spectral_readout_20261203.md); separate ordering/sign conventions need not be guessed from an analogy.

Take the adjoint trace using the orthonormal finite Weyl basis, including the \(\theta\) carrier phases. Returning from lift \(\alpha\) to \(\alpha+Nw\) contributes the endpoint factor \(\epsilon_N(\alpha,w)e(\theta\cdot w)\) from the ordinary-half-shift alias, with \(\epsilon_N\) as in the [deck proof](physical_native_weyl_null_deck_class.md). For compatible \(\theta\), the character \(e(\theta\cdot w)\) depends only on the class modulo \((T^m-I)\mathbb Z^2\). Rearranging the absolutely convergent finite-time expansion by its unique specified-representative lift gives
\[
        F_{N,m}(\theta)
          =1+\sum_{[w]\in\mathcal D_m} e(\theta\cdot w) C^\perp_{[w]},                \tag{1}
\]
where \(C^\perp_{[w]}\) is the signed native deck subtotal with the identity removed. Thus finite group Fourier orthogonality identifies \(\widehat\mu(k)=\mathbf1_{[k]=0}+ C^\perp_{[k]}\). Similarly \(\widehat\nu(k)=\mathbf1_{[k]=0}\). The summability of the coefficient at \([0]\) may use the stronger weight (2) in the [large-radius theorem](physical_native_weyl_deck_eighty_percent.md): no endpoint loss on a periodic lift, so \(|C^\perp_{[0]}|\le A'e^{-22m}\).

For \(\|k\|_\infty\le R\), \(r(Nk)\le2NR<e^{4m/5}\). These are distinct deck classes by the separation lemma there. Therefore
\[
 \sum_{\|k\|_\infty\le R}|\widehat\mu(k)-\mathbf1_{k=0}|\le C e^{-m/20},
 \qquad \widehat\nu(k)=\mathbf1_{k=0}\quad(\|k\|_\infty\le R).                        \tag{2}
\]
For any bandwidth-\(R\) trigonometric polynomial, the absolute integration error against Haar is thus at most \(C e^{-m/20}\max|\widehat P(k)|\), uniformly under translation of its argument.

## Positive windows and true sharp boxes

The one-dimensional Fejér kernel \(\mathcal F_R(x)=|\sum_{j=0}^R e(jx)|^2/(R+1)\) has mean one, frequency support \([-R,R]\), and coefficients \(1-|k|/(R+1)\) there. Its nonnegative product in the two coordinates has the same properties with coefficient bounded by one; (2) proves the stated weighted mean and its exact counting denominator.

For sharp boundaries, take \(s=m\), \(L=\lfloor R/s\rfloor\) (large \(m\)), and let \(K\) be the one-dimensional kernel proportional to \(|L^{-1}\sum_{j=0}^{L-1} e(jx)|^{2s}\), normalized to Haar mass one. It has degree at most \(s(L-1)\le R\), is even and positive, and each Fourier coefficient has modulus at most one. For clarity its normalization and its usable tails can be estimated without a quadrature assumption. For \(|x|\le1/(10L\sqrt{s})\) the real component after its midpoint phase rotation is at least \(1-\pi^2/(200s)\), by \(\cos y\ge1-y^2/2\); raising to \(2s\) costs at most a fixed factor. Thus the raw integral is \(\ge c/(L\sqrt{s})\). For \(\Delta=5/L\le|x|\le1/2\), the sine quotient is at most \((2L|x|)^{-1}\). Integrating that power and dividing by the integral bound gives at most \(C\sqrt{s}(2s-1)^{-1}10^{-2s}\) for the normalized tail (a fixed multiplier 5 is harmless). The two-dimensional product \(G=K\otimes K\) has mass at most \(\epsilon=O(e^{-4m})\) outside the centered square of coordinate radii \(\Delta\).

For a rectangle \(J\) on the torus, let \(J^+,J^-\) extend or shrink each side by \(\Delta\) at each end, clipping to the full circle or the empty interval when required. For full-circle sides one may leave them unchanged. Positivity gives
\[
 (\mathbf1_{J^-}*G)-\epsilon\le\mathbf1_J
              \le (1-\epsilon)^{-1}(\mathbf1_{J^+}*G).
\]
Endpoint conventions at a sharp edge do not affect these inequalities, since the kernel is continuous. The Fourier coefficients of each smoothed indicator are bounded by the **area of its rectangle**. Applying (2) to these polynomials and using \(\mu(\mathbb T^2)\le1+Ce^{-m/20}\), with \(\delta=Ce^{-m/20}\), yields
\[
 (1-\delta)|J^-|-\epsilon(1+\delta)
        \le\mu(J)\le (1+\delta)|J^+|/(1-\epsilon).
\]
The same inequalities with \(\delta=0\) apply to \(\nu\). If both side lengths are \(\gg\Delta\) **with their ratios to \(\Delta\) tending to infinity**, their areas change by a vanishing relative fraction under these modifications. Moreover \(\epsilon\ll\Delta^2\), while \(\Delta=O(mN e^{-4m/5})\). Both \(\nu(J)/|J|\) and \(\mu(J)/|J|\) hence tend to one uniformly in the specified regime. Their ratio is the asserted sharp local mean. Replacing the area factor in the Fourier estimate by an additive \(O(e^{-m/20})\) would *not* suffice for these exponentially tiny rectangles.

The [finite control](../../computations/verification/replay_native_strong_deck_bloch.py) checks character inversion, ordinary-half-shift signs, and positive kernel normalization on finite compatible test cases. The native all-clock operator estimates and their scope are those of the cited proofs.
