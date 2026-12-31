# Two-sided global trace Ornstein-Uhlenbeck law and finite-age retrospective fluctuations for arbitrary circular heat sources

**Scope.** Full finite-dimensional global Fourier fluctuations of circular Dyson heat at bounded macroscopic Brownian ages; no moment assumptions on the initial sequence beyond tightness of a finite trace family (which itself can be recovered from terminal tightness). The source can be an arbitrary random unitary spectrum of size N, with arbitrary multiplicities, independent of the subsequently applied Brownian heat. The result is not microscopic Sine₂ and does not infer a rate for the native BGS pin.

Use the spacing-one model with microscopic time t, macroscopic time u=t/N, and T_k(v)=Tr U(v)^k (un-normalized). Let Q_N be CUE. For u_N in [0,C] with u_N→u, define X_{N,k}=T_k(0) and Y_{N,k}=T_k(u_N).

**Theorem.** For any fixed integer K≥1 the following hold.

1. Tightness of (X_{N,k})_{k≤K} is equivalent to tightness of (Y_{N,k})_{k≤K}. The equivalence does not assume tightness of traces above K.
2. If the families of traces up to 2K are tight at either endpoint, then jointly for k≤K, the heat transports every subsequential source law X to the law
   Y_k=e^(−2π²ku) X_k+√[k(1−e^(−4π²ku))] Z_k,
   where Z_1,...,Z_K are independent circular standard complex Gaussians, independent of X. The statement is joint with the original traces; it is valid for t=0 and the degenerate Gaussian at u=0. More generally the convergence holds as a process on any fixed macroscopic compact interval when the initial trace vector converges.
3. Suppose, at bounded u_N, the common-rotation-averaged terminal global trace vectors of every fixed order converge to the independent Haar Gaussian family (variance k for mode k). This is in particular forced by full TV convergence to CUE, after even an arbitrary sample-dependent common rotation. Then the common-rotation-averaged initial global trace vectors of every fixed order already converge to the same Haar Gaussian family. Conversely this property of the initial vectors propagates to the terminal vectors. No full spectral TV converse is asserted from finitely many traces. If the terminal convergence is unrotated, the same equivalence holds unrotated.

This gives a global, non-tautological finite-age retrospective test for arbitrary random source laws and an exact explanation why no bounded macroscopic heat can create all Haar global fluctuations from any deterministic source merely by adding one common random phase.

## 1. Exact triangular stochastic equations and endpoint tightness

The exact trace equations from the deterministic global-TV theorem (companion source general_deterministic_circular_heat_global_tv_threshold.md) are
dT_k=−a_k T_k du−(a_k/N)∑_{l=1}^{k−1} T_l T_{k−l} du+dM_k, a_k=2π²k.
The complex brackets are
d⟨M_k,overline M_l⟩=4π²kl T_{k−l}/N du,
d⟨M_k,M_l⟩=−4π²kl T_{k+l}/N du,
with T_0=N, T_{−j}=overline T_j.

Put L_k(v)=∫₀^v e^(a_k w)dM_k(w). Its complex total bracket on [0,C] is bounded by the fixed constant 4π² k² C e^(2a_k C), without knowledge of the other modes. Thus sup_{v≤C}|L_k(v)| is uniformly tight by the martingale L² maximum inequality. The integrating factor gives
e^(a_k v) T_k(v)=T_k(0)+L_k(v)−(a_k/N)∫₀^v e^(a_k w)∑_{l<k}T_l(w)T_{k−l}(w)dw.  (1)

For k=1 the forcing is zero. If either initial or terminal T_1 is tight, both are tight and sup_{v≤C}|T_1(v)| is tight, since |T_1(0)|≤e^(a_1 C)|T_1(u_N)|+sup|L_1| for the backward implication. Proceed by induction: suppose sup norms of all lower modes are tight. Then the integral forcing in (1), uniformly over v≤C, is o_P(1), from the fixed finite number of products of tight variables divided by N. If T_k(0) is tight it follows that its sup norm up to C is tight (and terminal tight); if T_k(u_N) is tight, solve (1) at u_N and use the same bounded exponential, martingale and forcing to get initial tightness and hence uniform tightness. This proves part 1 and the stronger, uniform path conclusion. In particular with terminal tightness up to 2K, every trace up to 2K divided by N vanishes uniformly on the fixed compact time interval in probability.

## 2. Joint Gaussian noise, independent of the entire initial spectrum

For each k≤K and a fixed terminal u_N set
W_{N,k}=∫₀^{u_N} e^(−a_k(u_N−v))dM_k(v).
The complex mixed bracket of these integrals is
4π²kl ∫₀^{u_N} e^(−a_k(u_N−v)−a_l(u_N−v)) T_{k−l}(v)/N dv.
For k=l this is exactly k(1−e^(−4π² k u_N)); for k≠l it tends to zero in probability by uniform tightness. Every nonconjugate bracket tends to zero because k+l≤2K. All brackets are deterministically bounded using |T_j|≤N.

For a real linear combination A_N of the real and imaginary parts of W_{N,k}, the resulting continuous martingale (over v from 0 to u_N with deterministic integrands depending on u_N) has bracket B_N bounded by a fixed constant and convergent in probability to its deterministic Gaussian variance b. For any bounded F_N measurable with respect to the initial source, |F_N|≤1, the exponential martingale identity gives E[F_N exp(iA_N+B_N/2)]=E F_N. Replacing B_N by b costs o(1) bounded uniformly in such F_N, by bounded convergence in probability. Hence
E[F_N e^(iA_N)]−(E F_N)e^(−b/2)→0.                              (2)
This establishes joint convergence with any convergent initial trace distribution: take F_N to be its bounded characteristic function. No independence of initial and terminal trace values is assumed; the limiting driving Gaussian is genuinely independent of the entire initial source sigma field in this sense. Equation (1) now yields part 2. The same calculation for arbitrary finite vectors of observation times uses deterministic piecewise integrating factors, and gives the OU covariance at all times. Uniform process tightness follows from tight initial values, forcing going to zero in uniform norm, and the continuous martingale modulus bound: since the brackets have deterministically bounded rates on [0,C], fourth moments of increments are O(|v−w|²) by the martingale fourth-moment inequality, uniformly N. Thus the usual tightness criterion for continuous paths applies. The preceding finite-time statement alone needs neither path tightness nor representation of limiting Brownian paths.

## 3. Retrospection, rotation quotient and exact Haar fixed point

Fix K and assume terminal joint Gaussian convergence for all finite trace vectors. It supplies terminal tightness up to 2K. Part 1 gives tightness of the initial vector up to K. Pass to any convergent subsequence with limit X. Part 2 gives the terminal law Y with independent Gaussian noise. Let real coordinate vector q range over R^{2K}; write D_u=diag(e^(−a_1u),e^(−a_1u),...,e^(−a_Ku),e^(−a_Ku)), and let C∞ be the diagonal covariance of independent circular Gaussians of variance k in the kth complex slot (each real coordinate variance k/2). The noise covariance is C∞−D_u C∞ D_u. If terminal Gaussian covariance equals C∞ and mean zero, its characteristic function satisfies
φ_X(D_u q) exp[−qᵀ(C∞−D_u C∞ D_u)q/2]=exp[−qᵀ C∞q/2].
All diagonal entries of D_u are positive for finite u. Canceling the nonzero factor and composing with the inverse of D_u gives the Haar Gaussian characteristic function for X, without assuming the initial mean or any moments exist. Every subsequential initial limit is the same; hence the entire family converges. Conversely, if initial trace vectors converge to that Gaussian family in all orders, the same propagation shows terminal convergence, including any bounded u_N (pass to convergent time subsequences).

A common rotation by angle θ maps each T_k to e^(ikθ)T_k. Its action preserves tightness of the vector's modulus. Suppose the terminal law after an arbitrary adaptive common rotation already converges to the joint Haar trace law. Apply a further independent uniform common rotation. The distribution of its angle added to the adaptive rotation is uniform conditional on the entire unrotated outcome, regardless of the adaptive rule. Thus the resulting law equals the independent rotation mixture of the unrotated terminal process. The joint Haar Gaussian law is invariant under that rotation; its convergence under the additional random rotation follows by bounded continuous tests and group averaging. Circular Brownian heat commutes with rotation, so this independently mixed terminal law is the heat applied to the independently rotation-mixed initial source. The foregoing retrospective argument applies to that source, preserving independence from the heat by choosing the initial uniform rotation independently. Conversely any convergence of rotation-mixed initial traces propagates to the independently mixed terminal law. There is intentionally no converse for arbitrary adverse adaptive postrotation of a non-invariant random source.

The Haar Gaussian limit used here is the fixed-order theorem of Diaconis–Shahshahani (1994), Theorem 1, same primary source as global-TV companion. It is not asserted from fixed-trace variance bounds alone; when terminal full TV→0 the trace convergence is a consequence of applying test functions to the actual law and Haar theorem. For a deterministic source, the initial |T_1| is deterministic and is unchanged by any common rotation, so it cannot have a nondegenerate Rayleigh limit along any subsequence with bounded u. This recovers the global-TV lower necessity for arbitrary rotations; the sharper explicit clock upper and rates are in the companion theorem. Native unheated microscopic Sine₂, which is not a statement about global trace randomness, is fully compatible with deterministic global trace moduli and is not ruled out.
