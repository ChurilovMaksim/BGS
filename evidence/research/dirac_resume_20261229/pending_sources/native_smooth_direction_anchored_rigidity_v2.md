# Arbitrary smooth perturbation directions and anchored microscopic transport at the literal map

**Scope and priority first.** For the *scalar* literal direction $B_N=A_N$, [TRACE416](physical_parametric_eigenphase_transport.md) already proves the $o(\sqrt{\log N})/N^2$ coupling scale and weak endpoint transfer with a stronger Gaussian matching bound; [TRACE420](physical_parametric_eigenphase_path_tightness.md) proves tightness of the entire scalar path at the critical scale, its log-modulus and the visitor identity, and [TRACE428](physical_mesoscopic_phase_velocity_current.md) even localizes its scalar velocity/current pressure in spectral arcs. The scalar weak transfer and scale, the path matching mechanism, and visitor identity are **prior**, not new. The statement below works in every fixed smooth Hermitian direction, generally not the physical generator. It gives an anchored (against a prescribed center parameter, not all pairs in an interval) mean-square supremum and a Lipschitz-test bound with no modulus logarithm. In the native scalar direction these anchored estimates already follow directly from the velocity energy proved by TRACE416/420. The accompanying ordered-lag result makes explicit the deterministic entire-spacing and Palm transport in these general directions.

**Actual weak spectral result, not a phase-averaged surrogate.** Let $U_N=e^{iN\tau A_N}M_N$ be the original zero-characteristic map with $\tau=10^{-80}$ and all odd $N$. More generally than a coupling change, fix *one* real smooth ordinary torus symbol $b$, its Hermitian torus quantization $B_N=\operatorname{Op}_N(b)$, and $\bar b=\int_{\mathbb T^2}b\,dm$ for normalized area. The prior literal generator case $B_N=A_N$ is recovered by using its fixed ordinary symbol with the raw midpoint Fourier signs (its mean is exactly zero by the nonzero Fourier support); in that case the family below is **exactly** the physical family $U_N(\tau+s/N^2)$ with no splitting error. Let
$$
 W_N(s)=e^{is B_N/N}U_N,\qquad |s|\le S_N,\qquad 1\le S_N=o(\sqrt{\log N}).
$$
There is a continuous labelling of the actual eigenvalues $e^{i\theta_j(s)}$ by lifted phase branches such that, with the *full path* unfolded displacement after common scalar drift
$$
 D_j=\sup_{|s|\le S_N}\left|\frac{N}{2\pi}\bigl(\theta_j(s)-\theta_j(0)\bigr)-\frac{s\bar b}{2\pi}\right|,
$$
one has a uniform deterministic estimate
$$
                 \frac1N\sum_{j=1}^N D_j^2\le C_b\frac{S_N^2}{\log N} .                              \tag{1}
$$
The normalization is angular radians for $\theta$, one physical circle coordinate for origins below. In particular typical true levels move by $o(1)$ **in units of a mean level spacing** after recentering, even for an unbounded interval of $s$. In operator norm alone the unfolded bound would be $O(S_N)$, which need not even stay bounded. The exponent $1/2$ of the logarithm is what this variance argument gives; no optimality claim.

For $X$ uniform on the **single common physical origin** in $\mathbb R/\mathbb Z$, form the original full periodic local point process and its recentered perturbed path
$$
 \Xi_N^s=\sum_{j=1}^N\sum_{a\in\mathbb Z}
    \delta_{\,N(\theta_j(s)/(2\pi)-X+a)-s\bar b/(2\pi)} .
$$
For each compactly supported Lipschitz $f$ one has
$$
 \mathbb E_X\sup_{|s|\le S_N}|\langle f,\Xi_N^s-\Xi_N^0\rangle|
 \le C_{b,f}\left(\frac{S_N}{\sqrt{\log N}}+\frac{S_N^2}{\log N}\right)=o(1).                  \tag{2}
$$
In particular the entire true local spectral process, uniformly along this path, is asymptotically stationary after its deterministic common translation in the **vague local topology**. For any choice $|s_N|\le S_N$, the original undeformed spectrum and $W_N(s_N)$ have exactly the same subsequential weak local laws: undoing the deterministic centering does not change a single marginal under the common Haar origin. This does not claim total variation for point processes (even tiny deterministic movements can give singular laws), equality of individual spacings, or convergence of unbounded factorial moments. If the literal limiting process is Sine$_2$, so is each of those perturbed marginals, and conversely. No such identification is assumed or proved here.

## Uniform variance at the distinguished closed map

The logarithmic quantum-ergodicity variance mechanism is standard, not claimed as new: see R. Schubert, [*On the rate of quantum ergodicity for quantised maps*](https://doi.org/10.1007/s00023-008-0395-3), especially the perturbed hyperbolic torus map estimate; [author's paper](https://people.maths.bris.ac.uk/~marcvs/publications/rate_maps_revised_final.pdf). We spell out the uniform extension used here to bases of the changing matrices: do **not** substitute a fixed-eigenbasis variance bound at each unverified different classical map. For the actual $U_N$ the precise ordinary two-torus map and the required exponential area mixing and logarithmic-time Egorov assumptions are checked in `native_polynomial_commutant_gap.md`, notably the calculation of (Q2); see also the torus class in S. Nonnenmacher, [*Entropy of chaotic eigenstates*](https://arxiv.org/pdf/1004.4964), §5.2 example (3). The checkerboard raw-to-ordinary signs are unchanged for all odd $N$. Directly, the quantization of the fixed Hamiltonian flow and its metaplectic composition has fixed-derivative Egorov error $O_b(N^{-1}e^{C_b |t|})$; the smooth Anosov map has exponentially decaying correlations of the fixed centered symbol with itself, and derivatives of fixed order of its $t$-iterates grow at most exponentially. These are the only classical inputs.

Write $H=B_N-\bar b I$, $h=b-\bar b$, and $\overline H_T=T^{-1}\sum_{t=0}^{T-1}U_N^{-t}HU_N^t$. Take $T=\lfloor c\log N\rfloor$ with $c>0$ small and fixed. By trace cyclicity,
$$
 \frac1N\operatorname{Tr}(\overline H_T^*\overline H_T)
  =\frac1{T^2}\sum_{t,u<T}\frac1N\operatorname{Tr}(H U_N^{-(u-t)}H U_N^{u-t})
  \le C_b/T+O_b(N^{-\eta}) .                                                          \tag{3}
$$
Indeed Egorov replaces the evolved $H$ by the quantization of $h\circ F^{u-t}$ (or the inverse orientation) with uniform $O_b(N^{-1}e^{C_bT})$ error. For two smooth torus symbols the normalized trace of their Weyl product equals their integral pairing up to a finite higher-derivative bound times $O(N^{-1})$: by the exact Fourier-Weyl trace, only frequency sums that are multiples of $N$ occur, the zero sum gives the unphased pairing, and the others are Fourier tails. Splitting at frequency $N/3$ and using finitely many derivatives gives that stated power bound, including the sign/alias factors of modulus one. For evolved symbols those seminorms grow only $e^{C_bT}$. Shrinking $c$ leaves $O_b(N^{-\eta})$ for some $\eta>0$. The correlation bound $|\int h(h\circ F^v)dm|\le C_b e^{-c_b|v|}$ sums in the triangular double average to $O_b(1/T)$. This proves (3) for the *unperturbed* true closed map.

For all $|s|\le S_N$, every normalized eigenvector $v$ of $W_N(s)$ is a quasimode of this same $U_N$, at its own eigenphase, with norm error
$$
 \|(U_N-e^{i\theta})v\|\le\|W_N(s)-U_N\|\le S_N\|B_N\|/N .
$$
Telescope powers to $T$: the difference between $\langle H\rangle_v$ and $\langle\overline H_T\rangle_v$ is at most $C_b T S_N/N$, uniformly in the vector and phase. Hence, for *every* orthonormal eigenbasis $v_j(s)$ of $W_N(s)$,
$$
 \frac1N\sum_j |\langle v_j(s),H v_j(s)\rangle|^2
 \le 2N^{-1}\operatorname{Tr}(\overline H_T^*\overline H_T)+C_b T^2 S_N^2/N^2
 \le C'_b/\log N .                                                                     \tag{4}
$$
Only Bessel/Cauchy on the full ONB is used; this remains true at degeneracies and uniformly in $s$. The argument in fact gives (4) whenever the perturbation drift $TS_N/N$ is $O((\log N)^{-1/2})$, but the final path rigidity uses $S_N=o(\sqrt{\log N})$.

## Transport of real eigenphase branches and control of entering outliers

For each finite $N$ this is a real analytic one-parameter family of unitaries. On any small parameter interval take an analytic Hermitian logarithm on spectral arcs disjoint from a cut absent at the center; finite-dimensional Rellich diagonalization yields real eigenphase branches and an orthonormal eigenbasis for them. Patch on the compact real interval, relabelling and adding multiples of $2\pi$ at seams; the resulting branches are continuous, absolutely continuous and piecewise analytic. Isolated crossings do not invalidate integration; within persistent multiple blocks one can diagonalize the compressed derivative, and the variance bound is valid for *any* orthonormal basis of a true eigenspace. Differentiating $W_N(s)v_j=e^{i\theta_j}v_j$ where the branch is differentiable and using $W_N'=(i/N)B_N W_N$ gives
$$
                 N\theta'_j(s)=\langle v_j(s),B_Nv_j(s)\rangle .                          \tag{5}
$$
Thus exact physical coupling differentiation carries one and only one factor $N$ before reparametrization by $s=N^2\delta\tau$. No gap denominator enters; no simplicity or absence of crossings is required. Since $D_j\le(2\pi)^{-1}\int_{-S_N}^{S_N}|\langle v_j(s),H v_j(s)\rangle|ds$, integral Cauchy--Schwarz and (4) give (1). This controls one supremum for each physical label before summation, not only endpoint matching.

Finally choose $T_f$ with $\operatorname{supp}f\subset[-T_f,T_f]$. For a label with displacement $D_j$, a fixed period translate contributes to the supremum of the test difference only when its initial position lies within $T_f+D_j$ of the origin; its magnitude is bounded by $\operatorname{Lip}(f) D_j$. Periodize and integrate the single common origin over a length-$N$ interval in unfolded units. The expected number of relevant translates of that label is exactly $2(T_f+D_j)/N$, hence
$$
 \mathbb E_X\sup_s|\langle f,\Xi_N^s-\Xi_N^0\rangle|
 \le 2\operatorname{Lip}(f) N^{-1}\sum_j D_j(T_f+D_j).
$$
Equation (1) gives (2). In particular labels that start outside the observed window and sweep into it are included, even if clustered. A countable bounded-Lipschitz compactly supported determining family with the usual sum of truncated distances yields convergence in probability for the supremum of a metric inducing the vague topology. This remains a statement about the **unmarked unaveraged unitary spectrum**; the sole expectation is the permitted origin. It neither evaluates $V_N$ at the distinguished pin nor licenses transferring a smooth-coupling average outside the stated supercritical microscopic range.

**Provenance.** The concluding estimate uses the same periodic-visitor mechanism as TRACE420 (4), here in its simple anchored bound. TRACE416's genuine Gaussian endpoint estimate is stronger than the second moment in the native generator direction, and its velocity proof and TRACE420 (2) also imply that direction's anchored comparison; TRACE420's two-time modulus estimates a different, stronger supremum across *all* pairs in a parameter interval. TRACE428 controls scalar velocity and current with additional spectral localization not claimed here. The present proof uses only the literal classical map, for arbitrary fixed smooth Hermitian perturbation directions, and does not require verifying a uniform classical family for the perturbing trajectory. TRACE115 is general norm/Schatten perturbation control, while TRACE1056 gives distinct algebraic instantaneous velocities when $7\nmid N$, not a lower bound on their separation. No claim of historical priority is made for quantum variance, ordered Hermitian perturbation theory, the scalar radius, or general parametric spectral stability.
