# Late-clock covariance and the exact pinned canonical energy

Registered scope: **BGS-TRACE-975**.

This note concerns the original zero-character fixed-strength Floquet matrix \(U_N=e^{iN\tau A_N}M_N\), \(\tau=10^{-80}\), on \(N=41^n\). It relates the pinned canonical observable to a covariance in an auxiliary late-clock average of **the same matrix**. It does not evaluate that covariance at the required scale, give a finite averaging window, or replace the pinned observable by its translated mean.

Let \(p_m=\operatorname{Tr}U_N^m\), \(z_m=p_m/N\), and set
\[
 w(u)=16(1-4|u-\tfrac32|)_+^2,\qquad
 w_m=w(m/N),\qquad W_N=\sum_m w_m,\qquad
 V_N=\sum_m w_m |z_m|^2 .
\]
All clocks in these sums are integers. Write \(\mathbb E_N\) for the limit of the Cesàro average in \(M\ge0\), at each fixed \(N\). All signals below are finite trigonometric polynomials in \(M\), so their means and covariances exist. Set \(Y(M)=N|z_M|^2\) and \(F(M)=\sum_m w_m|z_{M+m}|^2\). Covariances are between real-valued signals.

We use two arithmetic inputs. The eigenvalues \(\lambda_a=e^{i\theta_a}\) are simple by [BGS-FM-008](frozen_algebraic_spectral_simplicity.md). Theorem 1 of [BGS-TRACE-826](physical_native_41_late_clock_gaussian_plateau.md) gives, for each fixed support bound \(k\) and all sufficiently large \(n\), a **single** set \(E_{k,N}\) of cardinality at most \(C_k\), uniform in \(N\). Every integer vector \(u\) with at most \(k\) nonzero entries and \(\prod_a\lambda_a^{u_a}\in\overline{\mathbb Q}^{\,\times}\) is supported on that set. Here only the case \(\prod_a\lambda_a^{u_a}=1\) is used. Neither the threshold in \(n\) nor the constants are taken uniformly in \(k\).

## 1. The covariance of the ordinary intensity

Uniformly over integer lags \(m\),
\[
 \operatorname{Cov}_{\mathbb E_N}[Y(M),Y(M+m)]
 =|z_m|^2-\frac1N+O(C_4^4/N^2).
 \tag{1}
\]
Indeed simplicity gives \(\mathbb E_N Y=1\), and
\[
 Y(M)-1=N^{-1}\sum_{a\ne b}(\lambda_a/\lambda_b)^M.
\]
A term in the product of two centered signals survives averaging precisely when \(\lambda_a\lambda_c=\lambda_b\lambda_d\). If its formal exponent vector is zero, \(a=d\) and \(b=c\), giving \((|p_m|^2-N)/N^2\) after summation. Otherwise there cannot be a cancellation of one positive and one negative occurrence: the remaining nontrivial relation would then identify two distinct eigenvalues. All its labels therefore lie in \(E_{4,N}\), giving at most \(O(C_4^4)\) exceptional terms. The unit factors at lag \(m\) do not affect this count.

Since \(F(M)=N^{-1}\sum_m w_mY(M+m)\) and \(W_N=O(N)\), (1) gives
\[
 \boxed{
 N\operatorname{Cov}_{\mathbb E_N}[Y,F]
 =V_N-\frac{W_N}{N}+O(C_4^4/N).
 }
 \tag{2}
\]
The mean \(\mathbb E_NF=W_N/N\) is exact and tends to \(8/3\). Consequently \(V_N\to8/3\) **if and only if** \(\operatorname{Cov}_{\mathbb E_N}[Y,F]=o(N^{-1})\) on this tower. A nonzero limiting defect would instead appear in the rescaled covariance in (2). The late-start variance bound of BGS-TRACE-826 alone does not give the needed precision. For a moving lag \(m_N\), (1) identifies any persistent normalized scalar peak \(|z_{m_N}|\) with a corresponding positive late intensity covariance. It does not prove that such a peak occurs, or that it persists at any particular finite start.

## 2. Disjoint phase signals and higher Fourier energies

For fixed \(r\ge1\), define the real signal
\[
 Z_r(M)=N^{-r}
 \sum_{a_1,\ldots,a_r,b_1,\ldots,b_r\ {\rm all\ distinct}}
 \left(\prod_{\ell=1}^r\lambda_{a_\ell}/\lambda_{b_\ell}\right)^M ,
 \tag{3}
\]
where the two lists are ordered. Reversing the lists conjugates each term, and \(Z_1=Y-1\). In particular there is an ordinary-trace formula
\[
 Z_2(M)=
 N^{-2}\big[|p_M^2-p_{2M}|^2-4(N-2)(|p_M|^2-N)-2N(N-1)\big].
 \tag{4}
\]
Here \(p_M^2-p_{2M}\) is the sum over ordered distinct positive labels. In its squared modulus, an overlap of exactly one label has four choices of the two coincident positions and \(N-2\) choices for the common label after specifying the two different remaining labels. Two overlaps contribute \(2N(N-1)\).

For fixed \(r,s\), the common exceptional sets give, uniformly in \(m\),
\[
 \operatorname{Cov}_{\mathbb E_N}[Z_r(M),Z_s(M+m)]
 =\mathbf 1_{\{r=s\}}\,(r!)^2\, B_r(m)+O_{r,s}(N^{-2}),
 \tag{5}
\]
where
\[
 B_r(m)=N^{-2r}
 \sum_{a_1,\ldots,a_r,b_1,\ldots,b_r\ {\rm all\ distinct}}
 e^{im\sum_{\ell=1}^r(\theta_{a_\ell}-\theta_{b_\ell})}.
\]
In the balanced part of the product the two formal exponent vectors are negatives of each other. This forces \(r=s\), with \((r!)^2\) orderings of the second tuple. The first opposite-sign tuple gives the same real sum \(B_r(m)\).

For the exceptional part, cancel equal labels of opposite signs across the two input tuples before invoking TRACE-826. All **uncancelled** labels are in \(E_{2(r+s),N}\). A nontrivial surviving relation has at least two positive and two negative uncancelled occurrences, counted with multiplicity: one of either sign would leave a one-against-one equality of distinct eigenvalues. Thus there are at most \(r+s-2\) cancelled pairs with unrestricted labels. Enumerating possible pairings of the fixed number of index slots, then their labels and those of the uncancelled slots, gives
\[
 O_{r,s}\bigl(C_{2(r+s)}^{2(r+s)}N^{r+s-2}\bigr)
\]
exceptional assignments. Dividing by \(N^{r+s}\) proves the stated error. Labels in a cancelled pair need not lie in the exceptional set. Finally \(\mathbb E_N Z_r=O_r(N^{-r})\), since a single tuple has no internal cancellations; the product of the two means costs \(O_{r,s}(N^{-2})\).

For every fixed \(r\ge2\) and every \(m\),
\[
 B_r(m)=|z_m|^{2r}
   +O_r\left(\frac{|z_m|^{2r-2}}{N}+\frac1{N^2}\right).
 \tag{6}
\]
To see this, expand the all-distinct indicator by inclusion–exclusion over equality of the \(2r\) index slots and group terms by the induced partition of the slots. The no-identification term is \(|z_m|^{2r}\). A partition imposing exactly one independent equality has \(2r-2\) singleton slots, each contributing \(p_m\) or \(\overline{p_m}\). The identified pair contributes \(N\) when the signs oppose and \(p_{\pm 2m}\) when they agree; both have modulus at most \(N\). A partition imposing at least two independent equalities has at most \(2r-2\) free labels and costs \(O_r(N^{-2})\) after normalization. The number of partitions and their coefficients depend only on \(r\).

[BGS-TRACE-632](physical_native_raw_clock_pressure_prefix.md) gives \(V_N=O(N/\log N)\) on the literal band. Summing (5)–(6) against \(w_m\) and using \(|z_m|\le1\) therefore gives
\[
 \boxed{
 \frac{1}{(r!)^2}\sum_mw_m
 \operatorname{Cov}_{\mathbb E_N}[Z_r(M),Z_r(M+m)]
 =\sum_mw_m|z_m|^{2r}
  +O_r\left(\frac{V_N}{N}+\frac1N\right)
 =\sum_mw_m|z_m|^{2r}+o(1),\quad r\ge2 .
 }
 \tag{7}
\]
The mixed-grade bound also gives \(N\operatorname{Cov}_{\mathbb E_N}[Z_r,F]=O_r(N^{-1})\) for \(r\ge2\). These higher-grade covariances therefore do not replace the first-grade one in (2).

## 3. Interpretation and finite check

A persistent positive normalized trace peak in a compact interior subband forces positive quartic energy. Conversely, **if** \(V_N\) is bounded and the quartic energy has positive limsup, a peak exists along a subsequence in the positive-weight band, by \(\sum_mw_m|z_m|^4\le V_N\max_{w_m>0}|z_m|^2\); the bound alone does not locate it uniformly away from the endpoints. Under the same boundedness hypothesis, the fixed higher grades in (7) read all polynomial moments of the finite peak measure \(\sum_mw_m|z_m|^4\delta_{|z_m|^2}\). They do not determine the diffuse part of \(V_N\).

As a separate finite illustration, the [instrumented dense replay](../../evidence/research/native_wide_packet_bridge/native_quartic_41.json) of the original \(N=41\) matrix at \(\tau=10^{-80}\) gives \(V_{41}\approx21.2586980993792\) and quartic energy about \(21.2064558437550\). The four bare-resonant clocks \(55,60,65,70\) contribute about \(21.2064247471743\) of the latter. These are numerical finite totals, not a verification of the large-\(n\) exceptional-set hypothesis at \(41\), nor evidence that the peaks persist in \(n\). Equations (1)–(7) are asymptotic statements with the exact Cesàro limit taken first. An effective estimate for finite start windows would require control of approximate spectral relations, which the exact exclusions used here do not supply.
