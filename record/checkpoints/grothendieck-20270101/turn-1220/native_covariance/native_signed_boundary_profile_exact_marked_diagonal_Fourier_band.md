# Exact signed Half boundary profile as the Fourier band of nonnegative equal-boundary marked energies

**Native scope.** Works in relay §§19.1--19.5/28 ordinary-phase raw-label convention (user relay SHA285e599…). Uses the independently audited actual open marked Gram and interior fold, but below the closed swap-diagonal identity needs NO interior restriction; its endpoints are exactly reversed, so the homogeneous anti-periodic lift applies for all modular aperture labels. The result identifies the particular physical marked vectors that the remaining signed test probes. It is not a full mixed paired gap or a spectral evaluation.

Keep raw S, R, finite h on compact positive h/N bands, Θ^- =ker(R^h+I), the broad difference aperture \(G=\mathcal A_N\) of relay §6, and the dressed half-adjoint blocks \(\mathcal Q_h\) defined in native_relay_open_antiperiodic_inner_difference_fold_and_marked_Gram_reshuffle.md. For this section temporarily allow all Weyl labels including scalar (bars will restrict traceless after exact subtraction). Let
\[
 \mathcal M_h=\mathbb E_{\theta\in\Theta^-}\mathcal Q_h(\theta)\otimes\mathcal Q_h(R^h\theta),
\]
and define its swap endpoint profile as a function of modular relative label r:
\[
 C_h(r)=\sum_{d\bmod N}\mathcal M_h(d+r,d;d,d+r).
\tag{1}
\]
Order may be reversed by a simultaneous swap with no change to the result. For d,d+r use the same fixed ordinary centered representatives at input and corresponding swapped output.

## 1. Exact swap-diagonal fold for every modular difference (no inner restriction)

In the cut half paths, the dressed phase is e(θ·k_a) with \(k_a=(S^h d_{a,0}+w_a-d_{a,h})/N\), and anti averaging selects k_1−k_0∈(S^h+I)Z², as in the actual open fold source. The swapped boundary condition makes the ordinary differences satisfy r_h^{res}=−r_0^{res} exactly, even if the ordinary differences themselves wrap mod N. Hence the selected lift has endpoints \(r_h=-r_0\) and forcing f_t=v_{1,t}−v_{0,t}. The homogeneous anti-periodic extension and actual Green bound give \(r(r_t)\le3400\tau N\) in the raw adapted norm. In particular every modular difference lies in the true broad aperture G, including at the endpoints. Thus C_h(r) of the exact CUT operator vanishes for r∉G.

Conversely every cut K^h path with these swapped endpoints and retained aperture G has unique small lift in each date; the congruence recurrence is exact because adapted discrepancy << the shortest nonzero N-lattice vector. Swapped residues and symmetric aperture imply r_h=−r_0 for these lifts. Writing ordinary initial difference r_0^{res}=r_0+Nℓ, the swapped ordinary final difference r_h^{res}=r_h−Nℓ and global innovation equation give k_1−k_0=(S^h+I)ℓ. This is exactly the same character selection, including nonzero ℓ (do NOT drop wrapped cases). Thus swap-diagonal entries of cut \(\mathcal M_h\) are exactly those of cut K^h on all retained labels, with zero outside aperture. There is no open endpoint assertion.

The scalar-scalar tuple appears only at d=r=0 and contributes 1; crossed scalar/traceless tuples contribute 0 because the swapped outputs cannot be reached by two trace-preserving adjoints. Hence after exact scalar subtraction,
\[
 E_h(0)=\sum_{r}C_h(r),\qquad
 1+\operatorname{Tr}(\mathsf S\mathsf K^h)
 =\sum_{r\in G}C_h(r)+O(e^{-c\tau N})
 =E_h(0)+O(e^{-c\tau N}).
\tag{2}
\]
The first equality to the full sum is the exact swap trace identity of the genuine anti-fiber average (not a cut approximation); subsequent equalities use the proven cut fold. Each per-r profile error outside G is ≤N² times the uniform open-matrix op error O(h e^-cτN), and their total over ≤N² labels is still exponentially small. More generally, bounded arbitrary endpoint relative weight b(r) gives weighted signed K trace \(\sum_{r\in G} b(r)C_h(r)-b(0)+O(e^{-c\tau N}\|b\|_\infty)\). This is signed, not a rank or absolute path deletion.

## 2. Boundary marked diagonal Fourier identity

Use the actual dressed two-boundary physical unitary map \(\mathscr L_\theta(Y)=B_0YB_1\), marked coordinate basis F_n(α), and normalized physical Gram \(\Gamma=\mathbb E_{\Theta^-}|\operatorname{vec}(\mathscr L_\theta)/N\rangle\langle\cdot|\), PSD trace1. For the general pair entry q0 q1 the exact reshuffle uses \(C_0=L_{F_{u0}^*}R_{F_{v1}}\), \(C_1=L_{F_{v0}}R_{F_{u1}^*}\), and q0q1=\(\langle\ell,(C_1^T\otimes C_0)\ell\rangle\). At swapped entries input (v0,v1)=(d,d+r), output (u0,u1)=(d+r,d), these are simply adjoint conjugations:
\[
 C_0=\operatorname{Ad}F_{d+r}^*,\qquad C_1=\operatorname{Ad}F_d .
\]
They are diagonal in their corresponding dressed Weyl bases with phases e(-[d+r,a]/N), e([d,b]/N), using the relay H_u H_v=e([u,v]/2N) H_{u+v}. There are NO carry/base characters at swap. Scalar phases in F cancel. Here [u,v] is the usual integer symplectic determinant; a fixed raw/ordinary permutation only relabels signs.

Summing d orthogonally gives the exact actual identity
\[
 \boxed{\ 
 C_h(r)=N^2\sum_{n\bmod N}e(-[r,n]/N)\Gamma_{(n,n),(n,n)}.\ }
\tag{3}
\]
Indeed sum e([d,b−a]/N) is N² if a=b and zero otherwise. Define nonnegative marked energies
\[
 E_h(n)=N^4\Gamma_{(n,n),(n,n)}
  =\mathbb E_{\theta\in\Theta^-}|T_{2h}^{[-n,n]}(\theta)|^2,
\]
where T has the exact physical left boundary mark −n and opposite boundary mark +n with their fiber phases, no optimization over labels. In particular E_h(0) is the original full anti mean F_{2h}. Equation (3) and Fourier inversion give
\[
 C_h(r)=N^{-2}\sum_n e(-[r,n]/N)E_h(n),\qquad
 E_h(n)=\sum_r C_h(r)e([r,n]/N).
\tag{4}
\]
Thus E_h is a nonnegative function on the finite mark group whose Fourier support is, up to exp cut error, exactly restricted to the actual broad relative aperture. Define the unnormalized aperture transform \(\widehat{1_G}(n)=\sum_{r\in G}e(-[r,n]/N)\). Then
\[
 \boxed{\quad
 E_h(0)=N^{-2}\sum_n\widehat{1_G}(n)E_h(n)+O(e^{-c\tau N}),
 \quad
 (N^2-|G|)E_h(0)=\sum_{n\ne0}\widehat{1_G}(n)E_h(n)+O(N^2e^{-c\tau N}).
 \quad}\tag{5}
\]
This is a fixed linear signed boundary identity in actual MARKED DIAGONAL energies, not an arbitrary constant vector sector discarded from physical Gram. The coefficients \(\widehat{1_G}\) can have both signs, and no positive replacement or absolute estimate is justified.

## 3. Exact Weyl-overlap interpretation of the marked mean

For each θ write the genuine unitary half blocks B_0,B_1 in ordinary W/H basis (use a fixed representatives set),
\[
 B_0=\sum_d b_d H_d,\quad B_1=\sum_d c_d H_d,\qquad
 \sum_d|b_d|^2=\sum_d|c_d|^2=1.
\]
The equal-opposite physical boundary marks give
\(T_{2h}^{[-n,n]}=\text{unit fiber phase}\cdot\operatorname{Tr}(H_{-n} B_0 H_n B_1)\).
After trace, only paired Weyl labels survive; if −d is not the chosen fundamental representative, its scalar sign is a unit factor on c. Thus finite Parseval over n gives the exact positive identity
\[
 \sum_n E_h(n)=N^4\mathbb E_{\Theta^-}\sum_d |b_d|^2|c_{-d}|^2.
\tag{6}
\]
This is the overlap of the two actual half-unitary normalized Weyl coefficient probability distributions. It is sensitive to their correlation at opposite fibers. Individual one-copy first design or marginal moment bounds do not alone bound this overlap sharply (two identical randomly chosen Weyl unitaries have uniform marginals, yet perfectly correlated coefficient distributions). A paired adjoint gap would govern exactly such a joint quantity, but need not be re-proved in full if only the weighted marked combination (5) can be controlled.

## 4. Explicit boundary of this new identity

E_h(n)≤N² individually and ∑_n E_h(n)≤N⁴ by unitarity, also direct from (6). The support width of (4) is O(τN), which is a fixed small fraction of N, not o(N) as a power; nonnegative bandlimited functions can have peaks in n over a width of order 1/τ (constant in N). Even a uniform mean close to 1 would not remove a polynomial peak of this type. For example add a positive Fejér-product peak of height N and degree proportional to τN in each direction, normalized to height 1 at n=0; its contribution to the uniform mean is O(1/(τ²N)) while the peak is N. This is an abstract spectral-test obstruction, not a BGS example.

Thus a useful target is an actual marked estimate that couples (5) to native holonomy/UNI structure or shows no enhancement at the particular equal-boundary-mark physical directions. The matched marked tree Gram permits physical trace-norm perturbations at entropy-normalized scale, but pairwise relative cancellation alone cannot supply control of those diagonal energies (see the separate two-sided chirp countermodel). Equations (3)--(6) identify the exact tested physical coordinates and signed weights; they neither prove their desired bound nor discard a dangerous constant coordinate. No actual Half or J₂ conclusion follows yet.
