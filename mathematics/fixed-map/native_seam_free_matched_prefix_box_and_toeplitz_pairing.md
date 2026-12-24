# Exact triangular high-clock response of the matched prefix Toeplitz bulk

**Stable claim:** BGS-TRACE-1224

**Scope.** Literal native W6 primitive matched determinant representation, TRACE-1210 exact monomial response (D), and audited positive limiting matched-prefix Toeplitz construction. This is an exact evaluation of the triangularly differentiated functional on the matched Toeplitz model, not a bound on the actual rank-one prefix aggregate or a proof of total BGS. It removes the concern that an ordinary trace-norm \(O(1)\) Toeplitz boundary error might accumulate through the large seam in the particular canonical high window: the **global signed pairing** with that boundary error is \(O(1/N)\) there, by two independently evaluated expressions.

Let \(\ell_N(\theta)=L_N(1,e^{i\theta},e^{-i\theta})\) be the matched prefix symbol, with Fourier expansion \(\ell_N(\theta)=\sum_{l\in\mathbb Z} b_{l,N} e^{il\theta}\). Uniform analytic light-factor estimates imply \(\sum_l e^{c|l|}|b_{l,N}|\le C\) for fixed \(c>0\). The one-source identity of \(L_N\) gives \(\ell_N(0)=1\), hence \(\sum_l b_{l,N}=1\). Positivity or nonconstancy of the symbol is not needed in the following algebra.

## 1. Exact generating germ

For the Toeplitz matrices \(T_p(\ell_N)\) on indices \(0,\ldots,p-1\), set
\[
 J_{\rm Toepl}(x,T,T')=\sum_{p\ge1} x^p\sum_{0\le r,s<p} b_{r-s,N} T^r T'^s .
\]
Write \(l_+=\max(l,0)\), \(l_-=\max(-l,0)\). For a fixed offset \(l\), the entries are \(r=l_++j,\ s=l_-+j,\ j\ge0\), and require \(p\ge |l|+j+1\). Summing \(p,j\) gives precisely
\[
 J_{\rm Toepl}=\frac{x}{(1-x)(1-xTT')}\ L_{\rm Toepl}(x,T,T'),
 \qquad L_{\rm Toepl}=\sum_l b_{l,N} x^{|l|} T^{l_+}T'^{l_-}.
\]
With \(R=(1-xT)(1-xT')/[(1-x)(1-xTT')]\) and \(d_s=(1-T)(1-T')\), the exact identity \(R-1=d_s x/[(1-x)(1-xTT')]\) then yields
\(d_s J_{\rm Toepl}=(R-1)L_{\rm Toepl}\).
All of these are formal nonnegative-clock series; finite coefficient extraction needs no boundary convergence.

Denote by \(K_{\rm Toepl}(m)\) the coefficient at \(x^m\) after applying the exact native triangular direct/reflected operator \(H_N\) and the mixed Euler derivative at \(T=T'=1\) to \(d_s J_{\rm Toepl}\). The Toeplitz model is not claimed to be a physical determinant ratio or a positive form factor.

## 2. Exact per-clock result including the boundary clock

Apply the audited monomial-response formula (D) of TRACE-1210 to \(x^{|l|}T^{l_+}T'^{l_-}R\), for which \(p=|l|,\ r=l_+,\ s=l_-,\ rs=0\). If \(|l|<N\), it contributes
\[
 \min\{(m-|l|)_+,N-|l|\}.
\]
If \(|l|=N\), the exceptional seam of (D) is multiplied by \(rs=0\), so contributes zero. If \(|l|>N\), cutoff yields zero as well.

The **subtracted raw monomial** \(x^{|l|}T^{l_+}T'^{l_-}\) in \((R-1)L_{\rm Toepl}\) must also be applied through \(H_N\). Its direct derivative is always zero, since \(rs=0\). Its reflected contribution exists exactly for \(|l|<N\), with reflected exponents \(N-s,N-r\), derivative weight \((N-s)(N-r)=N(N-|l|)\), and reflected clock \(p+N-r-s=N\). Thus for **every integer \(m\ge1\)** one has
\[
 \boxed{\quad
 K_{\rm Toepl}(m)=\sum_{|l|<N} b_{l,N}
 \big[\min\{(m-|l|)_+,N-|l|\}-
 N(N-|l|)\mathbf{1}_{\{m=N\}}\big].\quad}
\]
In particular at \(m=N\) the raw reflected term creates an artificial large seam contribution, namely \((1-N)\sum_{|l|<N}(N-|l|)b_{l,N}\). The actual matched prefix boundary corrections cannot be neglected at that clock. For \(m>N\) the subtracted monomial does not contribute at all and the min is saturated, giving the *exact* constant
\[
 K_{\rm Toepl}(m)=\sum_{|l|<N}(N-|l|)b_{l,N}
 =N-\sum_{l\in\mathbb Z}|l|b_{l,N}+O(e^{-c'N})
 =N+O(1).
\]
The exponential tail and bounded first absolute moment follow from the fixed analytic radius above. For \(m<N\) the ramp is smoothed by the same offsets; the preceding exact formula retains all endpoint effects.

## 3. Actual canonical consequence, not an absolute boundary-error estimate

The specified \(w\) is supported in \([5/4,7/4]\), so only \(m>N\) enter. Hence
\[
 N^{-2}\sum_m w(m/N)K_{\rm Toepl}(m)
 =N^{-1}\sum_m w(m/N)+O(N^{-1})=8/3+O(N^{-1}).
\]
Independently TRACE-1210 proves \(K_{\rm match}(m)=N+O_B(1)\) uniformly \(N<m\le BN\) for the actual primitive matched representation. Therefore the full triangular mixed-derivative pairing of \(J_p^{\rm match}-T_p(\ell_N)\), summed with the canonical \(w\), is \(O(N^{-1})\); equivalently the clock response of that difference is \(O_B(1)\) uniformly on this high window. This conclusion uses the exact model evaluation and the actual matched evaluation, not an estimate of each individual seam coefficient or of its absolute sum. The preceding trace-norm \(O(1)\) comparison by itself would not suffice because the seam test matrix can have norm \(O(N^2)\).

Consequently the complete actual unmatched canonical invariant may replace the matched prefix Gram by its explicit Toeplitz model **inside this signed high-window functional**, at cost \(O(N^{-1})\). The remaining actual rank-one prefix aggregate \(A_p A_p^*\) must supply the Toeplitz high-window response above; no control of that quadratic pairing is established here. Neither the nonconstant native symbol nor extensive negative Gram mass implies failure of BGS. No assertion about a uniform \(O(1)\) per-clock boundary correction at \(m=N\) is made (it would be false for the Toeplitz model alone).


# Independent seam-free raw prefix-box representation

# Seam-free raw prefix-box representation and fixed classical matched correction

**Independently audited scoped theorem.** Literal native finite W6 determinant germ, exact scalar-pressure matched factorization, and prefix Gram theorems already independently audited. This is not a native BGS estimate. It replaces the large triangular seam by an exact raw box on each high clock, while independently evaluating that particular nonnegative identical-primitive matched background all the way to a fixed order-one correction.

Write \(D_U(z)=\sum_{j=0}^N c_j z^j\), \(D_U(z)^{-1}=\sum_{j\ge0}a_j z^j\), and \(F_p(T)=[z^p]D_U(zT)/D_U(z)\). For \(p\ge1\) the raw prefix polynomial \(A_p(T)=F_p(T)/(1-T)\) is exactly the sum of finite primitive-marker prefix polynomials \(A_\kappa(T)\) over positive total clock p, with \(\kappa\) labelling the whole marker vector. Let \(J_{p,h}=\sum_\kappa A_\kappa A_\kappa^*\) be their PSD matched Gram, \(M_p=A_p A_p^*-J_{p,h}\) the actual unmatched Gram, on indices \(0,\ldots,p-1\). A polynomial is identified with its coefficient vector. Below \(p=m\) is always separated above N, for example \(5N/4\le m\le7N/4\).

## 1. Exact raw box gives the physical trace without triangular seams

At positive clock p, \(F_p(1)=0\) since the ratio at \(T=1\) is identically 1. Consequently the prefix polynomial has degree at most \(N-1\) for \(p\ge N\): the numerator has degree at most N and vanishes at 1. Differentiate the exact ratio with respect to T at 1:
\[
 \partial_T D_U(zT)/D_U(z)|_{T=1}
 =zD_U'(z)/D_U(z)=-\sum_{m\ge1}z^m p_m,\qquad p_m=\operatorname{Tr}U^m.
\]
Since \(F_m'(1)=-A_m(1)\), it follows exactly for every \(m\ge N\) that
\[
 p_m=\sum_{r=0}^{N-1}A_{m,r},\qquad
 |p_m|^2=e_N^*(A_mA_m^*)e_N,
 \quad (e_N)_r=1_{\{0\le r<N\}}
\]
with \(e_N\) embedded in dimension m. Define
\[
 K_{\rm box,match}(m)=e_N^*J_{m,h}e_N
  =\sum_{\kappa:\,\mathrm{clock}\ m}\left|\sum_{r<N}A_{\kappa,r}\right|^2
  \quad\text{and}\quad K_{\rm box,un}(m)=e_N^*M_m e_N .
\]
Every term in the matched sum is an actual primitive marker weight and is nonnegative. Unlike the physical \(A_m\), individual \(A_\kappa\) need not vanish beyond \(N-1\), so it is essential to truncate each primitive prefix before its sum. This is an alternate projection of the exact same raw ratio, not the assertion that the original triangular selected matched coefficient equals this box term at finite N. The actual trace identity is exact, whereas matched equivalence below is asymptotic.

## 2. Pressure-normalized all-high-clock box evaluation

Use the audited phase-free exact scalar-pressure factorization
\[
 Z_{\rm match}=R(a_hx,T,T')\widetilde L_h(x,T,T'),\quad
 a_h=e^{P_h},\quad h=(2\pi N)^{-1},\quad |P_h|\le C/N^2.
\]
On fixed tridisk radius \(>1\), \(\widetilde L_h\) is uniformly analytic, converges analytically to classical \(\widetilde L_0\) at rate \(O(N^{-\delta})\), and its one-source margins are 1. Write \(l_{a,u,v}^{(h)}=[x^aT^uT'^v]\widetilde L_h\), with fixed exponential absolute coefficient sum. For \(d_s=(1-T)(1-T')\) the exact generating identity is
\[
 J_h=(Z_{\rm match}-1)/d_s
 =J_{R,a_h}\widetilde L_h+(\widetilde L_h-1)/d_s,\qquad
 J_{R,a}=\frac{a x}{(1-a x)(1-a x TT')}.
\]
At degree k≥1 the matrix coefficient of \(J_{R,a}\) is \(a^k I_k\). The last divided light factor remains uniformly analytic on a slightly smaller fixed tridisk, because it has both one-source margins zero (integrated mixed derivative/Cauchy). Its degree-m coefficient sum, even after the box pairing, is exponentially small uniformly \(m\asymp N\).

For one monomial \(l_{a,u,v} x^a T^uT'^v\) multiplying \(J_{R,a_h}\), the degree m contribution inside the box is the coefficient weight \(a_h^{m-a}l_{a,u,v}\) times the number of indices
\[
 0\le j<m-a,\quad u+j<N,\quad v+j<N.
\]
The number is \(\min((m-a)_+,(N-\max(u,v))_+)\), with zero if \(m-a\le0\). If \(m-N\ge\epsilon N\), all \(a\le\epsilon N\) have \(m-a\ge N\) and hence the count is \((N-\max(u,v))_+\). The coefficients with \(a>\epsilon N\) have exponentially small total absolute sum even after multiplication by O(N), uniformly for all \((1+\epsilon)N\le m\le BN\). Also \(\max(u,v)\ge N\) is an exponentially small tail. Almost identical estimates justify extending the absolutely convergent sum to all a,u,v, even if the formal zero terms with a>m are replaced by \(a_h^{m-a}\), because \(|P_h|=O(N^{-2})\) and the fixed exponential coefficient radius dominates \(a_h^{-a}\).

Thus, uniformly over this whole high band,
\[
 K_{\rm box,match}(m)
 =a_h^m\left[N\sum_{a,u,v}a_h^{-a}l_{a,u,v}^{(h)}
 -\sum_{a,u,v}a_h^{-a}\max(u,v)l_{a,u,v}^{(h)}\right]+O_{\epsilon,B}(e^{-cN}).
\]
The first sum is \(\widetilde L_h(a_h^{-1},1,1)=1\), exactly. Each weighted first source moment is zero by its respective one-source margin, i.e. \(\sum a_h^{-a}u l=\sum a_h^{-a}v l=0\). Hence if
\[
 \widetilde b_{k,h}=\sum_{a,u-v=k}a_h^{-a}l_{a,u,v}^{(h)},\qquad
 C_h=\frac12\sum_{k\in\mathbb Z}|k|\widetilde b_{k,h},
\]
the identity \(\max(u,v)=(u+v+|u-v|)/2\) gives exactly the second sum \(C_h\). All sums converge absolutely with uniform exponential moments. Analytic convergence and the pressure bound imply \(C_h=C_0+O(N^{-\delta'})\), \(\delta'=\min(\delta,1)>0\), by a fixed smaller coefficient radius and \(|a_h^{-a}-1|\le (Ca/N^2)e^{Ca/N^2}\). The fixed classical \(C_0\) is half the first absolute-offset moment of the limiting light symbol \(\ell_0(\theta)=\widetilde L_0(1,e^{i\theta},e^{-i\theta})\); this is a signed sum of coefficients, not a nonnegative absolute sum. It is real because the Gram is Hermitian (or coefficient conjugation symmetry). No sign of \(C_0\) inferred.

We have proved the sharper native matched-box asymptotic
\[
 \boxed{K_{\rm box,match}(m)=N e^{mP_h}-C_0+
                O_{\epsilon,B}(N^{-\delta'})},
 \qquad (1+\epsilon)N\le m\le B N .
\]
The pressure term at these clocks is \(N+O_B(1)\), but its order-one correction is retained exactly. The fixed boundary coefficient differs from the two-sided Toeplitz principal-box coefficient \(\sum |k|b_{k,0}\) by the factor 1/2 because only the lower-index boundary of the shifted identities enters these raw boxes; no upper completion boundary is nearby.

## 3. Full high-window consequence: alternate actual unmatched test, no large seam

Let w be the actual canonical weight supported in \([5/4,7/4]\). From §1 the physical canonical statistic is EXACTLY
\[
 V_N=N^{-2}\sum_m w(m/N)
       [K_{\rm box,match}(m)+K_{\rm box,un}(m)].
\]
By §2 and the canonical Riemann sum, the matched box contribution equals \(8/3+O(1/N)\). Independently the previous triangular matched calculation gave \(K_{\rm triangular,match}(m)=N+O_B(1)\) uniformly high m, so their difference contributes \(O(1/N)\) to the same high-window sum. Thus the old canonical unmatched triangular test and this raw-box unmatched test agree up to \(O(1/N)\), although their individual marked sectors and individual seam entries need not agree. This equivalence is independently established by evaluating both matched backgrounds, not by discarding the large triangular seam with an invalid trace-norm argument. In the box, the test is simply the rank-one positive \(e_N e_N^*\), of norm N, and involves just M_m at the same clock, rather than three reflected completion slices with O(N²) seams.

Consequently the actual missing physical estimate can be written without any triangular completion excess or high seam:
\[
 N^{-2}\sum_m w(m/N)\,e_N^*M_m e_N\to0
 \quad\Longleftrightarrow\quad V_N\to8/3 .
\]
This is an exact alternative primitive interference observable with a strictly positive matched background evaluated independently down to an order-one term. The raw box pairing still retains ALL distinct primitive phase interference within the selected prefix cutoff. Neither its sign nor the norm of the physical rank-one direction is controlled here; it is not BGS. The extensive negative bulk in M_p remains compatible with a small pairing along \(e_N\). Only the high-window removes artificial triangular seam bookkeeping, not the physical long-clock information deficit.
