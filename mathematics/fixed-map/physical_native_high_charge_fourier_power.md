# The native form-factor Fourier power is at zero or maximal occupation discrepancy

**BGS-TRACE-454 (scoped).**

Fix the literal odd-dimensional \(U_N\) at unchanged \(\tau=10^{-80}\), and write
\[
 A_m(\xi)=\operatorname{Tr}((D_\xi U_N)^m),\qquad
 |A_m(\xi)|^2=\sum_e F_m(e)\xi^e,\qquad
 F_m(e)=\sum_{n-n'=e}T_n\overline{T_{n'}}.
\]
Here \(T_n\) is the true sum of rooted native closed-path amplitudes of occupation \(n\), \(\xi_z\) are auxiliary site phases, and the \(\ell^2\) power of the coefficients is unnormalized. As \(m\to\infty\) with \(m=o(N^{1/14})\),
\[
 \begin{split}
       |F_m(0)|^2 &= m^2+o(1),\\
       \sum_{|\operatorname{supp}e|=2m}|F_m(e)|^2 &= m^2+o(1),\\
       \sum_{0<|\operatorname{supp}e|<2m}|F_m(e)|^2 &= o(1).
 \end{split}
\]
More quantitatively, put \(s_m=\operatorname{Tr}P^m+\operatorname{Tr}B^m\). For \((Cm)^{12}/N\le1/2\) and \(m\ge14\), the first two quantities each equal \(m^2s_m^2+O((Cm)^{14}/N)\), while the last is nonnegative and at most \(C(Cm)^{14}/N\), with no residual mixing term. In particular concentration relative to \(m^2\) holds in the larger range \(m=o(N^{1/12})\), \(m\to\infty\).

The last estimate is an **absolute** power budget on every nonmaximal nonzero support: it is not merely little-o after division by \(m^2\). Maximal support consists exactly of charges supported on two disjoint simple occupations, with \(m\) entries \(+1\) and \(m\) entries \(-1\). All these are statements about the Fourier power, not estimates of the signed sum of their coefficients at the native origin \(\xi_z=1\). Even \(o(1)\) coefficient power cannot be converted to \(o(1)\) coherent sum without a count or cancellation on the remaining support.

## Quantitative budgets from the native mixed trace proof

In what follows \(\rho<1\) and \(C<\infty\) may depend on the fixed physical inputs but not on the dimension or clock. The [one-hole proof](physical_native_first_unequal_shell.md), using the twelve-color improvement, gives
\[
 L_m=\sum_n|T_n|^2=m+O(m\rho^m+(Cm)^{13}/N),
 \qquad
 R_{\mathrm{pt}}=\sum_n \Big(\prod_z n_z!\Big)
       \Big(\sum_z\binom{n_z}{2}\Big)|T_n|^2=O((Cm)^7/N).
\]
In fact its diagonal term is exactly \(m s_m\), and \(L_m=m s_m+O((Cm)^{13}/N)\) by the bounded off-diagonal and repeat estimates in that proof. The same ramp holds for \(L_{\rm simple}\) with an additional error at most \(R_{\mathrm{pt}}\). We need an absolute error in the fourth trace moment, not just convergence after dividing by \(m^2\). Apply the [joint balanced trace proof](physical_native_balanced_trace_moments.md) to positive and negative lists \((m,m)\). The \(d=0\) term is \(2m^2(\operatorname{Tr}P^m+\operatorname{Tr}B^m)^2\), where the two label assignments give exactly the factor two, and \(P\) and \(B\) are the actual intensity and reversed-coordinate contractions. Keep this term as \(2m^2s_m^2\) rather than approximating it before subtraction. For positive defect the absolute normalized sum is
\[
 C\sum_{d\ge1}(Cm)^d N^{-\lceil d/12\rceil}
       =O((Cm)^{12}/N),
\]
since groups of twelve defects give a geometric series with ratio \((Cm)^{12}/N\). Its unnormalized budget is \(O((Cm)^{14}/N)\). For the repeated-site factorial bias, the \(m^2\) cycle-start count and two retained witness slots cost \(C m^4\), while the equality bridge saves \(N^{-1}\). Grouping defects with the bound shifted by four sites gives
\[
 C m^4 N^{-1}\sum_{d\ge0}(Cm)^dN^{-\lceil(d-4)_+/12\rceil}
          =O((Cm)^8/N).
\]
This applies also to repeats across the two cycles. Thus
\[
 \mathbb E_\xi|A_m(\xi)|^4
    =2m^2s_m^2+O((Cm)^{14}/N).
\]

## Exact maximal-support contribution and subtraction

Use two *independent* formal Gaussian site colors. The positive combined-repeat sum
\[
 E_{\rm rep}=\sum_{n,n'} w(n)w(n') |T_n|^2 |T_{n'}|^2
                      \sum_z \binom{n_z+n'_z}{2},
 \qquad w(n)=\prod_z n_z!,
\]
expands as the subset of the joint marked Wick diagrams whose time-slot bijections preserve the colors. This is exact because the independent Gaussian Wick multiplicities at each site are \(n_z!\) and \(n'_z!\), and the repeat factor marks one unordered pair of equal positive time slots, possibly in different cycles. Each signed diagram obeys the same absolute estimate already used above; restricting their labelled list can only reduce that absolute bound. Hence \(E_{\rm rep}=O((Cm)^8/N)\). In particular, the positive mass \(\sum |T_n|^2|T_{n'}|^2\) of any pair with a repeat in the combined occupations is at most \(E_{\rm rep}\). This avoids any assumption of independence of orbit sites.

If \(|\operatorname{supp}e|=2m\), exactly one summand occurs in \(F_m(e)\): \(n=e_+\) and \(n'=e_-\) have disjoint support and both are simple. Conversely any disjoint simple pair of occupations gives exactly one such charge. Therefore
\[
 \sum_{|\operatorname{supp}e|=2m}|F_m(e)|^2
       = L_{\rm simple}^2 -
         \sum_{\substack{n,n'\ {\rm simple}\\
                  \operatorname{supp}n\cap\operatorname{supp}n'\ne\varnothing}}
                    |T_n|^2 |T_{n'}|^2 .
\]
The subtracted positive sum is at most \(E_{\rm rep}=O((Cm)^8/N)\). The boundedness of \(s_m\) and the condition \((Cm)^{12}/N\le1/2\) show that the maximal and zero-support terms each equal \(m^2s_m^2+O((Cm)^{14}/N)\). Parseval gives \(\sum_e|F_m(e)|^2=\mathbb E|A_m|^4\). Subtracting the two exact types of terms cancels the complete aligned contribution, leaving \(C(Cm)^{14}/N\) as a nonnegative upper bound for the intermediate power. It tends to zero in the announced polynomial range.

## Noise interpretation, not the native coherent sum

At each site take independent uniform \(\xi_z\) and set \(\eta_z=\xi_z\zeta_z\), where \(\zeta_z=1\) with probability \(p\) and otherwise is an independent uniform phase. Exactly, for \(p\in[0,1]\),
\[
 \mathbb E |A_m(\xi)|^2|A_m(\eta)|^2
      =\sum_e p^{|\operatorname{supp}e|}|F_m(e)|^2
      =m^2(1+p^{2m})+O(m^2\rho^m+(Cm)^{14}/N).
\]
The first equality is Fourier orthogonality; the second follows uniformly since every intermediate weight lies between zero and one. One can equivalently retain the leading factor \(m^2s_m^2(1+p^{2m})\) with error \(O((Cm)^{14}/N)\). Thus the noise transform comes from the true maximal supports, with no need to manipulate a coupled Gaussian approximation or claim spectral equivalence. This sharp localization explains why arithmetic or oscillatory estimates for the complementary high-charge coherent sum, rather than only further low-shell cancellations, are necessary to determine the original form factor. The theorem does not provide those estimates.

## Deterministic phase shifts and distinct-clock covariance

The estimate also determines the full Fourier-power measure, not just the law of its support size. On every maximal-support \(e\) the coefficient power agrees **pointwise** with the positive occupation-difference convolution \(\sum_{n-n'=e}|T_n|^2|T_{n'}|^2\). Off maximal support, this positive convolution has only \(L_m^2-\sum_{\rm maximal}|F_m(e)|^2\le E_{\rm rep}\) mass. Thus
\[
 \left\|\left(|F_m(e)|^2-L_m^2\mathbf 1_{\{e=0\}}
               -\sum_{n-n'=e}|T_n|^2|T_{n'}|^2\right)_e\right\|_{\ell^1}
                     \le C(Cm)^{14}/N.
\]
In particular for any **deterministic** phase translation \(\zeta\in\mathbb T^N\), uniformly in its entries,
\[
 \mathbb E_\xi |A_m(\xi)|^2|A_m(\xi\zeta)|^2
   =L_m^2+\left|\sum_n |T_n|^2 \zeta^n\right|^2+O((Cm)^{14}/N).
\]
Only \(\xi\) is averaged here. When \(m<n\), all nonzero charges available to \(F_m\) are intermediate for \(F_n\), since their support is at most \(2m<2n\). Cauchy–Schwarz therefore bounds the translated intensity covariance by \(O(m(Cn)^7/\sqrt N)\), whenever the corresponding polynomial bounds apply to both clocks. Again this bounds phase correlations rather than the unaveraged form factor.
