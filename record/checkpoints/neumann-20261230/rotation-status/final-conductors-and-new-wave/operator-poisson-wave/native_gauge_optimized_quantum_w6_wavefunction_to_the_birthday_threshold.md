# Genuine coherent W6 wavefunction at the birthday threshold: a moving escape weight removes the logarithmic detector gap

Use the original \(U=e^{isA}M,\ N=41^n,\ s=N\tau_N\) and its full signed W6 winding vector on \(G=\operatorname{Fix}(L^m)\), \(5N/4\le m\le7N/4\). Write \(c\) for the *complex* unitary Fourier coefficients of the vector after multiplication by the conjugate of the true bare chirp. The original signed state is recovered by the inverse Fourier transform and multiplication by that chirp. Keep the actual catalog, quadratic rates \(\lambda_{j,O}=s^2 c_O,\ c_O=|A_O|^2,\ A_O=\sum_{d\in O}a_d,\ \nu=\sum c_O\), and the bare affine unit phases \(q_L\) of bf7af117. A good Poisson list \(L\) has all pairwise circular distances \(>200\) (for a singleton its one gap is \(m\)). Each good list has a genuinely unique charge \(\xi_L\) amongst good lists, indeed is its unique shortest list by 48e55606 §1. Define the complex vector
\[
  \psi_{\xi_L}=q_L e^{-\nu ms^2/2}(is)^{|L|}\prod_{(j,O)\in L} A_O
            \quad(L\ \mathrm{good}),\qquad \psi_\xi=0\text{ otherwise}.      \tag{1}
\]
No count cutoff depending on the intensity is needed. The bare affine phase \(q_L\) is obtained from the prescribed reference word, not the perturbed quantum output. The absolute square in (1) is exactly the original Poisson probability of this unordered distinct-date list, with no free parameters.

**Theorem.** For \(m s^4\to0\), uniformly in the tested clocks, there is an explicitly prescribed *single global phase* \(\zeta\) such that
\[
              \left\|\,c/\|c\|_2-\zeta\,\psi/\|\psi\|_2\,\right\|_2=o(1).
 \tag{2}
\]
In particular probabilities in **all measurement bases at once**, and all bounded-operator expectations (including off-diagonal coherences), transfer from this same coherent state. The original quadratic amplitudes and bare reference phases are not retuned by type or by charge. The phase may be omitted for all physical density-matrix assertions. The corridor is \(b=Ns^2=o(\sqrt N)\), the full count-history birthday scale of ec3cbfd8, including sequences for which \(m|s|^3\to\infty\). At the literal \(\tau=10^{-80}\), the Hilbert distance in (2), and hence the simultaneous all-basis TV error, is \(<1.6\cdot10^{-6}, .00016, .022\) at \(n=37,38,39\) respectively, at every tested clock. We do not give a converse for arbitrary Hilbert-state approximants, a single exponentially amplified pinned trace estimate, or fixed-coupling infinite-tower BGS.

## 1. A moving norm for the unchanged native integer transfer

It suffices to handle \(0<t=|s|\le10^{-16}\), since \(ms^4=o(1)\) implies \(t\to0\) (the vacuum at \(s=0\) is exact). Take \(u=x_1+x_2/\sqrt2,\ d=x_1-x_2/\sqrt2\), and weight coefficient x by
\[
               h_t(x)=\exp[\alpha(|d(x)|-|u(x)|)],\qquad
                   \alpha=\tfrac1{24}\log(1/t).
\]
Use the genuinely one-sided native step \(F=\widehat{\mathscr L_{\exp(isA)}}\,\widehat{\mathcal T}\), and \(B_d=\widehat{\mathscr R_{E_{-d}}}\) for a marked *bare* reference letter, as in bf7af117 §1. Hats in this paragraph mean the moving weight. For \(\mathcal T x=Tx,\ \Lambda=3+2\sqrt2\), the bare complementary weight ratio is bounded by
\[
 \exp[-\alpha((1-\Lambda^{-1})|d(x)|+(\Lambda-1)|u(x)|)]
             \le e^{-2\sqrt2\alpha}=t^{\sqrt2/12}.
\]
Indeed \(|ud|\ge1/2\) at every nonzero lattice site and \((1-\Lambda^{-1})(\Lambda-1)=4\). This is an upper on the whole operator norm because the bare flight is a weighted permutation. Since \(\alpha\ge1/16\), its trace norm is bounded by the previous 7441. Every individual raw translation costs at most \(e^{18\alpha}=t^{-3/4}\); therefore \(\|B_d\|\le t^{-3/4}\) and \(\|F-\widehat{\mathcal T}\|\le e^{1.151t^{1/4}}-1\le1.152t^{1/4}\), \(\|F\|_1<7442\). The unbounded weight is never used to assert abstract similarity on unweighted Hilbert space.

Let \(T_0=t^{.11}\). We have \(\|F-P_0\|\le2T_0<.036\) for the bare vacuum projection \(P_0\). The circle about 1 of radius \(1/4\) encloses one rank-one Riesz projection \(P\) (homotopy from \(P_0\)), \(\|P\|_1=\|P\|<2\), with simple eigenvalue \(|z-1|\le2T_0\). On the circle \(|w|=3T_0\) the resolvent bound relative to \(P_0\) is \(1/T_0\). This encloses the remainder of the spectrum, giving for \(g\ge1\)
\[
 \|F^g/z^g-P\|_1\le 7442\,T_0^{-1}(4T_0)^g
                 \le7500\,t^{.07g-.11}.
 \tag{3}
\]
In detail \(\|F^{g-1}(I-P)\|\le3(3T_0)^{g-1}\), followed by multiplication by \(F\) in trace norm and \(|z|\ge1-2T_0\); \(4 t^{.11}\le t^{.07}\) for the stated range of \(t\). This improving rate is why distances of 200 suffice even for a very small kick.

The scalar \(z\) and the marked amplitude factors \(M_d=\operatorname{Tr}(P B_d)\) are **the same** as for the fixed weight \(1/16\) of bf7af117. For any positive integer q, both \(\operatorname{Tr}F^q\) and \(\operatorname{Tr}(B_d F^q)\) are unchanged on changing the weight: truncate each exponential to a polynomial, compute the finite closed integer word diagonals for which the ratios of all weights telescope to one, and pass in trace norm at that fixed \(q,t,N\) (both weighted generators are bounded, the flight is trace class). The phases of the original twisted multiplication are not changed. The limit of \(\operatorname{Tr}F^{q+1}/\operatorname{Tr}F^q\) gives \(z\) in either weight, and the limit of \(z^{-q}\operatorname{Tr}(B_d F^q)\) gives \(M_d\) by trace-norm decay. Thus for Taylor coefficients use the fixed holomorphic weight and its entire disk; one does *not* differentiate the nonholomorphic choice \(\alpha(t)\).

## 2. Sharp mark coefficients and connected interpolation of the exact complex trace

In the fixed weight on \(|s|\le1/200\), bf7af117 gives \(M_d(0)=0,\ M_d'(0)=iA_O,\ |M_d(s)|<6.2,\ z(0)=1,\ z'(0)=0,\ [s^2]\log z=-\nu/2\). In fact
\[
 |[s^2]M_d|\le M(d),\qquad
     |M_d-isA_O|\le t^2\big(M(d)+10^8t\big),\quad
 \max_d M(d)<.028104,\quad \sum_{d\ {\rm raw}}M(d)^2<.004730,            \tag{4}
\]
where \(M(d)\) is the explicit finite positive raw-pair sum of 48e55606 (4), not the rank-one mark scalar. Indeed \(z^{-q}\operatorname{Tr} B_d F^q\to M_d\) locally uniformly in the fixed holomorphic disk by bf7af117 (4). The raw zeroth trace vanishes for \(q>112\): with one reference letter the only potential integer path would have a zero state, and a single nonzero letter cannot return to it. Since \(z'(0)=0\), the degree-two coefficient of the ratio is exactly that of the unscaled trace. Every such word consists of two original left letters and this one prescribed right letter. The three-letter excursion proof and same-date factorials of 48e55606 §3 give the uniform \(M(d)\) bound before taking \(q\to\infty\); this reasoning is on the integer trace, not an assertion that \(q\) lies in the tested observation window. For the analytic terms starting at degree three use \(2(6.2)(200)^3<10^8\). In particular \(|M_d|\ge t/1600\), since \(|A_O|\ge1/800\).

For a good list with \(k\ge1\) let \(g_1,\ldots,g_k>200\) be its unmarked-flight powers (sum \(m\)). The exact signed trace is \(\bar q_L c_{\xi_L}/z^m=\operatorname{Tr}\prod_{j}^{\rm chron} B_{d_j}(P+R_{g_j})\), \(R_g=F^g/z^g-P\), by the physical reference-word identity bf7af117 (3). The all-\(P\) term is exactly \(\prod M_{d_j}\). Expand over the set of bad edges on which \(R_g\) was used. If an edge meets an adjacent bad one, their common mark is counted just once. Between two retained \(P\)'s a maximal run of l consecutive bad edges touches \(l+1\le2l\) marks. The rank-one identity \(PXP=\operatorname{Tr}(PX)P\) factors all runs and surviving singleton mark contributions; in absolute value each run after division by the singleton \(M\)'s costs at most \(\|P\|_1 \prod_{\rm touched}(\|B_d\|/|M_d|)\prod_{\rm bad}\|R_g\|\). If all edges are bad use one \(R_g\) in trace norm and the rest in ordinary norm, with at most \(2l\) touched marks in total. These estimates also handle a single surviving projection or \(k=1\). Since \(\|B_d\|/|M_d|\le1600\,t^{-7/4}\), the relative factor is bounded by the product, **per bad edge**, of
\[
             2(1600)^2 t^{-7/2}\cdot7500\,t^{.07g-.11}\le t^9
                 \qquad(g>200,\ t\le10^{-16}).
\]
Summing the subsets entails at most \(a=e^{m t^9}-1\) relative error. For the empty list \(\big|\operatorname{Tr} F^m/z^m-1\big|\le7500 t^{.07m-.11}\le t^9\le a\) for \(m>200\). In particular, simultaneously for *all* good lists,
\[
 \bar q_L c_{\xi_L}=z^m\prod_{(j,O)\in L} M_{d_O}\,(1+e_L),\qquad |e_L|\le a .
 \tag{5}
\]
Neither a loss \(t^{-k}\) for every edge nor any vacuum propagation assumption outside the true integral word trace has been made.

## 3. Remove individual mark renormalizations using true Poisson concentration

For \(t>0\) put \(r_O=M_{d_O}/(isA_O)\) and \(\mu_O=m s^2 c_O\), and use the explicit *single* phase
\[
 \zeta=\frac{Z}{|Z|},\qquad Z=z^m e^{\nu m s^2/2}\exp\left[\sum_O\mu_O(r_O-1)\right].
 \tag{6}
\]
It is intrinsic to the fixed, known one-sided transfer and catalog coefficients; no matching to the unknown true kicking wavefunction is performed. At \(s=0\) set \(\zeta=1\). If a local Taylor description is desired, the argument in (6) is \(ms^3\operatorname{Im}\{[s^3]\log z+\sum c_O [s^2]M_{d_O}/(iA_O)\}+O(ms^4)\). The bounded higher derivatives are uniform in \(N\) by the fixed disk, so the discarded phase is negligible in the theorem's corridor. In particular a global cubic phase is not simply thrown away when \(m|s|^3\) is large. Formula (6) is used for the finite constants below.

Under the independent Poisson model all orbit counts \(n_O\) are independent with means \(\mu_O\). With \(W=\prod r_O^{n_O}\), elementary exponential series give the exact complex identities
\[
 \mathbf EW=\exp\sum_O\mu_O(r_O-1),\qquad
 \mathbf E|W/\mathbf EW-1|^2=e^{\sum_O\mu_O|r_O-1|^2}-1=:V .
\]
They concern only the reference Poisson experiment; they do not randomize the quantum map. From (4),
\[
 \sum_O\mu_O|r_O-1|^2\le ms^4\sum_O(M(d_O)+10^8t)^2
                  \le .00474\,ms^4
 \tag{7}
\]
on \(t\le10^{-16}\), by the stated bounds on the 32 raw labels. Thus not only positive rates, but the accumulated *relative complex phase* of a random good catalog is controlled after the single phase in (6).

Write \(p\) for the probability of a non-good Poisson list. When \(m>200\) the pair union bound gives \(p\le (401/2)\nu^2 m s^4\). No count bound is needed; good spacing already forces \(m>36k\) for \(k\ge1\). Let \(\delta\) be the net-charge TV upper from 48e55606 (1), optionally sharpened by ec3cbfd8 (4). The true normalized squared norm on the good-charge set is at least \(1-p-\delta\); other, non-good catalogs may yield good charges, which only helps. Moreover \(\|\psi\|^2=1-p\) by uniqueness, and its individual squared coefficients are the corresponding Poisson probabilities. After dividing (5) by \(Z\), the restriction \(x=(c/Z)|_{\rm good}\) thus obeys
\[
  \|x-\psi\|_2\ \le e:=\sqrt V+a\sqrt{1+V}.
\]
This follows by applying the Poisson \(L^2\) identities on all catalogs to bound the sum on the good subset; no exponential cardinality factor is paid. Normalizing the restriction costs at most \(2e/\sqrt{1-p}\), by triangle inequality. Removing the true outside component before normalizing has Hilbert cost at most \(\sqrt{2(1-\sqrt{1-p-\delta})}\). Consequently for \(p+\delta<1\) the full distance in (2) is bounded by
\[
        \sqrt{2(1-\sqrt{1-p-\delta})}+
                 {2(\sqrt V+a\sqrt{1+V})\over\sqrt{1-p}}.               \tag{8}
\]
Each term tends to zero if \(ms^4\to0\). Multiplying by the bare chirp and inverse Fourier preserves distances. The all-basis TV assertion follows from Cauchy--Schwarz on squared moduli; for every operator of norm \(\le1\) the expectation discrepancy is at most twice the Hilbert distance. There is no claim of small error after multiplying a single outcome by \(|G|\).

For \(n=37,38,39\) use the explicit net upper \(\delta\) from ec3cbfd8 without the list collision term; \(ms^4\le7\,41^{5n}/(4\cdot10^{320})\) and \(t=41^n10^{-80}\). In (8), \(\sqrt{2(1-\sqrt{1-x})}=\sqrt{2x/(1+\sqrt{1-x})}\) avoids numerical subtraction. At 39, for instance \(p<.000186,\ \delta<.000269,\ V<2.59\cdot10^{-8},\ a<10^{-80}\), giving distance \(<.022\). The full Poisson occupancy scale is \(>2.56\cdot10^{28}\) at that level. All reported bounds are on the original, noiseless winding wavefunction and its normalized measurements, not on a claimed Sine limit.

**Direct sources.** bf7af117 bare affine reference phase, exact marked mixed trace, fixed-weight analytic vacuum data; 48e55606 true positive Born law and local three-letter census; ec3cbfd8 connected fourth bound for the literal numbers; 88a31de5 and 358497db native trace deformation and precise raw chronology (TRACE690/980 and c55e864c as through the cited sources). No new external scientific contract.
