# Actual native conditional relative-action dephasing and the sharp primitive shadow front

**Registry:** BGS-TRACE-1888. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Scope of the geometric and conditional-phase theorem.** Same fixed physical coupling, \(N=41^n\), period \(m\) in any fixed positive compact band of \(m/N\), actual W6 phases (not independent phase replacement), genuine geometric primitive roots. The result joins a sharp logarithmic geometric collision law with an exact native auxiliary-dimension conditional phase bound. It also evaluates the exponentially large signed phase-bin subtotals of the *dense* distinct-primitive residual. These subtotals require cancellation **between** phase bins; their separate absolute values cannot bound the full signed trace. No result here implies \(8/3\), a bound on the complete unmarked canonical statistic, or the Sine₂ law.

Let \(L\) be the actual linear structural coordinate cat, \(G_m=\ker(L^m-I)\), \(\phi\) its fixed geometric unstable potential in these labels, \(P_L(-\phi)=0\), \(\inf\phi>0\). Set
\[
 P=P_L(-\phi/2)>0,\qquad \psi=\phi/2+P,\qquad
 a_*=\inf\psi>P.
\]
Write \(\beta_{N,m}(x)\) for the actual W6 rooted amplitude after removing its common unit scalar; \(Z=\sum_{x\ {\rm primitive}}|\beta_{N,m}(x)|\), \(Z=e^{Pm}(1+O(N^{-1})+O(e^{-cm}))\), and \(\nu^p(x)=|\beta_{N,m}(x)|/Z\) on primitive roots. A pair of independently sampled roots \(x,y\) with this **positive absolute half-density law** is subsequently restricted to distinct geometric primitive orbits, with no phase-independence assumption. Distinctness has probability \(1-O(m e^{-2Pm})\).

For a displacement \(a\), a zero carry on edge \(j\) means \([L^{j+1}a]_c=L[L^ja]_c\) in real centered representatives. Let \(V_\ell(a)\) be the indicator of consecutive zero carries on edges \(0,\ldots,\ell-1\). Define the maximum mutual shadow length
\[
 M_m(x,y)=\max\{\ell\in[0,m]: V_\ell(L^t y-L^s x)=1
                               \text{ for some }s,t\in\mathbb Z/m\}.
\]
Thus all independently re-rooted alignments are permitted, and both endpoint vertices of a selected window are included. Define the actual dimension-independent winding-corrected principal action \(S_m(x)\) from TRACE625/1227 and the genuine full relative phase
\[
 \Theta_{\rm pr}(x,y)=N(S_m(y)-S_m(x))\pmod1,\qquad
 e(\Theta_{\rm phys}(x,y))
   =\frac{\beta_{N,m}(y)\overline{\beta_{N,m}(x)}}
          {|\beta_{N,m}(y)\beta_{N,m}(x)|},\quad e(t)=e^{2\pi i t}.
\]
No randomness of actions is assumed; the only probability is the specified positive orbit-weight sampling.

## Results

1. **Sharp actual geometric collision law.** Under the true distinct-primitive pair measure,
\[
                 \frac{M_m}{\log m}\ \longrightarrow\ \frac1P
                       \quad\text{in probability}.                    \tag{1}
\]
For a single prescribed alignment and blank length \(\ell\), put \(R=m-\ell\). Uniformly for \(0\le \ell\le m-C_0\log(2m)\) with sufficiently large fixed \(C_0\), before renormalizing the distinctness restriction,
\[
 p_\ell=(\nu^p\otimes\nu^p)\{[x]\ne[y],\,V_\ell(y-x)=1\}
                         \asymp e^{-2P\ell}.                            \tag{2}
\]
The lower and upper constants do not depend on the clock, the location of the chosen blank, or the native dimension in the indicated band.

2. **Actual native phase control conditional on almost an entire shadowing period.** For every nonempty event in (2), its conditional relative principal phase has circular arc discrepancy bounded by
\[
 D_{\rm pr}(\ell)\le C\min\left(1,
           [N^2(1+m)^6 e^{-2PR}]^{1/5}\right).                          \tag{3}
\]
The genuine full relative W6 phase obeys
\[
 D_{\rm phys}(\ell)\le C(1+R)^{-1/2}
                                + C N^{C_1} e^{-cR}                    \tag{4}
\]
with fixed constants; increasing \(C_0\) in the allowed range absorbs the second term. Thus even when the two distinct orbits shadow each other for \(m-O(\log m)\) consecutive edges, their actual relative action phase is asymptotically uniform under the true positive half-density conditional measure. It is not appropriate to regard that entire geometric sector as coherently aligned merely because it has a long common flight. The all-harmonic result (3) uses the true **same action at auxiliary integer dimensions**, which is not an output of the separate numerical repeat caps of a rephased library. At the raw \(k=1\) scale its method still permits a polynomial bound of trace-cap size, not the needed canonical error.

3. **Evaluated signed dense phase-bin responses.** Take any sufficiently large fixed \(C_D\), \(L_m=\lceil C_D\log(2m)\rceil\), and the dense residual
\(\mathcal R=\{[x]\ne[y],\ M_m(x,y)<L_m\}\).
Its positive weight is \((1-o(1))Z^2\). For any \(J=J_m\to\infty\), \(J=o(\sqrt m)\), partition the relative *actual* phase circle into equal arcs \(I_j=[j/J,(j+1)/J)\). Uniformly in \(j\),
\[
 \sum_{\substack{(x,y)\in\mathcal R\\\Theta_{\rm phys}(x,y)\in I_j}}
        \beta_{N,m}(y)\overline{\beta_{N,m}(x)}
   = Z^2\int_{I_j} e(t)\,dt+o(Z^2/J).                                    \tag{5}
\]
The sum is over ordered rooted pairs on primitive, distinct geometric orbits. Hence the sum of absolute values of these *signed* bin subtotals is \((1+o(1))e^{2Pm}\), although the unrestricted full distinct-primitive signed sum, before imposing \(\mathcal R\), is at most polynomial by unitarity, the proper-repeat bound and same-orbit subtraction. No polynomial bound for the sum on \(\mathcal R\) follows from the positive \(O(m^{-2})\) deletion relative to \(Z^2\); its raw value and the canonical evaluation remain open. Any argument claiming to control these dense angular bins separately by a triangle inequality must fail at the required scale. One near-zero phase bin alone has real signed subtotal \((1+o(1))e^{2Pm}/J\). Strictly positive absolute phase-aligned families are therefore still present even after excluding every long blank at every relative rerooting. The assertions also hold with true W6 ground amplitudes and their own relative ground phase, and are not statements about a phase-aligned bin selected by fictitious independent phases.

## Proof

### A. Periodic Gibbs collision estimates

The prior exact modulus formula (TRACE1208, TRACE1249 and TRACE1227 §1) gives, uniformly in this band before primitive restriction,
\[
 |\beta_{N,m}(x)|=e^{-S_m\phi(x)/2}(1+O(N^{-1})+O(e^{-cm})).
\]
The pressure-normalized periodic Gibbs weights \(w_m(x)=e^{-S_m\psi(x)}\) thus have uniformly comparable probability laws (indeed relative accuracy \(1+O(N^{-1})+O(e^{-cm})\)). Here \(\sum_{G_m}w_m=1+O(e^{-cm})\) follows from the actual half-pressure periodic partition theorem already used in TRACE632 and TRACE1227. Also \(\sum|\beta|^2=1+O(e^{-cm})\), and the total absolute imprimitive weight is \(O(1)\), by the unchanged proper-repeat mass bound. These facts distinguish the positive **half-density** Gibbs law used here from the diagonal squared-modulus Gibbs law.

We record the Gibbs coding facts precisely. Work with the ordinary finite mixing Markov code for \(L\), its finite-to-one uniformly bounded coding map \(\pi\), and Hölder Gibbs probability \(\mu_\Sigma\) for the pullback of \(-\psi\); its pushforward is the equilibrium \(\mu\). This is the standard Markov partition and Gibbs equilibrium construction for a mixing Anosov toral automorphism (Bowen, *Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms*, Lecture Notes in Mathematics 470, 1975, https://doi.org/10.1007/BFb0081279). The Gibbs coding is exponentially relatively mixing on cylinder blocks separated by \(g\): the joint probability of two block events differs from the product by at most \(Ce^{-cg}\) times that product, independently of their lengths. This standard normalized Ruelle/distortion estimate is the same one explicitly used for the native geometric potential in TRACE1296, subsection “Weighted sub-Gaussian estimates from the geometric Gibbs measure”; the proof there depends only on fixed Hölder Gibbs potentials and applies to \(-\psi\) as well. Finite-to-one coding preserves pressure for pulled-back potentials. The phase estimates below require no symbolic phase assumptions.

Let \(p_w=\mu_\Sigma([w])\) for length-\(n\) words. Gibbs inequalities for the two potentials \(-\psi\) and \(-2\psi\), and \(P_L(-2\psi)=P_L(-\phi)-2P=-2P\), give
\[
 s_2(n):=\sum_w p_w^2\asymp e^{-2Pn},\qquad
 s_3(n):=\sum_w p_w^3\le s_2(n)^{3/2}.                                   \tag{6}
\]
For the first identity, each \(p_w^2\) is comparable with \(e^{-2S_n\psi(z_w)}\), itself comparable with \(e^{-2Pn}\) times the probability of that cylinder for the doubled normalized potential; sum these probabilities. The second follows from \(\ell^3\le\ell^2\) on the vector \((p_w)\).

For clarity the periodic-prefix lower bridge estimate needed here is also elementary. There is a fixed \(b\) so that for every word \(w\) of length \(n\le m-b\), the sum of \(e^{-S_m\psi(\pi\omega)}\) over \(m\)-periodic symbolic points with prefix \(w\) is \(\asymp p_w\), uniformly in \(m,n,w\). An admissible length-\(m\) word which closes to its first symbol determines a unique \(m\)-periodic symbolic point; its weight is comparable to its cylinder probability by Gibbs. The upper bound follows by the disjoint subcylinders. For lower bound, take all admissible prefixes of length \(m-b\) extending \(w\). The primitive transition matrix permits a bridge of exactly \(b\) additional symbols so that the last symbol connects to the first. The cylinder probability of this particular extension is at least a constant times that of its shorter prefix by the Gibbs ratio (only the fixed \(b\) extra terms of the potential are paid). Summing those extended cylinders proves the lower bound. Passing to physical roots costs at most fixed coding multiplicity, not \(m\)-dependent entropy. Fix a trim \(c_0\) such that equality of symbolic words along \(\ell+1+2c_0\) symbols gives trajectory distance at most \(\eta_0\) at all \(\ell+1\) central vertices, where \((1+\|L\|_\infty)\eta_0<1\). Centered differences then obey the real uncrossed recurrence on every central edge, since their integer discrepancy has norm \(<1\). The weighted probability of such identical words between two independently sampled periodic roots is at least a constant times \(s_2(\ell+1+2c_0)\), and hence at least \(c e^{-2P\ell}\) whenever \(\ell\le m-b-1-2c_0\). Stationarity permits shifting central dates to the intended start.

For the geometric upper bound, a true centered zero-run of length \(\ell\) has \(\ell+1\) real iterates in the centered cube. Hyperbolic splitting gives
\[
 \|[L^ja]_c\|_\infty\le C(\rho^j+\rho^{\ell-j}),\qquad 0\le j\le\ell,
\]
for a fixed \(\rho<1\). Trim a fixed number of edges at each end so that the remaining distance lies in a fixed sufficiently small Bowen radius. Distinct roots of \(G_m\) have disjoint sufficiently small \(m\)-period Bowen balls: common small tubes would produce a homogeneous periodic real difference and force equality. Each ball has stationary Gibbs mass \(\gtrsim w_m(x)\). Choose its radius \(\eta\) so that the sum of the two box perturbations and the interior zero-run distance is still within the fixed small Gibbs radius. For a fixed rooted \(x\) and all \(y\) satisfying \(V_\ell(y-x)\), every stationary point \(y'\) in the \(m\)-Bowen ball of such \(y\) is in a true forward smaller-length \(\ell-O(1)\) Bowen ball about the shifted \(x\), on the trimmed clock segment. Shift the ball by that fixed trimming time; invariance of \(\mu\) preserves the bound. The disjoint-ball argument therefore gives the periodic conditional estimate
\[
 \nu^{\rm all}\{y:V_\ell(y-x)=1\}
 \le C e^{- \sum_{j=c_0'}^{\ell-c_0'-1}\psi(L^j x)}
 \le C e^{-a_*\ell}.                                                     \tag{7}
\]
Here \(\nu^{\rm all}\) is the same true normalized absolute law before primitive restriction; constants absorb the fixed trim, with trivial treatment of bounded \(\ell\). Applying the disjoint product balls to both endpoints also gives
\[
 (\nu^{\rm all}\otimes\nu^{\rm all})(V_\ell)
 \le C(\mu\otimes\mu)\{y'\in B_{\ell-O(1)}(x',\eta')\}
 \le C e^{-2P\ell}.                                                      \tag{8}
\]
The last step integrates the upper Gibbs mass \(C e^{-S_t\psi(x')}\) against \(\mu(x')\), at the trimmed date. Indeed \(\int e^{-S_t\psi}d\mu\asymp e^{-2Pt}\), by the same Gibbs cylinder comparison with the doubled potential as in (6). None of these transfers assumes a periodic orbit coding with multiplicity one, nor independence of overlapping time blocks.

### B. Removing imprimitive and same-geometric partners at the correct relative scale

An imprimitive root has total probability \(O(e^{-Pm})\) in the half-density law before primitive restriction. For the rare event \(V_\ell\) it would be incorrect to subtract that bare probability when \(\ell>m/2\). Instead (7), with the imprimitive root fixed as one member of the pair, bounds the mass of either imprimitive endpoint on \(V_\ell\) by \(C e^{-Pm-a_*\ell}\). Relative to \(e^{-2P\ell}\), this is \(O(e^{-c m})\) for every \(0\le\ell\le m\), since \(a_*>P\) and
\[
 -Pm+(2P-a_*)\ell\le -\min(P,a_*-P)m .
\]
On distinct-root same-primitive pairs the actual amplitude moduli agree by cyclic rerooting, and their total positive pair mass in the normalized primitive law is at most
\[
      (m-1)\sum_{x\ {\rm primitive}}|\beta_{N,m}(x)|^2/Z^2
                         \le C m e^{-2Pm}.
\]
Include identical roots as well by replacing \(m-1\) by \(m\). Relative to \(e^{-2P\ell}\) this costs \(Cm e^{-2P(m-\ell)}\), tending uniformly to zero as soon as \(m-\ell\ge C_0\log(2m)\) with sufficiently large fixed \(C_0\). Primitive renormalization costs a bounded factor. Thus (8) and the periodic-prefix lower bound prove (2) precisely on its stated range.

### C. The logarithmic maximum, not merely a one-window first moment

For every \(\varepsilon>0\) take \(\ell_+=\lceil(P^{-1}+\varepsilon)\log m\rceil\). Union-bound (8) over the \(m^2\) ordered alignments of two roots. It gives \(C m^2e^{-2P\ell_+}=O(m^{-2P\varepsilon})\); primitive/distinct restriction only improves this up to its normalization. This proves the upper part of (1). For the lower part use \(\ell_-=\lfloor(P^{-1}-\varepsilon)\log m\rfloor\) (the assertion is trivial if this is nonpositive). Work first with two independent stationary Markov-coded trajectories of \(\mu_\Sigma\). Choose \(K\asymp m/\log m\) nonoverlapping blocks of length \(n=\ell_-+1+2c_0\) in each of their first \(\lfloor m/2\rfloor\) dates, separated by a gap \(g=\lceil C_g\log m\rceil\). For each indexed pair of blocks let \(Y_{ij}\) be the indicator they have exactly the same word. Put \(Y=\sum_{i,j=1}^K Y_{ij}\). We have \(\mathbb EY=K^2s_2\). For two indicators with both indices different, relative block mixing in each independent trajectory gives joint collision expectation \(s_2^2(1+O(e^{-c g}))\), by summing the product bound over words in both trajectories. Two indicators sharing just one index have joint expectation at most \(C s_3\) (the same word must appear three times, with the two repeated blocks separated by the gap). Identical indicators cost \(s_2\). Thus
\[
 \frac{\operatorname{Var}Y}{(\mathbb EY)^2}
     \le C\left((K^2s_2)^{-1}+\frac{s_3}{K s_2^2}+e^{-c g}\right)
     \le C\left((K^2s_2)^{-1}+(K\sqrt{s_2})^{-1}+e^{-c g}\right)
       \longrightarrow 0.
\]
Indeed \(K^2s_2\gtrsim m^{2P\varepsilon}/(\log m)^2\). This proves occurrence with probability tending to one of some identical word between the two independent trajectories at the sampled dates. No product approximation to all simultaneously sampled blocks was needed. Make the fixed symbolic interior trim as large as needed so that that match implies a small enough usual Bowen distance on the \(\ell_-+1\) central vertices. If a pair of physical periodic roots has no zero run of length \(\ell_-\) at any alignment, every pair of points in its sufficiently small \(m\)-Bowen neighborhoods must have no such stronger close block among the sampled dates: otherwise the roots themselves are close enough for their centered difference to have no carries there. The lower Gibbs comparability and disjoint product neighborhoods therefore bound the positive periodic probability of no match by a constant times the stationary probability just proved to vanish. This uses only sample dates within the forward \(m\)-Bowen tube. Removing imprimitive and same-geometric endpoints changes these unconditional probabilities by \(o(1)\). This proves (1).

The symbolic longest-match exponent from Rényi entropy is a known general theme (V. Barros, L. Liao, J. Rousseau, *On the shortest distance between orbits and the longest common substring problem*, Adv. Math. 344 (2019), 311–339, https://doi.org/10.1016/j.aim.2019.01.001). Here the exact rate \(2P\), centered geometric carry-free criterion, critical independent rerootings, actual quantum half-density weights, exact rare-periodic conditioning and primitive deletion are the required particular ingredients. We claim no priority for the general symbolic theorem.

### D. Exact native action harmonic constraint on displacement masks

This is additional to the modulus geometry. For \(V:G_m\to[0,1]\), use its full normalized finite Fourier coefficients and write \(A_V=\|V\|_{\mathcal A(G_m)}\) for their \(\ell^1\) norm. Define
\(p_V=\mathbb E_{\nu^p\otimes\nu^p}[V(y-x)1_{[x]\ne[y]}]\).
If \(p_V>0\), let \(\rho_V^{\rm pr},\rho_V^{\rm phys}\) be the conditional relative-phase probabilities with that weight. For every integer \(k\ne0\),
\[
\begin{split}
 \left|\widehat\rho_V^{\rm pr}(k)\right|
 &\le C k^2 N^2 A_V e^{-2Pm}/p_V,\\
 \left|\widehat\rho_V^{\rm phys}(k)\right|
 &\le C k^2 N^2 A_V e^{C|k|}e^{-2Pm}/p_V .                 \tag{9}
\end{split}
\]
For the first bound, the exact W6 principal factorization of TRACE1227, equations (1)–(3), gives for any bare character \(\chi\)
\[
 \left|\mathbb E_{\nu^p}\chi(x)e(kN S_m(x))\right|
                       \le C |k|N e^{-Pm}.
\]
Indeed its numerator on all roots equals the exact auxiliary \(|k|N\)-dimensional plane coefficient (or its conjugate for negative \(k\)), times a Wiener multiplier with logarithm
\(\Re B_{N,m}-B_{|k|N,m}\) (respectively conjugated). The common real reference \(S_m^{\rm sum}a_0\) cancels; from the stated log bound the remaining norm is \(O(m/N+.22^m)=O(1)\) uniformly in \(|k|\ge1\). The true all-integer auxiliary dimension/character cap is \(|k|N\). Proper-repeat weight \(O(1)\) permits primitive deletion before dividing by \(Z\asymp e^{Pm}\). For the second bound use TRACE1227 equation (5) with one level and charge \(k\); the genuine phase correction has Wiener norm \(O(m/N+.22^m)=O(1)\), producing \(e^{C|k|}\), not uniform at arbitrary frequency.

Expand \(V(y-x)=\sum_\chi \hat V(\chi)\chi(y)\overline{\chi(x)}\). On the independent **positive** primitive-root law each charged relative-phase moment for that one character factors into two signed one-root transforms, each with the preceding true native bound; this is a finite Fourier identity, not independence of phase and displacement. Summing by \(A_V\), then removing the true same-geometric mass at cost \(C m\|V\|_\infty e^{-2Pm}\le C N^2 A_V e^{-2Pm}\), proves (9). For complex bounded masks the same numerator bound holds without conditional normalization. The common unit phase of the physical trace cancels in the relative phase. The identity genuinely uses the same winding-corrected \(S_m\) at **every** auxiliary multiple dimension, rather than a numerical same-orbit repeat cap.

For a positive probability law whose Fourier coefficients satisfy \(|\hat\rho(k)|\le \delta k^2\), the elementary Fejér interval majorant/minorant argument used in TRACE802 gives arc discrepancy \(O(K^{-1/2}+\delta K^2)\): enlarge/shrink the interval by \(K^{-1/2}\), convolve with the Fejér kernel, whose tail outside that collar has mass \(O(K^{-1/2})\); nonzero interval Fourier coefficients are \(O(1/k)\). Optimizing at \(K\asymp\delta^{-2/5}\) when \(\delta<1\) gives \(O(\delta^{1/5})\), otherwise use the trivial bound one. For the single exact zero interval \(V_\ell\), the full-group endpoint-strip Wiener proof in \`physical_logarithmic_blank_winding_suppression_2026-12-04.md\` §5 gives \(A_V\le C(1+m)^6\), independent of its length (the full period root group and wrap convention are essential). Insert (2) into (9) to prove (3). For the actual phase, choose a frequency cutoff \(K=\max(1,\lfloor c'R\rfloor)\), with \(c'>0\) sufficiently small relative to \(P\) and the true correction constant \(C\) in (9). The first error is \(O(R^{-1/2})\); the finite sum of other errors is bounded by \(C N^{C_1}e^{-cR}\), since \(m\asymp N\). This proves (4), also after choosing \(C_0\) large enough for \(R\ge C_0\log(2m)\). Retaining all fixed harmonics in (9) is stronger than an uncontrolled transfer from a weak principal phase law to a literal corrected one.

### E. Actual signed bin responses on the nonmonitored dense residual

First use the fixed-alignment mask \(V_{\rm fixed}\) that the displacement \(y-x\) has no maximal run of length at least \(L_m\), with the harmless convention that the all-zero word is given no entrances. Its full Wiener norm is bounded by
\[
 A_{V_{\rm fixed}}\le 1+C(m+1)e^{21m/C_D}.
\]
This is TRACE1881 §5's Boolean pattern expansion over exact lengths with the full three-cylinder Wiener cost, for the complement of the indicator of any nonempty recorded pattern. The source writes the threshold in \(\log(2N)\); using \(\log(2m)\) on a fixed compact positive band changes constants by an additive fixed logarithm, so enlarge \(C_D\) or the constant \(21\) with slack. It is not permissible to infer a similar Wiener norm for the union over *all* independent rerootings. By (8) the excluded positive mass, even after allowing those \(m^2\) alignments, is at most \(C m^2e^{-2PL_m}\). Choose \(C_D\) large enough to have that be \(O(m^{-2})\) and to make \(21/C_D<P\). Hence \(p_{V_{\rm fixed}}=1-o(1)\). Formula (9) and the Fejér argument with \(K=\lfloor c'' m\rfloor\) for sufficiently small \(c''>0\) give actual phase discrepancy \(O(m^{-1/2})\) conditioned on \(V_{\rm fixed}\) and distinctness. For the residual \(\mathcal R\) with **all** independent rerootings tested, the fixed-alignment event differs only by a positive mass \(O(m^{-2})\). Thus its conditional phase discrepancy remains \(O(m^{-1/2})\) by the total variation bound on changing a conditioning event of probability \(1-o(1)\), without any unjustified full-union Wiener norm or signed-subset inference.

For any arc \(I\) the function \(1_I(t)e(t)\) has uniformly bounded circular variation (two unit jumps plus total derivative at most \(2\pi\)). Integration by parts with the difference of the circular cumulative distributions bounds the difference of its integrals by \(C\) times arc discrepancy. Consequently
\[
 \left|\frac{1}{Z^2}\sum_{\substack{(x,y)\in\mathcal R\\
                  \Theta_{\rm phys}\in I}}\beta(y)\overline{\beta(x)}
     -p_{\mathcal R}\int_I e(t)dt\right|\le C m^{-1/2}
\]
with \(p_{\mathcal R}=1-O(m^{-2})\). This is (5) for equal arcs with \(J=o(\sqrt m)\); the integral has modulus \(\sin(\pi/J)/\pi\), independent of the arc, and summing their moduli gives \(J\sin(\pi/J)/\pi\to1\). For the near-zero arc the real part is positive \(\asymp1/J\), so the assertion concerns an actual coherent weighted signed contribution despite its dense relative geometry. True ground and full amplitude ratios differ relatively by \(O(e^{-cm})\) including their unit phases, and replacing a phase-bin boundary by an \(O(e^{-cm})\) enlargement changes the conditional mass by \(O(e^{-cm}+m^{-1/2})\); the new discrepancy and signed formulas follow with the same errors. This is a relative comparison of bin weights, not summation of a small pointwise error over uncontrolled absolute signed weights.

**Limits and negative controls.** All expressions concern the original true W6 orbit labels under a positive sampling measure; no hypothesis of phase IID or of a quantization ensemble is made. Neither (3) nor (4) has the exponentially smaller precision required to recover a raw canonical trace from the normalized half-density pair law: \(Z^2\asymp e^{2Pm}\). Formula (5) actually demonstrates the failure of absolute summations of separate angular sectors. It does not say those phase bins are independently sampled or estimate the small difference between their canceling exponentially large contributions. Identity partner orbits have an atom at zero and must be excluded before (2)–(5); just deleting a crude imprimitive marginal in a rare conditional law is also invalid after \(\ell>m/2\). The strict auxiliary-dimension phase coupling used for (9) is a real native constraint, not merely the preservation of matched sectors under primitive rephasing. The actual all-order microscopic BGS problem remains open.
