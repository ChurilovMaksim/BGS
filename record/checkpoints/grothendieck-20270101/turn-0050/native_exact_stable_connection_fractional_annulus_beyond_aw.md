# Exact stable connection generator retains the actual fractional annulus beyond the Gaussian Planck cutoff

**Scope.** The stable leaf derivative is a genuine bounded selfadjoint matrix, not a chosen semiclassical quantization. Its ordinary Weyl Fourier covariance has a classical fractional annular lower at scales exceeding √N, via previously established normalized-HS Egorov (TRACE1303). This does **not** yet show that near invariance under true integer closed holonomies gives the corresponding additive connection energy. An open leaf connection must not be silently identified with a closed physical pulse.

## 1. Exact generator and its principal scalar

Use the exact scalar-free physical-center chart of `native_scalar_free_dual_holonomy_coordinate_dictionary.md`: base y in winding units, physical shift a=y/N. The actual translated unitary is \(U(y)=\exp(iN\tau A(Ly)) M\), with translated Hamiltonian symbol \(g(z+Ly/N)\). It is projectively \(T_{-Ly/N} U(0) T_{y/N}\) in the fractional charts; scalar choices disappear in adjoint action. Use F=Φτ L in this convention (conjugate to LΦτ by the fixed integral L). Let e be the real stable unit eigenvector of L, ℓ_e the linear Hamiltonian for displacement e in the actual Weyl convention (including its harmless fixed \(2\pi\) normalization).

Define the selfadjoint instantaneous input derivative

```math
D_N(y)=\frac1i U(y)^*\partial_e U(y).
```

Here \(\partial_e\) is with respect to the winding-unit base y; the 1/N from symbol translation cancels the N in the exponential. Exact Duhamel gives

```math
D_N(y)=\tau M^*\int_0^1 e^{-iN\tau t A(Ly)}
 \operatorname{Op}_N(\partial_{Le}g(\cdot+Ly/N))
 e^{iN\tau t A(Ly)}\,dt\, M
```

with the consistent chart orientation. It is uniformly bounded in op norm. Fixed-time exact commutator Egorov gives its principal smooth symbol with normalized-HS error O(N^-2), uniformly a. This principal input generator is, with the same Hamiltonian normalization,

```math
d_y(z)=\ell_e(z+a)-\ell_{Le}(F(z+a))
     =-\lambda^{-1}\ell_e(F(z+a)-L(z+a)).
```

To see the equality independently of any nonperiodic quantization, differentiate the translated classical map \(T_{-La} F T_a\) in direction e. The input infinitesimal Hamiltonian is the initial translation generator minus the final translation generator pulled back by F; since Le=λ^-1e and \(\ell_e L=\lambda\ell_e\), its affine parts cancel. The smooth resulting periodic Hamiltonian equals the Duhamel integral: differentiate the kick composition in its physical shift and integrate the Hamilton vector field along the fixed kick flow. Its additive constant is fixed by the exact scalar-free translated kick convention, or equivalently may be subtracted since only commutator energy is used. No globally defined affine torus operator is invoked.

With \(P_j(y)=U(L^{j-1}y)\cdots U(y)\), the actual relative stable transport is \(S(y+te,y)=\lim_{q\to\infty}P_q(y)^*P_q(y+te)\). The true stable connection derivative

```math
\mathcal A_N(y)= i\,\partial_t S(y+te,y)|_{t=0}
 =-\sum_{j\ge0}\lambda^{-j}P_j(y)^*D_N(L^j y)P_j(y)\tag{1}
```

is an exact uniformly convergent selfadjoint operator series. Indeed differentiate the finite product: its jth factor derivative carries λ^-j because e is stable. The derivatives and their tails are uniformly summable in op norm; fixed higher derivative bounds of the local translated kick in these winding units also make the differentiated limits legitimate. The scalar-free convention gives exact integer base covariance \(\mathcal A_N(y+b)=G_b\mathcal A_N(y)G_b^*\) for integer b, up to scalar terms immaterial to commutators.

The classical maps in the translated cocycle telescope: the physical map from y to L^j y is \(T_{-L^j a}F^jT_a\). Hence the principal scalar of the jth summand of (1) is \(+\lambda^{-j-1}\ell_e(F-L)(F^j(z+a))\) with the periodic lift forcing understood. Its sum is exactly \(u_e(z+a)=\ell_e(h(z+a)-(z+a))\) by the structural conjugacy equation. Opposite consistent choice of ℓ_e changes the harmless sign of the whole operator and scalar.

## 2. Actual ordinary-Weyl approximation at sub-N^-1/2 normalized HS error

Credit prior TRACE1303, `native_critical_winding_good_center_holonomy_tail.md`, equations (critical-tail-1)--(critical-tail-3). The exact finite-support sine commutator remainder gives for any fixed smooth forcing f and all signed dates j up to J=.6 logλ N (indeed below 2/3 with a fixed margin)

```math
\|U^{-j}\operatorname{Op}_N(f)U^j-
 \operatorname{Op}_N(f\circ F^j)\|_{2,N}
 \le C N^{-2}\Lambda^{3j}.
```

The same proof is uniform for the scalar-free shifted cocycle: the symbols are translated by their base coordinates at each step, the finite Hamiltonian coefficients change only by unit phases, and the classical composition is the telescoping translated F^j, with the same derivative growth bounds. The fixed-time D_N principal error is O(N^-2) uniform as above. Sum the weighted errors in (1), and truncate at J:

```math
\mathcal A_N(Na)=\operatorname{Op}_N(u_{J}(\cdot+a))+
 O_{2,N}\!\big(\lambda^{-J}+N^{-2}\sum_{j<J}\lambda^{-j}\Lambda^{3j}\big)
 =\operatorname{Op}_N(u_J(\cdot+a))+O_{2,N}(N^{-.6+o(1)}).\tag{2}
```

Here \(u_J(z)=\sum_{j<J}\lambda^{-j-1}\ell_e(F-L)(F^jz)\) is smooth with \(\|u_J-u_e\|_\infty\le C\lambda^{-J}\). The second error in (2) is in fact O(N^-.79) with the certified literal derivative exponent \(\log\Lambda/\log\lambda=1+10^{-70}\). These are **ordinary Weyl** symbols, not Gaussian/anti-Wick approximants.

For each fixed s, \(\|u_J\|_{H^s}\le C_s(1+J)\Lambda^{sJ}\) (a cruder upper bound suffices). Consequently the raw Fourier ℓ¹ tail at |k|≥cN is superpolynomially small by choosing s large (using the dimension-two weighted Cauchy bound), since \(\Lambda^J<N^{.61}\). Thus on centered residues \(|k|\le N^{.61}\) the ordinary coefficient of the truncated symbol is \(\widehat u_J(k)e(k\cdot a)\) with aliases negligible uniformly a. Alternatively continuous a-Fourier orthogonality distinguishes all the raw aliases exactly.

## 3. Native annular energy in the genuine connection family

Write \(c_{N,k}(a)=\operatorname{tr}_N(T_k^*\mathcal A_N(Na))\), with the correct fixed ordinary-to-periodic unit alias signs on the central representatives. Fix β just above 1/2 but below .6, \(r=N^{-\beta}\), and fixed small κ,ε in the actual entropy annulus theorem. Its region \(D_r(v,w)\) has |k|≤C/r and both |k·v|,|k·w|≥r^{-1+κ}. It lies in centered labels for all sufficiently large N. If β(1+d+3ε)/2<.6, the total coefficient ℓ² error (2) plus \(\|u_J-u_e\|_2=O(N^{-.6})\) is of lower order than the actual classical annulus norm. Hence uniformly in a and the two directions,

```math
\sum_{k\in D_r(v,w)} |c_{N,k}(a)|²
 \ge c\,r^{1+d+3\varepsilon}.\tag{3}
```

For β close enough to 1/2, \(w_N=r^{1+d+3\varepsilon}\gg N^{-1}\). Likewise the *pointwise* mixed-increment theorem can transfer its scalar Fourier norm lower to the actual connection coefficients at scales r≥N^-β with exponent α<2 and error o(√w_N), by the same triangle inequality for Fourier coefficient norms multiplied by the bounded two phase-difference masks. This supplies genuine quantum coefficients above √N, unlike AW smoothing. It does not by itself give characteristic flatness of their normalized weight or a low-rank full additive graph.

For any operator family the exact positive base-averaged commutator form of \(\operatorname{Op}_N(u_J(\cdot+a))\) decomposes into the raw weights \(|\widehat u_J(k)|²\) by Haar a-orthogonality. Approximation (2) is in normalized HS, not operator norm. On a test operator X of op norm≤C, its normalized commutator discrepancy is controlled by \(C\|\mathcal A_N-\operatorname{Op}_N(u_J)\|_{2,N}\), so even the squared defect error is o(N^-1) in that bounded-op class. On arbitrary normalized-HS test operators, no such inference is made; their op norm can grow with N. Alternatively for vectors in physical tensor representation with quantitatively flat one-leg marginal, one may try a marginal-density argument, but the needed rate has to be proved.

## 4. The open connection versus actual closed-pulse boundary

The true fixed-base integer winding is \(H_b(y)=S(y+s_b,y)G_b T(y+u_b,y)^*\) with b=s_b−u_b. Exact leaf composition and deck covariance imply the finite shifted-winding identity

```math
H_{b+c}(y)H_b(y)^*=
 \mathrm{phase}\,S(y+s_b,y)H_c(y+s_b)S(y+s_b,y)^*.\tag{4}
```

This follows by splitting stable and unstable transports into two same-leaf factors, moving the deck G_b through the unstable factor at y+u_b to y+s_b, and canceling H_b. Thus near invariance under a full true integer loop library does provide transported *closed* loop tests at many shifted stable bases (and the corresponding unstable version by reversing the order). The projected integer stable component is dense, with a polynomial approximation budget from the quadratic irrational linear direction.

But (4) still conjugates by the true stable transport and contains H_c, not its open stable connection derivative \(\mathcal A_N\). Removing that conjugation or deleting the opposite unstable transport and deck is not legitimate. In particular no inference that true integer holonomy near-invariance implies \(\langle w_N L_{p_N}\psi,\psi\rangle=o(N^{-1})\) for the broad connection covariance has been proved. A successful extraction must control these real leaf transports, base dependence, and the HS-to-test-vector norm budget. This is now a more concrete candidate than an anti-Wick scalar approximation, but the full actual collective near-invariance problem, Half, J₂ and BGS remain open.
