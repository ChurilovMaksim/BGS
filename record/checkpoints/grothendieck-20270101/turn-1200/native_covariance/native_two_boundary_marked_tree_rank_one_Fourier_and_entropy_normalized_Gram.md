# Exact two-boundary marked tree expansion, rank-one root coefficient matrices, and entropy-normalized physical Gram

**Native scope and boundary.** Use the exact literal relay material SHA 285e599fed89355bf2b936c6c39a9d8c9435ea3515180d4ce72ff7a96d61b857 §§28.1,72.4,73.2,74.1,75.1 and §81.3, independently audited by the signed agent. This derives an actual operator-valued marked refinement of its scalar periodic weights, retaining all quantum terms. It provides exact normalized Gram and a pressure-free error transfer for localized auxiliary anti-root shifts. It DOES NOT prove that the local scalar UNI contraction acts with small norm on the entire center-synthesis range, nor the physical paired gap (G), nor full Half/J₂.

## 1. Boundary-dressed unitary map, full compatible twists and exact Fourier norm

Use the relay gauge θ∈Θ_m=ker(R^m−I), R=S^T, m=2h, h≈N, b=(R^m−I)θ. The exact return is
\[
 P_m(\theta)=U(\theta)\cdots U(R^{m-1}\theta)E(b,\theta),\quad
 E(b,\theta)=e([\theta,b]/(2N))H_b,
\]
whose trace T_m is the actual gauge-independent twist trace of (28.1). Split it as P_m=B_0 B_1, with B_0 the first h factors and B_1 the next h factors including E at the end. Write \(\alpha_0=\theta,\ \alpha_1=R^h\theta\).

In each boundary fiber use the dressed ordinary Weyl basis
\[
 F_n(\alpha)=e(\alpha\cdot Jn/N)W_N(Jn),
 \qquad n\in(\mathbb Z/N)^2
\]
with one fixed fundamental set of integer representatives, J the relay fixed symplectic index relabel. Under normalized matrix HS metric this basis is orthonormal, unitary elements; \(F_n^*=F_{-n}\) with the actual negative representative used in a trace. A change of lift by integer k transforms F_n by the same deck conjugation as the boundary operators because the scalar factor changes by the Weyl commutation character. This is exactly the gauge correction in relay §75.1. Thus the following matrix entries descend to the finite compatible twist group independently of the chosen real lift:
\[
 \mathscr L_\theta(a,b')=\operatorname{tr}_N
       (F_a(\alpha_0)^* B_0 F_{b'}(\alpha_1) B_1).
\tag{1}
\]
Here \(b'\) is a boundary Weyl label, not the terminal deck b. This is the matrix, in the two dressed orthonormal bases, of the actual two-sided unitary map on HS(N), \(Y\mapsto B_0 Y B_1\), between boundary fibers. Thus every \(\mathscr L_\theta\) is a genuine \(N^2\times N^2\) unitary. Let \(\ell_\theta=\operatorname{vec}(\mathscr L_\theta)/N\), a physical vector of norm 1 at EVERY compatible θ. With finite Fourier convention of (28.3), root coefficients \(\ell_x\) for \(x\in\mathcal Z_m=\ker(S^m-I)\) satisfy
\[
 \sum_x\|\ell_x\|^2=1,\qquad
 \sum_x\langle \ell_{x+d},\ell_{x+d'}\rangle=\mathbf1_{d=d'}.
\tag{2}
\]
The latter is finite Parseval using the pointwise norm-one identity, not a local scalar Gram hypothesis. At a=b'=0, \(\mathscr L_\theta(0,0)=T_m(\theta)/N\), hence \(\ell_\theta(0,0)=T_m(\theta)/N^2\).

## 2. Exact multiple marked trace tree expansion (two marks suffice)

For fixed lifts n_0,n_h place the Weyl insertions with the phases of F at the two boundaries before all harmonics of their kth kick, in the precise left-to-right time order of (72.4). The complete marked trace \(T_m^{[n_0,n_h]}\) is well defined as above, and
\(\mathscr L_\theta(a,b')=T_m^{[-a,b']}(\theta)/N\).
The following exact coefficient formula extends relay §75.1:
\[
 c_m^{[n_0,n_h]}(x)=c_m(x) E_{n_0,n_h}(x)
       \exp\big(iN[\Psi_m(\tau,1/N;X+\zeta_0+\zeta_h)
                       -\Psi_m(\tau,1/N;X)]\big),\qquad X_t=S^{-t}x .
\tag{3}
\]
Here \(E_{n_0,n_h}\) is the mark-only phase: the linear factors \(e(n_0\cdot x+n_h\cdot S^{-h}x)\) and the self/pair quadratic terms of (72.4). For a single mark at j, its field \(\zeta_j(t)\) is defined by the exact linear identity
\[
 2\pi u\cdot\zeta_j(t)=N^{-1} A_{(t,u),(j,n_j)},
\tag{4}
\]
using the ordered kernel in (73.1) (the within-step order at a boundary mark is deterministic). This is a real two-dimensional vector field on the cyclic independent coordinates t. The field includes the factor 1/N as in the actual one-mark formula; no infinitesimal Markov approximation.

Proof: apply the exact ordinary-Weyl ordered-word identity (72.4) including the two fixed mark vertices in their places. Separate all mark-only factors, which give E. Their interactions with an unmarked vertex at (t,u) are linear in u; absorb into its z_i by (4). The remaining unmarked interactions and same-step factorials are literally unchanged, so their convergent connected tree logarithm is \(\Psi_m(X+\zeta_0+\zeta_h)\). This is a substitution of real shifts into the same all-quantum finite-cycle series, valid for arbitrary integer n including full physical marks |n|≤CN. No extra expansions in Nτ or in n are made. Setting either mark zero gives the single-mark ratio \(R_{j,n}(x)=c_m^{[j,n]}(x)/c_m(x)\). The denominator is nonzero by relay (71.5). Central-in-finite-Weyl marks n=Na reduce to a scalar boundary character and hence root Fourier translation, consistent with the earlier Fourier-lift boundary.

From (72.5)/(74.1),
\[
 |\zeta_j(t)|\le C(|n_j|/N) e^{-H\operatorname{dist}_m(t,j)},
\tag{5}
\]
including t=j with the fixed boundary ordering. For full fundamental labels |n_j|≤CN this is uniformly bounded and exponentially localized. The mark-only bare cross phase between 0 and h has absolute logarithm ≤C N e^{-Hh} (the quadratic pair is bilinear in n_0,n_h and multiplied by 1/N).

## 3. Uniform derivative and marked cross/freeze estimates in row-character norm

Use the true weighted tree estimate (73.4) with edge tilt ν=.999H as in relay §81.3. It proves, uniformly in independent coordinates and real |η|≤1,
\[
 \|\partial_{X_t}\partial_\eta\Psi_m\|_{\mathcal W}\le C\tau,\qquad
 \|\partial_{X_t}\partial_{X_u}\Psi_m\|_{\mathcal W}
     \le C\tau e^{-\nu\operatorname{dist}_m(t,u)}.
\tag{6}
\]
For the first, any derivative picks a vertex at fixed time t; choose it as summation root so the factor m disappears, at cost a polynomial in number of vertices. For the second, select both marked vertices (may coincide if t=u), use their tree path length at least dist_m(t,u), extract the edge tilt and sum the remaining tree from the first marked vertex. If t≠u the tree order is at least2; the coarser O(τ) bound suffices. For derivatives at η real the Q_T exponential is unit modulus; a fixed η derivative costs the already included r² factor. No analyticity in complex η is required.

The coefficient parity \(\overline{\Psi_m(\tau,\eta)}=\Psi_m(\tau,-\eta)\) on real independent X gives \(N\|\partial_{X_t}\Im\Psi_m(\tau,1/N)\|_{\mathcal W}\le C\tau\). Using (5) and FTC yields uniform one-mark amplitude
\[
 e^{-C\tau}\le|R_{j,n}(x)|\le e^{C\tau}\qquad (|n|\le CN).
\tag{7}
\]

The mixed finite difference in (3) at the two marks is bounded using (6) by \(C\tau e^{-\nu' h}\) for any fixed ν'<ν, taking ν'>H/2. Indeed sum over t,u the convolution of the two localized fields with the middle decay; triangle across the cycle extracts e^{-ν'h} and leaves summable geometric tails. Multiplying by N and including bare cross term gives
\[
 c_m^{[n_0,n_h]}(x)
 =c_m(x) R_{0,n_0}(x)R_{h,n_h}(x)\exp(E_{x,n_0,n_h}),
 \qquad\|E\|_{\pi,\mathrm{char}}\le C N e^{-\nu'h}.
\tag{8}
\]
Here the explicit row-character norm is the infimum \(\sum_\gamma\sup_{n_0,n_h}|g_\gamma(n_0,n_h)|\) over expansions \(E(x,n_0,n_h)=\sum_\gamma e(\gamma\cdot x)g_\gamma(n_0,n_h)\); this is the relevant part of relay §81.3 projective norm. To justify this stronger form, expand each tree harmonic in independent X. Its shift multiplies by a unit scalar depending only on marks, and the two-increment difference factor is a product of the two scalar differences. Extract their localized time bounds as in (6), and restrict the harmonic to X_t=S^-t x, which is an exact root character. Sum the sup absolute label coefficients, not the number of mark pairs. The mark-only terms are constants or single known character terms; their mixed error is independent x. This proves (8) in row-character norm, not merely pointwise. It is submultiplicative, so \(\exp(E)-1\) has the same order bound.

The same proof freezes the boundary response under allowed anti-root translations d_l localized at interior times j_l (and j_l+h), with polynomial height Q, separated at least L from both marked boundaries. For any tuple \(D=\sum_l d_l\) with O(N) blocks,
\[
 \log R_{j,n}(x+D)-\log R_{j,n}(x)
 =\text{bare linear phase}+iN\Delta_D\Delta_{\zeta_j}\Psi_m(X).
\]
Choose real small representatives for D_t=S^-t D termwise; periodicity of Ψ makes this exact. Use (6),(5) and the anti-root localization of the scalar weighted block proof. Sum over l, each convolution from j to j_l extracts e^-ν' L; bare linear phase difference similarly bounded by C NQ e^-HL. Thus
\[
 \|\log(R_{j,n}(x+D)/R_{j,n}(x))\|_{\pi,\mathrm{char}}
 \le C N^{C_1} e^{-\nu' L}
\tag{9}
\]
uniformly full marks and all auxiliary label tuples. Log here is the explicit finite phase/difference representation whose chosen error is small, not a global branch of an arbitrary product. Taking L=C log²N gives superpolynomial error with fixed polynomial mark height.

## 4. Rank-one coefficient expansion and genuine Choi normalization

Define boundary vectors in the N²-dimensional dressed Weyl-coordinate Hilbert space
\[
 u_x(a)=R_{0,-a}(x)/N,\qquad v_x(b')=\overline{R_{h,b'}(x)}/N,
\qquad p_x=u_x\otimes\overline{v_x}.
\]
Their norms are e^{O(τ)} by (7). Combining (1),(8) gives physical Fourier vector coefficients
\[
 \ell_x=c_m(x)p_x+\mathcal E_x,\qquad
 \|\mathcal E_x\|\le C|c_m(x)|N e^{-\nu'h}.
\tag{10}
\]
Equivalently the unnormalized map coefficient is approximately the rank-one \(N c_m(x)|u_x\rangle\langle v_x|\). All full physical boundary marks were used, not a low-frequency truncation; the N² labels per boundary cancel the explicit N in each vector normalization. Since the relative error in (8) is in row-character norm, (10) can also be viewed as an exact coordinatewise relative multiplier of norm exponentially small (or of its inverse, by the sign-reversed exponent).

Let H=G_h^+⊂\mathcal Z_{2h}, Θ^-=ann H, and \(P_H=|H|^{-1}\sum_{v\in H}T_v\) on root-index vectors. Define the actual entropy-normalized boundary Gram
\[
 \Gamma=\mathbb E_{\theta\in\Theta^-}|\ell_\theta\rangle\langle\ell_\theta|
 =\sum_{x-y\in H}|\ell_x\rangle\langle\ell_y|,qquad
 \Gamma\ge0,\ \operatorname{Tr}\Gamma=1.
\tag{11}
\]
Equivalently \(\Gamma=|H|\sum_x |(P_H\ell)_x\rangle\langle(P_H\ell)_x|\). The scalar pair readout is \(E_{2h,h}=N^4\langle e_{00},\Gamma e_{00}\rangle\), exactly. The normalization is physical dimension N⁴, not an exponential root count. By (10), \(\sum_x\|\mathcal E_x\|²\le C N²e^{-2\nu'h}\), since \(\sum|c|²=1+O(e^{-ch})\). Cauchy over each root coset or projection contraction bounds the squared error after restriction by |H| times this; |H|=O(e^{Hh}), ν'>H/2 gives exponential smallness. Thus the positive Gram approximation
\[
 \Gamma=\sum_{x-y\in H}c_m(x)\overline{c_m(y)}|p_x\rangle\langle p_y|
        +O_{S_1}(e^{-c h})
\tag{12}
\]
holds in physical trace norm by the vector Gram inequality \(\|VV^*-WW^*\|_1\le(\|V\|_2+\|W\|_2)\|V-W\|_2\). The error bound is valid here because cross-boundary marks are separated h and ν'>H/2, not from an arbitrary per-root power error.

## 5. Pressure-free error transfer for local factorization on the true Gram

For ANY single root character e(γ·x) and any root translation T_d,
\[
 \|P_H (e(\gamma\cdot x) T_d\ell)\|^2=1/|H|.
\tag{13}
\]
Indeed Fourier on the full compatible twist group changes the subset Θ^- to its coset by γ, and multiplies by a phase from d; every \(\ell_\theta\) still norm1, so parseval gives the subgroup fraction exactly. This also applies if a bounded fixed physical diagonal mark multiplier is applied afterwards, with ≤its norm times the right side for the vector norm. Thus whenever a matrix/label error E(x,labels;r) (r physical boundary mark coordinate) has root-character expansion with coefficient sup over labels,r of total ≤ε, multiplication by 1+E on the translated field causes
\[
 \sqrt{|H|}\|P_H(E\,T_d\ell)\|\le\epsilon
\tag{14}
\]
by triangle over characters and physical diagonal coefficient multipliers. Same bound applies uniformly to each allowed label tuple; no number of roots or labels appears. This is a genuine pressure-free error mechanism for the entropy-normalized physical Gram (11), stronger than a pointwise relative error alone.

Apply to the actual auxiliary independent interior anti-root shifts d_l of the scalar weighted block theorem with a fixed polynomial height Q and spacing L=C log²N. The bare scalar phase additivity for c has column-only branch factor \(e(O(NQ²r²e^{-H L}))\) by relay §81.3, since root shift interaction decays at their separation; the tree harmonic mixed-increment argument of §81.3 gives
\[
 c_m(x+D)=c_m(x)\prod_l [c_m(x+d_l)/c_m(x)] \exp E_c(x,\mathbf d),
 \qquad \|E_c\|_{\pi,\mathrm{char}}=O(N^{-\infty}).
\tag{15}
\]
Here D=Σ d_l, all labels from exact anti-root subgroup; for m=2h each is localized at two centers j_l,j_l+h, still mutually separated mod h. The root scalar exact c weights rather than their asymptotic A approximation are used, so (15) follows from exact finite-cycle tree sum; every harmonic difference factor depends only on the shift tuple. No pressure estimate needed. Equations (8),(9),(15) give the operator-field factorization
\[
 \ell_{x+D}=\ell_x\prod_l [c_m(x+d_l)/c_m(x)]\,(1+E(x,\mathbf d;r))
\tag{16}
\]
coordinatewise in r, with \(\|E\|_{\pi,\mathrm{char}}=O(N^{-\infty})\), adjusting by invertible exp(E) if one chooses the reverse relative representation. The cross-mark approximation exponent N e^-ν'h is far smaller; the freeze estimate (9) holds since all local shift centers are separated from both marked boundaries by L. Equation (14) now controls (16) AFTER the exact center sum/projector, by superpolynomial error in normalized Gram trace norm. For each fixed label tuple the translated \(P_H\ell\) has norm |H|^-1/2, so the approximate product field also has comparable norm by (14); averaging over auxiliary labels is harmless. This supplies a pressure-free physical operator COLLECIVE factorization/error statement not obtainable by applying the scalar relative bound to exponentially many center pairs.

## 6. The remaining nontrivial Gram contraction

At a fixed anti quotient coordinate w, let L_w be synthesis with columns \(c_m(z+w)p_{z+w}\) over compatible centers z (finite number of affine coordinates handled separately). The exact Γ is the sum of rank-one \(L_w\mathbf1\) outer products; after local auxiliary averaging and (16) it is equivalently a pressure-normalized sum of
\[
 L_w G_w L_w^*,\qquad
 G_w=\mathbb E_{\mathbf d}|r(w,\mathbf d)\rangle\langle r(w,\mathbf d)|,
 \quad r_z=\prod_l c_m(z+w+d_l)/c_m(z+w).
\]
The independent labels factor G_w as Schur product of local positive correlation matrices. Scalar UNI yields small OFFDIAGONAL normalized entries of these local/combined matrices when the center orbits are separated, with true amplitude weights as audited. The boundary vectors p_x are frozen under these auxiliary interior shifts by (9), so no extra phase compensation is hidden at this step. What is NOT yet established is a sufficient operator inequality for G_w on the actual physical synthesis row ranges, or signed cancellation of its residual offdiagonal form after the w average. Pointwise small entries, even stretched-exponentially small, do not imply this for an exponentially large center index set. A PSD rank-one mode with tiny entries can have large coherent action. The trace-one physical Gram normalization (11) controls factorization errors via (14), but does not on its own turn the scalar phase gain into a Loewner near-diagonal bound. An open operator or paired-gap estimate for the actual source is still needed. The physical K open-boundary reshuffling has additional gauge/end-difference details (see separate source), so (11) is not asserted to equal K^h as an unqualified matrix identity. No full Half/J₂/BGS conclusion is claimed.
