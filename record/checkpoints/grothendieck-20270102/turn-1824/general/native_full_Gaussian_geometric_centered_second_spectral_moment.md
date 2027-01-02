# Actual second spectral moment of the full centered Gaussian geometric comparator and signed negative response

**Native companion** to b7a5a781 (full Gaussian bounded cotangent law), 20873fd1 (two-ended classical leaf overlap) and 31839797 (macroscopic rank-two Gaussian law). Use exactly the literal full Gaussian Planck Weyl marks and corrected geometric comparator \(D_g\), signed covariance \(R_g=ll^*-D_g\), \(P=I-e_0e_0^*\), \(D_c=P D_g P\), \(R_c=P R_g P\). Uniformly at proportional clocks, we prove the actual, nontruncated moment convergence
\[
 \boxed{
 \frac1N\operatorname{Tr}D_c^2\longrightarrow M_2,\qquad
 \frac1N\operatorname{Tr}(R_c)_-^2\longrightarrow M_2,\qquad
 M_2=\sum_{d\in\mathbb Z}\int_{\mathbb T^2}
       \frac{dx}{\sigma_d(x)+\sigma_d(x)^{-1}} .
 }\tag{1}
\]
Here \(\sigma_d(x)\ge1\) is the larger singular value of the actual \(DF^d(x)\). The series converges exponentially by uniform hyperbolicity. The exact centered spectral-square UI follows from (1) and the bounded Gaussian spectral law. In particular the **centered** cutoff problem for its second spectral moment is solved; the macroscopic signed exceptional mode in the full matrix must still be treated separately as in 31839797. These are eigenvalues of a covariance comparator, not eigenphase point moments of \(U_N\). No scalar centered Weyl norm, \(J_2\), or Sine₂ assertion follows.

The extra ingredient is a rectangular two-ended classical Koopman HS bound and a uniform normalized HS Gaussian cutoff estimate, instead of only the trace-norm cutoff for bounded Lipschitz tests. All tools below are consequences of the already audited local leaf overlap, exact positive root shift decomposition, and terminal mark synthesis.

## 1. Rectangular classical two-ended Koopman HS estimate

Write \(T_d h=h\circ F^d\), and \(P_R\) for the ordinary Fourier projection \(|k_i|\le C_0 R\) with any fixed \(C_0\), \(R\ge2\). The leaf overlap theorem 20873fd1 §1 gives
\[
 \operatorname{Area}\{y:\operatorname{dist}(x,y)\le\delta_1,
       \operatorname{dist}(F^d y,z)\le\delta_2\}
 \le C(\delta_1^2\delta_2+\delta_1\delta_2\lambda_*^{-d})
\]
for all centers, small radii and \(d\ge1\), with the same bound for the inverse map. Using the positive Gaussian Fourier majorants now of two possibly unequal radii, its exact kernel calculation gives
\[
 \|P_{R_1}T_d P_{R_2}\|_{HS}^2
       \le C(R_2+R_1R_2\lambda_*^{-d}).
\]
Indeed the kernel product factor \(R_1^2R_2^2\), radii \(\delta_1\sim R_1^{-1}\), \(\delta_2\sim R_2^{-1}\), and dyadic sums give precisely the right side, with exponentially small large-radius tails as before. Apply the same proof to \(P_{R_2}T_{-d}P_{R_1}\), which is the adjoint, to obtain the symmetric estimate
\[
 \boxed{\quad
 \|P_{R_1}T_d P_{R_2}\|_{HS}
    \le C\big(\sqrt{\min(R_1,R_2)}
                  +\sqrt{R_1R_2}\lambda_*^{-|d|/2}\big),
 \qquad |d|\ge1.
 \quad}\tag{2}
\]
At \(d=0\) the trivial projection rank gives \(C\min(R_1,R_2)\). These are classical area operators, independent of \(N\) and valid at all integer \(d\); they are not quantum long-time Egorov.

## 2. Weighted Gaussian chirp shells and the mixed low-high cutoff

Let \(h=N^{-1/2}\), \(R_0=\sqrt N\), and write the full leading area synthesis for the Gaussian marks
\[
 S e_k(x)=e^{-\pi|hk|^2/2}\,e^{2\pi ikx}
                    e^{-i\pi(hk)^TQ(x)(hk)},\qquad S_c=SP.
\]
It has uniformly bounded operator norm by c23b0ddc's integral translation-factorization of the smooth-in-frequency Schwartz symbol, with true \(C^1\) stable \(Q\). The same holds for the half-Gaussian synthesis \(S_{1/2}\) with exponent \(-\pi|hk|^2/4\). Then \(S=S_{1/2}\operatorname{diag}(e^{-\pi|hk|^2/4})\).

Partition the index set into one central box \(|hk|\le1\) (fixed norm convention), and dyadic shells \(2^{j-1}<|hk|\le2^j\) for \(j\ge1\). Let \(S_j\) be the leading synthesis restricted to the shell (zero on other input coordinates), \(R_j=2^jR_0\), and let \(P_{R_j}\) denote a fixed enlarged physical Fourier projection. For \(j=0\) use the central box. From the half-Gaussian factorization,
\[
 \|S_j\|_{op}\le C b_j,\qquad b_0=1,\quad b_j=e^{-c4^j}\quad(j\ge1),
\tag{3}
\]
decreasing the fixed \(c>0\) so any fixed polynomial factors can be absorbed.

The corresponding leakage into physical Fourier modes beyond the enlarged box has the HS bound
\[
 \|(I-P_{R_j})S_j\|_{HS}\le C b_j .
\tag{4}
\]
Indeed each column is a character at \(k\) times a coefficient scalar function of \(x\) with gradient norm at most
\(C(1+|hk|^2)e^{-\pi|hk|^2/2}\) by \(C^1\) control of \(Q\). A physical output frequency beyond its enlarged box differs from \(k\) by at least \(c R_j\), so H¹ Fourier Parseval bounds the per-column squared tail by \(C R_j^{-2}(1+2^{4j})e^{-c'4^j}\). Sum the \(O(R_j^2)\) columns, absorb the polynomial into \(b_j\); for \(j=0\) the bound is just \(O(1)\). This holds for arbitrary submasks or additional diagonal multipliers in \([0,1]\).

For a separate low index mask \(|hk|\le\delta\), fixed \(0<\delta<1/2\), let \(S_{\mathrm{lo}}\) be the masked synthesis and \(R_{\mathrm{lo}}=\delta R_0\) (eventually \(R_{\mathrm{lo}}\ge2\)). It obeys \(\|S_{\mathrm{lo}}\|_{op}\le C\), \(\|(I-P_{R_\mathrm{lo}})S_{\mathrm{lo}}\|_{HS}\le C\) by the same argument (in fact better since \(|hk|^2\le\delta^2\)). Vanishing \(k=0\) does not change any bound.

Combining (2)–(4) and ideal-norm telescopes through the two enlarged output projections gives, for \(d\ne0\),
\[
 \|S_j^*T_d S_k\|_{HS}
 \le C b_jb_k[
  \sqrt{\min(R_j,R_k)}+\sqrt{R_j R_k}\lambda_*^{-|d|/2}+1].
\tag{5}
\]
The leakage terms are bounded in HS on one side and op on the other. The same holds with one or both shells replaced by a low mask and its designated radius and \(b=1\). At \(d=0\) replace the square-bracket main terms by \(1+\min(R_j,R_k)\). Since \(\sum_j b_j2^{Cj}<\infty\) for every fixed \(C\), summing both shell indices in (5) controls the full leading Gaussian shift matrix. In particular summing \(0\le d\le C_0\log N\) costs \(O(\sqrt N)\) in HS, since \(N^{1/4}\log N=o(\sqrt N)\). For a cross matrix with one low mask \(\delta\) and the full centered synthesis, the same cost divided by \(\sqrt N\) is at most \(C(\sqrt\delta+o(1))\) for each fixed \(\delta\): the decaying term sums to \(O(\sqrt\delta)\), the zeroth term \(O(\delta)\), and the \(R_1^{1/2}\log N/\sqrt N\) term vanishes. For one tail mask \(|hk|\ge L_0\) with \(L_0\gg1\) fixed, use all dyadic shells touching that region (first shell radius comparable to \(L_0\sqrt N\)); the normalized cross bound is at most \(C e^{-c' L_0^2}+o(1)\).

In particular for a diagonal cutoff \(C_\chi\), \(0\le\chi\le1\), equal to 1 on \(2\delta\le|\xi|\le L_0\) and supported in \(\delta\le|\xi|\le2L_0\), the difference between the full leading centered shift matrix and its twice cut version is the sum of two cross matrices, one involving \((1-C_\chi)\). Split that masked synthesis into the preceding low/high masks; all inequalities hold for these additional diagonal contractions. Therefore the normalized HS sum of these differences over early lags is bounded by
\[
 C(\sqrt\delta+e^{-c' L_0^2})+o(1),
\tag{6}
\]
with fixed cutoff first. The same bound applies at negative early lags by adjunction.

## 3. Restore the actual full Gaussian root covariance and prove HS cutoff

The weighted finite halo-corrected area synthesis differs from the leading synthesis in HS norm by \(O(1)\) on the full Gaussian frame: each first-order coefficient has \(\epsilon=1/\sqrt N\) times bounded physical coefficient and a fixed \(\xi\)-polynomial times the external Gaussian; summing squared column norms costs \(O(N\epsilon^2)=O(1)\). Higher corrections are smaller; the synthesis operator norms are uniformly bounded by splitting the Gaussian as above. Thus their contribution to each early cross comparison in HS is \(O(1)\), and its entire \(O(\log N)\) sum is \(o(\sqrt N)\), for both full and cutoff synthesis. For actual periodic-area comparison at these early lags, first restrict the full Gaussian index set to \(|hk|\le C\sqrt{\log N}\). Tails in synthesis HS are as small a fixed inverse power of \(N\) as required, by the Gaussian and fixed correction polynomials (as in c23b0ddc). After this restriction, there are \(O(N\log N)\) indices and the physical Hölder norms of the fixed halo functions and their shifts by \(O(\log N)\) are polynomial in \(N\). The ordinary periodic theorem (T) gives entrywise exponential transfer, negligible in HS and even after summing all early lags.

The middle cyclic times use 31839797's full Gaussian area mean vector \(\mu=e_0+o(\epsilon)\) in \(\ell^2\). Its centered mean \(P\mu=o(\epsilon)\); also \(C_\chi\mu=C_\chi P\mu\) since the cutoff vanishes at zero. Thus both full centered and cutoff middle rank-one sums have HS norm \(m\,o(\epsilon^2)=o(1)\) by the exact separated cyclic two-window Gibbs argument. Polynomial cutoff sizes and polynomially small entrywise remainders are handled exactly as in 31839797, with arbitrarily large fixed logarithmic seam.

Restore the finite exact corrected marks from common halo and leading-area transfer only where used, as in 20873fd1. On the full Gaussian positive root library the fixed Taylor remainder and halo error have synthesis HS \(O(N^{-3/2}\operatorname{polylog}N)+O(N^{-J})\) after fixed Gaussian cutoff; multiplying by bounded synthesis maps and summing \(O(N)\) cyclic shifts gives \(o(1)\). The full centered cyclic Gram is positive and has HS \(O(\sqrt N)\) by the preceding early/full-shell estimates and negligible middle contribution. The difference between the geometric and full cyclic comparator consists of exponentially small imprimitive extra copies in trace norm, by the actual squared-root instability weight and the \(O(N)\) weighted row norm. Replacing stability by the actual squared-root weights preserves positivity and has relative error \(O_B(N^{-1})+O(e^{-cm})\); since each geometric orbit contributes a positive rank-one vector Gram, exact cyclic scalar invariance gives a Hermitian sandwich of the weight difference by \(\pm o(1)\) times the stability comparator. The Schatten-4 sandwich bound used in the full Gaussian law implies HS error \(o(\sqrt N)\), also after any diagonal contraction.

It follows that the full centered actual geometric comparator has \(\|D_c\|_{HS}=O(\sqrt N)\), and its twice cut version \(D_\chi=C_\chi D_c C_\chi\) obeys the actual **normalized HS cutoff**
\[
 \boxed{\quad
  \limsup_N N^{-1/2}\|D_c-D_\chi\|_{HS}
       \le C(\sqrt\delta+e^{-c'L_0^2}).
 \quad}\tag{7}
\]
Constants may depend on the fixed map and Gaussian; the displayed high/low bounds are uniform in cutoff parameters in the stated ranges, since shells are summed by uniform factors \(b_j\) and the extra masks never enlarge derivative estimates (they act diagonally on input indices, not on physical \(x\)). The order is first \(N\to\infty\) at fixed cutoff; then \(\delta\to0,L_0\to\infty\). This removes the Gaussian tails and the small-cotangent portion even in normalized second spectral moment, not merely in trace norm for bounded tests.

## 4. Actual second moment and signed negative comparison

Choose the cutoff smooth real as in §2. For each such fixed cutoff, the compact-away-zero law 2f799d37 has **second moment convergence** by its stronger normalized-HS finite-lag truncation (2): compare square traces using the HS norm triangle and its uniform \(O(\sqrt N)\) bound from 20873fd1, then send lag cutoff \(L\to\infty\). At fixed lag the word trace formula (7) of 2f799d37 for \(p=2\) is exact in the limit. The cotangent orbit fiber formula gives
\[
 \lim_N N^{-1}\operatorname{Tr}D_\chi^2
    =\int w_\chi(\xi)S_{w_\chi}(x,\xi)\,dx\,d\xi,\qquad
      w_\chi=w\chi^2 .
\]
This particular unbounded test is justified by the HS truncation, not merely by empirical bounded tests. For any two selfadjoint matrices \(A,B\),
\[
 N^{-1}|\operatorname{Tr}A^2-\operatorname{Tr}B^2|
 \le N^{-1/2}\|A-B\|_{HS}\,
     N^{-1/2}(\|A\|_{HS}+\|B\|_{HS}).
\]
Both full and cut norms are \(O(\sqrt N)\) (diagonal contraction only reduces HS). Use (7), then let the cutoff exhaust the Gaussian, dominated by the integrable \(w S_w\) from b7a5a781 §3. This proves first limit in (1), with the explicit Gaussian determinant formula for \(M_2\) already derived there.

Finally \(R_c=(Pl)(Pl)^*-D_c\) is a positive rank-one update of \(-D_c\). Its negative eigenvalues' magnitudes interlace those of \(D_c\); the difference between the two summed squared nonnegative spectra is between zero and \(\|D_c\|_{op}^2\), by telescoping the adjacent squared intervals (padding by zero if one negative eigenvalue is lost). By 31839797, \(\|D_c\|_{op}=o(\sqrt N)+O(\log N)=o(\sqrt N)\). Thus the normalized second negative-moment difference tends to zero **independently of the size of the signed vector**. This proves the second limit of (1). Combining actual second moment and bounded negative spectral law gives uniform integrability of the centered spectral-square tails. The full signed matrix has separate identity/mixed macroscopic eigenvalues, so this second-moment statement is deliberately only centered.

For the bare cat map \(S\) (reference, not the actual kicked value), with \(H=\log(3+2\sqrt2)\), \(S^d\) has diagonal \(\cosh(dH)\), off-diagonals \(\sqrt2\sinh(dH)\), \(\sinh(dH)/\sqrt2\) (or the inverse orientation). Thus the denominator in (1) is \(\sqrt{4+(9/2)\sinh^2(dH)}\), and the bare reference is \(1/2+2\sum_{d\ge1}[4+(9/2)\sinh^2(dH)]^{-1/2}\approx0.8831935575\). The actual map uses its true derivative in (1).

This is an actual full Gaussian geometric-covariance moment theorem. It does not evaluate the native scalar centered Weyl energy or the positive exceptional rank-one vector, and does not imply microscopic eigenphase pair UI.
