# Angular cancellation on the entire sharp metric perfect-matching event

**BGS-TRACE-649**. Independently reviewed analytic source.

12 December 2026. **Original fixed-map signed theorem.** Inputs: I, III–V, XIV = **bgs_20261212_global_assignment_XIV.md**, E = [dense phase certified amplification](physical_native_dense_phase_certified_amplification.md), F = [dense phase sharp information exponent](physical_native_dense_phase_sharp_information_exponent.md), G = [dense phase all polynomial harmonics](physical_native_dense_phase_all_polynomial_harmonics.md), O = [dense phase occupation interaction](physical_native_dense_phase_occupation_interaction.md), and P1 = [dense phase portal protocol](physical_native_dense_phase_portal_protocol.md). The only new probabilistic input is proved in §2. This treats the **exact** metric Hall test, not any inner or outer rounding, selected class, sum with multiplicity, or radius average.

## 1. Statement

Keep the true fixed map, odd \(N\to\infty,\ m\asymp N,\ \tau=10^{-80}\), physical positive root law \(w=|\beta|/Z_m\), \(\zeta=\beta/|\beta|\), and independent \(x,y\) under \(w\). Let \(\delta=m^{-1/2+o(1)}\), in particular \(\delta=R/\sqrt N\) for **each** fixed \(R>0\). Use the actual labelled array \(E_{ij}=1_{\{d(x_i,y_j)\le\delta\}}\), \(x_i=F^ix,\ y_j=F^jy\). Let \(\mathcal M\) mean that E has a perfect matching. Put \(t_0=t_{1/2}\), \(G_*=f_{t_0}/2\) as in XIV, so \(1/2<t_0<1,\ 0<1-G_*<10^{-55}\).

For every fixed \(A>0\), uniformly in integers \(1\le |k|\le N^A\),
\[
 \boxed{\quad
 \frac{\displaystyle\sum_y w(y)
       \left|\sum_{x:\mathcal M(x,y)}w(x)\zeta(x)^k\right|}
      {\Pr(\mathcal M)}
       \le \exp[-m^{G_*-o(1)}].
       \quad} \tag{M1}
\]
In particular \(|\sum_{\mathcal M}\beta(x)\overline{\beta(y)}|/
\sum_{\mathcal M}|\beta(x)\beta(y)|\) obeys this bound. It applies also to every joint polynomial harmonic with at least one nonzero index by interchanging the lists when necessary. The proof for the first harmonic requires no high-harmonic input G.

In fact, at fixed y, let D record the maximum matching cardinality. One may even record the answers to at most \(\lfloor m^{1/20}\rfloor\) adaptive queries each asking the maximum matching cardinality after **any** specified deletions of entries of E. Each deletion mask may depend on y and the previous answers, not otherwise on x. For every fixed sufficiently small \(\varepsilon>0\), there is \(\sigma>0\) such that except on a set of targets of probability \(\le\exp[-m^{G_*+\sigma}]\),
\[
 \sum_{d\in S}
     \left|\sum_{x:D(x,y)=d}w(x)\zeta(x)^k\right|
 \le e^{-m^{G_*-\varepsilon}}\Pr_x(D\in S)
                  +e^{-m^{G_*+\sigma}}                      \tag{M2}
\]
for every subset S of answers. The exceptional set can be shared over all allowed k and all such query protocols. To deduce (M1), take one query, no deletions, \(S=\{m\}\), average in y and apply \(\Pr(\mathcal M)=\exp[-m^{G_*+o(1)}]\) from XIV. The corresponding conditional ratio bound also holds in probability over y, by XIV's conditional lower bound. Restrictions to distinct primitive orbits cost \(O(e^{-cm})\) in total normalized mass, and off an exponentially small target exception also in conditional mass, by I and Markov. Thus these conclusions persist with those restrictions.

This is a **relative** signed bound. It does not imply a raw \(o(N)\) estimate or a Floquet eigenphase law. The exponent in this upper bound is not asserted optimal. By XIV, on \(\mathcal M\) the entire array together with y determines x. The new information restriction comes solely from retaining the exact matching decision instead of the full array.

The proof assigns two bits per active orbit block. Every affected comparison row depends on one bit only; moreover its **targets** are separated by a two-color marker test. Only a sublinear number of portal targets allow communication between the colors. P1 reduces the entire matching decision to a disjoint rectangle partition. A mixed phase as small as an inverse power still cancels *relatively* on every rectangle of sufficiently high entropy, which is crucial since perfect matching is rare.

## 2. Relative weak-angle cancellation on rectangles

Let \(a,b\) be independent uniform sign vectors in subsets \(\mathcal A,\mathcal B\subset\{\pm1\}^n\), each of density \(\ge e^{-o(n)}\). Let \(0<\theta_*\le|\theta_i|\le1\), with \(\log(1/\theta_*)=o(n)\), and let \(|u|,|v|\le1\) be arbitrary. Then
\[
 \left|\mathbb E_{\mathcal A,\mathcal B}
         u(a)v(b)\exp(i\textstyle\sum_i\theta_i a_i b_i)\right|
       \le e^{-cn\theta_*^2}. \tag{M3}
\]
All constants are absolute when the two log density losses and \(\log(1/\theta_*)\) are below a sufficiently small absolute multiple of n.

Take \(p=\lceil\theta_*^{-2}\rceil\). Raise the left side to \(2p\), use Jensen over a, enlarge its measure to the full sign cube at the inverse density cost, then expand the moment in \(2p\) independent \(\mathcal B\)-rows \(b^j\). The uniform a-average factors. Taking absolute values **after** this average gives the upper bound
\[
 \frac{2^n}{|\mathcal A|}\ \mathbb E\prod_{i=1}^n
       \left|\cos\left(\theta_i\sum_{j=1}^{2p}\epsilon_j b^j_i\right)\right|,
       \qquad \epsilon_1=\cdots=\epsilon_p=1,\quad
               \epsilon_{p+1}=\cdots=\epsilon_{2p}=-1 .
\]
For one row, reveal the coordinates successively and call a step bad if its conditional probability q of the plus sign is outside \([1/4,3/4]\). Write \(L_i=\sqrt{2^{-i}/\Pr(\text{observed prefix of length }i)}\). Then
\[
 \mathbb E(L_i\mid\text{past})
     = L_{i-1}(\sqrt q+\sqrt{1-q})/\sqrt2 .
\]
The multiplier is \(\le1\), and \(\le e^{-c_0}\) at a bad step for an absolute \(c_0>0\). Thus \(L_i e^{c_0\,\#\mathrm{bad\ steps\ through}\ i}\) is a supermartingale. Since \(L_n=\sqrt{|\mathcal B|/2^n}\), the probability of more than \(n/8\) bad steps in any row is \(\le 2p e^{-c_0 n/8+o(n)}=e^{-\Omega(n)}\).

Now reveal all rows column by column. Call a column good if at least p rows have nonbad conditional probabilities there; this is predictable. Unless the preceding exception occurs, at least \(3n/4\) columns are good. Within a column the rows are conditionally independent. For a nonbad sign,
\[
 |\mathbb E(e^{2i\theta_i\epsilon_j b_i^j}\mid\text{past})|^2
      =1-4q(1-q)\sin^2(2\theta_i)\le e^{-c_1\theta_*^2}.
\]
Consequently on a good column the conditional mean square of the cosine is at most \((1+e^{-c_1p\theta_*^2/2})/2<1-c_2\). The conditional first absolute moment is at most \(e^{-c_3}\). Multiplying the successive partial products by \(e^{c_3\,\#\mathrm{good\ columns}}\) gives another nonnegative supermartingale. Thus their full product has expectation \(\le e^{-3c_3 n/4}+e^{-\Omega(n)}\), with no conditioning on future goodness. This absorbs \(2^n/|\mathcal A|\). Taking the \(2p\)-th root proves (M3). In particular **the log density losses need only be \(o(n)\), not \(o(n\theta_*^2)\)**.

## 3. A single midpoint tilt and the far-side margin

Set \(L=\log m,\ d_*=1-G_*\). Choose \(0<\xi<\min(.01,\varepsilon/20)\), \(\gamma=\xi/8\). Choose \(t\in(1/2,t_0)\) sufficiently close to \(t_0\). Put
\[
 X=\tfrac12+P/\chi_t,\qquad Y=h_t/\chi_t,\qquad
 c_t=X-Y=I_t/\chi_t,\qquad \lambda_0=d_*-c_t .
\]
We require \(1-X<\gamma/10\) and \(G_*-Y<\gamma/10\). We have \(0<c_t<d_*,\ \lambda_0>0\): \(I_t=P-p(t)-(t-1/2)\chi_t\) increases strictly from zero and \(\chi_t\) decreases strictly by strict pressure curvature (or strict tangent inequalities). The limiting value of \(c_t\) is \(d_*\) by F1. **Only one** interval of length \(L/\chi_t+O(1)\) will be tilted.

In each free word, center time at 0 and put
\[
 l=\lfloor L/(2\chi_t)\rfloor,\quad T=[-l,l),\qquad
 M_0=l+\left\lceil(\log |k|+\xi L)/(2\chi)\right\rceil ,
 \qquad \chi=\chi_{1/2}.
\]
Use the finite tilt
\[
 W=\exp\{2l(P-p(t))-(t-1/2)\Phi_T\},\qquad
 \rho=W\nu
\]
of F §§4–5, where \(\nu\) is the stationary half-potential law and \(\Phi\) sums \(\phi\). A center is typical if all subintervals of \([-D_0,D_0]\), \(D_0=\lceil100(A+1)L\rceil\), have \(\phi\)-sum within \(\kappa L\) of the sum of the means \(\chi_t\) on T and \(\chi\) elsewhere. Here \(\kappa>0\) is fixed sufficiently small, in particular \(\kappa\ll\min(\gamma,\lambda_0)\); we allow fixed factors \(2,4,8\) in this tolerance. The \(\rho\)-mass of atypical centers is \(O(m^{-c_\kappa})\), also for any fixed smaller tolerance. Indeed split at the two ends of T; on each piece use the fixed relative deviation estimate of I §4 and F §4's Gibbs upper bound on a specified word, with its own potential. For lengths \(<c\kappa L\) the deviation is impossible by boundedness. The union over \(O_A(L^2)\) intervals preserves a power saving.

On a typical word \(W=m^{c_t+O(\kappa)+o(1)}\). For \(|j|\le D_0\) and any fixed C, for its position \(x_j\) we have
\[
 \mu(B(x_j,C\delta))\le C' m^{-X+O(\kappa)+o(1)}e^{.01|j|},
 \qquad
 \rho_j(B(x_j,C\delta))\le C' m^{-Y+O(\kappa)+o(1)}e^{.01|j|}.
 \tag{M4}
\]
Here \(\mu\) is the half-potential physical measure and \(\rho_j\) projects \(\rho\) at j. At zero the two expansion stopping times at radius \(C\delta\) both equal \(l+O(\kappa L)+o(L)\). Apply IV (25) and F9. At other j the shifted length-l intervals change their expansion sums by at most \(2|j|10^{-59}\) after subtracting the constant H. The weight sums of F9 change by at most \(2|j|10^{-57}\) per half before correcting the lengths, using the uniform closeness of both local potentials to H in F §5. Adjust the stopping times using positive increments \(>\log5\). This gives (M4), just as in F12 but with **no central plateau**. F10's shell gain \(C(w/\delta)^{.99}\) holds for \(\rho_j\), and the same gain for \(\mu\) by IV (28).

For all \(|j|\le D_0\) put
\[
                         v_j=\delta m^{-\gamma}5^{-|j|/4}.
\]
We claim that except on a target set of probability \(\le e^{-m^{G_*+\sigma_1}}\) for some \(\sigma_1>0\),
\[
  \sum_{r\bmod m}\sum_{|j|\le D_0}
       \rho\{x:\ x\text{ typical at tolerance }8\kappa,\
                    |d(x_j,y_r)-\delta|\le 3v_j\}
                \le m^{-\gamma/4}.                           \tag{M5}
\]
Indeed enlarge 3 to 4 and use the radius-\(\lceil10^6(A+1)L\rceil\) target word at r to give an upper observable, as in F14. More explicitly, use any representative of that word at width \(4v_j\); the resulting observable is itself bounded by the same sum at width \(5v_j\) about every true extension. If its j-term is nonempty a typical \(x_j\) lies nearby. By (M4) and the shell gain, the observable has sup
\[
 \le C m^{-Y+O(\kappa)+o(1)-.99\gamma}
       \sum_j e^{.01|j|}5^{-.99|j|/4}\le m^{-G_*-3\gamma/4}.
\]
Its mean in the stationary half law of the target is at most \(m^{-1-3\gamma/4}\) by Fubini using the \(\mu\) bound instead. For completeness, assign the m word windows to \(O_A(L)\) classes of disjoint cyclic intervals, by greedy coloring of their overlap graph. Divide the observable by \(m^{-G_*-3\gamma/4}\) to put it in \([0,1]\). On any one class its exponential sum moment is at most a constant times \(\exp(Cm^{G_*})\): expand \(\prod_i(1+(e^{z_i}-1))\), bound \(e^{z_i}-1\le 2z_i\), and apply E §4's positive disjoint-word comparison to each subfamily, by summing over its word values. Exceeding the threshold in (M5) requires a scaled class sum at least \(c_A m^{G_*+\gamma/2}/L\). Exponential Markov proves (M5), with the usual \(O(e^{-cm})\) coding exception. Here \(G_*+3\gamma/4<1\) is not needed: if even \(G_*+\gamma/2>1\), the deterministic sup alone already implies the claim. In either case take \(\sigma_1<\min(\gamma/4,d_*/2)\).

Use the \(u,u'\) homoclinic substitution of F §3 at dates \(-M_0,M_0\) as the early and late bits of O §2. On a typical starting word carrying u at both slots, all four versions are typical with a doubled tolerance: on each unchanged piece common-word distortion costs \(O(1)\). The two half expansion sums between the centers obey
\[
   S_{[-M_0,0)}\phi,\ S_{[0,M_0)}\phi
       =\tfrac12(\log(|k|N)+\xi L)+O(\kappa L+1).
\]
The estimates O4–O5 and their proof therefore give for the mixed ratio of the four actual \(\zeta^k\) phases a principal argument \(\omega\) with
\[
                         m^{-2\xi}\le|\omega|\le m^{-\xi/2}.
 \tag{M6}
\]
In detail the early substitution in the two late backgrounds has main difference of size \(\asymp |k|N\exp(-S_{[-M_0,M_0)}\phi)=m^{-\xi+O(\kappa)+o(1)}\) by O4, with a genuine lower bound along the unstable plaque. This is a short lift and gives no wrapping. The additional G11 angle is \(O(N^{-2+(A+1)\sigma'})\) with \(\sigma'<1/(A+1)\) by G10; for a fixed k use the \(O_k(L/N)\) error of F7 instead. These are negligible. This argument applies on the representative completion of any cell.

On every date \(-D_0\le j\le0\), the late bit moves either early background by at most
\[
                C\delta m^{-\xi/2+O(\kappa)+o(1)}5^{-|j|}
                         = o(v_j).
\]
For \(0\le j\le D_0\) the same holds for the early bit. Use III (17) on the common complement of the changed slot exactly as in O7, now retaining the additional \(|j|\) iterates beyond the half interval. For \(|j|\le\xi L/20\) **both** bits individually move their respective backgrounds by \(o(v_j)\), since moving inward by \(|j|\) costs at most \(6^{|j|}\), and \((\log6+\log5/4)/20<1/8\). Outside \([-D_0,D_0]\) in the cell either effect is \(o(m^{-12})\) by the long common complement. The long opposite arc in all these comparisons has length \(m-O_A(L)\). Thus if the widths \(2v_j\) avoid all walls on the four representatives, every row here is insensitive to at least one bit, and in the central gap it is insensitive to both.

## 4. One public marker and many Cartesian bit pairs

For each fixed y, choose
\[
       R_L=L^{-10},\qquad W_0=\lfloor \xi L/1000\rfloor .
\]
Color a point z red if \(d(F^j z,a)<R_L\) for at least one \(|j|\le W_0\), and blue otherwise. Choose the marker center a so that at most \(m^{.6}\) target dates are **portals**, meaning
\[
      |d(F^j y_i,a)-R_L|\le10\delta\,6^{W_0}
                      \quad\text{for some } |j|\le W_0 .
\]
Indeed, integrating the count over normalized area in a gives at most \(C m(2W_0+1)R_L\delta 6^{W_0}\le m^{.55}\) for large m. Such a center therefore exists for **every** y. All marker data are fixed before x. Any two nonportal targets within \(2\delta\) have the same color, by the Lipschitz bound \(6^{W_0}\) in both time directions. In particular every fixed row of E sees nonportal targets of at most one color.

We use the word representatives, conditional laws \(q_i\), local angles \(\vartheta_i\), halo and certification radii \(h_i\) of E §§3–4, at free-word and cell lengths
\[
         B=\lceil2000(A+1)L\rceil,\qquad r=\lceil10^5(A+1)L\rceil
\]
as in G §6. Use \(M=\lfloor m/r\rfloor\) cells of lengths \(r,r+1\). We refer to the exterior as all symbols outside the M free words. At each fixed exterior the positive product law \(\mathbb P_0\) of E has conditional probabilities \(\bigotimes_i q_i\). Each \(q_i\) is uniformly comparable to \(\nu\) on compatible B-words by E6. On the tilted scale \(q_iW\) the corresponding comparison is to \(\rho\), using bounded distortion on T and evaluating W in the representative. Only this comparison is tilted; no modification of the actual weights is made.

We show at a good exterior cell how to select disjoint quartets of admissible fillings. The early slot and the late slot described in §3 start as u. Require the following additional marker tests on all four variants:
* for every \(-D_0\le j<-\xi L/20\), some date within \(W_0\) of j visits \(B(a,R_L/2)\);
* for every \(\xi L/20<j\le D_0\), **no** date within \(W_0\) of j visits \(B(a,2R_L)\).

These requirements have total \(q_iW\)-mass at least \(L^{-C_0}\) for a fixed \(C_0\) (on the starting words). Here are details to rule out any independence assumption. Choose a list of \(O_A(1/\xi)\) dates whose \(W_0\)-neighborhoods cover the early interval, separated from one another and the two pulse slots by \(\ge W_0/20\), and none closer to zero than \(\xi L/20-W_0\). For instance take an integer mesh of step \(\lfloor W_0/3\rfloor\) starting at \(-D_0\) up to the early endpoint, discarding any mesh date within \(W_0/10\) of a slot; a deleted date is covered by its neighbors even at an endpoint. At each listed date prescribe a centered word of radius \(\lceil20\log L\rceil\) coding a, so every extension hits \(B(a,R_L/2)\) there. These words do not change with the pulse slots. The probability of all these prescriptions and the two u slots is \(\ge L^{-C_0'}\) by the Gibbs bounds for a bounded number of intervals with fixed bridge lengths. More explicitly, even a prescribed word crossing an endpoint of T has the two fixed-potential factors on its pieces, with total lower bound \(e^{-C\,\mathrm{length}}\); sum each long intervening free gap with fixed bounded bridges at its ends, as in F9. A potential switch inside a gap leaves the same argument after splitting the gap and bridging, absorbing any bounded leftover length. The exterior endpoint states of B can be included in this lower bound by the same bounded bridges since all prescriptions are far inside.

For the late nonvisit condition, a visit at any one tested date is contained in a word event of radius \(\lceil20\log L\rceil\) all of whose extensions hit \(B(a,3R_L)\). These words are disjoint from the early markers and far from the ends of B. At cost a constant one may drop the two fixed-length slot conditions in this upper bound. The Gibbs upper splitting just used, and the matching lower cost for the other prescriptions, bound the conditional probability by \(C\rho_j(B(a,3R_L))\le C' R_L^{1.99}\) by F10. This applies to each of the four variants: the fixed slot edits are injective and alter the weights by bounded factors. A union over \(O_A(L)\) dates therefore costs \(o(1)\) **relatively**. This proves the marker assertion.

Next restrict to typical words and impose on every representative the absence of shells of widths \(2v_j\) for \(|j|\le D_0\). The losses in \(q_iW\)-mass are \(O(m^{-c})\) for y satisfying (M5), hence negligible compared with the marker mass. Indeed use §3 for atypicality, and compare the representative to the whole B-cylinder at the tested dates: the error is at most \(C5^{-890(A+1)L}=o(\min_{|j|\le D_0}v_j)\). The substitutions are injective with bounded weight ratios; the enlarged typical tolerance in (M5) suffices by common-word distortion.

Finally call an exterior good at i if the \(q_iW\)-mass of representative words with any distance to a target within \(m^{-12}\) of the wall on any row of the cell outside \([-D_0,D_0]\) is \(\le m^{-1}\). The stationary probability of a bad exterior at a prescribed cell is at most \(m^{-8}\): as in E §4, condition on the fixed cell and halo letters, compare the filling to \(q_i\), use \(W\le m^{.001}\) by F §5, and enlarge the shell by two for a true stationary extension. The union over at most \((r+1)m\) tests costs \(C(r+1)m(m^{-12})^{d_--1}\), \(d_->1.999\), before multiplying by \(m^{1+.001}\) for the weight and Markov. Fewer than \(M/2\) good exterior cells have \(\mathbb P_0\)-probability \(O(e^{-cm})\) by E §4's disjoint-cell extraction. At a good cell exclude this last defect for all four variants by bounded weight comparisons.

Consequently at every good cell the retained starting words have \(q_i\)-mass at least \(m^{-c_t-\lambda_0/8}\) for large m, using the typical bound on W and a sufficiently small \(\kappa\). The four versions of each starting word constitute a quartet, disjoint from the others since resetting both slots to u recovers the starting word. Their \(q_i\) weights are mutually comparable. Each variant has \(h_i=0\) since \(5^{-\lfloor r/5\rfloor}\) is smaller than all required shell margins. In particular the representative array on the cell is the true array independently of all other free words. By §3 each row of a quartet is either:
1. independent of both bits;
2. dependent only on the early bit, with all possible nonportal neighbors red;
3. dependent only on the late bit, with all possible nonportal neighbors blue.

Indeed all central-gap and exterior rows are fixed, and the markers ensure the asserted colors by the \(6^{W_0}\) bound and \(R_L\gg \delta 6^{W_0}\). For the local phase \(e^{i\vartheta_i}\) its four-value mixed ratio still satisfies (M6), allowing a fixed factor 2 on either side. The difference from the full periodic ratio is negligible by E4 since the two slots are deep inside the cell and the representative's complementary word is unchanged. Thus, when the two bits are written as signs \(a_i,b_i\), the local phase factors exactly as
\[
               u_i(a_i)v_i(b_i)e^{i\theta_i a_i b_i},
           \qquad m^{-2\xi}/8\le|\theta_i|\le 1,            \tag{M7}
\]
by taking \(\theta_i\) to be a quarter of the principal mixed argument. The remaining two-by-two unit matrix has mixed ratio one and hence rank one.

## 5. Exact disjoint partition and summation

Let \(n_0=\lfloor m^{G_*+\lambda_0/2}\rfloor\). Use the exact local-product expansion E4–E5:
\[
 e^{S_m f_k}
    =\prod_i e^{L_{i,0}}\prod_i(1+\textstyle\sum_{s\ge1}T_{i,s}),
 \qquad
 |T_{i,s}|\le e^{-.05sr},
\]
where \(T_{i,s}\) is supported on the variables in the cell neighborhood \(\Omega_{i,s}\), of size \(\le3s\), at fixed exterior. The positive \(\mathbb P_0\) associated with the real parts of \(L_{i,0}\) compares pointwise within a factor 2 to the true normalized symbolic law, including the ratio of normalizers, by E §3. Passing between rooted and symbolic periodic sums for bounded marks costs \(O(e^{-cm})\), including the common-phase and exponentially small sector error of E4. We do not use a polynomial absolute error in any signed step.

At each good cell peel from \(q_i\), for each quartet, a uniform four-point component of total weight four times the smallest of its masses. Split the remainder into singletons. At nongood cells split into singletons only. This is a positive mixture; it makes no independence assertion inside the original \(q_i\). Given the exterior, draw mixture indices independently in all cells. A chosen quartet supplies two **independent fair bits**. Conditional on at least \(M/2\) good cells, the mean number of chosen quartets is \(\ge c M m^{-c_t-\lambda_0/8}\gg n_0\). By the elementary independent Bernoulli lower-tail estimate the probability of fewer than \(4n_0\) such choices is \(O(e^{-c n_0})\).

For the actual certification radii of E §4, put
\[
               \mathcal U=\bigcup_{i:h_i>0}\Omega_{i,h_i}.
\]
E §5's argument gives
\[
                       \mathbb P_0(|\mathcal U|>n_0)
                                     \le C e^{-c r n_0}. \tag{M8}
\]
Indeed disjointly extract a subfamily with radius sum \(>n_0/7\) by the same largest-first rule; use stationary probabilities \(\le e^{-.2sr}\) of the enlarged shell events and sum the lists at cost \(M^{2j}\) for j selected intervals, absorbed by \(r\gg\log M\). The even-circle cut convention is unchanged. Now fix the mixture indices and the entire pattern of radii, and reveal the bits of all chosen quartets in \(\mathcal U\). Every unrevealed bit remains independent and fair: a chosen quartet has \(h_i=0\) for every variant; at singleton cells the zero-radius test is fixed by that word and the exterior; and each positive-radius condition \(h_i=s\) depends only on \(\Omega_{i,s}\). The array at all positive-radius cells is fixed. This is a **partition**, not a union estimate over possible patterns.

For a term of the smooth expansion, reveal in addition all bits on its correction neighborhoods. The sum of uniform absolute coefficient bounds over the expansion is
\[
                     \prod_i(1+\sum_{s\ge1} e^{-.05sr})\le2.
\]
The part with union of correction neighborhoods \(>n_0\) costs \(O(e^{-c r n_0})\) by retaining half of each exponent, since then the sum of their radii exceeds \(n_0/3\). Thus for every remaining term, after excluding the preceding exceptional events, at least \(n_0\) chosen quartets are unrevealed. Denote their number by n. The corrections and all nonactive phases are fixed. The two sign vectors of (M7) are independent and uniform on the whole product.

On this product assign each early-dependent row to the first party, each late-dependent row to the second. Each fixed row is assigned by the color of its nonportal neighbors, arbitrarily if it has none. All these assignments can be fixed using the table of possible rows, before either sign vector is known. Every nonportal right vertex is assigned by its known color, and all portals were public from y alone. Hence P1 applies to the **actual** bipartite graph. Any subsequent deletion mask preserves these assignments. By P1, including the adaptive case, at most \(O(m^{.95}\log m)\) bits suffice; the complete transcript gives disjoint rectangles of signs with a fixed answer D. This argument does not charge for public data depending on unrevealed signs: there is none. In particular one is not conditioning on an existentially chosen successful matching.

Discard the transcript rectangles with density below \(\exp[-m^{G_*+\lambda_0/4}]\). Their total probability at this conditioning is at most
\[
        \exp[O(m^{.95}\log m)-m^{G_*+\lambda_0/4}],
\]
since \(G_*>.99\). In every remaining rectangle **each side** has density at least this cutoff on its own sign cube, hence \(\ge e^{-o(n)}\). Apply (M3) and (M7). Against any bounded mark of D supported on \(D\in S\), with modulus at most one, the conditional signed expectation on those rectangles is at most
\[
                 e^{-c n_0 m^{-4\xi}}\,
                      \Pr(D\in S\mid\text{fixed data})
\]
times the uniform bound for the smooth term. Sum first over the disjoint rectangles, then integrate the conditioning, including the pattern, mixture and exterior variables. No inverse probability of a rare answer is paid. For each smooth term the positive probability used here is under the same \(\mathbb P_0\). Summing the terms thus costs at most twice \(\mathbb P_0(D\in S)\) in this main bound. Exceptional terms are charged absolutely by their preceding probability bounds. The pointwise positive and normalizer comparisons transfer back to \(w\), with the exponentially small coding cost. Taking the supremum over the marks gives exactly the left side of (M2), by finite duality. Since \(4\xi<\varepsilon/2\), this proves (M2) for any sufficiently small \(\sigma<\min(\sigma_1,\lambda_0/8)\), after adjusting constants.

No boundary of the hard metric test was moved in the definition of D. The margins were required only to produce the independent bit pairs; **all** remaining rows, including any exact ties, were kept by the certification partition. The argument also explains why the full array is different: sending every affected row across the two-color split would no longer have a sublinear transcript on the free bits.
