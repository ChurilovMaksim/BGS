# A negative nonrotation limit in a local-Ward tagged no-meeting spectator

Registered scope: **BGS-TRACE-864**.

This is a theorem for an explicitly tagged observable, not for the entire unmarked spectator or the full physical signed form factor. Here "rotation" refers to rotating both the port labels and all resolved return durations. A label-rotated pair with different durations is part of the complementary class. This tag is not an arbitrary operator mark.

Use the actual native uncut return \(\Phi(w)=\sum_{j\ge1} w^j A_j\) on the \(d\) ports \(P\), with \(A_1=PU_NP\), \(d/N\to4/7\). The doubled no-meeting spectator is
\[
T(w,z)=Q_\Delta(\Phi(w)\otimes\overline{\Phi(\bar z)})Q_\Delta,
\]
where the holomorphic second variable \(z\) later equals \(e^{-i\theta}\); each \(Q_\Delta\) imposes only the aligned no-match inequality \(x_i\ne y_i\). The following estimate applies to \(\operatorname{Tr}T^h\) with the specified tags, for \(h\) in a fixed macroscopic band. Its weight is specified separately below.

## A local tag and its signed trace

Fix \(\delta=10^{-30}\). Shrink each of the four physical position port strips by margin \(b=1/112\) at each end, to an aperture \(P^-\) of circle measure \(1/2\). Let \(\chi_N\) be the convolution on the circle of its indicator with the normalized density \(c_L\cos^{2L}(\pi x)\), \(L=\lfloor\delta N/32\rfloor\). Then \(0\le \chi_N\le1\), it has Fourier degree \(L\), and its values at physical sites outside \(P\) are exponentially small. Also \(\sum_{P}\chi_N=N/2+O(e^{-cN})\), since the complete grid sum of the low-degree polynomial is exactly \(N/2\).

At a center \(i\), require its two incident Schur returns to have duration one on both paths. Multiply the resulting term by
\[
\chi_N(x_i)\chi_N(y_i)\,
 \mathbf 1_{\{|d_{i-1}-6d_i+d_{i+1}|_N\ge\delta N\}},
\qquad d_j=x_j-y_j\bmod N .
\]
This is a soft tag with values in \([0,1]\). The resulting two-step doubled kernel \(D(w,z)\) retains no meeting at the endpoints and at the center. All outside factors remain the original physical returns. The additional clock factor is \(w^2 z^2\), of modulus one on the two boundary circles.

To estimate each entry, hold both endpoint pairs and the center difference fixed, and extend the \(P^2\) center labels to the full position torus at exponentially small error, retaining their inequality and the same residual. Translating both center labels by \(4t\) keeps the residual fixed; the common quadratic terms of the two bare paths cancel. The remaining bare character is \(e_N(t r_i)\), by the exact modular-midpoint calculation of [TRACE-473](physical_native_negative_rotation_ward_ramp.md). Each Weyl insertion in one of the four incident physical factors shifts the common character by at most 36 in an integer lift. The two smooth center weights add frequency at most \(8L\) after the \(4t\) translation. For total order \(n<\delta N/72\), the sum of these frequencies is less than \(3\delta N/4\). It cannot cancel a residue whose shortest absolute representative is at least \(\delta N\). All those Taylor coefficients vanish exactly. Four bare entries cost \(N^{-2}\), canceled by the crude center label count \(N^2\); the remaining entry is bounded by the exponential tail \(\sum_{n\ge\delta N/72}(4W\tau N)^n/n!\) with \(W=79/50\) and fixed \(\tau=10^{-80}\). Thus \(\|D(w,z)\|_1\le e^{-cN}\) uniformly on the two circles after absorbing the polynomial dimensions.

Use \(L_0=\lfloor\log N\rfloor\) such nonoverlapping triples at centers separated by \(G=\lceil10\log N\rceil\), in a span \(S=O(\log^2 N)\). If \(H_i\) is the local tag, define \(H_*=1-\prod_i(1-H_i)\). Its signed trace is the difference of products using \(T^2\) and \(T^2-D\) on the marked blocks and the same \(T\) on the remaining blocks. \(T\) is a contraction, so telescoping in trace norm gives a uniform \(O(L_0e^{-cN})\). In particular every bivariate clock coefficient has exponentially small signed total, not just their average. The diagonal Fourier coefficients select the true equal physical durations on the two paths. This estimate tolerates polynomial root or lag factors for the **tagged** observable only.

## Positive duration-resolved rotations fill the tag

Set \(W_j=|A_j|^{\circ2}\), \(W=\sum_j W_j\), \(B=W_1\). The matrix \(W\) is bistochastic by angular Parseval, flat and has uniform centered power gap by the averaged physical paired return estimate. A duration-resolved rotation of a rooted path has positive weight \(\prod_j (W_{t_j})_{x_j,x_{j+1}}\); the other path carries exactly the corresponding rotated duration vector. The native no-meet rotation calculation of [TRACE-798](physical_native_rotation_meeting_deficit.md) for the induced Markov kernel \(W\) gives total \(h e^{-h/d}+O(1)\). Proper-period label words of period \(p<h\) have total weight bounded by \(d(C/d)^{h-p}\); this bounds the overcount of rotations of labels and durations as well.

Fix a shift \(s\) with \(s,h-s>2S\). The tag triples and their \(s\)-translations give \(2L_0\) disjoint triples, with each intervening bridge at least \(G-O(1)\). The positive loop law pinned at these triples and return durations is uniformly \(1+o(1)\) times the product of independent stationary triple-box laws: use the entrywise estimate \(W^g=d^{-1}(1+O(\rho^{g-2}))\) once per bridge. On one box the two direct edges times its center cutoff have expectation
\[
\alpha_N=\frac1d \mathbf1^{\mathsf T}B\,\operatorname{diag}(\chi_N)B\mathbf1
       = (d/N)^2\frac{\sum_P\chi_N}{d}+O(2\cdot10^{-4})\ge1/4 .
\]
For the last estimate, apply the centered norm bound of the full position-chain \(S_{\rm full}=|U_N|^{\circ2}\) relative to \(J_N\) to the indicator of \(P\). The row and column sums of \(B\) have root-mean-square deviations at most \(10^{-4}\) from \(d/N\); values are in \([0,1]\). Thus the product of the two box marks has mean at least \(1/16\). Conditioning on five labels, the low-residual complement has at most \(2\delta N+1\) choices for the remaining label, which appears with unit coefficient. Flatness of the four direct edge kernels bounds this lost positive weight by \(d^{-2}(C_0/N)^4d^5(2\delta N+1)\), less than \(1/100\) for the maintained \(C_0=200^2\) and sufficiently large \(N\). Each independent double box therefore detects with mean at least \(1/20\). The missed rotation mass is at most \((1-1/20)^{L_0}+o(1)\), uniformly in good \(s\). Dropping no-meet only increases this upper bound. The \(O(S)\) exceptional shifts contribute \(o(h)\) using \(\operatorname{Tr} W^h=O(1)\) per shift. Hence the tagged rotation mass is \(h e^{-h/d}+o(h)\), uniformly on macroscopic \(h\).

## The normalized negative coefficient

The clock tilt \(W(u)=\sum_j e^{uj}W_j\) has simple leading eigenvalue \(1+\mu_Nu+O(u^2)\), rest uniformly separated for real \(u\) near zero, since the flight tails are summable and the centered gap persists. The flat leading eigenvectors give \(\mu_N=N/d+O(d^{-1})\) by the boundary delay trace. Exponential Chernoff concentration therefore puts the positive duration sum \(m'\) in \(m'=\mu_N h+o(N)\) for \(h\asymp d\), with any fixed linear tail exponentially small. The no-meet and tag weights are subindicators for this upper estimate.

Define the standalone observable with \(\beta_h=(1-e^{-2h/d})^2/(2h)^2\), \(q_h=\mathrm{round}((N/d)h)\), and \(v(t)=t^2 w(t)\) where \(w\) is the canonical squared tent. Sum over a fixed macroscopic \(h\)-band covering \(2h/d\in\mathrm{supp}(w)\), with physical clock weight \(v((m'+q_h)/N)\). Replacing this by \(v(2h/d)\) in the positive rotation sum costs \(o(1)\) after normalization by the concentration estimate and uniform continuity. The positive tagged part converges to
\[
I=\frac14\int_0^\infty \frac{v(t)}{t}\,e^{-t/2}(1-e^{-t})^2\,dt>0 .
\]
The complete tagged signed subtotal is exponentially small, and hence the complementary tagged signed subtotal converges to \(-I\). The bivariate coefficient cancellation is pointwise; only interpreting the normalized continuum limit uses the clock tilt. For the canonical squared tent the value of \(I\) is approximately \(0.28452344\); its sign is immediate from the exact integral, independent of quadrature.

The formula uses the explicit spectator weight \(\beta_h\) and shift \(q_h\). It identifies a negative signed contribution, not the untouched low-Ward-residual subtotal. Association with the previously reduced leading all-lone spectator remains under the verified smooth-clock linkage; it must not be used to claim a result for the entire original all-lone sector with its rough canonical outer weight.
