# Unconditional polylogarithmic-clock recovery of the complete native spectrum from independent physical probe states

**BGS-TRACE-2033.** For the literal fixed-\(\tau=10^{-80}\), zero-characteristic map, all eigenangles are recoverable with any prescribed inverse-polynomial **unfolded** error from the full cross-return matrices of \(O(N/\log N)\) frozen physical probe states at unmarked clocks \(O_T((\log N)^2)\). The readout tolerates inverse-polynomial operator errors in these matrices, and needs neither simplicity, a microscopic noncrowding premise, nor an additional positivity flag. This is a stable finite-data representation of the **original** spectrum, not a derivation of the values of the matrix data or of their BGS limit. Two preparation models are distinguished: independent literal closed histories on the \(41\)-power tower, or independent four-phase coordinate states along **all odd dimensions**. No noise is put in the passive map.

## Precise sampling and scope

Take \(U_N\) in the native physical coordinate basis, and write its eigenvalues \(e^{2\pi i x_i/N}\) on the length-\(N\) circle, counting multiplicity. Fix \(T>1\). Choose \(r=\lceil C_*N/\log N\rceil\) with \(C_*\) a sufficiently large fixed constant. At a given \(N\) form a matrix \(V=[v_1,\ldots,v_r]\) with **independent** unit columns by either of the following prescriptions:

1. On \(N=41^n\), fix a deterministic seed \(v\), and take \(v_j=Y_j v\) using \(r\) independent repetitions of the exact native closed-pulse law of [TRACE-2011, §1](native_short_closed_pulse_full_weak_spectral_law.md). Each repetition uses its own closure-conditioned sequence of high marks at the same fixed coupling; this is **not** a block of deterministic inputs to a single draw. Only balanced degrees one and two of that result are used.
2. On any sufficiently large odd \(N\), use \(v_j=N^{-1/2}(\xi_{1j},\ldots,\xi_{Nj})\), all \(\xi_{ij}\) independent uniform on \(\{1,i,-1,-i\}\), in the physical coordinate basis. These are prescribed external probe phases, **not** a \(41\)-tower native bridge claim at other dimensions. No eigenvector knowledge is used in their preparation.

Use the same frozen columns in every block \(G_m=V^*U_N^mV\), \(0\le m\le M=C_T(\log N)^2\) (round upwards), and in every spatial window. They need **not** be an orthonormal block and \(G_0\) is its actual Gram matrix. All off-diagonal channel pairs are available. With probability at least \(1-(4N+1)\exp(-c r)\) the following is true for all sufficiently large \(N\) in the indicated dimension family, with the probability bound interpreted per dimension: from the blocks, even given with errors \(\|\widetilde G_m-G_m\|_{\rm op}\le rN^{-(4T+5)}\), there is a construction of exactly \(N\) locations \(\hat x_j\) with a circular matching satisfying
\[
                        \max_j|\hat x_j-x_{\pi(j)}|_N\le N^{-T}/2.        \tag{1}
\]
Negative blocks are filled by adjoints, and \(\widetilde G_0\) is Hermitized. The good frame event is independent of \(T\). The exceptional probabilities are summable even over all odd \(N\) for prescription 2, so any coupling across dimensions works almost surely eventually. The closed-history preparation itself has subpower duration per state, not necessarily polylogarithmic; \(M\) counts only passive unmarked clocks **after** preparation. The scalar data budget \(O_T(r^2(M+1))=O_T(N^2)\) in this choice is not asserted to beat full matrix storage or to give a runtime advantage. The genuinely shorter feature is the observation time with a vanishing fraction of channels, together with stability and simultaneous recovery of the whole literal spectrum.

## 1. The native coarse input, including dimensions

The [one-body logarithmic noncrowding bound](native_two_probe_positive_variance.md), TRACE-1914 at the normalized Fejér filter \(F_L\), derives from [TRACE-433, §1](physical_native_coordinate_single_state_bridge.md) for all sufficiently large odd \(N\). Explicitly choose a small fixed \(c_*\), \(L=\lfloor c_*\log N\rfloor\), so the verified short traces \(N^{-1}|\operatorname{Tr}U^m|\le N^{-\nu}\) hold for \(0<|m|\le L\), \(\nu>0\). The Fourier coefficients of \(L^{-2}|\sum_{j=0}^{L-1}e^{ijt}|^2\) are nonnegative of sum one, with zero coefficient \(1/L\). Its convolution with the probability eigenangle measure is thus at most \(1/L+N^{-\nu}\) uniformly in the center. The kernel is bounded below by an absolute positive constant for angular distance \(\le1/L\). In unfolded coordinates, for
\[
 D=N/(2\pi L),\qquad I_y=\{i: |x_i-y|_N\le D\},
 \qquad |I_y|\le C N/L                                                    \tag{2}
\]
uniformly for every \(y\). No spacing hypothesis or estimate of an individual eigenvector follows or is needed here. More generally the proof below applies to any prescribed deterministic family satisfying (2) with the same constants; it does not assert (2) for arbitrary passive spectra.

## 2. A one-sided local frame from just fourth moments

We include the argument to specify which independence is indispensable. The general small-ball approach is classical; cf. Koltchinskii and Mendelson, *Int. Math. Res. Not.* 2015, 12991--13008, [doi:10.1093/imrn/rnv096](https://doi.org/10.1093/imrn/rnv096). Put \(a_j=\sqrt N\,v_j\). For every fixed deterministic unit vector \(u\), each independent column satisfies, uniformly for large \(N\),
\[
  1/2\le E|\langle a_j,u\rangle|^2\le2,\qquad
                   E|\langle a_j,u\rangle|^4\le3 .                       \tag{3}
\]
For native histories the balanced tensor comparison against a Haar column gives second moment \(1+O_A(N^{-A})\) and fourth \(2N/(N+1)+O_A(N^{-A})\) after rescaling, with the polynomial rescaling absorbed by the available errors. For the four-phase preparation the second moment is exactly one and the fourth is \(2-\sum_i|u_i|^4\): in the expansion only the two balanced pairings survive; their all-equal overlap was counted twice.

Fix a deterministic \(q\)-dimensional complex subspace \(S\). Multiplying each column by an independent auxiliary uniform fourth root \(\omega_j\) leaves its rank-one projector **unchanged**; this is solely a proof device. Let \(T_j(u)=\operatorname{Re}\langle \omega_j a_j,u\rangle\) for \(\|u\|=1\) in \(S\). Its second moment is at least \(1/4\) and its fourth is at most 3. Cauchy--Schwarz on the tail of \(T_j^2\) implies \(\Pr(|T_j|\ge b)\ge (1/4-b^2)^2/3>p_0\) with \(b=1/4,\ p_0=1/100\). Use a real function \(\phi\) equal to zero on \(|x|\le b/2\), linearly rising to one as \(|x|\) goes from \(b/2\) to \(b\), and equal to one beyond. It is \(L_\phi=2/b\)-Lipschitz and \(0\le\phi\le1\). Write
\[
 Z=\sup_{u\in S,\ \|u\|=1}r^{-1}\sum_{j=1}^r
                 [E\phi(T_j(u))-\phi(T_j(u))].
\]
Replacing each expectation by an independent ghost sample, using Jensen, exchanging the members of independent identically distributed sample/ghost pairs with independent signs \(\epsilon_j=\pm1\), and splitting the supremum of a difference gives
\[
 EZ\le (2/r) E\sup_u\sum_j \epsilon_j\phi(T_j(u))
    \le (2 L_\phi/r) E\sup_u\sum_j\epsilon_j T_j(u)
    \le 2L_\phi\sqrt{2q/r}.
\]
For clarity, the contraction inequality here needs no large net: averaging a single sign gives half the supremum over \(u,v\) of \(A(u)+A(v)+\phi(t_u)-\phi(t_v)\), bounded by the same expression with \(L_\phi|t_u-t_v|\). By swapping \(u,v\) the latter is exactly the one-sign expectation with \(\phi(t)\) replaced by \(L_\phi t\). Iterate over signs. Finally the supremum of the real linear form on the complex unit sphere is \(\|P_S\sum\epsilon_j\omega_j a_j\|\). Its squared expectation before square root is bounded by \(2rq\) by sign orthogonality, (3), and an orthonormal basis of \(S\). Compactness permits a countable dense sphere in these suprema.

Taking \(r\ge C_0 q\) makes \(EZ\le p_0/4\). Replacing a single column and its auxiliary phase changes \(Z\) by at most \(1/r\). The bounded-differences inequality gives probability at most \(\exp(-2r(p_0/4)^2)\) that \(Z>p_0/2\): in the successive-exposure martingale every conditional difference lies in an interval of length \(1/r\), so its centered exponential moment at \(\lambda\) is at most \(\exp(\lambda^2/(8r^2))\), and Markov optimization gives this estimate. Therefore simultaneously for all unit \(u\in S\),
\[
          r^{-1}\sum_j |\langle a_j,u\rangle|^2
       \ge (b/2)^2 r^{-1}\sum_j\phi(T_j(u))
       \ge (b/2)^2 p_0/2 =: c_0>0 .                                     \tag{4}
\]
The event in the leftmost inequality with lower bound \(c_0\) is independent of the auxiliary phases, so this bounds failure for the original columns. Applying this argument to the spectral index sets \(I_y\) costs at most \(4N+1\) events (at the at most \(2N\) distinct boundary points and on their complementary intervals). The constant in \(r\) is chosen using (2) and \(C_0\). The resulting event gives \(W_{I_y}W_{I_y}^*\ge c_0 I\) in each nonempty local eigenspace, where \(W=(N/r)^{1/2}V\) in the deterministic orthonormal eigenbasis. The ambient bound \(\|W\|^2\le\|W\|_{\rm HS}^2=N\) always holds. An upper near-isometry on local clusters is **not required**.

## 3. Suppression outside the complete coarse cluster at polylogarithmic degree

As in [TRACE-2030, pass reconstruction](native_block_global_factorial_crowding_alternative.md), let \(\ell=N^{-T},\ d=\ell/2,\ \eta=N^{-2T}\), but take
\[
 l=\lceil4 N/D\rceil,\qquad
 s=\left\lceil(4T+5)\log N/(2\log 8)\right\rceil,\qquad
 M_0=s(l-1)+1=O_T((\log N)^2).
\]
Choose \(C_T\) so \(M\ge M_0\). Put \(K(z)=|l^{-1}\sum_{m=0}^{l-1} e^{2\pi i m z/N}|^{2s}\) and \(F_d(z)=N^2[\cos(2\pi z/N)-\cos(2\pi d/N)]K(z)\). This real signed filter is supported in **frequency** \([-M_0,M_0]\); its Fourier coefficient absolute sum is at most \(2N^2\), since the squared geometric-sum coefficients are nonnegative with sum one even after raising to the power \(s\). For \(|z|_N>D\), the absolute normalized geometric sum is at most \(N/(2lD)\le1/8\), hence the full far compression has operator norm at most
\[
                         2N^2\|W\|^2\,8^{-2s}\le 2N^{-4T-2}.
\]
For \(|z|_N\le d\), the real part of each geometric summand is \(1-O((ld/N)^2)\); \(s(ld/N)^2=o(1)\), so \(K\ge1/2\) uniformly there. In the deep interior \(|z|_N<d-\eta\), the cosine difference as in TRACE-2026 §3 therefore gives \(F_d\ge c d\eta\).

Build \(H_{y,d}\) from the Fourier coefficients and the supplied blocks using the factor \(N/r\), exactly as in TRACE-2026 (3), now without assuming isometric columns. The error from the measured blocks is at most \(2N^{-4T-2}\). On the good frame event, the right inverse \(W_{I_y}^*(W_{I_y}W_{I_y}^*)^{-1}\) has norm at most \(c_0^{-1/2}\). Its image on deep-interior labels has Rayleigh quotient at least \(c c_0 d\eta\) for the near compression, which dominates the far norm, noise and the positive cutoff \(N^{-4T}\). Conversely the exact full compression is nonpositive on the kernel of the rows belonging to the true positive arc. Thus for **all** centers, with no second flag,
\[
  n_y(d-\eta)\le\#\{\lambda(H_{y,d})>N^{-4T}\}\le n_y(d).
\]
Integrate the middle count against \(dy/\ell\) and unwrap at a cut with local mass \(<1/2\) on a radius-\(2\ell\) arc. TRACE-2030 (3)--(5) now applies unchanged: the total deficit relative to the box-smoothed true period is at most \(2N^{1-T}<1/2\), no true atom is within \(\ell\) of that cut, and the unnormalized half-integer quantiles give (1). In particular all \(N\) labels, including repetitions, are recovered at the stated precision without long unmarked clock input.

For any fixed signed canonical window or fixed positive Planck Abel parameter, the matching gives absolute error \(O(N^{1-T})\) in the respective energy, irrespective of how large the true quantity is. At fixed factorial order \(k\) and bounded Fourier cutoff the error is \(O_{k,b}(N^{k-1-T})\) in the signed finite-Haar-subtracted test (TRACE-2030, last section). A fixed accuracy chooses fixed \(T\) before the measurement. The reconstructed period and true period also admit the same-origin local weak coupling by moving each atom at most \(N^{-T}/2\). These consequences concern the actual model in the dimension family belonging to the chosen preparation, **not agreement with CUE**.

More generally, on any prescribed mesoscopic scale \(H\to\infty\), \(H\le L\), one may instead take \(D=N/(2\pi H)\), \(r=\lceil C_*N/H\rceil\), and \(M=O_T(H\log N)\): cover this coarser radius by \(O(L/H)\) intervals of the original radius in (2), and repeat verbatim. This can place the observation time within an arbitrarily slowly diverging factor of \(\log N\), at the price of increasing the channel count. It neither claims logarithmic time with a vanishing channel fraction nor a necessary lower bound for other methods. Replacing the independent columns by copies of one state can collapse the Gram to rank one; replacing the full cross-return matrix by its separate diagonal entries does not implement the inertia construction. The general multichannel filter-diagonalization precedent and its priority limits are discussed in TRACE-2026 §5. No direct comparison of these filtered block statistics to Sine-two has been proved.
