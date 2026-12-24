# Actual free escape across a polynomial mesoscopic radial slab, with all relative center differences

**Registry:** BGS-TRACE-1276.

**Theorem.** Fix \(0<\alpha<1\). There exist \(\delta,a>0\) and fixed \(\vartheta<1\), depending only on the literal native map and α, such that with
\[
 r_-=N^{\alpha-\delta},\quad r_+=N^{\alpha+\delta},
 \quad r_0=N^\alpha,\qquad R\le N^a,
\]
one has the following true tensor block escape. Choose a genuine smooth diagonal radial slab monitor \(D_N\), between zero and one, supported where \(r_-\le |u|_\infty\le r_+\), with rescaled smooth transitions on the two endpoint scales (it may be one on a nonempty interior, and fixed-product cutoffs described below suffice). Let \(P_R\) be the exact centered total Fourier bandwidth. Use \(\widetilde Q_N=D_A T_K\), the exact bare-conjugated native strobe. There is an integer \(M_N\asymp\delta\log N\), \(j_N=\lfloor M_N/2\rfloor>1\), such that the exact chronological word with only three radial masks (entry, middle, exit), and two total masks (entry and first actual step), satisfies
\[
   \boxed{\ \|D_N\widetilde Q_N^{M_N-j_N}
                 D_N\widetilde Q_N^{j_N-1}P_R
                           \widetilde Q_N D_NP_R\|
                      \le\vartheta .\ }                  \tag{1}
\]
There are no other observations across its logarithmically long intervals. This is the **whole selected polynomial slab**, not a fixed relative shell or an initial smooth vector assumption, and includes all center differences. An additional output P_R would only contract this word further. For the genuinely fully monitored slab transfer,
\[
     \|(D_NP_R\widetilde Q_N)^{M_N}D_NP_R\|²
                                      \le 1-c/M_N .       \tag{2}
\]
These two conclusions are distinct because extra noncommuting projections cannot be inserted into (1) by monotonicity. The exact ordinary strobe has their conjugated versions. The successful word (1) inserted in aligned blocks of an exact signed expansion is exponentially removable at high fixed incidence with error \(O(e^{-c m/\log N})\) for m∼N. Arbitrary motion across all relative radii or wide-total input is not controlled here.

We use the audited all-center fixed annulus theorem (strongest §5) and its underlying polynomial effective-scale local-density proofs as inputs. The new ingredients are summing across **relative radius scales as well as center-difference scales** using actual positive localized AW operators and a near-commuting input square partition, and a growing-window quantitative cotangent exit after a small multiple of log N. Write \(\mathfrak r=\max(R,R_0)\) with R_0 fixed; all constants below are uniform for sufficiently small δ,a chosen at the end.

## 1. Exact radial dyadic partition and local spectral gates

Take dyadic radii \(r_j=2^j r_-\) meeting the slab, with finitely many extra boundary shells of comparable radii as needed; hence \(r_j\in[c r_-,C r_+]\), their number O(log N). Choose real nonnegative smooth bump functions \(q_j(u)=q_j^0(u/r_j)\) supported in fixed comparable compact annuli, with uniformly bounded derivatives of each fixed order in the rescaled variable and
\[
                            \sum_j q_j^2=1
                       \quad\hbox{on the slab.}           \tag{3}
\]
They may be constructed from a fixed positive dyadic bump cover divided by the square root of its square sum, on an open enlarged slab; the finite overlap and positive lower bound of that sum give all uniform rescaled derivative bounds. More explicitly one may choose a full infinite smooth dyadic square partition of unity away from zero and retain just those indices whose supports meet a slightly enlarged slab; on the actual slab this retains every nonzero summand. Define q_j as its exact sampled centered diagonal function in u. Boundary annuli are central for all sufficiently large N since \(r_+/N\to0\).

For each radius r_j and each dyadic center scale \(\beta_k=2^k B/r_j\le\beta_0\), take the exact both-near scaled chart (a=u/r_j,c=w/L_{jk},b'=b/\beta_k,x) with (L_{jk}=r_j\beta_k=2^kB), and a smooth positive input joint test (q_j^0(a)^2s(b')). The fixed profile s is supported in [1/2,3] and equal to one on [1,2] in absolute center magnitude, as in the audited fixed-annulus proof. The polynomial both-near local-density theorem applies to arbitrary normalized P_R input with this **compact joint positive test**, without requiring the input itself belong to the relative shell. Fix a single macro-center test supported where distance ≥β_0/2, equal to one outside β_0, with the same (q_j^0(a)^2) factor and single-near rescaled calculus at r_j. Its polynomial theorem likewise permits arbitrary P_R input with this joint test. Those proofs are uniform over our family (q_j^0), since their compact parameter shells, fixed derivatives and positive separation thresholds are uniform (work with a fixed widened compact relative annulus in their proofs).

Choose
\[
                B=B_0\,\mathfrak r^{D_0}(\log N)^{12},
\]
where D_0 is fixed larger than the polynomial theorem guard exponents (1/\gamma_*, D_*+1), and B_0 is sufficiently large to include the actual output-mask value-one margin. With a sufficiently small power a, B/r_-→0 and each dyadic center family is nonempty. On all (L_{jk}\ge B) the guard (R\le L_{jk}^{\gamma_*}) holds and the output cutoff region of value one contains the inverse-bare total P_R, since its total radius is (c L_{jk}\mathfrak r^{-D_*}\) and grows beyond every fixed multiple of R. In the macro case require (R\le r_j^{\gamma_1}\) and (c r_j\mathfrak r^{-D_1}\gg R); a small enough a ensures these uniformly from (r_j\ge cN^{\alpha-\delta}\). Every effective-scale alias and compact relative chart guard holds since (r_j/N\to0, L_{jk}\ge B\to\infty) and the bounded center β_0 is chosen small.

Retaining the genuine positive output AW lower from the local-density proof, as in the strongest annulus theorem, gives
\[
 \begin{split}
   \langle T_K\psi,A_{jk}T_K\psi\rangle
         &\ge \tfrac12\langle\psi,B_{jk}\psi\rangle
                         -C L_{jk}^{-1/4},\\
   \langle T_K\psi,A_{j,\mathrm{mac}}T_K\psi\rangle
         &\ge \tfrac12\langle\psi,B_{j,\mathrm{mac}}\psi\rangle
                         -C r_j^{-1/4},                      \tag{4}
 \end{split}
\]
for every unit P_R input. Here B are the joint positive squeezed input AW tests just specified; A are compact nonnegative squeezed output AW losses. The output relative a chart support is comparable to r_j, separated from zero, and the output near-center b' support can be kept in [1/4,4] by the actual literal τ small-flow estimate in the strongest annulus theorem §5 (uniform bounded effective derivatives, τ tiny); the macro output cutoff needs only this relative a support. All A are positive contractions. This is (4) applied to the same actual input, not a sum of separately evolved radial components.

## 2. Sum over all relative and center scales, with genuine operator cross-term bounds

Let (S=D_A^*P_R D_A) be the exact pre-bare total projector, so the actual one-step total loss from \(\widetilde Q_N\) on ψ is \(\ell=\langle T_K\psi,(I-S)T_K\psi\rangle\). For each r_j choose an exact hard diagonal relative label projector (E_j) onto a fixed enlarged annulus of comparable radius, containing the output relative support in (4) with margin (c r_j). Their overlap is uniformly finite:
\(\sum_j E_j\le C I\).

We first justify inserting this relative projector on both sides of every positive output AW operator with a small norm error. For the paired (u,w) squeezed frame its relative width is (r_j/\sqrt{L_{jk}}). The pointwise output symbol is bounded by the indicator that its relative center lies in the output support. Its positive AW operator is a diagonal convolution of this relative indicator with the squared relative Gaussian window; outside (E_j) it is at most (C\exp(-c L_{jk})) in op norm by the normalized discrete Gaussian tails. (The widening (r_j/\sqrt{L_{jk}}\) diverges; also the radial chart is far from the seam.) Thus (0\le A_{jk}\le I) gives
\[
       \|(I-E_j)A_{jk}\|²
          \le\|(I-E_j)A_{jk}(I-E_j)\|
                              \le C e^{-c L_{jk}} .
\]
The first inequality is (A_{jk}²\le A_{jk}). Consequently replacing (A_{jk}) by (E_j A_{jk}E_j) costs at most (C e^{-c'L_{jk}}). In the macro case the same bound is (C e^{-c r_j}), using its original two relative-chord windows of width (\sqrt{r_j}); the indicator depends on the first relative label (v_1=u) only and the other window sums to identity. This reasoning gives op norm control despite possible coherence between input states or scales.

Inside (E_j), use the exact factorization of the positive both-near output losses from strongest annulus §5:
\[
     A_{jk}\le \Phi_{jk}(\widehat b) V_{jk}(w)
                             +C L_{jk}^{-1/4} I,
\]
where \(\Phi_{jk}\) are fixed-profile Fourier multipliers supported in expanded dyadic center shells comparable to \(\beta_k\), and the exact positive outside-total multipliers \(V_{jk}\le I-S\) by the output-mask guard. This follows from the product (u,w) window AW of (phi(b/\beta_k)[1-q_o(w\mathfrak r^{D_*}/L_{jk})]), its exact Fourier/total-coordinate comparison and positivity as audited previously. Hence
\[
   \sum_k E_j A_{jk}E_j
       \le C E_j(I-S)E_j + C B^{-1/4}E_j ,
\]
because their exact (Phi_{jk}) have uniformly bounded overlap in b for fixed j, and the geometric errors (sum_kL_{jk}^{-1/4}\le C B^{-1/4}). No commutation of (Phi_{jk}) with (E_j) is needed for the sandwich. The macro positive output AW with its compact symbol independent of centers gives (A_{j,\mathrm{mac}}\le I-S+C r_j^{-1/4}I): the original label-only Gaussian convolution of the outside-total multiplier differs by that order in norm under its polynomial cutoff guard. Insert (E_j) as above. All (E_j) commute with S since u and w are independent exact diagonal label coordinates. Summing over j, using the bounded overlap of (E_j) and paying the already proved exponentially small insertion errors, gives
\[
 \sum_{j,k} A_{jk}+\sum_j A_{j,\mathrm{mac}}
       \le C(I-S)+C(B^{-1/4}+r_-^{-1/4})I+o(1) .         \tag{5}
\]
The o(1) absorbs (sum_{j,k} e^{-c' L_{jk}}+\sum_j e^{-c'r_j}), negligible since (B\ge(log N)^{12}) and r_- is a fixed positive power of N. This is the actual output scale cross-term estimate; no orthogonality of individual squeezed frames was assumed.

For completeness the input joint AW tests in (4) obey the uniform exact comparisons
\[
 \begin{split}
     \|B_{jk}-q_j(u) s(b/\beta_k)^\# q_j(u)\|
                            &\le C L_{jk}^{-1/2},\\
     \|B_{j,\mathrm{mac}}-q_j(u) s_{\mathrm{mac}}(b)^\# q_j(u)\|
                            &\le C r_j^{-1/2},              \tag{6}
 \end{split}
\]
where the superscript # denotes the exact relative Fourier multiplier, and all products act as identity in w. For the first, use the exact finite (u,w) product squeezed frame. In the u matrix elements the smooth center coefficient is (\beta_k²\sigma(\beta_k l)); replace (q_j^0(u_0/r_j)^2) at the Gaussian center by its value at the final midpoint, costing (O(L_{jk}^{-1/2})(1+|\beta_k l|)) times the coefficient, by the Gaussian position moment. The window shift overlap also costs that order. Scaled Schwartz Riemann sums and the same negligible Fourier/grid aliases as the paired comparison give the midpoint Weyl symbol (q_j^0(a)^2 s(b')) with that norm error. Replace its scalar midpoint factor at each shift l by (q_j(u+l) q_j(u)); the difference is bounded by (C|l|/r_j=C|\beta_k l|/L_{jk}) (two fixed bounded smooth factors), so summing the same moments gives O(L_{jk}^-1). This proves the first. The macro original product chord frame gives the identical comparison with frequency shift ((v_1,v_2)\mapsto(v_1-l,v_2+l)), i.e. the exact fixed-total relative shift; the ordinary smooth center test has fixed Fourier moments and the window width is \(\sqrt{r_j}\), giving O(r_j^-1/2). Outside ordinary compact supports the centered Gaussian tails are negligible in both estimates; the relative shell is annular and central as above.

Take a fixed smooth highpass (H(b)) between zero and one, zero for (|b|\le B/r_-) and one for (|b|\ge 2B/r_-) in the physical relative Fourier torus. One may harmlessly replace B by a fixed multiple to absorb the finitely enlarged boundary radii in the dyadic coverage. For each j the nonnegative dyadic and macro center tests cover (H(b)) pointwise, because their initial threshold (B/r_j\le C B/r_-). Then by (6) their input sums dominate (q_j H^\# q_j) up to the summed errors. These compare to the actual global Fourier mass without assuming that (q_j) and the Fourier test commute. The low-pass complement of (H^\#) is a smooth fixed-profile multiplier at center scale (B/r_-); its ordinary Fourier coefficients have the corresponding scaled Schwartz bound. For every j,
\[
                    \|[q_j,H^\#]\|\le C r_-/(B r_j).
\]
Indeed each ordinary relative Fourier shift l changes q_j by at most (C\min(|l|/r_j,1)), and summing against the scaled absolute Fourier coefficients gives the bound (the actual grid aliases satisfy the same estimate, or are negligible by the Schwartz tail; (B/r_-\to0) and (N B/r_-\to\infty)). Sum the commutator bounds geometrically, using (r_j\ge c r_-), to get O(1/B). Equation (3) gives, on the slab-supported ψ,
\[
         \left|\sum_j\langle\psi,q_jH^\#q_j\psi\rangle
                                   -\langle\psi,H^\#\psi\rangle\right|
                         \le C/B .
\]
This is just (sum q_j H^\# q_j=(\sum q_j²)H^\#+\sum q_j[H^\#,q_j]) and the left-sided scalar square sum equals identity on ψ.

Now sum (4) over j,k and macro, use (5),(6), and the last commutator. The additive errors (sum_{j,k} L_{jk}^{-1/4}\le C\log N B^{-1/4}=o(1)) by our logarithmic factor in B, while (sum_j r_j^{-1/4}=o(1)); all terms of faster decay are likewise negligible. We obtain, uniformly over **entire** unit slab-supported P_R states,
\[
               \langle\psi,H^\#\psi\rangle
                                      \le C\ell+o(1).      \tag{7}
\]
Let \(B_{\rm g}\) be the exact relative Fourier multiplier (I-H^\#). It is a positive contraction equal to one at low center difference and compactly supported in (|b|\le2B/r_-). The square of the complementary norm (|(I-B_{\rm g})\psi\|²\) is at most the left side of (7). This establishes the needed one-step entry-band forcing throughout the whole polynomial radial slab, without a center-dependent partition of quantum trajectories.

## 3. Uniform growing-window cotangent comparison after this global Fourier band

Use the native reversed-order cotangent limit (widetilde{\mathcal Q}_\infty=\mathcal D_\infty\mathcal K_\infty) discussed in the earlier annulus proof. Its cotangent bundle has uniformly hyperbolic reciprocal expanding and contracting covector directions. Choose the slab cutoff (D_N=q_N(u/r_0)) with fixed-profile smooth inner and outer transitions at normalized radii (N^{-\delta},N^\delta). For example use a smooth outer compact cutoff in a/(N^\delta), vanishing past radius (N^\delta), multiplied by a smooth inner cutoff in a/(N^{-\delta}) equal to zero up to radius (N^{-\delta}), one beyond twice that radius. All derivatives of order at most k are bounded by (C_k N^{k\delta}); supports lie where (N^{-\delta}\le|a|_\infty\le N^\delta). Other fixed-profile versions have the same estimates. The exact sampled diagonal is positive contractive.

The cotangent empty itinerary gives a stronger sparse-time statement than monitoring every date. If the covector magnitudes are ≤(C N^\delta) at dates 0 and M, then at j=floor(M/2) they are ≤(C' N^\delta\rho^{-M/2}) by its uniformly bounded stable/unstable frame, for some fixed (
ho>1) (including reversed time). Choose
\[
      M=M_N=\lceil T\delta\log N\rceil,qquad
      T>6/\log\rho,\qquad j=j_N=\lfloor M/2\rfloor .
\]
Then the middle magnitude is strictly less than (N^{-\delta}) for large N. Thus the exact continuum operator
\[
      q_N\widetilde{\mathcal Q}_\infty^{M-j}
          q_N\widetilde{\mathcal Q}_\infty^{j} q_N=0       \tag{8}
\]
for every N sufficiently large, on all continuum functions. The repeated q_N continuum transfer also vanishes after M steps, by the same three necessary observations. Here we use the actual classical cotangent lift; no microlocal approximation at growing time has been asserted yet.

For arbitrary normalized finite vector v, (D_N B_{\rm g}P_R v) has the exact band interpolation (J_{N,r_0}f_v) in the tangent sampling of the earlier bounded-product theorem. Use that same Fourier interpolation in u of period (N/r_0). Its effective relative Fourier support at r_0 scale is bounded by (C B r_0/r_-=C B N^\delta). From the discrete Fourier count and Cauchy estimate, the kth rescaled relative derivative sup on each w slice is consequently bounded by (C_k(1+B N^\delta)^{k+1}\|v_w\|). Multiply by the compact (q_N(a)) of support radius (N^\delta), with derivatives (O(N^{k\delta})), and sum total Fourier labels (|w|\le R\). Thus every required fixed weighted seminorm after entry is bounded by
\[
                   C N^{C_D\delta}(1+B+R)^{K_D} ,
\]
uniformly over the **whole finite unit sphere**, not only smooth profiles chosen beforehand. Ordinary sampling of this compact interpolant is exactly the displayed entry finite vector, since its rescaled Fourier band corresponds to actual centered dual labels (\lesssim N B/r_-\) and (B/r_-\to0\).

We spell out the regularity during M continuum steps. The fixed analytic classical cotangent map and its inverse have all fixed derivative bounds exponential in the number of iterates (as proved in tangent theorem §2 by ordinary finite-order chain rule and linear dependence on covector). Over (M\le T\delta\log N+1) this costs (N^{C_D\delta}), and intermediate compact a support has radius at most (N^{C'\delta}). Multiplication by q_N at one or both observation dates introduces only additional fixed powers (N^{C_D\delta}) for the finitely many derivatives needed. For the *fully repeated* radial observations as in (2) the same bound, with a fixed enlarged exponent and an absorbable power of log N, holds: express the iterated profile as (f_v\circ\mathscr F_{
m cot}^{M}) times the product of ≤M pulled-back multipliers (q_N\circ\mathscr F_{
m cot}^{\ell}). When differentiating to a fixed order k, the Leibniz sum hits at most k of these factors in each term; unhit factors have absolute value ≤1. The differentiated factors are bounded by (N^{C_k\delta}) (derivatives of q_N and the fixed map's iterates), and the number of terms is polynomial (O_k((M+1)^k)). Include the compact support growth and ordinary Fourier weighted sum from a sufficient fixed number of θ derivatives. Thus all needed weighted seminorms over the entire interval, including the fixed intermediate kick flows per step, are bounded by
\[
               C_D(1+M)^{K_D} N^{C_D'\delta}(1+B+R)^{K_D},
\]
for fixed exponents (depending on T and the required differentiation order, but not on δ,a,N). This proves uniform chain-rule control also for the repeated masks, without exponentially multiplying the high derivatives of a narrowing cutoff at all dates.

Apply the actual quantitative sampled-generator/Duhamel comparison of the checked tangent theorem at each step. Before the specialization r=√N its error is (C(r_0^{-1}+(r_0/N)^2+N^{-1})) times the fixed seminorm, as already used in the bounded-product radial exit. The reverse-order bare composition has the same bound, and each actual diagonal q_N agrees exactly with sampling on central compact supports. Since the finite true unitary and q_N are contractive, errors telescope over M steps on these explicit continuum families, with bound
\[
 C(1+M)^K N^{C'\delta}(1+B+R)^K
                  (N^{-\alpha}+N^{-2(1-\alpha)}+N^{-1}).
                                                               \tag{9}
\]
First choose δ>0 sufficiently small that the compact support guard (r_0 N^{C'\delta}\ll N) and (C'\delta<\tfrac14\min(\alpha,2(1-\alpha))) hold, along with δ<min(α,1−α)/2. Then choose a sufficiently small so the polynomial B,R factor from §1 costs exponent <\(\tfrac14\min(\alpha,2(1-\alpha))\), all earlier output guards hold, and B/r_-→0. Logs are absorbed; (9) is o(1). This proves, by the exact continuum zero (8), the true finite operator bounds
\[
 \begin{split}
 \|D_N\widetilde Q_N^{M-j}D_N\widetilde Q_N^j
                                   D_N B_{\rm g}P_R\|&=o(1),\\
 \|(D_N\widetilde Q_N)^M D_N B_{\rm g}P_R\|&=o(1) .
 \end{split}                                                \tag{10}
\]
The first line has just the necessary middle/end radial observations; the second all M radial observations. These are rigorous true log-time estimates on all bandlimited entries via the quantified finite-step continuum convergence, not a growing-time Egorov assumption.

## 4. True free block, fully monitored variant, and signed occurrence deletion

Suppose a unit initial vector g gives squared norm ≥1−ε after the block on the left of (1). Its normalized entry (psi=D_NP_Rg/\|D_NP_Rg\|) has slab support and exact P_R. Its subsequent squared norm deficit is ≤ε by contractivity. The initial soft-D norm close to one guarantees (|(I-D_N)\psi\|\le\sqrt{\epsilon/(1-\epsilon)}), since ((1-q_N)^2\le1-q_N²). The first step P_R discarded squared norm is ≤ε. Therefore (7) gives (|(I-B_{\rm g})\psi\|²\le C\epsilon+o(1)), and
\[
          \|\psi-D_N B_{\rm g}P_R\psi\|
                  \le \sqrt{\epsilon/(1-\epsilon)}
                              +\sqrt{C\epsilon+o(1)} .
\]
In the remaining word, removing the sole first-step P_R costs at most (sqrt\epsilon) by the exact true discarded vector and contractivity of the later free and radial factors. Apply the first (10). Taking sufficiently small fixed ε>0, the actual final norm is consequently <1/2 eventually, contradiction. This proves (1) with fixed θ<1, with no claim about intermediate P_R masks.

For the fully monitored block in (2), argue identically but with ε=c/M. Each of the M pre-P_R losses telescopes as a bound on the actual full norm deficit (radial attenuation cannot increase the norm), and removing all M P_R observations costs at most (sqrt{M\epsilon}\) by Cauchy–Schwarz on their discarded true vectors and contractive telescope. The band entry error is (O(\sqrt\epsilon)+o(1)). Apply the second (10) and take c sufficiently small fixed, again obtaining a norm <1/2 contrary to the assumed nearly preserved norm. This proves (2) with the claimed dependence on M.

Finally use the actual selected chronological successful block (G_N) on the left of (1). Its difference from (widetilde Q_N^M) is exactly the sum of all other histories obtained by binary splitting at its specified fixed number of observation dates, with (D_N+(I-D_N)=I) or (P_R+(I-P_R)=I) as applicable. Both soft radial and hard total choices are contractive and their distribution into words is exact; no commuting assumption is used. For a fixed sufficiently large complex radius \(\mathcal R\), the normalized marked block \(\mathcal R^{-1}[zG_N+(\widetilde Q_N^M-G_N)]\) has norm ≤\(\vartheta+(1+\vartheta)/\mathcal R<1\) uniformly on |z|=\mathcal R. Group any m∼N into K=floor(m/M) aligned complete blocks and unrestricted remainder, then apply exact Cauchy coefficient estimates as in the collective free gate theorem. The coherent sum of all histories with at least (1−δ_*)K successful blocks, or any subset of those counts, has norm (O(e^{-c K})=O(e^{-c' m/\log N})), for some fixed δ_*>0. Trace dimension N^4 costs negligible polynomial. The cost of having taken a slab of polynomially many relative radii is thus only its logarithmic block length, with a fixed loss per successful block. This does not assert that arbitrary native histories remain in a single slab or that the full unmarked quantum trace is given by the remaining sector.



**Boundary-band clarification and independent simpler output sandwich.** If some retained dyadic radius is as small as (c_{
m bd}r_-) with (c_{
m bd}<1), take the global highpass H zero up to the fixed larger radius (C_{
m bd}B/r_-) and one past (2C_{
m bd}B/r_-), with (C_{
m bd}\ge c_{
m bd}^{-1}). The B in all dyadic scale definitions is unchanged. This is the meaning of the harmless fixed multiple in §2. All interpolation, commutator and guard estimates are unchanged by this fixed factor.

The independently derived native_polynomial_width_intermediate_annulus_escape §§1–4 has the same positive double-dyadic estimate with a particularly direct smooth alternative to the hard E_j insertion: majorize the output symbol pointwise by (chi_j(u)^2\phi_{jk}(b)V_{jk}(w)), where (chi_j) is a smooth enlarged relative profile. The very same direct AW-to-sandwich estimate (6) gives operator upper (chi_j\Phi_{jk}\chi_j(I-S)+O(L_{jk}^{-1/4})I). Sum bounded center-overlap and then (sum_j\chi_j^2\le C). The macro symbol has only ordinary label factors, whose AW is their diagonal Gaussian smoothing; use its polynomial derivative guard. I independently audited that alternate proof against this one; either output upper argument is valid. Its fully monitored all-date signed deletion (O(e^{-c m/M_N²})) by variable Cauchy radius (mathcal R\asymp M_N²) is also valid for (2) with general α. This is separate from our stronger sparse-mask block deletion (O(e^{-cm/M_N})).

## Independent smooth-sandwich proof for the central intermediate slab

**Theorem.** For the literal native tensor strobe \(\widetilde Q_N=D_A T_K\), with bare Weyl permutation after kick (exactly unitarily conjugate to the ordinary strobe), there are fixed small \(\delta>0,a>0\) such that the following holds. Choose
\[
       r_0=N^{1/2-\delta},\qquad r_1=N^{1/2+\delta},
       \qquad R\le N^a .
\]
In integral ordinary finite Weyl coordinates \(u=v_1,w=v_1+v_2\) let \(P_R\) be the exact centered total-label mask. Choose the exact positive smooth broad annular multiplier
\[
       D_N=q_-(u/r_0)\,q_+(u/r_1),
\]
where \(0\le q_\pm\le1\), \(q_-\) vanishes on \(|u/r_0|\le1/2\) and is one on \(|u/r_0|\ge1\), while \(q_+\) is one on \(|u/r_1|\le1\) and vanishes on \(|u/r_1|\ge2\). Fixed Euclidean norms or equivalent fixed smooth radial profiles may be used. There is \(M_N=O(\log N)\), tending to infinity, and \(c>0\) independent of N and R such that
\[
            \|(D_NP_R\widetilde Q_N)^{M_N}D_NP_R\|²
                                 \le1-\frac{c}{M_N}.          \tag{1}
\]
This is a genuine complete intermediate relative band, with upper/lower radius ratio \(N^{2\delta}\), and every center difference allowed. Neither a fixed annulus nor a decomposition of the entire state into exact relative shells is required. Over \(m\asymp N\), this entire repeated positive monitor has norm \(O(e^{-c'm/\log²N})\); its exact signed mark polynomial also permits coherent deletion of a fraction \(1-O(1/(\log² N \log\log N))\) of such active dates (precisely below). It does not control arbitrary relative movement outside this broad band, the true wide Green aperture, or the unmarked canonical statistic.

We build on the independently reviewed polynomial local-density escape §§3–5 in native_polynomial_total_band_macro_escape_local_sublevel, the positive output dyadic summation in native_full_microscopic_annulus_all_center_contraction §5, and the actual discrete tangent interpolation in native_bounded_product_tangent_lift_and_low_total_near_invariants and native_bounded_product_radial_annulus_uniform_exit. The new points are the simultaneous relative-label and conjugate-center shell summation, and the growing support and logarithmic-time radial exit estimate at the true finite intermediate scale.

### 1. Double shell localization and a uniform all-scale positive output sum

Select a finite geometric family \(r_j=2^j r_0\) covering the support \(r_0/2\le |u|\le2r_1\), adding a fixed number of neighboring shells. Thus each \(r_j\) is between fixed multiples of \(r_0,r_1\), and there are \(O(\log N)\) of them. Choose a fixed smooth squared dyadic partition of unity \(p_j(u)=p(u/r_j)\), with \(p\ge0\) supported on a fixed compact normalized annulus (away from zero), \(\sum_j p_j(u)^2=1\) on the entire support of D_N, and \(\sum_j p_j^2\le1\) everywhere. Such a partition results from any smooth annular covering of the nonzero plane with positive squared bump sum by dividing by its square root; the infinite dyadic denominator is scale invariant and locally finite, so all p are dilates of one fixed profile. Select every nonzero term meeting the desired annulus. Any fixed enlarged versions \(\chi_j(u)\) of these annular masks satisfy \(\sum_j\chi_j(u)^2\le C\) by bounded dyadic overlap.

Put \(B=N^\epsilon\) with fixed \(\epsilon>0\) small, to be chosen after the relevant seminorm exponents. For each j, choose center-difference scales \(\beta_{jk}=2^kB/r_j\le\beta_0\) with sufficiently small fixed \(\beta_0\), and add a single macro center test covering the complement of the last small scales. Each dyadic center test \(s_{jk}(b)=s(b/\beta_{jk})\) takes values in [0,1], supported in the normalized compact shell [1/2,3] and equal to one on [1,2]; the macro test \(s_\infty(b)\) is a fixed smooth nonnegative function equal to one outside \(\beta_0\) and supported outside \(\beta_0/2\). Slightly enlarging initial profile cores if needed, these cover every center with distance ≥\(B/r_j\), as in the complete fixed-annulus theorem. Write \(S_{jk}\) and \(S_\infty\) for their exact discrete relative Fourier multipliers (in the variable b dual to u). Define \(L_{jk}=r_j\beta_{jk}\), so \(L_{jk}=2^k B\).

Use in the both-near polynomial local-density theorem the **joint** positive input test \(p_j(u)^2s_{jk}(b)\), which needs only exact total P_R, not any whole-state relative shell. More precisely \(p_j\) as a function of \(a=u/r_j\) is its fixed normalized annular profile. The theorem gives a positive actual output AW loss with expectation at least one half the joint input AW expectation minus \(C L_{jk}^{-1/4}\), with uniform fixed constants. As in the independently reviewed all-center proof §5, the output symbol may be supported in expanded fixed normalized annuli both in a and in \(b'=b/\beta_{jk}\). Indeed on the selected compact rescaled variables the literal fixed τ flow is uniformly near identity; the divided-difference generator in that proof gives bounded vector-field components on these fixed shells. Thus a and b' cannot move out of the fixed expanded annuli. Choose a smooth fixed relative label cutoff \(\chi_j\) equal to one on the resulting relative output support, and a smooth enlarged nonnegative Fourier cutoff \(\phi_{jk}(b)=\phi(b/\beta_{jk})\), also equal to one on the output b' support. Let \(\Phi_{jk}\) be the exact relative Fourier multiplier for this \(\phi_{jk}\). The output loss is dominated pointwise by
\[
         \chi_j(u)^2\,\phi_{jk}(b)\,V_{jk}(w),\quad
        V_{jk}(w)=1-q_o((w/L_{jk})\mathfrak r^{D_*}/c_*),
                         \quad \mathfrak r=\max(R,R_0),
\]
using the notation and constants of the polynomial both-near theorem. The exact \(V_{jk}\) commutes with all relative operators. Its zero region contains the centered inverse-bare P_R when \(L_{jk}\mathfrak r^{-D_*}\) exceeds a fixed multiple of R. Then \(V_{jk}\le I-D_A^*P_R D_A=:V\).

We verify the needed **relative noncommuting product comparison**. The squeezed relative frame of the effective both-near theorem has u-width \(r_j/\sqrt{L_{jk}}\) and b-width \(\beta_{jk}/\sqrt{L_{jk}}\). For any two fixed smooth profile functions \(d(u/r_j)\), \(s(b/\beta_{jk})\) as above, its relative AW operator of their product \(d(u/r_j)^2s(b/\beta_{jk})\) differs in op norm from the exact positive sandwich
\[
      d(u/r_j)\,s(\widehat b/\beta_{jk})\,d(u/r_j)
\]
by \(O(L_{jk}^{-1/2})\), uniformly. To see this, use the direct Gaussian AW matrix-element comparison of the earlier paired effective-scale theorem: the relative Fourier coefficients of \(s\) are \(\beta_{jk}^2\sigma(\beta_{jk} l)\) with Schwartz σ; all their fixed polynomial moments in \(\beta_{jk}l\) are uniformly summable with measure \(\beta_{jk}^2\sum_l\), and the sampled aliases are negligible since \(N\beta_{jk}\ge L_{jk}/c\). For each central shift l the normalized Gaussian overlap differs from 1 by \(O(|\beta_{jk}l|/\sqrt{L_{jk}})\) and the spatial coefficient at the window center differs in weighted sum from the coefficient at the ordinary final midpoint by the same-order first derivative estimate. The midpoint coefficient \(d((u+l/2)/r_j)^2\) in turn differs from \(d(u/r_j)d((u+l)/r_j)\) by \(O(|l|/r_j)=O(|\beta_{jk}l|/L_{jk})\). Sum the coefficient shift norms. The centered supports stay away from the actual N-cylinder seam; omitted large scaled shifts and Gaussian wrap terms obey the same uniform tails as the reviewed paired AW proof. This proves the displayed sandwich comparison on the actual finite relative Hilbert space; no commutation of the two relative variables is assumed.

The total factor AW of \(V_{jk}(w)\) is independent of its conjugate x and factors exactly from the relative frame, because that frame is an exact product in (u,w). Its operator difference from the exact label multiplier \(V_{jk}\) is \(O(L_{jk}^{-1/4})\) under the fixed polynomial bandwidth guard, exactly as in the all-center theorem. Positivity and the preceding comparison therefore show, in operator order up to a norm error,
\[
   \operatorname{AW}_{jk}(\text{output loss})
        \ \le\ \chi_j \Phi_{jk}\chi_j\, V
                                   +C L_{jk}^{-1/4}I .       \tag{2}
\]
Likewise the input joint expectation equals
\(\langle\psi,p_j S_{jk}p_j\psi\rangle+O(L_{jk}^{-1/2})\). For each fixed j the center Fourier multipliers \(\Phi_{jk}\) have bounded dyadic overlap, hence \(\sum_k\chi_j\Phi_{jk}\chi_j\le C\chi_j^2\). Summing then over j gives \(\sum_{j,k}\chi_j\Phi_{jk}\chi_j\le C'I\), with the common total positive V commuting with the entire sum. The total AW error is at most
\[
            C\sum_j\sum_k L_{jk}^{-1/4}
                                \le C(\log N) B^{-1/4}=o(1).
\]
In particular these are operator order sums of **different actual squeezed AW frames**, not an incorrect common-frame assumption.

For the macro center test at each j, use the joint-test version of the polynomial single-near theorem §5, with the same relative \(p_j^2\) and center-only \(s_\infty(b)\), and retain its positive output AW symbol before the exact outside-total domination. Its first chord a remains in an expanded fixed shell by the uniform one-scale flow and literal small τ. Thus its output symbol is dominated by \(\chi_j(u)^2 V_j(w)\), where \(V_j=1-q_o(w\mathfrak r^{D_1}/(c r_j))\le V\) under the macro guard. This output symbol depends only on the two original label coordinates, so the AW operator is their exact Gaussian convolution, differing from \(\chi_j(u)^2V_j(w)\) by \(O(r_j^{-1/4})\) from the one-scale derivative guard. It is unnecessary for the original frame to factor in (u,w) here. The macro input \(p_j^2s_\infty(b)\) in that original frame likewise differs from \(p_j S_\infty p_j\) by \(O(r_j^{-1/2})\): the center harmonic acts by opposite shifts of v1,v2 at fixed w and gives the product of the two Gaussian overlap factors; the first-label spatial midpoint-to-sandwich replacement is the same derivative bound, now with fixed ordinary Fourier moments. This is the center-only comparison of the polynomial single-near theorem with the additional compact smooth first-label cutoff. Sum the macro output upper bounds over j using \(\sum_j\chi_j^2\le C\), with total error \(O(\sum_j r_j^{-1/4})=O(r_0^{-1/4})\).

Consequently for every unit \(\psi\in P_R\) supported in the full prescribed broad relative annulus, putting \(\ell=\|(I-P_R)\widetilde Q_N\psi\|²=\|V^{1/2} T_K\psi\|²\), the polynomial local-density lower bounds and all the above actual output comparisons give
\[
          \sum_j\langle\psi,p_j(\sum_kS_{jk}+S_\infty)
                                       p_j\psi\rangle
                                      \le C\ell+o(1).       \tag{3}
\]
The guards and uniformity of the o(1) are verified in §3.

### 2. The simultaneous shell lower bound gives one explicit relative Fourier entry band

For every j the center test sum covers \(|b|\ge B/r_j\); since \(r_j\ge c_0 r_0\), it covers the common complement \(|b|\ge C B/r_0\). Choose a smooth relative Fourier multiplier \(B_{N,r_0}\) by a fixed profile at radius \(B/r_0\), equal to one out to that common \(C B/r_0\) and zero outside its fixed doubled multiple. Then \(0\le I-B_{N,r_0}\le \sum_k S_{jk}+S_\infty\) for every j, precisely as pointwise scalar Fourier multipliers. The commutator of B_{N,r_0} with p_j has norm \(O(r_0/(B r_j))\): its ordinary Fourier coefficients have first absolute shift moment \(O(r_0/B)\) by smooth rescaled Riemann sums, with no issue at the dual seam since \(B/r_0\to0\). Each shift commutator with p_j costs \(O(|l|/r_j)\) by mean value of its smoothly periodically extended label symbol; the same bound holds in the exact finite cyclic coefficient formula using the ordinary Fourier series and absolute sums over all integer l. Sum over j, obtaining \(O(1/B)\) (even a crude logN/B would tend to zero). Thus on any unit \(\psi\) supported on the full annular label support,
\[
 \begin{split}
 \langle\psi,(I-B_{N,r_0})\psi\rangle
   &=\sum_j\langle\psi,(I-B_{N,r_0})p_j^2\psi\rangle\\
   &\le \sum_j\langle\psi,p_j(I-B_{N,r_0})p_j\psi\rangle+O(B^{-1})\\
   &\le C\ell+o(1).
 \end{split}                                                \tag{4}
\]
The equality uses the exact squared partition on this support. This argument avoids replacing a sharp relative-band projection by a commuting label and center decomposition. Since B_{N,r_0} is a positive contraction, (4) also gives \(\|(I-B_{N,r_0})\psi\|²\le C\ell+o(1)\). This is an actual full-scale entry-band estimate.

### 3. Growing support and logarithmic-time native tangent-lift comparison

Let \(A_{\rm rad}=r_1/r_0=N^{2\delta}\). In the actual tangent coordinates \(a=u/r_0\) the annular label monitor is multiplication by \(q_N(a)=q_-(a)q_+(a/A_{\rm rad})\), supported where \(1/2\le|a|\le 2 A_{\rm rad}\). All fixed-order unweighted derivatives are uniformly bounded. For the exact classical cotangent lift of the conjugated native strobe as in the previous bounded-product radial theorem, any two endpoint covector norms \(\le2 A_{\rm rad}\) at dates 0 and M imply middle norm \(\le C A_{\rm rad}(\rho_0^{-\lfloor M/2\rfloor}+\rho_0^{-(M-\lfloor M/2\rfloor)})\) by the invariant stable/unstable covector frame and uniform expansion. Choose a fixed constant C_M large enough and
\[
                       M_N=\lceil C_M\log(2+A_{\rm rad})\rceil
\]
so that this bound is below 1/2. Therefore the entire continuum monitored product \((q_N\widetilde{\mathcal Q}_\infty)^{M_N}q_N=0\) as an operator, where \(\widetilde{\mathcal Q}_\infty\) is the actual cotangent pullback in the conjugated order. This uses only classical hyperbolicity and the growing endpoint support, no phase-space mixing or smooth stable bundle derivatives.

Use the exact arbitrary-vector band interpolation in the audited bounded-product annular exit theorem, now at scale r_0 with scaled dual band radius \(O(B)\), total frequencies ≤R. The exact sampling at entry is \(D_N B_{N,r_0}P_R v=J_{N,r_0}g\) where the Fourier interpolation in a has uniform k-th derivative sup bound \(C_k(1+B)^{k+1}\|v_w\|_2\) for each w, by counting \(O((1+B)^2(N/r_0)^2)\) active dual frequencies and normalized Fourier Cauchy-Schwarz. Multiply by the compact \(q_N(a)\). Its support radius is \(O(A_{\rm rad})\), so every fixed weighted seminorm \(\mathfrak p_D(g)\) of the audited tangent sampling estimates is at most \(C_D(1+B+R+A_{\rm rad})^{K_D}\) for one fixed finite exponent, uniformly over unit v. The additional weights in |a| cost fixed powers of \(A_{\rm rad}\); the a-derivatives of q_N have uniform sup bounds and the total Fourier sum costs a fixed polynomial in R. The central entry dual band lies strictly inside one period cell since \(B/r_0\to0\).

For j≤M_N the continuum profiles \((q_N\widetilde{\mathcal Q}_\infty)^j g\) remain in support \(|a|\le2A_{\rm rad}\); after any one fixed half-step the support radius is \(C A_{\rm rad}\) by the fixed smooth cotangent matrix. Their required fixed derivative seminorms are bounded by
\[
                    C e^{C M_N}(1+B+R+A_{\rm rad})^K        \tag{5}
\]
with fixed C,K, also for intermediate kick-flow profiles. Here one may use the bare chain-rule argument of the tangent sampling theorem, or induction on derivatives of the fixed-order linear-in-a cotangent map and the cutoffs along repeated products: fixed-order derivatives of \(\widetilde{\mathcal Q}_\infty^j\) grow at most exponentially in j, with a polynomial in the input a. Derivatives of the product of the j cutoffs pulled along iterates are also at most exponential in j at each fixed order, because each factor is ≤1 and each differentiated factor costs derivatives of a fixed finite order; at most D factors are differentiated in a derivative of order D. Their pulled-back a-dependence costs a fixed power of the support scale \(A_{\rm rad}\), not a power \(A_{\rm rad}^{D j}\), since the cotangent maps are linear in a and a total order D derivative can gain at most D such a-factors from chain-rule coefficients. More explicitly each fixed derivative of an iterate of a→C_j(θ)a is bounded by \(C_D e^{C_D j}(1+|a|)\) (in 2D the inverse-transpose cocycle entries are linear in the derivative of the base iterate, and compact-base derivatives grow exponentially). Applying this to the fixed-order differentiated cutoff factors and g gives (5), with a polynomial j factor absorbed in the exponential. The weighted Fourier sum in θ is obtained by a fixed number of additional θ derivatives, as before. Thus (5) holds uniformly on the whole entry family; it is not a pointwise fixed-profile convergence assertion.

The audited generator comparison for scale r_0, valid on compact central a supports, gives one-step norm defect at most
\[
         C (r_0^{-1}+(r_0/N)^2+N^{-1})
\]
times exactly these finite seminorms of the profile and its fixed intermediate pullbacks (the proof used \(|a|\)-weighted derivative sup bounds, valid also as the compact support grows within the centered region). Its support guard here holds because \(C r_0 A_{\rm rad}=C r_1=o(N)\). Outside the central w range the sampled Fourier tails in that estimate are still controlled by the same weighted seminorms, including the generator norm CN, with no extra dependence on dimension. Both the true finite and continuum diagonal annular multipliers agree exactly under sampling on these supports; the finite factors are contractions. Telescoping M_N steps therefore gives
\[
 \|(D_N\widetilde Q_N)^{M_N} D_N B_{N,r_0}P_R\|
   \le C M_N e^{C M_N}(1+B+R+A_{\rm rad})^K
                       (r_0^{-1}+(r_0/N)^2+N^{-1}) .        \tag{6}
\]
The final continuum vector is exactly zero from the empty itinerary. The comparison uses the actual fixed-map tangent dynamics, not a growing-time semiclassical approximation with unspecified error.

Choose the positive exponents in the following order. All previous profile, derivative and polynomial local-density constants are first fixed. Select \(\delta,\epsilon>0\) sufficiently small that the right of (6) is \(o(1)\) with \(B=N^\epsilon, A_{\rm rad}=N^{2\delta},M_N=O(\delta\log N+1)\), even with \(R\le N^a\) for sufficiently small a. This is possible since the parenthesis is \(O(N^{-1/2+\delta})\) and the prefactor is bounded by a fixed polynomial N to an exponent \(O(\delta+\epsilon+a)\) times \(\log N\). Also require \(\epsilon<1/2-\delta\) to ensure \(B/r_0\to0\). Select a sufficiently small relative to ε and these fixed constants so that \(a<\epsilon\gamma_*\), \(a(D_*+1)<\epsilon\), ensuring every \(L_{jk}\ge B=N^\epsilon\) meets the polynomial local-density and output total guards; similarly \(a<(1/2-\delta)\gamma_1\), \(a(D_1+1)<1/2-\delta\) for the macro theorem. Make strict inequalities with spare margins. All dyadic input and output errors are then uniform as used in §1; their sums are \(O((\log N)N^{-\epsilon/4}+r_0^{-1/4})=o(1)\). This completes the justification of (3),(4) and makes (6) tend to zero uniformly. No condition that B or R stay fixed is imposed.

### 4. Exact monitored norm and the signed full-clock deletion

The initial-soft-monitor and discarded-vector argument of the audited complete annulus theorem applies now with M_N growing. Suppose unit g gives squared norm at least \(1-d_N\) under the actual product on the left of (1), where \(d_N=c/M_N\) with small fixed c>0. Normalize \(\psi_0=D_NP_R g/\|D_NP_R g\|\); its subsequent true M_N-step monitored squared norm loss is at most d_N, and the initial defect \(\|(I-D_N)\psi_0\|\le\sqrt{d_N/(1-d_N)}\). Its first P_R loss \(\ell\le d_N\), because D_N commutes with P_R and both contract. Thus (4) gives \(\|(I-B_{N,r_0})\psi_0\|\le\sqrt{C d_N+o(1)}\). Hence
\[
      \|\psi_0-D_N B_{N,r_0}P_R\psi_0\|
           \le \sqrt{d_N/(1-d_N)}+\sqrt{C d_N+o(1)}=o(1).
\]
No relative Fourier/label commutation is used here. Removing the M_N exact total projections but retaining each annular monitor changes the final actual vector by at most \(\sqrt{M_N d_N}=\sqrt c\) via the exact contractive difference telescope and total squared discarded mass bound as in §2 of the earlier full annulus theorem. By (6) the corresponding free-in-total annular end vector from the indicated entry band is o(1) in norm. Thus the actual monitored end norm is at most \(\sqrt c+o(1)\), contradicting its assumed squared norm ≥\(1-d_N\), for any sufficiently small fixed c. This proves (1).

Set \(H_N=M_N+1\), \(A_N=D_NP_R\), and use the exact signed mark polynomial
\[
       [(z A_N+(I-A_N))\widetilde Q_N]^m
                         =\sum_{k=0}^{m}z^k C_{N,m,k}.
\]
The norm of the all-active H_N-date block is \(\le1-c_0/M_N\) by (1) and the last unitary norm. On a complex circle \(|z|=\mathcal R\), the normalized one-step factor divides this operator by \(\mathcal R\) and is exactly contractive by positivity of A_N. In its H_N-date expansion, the other patterns have total norm majorant
\[
       \sum_{d=1}^{H_N}\binom{H_N}{d}\mathcal R^{-d}
                     =(1+\mathcal R^{-1})^{H_N}-1.
\]
Choose \(\mathcal R=C_0 M_N^2\) with C_0 sufficiently large; the displayed bound is \(O(M_N/\mathcal R)\le c_0/(2M_N)\) eventually. Thus the normalized block norm is \(\le1-c_0/(2M_N)\); complete blocks yield normalized full power norm \(\le C e^{-c_1m/M_N^2}\), and the remaining partial block contracts. Exact Cauchy coefficient extraction on this circle then gives
\[
   \left\|\sum_{k\in K} C_{N,m,k}\right\|
       \le C e^{-c_2 m/M_N^2},
       \qquad
       K\subseteq\left\{k:k\ge m-\frac{c_3m}{M_N^2\log\mathcal R}\right\}
\]
for sufficiently small positive c_3. As before the coefficient sums include all chronological patterns with those counts without discarding their signed coherence, and an ordinary trace costs only tensor dimension \(N^4\). At \(\mathcal R\asymp\log² N\) this is the stated superpolynomial signed high-density deletion across the entire growing intermediate relative annulus. The same result in the ordinary native strobe follows by fixed exact unitary conjugation of all factors.
