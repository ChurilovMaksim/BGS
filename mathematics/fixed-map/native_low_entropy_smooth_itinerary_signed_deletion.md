# Actual unchanged corrected orbit weights: suppression of arbitrary low-entropy smooth itinerary languages

Use the original actual map $F$, quantum $U_N$, $\tau=10^{-80}$, zero characteristic, and the same exact TRACE-765 transfer $E_N$, including the original once-per-$N$ action calibration and original periodic scalar $B_{m,x}$. The corrected rooted orbit coefficient is unchanged:
$$
 \beta_{m,x}(N)=\frac{a_{m,x}(N)e^{B_{m,x}/N}}{\sqrt{|\det(I-DF^m(x))|}}.
$$
Let $\mathcal A$ be any fixed finite alphabet of smooth apertures $0\le \chi_a\le1$ on the physical torus, each supported in a sufficiently small fixed coordinate box $B_a$. The boxes need not contain periodic points, need not be disjoint, and the centers can be anywhere. Choose the fixed small diameter so that for every ordered pair of lifted boxes $B_a,B_b$, the actual lift of $F(B_a)$ can intersect at most one integer translate of $B_b$. For example it suffices that $\operatorname{diam}F(B_a)+\operatorname{diam}B_b<1/2$, possible by the uniform global derivative bound of $F$. Use fixed apertures satisfying the Fourier condition $|\widehat\chi_a(d)|\le C e^{-c|d|^{9/10}}$ as in the actual unchanged smooth run-deletion theorem; the finite alphabet has common constants. It may be chosen as a smooth nonnegative partition of unity if desired: construct a finite small translated Gevrey bump cover, then divide by the positive sum (Gevrey order $10/9$ is closed under reciprocal of a fixed function bounded away from zero: for each coordinate derivative order $k$, differentiate $fg=1$ and induct with $|\partial^k f|\le A B^k(k!)^{10/9}$ and $|\partial^k g|\le A' D^k(k!)^{10/9}$; the induction cost after division by $f$ is at most $(A/\inf f)\sum_{j=1}^k(B/D)^j\binom{k}{j}^{-1/9}$, made less than one by a fixed large $D$. Coordinate derivatives suffice for the Fourier bound by integrating along the larger-frequency coordinate. Alternatively the separate aperture theorem does not require the partition property).

For an arbitrary word $\mathbf a=(a_0,\dots,a_{r-1})\in\mathcal A^r$ let
$$
 S_{N,m}(\mathbf a)=\sum_{F^m x=x}\beta_{m,x}(N)
                 \prod_{j=0}^{r-1}\chi_{a_j}(F^j x).
$$
Set $\gamma=.001$ and $c_*=\frac13\log(5.5)-\log(1+\gamma)$. For every $h_{\mathcal L}<c_*$, consider arbitrary deterministic families $\mathcal L_r\subseteq\mathcal A^r$, even depending on $N,m$, subject only to $|\mathcal L_r|\le C e^{h_{\mathcal L}r}$ with a fixed constant. More generally admit coefficients $b_{\mathbf a}$ with $\sum_{\mathbf a\in\mathcal A^r}|b_{\mathbf a}|\le C e^{h_{\mathcal L}r}$. Then for every $A>0$ there is a fixed $C_A$ such that uniformly for $5N/4\le m\le7N/4$ and $C_A\log N\le r\le m-1$,
$$
 \left|\sum_{\mathbf a} b_{\mathbf a}S_{N,m}(\mathbf a)\right|=O(N^{-A}).       \tag{1}
$$
The word families may contain entirely nonperiodic moving itineraries. The bound is on the signed **actual** orbit sum with the original periodic correction, not the absolute orbit weight sum and not a word-dependent modification of the lift. The absolute coefficient condition is on the number/weights of words; no cancellation between different words is used. If the apertures form a partition of unity and $b_{\mathbf a}=1_{\mathcal L_r}$, the selected soft-event function is between zero and one pointwise, without an independence assumption.

## 1. Uniform physical finite chronology for arbitrary short-logarithmic words

Write $A_a=\mathcal A_N(\chi_a)$ for the actual positive coherent effects, so $0\le A_a\le I$, and $q_*=(5.5)^{-1/2}$. For each fixed $C_0<\infty$ we claim uniformly over words of length $1\le s\le C_0\log N$,
$$
 \|A_{a_{s-1}}U_N A_{a_{s-2}}U_N\cdots U_N A_{a_0}\|
 \le C\big[\min\{1,\sqrt N q_*^s\}+(1+s)/N^{3/2}\big].       \tag{2}
$$
This is a uniform extension of the actual finite-beam chronological HS argument and its first-order WKB refinement, not an extrapolation of its fixed-point mixed-endpoint trace-norm lemma.

Choose each local lift in a fixed bounded coordinate neighborhood in the original plane. For each transition with nonempty $F(B_a)\cap(B_b+k)$, the integer $k$ is unique by the diameter hypothesis. Apply the corresponding recentering by an integer phase-space Weyl translation on that step of the plane map. In the exact zero-character comb an integer translation in either direction has the matrix of the ordinary Weyl label $Nk$; the clock shift by $Nk_1$ is identity, the modulation $e^{2\pi i k_2 j}$ is one, and the midpoint factor is $e^{\pi i Nk_1k_2}\in\{1,-1\}$ (a fixed axis exchange or reflection leaves it scalar). Thus it acts by a unit scalar, as in the critical chronology proof; hence the finite operator is unchanged up to a unit scalar at that date. These choices do not translate a finite comb by a fractional center, nor change an aperture on the torus. The one-step classical image of the leading support inside $B_a$ meets the periodic mark $\chi_b$ in precisely the compact local copy $B_b$ after this integer recentering. If there is no compatible translate, its symbol multiplication is zero and the single-step sampled error estimate still applies. There are finitely many ordered pairs and admissible recenterings, all fixed independently of $N,s$. Thus every compact-support, one-step stationary phase, and far-image estimate can be made uniform over this family of plane realizations.

Here are the quantitative ingredients of that existing exact plane/comb WKB proof, and why they are independent of any fixed point. The lifted map is uniformly close in $C^2$ to $L=\begin{pmatrix}3&-4\\-2&3\end{pmatrix}$, and its higher fixed derivatives are bounded globally. The true plane canonical image of any horizontal graph whose slope lies in $[-1,0]$ is again such a graph, with single expanding position projection and uniformly smooth contracting inverse position map. For a constant initial momentum beam the first slope enters $[-.73,-.65]$ and subsequent slopes remain there; the actual position expansion after that first step is at least $2.99+3.99(.65)>5.5$, exactly as in the long chronology theorem. Integer recentering changes neither slopes nor derivative constants. The global inverse maps therefore have first derivative at most $1/5.5$ after one step; their higher fixed derivatives and all successive composed inverse graph maps are uniformly bounded. These bounds follow from the same invariant slope and inverse-map differentiation recurrence in the actual critical HS proof; no local product chart or period-specific multiplier is invoked.

In the leading WKB recurrence, the amplitude is pulled back by each inverse graph map and multiplied by $\chi_b$ on the resulting graph and the exact unitary principal transport half-density $\sqrt{|\varphi'|}$. The principal factors after the first date thus have modulus at most $q_*<1$. Their fixed derivatives are uniformly bounded; differentiating a product of length $i$ at most $M$ times yields a bound $C_M(1+i)^M q_*^{i-M-1}$ by the Leibniz rule and the uniform composed inverse graph derivatives. The initial truncated plane momentum beams have uniformly smooth compact leading amplitudes $\chi_a(q,\eta_j)$ in the appropriate chosen local lift; the momentum labels outside its projection give zero leading amplitude. Therefore all finitely needed derivative norms of the propagated leading amplitude are uniformly bounded, and its undifferentiated norm is at most $C q_*^{i-1}$. If some transition is impossible the leading amplitude thereafter is zero, satisfying the same bound. These arguments use only the global positive cone and the one local aperture per date, not the same aperture or its being one on an interior trapped fixed point.

Retain the first-order WKB correction in precisely the actual critical trace-norm proof. Its triangular transport recurrence is $a_{i+1,0}=T_{i+1}a_{i,0}$, $a_{i+1,1}=T_{i+1}a_{i,1}+L_{i+1}a_{i,0}$, with principal transport $T_{i+1}$ as above and a fixed-finite-order differential correction $L_{i+1}$ evaluated at the inverse graph map. Every fixed derivative norm of its coefficients is uniform. Indeed, the actual plane kernel has the same smooth $h_{\rm sc}$-expansion through first order with remainder $O(h_{\rm sc}^2)$, $h_{\rm sc}=1/(2\pi N)$, and after each allowed integer recentering only affine phases are added. The ordinary Fourier aperture expansion uses the leading symbol $\chi_a$ and first correction $\Delta\chi_a/4$ at order $h_{\rm sc}$, with uniform remainder $O(h_{\rm sc}^2)$ for the true coherent effect by the exact Gaussian multiplier. The one-dimensional stationary phase Hessian $\mathcal F_{qq}+g_i'$ stays away from zero; its finite derivative bounds and those of the old graph are uniform as explained above. The corrected discrete Fourier shift expansion uses only the fixed moments of the finite alphabet. The resulting recurrence has the same differential form and compact support as in that proof. By summing the inhomogeneous recurrence with the polynomial-times-$q_*^i$ differentiated principal transport bound, one obtains for every fixed $M$
$$
    \|a_{i,1}\|_{C^M}\le C_M(1+i)^{B_M}q_*^{i-1}.
$$
The initial first-order beam amplitude comes from the same exact ordinary midpoint expansion at the aperture and is uniformly smooth. In particular these norms, with the finitely required derivatives, remain bounded throughout the whole word.

To check the sampling support requirement for moving boxes, at each step retain exactly the compact image support under the unique position graph projection and the indicated compact aperture copy; the integer recentering permits using the fixed bounded lift of the next box. The stationary phase constants on that compact support are uniform. Outside a larger position interval the exact plane kernel phase is nonstationary with derivative growing linearly in the far endpoint, so its repeated integration by parts and the ordinary aperture's smooth Fourier tails give the same summable far-image bound as the critical proof, with sufficiently high fixed order to make the sampled error $O(N^{-2})$. These are absolute sampled errors; no far branch is lost at a long-time periodization. The exact finite operators used for error propagation are $A_a,U_N$, all contractions. Summing errors over $s$ dates yields at most $C(1+s)/N^2$ per orthonormal momentum-beam column, with leading sampled column norm at most $Cq_*^{s-2}$ and first correction norm at most $CN^{-1}(1+s)^B q_*^{s-2}$. These assertions remain valid when a transition is impossible: both amplitude supports are empty beyond it, since differentiation of compact symbols cannot add a new support, and only the propagated sampled error remains. The polynomial factor in the correction multiplied by $N^{-1}$ is bounded on any fixed logarithmic window. Summing squared column norms and taking the square root gives the bound $C(\sqrt N q_*^s+(1+s)/N^{3/2})$ on the finite HS norm. Operator norm is at most HS; combining this with exact contractivity gives (2).

Let $B_a$ now denote, only in operator formulas below, the exact finite Weyl matrix of the Fourier truncation of $\chi_a$ at $|d|_\infty\le N^2$ (the physical boxes above will no longer be used). Its difference from $A_a$ is $O(N^{-1})$ uniformly over the alphabet, so $\|B_a\|\le1+C/N$. For every word of length $s\le C_0\log N$, telescope to obtain
$$
 \|B_{a_{s-1}} U_N\cdots B_{a_0}U_N\|
 \le C\big[\min\{1,\sqrt N q_*^s\}+(1+s)/N\big].      \tag{3}
$$
Indeed use (2), and the telescoping error is $O(s/N)(1+C/N)^s$. The rightmost unitary does not change the norm.

## 2. Uniform actual lifted contraction for arbitrary words

Use the original TRACE-765 packet lift and mark construction of the unchanged smooth run-deletion theorem. At each date set $T_a=\mathcal M_a E_N$, where $\mathcal M_a$ is multiplication by the original torus Fourier truncation of $\chi_a$ and identity on the original contracting vertical fibre. This is the **same** corrected lift as for fixed $\chi$. Uniformity follows from the finite alphabet and the common Fourier bound. On the fixed radius spaces each mark has the expansion $M_{a,0}+\epsilon M_{a,1}+O(N^{-1})$, $\epsilon=N^{-1/2}$, across a spare fixed radius gap, with $M_{a,0}=B_a\otimes I$, and coefficient $M_{a,1}$ odd under the transverse parity. This is obtained labelwise by the real displacement estimate and Gevrey cutoff in the unchanged-run theorem. Its uniform constants do not depend on the date or on any other mark. The bounded polynomial $\mathcal T_a(\zeta)$ is formed from the constant/linear coefficients of $\mathcal M_a E_N$. Choose the same adapted Hilbert norm as there, and one fixed complex disk on which $\|\mathcal T_a(\zeta)\|_*\le1+\gamma$, $\gamma=.001$, for all $a$. This uses $\|B_a\|\le1+C/N$, finite alphabet and uniform coefficient bounds, not an absolute Wiener multiplier norm.

Write $P$ for the actual unmarked outer projector of $E_N$, $Q=I-P$, and $\Phi$ for its bounded identification with the guiding finite space. The coefficient-zero vacuum identity of TRACE-766 is valid for arbitrary ordered central matrices. For any fixed word,
$$
 C\Pi(\zeta)\mathcal T_{a_{s-1}}(\zeta)\cdots\mathcal T_{a_0}(\zeta)
                         \Pi(\zeta)J
$$
has constant coefficient $B_{a_{s-1}}U_N\cdots B_{a_0}U_N$ and vanishing linear coefficient: parity flips $\zeta$ in each factor and each projector, while vacuum and identification are fixed. The uniform complex product bound is $C(1+\gamma)^s$; Cauchy and telescope of actual one-step $O(N^{-1})$ errors thus give
$$
 \|\Phi P T_{a_{s-1}}\cdots T_{a_0}P\Phi^{-1}
                  -B_{a_{s-1}}U_N\cdots B_{a_0}U_N\|
         \le C(1+s)N^{-1}(1+\gamma)^s.                     \tag{4}
$$
This derivation is identical to the constant-aperture parity comparison except that each factor is allowed to be a different member of the fixed alphabet. Also $\|QT_aQ\|_*\le .4$ uniformly by the same adapted norm perturbation bound. The cross blocks $QT_aP,PT_aQ$ are uniformly bounded. Neither $P$ nor the correcting feedback depends on the word.

Set $s_N=\lceil3\log N/\log(5.5)\rceil$. For each contiguous subword of length $s\le s_N$, (3),(4) give in the adapted norm
$$
 \|PT_{a_{s-1}}\cdots T_{a_0}P\|_*
 \le C\left[\min\{1,\sqrt N q_*^s\}
               +(1+s)/N +(1+s)N^{-1}(1+\gamma)^s\right].
                                                                  \tag{5}
$$
To get the full product, insert $P+Q$ between all dates. In a block with endpoints $Q,P$, group terms by the last visit to $P$; the initial inner segment at the output end is a product of $QT_aQ$'s, followed by one $QT_aP$ and the remaining outer-to-outer compression. For endpoints $P,Q$ group by the first visit to $P$. With endpoints $Q,Q$, either all dates stay in $Q$, or group by first and last visits to $P$, with one cross block at each end and the exact middle compression. These are the nonconstant-word versions of the exact first/last crossing formulas of the run theorem; no exponential enumeration remains. Bounds are the convolution of (5) with one or two copies of $.4^j$, with the harmless single cross-block constants and shifts by at most two dates. Since $.4/q_*<1$, convolving $\sqrt N q_*^{s-j}$ preserves its order; convolving 1 preserves its order as well, hence their minimum can be retained. The other two majorants are increasing in $s$, so convolution against the geometric sequence preserves them. The all-inner block is bounded similarly. This proves (5) for the full product as well. In particular every subword of length less than $s_N$ has bounded norm $C$, and every word of length $s_N$ satisfies
$$
                  \|T_{a_{s_N-1}}\cdots T_{a_0}\|_*
                       \le C(\log N)N^{-1}(1+\gamma)^{s_N}.                 \tag{6}
$$
Indeed $\sqrt N q_*^{s_N}\le N^{-1}$, and the two other terms of (5) are bounded by the stated right side.

Take $\delta_N=C(\log N)N^{-1}(1+\gamma)^{s_N}<1$ with $C$ sufficiently large; the preceding short residual bound and **arbitrary** full-block estimate imply
$$
        \|T_{a_{r-1}}\cdots T_{a_0}\|_*
                    \le C\delta_N^{\lfloor r/s_N\rfloor}.      \tag{7}
$$
This works even for nonrepeating subwords, because no power of one specified $T_a$ was used. The contraction rate per date is
$$
               \frac{-\log\delta_N}{s_N}
                         \longrightarrow \frac{\log(5.5)}3-\log(1+\gamma)=c_*.
                                                                  \tag{8}
$$

## 3. Exact signed orbit transfer, entropy budget, and scope

As $r\le m-1$, the original unmarked step gives the nuclear bound $\|E_N^{m-r}\|_1\le CN$ on these clocks by TRACE-765 and its uniformly bounded powers. The exact trace of the marked word is bounded by $CN\delta_N^{\lfloor r/s_N\rfloor}$ via (7), in the equivalent Hilbert norm. Its exact graph trace is the TRACE-765 rooted weight with the product of truncated aperture values at the specified consecutive dates, as in the unchanged run theorem. Each mark is a multiplication on the original base graph and identity on the same contracting fibre, so different choices of aperture do not change the graph formula, any phase, or the feedback. For a forward pushforward graph operator followed by multiplication, chronological label $a_j$ is evaluated at output date $j+1$; relabeling the fixed-point sum by $x\mapsto Fx$ gives exactly date $j$. Thus the ordered label sequence is not reversed. The unchanged unmarked steps and the cyclic phase/feedback/root Jacobian are invariant under this relabeling.

As in that theorem the extra vertical/geometric factor may be removed at absolute total cost $O(.54^m)$ per word: each truncated aperture has norm at most $1+O(e^{-c N^{9/5}})$, so its product is bounded by 2. The total difference from replacing the truncated apertures by the original smooth functions is at most $C r e^{-cN^{9/5}}$ times the exponentially bounded original absolute orbit sum, thus superexponentially small in our clocks. For the weighted family the error cost $C e^{h_{\mathcal L}r}O(.54^m)$ need not decay from a crude per-word estimate for arbitrary entropy. Here it does: $h_{\mathcal L}<c_*=\log(5.5)/3-\log(1+\gamma)<-\log .54$, and $r<m$. The Fourier error also remains superexponentially small. Consequently
$$
 \left|\sum_{\mathbf a} b_{\mathbf a}S_{N,m}(\mathbf a)\right|
 \le C N e^{h_{\mathcal L}r}\delta_N^{\lfloor r/s_N\rfloor}
         +O(e^{-c_1m})+O(e^{-c_2N^{9/5}}).
$$
Since $\lfloor r/s_N\rfloor\ge r/s_N-1$, use (8) and choose any $0<\eta<c_*-h_{\mathcal L}$. The leading term is eventually at most $CN^2 e^{-\eta r}$, using $\delta_N^{-1}\le N$. Taking $C_A>(A+2)/\eta$ yields (1). All estimates are uniform over the allowed word families, lengths and clocks. Multiplying by any fixed polynomial root factor and using the existing canonical variance cap gives additive $o(1)$ change in the canonical energy at a sufficiently large choice of $C_A$, by exactly the Cauchy--Schwarz argument for the unchanged smooth run theorem.

For an example beyond fixed-point runs, fix a finite alphabet and any deterministic collection of words generated by a finite directed graph whose number of length-$r$ walks is at most $C e^{h_{\mathcal L}r}$ for $h_{\mathcal L}<c_*$. There is no condition that its allowed words repeat a fixed period. Such a family is removed by (1), even if some of its words describe true aperiodic trajectories. The formula also permits weighted families with exponentially many possible words but small total absolute coefficient budget. These are anchored smooth events, not sharp rectangles or indicators.

**Boundary.** This does not control the full symbolic language. Even an optimistic branch-level physical norm estimate $O(\sqrt N e^{-r\lambda_{\min}/2})$ summed over an actual full language of entropy near $\lambda_{\min}$ incurs a larger combinatorial exponential. For a partition of unity the exact sum over *all* words is the original unmarked trace, so the decay of individual branches cannot itself force smallness of that sum. The present theorem genuinely enlarges the actual deletable class from repetitions of one aperture to arbitrary low-entropy smooth languages. It leaves the global high-entropy coherent off-diagonal cancellation, the actual $J_{2,N}$ limit, and BGS open.
