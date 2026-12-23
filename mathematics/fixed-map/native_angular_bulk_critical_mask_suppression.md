# Actual microscopic bulk resolvent escapes critical-size output masks

**Claim:** `BGS-TRACE-1085`.


The main native asymptotic estimates are pointwise in angle. This uses the literal uniform critical-position anti-sparsity theorem for **every** quasimode (TRACE-760), actual short entry bounds, and the rank-one/open bulk Ward identities. It excludes confinement of any unbounded angular bulk peak to adaptive critical-size output sets, and shows asymptotic \(L^1\) removal for a growing family of native arithmetic residue masks. It does not bound the full positive bulk, its unweighted square tail, or the full form factor.

Fix \(a>0\), \(z=e^{-a/N+i\theta}\), \(G=(I-zW)^{-1}\), where \(W=U_N\) is the original pinned map, or its fixed-aperture weak-rail cut (TRACE-1060). Write \(c=(1-|z|^2)/N\). A mask \(\mathcal S\) is any union of entries \((x,y)\) with at most \(D\sqrt N\) allowed output sites \(x\) for each input column \(y\), fixed \(D\). It may depend arbitrarily on \(N,\theta,W\) and the matrix entry values. Masking is entrywise and contractive for the unnormalized Hilbert--Schmidt norm. Define \(\mathfrak b_{\mathcal S}(R)=c\|{\bf1}_{\mathcal S}R\|_{\rm HS}^2\); entries of a compression's inverse are always embedded in the original position basis.

## 1. Uniform angular escape for the actual closed resolvent

Let \(E_\theta\) be the spectral projector of \(W\) onto phase distance at most \(\delta_N=N^{-1/4}\) from \(-\theta\). Every normalized vector of this subspace is an \(O(\delta_N)\) actual-\(U\) quasimode: for the cut use \(\|W-U\|_{\rm op}=o(\delta_N)\) from fixed weak rails. Consequently TRACE-760 gives
\[
 \epsilon_N(D):=\sup_{\theta,\ |S|\le D\sqrt N}\|P_S E_\theta\|^2=o(1).
\]
On \(I-E_\theta\) the resolvent has op norm \(O(N^{1/4})\) by denominator separation, uniformly in angle. Columnwise application of the preceding anti-sparsity estimate and HS contraction gives
\[
 \sqrt{\mathfrak b_{\mathcal S}(G)}
 \le \sqrt{\epsilon_N(D)\,\nu_W(a,\theta)}+C_a N^{-1/4},\qquad
 \nu_W=c\|G\|_{\rm HS}^2 .
\]
Indeed the near part's masked Hilbert norm is at most \(\sqrt{\epsilon_N}\|E_\theta G\|_{\rm HS}\). The far full squared norm is at most \(C N^{3/2}\), multiplied by \(c=O_a(N^{-2})\). This does not claim uniform boundedness of \(\nu_W\) or any sharp rate for \(\epsilon_N\). It does say that an unbounded actual microscopic angular spike cannot live primarily in an arbitrary matched critical-size block or in the largest \(D\sqrt N\) entries selected separately from each column.

## 2. Arbitrary fixed rank Schur opening preserves this masked norm

Let \(J:\mathbb C^r\to\mathbb C^N\) be any aperture isometry (not necessarily coordinate), \(A\) the complementary compression of \(W\), and \(M=J^*GJ\). The embedded exterior inverse is exactly
\[
 \widetilde R_A =G-GJ M^{-1}J^* G .
\]
Indeed the right side is zero on the aperture on both sides and its exterior block is the Schur inverse. Write \(D_M=\Re M\ge I/2\), \(U_P=J^*G^*GJ=J^*GG^*J=(2D_M-I)/(1-|z|^2)\). The latter is closed Ward plus normality of \(G\). For the correction \(L=GJ M^{-1}J^*G\), polar or Gram multiplication gives
\[
 \|L\|_{\rm HS}^2=\|U_P^{1/2}M^{-1}U_P^{1/2}\|_{\rm HS}^2
       \le 4r/(1-|z|^2)^2.
\]
To see the bound, factor \(M=D_M^{1/2}(I+iB)D_M^{1/2}\) with \(B\) Hermitian. Then \(\|D_M^{1/2}M^{-1}D_M^{1/2}\|\le1\) and \(\|D_M^{-1/2}U_P^{1/2}\|^2\le2/(1-|z|^2)\). The near part of the masked \(L\) therefore costs at most \(C_a r\epsilon_N\) in scaled squared norm. Also
\[
 \|M^{-1}J^*G\|_{\rm HS}^2\le {4r\over 1-|z|^2},
\]
since \(M^{-1} D_M M^{-*}=\Re M^{-1}\), \(\|M^{-1}\|\le2\). The far part of \(L\) therefore costs at most \(C_a r N^{-1/2}\) in scaled squared norm. Combining by triangle yields uniformly
\[
 \left|\sqrt{\mathfrak b_{\mathcal S}(\widetilde R_A)}
       -\sqrt{\mathfrak b_{\mathcal S}(G)}\right|
 \le C_a\sqrt{r(\epsilon_N(D)+N^{-1/2})}.
\]
In particular this is \(o(1)\) for every fixed-rank aperture, uniformly in its location and angle. For growing rank the explicit right side applies but is not assumed to tend to zero. Since total closed/open bulk densities differ by \(O_a(r)\) for a fixed rank by the earlier Schur and Ward bounds, every unbounded angular bulk peak escapes every such adaptive mask by a vanishing relative fraction. This does not yield a total upper bound; it identifies a native necessary spatial structure of any large peak.

## 3. Absolute masked comparison also for the logarithmic native block Krylov aperture

Use the actual block Krylov setup of TRACE-1062 with fixed rank \(r\) coordinate seed \(J\) and \(k=\lfloor\log N/(12\log200)\rfloor\). Write \(E_j=\operatorname{span}_{0\le \ell<j} W^\ell\operatorname{ran}J\). Let \(V\) be the final residual rank-\(r\) isometry on \(E_k\ominus E_{k-1}\), \(A_V\) the compression to \(V^\perp\), and \(A_k\) the compression to \(E_k^\perp\). In \(V^\perp=E_{k-1}\oplus E_k^\perp\), \(A_V=\left(\begin{smallmatrix}D&X\\0&A_k\end{smallmatrix}\right)\), as \(W E_{k-1}\subset E_k\). Thus
\[
 R_{A_V}=\begin{pmatrix} R_D&zR_D X R_{A_k}\\0&R_{A_k}\end{pmatrix}.
\]
The crossed block has range in \(R_D\operatorname{ran}X\), itself contained in \(R_D(E_{k-1}\ominus W E_{k-2})\), since for \(y\perp E_k\) and \(w=W u\), \(u\in E_{k-2}\), one has \(\langle w,W y\rangle=0\).

Here is the quantitative geometry of that short range. In the block powers basis \(J,WJ,\dots,W^{k-2}J\), the synthesis Gram is \(I+O(k\varepsilon)\) with \(\varepsilon=O_r(N^{-5/12})\) for the stated actual map or fixed cut. The coefficient version of \(D\) is the nilpotent shift with an \(O(k\varepsilon)\) final column in op norm, by the audited block Gram solve. The residual of \(J\) against \(W E_{k-2}\) has coefficient operator distance \(O(k\varepsilon)\) from the first-coordinate block embedding and remains a basis of \(E_{k-1}\ominus W E_{k-2}\). The shift resolvent has norm at most \(k\); by Neumann comparison the companion resolvent has norm \(O(k)\) and differs from the shift resolvent by \(O(k^3\varepsilon)\) in op norm. It follows uniformly for \(u\in\mathbb C^r\) that a vector \(v\) in this \(R_D\)-residual range has form
\[
 v=\sum_{\ell=0}^{k-2} z^\ell W^\ell Ju+O(k^3\varepsilon)\|u\|,\qquad
 \|v\|\gtrsim\sqrt{k}\|u\|.
\]
For any allowed output set \(S\) of at most \(D\sqrt N\) sites, the zeroth term has norm at most \(\|u\|\) there, and the subsequent terms have norm at most
\[
 C_D\sqrt r N^{1/4}
       \sum_{\ell=1}^{k-2}
       \left(200^\ell/\sqrt N+C\ell\tau R^2/N\right)\|u\|
 =o(1)\|u\|,
\]
by the actual short-entry theorem (the term with weak-cut width \(R\) is omitted for \(W=U\); \(R\) is fixed here). Hence every such restriction costs \(O(1/k)\) of the vector's squared mass. This bound applies separately to every column of the crossed resolvent block.

Its **full** scaled HS squared norm remains \(O_{a,r}(1)\) unconditionally. Indeed by orthogonality the full scaled difference of the two triangular bulk resolvent squares is the sum of the \(D\) block and crossed block. It equals \(b_{A_V}-b_{A_k}=\nu_D-j_{A_V}+j_{A_k}\le O_a(r k/N)+C_a r\), as \(D\)'s eigenvalues are uniformly deep by TRACE-1062 and both apertures have defect rank at most \(r\) (for \(A_k\) use \(W E_{k-1}\subset E_k\)). For the short block itself the scaled full HS squared norm is \(O_{a,r}(k^3/N^2)\) by its companion resolvent op bound. The masked crossed squared norm is therefore \(O_{a,r}(1/k)\). Apply the fixed-rank masked comparison to \(A_V\) and then strip the short block. The conclusion is
\[
 \sup_{\theta,\mathcal S}\left|\sqrt{\mathfrak b_\mathcal S(\widetilde R_{A_k})}
                  -\sqrt{\mathfrak b_\mathcal S(G)}\right|
 \le C_{a,r,D}\left(\sqrt{\epsilon_N+N^{-1/2}}+k^{-1/2}+k^{3/2}/N\right)=o(1).
\]
Thus a log-depth aperture, despite removing \(\Theta(\log N)\) genuine native Krylov directions, still has the same critical-mask angular escape absolutely in this square-root metric.

## 4. Actual asymptotic Abel bulk removal for high position-conductor residue masks

For \(d=41^j\), let \(\mathcal S_j=\{(x,y):x\equiv y\bmod d\}\). If \(j\ge\lceil n/2\rceil\), every output set has at most \(\sqrt N\) sites, so the preceding masked estimates apply uniformly to all such \(j\). There is also a native angular-integrated bound, using full closed powers. Denote by \(B_j(m)=N^{-1}\|{\bf1}_{\mathcal S_j}U^m\|_{\rm HS}^2\) the true residue-return probability. For \(W=U\),
\[
 \int\mathfrak b_{\mathcal S_j}(G)\,{d\theta\over2\pi}
     =(1-\rho^2)\sum_{m\ge0}\rho^{2m}B_j(m).
\]
This follows from orthogonality of time Fourier coefficients, without replacing the true resolvent by an annealed Markov sum. In TRACE-1003, \(B_j(m)=d^{-1}\sum_{a:\,\mathrm{cond}(a)\mid d}c_a(m)\) with \(c_0=1\), and for each nonzero \(a\), \(\sum_{m\in I}|c_a(m)|^2\le C\) on any consecutive block of length \(H\), \(H\to\infty\), \(H\ll N\), by the shifted native positional frame. Break the exponential sum into such blocks; the normalized Abel average of \(|c_a|^2\) is \(O_a((1-\rho^2)/(1-\rho^{2H}))=O_a(1/H)\). Cauchy and the \(1/d\) coefficient therefore give
\[
 \int\mathfrak b_{\mathcal S_j}(G)\,{d\theta\over2\pi}
       =d^{-1}+O_a(H^{-1/2})=o(1)
\]
uniformly over the stated growing residue thresholds. This Abel-weighted conclusion also holds for a fixed weak-rail cut: \(\|W^m-U^m\|_{2,N}\le m\|W-U\|_1/\sqrt N\), the previous weak cut has \(\|W-U\|_1=O(\tau R^3/N)\), and normalized geometric mean of \(m^2\) is \(O_a(N^2)\). Thus the Abel-time squared norm difference is \(O_a(\tau^2R^6/N)\). The fixed-rank and log-depth masked comparisons then give the same **\(L^1=o(1)\)** conclusion for the corresponding actual open bulk resolvents. This is actual asymptotic suppression of the full coherent masked resolvent, not merely a fixed return order.

The complement of these masks contains the physical bulk, and is not controlled by this result. In particular uniform angular escape plus vanishing integral of the same-residue piece is not a trace count estimate and gives no upper bound on the unmasked microscopic square-energy tails. No repo edits.

## 5. Power-subcritical masks: all-start left-power Bessel gives an explicit log rate

For fixed \(\eta>0\), suppose each allowed column output set has at most \(s_N\le N^{1/2-\eta}\) sites. In this case the preceding anti-sparsity loss can be replaced by \(O_\eta(1/\log N)\) using actual short transition entries alone. Take \(H'=c_\eta\log N\) so \(200^{H'}\le N^{\eta/2}\). For every such set \(S\) and \(1\le h<H'\),
\[
 \|P_S W^h P_S\|
 \le s_N\big(200^h/\sqrt N+C h\tau R^2/N\big)=O_\eta(N^{-\eta/2})
\]
with fixed \(R\) on the cut, or omit the cut error for \(W=U\). Thus the synthesis of \(W^{-i}\operatorname{ran}P_S\), \(0\le i<H'\), has Gram norm \(1+o(1)\); the sum of absolute operator bounds of off-diagonal blocks on a row is \(O(H'N^{-\eta/2})\). For a unit \(\psi\in E_\theta\), \(\|W^i\psi-e^{-ii\theta}\psi\|\le i\delta_N\). Apply Bessel and average the resulting \(\|P_S\psi\|^2\le2\|P_S W^i\psi\|^2+2(H'\delta_N)^2\), to obtain \(\sup_{S,\theta}\|P_S E_\theta\|^2=O_\eta(1/\log N)\). In Sections 1–3 this gives a uniform log-sized angular relative loss and a masked square-root Schur/krylov error \(O_{a,r,\eta}((\log N)^{-1/2})\) for fixed seed rank.

For any mask \(\mathcal S\) with these output sizes which is fixed across the angle integration (no conductor assumption), its matrix-coordinate orthogonal projection \(\Pi_{\mathcal S}\) has the same short-block bound under the left-power unitary \({\cal L}_W(X)=W X\) on Hilbert--Schmidt matrices. Indeed \(\Pi_{\mathcal S}{\cal L}_W^h\Pi_{\mathcal S}\) is the direct sum over input columns \(y\) of \(P_{S_y}W^hP_{S_y}\). The translated \(H'\)-step Gram bound gives, for the fixed normalized-HS vector \(I\) and *every* consecutive clock block \(I_0\) of length \(H'\),
\[
 \sum_{m\in I_0}N^{-1}\|{\bf1}_{\mathcal S}W^m\|_{\rm HS}^2\le 1+o(1).
\]
The starting time is an exact unitary shift in the synthesis Gram. Abel summation over blocks, followed by Fourier orthogonality, yields \(\int\mathfrak b_{\mathcal S}(G)=O_{a,\eta}(1/\log N)\). By the quantitative masked comparisons the same holds for the actual exterior bulk of fixed-rank openings and of the fixed-seed-rank logarithmic Krylov opening. This is a true arbitrary-position-mask upper bound on the positive masked portion of the native microscopic density, not an upper bound on the unmasked portion or on its global square. For example it includes every conductor \(41^j\ge N^{1/2+\eta}\) with the explicit log rate, whether or not its label sets admit the special character calculation in Section 4.
