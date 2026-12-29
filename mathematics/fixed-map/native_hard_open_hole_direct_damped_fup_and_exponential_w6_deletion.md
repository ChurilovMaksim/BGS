# Direct damped one-body FUP: polynomial loss per logarithmic block and exponential literal hard W6 cancellation

Use the original physical \(F=C_\tau L\), \(\tau=10^{-80}\), odd finite \(N\), physical \(U_N\), actual W6 geometric full-period root coefficients \(\beta_{N,m}(x)\), and a fixed proper compact locally maximal invariant set \(\Lambda=\bigcap_{j\in\mathbb Z}F^j V\) with open isolating \(V\). Shrink V as in the audited hard deletion source dcc7c4d0, ensuring fixed nonempty open interior of \(V^c\). Use its real smooth cutoff \(b\in[0,1]\), equal one on a fixed neighborhood of \(\Lambda\) and supported compactly inside V, and *the same exact heat-majority analytic plateau* \(f_N\) from its §2. Thus \(0\le f_N\le1\) and for fixed constants \(c,C>0\),
\[
 \sup_{x\in\Lambda}|1-f_N(x)|+\sup_{x\in V^c}|f_N(x)|\le C e^{-cN(\log N)^2},\qquad
 \sum_k(1+|k|)^d e^{C_*\sqrt h|k|}|\widehat f_N(k)|\le C_{d,C_*}(\log N)^{C_{d,C_*}}
                                                                            \tag{1}
\]
for every fixed \(d,C_*\), \(h=(2\pi N)^{-1}\). No change of the hard root selection is made.

**Theorem.** For every fixed \(B>0\) there are constants \(C,c,\xi>0\), independent of N, m, and deck character, such that for every integer \(1\le m\le BN\),
\[
 \sup_{\psi\ {\rm deck\ character}}
 \left|\sum_{x\in\operatorname{Fix}F^m\cap\Lambda}\beta_{N,m}(x)\psi(x)\right|
 \le C N^{1+\xi} e^{-c m}+C_B e^{-cN(\log N)^2}.                              \tag{2}
\]
In particular on every fixed positive proportional corridor \(AN\le m\le BN\), it is \(O_{A,B}(N e^{-c' m})\): **true exponential in the physical clock**, rather than \(\exp[-cm/(\log N)^3]\). If \(p_m^\Lambda\) denotes the uncharactered hard subtotal and \(p_m=\operatorname{Tr}U_N^m\), then the genuine full signed pair contribution with either shore belonging to \(\Lambda\) is
\[
  N^{-2}\sum_{AN\le m\le BN} w_m
       \big(|p_m|^2-|p_m-p_m^\Lambda|^2\big)=O_{A,B}(N e^{-c''N})
                                                                            \tag{3}
\]
for any bounded weights. Proper repeats are included, not deleted. The constants depend on the fixed set and its margins. Neither arbitrary moving holes nor nonseparable hard pair relations nor the complete remaining unmarked value is asserted.

The advance is a **direct strongly damped physical guiding product**: for any chronological bounded-digit phases \(p_t\) of TRACE1521 §5 there are fixed \(\beta_0,C_0>0\), \(L_h=\lceil C_0\log(1/h)\rceil\), so every \(2L_h\)-step product of the actual guiding steps \(Y_tU_N\), \(Y_t=\operatorname{Op}_N(p_t f_N)\), obeys
\[
                         \|(Y_{2L_h}U_N)\cdots(Y_1U_N)\|
                                  \le C h^{\beta_0}.                          \tag{4}
\]
This is not obtained by summing undamped observations or their \(1-c/\log^2N\) energy telescope. It uses the two **different** positive/negative half-word images, actual stopped localization of the already damped reference packets, and their common-chart Fourier restriction. No product of unnormalized damped packets is asserted to be a Bessel frame. The final Volterra argument explicitly retains the polynomial cost of an incomplete logarithmic block.

Inputs beyond dcc7c4d0 are TRACE1430's actual one-body squeezed propagation, the coarse common-chart reconstruction and frame of TRACE1431, and the same one-dimensional relaxed-scale FUP of Dyatlov–Jin–Nonnenmacher, arXiv:1906.08923v2, Proposition 2.10 and Lemma 2.11, printed pp.31–32, already used in dcc7c4d0. The exact W6 ratio is the previously audited aba15889 §3. All estimates below concern the actual physical matrices and actual corrected packet transfer.

## 1. True damped propagation and killing an escaped initial frame column

Fix the nested physical balls in a nonempty open hole in the interior of \(V^c\), the actual macroscopic leaf-hole horizon \(J_0\ge1\), the variable geometric stop \(K_{\rm geo} h^{-\sigma}\) and actual frame stop \(K_{\rm big} h^{-\sigma}\) of dcc7c4d0 §§1.1–1.2. The constants are fixed by the actual open region. The genuine unstable/stable stopped coordinate sets on every common compact local axis chart are porous at every scale \([h^\sigma,c_0]\), for any fixed \(1/2<\sigma\) sufficiently close to \(1/2\): this uses bare irrational-line uniform macroscopic hitting, real-leaf distortion, and each other point's own stop in that source. No classical finite hitting assumption for whole orbits is made.

Use its same exponent margins
\[
 \tfrac12<A_1<A_0<\sigma<a_s-\kappa-\mu,\quad
 a_s<2/3,\quad p=1-a_s,\quad p-\kappa>\mu,\quad
 q< p-\kappa,\quad q(1+b_0)>A_0,\quad qb_0>2a_s-1,\quad3p-1-\kappa>0
\]
with \(0<\kappa<\min(p,1/4)\). Here \(b_0>0\) is the uniform fixed tangent and log multiplier Hölder exponent. Choose \(L=L_h\) larger by at least two dates than every actual forward or inverse stop plus \(J_0\). Such \(L=O(\log(1/h))\) exists by uniform hyperbolicity. Use the actual coarse frames: cells C of diameter \(h^q\), bounded-overlap enlarged cells \(C^{(2)}\), normalized squeezed reference Weyl translates \(p_{C,x}^\pm\) at mesh centers within \(C^{(2)}\), and effects \(E_C^\pm=N^{-1}\sum_{x\in C^{(2)}}|p_{C,x}^\pm\rangle\langle p_{C,x}^\pm|\). Each is a positive contraction; the full frame banks are bounded above/below independently of N by TRACE1430; total weights \(O(N)\) per shore. Forward narrow width \(h^{a_s}\) is unstable, backward narrow width \(h^{a_s}\) stable. The ordinary isotropic AW partition \(A_C=\mathcal A_N(\omega_C)\) has positive effects summing exactly to I.

Define true damped steps \(M_t=Y_t U_N\), not their unitary polar replacements. They are uniformly near contractions:
\[
                    \|M_t\|\le1+C h(\log N)^C.                                 \tag{5}
\]
Indeed dcc7c4d0 §3 compared them to the positive AW damping \(D_N=\mathcal A_N(f_N)\) times the unitary polar-digit step with \(O(h\log^C N)\) norm error, using (1) and the true Weyl products. This applies also to their adjoints; any \(O(\log N)\)-step product has bounded norm \(1+o(1)\).

We need the following stronger use of the squeezed stopped localization, including actual damping at earlier dates. An arbitrary forward prefix of \(M_t\), or inverse prefix of \(M_t^*=U_N^*Y_t^*\), applied to the appropriate initial reference packet, is localized to every requested power of h in the same shrinking moving physical rectangles through every allowable stop date. The result is a support statement (not a lower bound on packet norm). To verify it, in the fixed-time actual chart equation (*) of TRACE1430 compose the extra local operator \(Y_t\) at the **output** of the physical map. Its canonical relation is diagonal since it is an ordinary physical pseudodifferential scalar operator. The chart symbol and each of its fixed derivative orders have at most polylogarithmic norms, by (1), the common analytic digit family and fixed smooth chart derivatives. The fixed-time FIO quotient and Weyl chart composition can be taken to any fixed requested order, with polylogarithmic constants for each such order. This follows by the same finite phase/product Taylor expansion and integrations by parts as (*) and its ordinary order-zero quotient: each remainder uses only finitely many symbol derivatives. The real canonical graph remains the actual one-step state map. At date j its conjugation by the anisotropic dilation \(P_j\) from TRACE1430 has bounded sup norm (principal symbol is \(p_t f_N\) with modulus ≤1) and every fixed derivative order polylogarithmic, since both physical widths shrink; any lower-order symbol terms have positive powers of h or the effective parameter. The effective Planck parameter is the same \(h^{2\kappa}\). In this chart, the ordinary semiclassical Calderón–Vaillancourt bound uses derivative factors \(h^{\kappa|\alpha|}\) (equivalently dilate to unit parameter), so the rescaled compact local pseudodifferential factors have **uniform** norm: every positive derivative's polylogarithmic loss is suppressed by that power, and the zeroth sup norm is uniformly bounded. This avoids multiplying a polylogarithmic norm at every date. The previously fixed local quotient, model nonlinear unitary and chart cutoffs are also uniformly bounded as in TRACE1430. Thus the local plane profiles have norm at most \(C^L\), a fixed power of h^{-1}. The nested cutoff proof of (**) still gives bounds \(O_P(h^{2\kappa P}(\log(1/h))^{C_P})\) off the rescaled graph for arbitrary fixed P, including the additional pseudodifferential factors and their polylogarithmic derivatives. Increasing P beats the polynomial profile, finite-comb scaling and logarithmic date count. The initial reference-frame chart transition is exactly the same as in TRACE1430, with its tangent error \(O(h^{qb_0-|2a_s-1|})\) and nonlinear error \(O(h^{3p-1-\kappa})\). Thus the induction and actual finite product telescoping give arbitrary-power support for the true damped prefix, not merely for an unphysical unitary comparison. For the inverse prefix, \(Y_t^*\) acts **before** \(U_N^*\) at its current physical center; its scalar symbol is \(\overline{p_t} f_N\) (ordinary exact Weyl adjoint). The same diagonal support and the inverse moving chart proof give the corresponding backward localized prefix. No arbitrary-order approximation by a unitary polar factor was used here.

At a center in the buffered observing ball, the actual mark \(Y_t\) or \(Y_t^*\) kills the appropriately localized incoming packet to arbitrary powers. For clarity the small sup norm of f_N in this region suffices with the proven higher derivative bounds. Choose a fixed cutoff c supported compactly within \(V^c\) and equal one on a fixed neighborhood of that observing ball. The scalar \(\|c f_N\|_\infty\le C e^{-c'N(\log N)^2}\), while its every fixed derivative norm is polylogarithmic by (1). For each desired weighted Fourier degree r, split \(\sum|\widehat{c f_N}(k)|(1+|k|)^r\) at \(|k|=h^{-1}\). Below it the sup bound dominates every polynomial count; above it integrate by parts sufficiently many fixed orders to obtain an arbitrary power. The same holds after multiplication by the uniformly analytic phase digit, so \(\operatorname{Op}_N(c p_t f_N)=O_P(h^P)\) in norm for every P by absolute ordinary Weyl sums. The other scalar \((1-c)p_t f_N\) vanishes in a fixed neighborhood of the center; its application to a shrinking-cutoff localized packet is arbitrary-power by the same fixed-time actual off-support chart calculus at effective \(h^{2\kappa}\) used in the stopped proof. Constants remain polylogarithmic in each fixed-order derivative, harmless against those powers. This gives the asserted killing, even though the transition region of the global analytic plateau depends on N.

Take a chronological full word with middle cut just after the step at middle date 0. Write
\[
 T_+=M_L\cdots M_1,\qquad
 T_-=M_0 M_{-1}\cdots M_{-L+1}.
\]
The forward half has damping at state dates \(1,\ldots,L\). Its bad reference indices are those escaping the buffered observing ball at some date \(1\le j\le\) own physical stop plus \(J_0\); an escape at 0 is not needed. The stopped porosity proof in dcc7c4d0 finds its hole at \(n+J_0\ge1\), so defining good as avoiding on these positive dates leaves that geometry unchanged. The backward half adjoint is \(T_-^*=M_{-L+1}^*\cdots M_0^*\): ordered backward actions are first \(Y_0^*\) at date 0, inverse \(U_N^*\), then \(Y_{-1}^*\) at date -1, and so on. Its marking dates are \(0,-1,\ldots,-L+1\). Our length includes every needed negative escape date through the inverse stop plus \(J_0\), also when it equals the last allowable stop. Define backward bad by one inverse escape at a negative date between -1 and its own inverse window end; ignore 0 if desired. All earlier damped prefixes remain localized through that date by the preceding support proof. The actual scalar kills there, and subsequent factors, whether or not their dates stay within the allowed localization stop, have bounded product norm by (5). Consequently for every P,
\[
 \sup_{\text{forward bad }C,x}\|T_+p_{C,x}^+\|
         +\sup_{\text{backward bad }D,y}\|T_-^*p_{D,y}^-\|
                         \le C_P h^P .                                         \tag{6}
\]
The good sets use only the specified true classical trajectories, not the quantum output values.

## 2. Two different half-word images: common-chart FUP across all adjacent cell pairs

For any unit physical vectors x,y put \(v=T_+^*x\), \(w=T_-y\), of norm at most \(1+o(1)\) by (5). Formula (6) gives
\[
 \sum_C\langle v,E_C^{+,b}v\rangle
       +\sum_D\langle w,E_D^{-,b}w\rangle=O_P(h^P)
\]
for every P, since the total escaped coefficient weights are \(O(N)\) and the squared column norm error is arbitrary-order. This is a true arbitrary-vector statement; no frame property after nonunitary evolution is used. Below \(v_C=A_C v\), \(w_D=A_D w\). By positivity and exact unital coarse AW partition,
\(\sum\|v_C\|^2\le\|v\|^2\), \(\sum\|w_D\|^2\le\|w\|^2\).
Outside-center tails of the original reference frames give \(A_C(I-E_C^+)=O_P(h^P)\), \(A_D(I-E_D^-)=O_P(h^P)\) as in TRACE1430. Splitting each into good/bad positive contractions and summing the squared error therefore gives
\[
 \sum_C\|v_C-A_C E_C^{+,g}v\|^2+
 \sum_D\|w_D-A_D E_D^{-,g}w\|^2=O_P(h^P)                                      \tag{7}
\]
for every P; increasing order absorbs the number of cells.

Here is an exact coarse decomposition of the tested scalar that avoids *any* assertion of square-tightness for the coarse AW partition. Since \(\sum A_C=I\),
\[
 \langle v,w\rangle=\sum_{C,D}\langle A_Cv,A_Dw\rangle .
\]
Pairs of coarse support sets separated by at least a fixed multiple of \(h^q\) have \(\|A_C A_D\|=O_P(h^P)\) for every P, by the ordinary Gaussian coherent overlap and positive AW construction (TRACE1431). Their number is polynomial in h^{-1}, so their entire scalar sum is arbitrary-order small. Each C has only boundedly many remaining D, called adjacent; the same bound holds in reverse because the coarse grid has bounded overlap and uniform cell sizes. For each adjacent pair use **the same actual fixed chart based at \(x_C\)** and its insertion \(J_C\) for both terms. Both coarse supports lie in a fixed inner chart C when h is sufficiently small, and the fixed-time off-support chart inverse with coarse symbol scale \(h^q\), \(2q<1\), gives
\[
 (I-J_C J_C^*) A_C=O_P(h^P),\qquad
 (I-J_C J_C^*) A_D=O_P(h^P) \quad(D\text{ adjacent to }C)
\]
uniformly. This is exactly the microlocal inverse used in TRACE1431 and dcc7c4d0 §1.2; the neighboring cell's support has the same derivative/size estimates and lies inside the same chart. Thus
\(\langle v_C,w_D\rangle=\langle J_C^*v_C,J_C^*w_D\rangle+O_P(h^P)\)
for such pairs.

The forward good-center projected position set in chart C is its porous \(X_{C,h}\), as in dcc7c4d0. For the adjacent backward D bank use its own already chosen reference Gaussian directions at \(x_D\) but project each good center along its local unstable leaf onto the **stable axis of chart C**. The distance from \(x_C\) is \(O(h^q)\), as it was for a center in C; the projection's momentum discrepancy is \(O(h^{q(1+b_0)})=o(h^{A_0})\), since the true tangent at the common anchor is the chart axis and the off-axis tangent Hölder bound is uniform on the \(O(h^q)\) larger neighborhood. Shadowing inverse orbits gives the same \(O(h^q\lambda_0^{-j})\) and summable log distortion. The projected geometric stop precedes the original physical stop by the fixed factor margin, and the fixed hole buffers remain valid for all adjacent cells. Therefore every such projected good coordinate belongs to \(Y_{C,h}\), the one-body inverse stopped porous set on the same common compact stable axis. Both sets may be taken on a fixed enlarged compact axis neighborhood independent of adjacent D; the one-body porosity proof is valid on it. No rate comparison between two physical legs arises.

The actual initial **backward** reference Gaussian of D in this common C chart has the same inflated momentum support widths \(O(h^{a_s-\kappa})\) as in its own chart. Indeed \(D\) and \(C\) centers are \(O(h^q)\) apart, so the tangent frame mismatch after dilation has bound \(O(h^{qb_0-|2a_s-1|})=o(1)\) (the polynomially shifted common chart's first derivative has an additional \(O(h^q)\) term, no worse). Nonlinear higher-order transition bound is \(O(h^{3p-1-\kappa})=o(1)\); the common-center translation changes only its central position/momentum, not widths. The true scaled local inverse transition and comb comparison of TRACE1430/1431 therefore localize that initial profile to arbitrary powers in its centered inflated rectangle, now in C coordinates. Inserting the ordinary \(A_D\) has all bounded derivatives in the scaled coordinates because \(q<p-\kappa\); disjoint cutoff calculus at \(h^{2\kappa}\) maintains arbitrary-order support. Forward C packets use the same argument with their own reference frame. We are using **initial** reference packets only, as in original chart reconstruction; no support claim is made for polar error vectors or global long-time Egorov.

Let \(X_{C,h}^+,Y_{C,h}^+\) be thickenings of their respective projected porous sets by a fixed multiple of \(h^{A_0}\). This absorbs all the initial width and projection errors just described. Thus \(J_C^* A_C E_C^{+,g} v\) has arbitrary-power complement outside \(X_{C,h}^+\) in normal position, and \(J_C^* A_D E_D^{-,g} w\) has that complement outside \(Y_{C,h}^+\) in its flat normal Fourier momentum. To justify this for the column sums, apply Cauchy–Schwarz to their rank-one expansions using the true original per-cell coefficient quadratic forms and bound the total weights by N; every individual column cutoff error is arbitrary-order, so the polynomial weight and cell count are absorbed. This is the same sum as in TRACE1431; adjacent repetitions add only the bounded adjacency degree. Equation (7) and the uniform chart norms therefore imply
\[
 \sum_{(C,D)\ {\rm adjacent}}
 \big(\|(1-1_{X_{C,h}^+})J_C^*v_C\|^2+
       \|(1-1_{Y_{C,h}^+})\mathcal F_h J_C^*w_D\|^2\big)=O_P(h^P)
                                                                            \tag{8}
\]
for every P. The corresponding summed squared full profile norms are bounded independently of N by the bounded adjacency degree, the two positive AW square-sum bounds and actual chart norms.

The stopped porous sets and their \(h^{A_0}\) thickenings are uniformly porous on \([h^{A_1},c_0]\) by dcc7c4d0 §1.2 and DJN neighbourhood Lemma 2.11. Replace the fixed upper positive scale by \(h^{\gamma_1}\) for any sufficiently small fixed \(0<\gamma_1<1/2\); the complementary scale intervals of the two sets overlap since \(2\gamma_1<1<2A_1\). DJN Proposition 2.10 gives
\[
           \|1_{X_{C,h}^+}\mathcal F_h^{-1}1_{Y_{C,h}^+}\|\le C h^{\beta_0}
\]
for some fixed \(\beta_0>0\) uniformly in every true common chart. By applying this bound to the localized parts of the two distinct profiles of an adjacent pair, their inner product is at most \(Ch^{\beta_0}\) times their norm product plus the two complement errors times the opposite full norms. Sum by Cauchy–Schwarz over adjacent pairs, using (8) and the bounded total full profile squares. This gives \(|\langle v,w\rangle|\le C h^{\beta_0}+O_P(h^P)\). It is crucial here that the two profiles are in the same chart for **each** contributing adjacent pair, not separate nonlinear coordinate charts for the two shores. The far-pair scalar sum was already negligible. Taking the supremum over all unit x,y gives (4), since \(\langle T_+^*x,T_-y\rangle=\langle x,T_+T_-y\rangle\). Neither fixed observation-energy assumption on a common vector nor a square-tight coarse frame is required.

## 3. Exact vacuum excursion transfer with the incomplete logarithmic block price

Use the true corrected packet transfer and fixed equivalent vacuum/inner norm from TRACE765/1521. The actual mark is \(\mathcal B_t=M_{p_t f_N} E_N\) on the extended packet space (M here is scalar multiplication, not the guiding matrix of §1). By (1), the nonuniform analytic-family argument of dcc7c4d0 §4 gives its expansion
\(\mathcal B_t=\mathcal B_t^0+\sqrt h\,\mathcal B_t^1+O(h\log^C N)\),
with first coefficient polylogarithmically bounded, zero-order actual guiding matrix \(Y_t\otimes I\) times \(E_0\), exact ordered vacuum polarization, and odd first correction. Full and inner step norms are uniformly bounded, with fixed inner \(\rho<1\). Thus the connected return from date i to v, length \(\ell=v-i+1\ge2\), has exact norm bound
\[
           \|R_{v,i}\|\le C h(\log N)^C\ell^2\rho^{\max(\ell-4,0)}.             \tag{9}
\]
This uses both exact cancellations of TRACE1521; it is not an estimate of separate absolute excursions before parity. Each actual vacuum block \(P\mathcal B_t P\) differs from its \(Y_tU_N\) under the fixed vacuum identification by \(O(h\log^C N)\). Telescoping the \(2L_h\)-step vacuum products, their near-contraction norms \(1+O(h\log^C N)\) and (4) yield log-block contraction \(N^{-\beta}\) for some fixed \(0<\beta<\min(\beta_0,1/2)\) for all large N. If an arbitrary consecutive vacuum interval has length n and \(J_N=2L_h\), then
\[
                 \|P\mathcal B_{\rm last}P\cdots P\mathcal B_{\rm first}P\|
                         \le b_n:=2 N^{-\beta\lfloor n/J_N\rfloor},\quad n\ge0 ,       \tag{10}
\]
with the factor 2 covering its incomplete block. On a short interval n<J_N the rate cannot simply be replaced by \(e^{-c n}\) with a fixed prefactor.

Choose a fixed \(\nu>0\) so \(\nu<-\log\rho/2\) and \(e^{\nu J_N}\le N^\xi\) for all large N for some fixed \(\xi<\min(\beta/2,1/4)\); this is possible since \(J_N=O(\log N)\), choose \(\nu\) sufficiently small. Put \(\chi=e^{-\nu}\). Then from the exact complete/incomplete decomposition (10),
\[
   \sup_n \chi^{-n} b_n\le C N^\xi,\qquad
   \sum_{n\ge0}\chi^{-n} b_n
       \le 2 J_N N^\xi\sum_{j\ge0} N^{-(\beta-\xi)j}
       \le C (\log N)N^\xi.                                                  \tag{11}
\]
This is the actual discounted vacuum kernel norm, not assumed uniform.

For \(p_v=P\mathcal B_v\cdots\mathcal B_1 x\), \(q_v=(I-P)\mathcal B_v\cdots\mathcal B_1 x\), solve the exact inner recursion and expand the outer by the vacuum products (TRACE1521 equations (3)–(5) and dcc7c4d0 §4). It gives
\[
 \|p_v\|\le b_v\|p_0\|+
  \sum_{j=1}^v b_{v-j}\left(\sum_{i<j}\|R_{j,i}\|\,\|p_{i-1}\|
                                           + C\rho^{j-1}\|q_0\|\right).
\]
Divide by \(\chi^v\) and set \(M_v^*=\max_{t\le v}\chi^{-t}\|p_t\|\). Initial terms and initial inner forcing cost \(C N^\xi\|x\|\) using the supremum in (11) and the fixed series for \(\rho/\chi<1\). The weighted return term costs at most
\[
 C h(\log N)^C\,
       \left(\sum_{n\ge0}\chi^{-n} b_n\right)
       \left(\sum_{\ell\ge2}\chi^{-\ell}\ell^2\rho^{\max(\ell-4,0)}\right) M_v^*
 \le C N^{-1+\xi}(\log N)^{C+1} M_v^* .
\]
It is absorbed for large N. Thus \(\|p_v\|\le C N^\xi e^{-\nu v}\|x\|\). The inner recursion gives the same bound for \(q_v\) by its fixed geometric series. The exact corrected full chronological product has norm at most \(C N^\xi e^{-\nu v}\) for every v and every allowed digit word. Extracting one trace-class actual end step costs \(C N(\log N)^C\) by (1) and the reserved true packet radius gain. This yields trace bound \(C N^{1+\xi}(\log N)^C e^{-\nu(m-1)}\). One may enlarge \(\xi<1/2\) slightly to absorb the polylogarithm when stating (2). The key point is that the polynomial prefactor in this argument is strictly smaller than N, leaving the true \(N^{-1}\) connected-return scale sufficient despite constant decay rate.

## 4. Exact hard root replacement and scope

The real graph trace of these analytic physical scalar marks is exact at each fixed N, with the same physical prequantum phases (TRACE765/1521). The vertical contracting determinant differs from one by \(O(.2^m)\). TRACE765 §G bounds the actual raw half-density sum (here with real mark moduli ≤1) using the fixed-point count ≤\(\lambda^m\), \(\Lambda_m\ge5^m\) and bounded feedback, so its replacement error is \(O_B((.2\lambda/\sqrt5)^m e^{C m/N})\) with base \(<1\) uniformly for \(m\le BN\). The exact W6/corrected ratio of aba15889 §3 has bare ordinary Wiener norm \(C_B\), uniformly for \(1\le m\le BN\); all its Fourier modes restrict to true deck characters and their exact bounded-digit words (TRACE1521 §5). Multiplying by the ratio and summing its absolute Wiener coefficients therefore gives the same exponentially decaying upper bound, plus exponentially small determinant error, for the literal marked root sum with any character. No coefficientwise approximate correction is multiplied by the half-density entropy.

As shown in dcc7c4d0, every periodic root outside \(\Lambda\) has at least one of its m dates in \(V^c\), and every member has all its dates in \(\Lambda\). Thus (1) gives product-mark/UNWEIGHTED indicator difference \(O((m+1)e^{-c N(\log N)^2})\) on every full-period root. For \(m\le BN\) the literal absolute W6 mass is at most \(C_B e^{C m}\) also at short clocks, directly from TRACE625 W6 exact pointwise logarithm (\(\|A_{N,m}-S_m a_0\|_\mathcal A\le C(m/N+.22^m)\), bounded \(a_0\)) and the \(\lambda^m\) actual fixed point count. This suffices for absolute summation of the indicator replacement. Absorb polynomial factors into its \(e^{-cN(\log N)^2}\) and decrease the fixed clock decay exponent to cover determinant/tail and the extracted trace-class step. This proves (2). It includes imprimitive periodic roots; no claim that their separate absolute sum is exponentially small has entered. At proportional clocks the polynomial prefactor is absorbed by lowering the clock exponent, giving \(O(N e^{-cm})\). Expanding \(|p_m|^2-|p_m-p_m^\Lambda|^2\) and using actual \(|p_m|\le N\) gives (3) after normalizing the O(N) weighted clocks.

The theorem strengthens the same fixed proper locally maximal hard deletion to true exponential clock cancellation with a polynomial prefactor at all clocks, through actual direct two-sided damped FUP. It does not evaluate arbitrary non-factorable paired/hyperbolic sectors, the high-entropy residual of orbits visiting every fixed open ball, a moving hole of Planck scale, or the literal original BGS/Sine2 value.
