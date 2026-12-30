# Local density-one linewidth for individual eigenstates of the same frozen Planck perturbation

Fix the original \(U=U_N\) and a single centered real Gabor field \(H\) as in 31159233. Set \(B=e^{itH}U,\ A=e^{i(t+h)H}U,\ q=h^2,\ 0<|h|\to0\), with deterministic real \(t=t_N\). Distinct clocks, either side, all initial eigenstates and all phase windows use the **same realization**. Let
\[
 L=\left\lfloor c_0\min\{\log N,\sqrt{\log N}/(|t|+|h|)\}\right\rfloor,
 \qquad h^{-2}+t^2h^{-4}=o(\log N).
\]
Here and below \(c_0>0\) is a sufficiently small fixed model constant. These assumptions imply \(qL\to\infty\). Use any orthonormal eigenbases \(Bu_j=e^{i\theta_j}u_j,\ Av_k=e^{i\phi_k}v_k\), \(p_{jk}=|\langle v_k,u_j\rangle|^2,\ \Delta_{jk}=\mathrm{Arg}\,e^{i(\phi_k-\theta_j)}\), with angles in radians. Denote by \(C_a(y)=a/[\pi(y^2+a^2)]\) the real Cauchy density, \(a=1/4\). The conclusions hold in probability; on \(N=41^n\) they hold almost surely under **any** coupling between dimensions. All window locations and allowed widths below are simultaneous on a single good event. The eigenbases may be selected after the field is observed, also inside degeneracies.

1. For \(w_N L\to\infty\) the average within **every** initial \(B\)-phase arc \(I\) of width at least \(w_N\) of the row inverse participation ratio, *grouped over distinct target eigenphases*, is at most \(C/(qL)\) with probability tending to one (eventually almost surely on the tower). Thus a relative density-one family of actual individual states spreads across a diverging number of distinct target levels. The same holds for columns in every permitted \(A\)-arc.
2. Let \(\ell=\ell_N\) satisfy \(\sqrt{q/L}\ll\ell\ll q\), and \(m_j(x,\ell)=\sum_k p_{jk}{\bf1}_{|\Delta_{jk}-x|_{\mathbb T}\le\ell/2}\). Then
\[
 \sup_{|I|\ge w_N}\ \frac{1}{\#\{\theta_j\in I\}}
 \sum_{\theta_j\in I}\ \sup_{|x|\le\pi}
 \left|\frac{q}{\ell}m_j(x,\ell)-C_{1/4}(x/q)\right|\ \longrightarrow 0 .
 \tag{1}
\]
The inner supremum is taken **separately for every individual row**, not after population averaging. The same signed displacement is used in the column statement. In particular these local density-one rows and columns have the full Cauchy weak profile after dividing their principal angular displacements by \(q\). This last assertion is about probability measures, not their unbounded moments.
3. Put \(r_N=\mathbb E\operatorname{tr}_N e^{ihH}=1-q/4+o(q)\), positive below one for all large \(N\), and \(K_r(x)=(1-r^2)/(2\pi|1-r e^{ix}|^2)\). Uniformly over all phase arcs of the stated minimum widths,
\[
 \sup_{|I|,|J|\ge w_N}\frac{q}{|I||J|}
 \left|\operatorname{tr}_N P_I(B)P_J(A)
 -\frac{1}{2\pi}\int_I\int_J K_{r_N}(\phi-\theta)\,d\phi\,d\theta\right|
 \longrightarrow0.                                                       \tag{2}
\]
In particular for \(1/L\ll |I|,|J|\ll q\) this gives the true pointwise *joint* density \(2\pi q\,\operatorname{tr}_NP_I P_J/(|I||J|)=C_{1/4}(\mathrm{Arg}\,e^{i(\mathrm{ctr}J-\mathrm{ctr}I)}/q)+o(1)\), also across a circular seam. No commuting of the actual sharp projections is used.

**Prior scope.** TRACE425--426 prove analogues of individual-state and shrinking-bin statements for a deterministic, smooth, physical parameter change, with its Green--Kubo half-width about \(0.20635\). They supply the finite Fourier/Selberg endpoint technology, *not* this result. The Planck-scale random field depends on \(N\), does not obey that fixed smooth-symbol Egorov model, is frozen in time, and has width \(1/4\) and a non-Gaussian one-date limit. The pooled moving-core result 00e9f275 does not determine individual states, arbitrary shrinking conditioning windows, or delocalization. The new mechanisms below are a true all-drift coherent trace bound and sliding-interval comparison with exact cancellation of the full moving baseline before any integration. These profiles are still many orders coarser than the original mean level spacing. Sharp local densities here are **overlap weighted**, not an evaluation of the unweighted pair law.

## One good event for closed superpositions and nonzero net dates

The following two finite-clock estimates will be used. First, the closed two-schedule echo of 00e9f275 (5) has mean within \(O(N^{-3/4}e^{C m+C S^2})\) of \(\prod r_N(s_j-t_j)\) over \(m\) dates, \(S=\sum(|s_j|+|t_j|)\), and \(r_N(s)=\mathbb E\operatorname{tr}_N e^{isH}\). Here \(r_N\) is a deterministic function, also abbreviated \(r_N=r_N(h)\) in the theorem. Second, consider any trace of a word in the elementary factors \(e^{iuH}U\) and their inverses, of total length \(M\), with sum \(S\) of the absolute real strengths. If its net signed number of original unitary steps is \(k\ne0\), then for \(M\le c_1\log N\)
\[
 \left|\mathbb E\operatorname{tr}_N W\right|
   \le C N^{-3/4} e^{CM+CS^2}.                                          \tag{3}
\]
Take \(c_1\) small enough for both forward and inverse packet estimates in 00e9f275 §1. To prove (3), commute the bare \(U\)-powers to the right, with final \(U^k\). A term of even positive degree \(p\) in the Gaussian expansion has a coherent cyclic kernel with jumps \(j_1,\ldots,j_p\) of total **signed** sum \(k\) and total absolute length at most \(M\) (apply the triangle inequality to the intervening pieces of the original path, including the seam). Every Wick covariance factor is absolutely bounded by a fixed constant; unlike a zero-winding estimate, no crossed Wick pair must be extracted. On all good propagation edges of width \(\delta=N^{-3/8}\), their closed chain based at \(x\) makes \(\operatorname{dist}(F^k x,x)\le Cp e^{CM}\delta\). Equation (4) of 00e9f275 bounds the permitted grid fraction by \(C(1+p)^2 e^{CM}N^{-3/4}\), irrespective of the sign of \(k\). Retain that restriction, drop one edge, and use the exact weighted row/column estimates, costing \(C^p e^{CM}\) in total. For a bad edge, drop a *different* edge and gain \(N^{-2}\); here \(p\ge2\). The zero-degree term is \(\operatorname{tr}_NU^k=N^{-2}\sum_x\langle g_x,U^kg_x\rangle\); use the same grid bound on the tube and the individual kernel (3) of 00e9f275 off the tube, and the same exponential growth allowance. Odd terms integrate to zero. Now the sum of absolute Taylor coefficients at \(p\) is \(S^p/p!\); the standard Wick count sums the result to (3). There is no \(e^{CMp}\) loss.

Each original complex normalized trace above has Gaussian variance \(\le C S^2/N\) by the true covariance op bound and normalized trace Duhamel estimate of 31159233. In the rest of the proof only polynomially many in \(1+L\) concrete words are needed (indices \(m,k,d,e\) with magnitudes bounded by \(L\), and a bounded number of chronological blocks/signs). Each has \(M\le C_1 L,\ S\le C_1 L(|t|+|h|)\) for a fixed numerical \(C_1\). Choose \(c_0\) small once, so the closed comparison error and (3) are \(O(N^{-\gamma_0})\) for some fixed \(\gamma_0>0\). Chebyshev and a union bound give one event of probability \(1-O(N^{-\gamma})\) on which all these means can be replaced by the corresponding sample traces with error \(O(N^{-\gamma})\), decreasing \(\gamma>0\) if necessary. This event includes the reversed comparison with baseline \(t+h\) and perturbation \(-h\); the latter strengths obey the same fixed bound. On the tower its failures are summable. Arc choices, eigenbases, indexing of repeated levels and translated tests are **not** union bounded over.

## The sliding-interval identity and local variance in every phase arc

For \(1\le m\le L\), let \(E_m=A^m B^{-m}\). For every eigenstate of \(B\), its diagonal is the \(m\)-th Fourier coefficient of its row displacement law. For \(0\le d<L\) write \(W_d=B^d E_m B^{-d}\). In the \(U\) interaction picture, for **any common horizon** \(b\ge L+m\), this is exactly
\[
 W_d=T_d T_*^*,\qquad
 T_d=\prod_{j=0}^{b-1}\exp(i s_{d,j}H_j),\quad
 H_j=U^jHU^{-j},\quad
 s_{d,j}=t+h{\bf1}_{d\le j<d+m},
\]
where \(T_*\) uses the uniform schedule \(t\). This follows by appending identical physical baseline factors to both words at the right, rather than commuting any two perturbations. Use \(b=L+m\). Consequently \(\operatorname{tr}_N W_d W_e^*=\operatorname{tr}_N T_dT_e^*\) exactly: two full noncommuting baseline schedules disappear before evaluating the Gaussian integral. In the reverse order needed below, cyclicity gives \(\operatorname{tr}_N W_d^*W_e=\operatorname{tr}_NT_e T_d^*\). Equation (5) of 00e9f275 evaluates that last two-schedule comparator as \(r_N^{\,2\min(m,|d-e|)}+O(N^{-\gamma})\) on the good event, because only their symmetric difference survives, \(r_N(h)=r_N(-h)\) by centered Gaussian symmetry. Similarly \(\operatorname{tr}_N W_d=r_N^m+O(N^{-\gamma})\). For individual samples use the good event for the actual unexpanded words \(W_d^*W_e,W_d\), which have the same normalized traces and the preceding variance bounds.

Let \(D=L^{-1}\sum_{d<L}(W_d-r_N^m I)\). Its diagonal in any \(B\)-eigenbasis is the desired centered row Fourier coefficient. On the good event,
\[
  0\le\operatorname{tr}_N D^*D
  \le L^{-2}\sum_{d,e<L}\{r_N^{\,2\min(m,|d-e|)}-r_N^{2m}\}
       + O(N^{-\gamma})\le C/(qL)+O(N^{-\gamma}) .                       \tag{4}
\]
For the last bound keep only the at most \(2L\) pairs at each separation \(d_0<m\), and sum the geometric \(r_N^{2d_0}\); the summands at separation at least \(m\) cancel, however large \(m\) is. This is a true mean square estimate, not the variance of a fictitious independent sequence. In addition for \(0<|k|\le L\),
\[
 |\operatorname{tr}_N B^kD^*D|+|\operatorname{tr}_N B^k|\le C N^{-\gamma}.
 \tag{5}
\]
Indeed each expanded trace has net signed step \(k\) and only a bounded number of word blocks; the sum of absolute scalar coefficients for \(D^*D\) is at most four, uniformly in \(m\). Use (3) and the good event. This uses the genuine possibly noisy eigenbasis of \(B\), not the known smoothness of the bare \(U\).

Use the degree-\(L\) real Selberg sandwich \(p_I^-\le{\bf1}_I\le p_I^+\) of TRACE425 §1, with \(p_I^+,\ p_I^+-p_I^-\ge0\), means \(|I|/(2\pi)+O(L^{-1})\) and \(O(L^{-1})\), respectively. Every coefficient of a positive trigonometric polynomial is bounded by its mean. Thus (5) bounds \(\operatorname{tr}_N P_I(B)=|I|/(2\pi)+O(1/L+(|I|+1/L)L N^{-\gamma})\). For \(|I|\ge w_N\) this is comparable to \(|I|\) uniformly. Positivity gives
\[
 \operatorname{tr}_N[P_I(B)D^*D]\le \operatorname{tr}_N[p_I^+(B)D^*D]
 \le (|I|/(2\pi)+O(1/L))\{\operatorname{tr}_ND^*D+O(LN^{-\gamma})\}.
\]
There is no need for \(P_I(B)\) to commute with \(D^*D\). After division by the actual spectral rank and Cauchy on each eigenvector this proves, simultaneously for all \(1\le m\le L\) and all the permitted arcs,
\[
  \frac1{\#I_B}\sum_{\theta_j\in I}
    \left|\sum_k p_{jk}e^{im\Delta_{jk}}-r_N^m\right|^2
       \le C/(qL)+O(LN^{-\gamma}).                                     \tag{6}
\]
Negative \(m\) are the conjugates. Interchange the actual baselines as above for columns and conjugate signs. The Fejér kernel \(L^{-2}|\sum_{j=0}^{L-1}e^{ijx}|^2\) is nonnegative, equals one at the origin and detects every squared mass **after grouping equal eigenphases** in a row. Its weighted sum of \(|\widehat\mu_j(m)|^2\) is bounded on average by \(C/(qL)\) using (6) and \(\sum r_N^{2m}\le C/q\). This proves conclusion 1.

## Uniform sharp spectra and line shape, not just finitely many test clocks

The joint positive matrix overlap law has \((k,m)\)-th circular moment \(\operatorname{tr}_N B^k A^m\). For \(|k|,|m|\le L,\ k+m\ne0\) use (3); on \(k=-m\) the closed two-schedule estimate gives \(r_N^{|m|}+O(N^{-\gamma})\). Therefore all these coefficients differ by \(O(N^{-\gamma})\) from those of the genuine positive comparator \((2\pi)^{-1}K_{r_N}(\phi-\theta)\,d\theta\,d\phi\). For positive degree-\(L\) polynomials \(f,g\) this gives absolute integrated error at most \(C L^2N^{-\gamma}f_0 g_0\). The upper/lower Selberg sandwich for the product indicator uses
\(0\le p_I^+p_J^+-{\bf1}_I{\bf1}_J\le(p_I^+-p_I^-)p_J^++p_I^+(p_J^+-p_J^-)\).
Since \(\sup K_{r_N}\le C/q\), the absolute normalized error in (2) is \(O((w_N L)^{-1}+(w_N L)^{-2}+q L^2N^{-\gamma}(1+(w_N L)^{-1})^2)=o(1)\). This holds uniformly over all centers/widths, including wraparound. With \(a_N=-q^{-1}\log r_N\to1/4\), the periodized Cauchy identity
\(q K_{r_N}(x)=\sum_{n\in\mathbb Z} C_{a_N}((x+2\pi n)/q)\)
shows uniform convergence on \(|x|\le\pi\) to \(C_{1/4}(x/q)\) in absolute error, because the other images are \(O(q^2)\) and the scale is bounded away from zero. The same sum gives a uniform Lipschitz bound in \(x/q\) on the circle. This proves the pointwise density version of (2).

To prove the stronger individual result choose \(1/\ell\ll K\ll\sqrt{L/q}\), possible by the assumed separation, so \(K\le L\). Degree-\(K\) upper/lower Selberg polynomials for a translated \(\ell\)-bin have coefficients \(O(\ell+1/K)=O(\ell)\) uniformly even for the minorant, using the positive excess. By (6), the **arc-averaged supremum over translations** of the difference from comparator expectations of these polynomial tests is \(O(\ell K[(qL)^{-1/2}+(LN^{-\gamma})^{1/2}])\), summing absolute coefficient errors before the supremum. The comparator bin-sandwich error is \(O(1/(qK))\) by its density bound. Multiply by \(q/\ell\); both \(qK/\sqrt{qL}\) and \(1/(K\ell)\) vanish. Averaging the rescaled Cauchy density across a bin of width \(\ell=o(q)\) incurs \(o(1)\) uniformly. This proves (1).

For the stated weak interpretation, on each fixed compact interval of the rescaled real line the bin width \(\ell/q\to0\) and (1) bounds the arc-averaged absolute errors integrated against continuous compact tests (equivalently, convolve each probability by the uniform \(\ell/q\)-box first). On a fixed compact test the circular seam is absent for large \(N\). Choosing compact cutoffs which capture arbitrarily high mass of \(C_{1/4}\) shows tightness in the arc-averaged sense. A finite uniform net of bounded 1-Lipschitz tests on the compact core, plus the small tails, gives vanishing arc-averaged bounded-Lipschitz distance. None of these conclusions controls every selected individual vector or resolves \(h^2=\lambda/N\).

**Direct sources.** 31159233 for the actual Gabor covariance and its centered trace Lipschitz variance; 00e9f275 §§1--2 for the actual short-time profile bounds and uniform two-schedule comparison; TRACE425 §§1--2 and TRACE426 for the finite Selberg/Fejér endpoint mechanism (the older perturbation's physical proof is not imported). No new external scientific contract.
