# Full Abel and Schur-partition transfer under original corrected smooth run deletion

Keep the original literal physical unitary \(U_N\), \(\tau=10^{-80}\), zero characteristic, \(N=41^n\), and its actual trace \(p_m=\operatorname{Tr}U_N^m\). Let \(a\in I=[a_0,a_1]\subset(0,\infty)\), \(x=e^{-a/N}\). For any complex sequence \(u=(u_m)_{m\ge1}\) define
\[
 \|u\|_a^2=\sum_{m\ge1}\frac{x^m|u_m|^2}{m},\qquad
 \mu_a(u)=N^{-2}\sum_{m\ge1}x^m|u_m|^2 .
\]
The following theorem transfers the **entire** physical Schur Cauchy partition law, and the original full positive Abel statistic, to the explicit smooth run-free corrected representation. This is stronger than transfer of the canonical compact-clock band. It does not evaluate the radial or canonical target after deletion.

Use the unchanged original TRACE-765 corrected nuclear lift \(E_N\), with outer spectral band uniformly similar to \(S_N=U_N+\Delta_N\), \(\|\Delta_N\|\le C/N^2\), and inner band \(E_{\rm in}\) on its complementary invariant subspace. The latter obeys \(\|E_N^{m-1}(I-\Pi_N)\|\le C2^{-(m-1)}\), \(\|E_N\|_1\le CN\), where \(\Pi_N\) is the original spectral band projection.

The companion *Global smooth-run automaton: exact Fredholm factorization and Planck-disk deletion* (native_global_smooth_run_automaton_fredholm_deletion.md, Sections 2–3) supplies, for finitely many fixed disjoint local Gevrey apertures \(\chi_i\), a nuclear run-safe transfer \(A_{\rm safe}\) and the original base-marked lifts \(T_i=M_{\chi_{i,N}}E_N\) with intermediate trigonometric truncations \(\chi_{i,N}\). We take a common run length \(r_N=\lceil C_B\log N\rceil\) sufficiently long for any prescribed fixed \(B\). We use the automaton theorem's exact cyclic trace interpretation and its analytic Planck-disk conclusion
\[
 \sup_{|z|\le e^{-b/N}}\left|
 \log\frac{
 \det(I-zA_{\rm safe})\prod_i\det(I-zT_i)}
 {\det(I-zE_N)}
 \right|\le C_{b,B} N^{-B},\qquad b>0,
 \tag{1}
\]
with logarithm the germ equal to zero at zero. This statement follows there from the full Fredholm automaton identity and the superpolynomial nuclear run suppressions; its proof is not repeated here. All apertures, their \(N^2\) Fourier truncations, and the original periodic feedback are those of that theorem, not additional modified dynamics.

Fix any \(0<\epsilon<4/5\) and \(M_N=\lceil N^{1+\epsilon}\rceil\). For \(r_N\le m\le M_N\) let \(P_N^{\rm safe}(m)\) be the actual corrected rooted periodic sum with the **true smooth** run-exclusion selector,
\[
 P_N^{\rm safe}(m)=
  \sum_{F^m y=y}\beta_{m,y}(N) S_{m,r_N}(y).
 \tag{2}
\]
Here \(\beta_{m,y}\) is the original TRACE-765 corrected scalar; \(S_{m,r_N}(y)\) is the probability that a finite independent cyclic label word with color probabilities \(\chi_i(F^j y)\) and failure probability \(1-\sum_i\chi_i(F^j y)\) has no monochromatic nonfailure run of length \(r_N\). This is only a polynomial smoothing at each fixed orbit. In particular it completely excludes any long run inside an inner plateau of one of these apertures and leaves all orbits with no such supported run unchanged. There is no physical random-map or spectral averaging.

Define a finite, patched sequence
\[
 \widehat p_m=
 \begin{cases}
 p_m,&1\le m<r_N,\\
 P_N^{\rm safe}(m),&r_N\le m\le M_N,\\
 0,&m>M_N .
 \end{cases}
 \tag{3}
\]
Then uniformly for \(a\in I\),
\[
 \|\widehat p-p\|_a=O_I((\log N)^{-1/2}),\quad
 |\mu_a(\widehat p)-\mu_a(p)|=O_I((\log N)^{-1}),\quad
 \frac1N\left|\|\widehat p\|_a^2-\|p\|_a^2\right|
       =O_I((\log N)^{-1/2}).
 \tag{4}
\]
Moreover the complete normalized positive Schur Cauchy partition measures formed from the physical \(p\) and from the specialization \(\widehat p\) have total-variation distance \(O_I((\log N)^{-1/2})\). The latter specialization need not come from a finite unitary spectrum and is not asserted to be a rank-\(N\) DPP. Its total mass on shapes of length greater than \(N\) is nevertheless \(O_I((\log N)^{-1/2})\), since the true measure has no such mass.

The key new estimate is a logarithmic trace-Hilbert stability theorem for the actual outer-band approximation. The naive trace bound at operator distance \(O(N^{-2})\) gives only \(O(1)\) in this norm; the native positive raw trace cap, used in its precise Poisson form, makes the norm difference tend to zero.

## 1. Actual outer-band logarithmic trace stability

For the outer band put \(s_m=\operatorname{Tr}S_N^m\), \(\eta=\|\Delta_N\|\le C N^{-2}\). Expand ordered products in \(S_N^m=(U_N+\Delta_N)^m\). The sum of one-insertion traces is \(m\operatorname{Tr}(\Delta_N U_N^{m-1})\) exactly by cyclicity. All words with at least two insertions give a remainder of modulus at most
\[
 |R_m|\le N\sum_{k\ge2}\binom mk\eta^k
             \le C N m^2\eta^2e^{m\eta}.
 \tag{5}
\]
This holds for all integer \(m\ge1\) including \(m=1\) with zero remainder. The latter bound follows from the exponential series for \(\binom mk\le m^k/k!\). Hence
\[
 \sum_m \frac{x^m|R_m|^2}{m}
 \le C N^2\eta^4\sum_{m\ge1}m^3 e^{-(a/N-2\eta)m}
 =O_I(N^{-2}).
 \tag{6}
\]
Here \(a/N-2\eta\ge a_0/(2N)\) eventually and the geometric power sum is \(O_I(N^4)\).

In the actual orthonormal Floquet eigenbasis, with \(u_j=e^{i\theta_j}\), put \(d_j=\langle\varphi_j,\Delta_N\varphi_j\rangle/u_j\); then \(|d_j|\le\eta\). The leading trace term is \(m\sum_j d_j e^{im\theta_j}\). Its exact positive radial square satisfies
\[
\begin{split}
 \sum_{m\ge1}m x^m\left|\sum_jd_j e^{im\theta_j}\right|^2
 &\le \eta^2\sum_{j,k}
       \left|\frac{x e^{i(\theta_j-\theta_k)}}{
                     (1-xe^{i(\theta_j-\theta_k)})^2}\right|\\
 &=\eta^2\frac{x}{1-x^2}\sum_{j,k}P_x(\theta_j-\theta_k)
 =\eta^2\frac{x}{1-x^2}N^2(1+2\mu_a(p)).
 \tag{7}
\end{split}
\]
The first series is expanded before taking absolute values, by absolute convergence at \(x<1\). Here \(P_x(t)=(1-x^2)/|1-xe^{it}|^2\) is the positive Poisson kernel. The last equality is the exact Fourier expansion of the full physical adjoint Poisson trace, including its diagonal stationary directions. The original C1 all-start trace cap TRACE-632, summed in length-\(N\) blocks with the Abel weight, gives \(\mu_a(p)\le C_I N/\log N\). Also \(x/(1-x^2)\le C_I N\). Thus (7) is \(O_I(1/\log N)\). By (5)--(7) the claimed independent new estimate is
\[
                        \boxed{\ \|s-p\|_a^2\le C_I/\log N.\ }    \tag{8}
\]
No normality of \(S_N\), eigenvalue matching of this auxiliary band, or absolute orbit sum is used. More generally the same proof at actual norm perturbation \(\eta=o(N^{-1})\) gives \(O_I(\eta^2N^4/\log N+\eta^4N^6)\) as the upper bound on this squared Hilbert distance, with the smaller term \(\eta^2N^3\) absorbed by the first for large \(N\). In particular \(o(\sqrt{\log N}/N^2)\) actual norm perturbations are sufficient for vanishing Schur distance by this estimate.

## 2. Analytic automaton transfer, exact inner-band removal and all-clock tails

Define the auxiliary cutoff-specialization traces at *every* clock
\[
 \widetilde p_m=\operatorname{Tr}A_{\rm safe}^m
             +\sum_i\operatorname{Tr}T_i^m
             -\operatorname{Tr}E_{\rm in}^m .
 \tag{9}
\]
The subtraction is essential: the original corrected lift is not just the physical band, and the inner trace may be of order \(N\) at fixed short clocks. Since \(E_N\) has these invariant bands, its trace is \(s_m+\operatorname{Tr}E_{\rm in}^m\). Expanding the Fredholm logarithms in (1) at zero, its \(z^m\)-coefficient is \(-(\widetilde p_m-s_m)/m\). On the Planck disk in (1), Cauchy's estimate gives
\[
                 |\widetilde p_m-s_m|
                   \le C_{b,B}\,m N^{-B}e^{bm/N}.
\]
Choose \(0<b<a_0/4\). Then for all \(a\in I\) and with no cutoff on \(m\),
\[
 \|\widetilde p-s\|_a^2
       \le C_{I,B}N^{-2B}\sum_{m\ge1}m e^{-(a-2b)m/N}
       =O_{I,B}(N^{2-2B}).
 \tag{10}
\]
Thus the full automaton correction, rather than only the original bounded-clock interval, is negligible in the same Hilbert distance.

We now justify the finite-horizon, true smooth graph replacement (3). For \(r_N\le m\le M_N\), the exact trace interpretation of \(A_{\rm safe}^m\) is the graph with smooth selector \(S_{m,r_N}\) evaluated using the truncated \(\chi_{i,N}\) and the common unsimplified TRACE-765 vertical trace factor. The cyclic state count is unambiguous in this range: every safe word has a unique allowed state realization, while monochromatic nonfailure words are excluded. The all-color terms added in (9) have trace \(O(N^{-B'})\) uniformly at \(m\ge r_N\), for arbitrarily large fixed \(B'\) by increasing the fixed multiple \(C_B\), using one nuclear \(T_i\) and the all-long-time \(T_i\) power suppression. The inner-band trace subtracted in (9) is bounded by \(CN2^{-m}\) with changed fixed constant; it too is arbitrarily inverse-power at \(m\ge r_N\).

At each date the finite color probability vector with truncated apertures differs in \(\ell^1\) norm from the true probability vector by \(O(e^{-cN^{9/5}})\), and its \(\ell^1\) norm is at most \(1+O(e^{-cN^{9/5}})\). Telescoping the product vector over \(m\) dates, then taking the event of no forbidden run, bounds the truncated selector's norm by \((1+C e^{-cN^{9/5}})^m\le2\) and its difference from the true selector by \(C m e^{-cN^{9/5}}\) over this horizon. This remains valid even when cutoff Fourier values lose positivity. The unsimplified graph-weight reduction costs \(O(.54^m)\) in absolute orbit sum by the original TRACE-765 vertical determinant bound, times at most 2. The absolute corrected orbit-weight sum grows at most \(C_1^m\), since the true periodic feedback has modulus one. Therefore the cutoff removal error is at most \(C m C_1^m e^{-cN^{9/5}}\), superpolynomial uniformly at \(m\le M_N=N^{1+\epsilon}+O(1)\), since \(1+\epsilon<9/5\). The graph identity uses only the fixed-\(N,m\) horizontal heat trace, so it remains exact throughout this finite horizon. In particular
\[
            \sup_{r_N\le m\le M_N}
             |P_N^{\rm safe}(m)-\widetilde p_m|
                    =O(N^{-B'})
 \tag{11}
\]
after increasing the duration constant. No untruncated Fourier tail is asserted at arbitrarily large \(m\).

For \(m<r_N=O(\log N)\), the patched sequence equals the original trace. The elementary power telescope \(|s_m-p_m|\le Nm\eta e^{m\eta}\) gives \(\sum_{m<r_N}x^m|s_m-p_m|^2/m=O((\log N)^2/N^2)\). Combine this with (10). For \(m>M_N\), since \(|s_m|\le N(1+C/N^2)^m\), its squared Hilbert tail is superpolynomial:
\[
 \sum_{m>M_N}x^m|s_m|^2/m
    \le N^2\sum_{m>M_N}\frac{e^{-a_0m/(2N)}}m
    \le C_I N^2\frac{N}{M_N}e^{-a_0M_N/(2N)}.
\]
Use (10) again for the tail difference of \(\widetilde p\). Together with (11), whose squared Hilbert contribution costs at most \(C N^{-2B'}\log M_N\), this proves
\[
    \|\widehat p-\widetilde p\|_a
          \le C_I(\log N)/N+O_{I,B,B'}(N^{1-B}+N^{-B'}\sqrt{\log N}).
 \tag{12}
\]
Thus (8),(10),(12) establish the first assertion of (4), uniformly on any compact positive radial interval. The exact low-clock patch is explicit, rather than silently dropping the inner band or claiming a finite modified characteristic polynomial for the full true smooth sequence.

## 3. Full Abel and normalized radial logarithmic energy consequences

Apply the established first bound in (4) also at \(a/2\), by allowing the compact interval \([a_0/2,a_1]\) from the start. Since \(\sup_{t\ge0} t e^{-at/(2N)}\le C_I N\),
\[
 N^{-2}\sum_{m\ge1}x^m|\widehat p_m-p_m|^2
     \le C_I N^{-1}\|\widehat p-p\|_{a/2}^2
     =O_I((N\log N)^{-1}).
\]
Cauchy--Schwarz and the genuine \(\mu_a(p)=O_I(N/\log N)\) give the second assertion of (4).

For the logarithmic energy use the actual \(\|p\|_a^2=O_I(N^2)\), as follows directly from TRACE-632. Put \(q=\lfloor\log N/P\rfloor\). For \(1\le m<q\), the actual C4 pressure estimate gives \(\sum_{m<q}|p_m|^2/m=O(N^2/q)\), by splitting at \(q/2\) and summing the exponential. On the dyadic block \(H=2^kq\le m<2H\), C1 bounds the unweighted sum by \(C(HN^2/q+N^2q)\). Its logarithmic radial contribution is at most \(Ce^{-aH/N}(N^2/q+N^2q/H)\). Sum over \(k\ge0\): the first term has \(O(\log N)\) effective dyadic blocks and an exponentially summable remaining tail, the second is summable geometrically. Hence the stated \(O_I(N^2)\) bound. Another Cauchy--Schwarz inequality yields
\[
 N^{-1}\big|\|\widehat p\|_a^2-\|p\|_a^2\big|
 \le N^{-1}\|\widehat p-p\|_a(2\|p\|_a+\|\widehat p-p\|_a)
 =O_I((\log N)^{-1/2}),
\]
completing (4).

## 4. Strong total-variation transfer of all normalized Schur partition weights

For any complex formal power-sum specialization \(u=(u_m)\) with finite \(\|u\|_a\), set \(s_\lambda(u)\) to the usual homogeneous Schur polynomial in the power sums (a finite polynomial for each partition). On all finite integer partitions define
\[
 \mathbb P_u(\lambda)=e^{-\|u\|_a^2}\,x^{|\lambda|}|s_\lambda(u)|^2 .
\]
These are nonnegative probabilities even if the sequence does not come from eigenvalues. The Schur Cauchy identity as a formal homogeneous identity, followed by summation at the fixed fugacity, gives
\[
 \sum_\lambda x^{|\lambda|}s_\lambda(u)\overline{s_\lambda(v)}
   =\exp\left(\sum_{m\ge1}x^m u_m\bar v_m/m\right).
 \tag{13}
\]
To justify convergence without a finite-variable assumption, use the Frobenius character formula separately in each homogeneous degree: orthogonality of symmetric-group character tables gives the coefficient identity with products \(\prod_m(u_m\bar v_m)^{k_m}/(m^{k_m}k_m!)\). Absolute convergence of their summed majorant follows because \(\sum_m x^m|u_m v_m|/m\le\|u\|_a\|v\|_a<\infty\); the Schur-side absolute convergence also follows from the positive identity for each norm and Cauchy--Schwarz. This proves normalization and (13).

The normalized complex amplitude vector \(f_u(\lambda)=e^{-\|u\|_a^2/2}x^{|\lambda|/2}s_\lambda(u)\) has unit \(\ell^2\) norm. Its overlap with \(f_v\) has exact modulus \(\exp(-\|u-v\|_a^2/2)\) by (13). Choose a common scalar phase of one vector to make the overlap nonnegative real. Then the elementary inequality
\[
 \frac12\sum_\lambda\big||f_u(\lambda)|^2-|f_v(\lambda)|^2\big|
 \le\frac12\|f_u-f_v\|_2\|f_u+f_v\|_2
 =\sqrt{1-|\langle f_u,f_v\rangle|^2}
 \le\|u-v\|_a
 \tag{14}
\]
gives the claimed total-variation transfer from (4). The pointwise factor bound follows from \(|\,|f|^2-|g|^2|\le|f-g||f+g|\) for complex numbers with the chosen global phase.

This means that **all bounded observables of the complete physical Young partition**, including the exact rank-\(N\) determinantal occupation observations, can be computed instead with the run-free explicit corrected specialization to \(o(1)\) absolute error. It establishes a global positive partition-level version of signed chronological deletion, without claiming the modified specialization itself remains a unitary spectrum. The unbounded box-count mean and logarithmic energy are covered separately by (4), not by an unjustified application of total variation to them. To turn the new representation into a positive radial tightness theorem one still needs a bound on the remaining run-safe signed traces, e.g.
\[
 \sum_{1\le m<r_N}e^{-am/N}|p_m|^2+\sum_{r_N\le m\le M_N}e^{-am/N}|P_N^{\rm safe}(m)|^2=O_I(N^2).
\]
The long logarithmic duration constant may exceed the half-pressure prefix, so the first patched term is retained explicitly; it is not declared bounded by the short-prefix estimate alone. Neither the automaton factorization nor the local open-run norm bound supplies this unrestricted cancellation: the safe transfer still carries the original exterior spectral band up to a small determinant error. Thus no BGS mean or universal microscopic law is asserted.
