# Fixed-block relative deck uniformity and rare-noise trace stability

**BGS-TRACE-1043.**

Use the native [one-kick complete Weyl matrix theorem](physical_full_deck_weyl_matrix_20261208.md), specifically its probability-character decay and strict gap. The following refined bounds concern the incoherent probability of fine tuple histories, not the coherently recompressed Weyl coefficient of \(U^b\). The earlier [temporal affine offset ramp](physical_temporal_affine_offset_ramp_20261208.md) uses related Schatten Hölder estimates for general offset products. Here the matched-only trace norm directly yields a relative-uniform frame and rare-noise trace and determinant comparisons.

## 1. Uniform trace class and relative uniformity

On the ordinary \(N^2\)-dimensional Hilbert--Schmidt space define
\[
 \mathscr K=\sum_v W_v\otimes\overline{W_v}
             =\sum_v p_v\operatorname{Ad}(F_v),\qquad
 \Omega=N^{-1/2}\operatorname{vec}(I),\quad P=|\Omega\rangle\langle\Omega|.
\]
In the orthonormal Weyl basis, \(\mathscr K\) is the metaplectic Weyl permutation times the Fourier character
\(\chi_N(u)=\sum_v p_v\exp(2\pi i\sigma(v,u)/N)\), where \(\chi_N(0)=1\).
The native theorem gives
\[
 |\chi_N(v)|\le C_\tau(1+d(v))^{-1/21},\qquad
 \max_{v\ne0}|\chi_N(v)|\le q_\tau<1 .
\]
Here \(d\) is centered deck distance; the exact metaplectic permutation and any unit scalar convention phases leave singular values unchanged. The nonconstant singular values of \(\mathscr K^b\) are exactly products of the \(b\) character magnitudes on successive cat labels. For \(b_0=43>42\), Hölder across the \(b_0\) factors and invariance of counting under the cat give
\[
 \|\mathscr K^{b_0}-P\|_{1,\mathrm{ord}}
 \le \sum_{v\ne0}|\chi_N(v)|^{b_0}
 \le C_\tau'.
\]
The last sum is uniformly bounded because a centered two-dimensional shell of radius \(r\) has \(O(r)\) points, and \(43/21>2\). Hence for every \(b\ge43\),
\[
 \|\mathscr K^b-P\|_{1,\mathrm{ord}}
 \le C_\tau' q_\tau^{b-43}=:\epsilon_b .
 \tag{1}
\]
These are ordinary superoperator trace norms, not normalized physical Schatten norms. This does not imply any contraction for the actual physical adjoint.

Let \(\nu_b(g)=\sum_{a:\,\mathrm{net}(a)=g}p_a\) be the probability of the net Weyl grade of the exact fine ordered \(b\)-tuple alphabet, with \(p_a=\prod p_{v_i}\). Products \(F_a\) are phased \(D_gM^b\); this defines a random affine convolution, not a coherent sum of amplitudes. Independence of fine probabilities gives the product character (with the corresponding dual indexing),
\(\widehat\nu_b(v)=\prod_{j=0}^{b-1}\chi_N(S^jv)\).
Thus finite Fourier inversion and the same Hölder bound show
\[
 \sup_g |N^2\nu_b(g)-1|\le\epsilon_b .
 \tag{2}
\]
A sufficiently large fixed \(b\), depending on the literal \(\tau\) and the desired error, achieves relative uniformity uniformly in large \(N\); no practical bound on its size at \(\tau=10^{-80}\) is asserted.

For arbitrary unit vectors \(x,y\), Weyl orthogonality and (2) give
\[
 \frac{1-\epsilon_b}{N}\le
 \sum_a p_a|\langle x,F_a y\rangle|^2
 \le\frac{1+\epsilon_b}{N}.
\]
For any unitary \(Y\), ordinary trace Parseval similarly gives
\(\sum_a p_a|\operatorname{Tr}(F_aY)|^2=1+O(\epsilon_b)\).
In particular for arbitrary spectral subspaces \(E_I,E_J\) of actual \(U\), of ranks \(n_I,n_J\),
\[
 \sum_a p_a\operatorname{Tr}(E_I F_a E_J F_a^*)\in
 [(1-\epsilon_b)n_In_J/N,(1+\epsilon_b)n_In_J/N].
\]
This is a uniform positive random-affine frame, but \(F_a\) are not the physical smooth Hamiltonian generator. A microscopic bound on the averaged frame is equivalent to unmarked occupancy control, not automatic.

## 2. Rare-noise traces

Put \(T_b=\operatorname{Ad}(U^b)\), \(C_z=zT_b+(1-z)\mathscr K^b\) for \(0\le z\le1\). Both fix \(\Omega\), preserve \(\Omega^\perp\), and are contractions. On the complement expand \(C_z^r\) into products of deterministic and noisy factors. Every product containing at least one noisy factor has trace absolutely bounded by \(\epsilon_b\), since that factor has ordinary trace norm bounded by (1) and the remaining factors have operator norm at most one. The total nonempty-noise weight is \(1-z^r\). Consequently
\[
 \left|\operatorname{Tr}(C_z^r)-1-z^r(|\operatorname{Tr}U^{br}|^2-1)\right|
 \le (1-z^r)\epsilon_b .
 \tag{3}
\]
Conditionally on at least one noisy block, the ordinary squared trace averaged over placements and affine grades is therefore \(1+O(\epsilon_b)\) at every length. This holds for arbitrary \(r\), not just Heisenberg times. For \(z=e^{-s/N}\), \(s\ge0\) fixed, summing the canonical band at \(r\sim N/b\) with normalized weight \(N^{-2}\) gives discrepancy \(O_s(\epsilon_b/(b^2N))\) from the explicitly damped actual physical sum. Fixed \(z<1\) instead exponentially damps the unmarked part; dividing by this damping is not controlled by (3).

## 3. Uniform interior determinant comparison

For each fixed \(b\ge43\), let \(L_b=\mathscr K^b-P\) restricted to traceless Hilbert--Schmidt space. The same Hölder estimate, with the last output label forced outside a fixed Weyl ball of radius \(R\), gives
\[
 \sup_N\|(I-\Pi_R)L_b\|_1\longrightarrow0\qquad(R\to\infty).
 \tag{4}
\]
Indeed one factor of the Hölder bound is a tail of \(\sum_v |\chi_N(v)|^{43}\) with \(d(v)>R\), which tends uniformly to zero; other factors remain bounded. By fixed classical covariance and Egorov, the scalar spectral measure of \(T_b\) on each fixed nonzero Weyl symbol converges weakly to the corresponding atomless spectral measure for the classical Koopman operator of the actual mixing map iterated \(b\) times. Atomlessness follows from area mixing. It implies a uniform shrinking-arc concentration bound for these finitely many Weyl symbols.

Let \(z=e^{-s/N}\), \(s\ge0\), and \(|\zeta|\le e^{-c/N}\), \(c>0\). For a fixed Weyl symbol \(e_v\) on the traceless space,
\[
 \sup_{|\zeta|\le e^{-c/N}}
 N^{-1}\|(I-\zeta zT_b)^{-1}e_v\|\to0.
 \tag{5}
\]
To see this, split the diagonal spectral measure into an arc of radius \(\eta\) around the resolvent center and its complement. On the near arc the squared normalized resolvent is at most a constant depending on \(c\), while off it the normalized bound is \(O(N^{-2}\eta^{-2})\); take \(N\to\infty\) and then \(\eta\downarrow0\). For radii bounded away from one the bound is immediate.

Apply (5) to the finitely many output vectors of \(\Pi_R L_b\); their row norms are uniformly bounded. For the tail use (4) and \((1-z)/(1-|\zeta|z)=O(1)\). This proves
\[
 \sup_{|\zeta|\le e^{-c/N}}
 \|\zeta(1-z)(I-\zeta zT_b)^{-1}L_b\|_1=o(1).
\]
The finite-dimensional determinant identity on traceless space now gives
\[
 \frac{\det_{\Omega^\perp}(I-\zeta C_z)}
      {\det_{\Omega^\perp}(I-\zeta zT_b)}=1+o(1)
 \quad (|\zeta|\le e^{-c/N}).
 \tag{6}
\]
Uniformity for all \(b\ge43\) follows by treating any finite range of \(b\) first and then using (1) directly on its complement. The full determinant includes the separate scalar ratio \((1-\zeta)/(1-\zeta z)\), which is not generally one in this window. These comparisons do not give a new raw form factor limit; the remaining noiseless coherent contribution is precisely the unknown one.
