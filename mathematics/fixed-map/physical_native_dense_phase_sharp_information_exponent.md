# Sharp exponent of what the labelled encounter array and the other root reveal

**BGS-TRACE-629**. Independently reviewed analytic source.

12 December 2026. **Independent working proof for audit**, after [physical_native_dense_phase_certified_amplification.md](physical_native_dense_phase_certified_amplification.md) (E), [physical_native_dense_phase_hidden_area_block.md](physical_native_dense_phase_hidden_area_block.md) (D), [physical_native_full_support_conditional_phase_obstruction.md](physical_native_full_support_conditional_phase_obstruction.md) (XIV), I, III–V and the repository's physical homoclinic weights. This uses actual complex sector phases. It concerns a highly informed, observation-dependent test; it is **not** a trace-scale estimate or the quantum eigenphase law.

## 1. Statement

Use the original odd \(N\to\infty\), \(m\asymp N\), fixed \(\tau=10^{-80}\), the two independent actual absolute root laws \(w\), phases \(\zeta(x)=\beta(x)/|\beta(x)|\), and the labelled matrix \(\mathcal E\) as in D. With the notation of XIV set
\[
 1/D_1\le\alpha<1/D_{1/2},\qquad \delta=m^{-\alpha+o(1)},\qquad
 t_0=t_\alpha,\quad \alpha D_{t_0}=1,\quad
 G_*=\alpha f_{t_0},\quad d=1-G_*,\quad g=1-2d=2G_*-1 .
\]
This interval includes the true \(C/\sqrt N\) radius, with or without fixed logarithmic factors. Write \(\chi_t=-p'(t)\), \(h_t=p(t)+t\chi_t\), and
\[
 I_t=P-p(t)-(t-1/2)\chi_t,\qquad
 d=\frac{2\alpha}{\chi_{t_0}} I_{t_0}>0.
 \tag{F1}
\]
Indeed \(1=\alpha+2\alpha P/\chi_{t_0}\); strict positivity is the strict pressure tangent inequality. The interval forces \(1/2<t_0\le1\), hence \(0<d<10^{-55}\) by I §1 and the variational bound \(|p(t)-(1-t)H|\le t\|\phi-H\|_\infty\). In particular \(0<g<G_*<1\).

For a target \(y\), define
\[
 \begin{split}
 R(y)&=\Pr_w\{x\text{ is the unique physical period-}m
                    \text{ root realizing }\mathcal E(x,y)\text{ at }y\},\\
 B_k(y)&=\sum_Z\left|\sum_{x:\,\mathcal E(x,y)=Z}
                          w(x)\zeta(x)^k\right|.
 \end{split}
\]
These quantities concern all rooted orbits, not just primitive ones. In particular \(R(y)\le B_k(y)\le1\). Then
\[
 \boxed{
 \mathbb E_y R(y),\quad
 \mathbb E_y B_k(y)=
   \sup_{|G|\le1}\left|\mathbb E[\zeta(x)^kG(\mathcal E,y)]\right|
       =\exp[-m^{g+o(1)}].
 }
 \tag{F2}
\]
Both \(R(y)\) and \(B_k(y)\) have the same logarithmic exponent in probability over \(y\). All statements are uniform for integers \(1\le |k|\le N/(\log m)^2\); the \(o(1)\) means that \(\log(-\log(\cdot))/\log m\to g\). The supremum formula follows by choosing the conjugate unit phase on each finite fibre. In particular
\[
 \sup_{|G|\le1}\left|\sum_{x,y}\beta(x)\overline{\beta(y)}
                                G(\mathcal E,y)\right|
       = Z_m^2\exp[-m^{g+o(1)}].
 \tag{F3}
\]
The same exponents hold on restricting to distinct primitive orbits, since the total removed normalized mass is \(O(e^{-c m})\) by I §1. For the uniqueness criterion use the original unique fibres for the lower bound and the restricted bias for the upper bound. For typical targets the same exponentially small deletion holds except on an exponentially small target set by Markov.

The exponent is **not** \(G_*\) from (XIV1). One support hit determines a whole surrounding stretch of the unknown orbit to expansivity precision. An unrecovered date therefore requires a low-density test on *each* side, giving two costs \(d\). Conversely, a local homoclinic alternative can change the physical phase by a fixed angle while hiding every altered comparison on exactly this double-cost scale. This is the reason the optimum differs from the mere probability of full row support.

## 2. Lower bound: two disjoint low-density tests are necessary for ambiguity

Let \(L_m=\log m,\ R_0=\log(1/\delta)\), and let \(T_\pm(z;R)\) be the first \(j\ge0\) with \(S_j^\pm\phi(z)\ge R\), using I orientations. Fix a very small \(\epsilon>0\). Call a center \(z\) heavy if
\(\mu(B_d(z,\delta))\ge m^{-1+\epsilon}\) under the half equilibrium \(\mu\). With target probability tending to 1, every heavy center is within \(\delta\) of some target date. Indeed take a deterministic grid of mesh \(<\delta/10\) in the metric, with \(O(\delta^{-2})\) sites. The \(\delta/2\)-ball of a grid site within \(\delta/10\) of a heavy center has \(\mu\)-mass \(\ge c m^{-1+\epsilon}\) by IV (25),(28), is contained in the desired ball, and contains a centered \(O(\log m)\) word union of at least a constant times that mass by using the inner \(\delta/4\)-ball. Apply the decimated observation bound I §4 to the absence of each such word union and sum over grid sites.

Fix a target with that property. For an arbitrary date of \(x\), recenter time there and put
\[
 u=T_-(x;R_0)-C_0,\qquad v=T_+(x;R_0)-C_0,
\]
with a fixed large integer \(C_0\). If \(x_{-u}\) is heavy then it has a supported comparison and every competing root \(x'\) with the same matrix at \(y\) has \(d(x_{-u},x'_{-u})\le2\delta\). By the first-exit proof II §3 this propagates to \(d(x_0,x'_0)<r_*/2\), using \(2\delta e^{S_u^-\phi(x)}<C5^{-C_0}\) and choosing \(C_0\) large. The same holds for a heavy \(x_v\) by backward propagation. Thus if each date has at least one such heavy center, the whole root is unique by expansivity at every integer date.

Suppose **both** centers are light. By IV (25) at \(x_{-u}\),
\[
 T_-(x_{-u};R_0)+T_+(x_{-u};R_0)
    \ge [(1-\epsilon)L_m-R_0]/P-O(1).
\]
Here \(T_+(x_{-u};R_0)=u+O(1)\) and \(T_-(x_{-u};R_0)+u=T_-(x;2R_0)+O(1)\) by the bounded overshoot, fixed \(C_0\), and \(\phi\ge\log5\). Similarly the other light center gives the same lower bound on \(T_+(x;2R_0)\). Hence, for
\[
 l=\left\lfloor\frac{(1-\alpha-2\epsilon)L_m}{P}\right\rfloor,
\]
both disjoint sums \(S_l^\pm\phi(x)\) are \(\le2R_0\) for large \(m\). Enlarge to the event \(A\) of all length-\(2l\) words on \([-l,l)\) having an extension with these properties. Each extension of such a word then satisfies the two inequalities up to \(O(1)\) by distortion. By comparing the Gibbs weights of this word under \(\nu\) at \(1/2\) and \(\nu_{t_0}\) at \(t_0\),
\[
 \nu(A)\le C\exp[-2l(P-p(t_0))+4(t_0-1/2)R_0]
                 \le m^{-2d+C\epsilon+o(1)} .
 \tag{F4}
\]
The equality in the leading exponent uses \((1-\alpha)/P=2\alpha/\chi_{t_0}\). This uses a **single** contiguous word; no independence of adjacent Birkhoff sums is needed.

Here is a short avoidance argument giving a lower bound for absence of all \(m\) shifted events under the normalized positive periodic symbolic law. Given all exterior symbols except a central \([-l,l)\) interval and a fixed bridging gap at each end, the probability of its event \(A\) is at most \(C\nu(A)\). Indeed the Gibbs ratios on the central and exterior words are uniformly bounded, and every central word can be joined to the prescribed exterior with two bounded bridges, by primitivity. More explicitly the likelihood of an exterior word with compatible central word, summed over these bridges, is comparable to the product of their two Gibbs probabilities by bounded distortion and the fixed bridge lengths. This also bounds the conditional probability after any avoidance constraints not meeting the enlarged interval.

Call shifts whose event windows meet this enlarged interval neighbors; there are \(D'=O(\log m)\) of them. Write \(p_0=C\nu(A)\), taking \(\epsilon\) so small that \(p_0D'=o(1)\). Induction on the number of conditioning events gives
\[
 \Pr(A_i\mid\text{any set of other avoidances})\le 2p_0 .
\]
Indeed condition first on the nonneighbor avoidances and use the preceding bound \(p_0\); the extra denominator from neighboring avoidances is at least \((1-2p_0)^{D'}\ge1/2\) by the induction hypothesis, omitting it if there are no neighbors. The same induction ensures positivity of the conditioning events. Multiplying the resulting complementary bounds gives probability at least \((1-2p_0)^m\ge e^{-4m p_0}\) for avoiding every \(A_i\). A zero event is simply omitted. Transfer this positive lower bound to the actual law by I (1), losing at most an exponentially small boundary mass in addition to constant factors. Thus for every fixed \(\eta>0\), by choice of small \(\epsilon\),
\[
 R(y)\ge\exp[-m^{g+\eta}]
 \tag{F5}
\]
for all these targets and all large \(m\). This proves the lower half of (F2), including its typical-target version.

## 3. Two fixed local words realize a genuine homoclinic phase change

We use the bare Markov code of D §4, in direction \(L_0=S^{-1}\), transported by \(\mathscr H\) to \(F\). There are two distinct words \(u,u'\) on \([-K,K]\) for a **fixed** \(K\), identical at both endpoints, with the following property: changing \(u\) into \(u'\) in any admissible period-\(m\) code at date 0, \(m\) large, shifts its bare root by
\[
  d_m=(S^m-I)^{-1}k_0\bmod1,\qquad k_0=(0,1).
 \tag{F6}
\]
To see this write \(P_u,P_s\) for the expanding and contracting projections of \(S\) respectively, and \(d_\infty=P_u k_0=-P_s k_0\bmod1=(1/\sqrt2,-1/2)\bmod1\). For a bare \(z\) and its translate by \(d_\infty\), the two positions at date \(j\) differ by \(O(\lambda^{-|j|})\). Choose \(z\) with both orbits off all boundaries and with identical codes for \(|j|\ge K\) for large \(K\). Such \(z\) exist: in Haar measure the probability of separation by a partition edge at a date \(j\) is \(O(\lambda^{-|j|})\) by the finite total length of straight edges. Sum over \(|j|\ge K\). The two codes cannot agree everywhere by expansivity. Their central words give \(u,u'\).

In the fixed lifts of D (D6), the difference \(w_j\) of the bare representatives along these two orbits solves
\(w_{j+1}=L_0w_j-\Delta v_j\)
with forcing supported on the changed transitions only. The forcing is fixed by the two words, because deck vectors are fixed by transitions. The difference tends to zero at both ends by the small common rectangles, and for large \(|j|\) is exactly \(L_0^j P_u k_0\) when \(j>0\) and \(-L_0^j P_s k_0\) when \(j<0\), by the small lifts. On a period-\(m\) substitution the equation has the periodic repetition of this same forcing. Its unique periodic solution is \(\sum_{q\in\mathbb Z} w_{j+qm}\), by the geometric tails and hyperbolicity. At \(j=0\) the sum modulo the lattice is
\[
 P_u k_0+\sum_{q\ge1} S^{-qm}P_u k_0
                       -\sum_{q\ge1}S^{qm}P_s k_0
     =(S^m-I)^{-1} k_0\bmod1,
\]
as asserted. This is a bijection of the two word classes at each fixed exterior. For the two physical roots \(x,x'\), every common sum of \(\phi\) over an interval of length at most \(m\) differs by \(O(1)\), by common-word distortion on the complementary dates and the fixed central length.

By **physical_dense_guarded_core_20261202.md**, “Physical inputs and uniformity” and “Localizing a physical pulse”, **exact_homoclinic_potential.md** (H1)–(H4), and **physical_homoclinic_weights.md** (W7)–(W9), there is a fixed circle-valued function \(B_0\) of physical position with a lift \(B_0(q,p)=q+\text{periodic }C^1\text{ correction}\), \(\partial_qB_0\ge1/2\), such that
\[
  \frac{\zeta(x')^k}{\zeta(x)^k}
    = e\!\left(kN[B_0(x)+c_m]\right)(1+o(1)),
 \qquad e(v)=e^{2\pi i v}.
 \tag{F7}
\]
Here \(c_m\) is a real constant independent of the word and the error is uniform for \(1\le |k|\le N/(\log m)^2\). Indeed the exact bare action difference including parity is the bare \(q\) coordinate plus \(Q_m(d_m)\) modulo one. The difference of the nonlinear corrections differs from the bilateral homoclinic series by \(O(m\theta^m)\) for some \(\theta<1\), by centered truncation and the Hölder bound in (H3)–(H4). Their sum apart from the constant is exactly \(B_0(x)\) in (W7). The subprincipal argument difference is \(O(\log N/N)\) by summing the smaller of \(O(1/N)\) and \(C5^{-(|j|-K)/2}\) in centered time, by the common symbolic exterior and E (E4). The exponential relative transverse remainder also survives taking these powers. This gives (F7) without discarding an order-one accumulated quantum argument.

## 4. Local finite tilt and its ball comparison

For the upper bound fix a sufficiently small desired error \(\eta>0\); a smaller one implies any weaker one. Choose a fixed \(t\in(t_0,1.01)\) close to \(t_0\), and then a small \(b>0\). Put
\[
 X_t=\alpha D_t>1,\qquad Y_t=\alpha f_t,\qquad
 L=\lceil(\alpha/\chi_t+b)\log m\rceil,\qquad
 T=[-2L,2L].
\]
The following strict inequalities can and will be arranged:
\[
 4(\alpha/\chi_t+b) I_t < 2d+\eta/4,\qquad
 Y_t>g-\eta/4 .
 \tag{F8}
\]
Both hold by continuity as \(t\downarrow t_0,\ b\downarrow0\), since the limiting left sides are \(2d\) and \(G_*>g\), respectively. Define the finite tilted measure on the two-sided stationary code by
\[
 W(x)=\exp\!\left[|T|(P-p(t))-(t-1/2)\Phi_T(x)\right],\qquad
 d\rho=W\,d\nu .
\]
Here and below physical sets in these integrals are pulled back under the projection. On each \(T\)-word its mass is comparable to \(\nu_t\) by Gibbs bounds, so \(\rho\) has bounded total mass above and below. Distortion of \(\log W\) on such a word is bounded. All constants are uniform in \(m\).

Write \(\rho_j\) for the physical position measure of \(x_j\) under \(\rho\), and
\[
 a_i=t\ \text{if } i\in T,\qquad a_i=1/2\ \text{otherwise}.
\]
For \(z\in\mathbb T^2\), small \(v>0\), put \(n_\pm=T_\pm(z;\log(1/v))\) and \(J=[j-n_-,j+n_+)\). Then
\[
 \rho_j(B_d(z,v))
  \asymp \exp\left[-\sum_{i\in J}
          (p(a_i)+a_i\phi(F^{i-j}z))\right].
 \tag{F9}
\]
For justification, on any specified word of a time interval \(C\) the \(\rho\)-mass is comparable to its \(\nu\)-mass times the exponential defining \(W\) restricted to \(C\cap T\), evaluated at any extension. For the upper bound split the hull of \(C\cup T\) into the \(C\)-word, possible outer tilt intervals, and a possible gap. Apply the Gibbs upper bound within each piece, tilt on the outer intervals to \(\nu_t\), and sum all unconstrained pieces. For the lower bound allow compatible outer words, fixing a bounded number of their end letters by primitivity to join them to \(C\), at a bounded Gibbs cost; short outer lengths can instead be filled by any admissible continuation. More explicitly one may remove a fixed transition length from each end of every long outer interval and sum over its remaining interior word, filling the connecting pieces of bounded length by fixed bridges. If the tilt and \(C\) are disjoint with a long gap do the same for the gap, at the half potential. If the gap is too short for joining, absorb it and a bounded prefix of the outer interval in one bridge. The number of pieces and changes of potential is bounded in all cases. These comparisons use only the ordinary Gibbs lower and upper bounds on concatenated words.

Now use the two-sided ball/tube sandwich of IV (25)–(26) at the stopping times, with \(O(1)\) endpoint changes. For the lower bound choose a word coding the center at the enlarged times. For the upper bound take the union of words whose projections meet the shortened tube. Every extension lies in a fixed slightly wider tube by the small Markov diameter, and all partial tilt sums inside those times vary by \(O(1)\) by cone distortion. Thus factor out the same restricted tilt and apply the **stationary** tube bound I (4) at the slightly wider tolerance. Choose the code sufficiently small in advance and the coarse tolerance smaller than the fixed expansivity margins. This proves (F9) without any assumption about the number of nearby symbolic cylinders in a metric ball.

In particular all \(\rho_j\) are uniformly doubling, and for \(0<s\le v\)
\[
 \rho_j(B(z,s))\le C (s/v)^{1.99}\rho_j(B(z,v)).
 \tag{F10}
\]
Indeed each additional summand in (F9) is between \(H-10^{-57}\) and \(H+10^{-57}\) by I §1 and \(1/2\le a_i\le1.01\). The added lengths in each direction are between \(\log(v/s)/(H+10^{-59})-C\) and \(\log(v/s)/(H-10^{-59})+C\). The same comparison gives a strictly positive lower bound on every fixed open ball at any \(j\), using full support and bounded total mass. A shell of width \(s\le v\) at radius \(v\) has \(\rho_j\)-mass at most \(C(s/v)^{.99}\rho_j(B(z,3v))\): cover by \(O(v/s)\) balls at scale \(Cs\) and apply (F10) at their centers and doubling. These estimates allow the tilt to stop partway through the time window of a ball.

## 5. Typical tilted words are invisible throughout the observation cell

Use the cells, free words of length \(B=\lceil1024\log m\rceil+2\lceil20\log m\rceil\), radius-zero representatives, and \(q_i\) of E §§3–4. Here recenter time at the middle of one such word and write \(x_j\) for the corresponding physical dates. In this application **only \(T\)** inside this long word is tilted, not the guards or the rest of the free word. The whole cell is contained in \(|j|\le r/2+2\), \(r=\lceil10^5\log m\rceil\).

Take a small fixed \(\kappa>0\) and call a center typical if on every subinterval \(D'\subset T\)
\[
 \left|\Phi_{D'}-|D'|\chi_t\right|\le \kappa\log m.
 \tag{F11}
\]
The complement has \(\rho\)-mass \(o(1)\), also with any smaller fixed positive tolerance. Indeed (F11) only concerns \(O((\log m)^2)\) intervals, the common-word distortion is bounded, and the \(\nu_t\) deviation bound of I §4 has exponential decay in the interval length for fixed positive fractional error. Lengths smaller than \(c\kappa\log m\) have no failure by boundedness for small fixed \(c\). Apply the \(T\)-word comparison. Below (F11) may be used with tolerance \(2\kappa\) or \(4\kappa\), fixing the original \(\kappa\) sufficiently small.

For a typical center and any fixed radius factor \(C_2>0\), uniformly \(|j|\le r/2+2,\ s=(|j|-L)_+\),
\[
 \begin{split}
 \mu(B(x_j,C_2\delta))&\le C m^{-X_t+C_3\kappa+o(1)} e^{.01s},\\
 \rho_j(B(x_j,C_2\delta))&\le C m^{-Y_t+C_3\kappa+o(1)} e^{.01s}.
 \end{split}
 \tag{F12}
\]
For \(|j|\le L\), take a centered interval with each half of length \(l_0=\lfloor\alpha\log m/\chi_t\rfloor\), entirely within \(T\). The two stopping times at radius \(C_2\delta\) differ from \(l_0\) by \(O(\kappa\log m)+o(\log m)\) by (F11) and positivity. In IV (25) and (F9) this gives the exponents \(X_t=\alpha(1+2P/\chi_t)\) and \(Y_t=2\alpha(p(t)+t\chi_t)/\chi_t\) respectively. For \(|j|=L+s>L\) shift both half intervals by \(s\) away from the test at the nearer endpoint. The change in either length-\(l_0\) sum of \(\phi\) is at most \(2s\,10^{-59}\) after subtracting the constant \(H\), even if the intervals become disjoint. In the fixed-length weight sum of (F9) it is at most \(2s\,10^{-57}\), since every term differs from \(H\) by less than \(10^{-57}\) including outside \(T\). Changing the stopping times now costs at most an additional \(10^{-55}s\) in the log bounds by the same positive-increment estimate. This proves the deliberately weaker displayed factor. Choose \(\kappa\) so small that \(C_3\kappa<\min((X_t-1)/4,\eta/16)\).

For a typical representative with the word \(u\) of §3, let \(x'\) be its substitution. Its positions satisfy, for some \(\gamma>0\),
\[
 d(x_j,x'_j)\le C\delta\,m^{-\gamma}5^{-s},
       \quad |j|=L+s,\quad 0\le s,\quad |j|\le r/2+2 .
 \tag{F13}
\]
Indeed \(S_L^\pm\phi(x)\ge \alpha\log m+(b\chi_t-\kappa)\log m-O(1)\), by (F11); take \(\kappa<b\chi_t/4\). For \(j>0\), the two words agree between \(K+1\) and \(m-K-1\). Apply the unequal-endpoint version of III (17) at \(j\) on this interval: either the long forward length gives exponential decay in \(m\), or the backward multiplier gives \(C e^{-S_j^+\phi(x)}\), since omitting the fixed central portion costs only a constant. For negative \(j\) use the opposite orientation. The extra steps beyond \(L\) give the factor \(5^{-s}\). This proves (F13), with \(\gamma>0\) chosen small and fixed, say also \(\gamma<.01\). The substituted center obeys (F11) with doubled tolerance by common-word distortion.

Call a target regular for this proof if the following sum is at most \(1/\log m\). For each target date \(l\) and each cell-relative date \(|j|\le r/2+2\), take the \(\rho\)-mass of centers typical with tolerance \(4\kappa\) for which
\[
 \begin{cases}
  d(x_j,y_l)\le 3\delta, & |j|\le L,\\
  |d(x_j,y_l)-\delta|\le 3v_s,\quad
          v_s=\delta m^{-\gamma/2}5^{-s/4}, & |j|=L+s>L.
 \end{cases}
 \tag{F14}
\]
Sum these masses over \(l,j\). The probability under \(w\) of irregular targets is \(O(\exp[-m^{g-\eta/2}])\), taking the parameters sufficiently small in the preceding strict inequalities. Here are the details. Approximate a target date by a centered cylinder of radius \(\lceil10^6\log m\rceil\) and enlarge the constants 3 to 4, so the resulting observable of that word dominates the indicated sum over \(j\) for this date. The approximation error in position is smaller than the smallest \(v_s\) by the choice of cell lengths. At any center \(y_l\), if a tested set is nonempty then a typical \(x_j\) within \(4\delta\) gives the bound in (F12) for the mass of its surrounding ball up to a fixed factor. For the outer shell gain in addition \(C(v_s/\delta)^{.99}\) by (F10). Thus the observable has sup at most
\[
 C(1+\log m)m^{-Y_t+C_3\kappa+o(1)}
       \le m^{-Y_t+\eta/8};
\]
the outer factors \(e^{.01s}5^{-.99s/4}\) are summable. Under the stationary target law its mean is at most \(C(1+\log m)m^{-X_t+C_3\kappa+o(1)}\le m^{-1-c'}\) for some \(c'>0\), by Fubini, the **first** bound of (F12) and the analogous shell estimate from IV (28). The additional radius enlargement by the target approximation changes only fixed constants. Apply the same nonnegative bounded-observable decimation and exponential Markov estimate as E §2, dividing by the displayed sup and using threshold \(1/\log m\). The exceptional probability is bounded by \(C\exp[-c\,m^{Y_t-\eta/8}/(\log m)^2]+Ce^{-c m}\), sufficient by (F8). There is no union bound over possible target configurations.


Fix such a regular target. At every exterior \(E\) of the large cells, the \(q_iW\)-mass of typical free words (tolerance \(2\kappa\)) hitting any of the tests (F14) with 3 replaced by 2 and \(|j|\le 100\log m\) is \(o(1)\) **uniformly**. Indeed \(\sum q_iW\) on any subset of compatible \(B\)-words is bounded above by a constant times its stationary \(\rho\)-mass by the first comparison in E (E6) and distortion on \(T\). The entire stationary \(B\)-cylinder is at distance \(O(5^{-400\log m})\) from the representative at these dates by common symbols, negligible against the required margins. Hence every extension has tolerance \(4\kappa\) and belongs to the corresponding event with factor 3.

For the other dates \(|j|>100\log m\) in the cell, impose the good-exterior condition of E §4 instead: the \(q_iW\)-mass of any representative with a distance to a target date in \([\delta-m^{-12},\delta+m^{-12}]\) at any such row is at most \(1/\log m\). The argument there applies unchanged because \(W\le m^{.001}\) uniformly by the bounds on \(\phi,p(t)\) and \(|T|=O(\log m)\); the half-law comparison (E6) and the stationary shell estimate are the same. With probability at least \(1-Ce^{-c m}\) under \(\mathbb P_0\) at least half the cells have good exterior. No uniform assertion given an adversarial exterior is needed for these far rows.

For a typical \(u\)-word and its substitution, outside these exceptional free words for **both** representatives, the labels in the cell are identical. Inside \([-L,L]\) neither has a comparison hit. At \(L<|j|\le100\log m\) the shell margin \(2v_s\) dominates (F13), and farther away (F13) is \(o(m^{-12})\). Furthermore both outputs have certification radius zero as in E §4: the error from changing all other free words is \(O(5^{-\lfloor r/5\rfloor})\), negligible against all the margins used. The \(q_iW\)-mass removed by applying these conditions also to the substituted word remains \(o(1)\). Indeed the substitution is one-to-one and the two \(q_i\) masses are uniformly comparable by (E6) and common-word distortion, and likewise the two \(W\)'s; the constant-length change does not cause a loss growing with \(m\).

## 6. A uniform angular loss and conclusion

The central \(u\)-cylinder of §3 contains all codings of a fixed nonempty open physical ball \(O\): use the chosen point avoiding the finite boundaries of its central word and the homeomorphism \(\mathscr H\). For all positive integers \(|k|\) in the range of (F2), the \(\rho\)-mass of centers in \(O\) satisfying
\[
           |1-e(kN[B_0(x)+c_m])|>1
 \tag{F15}
\]
is bounded below by a uniform positive constant for large \(N\). Indeed, in a smaller ball \(O'\Subset O\) take a maximal disjoint packing with balls of radius \(C/(|k|N)\) and centers in \(O'\), \(C\) a sufficiently large fixed constant. Their fixed dilates cover \(O'\). By \(\partial_q B_0\ge1/2\), the uniform \(C^1\) bound and norm equivalence, each ball contains a subball of radius \(c/(|k|N)\) where (F15) holds, uniformly in the phase constant: vary \(q\) across several full turns in the central half of the ball and take a small neighborhood of an opposite-phase point. By uniform doubling (F10), each such subball has a fixed fraction of the containing mass. The packing thus captures at least a constant times \(\rho_0(O')\), bounded below uniformly. Intersecting with the typical set (F11) preserves this lower bound up to constants. This uses **nonconcentration**, not Fourier decay of a singular Gibbs measure.

The same lower bound up to constants holds for the \(q_iW\)-mass of compatible \(B\)-word representatives satisfying the \(u\)-condition, (F11) with doubled tolerance and (F15) with right side \(3/4\), for every exterior. To see it, remove a fixed bridge length at each end of the stationary \(B\)-word, collect the resulting middle words meeting the preceding typical nonaligned set, and extend each of them by two bridges meeting the given exterior. The first comparison of E (E6) and the Gibbs lower bound for fixed-length extension show that the \(q_iW\)-mass of each chosen extension is at least a constant times the \(\rho\)-mass of its middle cylinder. The whole \(T\)-interval is deep inside each middle word; the disturbance of centered physical position is \(O(5^{-500\log m})\), negligible even after multiplication by \(|k|N\). The central symbols are unchanged. If necessary start with typical tolerance \(\kappa/2\) in this construction so both substituted representatives satisfy \(2\kappa\).

At each good exterior cell this leaves \(q_iW\)-mass \(\ge c>0\) of original words after the label exclusions of §5. Choose the fixed tolerance \(\kappa\) still smaller as necessary in all preceding estimates. For these words (F8),(F11) give
\[
             W\le m^{2d+\eta/2}.
 \tag{F16}
\]
Indeed \(\log W=|T|I_t+O(\kappa\log m)\). Thus their \(q_i\)-mass is at least \(c m^{-2d-\eta/2}\).

Pair each of these words with its substitution. Pairs are disjoint, since the two central words are distinct. Their \(q_i\) probabilities are comparable, their labels agree, and both have certification radius zero. The phase quotient of their factors \(e^{i\vartheta_i}\) differs from (F7) by \(o(1)\), uniformly: in the \(s=0\) representative the outside-cell completion is the same, and the exterior sum in (E4) has variation \(O((1+|k|N)m5^{-r/6})\) since the changed symbols are central. Consequently the two unit phases are separated by at least \(1/2\) in chord length. For \(a_1,a_2>0\) and unit phases \(z_1,z_2\), the deficit \(a_1+a_2-|a_1z_1+a_2z_2|\) is at least \(a_1a_2|z_1-z_2|^2/[2(a_1+a_2)]\), by squaring. Summing over the disjoint pairs, then bounding all other terms absolutely, proves (E9) with saving \(c m^{-2d-\eta/2}\) in place of \(c_1m^{-a}\).

The smooth expansion (E4)–(E5), certification estimate (E10), and product argument (E11) are unchanged; they use only the **untilted** positive law, the new cell contraction, and its good-exterior probability. For every regular target they yield
\[
 B_k(y)\le C\exp[-c\, m^{1-2d-\eta/2}/\log m]+C e^{-c m}.
\]
The irregular target probability of §5, combined with \(B_k(y)\le1\), now gives the upper bound \(\mathbb E_y B_k(y)\le\exp[-m^{g-\eta}]\) for all large \(m\), and also the conditional bound with target probability tending to 1. This finishes (F2)–(F3) together with (F5). Strict inequalities were used with arbitrarily small **fixed** slack at each stage; there is no assertion of a sharp prefactor or a prescribed rate for the \(o(1)\) in the exponent.
