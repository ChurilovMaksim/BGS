# Nearly exponential loss of phase information in the full quantum-scale array

**BGS-TRACE-629**. Independently reviewed analytic source.

12 December 2026. **Independent working proof for audit**, after [physical_native_dense_phase_hidden_area_block.md](physical_native_dense_phase_hidden_area_block.md) (D), **bgs_20261212_actual_phase_encounter_array.md** (A), and global assignment I, IV. No estimate here concerns quantum eigenangles directly. The signed sum is divided by the full absolute mass, which is exponential in the clock.

## 1. Statement

Use the notation of D: odd \(N\to\infty\), \(m\asymp N\), fixed \(\tau=10^{-80}\), independent \(x,y\) with probabilities \(w=|\beta|/Z_m\) on the true physical periodic roots, and phases \(\zeta(x)=\beta(x)/|\beta(x)|\). The complete labelled \(m\times m\) array \(\mathcal E\) records all comparisons \(d(F^i x,F^j y)\le\delta\). Let \(P=p(1/2),\ \chi_1=-p'(1),\ D_1=1+2P/\chi_1>2\), and set
\[
 a_*=1064 (P-\chi_1/2)>0 .
\]
Then whenever \(\delta=m^{-\alpha+o(1)}\) with fixed \(\alpha>1/D_1\), and for any fixed \(a\in(a_*,.01)\),
\[
 \sup_{\substack{1\le |k|\le N/(\log m)^2\\ |G|\le1}}
 \left|\mathbb E_{w\otimes w}
                [\zeta(x)^k G(\mathcal E,y)]\right|
 \le C\exp[-c\, m^{1-a}/\log m].
 \tag{E1}
\]
The bound includes the original quantum radius \(C_0/\sqrt N\) and fixed logarithmic factors. In particular it applies if one retains the entire other root and all observed comparisons individually. By symmetry one may instead keep the first root, and one obtains the same bound for any nonzero joint harmonic in the displayed range against arbitrary array tests. Conditioning on distinct primitive orbits costs only exponentially small error by I §1.

Numerically \(a_*<3\cdot10^{-154}\), so even \(C\exp[-c\,m^{1-10^{-153}}]\) is a valid, weaker, normalized error. This small exponent defect is **fixed and positive**. The first signed harmonic still gives only \(C Z_m^2\exp[-c\,m^{1-10^{-153}}]\) as a raw upper bound, not \(o(N)\). Nor does a pointwise small normalized bias imply a bound for every conditioning event of much smaller probability.

For the numerical margin, \(P-\chi_1/2=\int_{1/2}^1 (t-1/2)p''(t)\,dt\). For all real \(1/2\le t\le1\), the pressure argument in **physical_primitive_diagonal_phase_modulus_joint_20261208.md** §5 applies on \(|z-t|\le1/4\) because its centered potential uses only \(|z|\le1.25\). More explicitly the one-coordinate pressure disk on \(|\tau|\le10^{-19}\) there has \(|p_\tau(z)-(1-z)H|<.06\) by the same centered norm and resolvent estimates. Cauchy in \(z\) gives \(|p_\tau''(t)|<2\); Cauchy in \(\tau\) after the first two jet coefficients gives \(|p''(t)-\Sigma_B^2\tau^2|<2.1\cdot10^{-183}\), with \(\Sigma_B^2<19332\). Thus \(a_*<1064\cdot19333\tau^2/8<3\cdot10^{-154}\). The analytic estimate (E1) itself does not require this calibration.

We amplify the local signed estimate by using disjoint logarithmic blocks. There are two separate nonlocalities. Smooth action and scalar tails have a uniformly summable product expansion. For discontinuous **arbitrary decisions on all labels** instead use the smallest radius at which each block of labels is already determined. These radii form a partition, not a series whose many terms would cost a multiplicity. A large union of nonlocal label dependencies forces disjoint rare shell witnesses.

## 2. A target avoiding area-typical source centers

Fix \(1/D_1<\alpha'<\min(\alpha,1/2)\) and write \(\Delta=m^{-\alpha'}\); eventually \(\delta\le\Delta\). Let \(\mu_1\) denote physical normalized area and \(\mu=\mu_{1/2}\) the stationary half Gibbs law. By (D5) applied at \(\alpha'\), there are sets \(A_m\) in the physical torus with
\[
 \mu_1(A_m^c)\le C m^{-\epsilon},\qquad
 \sup_{z\in A_m}\mu(B_d(z,5\Delta))\le C m^{-1-\epsilon}
 \tag{E2}
\]
for some fixed \(\epsilon>0\). Namely require both length-\(\lfloor(\alpha'/\chi_1-\epsilon')\log m\rfloor\) Birkhoff sums near their area means, use the stationary version of I (4), and absorb the fixed factor 5 using the strict first-exit margin. The chosen symbols for different small exponents need not be equal.

Put \(n=\lceil1024\log m\rceil,\ d_0=\lceil20\log m\rceil,\ B=n+2d_0\) as in D. A target \(y\) is regular if
\[
 \sum_{j=0}^{m-1}\mu_1(A_m\cap B_d(y_j,3\Delta))
          \le (\log m)^{-2},\qquad y_j=F^j y .
 \tag{E3}
\]
The \(w\)-probability of irregular targets is \(O(\exp[-c m^{2\alpha'}/(\log m)^3])\). To prove this use the stationary symbolic half Gibbs measure \(\nu\). At each date take a cylinder of radius \(d_0\), use a representative center instead of \(y_j\) and radius \(4\Delta\) instead of \(3\Delta\). The resulting nonnegative observable dominates the summand, is \(\le C\Delta^2\) by physical area, and has stationary mean \(\le C m^{-1-\epsilon}\) by (E2) and Fubini, since the representing center differs by \(O(5^{-d_0})\). Split dates into \(J=O(\log m)\) cyclically separated classes as in I §4 (7), with size \(O(m/\log m)\) and gap sufficient for domination by twice the independent stationary word law. For the independent class, the sum of observables divided by \(C\Delta^2\) has exponential moment at argument 1 at most \(\exp[O(m^{2\alpha'-\epsilon}/\log m)]\), by \(e^u\le1+2u\) on \([0,1]\). A total excess forces some class to exceed \(1/(J(\log m)^2)\) before this division. Exponential Markov, the union over classes and positive periodic-to-actual comparison give the bound, including boundary exceptions. Since
\[
 1-2\alpha'<1-2/D_1
    =(P-\chi_1/2)/(P+\chi_1/2)<a_*,
\]
this error is smaller than the right side of (E1).

In what follows fix any regular target, and allow arbitrary dependence on it in \(G\). No independence of its successive dates is assumed.

## 3. Exact smooth factors and local product law

Work on labelled periodic symbolic words of the small mixing code in D, assigning actual weights and phases via their projections. Relative to the original normalized law this replacement costs \(O(e^{-c m})\) in bounded tests, since the boundary exceptions are exponentially small. In the rest of the proof positive laws on the periodic code are normalized to mass 1. At most a constant times \(e^{-c m}\) is lost in doing so.

On this code, for \(h=(2\pi N)^{-1}\), use the local complex function
\[
 f_k=p_h/2 + i k(2\pi N\mathfrak a+\theta_h)
\]
with \(p_h=-H+2\log|\gamma_h|\), \(\theta_h=\arg(\gamma_h/\gamma_0)\), and \(\mathfrak a\) as in (D6). Use fixed representatives of its local real values. By **physical_dense_guarded_core_20261202.md**, “Physical inputs and uniformity”, and D §4, the exact quantity \(b_x\zeta(x)^k\) equals, up to a common unit scalar,
\[
     \exp S_m f_k(x)\,(1+O(e^{-c m})),\qquad
     \operatorname{var}_{q} f_k\le C (1+|k|N)5^{-q/2}
 \tag{E4}
\]
on periodic words, uniformly in the stated harmonic range, decreasing \(c>0\) if necessary. Here variation means agreement on a centered interval of radius \(q\ge2\). The real and imaginary log-scalars have uniform physical \(C^{1/2}\) bounds; the exact critical action and integer winding half-sign are needed in (D6). Crucially, one uses the **exact real part** \(p_h/2\), not \(-\phi/2\) with an additive \(O(1/N)\) probability cost. The latter comparison from I (1) is used only pointwise to compare positive measures.

Let
\[
 r=\lceil10^5\log m\rceil,\qquad M=\lfloor m/r\rfloor .
\]
Partition the cyclic dates into \(M\) consecutive cells \(C_i\), of length \(r\) or \(r+1\), for large \(m\). At the center of each put a free word \(U_i\) of length \(B\), **including** the guards of D. Denote by \(I_i\) its central \(n\) dates, and by \(J_i\) its two guards. Fix all symbols \(E\) outside these \(M\) free words. Because the shift is one-step and the free words are separated, their admissible fillings form a Cartesian product given \(E\).

For \(s=0,\ldots,Q=\lfloor M/2\rfloor\), let \(\Omega_{i,s}\) be the cyclic set of cell indices at distance \(\le s\) from \(i\). Read the word of these cells, with an added halo of \(\lfloor r/5\rfloor\) exterior symbols on either side unless it already covers the circle. Deterministically complete the word to a period-\(m\) code by filling the outside gap according to its endpoint states only; the gap, when present, has length at least \(r-2\lfloor r/5\rfloor\), so this is possible by primitivity. At full coverage take the given word. This completion need not agree with the far part of \(E\). In particular the \(s=0\) completion uses only the single cell and its halo, and its outside filling stays fixed as \(U_i\) varies.

Write \(L_i\) for the actual sum of \(f_k\) over \(C_i\), and \(L_{i,s}\) for its evaluation on the completion. For \(s<Q\), (E4) gives
\[
 |L_i-L_{i,s}|\le C(1+|k|N)r\,5^{-(sr+\lfloor r/5\rfloor)/2}.
\]
Thus exactly
\[
 \begin{split}
 e^{L_i}&= e^{L_{i,0}}\left(1+\sum_{s=1}^{Q} T_{i,s}\right),\\
 T_{i,s}&=e^{L_{i,s}-L_{i,0}}-e^{L_{i,s-1}-L_{i,0}},
 \qquad \|T_{i,s}\|_\infty\le e^{-.05 s r}.
 \end{split}
 \tag{E5}
\]
Each correction depends, at fixed \(E\), only on the free words in \(\Omega_{i,s}\). Define
\[
 q_i(u)=\frac{\exp(\operatorname{Re} L_{i,0}(u))}
                 {\sum_{v\ {\rm admissible}}\exp(\operatorname{Re} L_{i,0}(v))},
 \qquad \vartheta_i(u)=\operatorname{Im}L_{i,0}(u).
\]
The positive law on code words proportional to \(\exp\sum_i\operatorname{Re}L_{i,0}\) will be called \(\mathbb P_0\). It has conditional law \(\otimes_i q_i\) given \(E\) and is pointwise comparable with the true positive periodic law, and with the symbolic half Gibbs periodic law. Indeed the smooth tails in (E5) give a multiplicative \(1+o(1)\) bound and I (1) applies to each word. These comparisons will only be used as upper bounds for positive rare events or for the overall ratio of normalization constants; we do **not** discard the complex corrective tails in the signed expectation.

## 4. A conditional contraction at a regular exterior

The following estimates are uniform in the allowed halo context of a cell, and all functions of a single free word in this section use its \(s=0\) representative. For any compatible \(B\)-word \(u\),
\[
 q_i(u)\asymp \nu[u],\qquad
 q_i(u)W_i(u)\asymp\nu_1[u],\qquad
 W_i=\exp\{BP-\Phi_{U_i}/2\}.
 \tag{E6}
\]
Here \(\nu_1\) is the area symbolic law and \(\Phi_{U_i}\) sums \(\phi\) over all \(B\) dates. To check the first comparison, take ratios for two fillings of the same context. The complementary part of \(S_m p_h/2\) **outside the cell** has \(o(1)\) variation, by the distance from the free word and (E4). The full exponent is \(-\Phi_{[0,m)}/2+O(1/N)\) by the per-word positive comparison in I. The sum of \(\phi\) off \(U_i\) has bounded variation by common-word distortion on the single complementary word, so the ratios are comparable with the ratios of \(\nu[u]\). The total \(\nu\)-mass of compatible \(u\)'s is bounded below: by specification of a fixed number of initial and final letters one can connect every central word to both required states, and bounded Gibbs distortion costs only a constant for this bounded length extension. This also applies to \(\nu_1\). The second comparison now follows by change of potential within the same cylinder. In particular \(\sum q_iW_i\) is bounded above and bounded away from zero.

Put \(W_i'= W_i\,1_{\{W_i\le m^a\}}\). Then
\[
      \sup_{i,E}\sum_u q_i(u)(W_i(u)-W_i'(u))=o(1).
 \tag{E7}
\]
Indeed \(\log W_i/\log m\to a_*\) in stationary area probability by the ergodic theorem and \(B/\log m\to1064\); the variation of \(\Phi_{U_i}\) given the \(B\)-word is bounded. Use (E6). If one chooses a larger \(a\), e.g. \(10^{-50}\), truncation is unnecessary by the uniform numerical bounds of I §1.

For later use the local signed sum loses essentially all its tilted mass even if both guards and the two **inner** seams are retained. Write \(e\) for the first and last \(d_0\) symbols inside \(I_i\), and \(J\) for the two full guard words; these are all distinct intervals. Uniformly in the exterior,
\[
 \sum_{J,e}
   \left|\sum_{u\,:\,J,e} q_i(u) W_i(u)e^{i\vartheta_i(u)}\right|
                =o(1).
 \tag{E8}
\]
Here is a normalization check for the use of (D9)–(D11). For the \(s=0\) representative, write \(V_0\) for the fixed complement of the full \(B\)-word. Across its fillings \(u\), the exterior-cell log sum \(S_m f_k-L_{i,0}\) varies by \(o(1)\), **including** the action factor \(kN\), by the distance \(\ge r/3\) from the free word. Consequently \(q_i(u)e^{i\vartheta_i(u)}\) equals, up to a common unit scalar and a uniform relative \(1+o(1)\), the actual mass \(w(x(u))\zeta(x(u))^k\) divided by \(\sum_v w(x(v))\), counting code words rather than distinct roots. The denominator is comparable to
\[
  D_{V_0}^{(0)}=
     \sup_{x:V_0}\exp[-(m-B)P-\Phi_{V_0}(x)/2]
\]
by the same Gibbs argument as (E6). For fixed \(J,e\), the exterior constant \(D_V\) in (D10), with \(V\) now including both guards, is at most \(C D_{V_0}^{(0)}\nu_1[J_{\rm left}]\nu_1[J_{\rm right}]\). These guard probabilities sum to one each. By (D9)–(D11), summing over \(e\) costs at most \(C e^{2H d_0}\) times the bound in (D11); replacing \(N\) there by \(|k|N\le N^2\) still gives \(o(1)\). The relative errors are \(o(1)\) **in the whole positive sum** by (E6). To make uniformity in \(k\) explicit, the discarded interior part of the subprincipal phase in (D7) is \(O(|k|n/N)=O(1/\log m)\); other errors there are \(O(|k|m5^{-d_0/2}+|k|e^{-c m})\). The action transfer costs \(O(|k|Nm5^{-d_0/4})=o(1)\), and the auxiliary scalar error in (D8) is \(O(\ell/(|k|N)+e^{-c\ell})\). The cap is linear in \(|k|N\); none of the variation or smoothing bounds involve growing derivatives in \(k\) beyond those just included. This proves (E8), also with \(W_i'\) by (E7).

For a vector of free words and fixed \(E,y\), denote the label block (all comparisons in the rows of \(C_i\)) by \(Z_i\). Its **certification radius** \(h_i\) is the least \(s\in\{0,\ldots,Q\}\) such that all admissible configurations with these same free words in \(\Omega_{i,s}\), and the fixed \(E\), give the identical \(Z_i\). Thus \(\{h_i=s\}\) and \(Z_i\) on this event depend only on \(\Omega_{i,s}\) at fixed exterior. In particular \(\{h_i=0\}\) is an event on \(U_i\) alone. There is no smoothness assumption on the function ultimately applied to these labels.

Use \(\eta=m^{-12}\). Call a word \(u\) defective if in its \(s=0\) representative either

* some row in \(I_i\) has a point within \(2\Delta\) of some \(y_j\); or
* some row in \(C_i\setminus I_i\) has a distance to some \(y_j\) in \([\delta-\eta,\delta+\eta]\).

For all nondefective words, \(h_i=0\): true coordinates in the cell differ from the representative by \(O(5^{-\lfloor r/5\rfloor})\), far smaller than either margin. Moreover **all nondefective words with fixed \(J,e\) give the same label block**. Indeed their interior rows are zero, while every exterior row differs in position by \(O(5^{-d_0})\) by the common guards, inner seams and fixed complement in the representatives. The second margin protects the binary decision.

The first defect has \(q_iW_i\)-mass \(o(1)\) uniformly in all exterior contexts for a regular target. Indeed the projection of the entire \(B\)-cylinder differs from the representative at an interior date by \(O(5^{-d_0})\). By (E6) the mass is at most
\[
 C n\left[\mu_1(A_m^c)+
          \sum_{j=0}^{m-1}\mu_1(A_m\cap B_d(y_j,3\Delta))\right]=o(1).
\]
Call an exterior good at cell \(i\) if the second defect has \(q_iW_i\)-mass \(\le1/\log m\). This is an event of the single cell and its fixed halo, not depending on the actual filling \(U_i\). Its failure has stationary \(\nu\)-probability at most \(m^{-8}\), uniformly in \(y\). To see this, condition the stationary word on those exterior letters in the cell and halo. The conditional law of its filling is comparable to \(q_i\) by Gibbs distortion and the same ratio argument as (E6). Also \(W_i\le m^{.001}\) uniformly by D §2. If the representative has the second defect, the corresponding actual stationary position in that cell lies in an enlarged shell of width \(2\eta\) by the halo distance. Any such shell has \(\mu\)-mass \(\le C\eta^{d_--1}\), by the \(O(1+\delta/\eta)\) covering and IV (25),(28), where \(d_->1.999\). Taking the union over at most \((r+1)m\) pairs, multiplying by \(C m^{.001}\log m\) and applying Markov gives the claimed bound.

Under \(\mathbb P_0\), fewer than \(M/2\) good exterior cells occur with probability \(O(e^{-c m})\), uniformly in \(y\). Indeed one can select at least \(M/10\) disjoint enlarged cells from any \(M/2\) failing cells for large \(m\), since a halo overlaps only the nearest neighboring cells. For \(j\) disjoint word events on cyclic intervals the periodic positive probability is at most \(C^{j+1}\) times the product of their stationary probabilities. This follows by the pointwise periodic comparison of §3, then splitting a full periodic word and its Gibbs exponential into the \(j\) event words and the intervening gaps. Each factor is bounded by a constant times its stationary word probability by Gibbs bounds, and the sum over gap words, after dropping compatibility, costs at most one per gap. This crude upper bound requires **no minimum gap**. Thus \(2^M C^{M+1}m^{-8\lfloor M/10\rfloor}\) suffices up to constants.

Finally, at every good exterior cell there is the contraction
\[
 \sum_z \left|\mathbb E_{q_i}
      [e^{i\vartheta_i}1_{\{h_i=0,\ Z_i=z\}}]\right|
 \le (1-c_1 m^{-a})\,\Pr_{q_i}(h_i=0)
 \tag{E9}
\]
for a fixed \(c_1>0\). To prove it split \(q_i=m^{-a}q_i W_i'+q_i(1-m^{-a}W_i')\) into positive parts. On the first part, after removing the defective words of \(q_iW_i'\)-mass \(o(1)\), the label is a function of \(J,e\) alone and \(h_i=0\). By (E8) the sum of absolute signed label masses of this first part is \(m^{-a}o(1)\), restoring defective terms at most twice in the triangle inequality. Its positive \(h_i=0\) mass is at least \(c m^{-a}\) by (E6)–(E7). Bound the other part absolutely. This saves at least \(c_1 m^{-a}\) in additive mass, implying (E9) since \(\Pr(h_i=0)\le1\).

## 5. Large certification neighborhoods have exponentially small mass

For the vector of actual minimal radii \(\mathbf h=(h_i)_i\), put
\[
  B(\mathbf h)=\bigcup_{i:h_i\ge1}\Omega_{i,h_i}.
\]
Uniformly for any fixed \(y\),
\[
             \mathbb P_0\{|B(\mathbf h)|>M/8\}\le C e^{-c m}.
 \tag{E10}
\]
Indeed if \(h_i=s\ge1\), some other completion preserving all free words of \(\Omega_{i,s-1}\) and all exterior letters gives a different label block. Thus some row in \(C_i\) lies in a radius-\(\delta\) comparison shell about some \(y_j\) of width at most \(C 5^{-sr/5}\), because the nearest variable not fixed by these words is at distance at least \((s-1)r+\lfloor r/5\rfloor\) from \(C_i\). Enlarge to the event on the **whole cells** in \(\Omega_{i,s}\) that at least one symbolic extension of this word has such a near-shell row, with no exterior constraints. All stationary extensions then have such a row in a shell of width \(C'5^{-sr/5}\), since they agree to radius at least \(sr-O(1)\) there. This includes the case of full cyclic coverage: read the interval starting at the left of \(C_{i-s}\) if \(M\) is odd; for \(M\) even split the cell opposite \(i\) at its middle to put the cut there. In the even case the centered agreement at a row in \(C_i\) is at least \((s-1/2)r-O(1)\), also more than sufficient. The stationary probability of this word event is at most
\[
 C(r+1)m\,5^{-(d_--1)sr/5}\le e^{-.2sr}
\]
by the same shell covering as before. Using a stationary extension avoids any need for a periodic ball estimate on scales smaller than the periodic separation.

Select a disjoint subfamily of the nontrivial \(\Omega_{i,h_i}\) by repeatedly choosing a largest remaining radius and removing all sets meeting it. Each selected interval of radius \(s\) covers together with those removed at its step at most \(6s+1\le7s\) cells, also on the circle. Therefore on the event in (E10) the selected radii have sum \(>M/56\). Apply the disjoint-interval upper bound from §4 to the enlarged word events just constructed. For a selected family of size \(j\) and radius sum \(L'\), the result is \(\le C^{j+1}e^{-.2rL'}\). Sum over the at most \(M^{2j}\) lists of \(j\) centers and radii, using \(L'\ge j\), \(L'>M/56\), and \(r\ge10^5\log m\) to absorb the entropy in half the exponential. This proves (E10).

## 6. The product contraction against an arbitrary joint label test

After normalizing by \(\mathbb P_0\), the quantity to bound at fixed \(y\) is, up to a bounded overall scalar and an exponentially small error by (E4),
\[
 \mathbb E_0\left[
 G((Z_i)_i,y)\prod_i e^{i\vartheta_i}
 \prod_i\left(1+\sum_{s=1}^Q T_{i,s}\right)\right].
\]
Condition on \(E\). Expand just the **smooth** product into choices \(s_i=0,\ldots,Q\), with \(T_{i,0}=1\). Let \(T(\mathbf s)=\bigcup_{s_i>0}\Omega_{i,s_i}\), of size at most \(3\sum_i s_i\). For the discontinuous outputs partition the configurations according to their exact vector \(\mathbf h\) of minimal certification radii. Fix one such pattern. Outside \(B(\mathbf h)\cup T(\mathbf s)\) every block has \(h_i=0\). Its event \(h_i=0\) and its label \(Z_i\) depend only on this one variable, and no other constraint, label, or correction depends on that variable on the fixed pattern. More precisely, the factor \(1_{\{h_j=h_j^{\rm specified}\}}\) and this factor times any function of \(Z_j\) depend only on \(\Omega_{j,h_j^{\rm specified}}\). The assertion follows by taking the complement of the two indicated unions.

Sum these untouched variables first in the product law, pushing their signed measures onto their own labels. The total variation norms multiply, even against a joint label test of sup norm 1. Thus (E9) gives one factor \(1-c_1m^{-a}\) for each untouched good cell, **relative to the probability of its label-radius event**. The others cost their absolute probability. Bounding every correction by (E5), the summand for these two vectors is at most
\[
  \Pr_0(\mathbf h\mid E)
  \exp\!\left[-.05r\sum_i s_i\right]
  \exp\!\left[-c_1m^{-a}
          (g_E-|B(\mathbf h)|-|T(\mathbf s)|)_+\right],
 \tag{E11}
\]
where \(g_E\) is the number of good exterior cells. The probability factor is exact: the untouched single-variable events are independent of each other and of the remaining joint radius event given \(E\). This is why the possible number of distinct certification patterns never enters the bound.

If \(g_E\ge M/2\) and \(|B(\mathbf h)|\le M/8\), the sum over \(\mathbf s\) in (E11) is at most the pattern probability times
\[
 e^{-3c_1m^{-a}M/8}
 \left(1+\sum_{s\ge1}e^{-(.05r-3c_1 m^{-a})s}\right)^M
 \le 2 e^{-3c_1m^{-a}M/8}.
\]
On the exceptional patterns or exteriors the analogous sum without the contraction is bounded by twice their probability. Sum the pattern probabilities, restore the exterior distribution, and apply (E10) and the good-cell bound in §4. Since \(M\asymp m/\log m\), this gives (E1) for every regular target. The remaining targets cost at most their true probability from §2. Negative harmonics follow by conjugation.

The dependence on the observation method is important. The proof uses that a decision about a single pair is locally constant off a thin shell, **not** any regularity of how the final decision is made from the matrix. It does not show the same loss of phase information if exact continuous pair distances themselves are revealed.
