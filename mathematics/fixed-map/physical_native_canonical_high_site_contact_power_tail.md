# Power-saving pruning of literal high synchronous-site-contact shells

**Claim ID:** `BGS-TRACE-824`. Use the original quantized kicked cat map \(U_N=e^{iN\tau A_N}M_N\), \(\tau=10^{-80}\), zero character, all sufficiently large odd \(N\). The exact marker and canonical normalization are the ones in the basic high-contact cutoff ([TRACE-823](physical_native_canonical_high_site_contacts.md)). This note strengthens that cutoff at a fixed multiple of \(N/\log N\). It is not a numerical estimate, an altered-map comparison, a result for smaller contact counts, or a proof of the BGS limit.

For ordered rooted cyclic **coordinate** paths \(x,y\) of length \(m\), let \(C_{m,j}\) be their ordinary signed supertrace subtotal when \(x_i=y_i\) at exactly \(j\) synchronous integer clocks. Use \(w(t)=16(1-4|t-3/2|)_+^2\) and set \(a_{N,j}=N^{-2}\sum_{m\ge1} w(m/N)C_{m,j}\).

**Theorem.** For every \(\epsilon>0\) there is \(C_\epsilon\) such that uniformly over integers \(K\ge C_\epsilon N/\log N\),
\[
 \left|\sum_{j>K} a_{N,j}\right|=O_\epsilon(N^{-1+\epsilon}),\qquad
 \sum_{j>K}|a_{N,j}|=O_\epsilon(N^{-1/2+\epsilon}).
 \tag{1}
\]
The absolute values in the second estimate are taken **after** the full signed canonical clock sum separately for each contact count. The theorem does not bound the sum of absolute path amplitudes or absolute values separately at every clock.

## 1. Canonical rank removal for complex-marked contractions

Work in normalized matrix Hilbert–Schmidt space with \(V=\operatorname{Ad}_{U_N}\); throughout this proof operator traces, nuclear norms and superoperator Frobenius norms are ordinary, with no additional division by rank. Let \(P_{\mathrm{site}}\) be the full rank-\(N\) coordinate-diagonal projector and \(Q=I-P_{\mathrm{site}}\). The finite polynomial
\[
 F_N(u)=N^{-2}\sum_m w(m/N)\operatorname{Tr}
                   (((Q+uP_{\mathrm{site}})V)^m)
       =\sum_j a_{N,j}u^j
 \tag{2}
\]
is exact in the site pair basis. For all \(|u|\le1\) its marked transfer is a contraction.

The following rank bound works for **any** finite contraction \(W\), in particular for these complex marked contractions. For an orthogonal projection \(B\) of rank \(d\) and \(W_B=(I-B)W(I-B)\) on the complementary range, put \(H_B(z)=B(I-zW)^{-1}B|_{\operatorname{ran}B}\). Congruence of \(I-|z|^2W^*W\) by \((I-zW)^{-1}\) shows \(\Re H_B\succeq I/2\). Its analytic logarithm \(g(z)=\operatorname{Tr}\log H_B(z)\), normalized by \(g(0)=0\), then satisfies \(|\Im g|\le\pi d/2\) by its right-half-plane eigenvalues. Block complementary determinants give
\[
 m[z^m]g=\operatorname{Tr}W^m-\operatorname{Tr}W_B^m .
\]
For all complex coefficients the positive Fourier coefficient of \(\Im g(b e^{2\pi i\theta})\) at \(m\ge1\) equals \(b^m[z^m]g/(2i)\). Test this equality by the finite kernel \(\sum_m m w(m/N)e^{-2\pi i m\theta}\) and let \(b\uparrow1\).

For clarity the undamped kernel has \(L^1\) norm at most \(32\sqrt3\,N\): for odd \(N\), the half-grid symmetry about \(3N/2\) gives \(\sum_m m w(m/N)=(3/2)N\sum_m w(m/N)\le4N^2\) by convex midpoint undercount on both halves of the tent. Also \(\operatorname{TV}((t w(t))')=768\): the derivative runs from \(0\) to \(208\), jumps to \(-176\), and increases to \(0\). The triangular-hat second-difference bound gives the kernel envelope \(\min(4N^2,48/d(\theta,\mathbb Z)^2)\) and the stated integral bound. We obtain, uniformly in \(W\), an additive removal cost bounded by \(32\pi\sqrt3\,d/N<175d/N\). No reality assumption on \(W\) or the coefficients is used.

## 2. Joint bright rank and unchanged exact return matrices

Split off the scalar identity direction, a reducing eigenvector of \(V\) with eigenvalue 1. Its marked trace contribution is \(u^m\), giving canonical modulus at most \(3/N\) on the u-disk because the midpoint bound gives \(\sum_m w(m/N)\le(8/3)N\). Write \(P\) for the remaining traceless site-diagonal space. The \(Q\) space is unchanged.

For \(j\ge1\), \(A_j=PV^jP\) has squared ordinary Frobenius norm \(\sum_{x,y}|(U_N^j)_{xy}|^4-1\): the complete position matrix has entries \(|(U_N^j)_{xy}|^2\), is doubly stochastic, and its constant block is removed. The maintained exact [fixed-power plane-comb estimate](fixed_power_plane_comb_flatness.md), used in TRACE-755 R4 and at the TRACE-823 baseline, gives \(|(U_N^j)_{xy}|\le200^j/\sqrt N\), with one threshold for all positive \(j\). The sum of squared entries of \(U_N^j\) is \(N\), so \(\|A_j\|_2\le200^j\).

Let \(B_j=PV(QV)^{j-1}P\) be the complete first return on \(P\). It is contractive, and formal renewal \(H(I-\Phi)=I\) gives \(B_j=A_j-\sum_{\ell=1}^{j-1}A_\ell B_{j-\ell}\). In ordinary Frobenius norm
\[
 \|B_j\|_2\le\sum_{\ell\le j}200^\ell\le(200/199)200^j.
\]
Choose \(\epsilon_0=\min(\epsilon,1)/2,\ \alpha=\epsilon_0/8,\ c=\epsilon_0/(8\cdot 5.3)\), \(J=\lfloor c\log N\rfloor\), \(k=\lceil2/\alpha\rceil\). Project onto the joint span \(P_B\le P\) of all left and right singular vectors whose singular values exceed \(N^{-\alpha}\), for all \(B_j\), \(1\le j\le J\). Since \(\log200<5.3\),
\[
 \operatorname{rank}(P_B)\le
   2N^{2\alpha}\sum_{j\le J}\|B_j\|_2^2 <3N^{\epsilon_0/2}.
 \tag{3}
\]
The bright deletion commutes with \(Q+uP\), so §1 removes it simultaneously for all \(|u|\le1\), at cost \(525 N^{-1+\epsilon_0/2}\). Put \(P'=P-P_B\), and \(V'=(P'+Q)V(P'+Q)\) on this remaining space. Its exact first return on \(P'\) is \(B'_j=P'B_jP'\): all internal states are in the unchanged \(Q\) space, so no bright intermediate visit was present in the original \(B_j\). This is not the compression of \(A_j\). For \(j\le J\), \(\|B'_j\|\le N^{-\alpha}\). The marked compression multiplies this return once, at arrival, by \(u\).

## 3. Uniform relative determinant and finite degree

Let \(\Phi=\sum_{j\ge1} z^j B'_j\), \(S=\sum_{j\le J}z^j B'_j\), \(T=\Phi-S\), and write \(S_u=uS,T_u=uT,\Phi_u=u\Phi\). Set \(\delta=J N^{-\alpha}\), so \(\sup_{|z|\le1,|u|\le1}\|S_u(z)\|\le\delta\). The contraction colligation gives \(\|\Phi_u(z)\|\le |z|\) on the open disk. In fact for a block contraction \(W\) in the \(P'\oplus Q\) splitting and \(y=z(I-z W_{QQ})^{-1}W_{QP'}x\), one has \(zW(x,y)=(\Phi_W(z)x,y)\); taking norms proves the claim, including for \(W=(Q+uP')V'\).

Write
\[
 \Lambda_u=(I-S_u)^{-1}T_u,\qquad
 \Lambda_{<k,u}=\sum_{a=0}^{k-1}S_u^aT_u .
\]
The ordered factorization \(I-\Phi_u=(I-S_u)(I-\Lambda_u)\) separates the pure short logarithm. A term of \(\Lambda_{<k,u}\) is one long return preceded by at most \(k-1\) short returns. At the formal level the trace logarithm \(\sum_{\ell\ge1}\operatorname{Tr}\Lambda_{<k,u}^\ell/\ell\) counts the retained rooted cyclic walks after the usual external \(m[z^m]\): rotate to a marked long return; the \(m\) positions divided by the \(\ell\) long distinguished marks gives the exact multiplicity, also when the walk has a proper period. Equivalently this is the formal expansion of the relative Schur determinant. No pathwise approximation is used.

On \(|z|\le r=e^{-1/N}\), put \(H_u=(I-\Phi_u)^{-1}\), \(\|H_u\|\le2N\), \(\|H_u\|_1\le2N^2\). When \(\delta\le1/4\), \(\|\Lambda_u\|\le5/3\). Then
\[
 E_u=(I-\Lambda_u)^{-1}(\Lambda_u-\Lambda_{<k,u})
     =H_u(I-S_u)S_u^k\Lambda_u
\]
has \(\|E_u\|\le5N\delta^k\) and \(\|E_u\|_1\le5N^2\delta^k\). This uses the displayed factor order, not a commutation. Eventually \(5N\delta^k<1/2\). Since \(I-\Lambda_{<k,u}=(I-\Lambda_u)(I+E_u)\), all analytic logarithms on \(|z|\le r\) use the zero value at \(z=0\) and the full-minus-retained mixed logarithm is \(\operatorname{Tr}\log(I+E_u)\), bounded by \(10N^2\delta^k\). The matrix log branch is its convergent power series for \(E_u\); there is no winding ambiguity.

The weighted physical coefficient kernel at this radius uses \(f(t)=e^t t w(t)\) and coefficients \(N f(m/N)\). It has \(L^1\) norm \(<1500N\). One explicit calculation is \(e^2<8\), and on the flanks \(h=t w(t)\) obeys \(|h|\le28, |h'|\le240, |h''|\le1152\) with derivative jump \(384\); hence \(\operatorname{TV}(f')<10000\). The coefficient sum is at most \(224N^2\) for \(N\ge2\), and the normalized circle envelope is \(\min(224N^2,625/d(\theta,\mathbb Z)^2)\). The integral of its real-line extension is \(4\sqrt{224\cdot625}\,N<1500N\). The mixed pruning therefore costs at most \(15000N\delta^k\) in the normalized weighted trace. In the all-short logarithm, the \(z^m\) coefficient only involves powers at least \(\lceil m/J\rceil\) of \(S_u\). The uniform norm on \(|z|=1\) bounds that coefficient by \((4/3)N\delta^{\lceil m/J\rceil}\). Using \(\sum_m m w(m/N)\le4N^2\), deleting this entire pure-short part costs less than \(6N\delta^{\lceil5N/(4J)\rceil}\).

Let \(G_N(u)\) be the weighted retained polynomial, including the \(Q\)-only trace (degree zero). Each mixed block \(u^{a+1}S^aT\) for \(0\le a<k\) has \(z\)-degree at least \(J+1\) and \(u\)-degree at most \(k\); hence after extracting a physical \(z^m\) coefficient its degree in \(u\) is at most \(k\lfloor m/(J+1)\rfloor\). This is exact, not a typical degree estimate. In particular
\[
 \deg G_N\le \frac{7k}{4c}\frac N{\log N},\qquad
 \|F_N-G_N\|_{L^\infty(|u|\le1)}
 \le \eta_N:=\frac3N+525N^{-1+\epsilon_0/2}+15000 N\delta^k
                 +6N\delta^{\lceil5N/(4J)\rceil}.
 \tag{4}
\]
All constants are fixed once \(\epsilon\) is fixed, aside from the threshold of the literal plane-comb theorem. Since \(\alpha k\ge2\), \(N\delta^k\le J^k/N\); eventually \(J^k\le N^{\epsilon_0/2}\), and the pure-short term is superpolynomially small. Thus \(\eta_N\le15534 N^{-1+\epsilon_0/2}\) for all sufficiently large odd \(N\).

## 4. Hard coefficient extraction for the original path count

The coefficients of (2) are those of the literal changed-label-free coordinate paths. The polynomial \(G_N\) need not agree with any given original low coefficient. For every integer \(K\ge\deg G_N\), indices \(j>K\) in \(F_N\) coincide **exactly** with those in \(F_N-G_N\). If \(K\ge\deg F_N\) the tail is empty. Otherwise \(K<7N/4\); subtracting the partial sum at \(u=1\) uses the one-sided finite Dirichlet kernel whose \(L^1\) is at most \(1+\log(K+1)\) by the envelope \(\min(K+1,1/(2d(\theta,\mathbb Z)))\). Consequently
\[
 \left|\sum_{j>K}a_{N,j}\right|\le(2+\log(2N))\eta_N .
\]
Parseval on the u-circle gives the coefficient \(\ell^2\) norm at most \(\eta_N\); there are at most \(2N\) relevant coefficients for all sufficiently large \(N\). Thus \(\sum_{j>K}|a_{N,j}|\le\sqrt{2N}\,\eta_N\). With (4) these prove (1), for example with \(C_\epsilon=75k/\epsilon_0\). No optional phase or dimension average and no replacement of original coordinate-shell coefficients by coefficients of the projected basis occur.

## Dependencies and verification

[TRACE-823](physical_native_canonical_high_site_contacts.md) is the baseline for the literal marker, sign convention and original squared-tent statistic; its simpler comparison needs no bright pruning. [TRACE-755](physical_native_pinned_return_channels.md) supplies the exact cyclic first-return framework and cited uniform plane-comb input. The general complex-contraction rank removal needed here is proved explicitly in §1 rather than assumed to follow from results for real or unitary markers. The separate finite replay checks exact root/count and clustered degree identities on synthetic rational transfers and rational constants; it does not validate or replace the asymptotic proof. Independent review checks exact bright rank, relative logs and recovery of the original literal contact coefficients. The complete lower-contact sum and the BGS limit remain open.
