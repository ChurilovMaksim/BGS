# Actual two-port transversality, weighted slow coupling flow, and a strengthened obstruction

**Registry:** BGS-TRACE-1567 (Parts I–II), BGS-TRACE-1568 (Part III). Parts I–II are rigorous new statements on the literal native map. Part III is a separate synthetic comparator extension, not a counterexample to the native metaplectic dynamics. The target order-one relaxed joint-return budget of TRACE-1556 is not proved. This note identifies exact algebraic transversality and a quantitative *upper* derivative bound; neither is an independent-phase averaging theorem.

Use the notation of TRACE-1549, TRACE-1556 and the logarithmic joint-return-budget proof TRACE-1560–1561. Let \(U=U_N=e^{iN\tau A_N}M_N\), \(\tau=10^{-80}\), in an algebraic orthonormal eigenbasis of the exact kick generator \(A=A_N\), \(N=41^n\). The algebraic entries, simple kick energies \(a_i\), and nonzero principal middle-matrix minors are the input of FM-008. On the fixed physical corridor put \(U_s=e^{isA}U,\ |s|\le b/N,\ r=e^{-a/N}\) with fixed \(a,b>0\), \(z=re^{i\theta}\), \(R=(I-zU_s)^{-1}\), \(H=R+R^*-I\). Integration uses \(d\nu=(N/2b)\,ds\,d\theta/(2\pi)\), and \(t=Ns/b\) denotes the normalized coupling coordinate. A port pair is \(J=(i,j)\), \(i<j\). Write \(T=I-(R_{JJ})^{-1}=(\begin{smallmatrix}\alpha&\beta\\\gamma&d\end{smallmatrix})\), \(f=1-1/R_{ii}\) and \(h_\star\) for the effective second phase of TRACE-1549. The analytic alternative of TRACE-1556 is
\[
  \det H_{JJ}=W_J P_f(1)P_d(1),\qquad
  W_J=\frac{\Delta}{(1-|f|^2)(1-|d|^2)}\in(0,1],\quad
  \Delta=\det(I-TT^*),
\]
where \(P_w(1)=(1-|w|^2)/|1-w|^2\). The other exact profile is \(L_JP_f(1)P_{h_\star}(1)\). No choice of independently refreshed phases is made at the pin.

## Part I. Exact algebraic joint phase transversality

### 1. Cofactor phase numerators (independently checked by the arithmetic auditor)

For \(I-zU_s\) let \(D_0\) be its determinant, \(C_i,C_j\) the principal one-coordinate-deletion determinants, and \(E_0\) the principal two-coordinate-deletion determinant. These polynomials in \(z\) have degrees at most \(N,N-1,N-1,N-2\). Each is nonzero for \(|z|<1\), since a principal compression of a unitary is a contraction. Jacobi's complementary-minor identity gives \(R_{ii}=C_i/D_0\), \(R_{jj}=C_j/D_0\), \(\det R_{JJ}=E_0/D_0\). Thus
\[
 f=(C_i-D_0)/C_i,\quad
 \alpha=(E_0-C_j)/E_0,\quad d=(E_0-C_i)/E_0,\quad
 \det T=(E_0-C_i-C_j+D_0)/E_0.
\]
Write \(p=\det T\) and \(B_0=d-\bar\alpha p\). The denominator defining \(h_\star=2B_0/(A_0+\sqrt{A_0^2-4|B_0|^2})\) is strictly positive in the disk (TRACE-1549). The phase numerators
\[
 \begin{split}
 \mathcal A&=(C_i-D_0)\overline{C_i},\\
 \mathcal B_d&=(E_0-C_i)\overline{E_0},\\
 \mathcal B_h&=(E_0-C_i)\overline{E_0}
       -\overline{(E_0-C_j)}(E_0-C_i-C_j+D_0)
 \end{split}                                                       \tag{I.1}
\]
therefore give respectively the arguments of \(f,d,h_\star\) wherever those outputs are nonzero. No analytic continuation in \(z\) of the real-valued expression defining \(h_\star\) is needed; its argument is exactly that of the polynomial numerator \(\mathcal B_h\).

### 2. Nonvanishing at algebraic data and angular critical count

**Theorem I.** Fix algebraic \(a>0\), \(\zeta=e^{i\theta}\in\overline{\mathbb Q}\cap\mathbb T\), and real algebraic \(s\) such that \(N\tau+s\ne0\) (in particular the literal pin \(s=0\)). At \(z=e^{-a/N}\zeta\) all three returns \(f,d,h_\star\) are nonzero. For every distinct \(i,j\), both signed Jacobians
\[
 J_g=\det D_{(s,\theta)}(\arg f,\arg g),\qquad g=d\ \hbox{or }h_\star, \tag{I.2}
\]
are exactly nonzero. For any algebraic \(a>0\) and any fixed compact real coupling corridor, each phase map is well-defined and has nonzero Jacobian outside a two-dimensional Lebesgue-null set. At a fixed coupling \(s\), apart from a finite set of exceptional slices in any compact interval, the number of angular critical points where the phase outputs are nonzero is at most \(8N-4\). No exceptional slice can be an algebraic \(s\) with \(N\tau+s\ne0\). This is an upper bound on vertical angular critical count, not on two-dimensional preimage multiplicity.

*Proof.* First hold \(s,\theta\) fixed and regard \(r>0\) as a variable. Because \(M_{ii},M_{jj}\ne0\) by nonzero principal minors,
\[
 f=z(U_s)_{ii}+O(r^2),\quad d=z(U_s)_{jj}+O(r^2),
 \quad B_0=z(U_s)_{jj}+O(r^2).
\]
Here \(U_s\) has row energies \(a_i\), so \(\partial_s(U_s)_{ii}=ia_i(U_s)_{ii}\) and similarly for \(j\). These expansions (also for the differentiated numerators) give \(\partial_s\arg f\to a_i,\ \partial_s\arg g\to a_j,\ \partial_\theta\arg f,\partial_\theta\arg g\to1\) as \(r\downarrow0\). Thus \(J_g\to a_i-a_j\ne0\) with the stated \((s,\theta)\) ordering.

For algebraic data in the theorem put \(s_0=N\tau+s\) and \(Y_\ell=e^{is_0 a_\ell}\). Every cofactor in (I.1), at \(z=r\zeta\), is a polynomial in \(r,Y_\ell\) with algebraic coefficients; conjugation replaces \(Y_\ell\) by their reciprocals and \(\zeta\) by \(\zeta^{-1}\). Differentiation in \(s,\theta\) retains this Laurent-polynomial form. The phase derivative of a nonzero numerator \(F\) is \(\operatorname{Im}((\partial F)\bar F)/|F|^2\). Thus after multiplication by the positive denominator \(|\mathcal A|^2|\mathcal B_g|^2\), the Jacobian numerator is the Laurent polynomial
\[
 \operatorname{Im}((\partial_s\mathcal A)\bar{\mathcal A})
 \operatorname{Im}((\partial_\theta\mathcal B_g)\bar{\mathcal B_g})
 -
 \operatorname{Im}((\partial_\theta\mathcal A)\bar{\mathcal A})
 \operatorname{Im}((\partial_s\mathcal B_g)\bar{\mathcal B_g}).        \tag{I.3}
\]
The leading small-\(r\) expansions show that the phase numerators, and (I.3), after evaluation of the fixed \(Y_\ell\), are not identically zero as functions of \(r\). Expand any such polynomial and collect equal Laurent monomials by radial power \(k\) and algebraic energy frequency \(\Omega=\sum_\ell n_\ell a_\ell\). At least one grouped algebraic coefficient is nonzero; otherwise the entire small-\(r\) function would vanish. At the physical radius the grouped monomial is \(e^{-ka/N+i s_0\Omega}\), whose exponents are algebraic complex numbers. Distinct pairs \((k,\Omega)\) yield distinct exponents: different \(k\) give different real parts and, when \(k\) agrees, \(s_0\ne0\) distinguishes imaginary parts. Lindemann–Weierstrass gives linear independence over the algebraic numbers of these exponentials, proving all asserted nonvanishings. Multiplication by denominators of the scalar returns is already accounted for by (I.1); the Laurent polynomial test does not divide by an unknown zero.

For the degree assertion, as functions of \(\zeta=e^{i\theta}\) at fixed real \(r,s\), each phase numerator in (I.1) has Laurent support in \([-(N-1),N]\). Thus each differentiated phase-product numerator \(\operatorname{Im}(F_\nu\bar F)\) has support in \([-(2N-1),2N-1]\), and (I.3) has support in \([-(4N-2),4N-2]\). Multiplying by the appropriate power of \(\zeta\) gives a polynomial of degree at most \(8N-4\). At any algebraic coupling with \(s_0\ne0\) it is nonidentically zero, by the already proved nonvanishing at any algebraic carrier, e.g. \(\zeta=1\). For general real \(s\), its coefficients are real-analytic (indeed finite exponential functions of \(s\)). At least one coefficient is nonidentically zero as a function of \(s\), since \(s=0\) is allowed. Its zeros on a compact real interval are finite, by analytic continuation to an open neighborhood. Thus the exceptional identically-zero slices are finite and all others have the asserted angular count. Exactly the same argument controls phase-output zeros: the individual phase numerator supports give finite angular root counts off finitely many slices. Fubini proves the two-dimensional null-set assertion. \(\square\)

**Scope of the algebraic step.** It is stronger than distinct eigenphase velocities (TRACE-1056): it concerns the actual two-port phase maps, including the nonanalytic second profile through (I.1). It does not bound the minimum of \(|J_g|\), the cost of neighborhoods of its zeros, or weighted preimage multiplicity in the area formula. The nonzero exponential-polynomial argument has no dimension-uniform lower bound at the scale required by TRACE-1556. Exactly nonzero need not mean quantitatively transverse.

## Part II. Actual quantitative upper derivative and joint bad-mass bound

### 3. Native time-averaged energy input

Put \(h_0=1-r^2\asymp_a 1/N\). For a sufficiently short logarithmic length \(L_0=\lfloor c_0\log N\rfloor\) use the positive triangular conjugation average
\[
 \widetilde A(s)=L_0^{-2}\sum_{h,k=0}^{L_0-1}U_s^{h-k} A U_s^{-(h-k)} .
\]
For every fixed integer \(p\ge1\),
\[
 N^{-1}\operatorname{Tr}|\widetilde A(s)|^{2p}
       \le C_p(\log N)^{-p}                                       \tag{II.1}
\]
uniformly on the fixed physical corridor. This is the short-clock time-average moment estimate in the proof of TRACE-1477 for the common generator, applied to the ordinary one-sided \(L_0\)-average and then averaged over unitary conjugations; Schatten convexity gives (II.1) for the triangular version. Equivalently one may choose the logarithmic window sufficiently short for the fixed \(p\). The uniform perturbation from \(s=0\) costs \(O(L_0/N)\) in norm by the unitary telescope, negligible for every fixed moment. If any scalar part of the observable is present, center it; scalar common motion has zero gap effect. For the native generator here it is the centered generator in that registered estimate.

The crucial point is that (II.1) bounds a full matrix time average, not just expectations in the Floquet eigenbasis. It transfers to resolvent-filtered vectors after retaining their true positive harmonic weight.

### 4. Free analytic first port

For each coordinate \(i\), let
\[
 G_i=R_{ii},\qquad v_i=R^*e_i,\quad w_i=(R-I)e_i,\qquad
 \xi_i=\frac{\langle v_i,A w_i\rangle}{r\|v_i\|^2}.
\]
Inner products are conjugate-linear first. By unitarity \(R-I=zU_sR\), \(R\) is normal, \(\|w_i\|=r\|v_i\|\), \(P_f(1)=H_{ii}=h_0\|v_i\|^2\), and \(|\xi_i|\le\|A\|\). Exact inverse differentiation gives
\[
 \partial_s R=iR A(R-I),\qquad
 \partial_s f=\frac{i[R A(R-I)]_{ii}}{G_i^2}
       =\frac{ir(1-|f|^2)}{h_0}\frac{|G_i|^2}{G_i^2}\,\xi_i.       \tag{II.2}
\]
Here \(1-|f|^2=H_{ii}/|G_i|^2\). In particular when \(|f|>1/2\),
\[
 \frac{|\partial_t\arg f|}{1-|f|}\le C_{a,b}|\xi_i|,
 \qquad t=Ns/b.                                                   \tag{II.3}
\]
The analogous angular derivative is given by the same formula with \(A\) replaced by \(I\) and \(s\) replaced by \(\theta\); its normalized loss ratio is at most \(C_a N\).

**Free weighted moment bound:**
\[
 \frac1N\int\sum_i P_f(1)|\xi_i|^{2p}\,\frac{d\theta}{2\pi}
 \le C_p(\log N)^{-p}+C_pL_0^2/N                                  \tag{II.4}
\]
uniformly in \(s\). To prove it, note that \(v_i,w_i\) are filtered by the actual spectral center \(\lambda=e^{-i\theta}\). On the unit circle,
\[
 \frac{|\zeta-\lambda|}{|1-r e^{i\theta}\zeta|}\le r^{-1/2},
 \qquad|\zeta|=1.
\]
Consequently \(\|(U_s-\lambda)v_i\|\le C\) and \(\|(U_s-\lambda)w_i\|\le Cr\). For every integer \(|k|<L_0\), conjugating either vector by \(U_s^{-k}\) differs from its common scalar \(\lambda^{-k}\) times that vector by the corresponding \(O(|k|)\) residual, by the unitary telescope. Expand the difference of the two sesquilinear forms with \(U_s^k A U_s^{-k}\) and \(A\), keeping one factor's exact norm in each term. It follows that
\[
 \frac{|\langle v_i,(A-\widetilde A)w_i\rangle|}
      {r\|v_i\|^2}\le C L_0/\|v_i\|.
\]
This error is also bounded by \(2\|A\|\). Its squared \(P_f\)-weighted value is \(O(h_0L_0^2)\); its \(2p\)-th weighted power is bounded by the latter times a fixed \(p\)-dependent constant. For the averaged part, Cauchy–Schwarz and scalar spectral Jensen give
\[
 H_{ii}\left|\frac{\langle v_i,\widetilde A w_i\rangle}
                    {r\|v_i\|^2}\right|^{2p}
       \le h_0\langle v_i,|\widetilde A|^{2p} v_i\rangle .
\]
Sum in \(i\) and integrate \(\theta\), using
\(h_0\int R^*R\,d\theta/(2\pi)=I\) by the unitary geometric series (the same holds for \(RR^*\)). Normalize by \(N\) and apply (II.1). This proves (II.4), including the exact harmonic weight.

### 5. Absorbed analytic second port

Fix coordinate \(i\), let \(Q=I-|e_i\rangle\langle e_i|\), let \(D=QU_s Q|_{\operatorname{ran}Q}\) be the actual compression, and \(G=(I-zD)^{-1}\) its exterior resolvent. For \(j\ne i\) put \(g_j=G_{jj}\), \(d=1-g_j^{-1}\) (this is exactly the analytic second return in the two-port identity), and \(H_D=G+G^*-I_Q\). Its exact Poisson-type factorizations are
\[
 H_D=h_0 GG^*+r^2G(I_Q-DD^*)G^*
     =h_0 G^*G+r^2G^*(I_Q-D^*D)G .
\]
In particular \(H_D>0\), \(P_d(1)=(H_D)_{jj}\), and \(\int H_D\,d\theta/(2\pi)=I_Q\) by the convergent analytic geometric series. Define
\[
 v=G^*e_j,\qquad x=G e_j,\quad w=x-e_j=zD x,\quad H_j=(H_D)_{jj},
 \qquad \chi_{ij}=\frac{h_0\langle v,A_Q w\rangle}{r H_j},
\]
where \(A_Q=QAQ|_Q\), with all vectors also identified in the full space. The factorization and contractivity give \(\|v\|,\|x\|\le\sqrt{H_j/h_0}\), \(\|w\|\le r\sqrt{H_j/h_0}\), hence \(|\chi_{ij}|\le\|A\|\). Since \(A\) commutes with the kick-coordinate deletion, \(\partial_s D=i A_Q D\). Differentiating gives
\[
 \partial_s d=\frac{i[G A_Q(G-I_Q)]_{jj}}{g_j^2}
     =\frac{ir(1-|d|^2)}{h_0}\frac{|g_j|^2}{g_j^2}\,\chi_{ij}.      \tag{II.5}
\]
Thus on \(|d|>1/2\) one has \(|\partial_t\arg d|/(1-|d|)\le C_{a,b}|\chi_{ij}|\), and the analogous angular ratio is at most \(C_a N\).

**Absorbed weighted moment bound:**
\[
 \sup_i\frac1N\int\sum_{j\ne i}P_d(1)|\chi_{ij}|^{2p}\,
       \frac{d\theta}{2\pi}
 \le C_p(\log N)^{-p}+C_pL_0^2/N                                  \tag{II.6}
\]
uniformly in \(s\). We detail the control of the removed-port residual, since treating \(D\) as unitary here would be incorrect.

The first factorization gives \(r^2\|(I-Q)U_s^*v\|^2\le H_j\), because \(I_Q-DD^*=Q U_s(I-Q)U_s^*Q\). The second gives \(r^2\|(I-Q)U_s x\|^2\le H_j\) in the same way. On the retained space \(D^*\) and \(D\) act on \(v,x\) by their resolvent equations; e.g.
\((D^*-\bar\lambda)v=(1/\bar z-\bar\lambda)v-e_j/\bar z\).
Since \(|1/\bar z-\bar\lambda|\le C(1-r)\) and \(\|v\|\le\sqrt{H_j/h_0}\), the true full-unitary residuals of \(v,x\) are at most \(C(1+\sqrt{H_j})\). For \(w=x-e_j\) add the residual of \(e_j\), at most two. We may use \(U_s-\lambda\) or \(U_s^*-\bar\lambda\) since their residual norms coincide for a unitary. By the same signed-time telescope, replacing \(A\) by \(\widetilde A\) changes the normalized \(\chi_{ij}\) by at most
\[
 C L_0\sqrt{h_0}\,\frac{1+\sqrt{H_j}}{\sqrt{H_j}},
\]
and its absolute error is also bounded by \(2\|A\|\). Its squared \(H_j\)-weighted value is \(O(L_0^2 h_0(1+H_j))\), hence so is the higher power up to a fixed \(p\)-constant. For the averaged part the Cauchy bound on \(w\) and scalar Jensen on \(v\) give
\[
 H_j\left|\frac{h_0\langle v,\widetilde A w\rangle}{rH_j}\right|^{2p}
 \le h_0\langle v,|\widetilde A|^{2p}v\rangle .
\]
Indeed first bound by \(h_0^p H_j^{1-p}\|\widetilde A v\|^{2p}\), then use \(H_j\ge h_0\|v\|^2\). Sum \(j\), integrate \(\theta\), and use
\(h_0\int G^*G\,d\theta/(2\pi)=h_0\sum_{k\ge0}r^{2k}(D^*)^kD^k\le I_Q\) and \(\int H_j=1\). The full-space trace bound (II.1) and error summation prove (II.6), with no dependence on the deleted port.

### 6. Joint determinant-weighted derivative estimate

This step uses the unconditional native coarse-cap estimate (I.4) of the preceding logarithmic-budget proof; denote the respective unrefreshed and one-port-refreshed spectral caps by \(u_i,u_{ij}\), at fixed arc length \(2\omega\asymp1/\log N\). Thus
\(\sum_i u_i\le CN/\log N\), \(\sup_i\sum_j u_{ij}\le CN/\log N\), with suprema over the actual corridor.

For \(P_f\), partition the spectral circle into a central arc of radius \(\omega\) and dyadic or equally spaced exterior shells of width comparable to \(\omega\). Its Poisson integral is at most \(C u_i/(1-r)\): the central kernel maximum is \(O(1/(1-r))\) and on the \(k\)-th exterior shell it is \(O((1-r)/(k\omega)^2)\), with boundedly many arcs per shell and summable tail. For the absorbed \(d\) the representing measure of \(G_{jj}\) is exactly the Haar mean of the \(j\)-th spectral measures of \(D_i(v)U_s\) over first-port phases \(v\). Indeed the nonnegative-power polynomial in \(v\) for \(((D_i(v)U_s)^h)_{jj}\) has constant term given by paths never visiting \(i\) (starting and ending at \(j\ne i\)), i.e. \((D^h)_{jj}\). Averaging removes all other terms; the negative Fourier moments follow by conjugation. Thus the measure cap is at most \(u_{ij}\), and the same shell estimate gives
\[
 \sup_{s,\theta}P_f(1)\le C N u_i,\qquad
 \sup_{s,\theta}P_d(1)\le C N u_{ij}.
\]
In particular the sum of these latter suprema over \(j\ne i\) is at most \(C N^2/\log N\), uniformly in \(i\).

For each fixed \(p\), (II.4) and (II.6) absorb their \(O_p(L_0^2/N)\) remainders into \(C_p(\log N)^{-p}\) for large \(N\). Integrate also the normalized \(s\) variable. Using the exact analytic identity \(\det H_{JJ}=W_J P_f P_d\), \(W_J\le1\), first bound the \(d\)-factor by its per-port sup and sum over \(j\), then use (II.4) for all \(i\). For the second derivative, bound the \(f\)-factor by its sup and use (II.6) uniformly in \(i\). This proves
\[
 \boxed{\quad
 \frac1{N^2}\sum_{i<j}\int\det H_{JJ}
          (|\xi_i|^{2p}+|\chi_{ij}|^{2p})\,d\nu
         \le C_p\,\frac{N}{(\log N)^{p+1}}.\quad}                   \tag{II.7}
\]
No local microscopic count assumption enters. No factor has been replaced by an ensemble value; the auxiliary Haar operation was used only to identify a single absorbed marginal measure.

Hence for every fixed \(0<\gamma<1/2\),
\[
 \frac1{N^2}\sum_{i<j}\int\det H_{JJ}
 {\bf1}_{\max(|\xi_i|,|\chi_{ij}|)>(\log N)^{-\gamma}}\,d\nu
 \le C_{p,\gamma}\frac N{(\log N)^{1+p(1-2\gamma)}}=o(N/\log N).
\]
This is a genuine unconditional bound on the joint determinant-weighted bad-coupling-velocity mass, negligible at the established coarse \(N/\log N\) scale. It is not necessarily negligible at the desired order-one scale. On the joint high-modulus cell the normalized coupling phase velocities relative to their intrinsic losses are bounded by these two normalized bilinear quantities, by (II.3) and (II.5); their angular loss ratios are at most \(C_a N\). Thus except for the weighted exceptional set just bounded, the common physical coupling changes both phase arguments slowly on their individual Poisson-width scale. The phase map's algebraically nonzero Jacobian from Part I is not a uniformly sampled independent phase direction. In particular these are *upper* derivative estimates, not the needed lower bound on weighted inverse Jacobian or relaxed level-set budget.

## Part III. Strengthened logical obstruction (separate nonnative family)

This section extends the sharp \(N/\log N\) synthetic logarithmic-clock comparator of the preceding fourth-packet proof. It shows that the listed new upper derivative estimates are also compatible with severe crowding, and that uniform Weyl row short-clock escape and trace-prefix suppression can be retained. No actual metaplectic covariance, exact native holonomy along nontrivial word histories, or genuine classical-symbol Egorov is claimed.

### 7. All-label logarithmic Weyl escape and short trace suppression

Recall that for \(m\asymp\log N\), \(q=N/m\) both powers of 41, the deterministic base \(U_0=W_q\otimes V_m\) has exact uniform clock on the second factor and Paley involution on the first. Its diagonal entries in \(U_0^h\) vanish for every \(1\le h<m\), hence its normalized trace vanishes there. Use the same random monomial conjugation \(S=P D\) as in the fourth-packet matrix-moment proof, with uniform permutation \(P\) and independent Steinhaus diagonal \(D\) in the exact kick basis.

Let \(Q_h=U_0^h\) for \(1\le h<m\), and take any fixed traceless matrix \(W\) with \(\|W\|\le1\), in the native coordinate representation (in particular any nonzero Weyl label). Consider
\[
 C_{W,h}(P,D)=N^{-1}\operatorname{Tr}
       ((S^*WS)^* Q_h (S^*WS) Q_h^*).
\]
Write \(B=P^*WP\), \(b_x=B_{xx}\). Conditional phase integration over \(D\) in the entry sum leaves only the patterns \(x=y,u=v\) or \(x=u,y=v\); the latter has zero contribution since \((Q_h)_{xx}=0\). Their intersection likewise vanishes. Thus
\[
 \mathbb E_D C_{W,h}
 =N^{-1}\sum_{x,u}\bar b_x |(Q_h)_{xu}|^2 b_u.
\]
For \(x\ne u\), random permutation and \(\operatorname{Tr}W=0\) give
\(\mathbb E_P(\bar b_x b_u)=-\sum_j|W_{jj}|^2/[N(N-1)]\).
The diagonal weights vanish and the sum of all squared unitary entries is \(N\), so
\[
 \mathbb E_{P,D} C_{W,h}
    =-\frac{\sum_j|W_{jj}|^2}{N(N-1)},\qquad
 |\mathbb E C_{W,h}|\le 1/(N-1).                                   \tag{III.1}
\]

Changing one Steinhaus phase, or swapping two permutation values, replaces \(S Q_h S^*\) by its unitary conjugate under some \(V\) with \(V-I\) of bounded rank and norm at most two. The trace norm difference is bounded by an absolute constant from
\(V Q V^*-Q=(V-I)Q V^*+Q(V^*-I)\).
The normalized correlation with \(W\) and its adjoint changes by at most \(C/N\), using \(\|W\|\le1\). Revealing the \(N\) independent phases and then the \(N\) entries of the random permutation gives Doob martingale increments with conditional ranges \(O(1/N)\) for real and imaginary parts; in the permutation case pair completions by the single swap as in the previous proof. Conditional Hoeffding yields
\[
 \Pr\{|C_{W,h}-\mathbb E C_{W,h}|>x\}\le4e^{-cNx^2}.
\]
There are only \(N^2-1\) nonzero native Weyl rows and \(O(\log N)\) clocks in any prescribed short prefix contained in \(h<m\). A union bound with \(x=C\sqrt{\log N/N}\) shows all these actual Weyl labels have diagonal adjoint-return modulus \(O(\sqrt{\log N/N})\) with probability tending to one. The choice of \(P,D\) may therefore be made jointly with the finite-family exponential moment events in the fourth-packet argument (combine the finitely many positive expectation bounds and use Markov with a sufficiently large fixed constant to get probability at least \(3/4\)). After the same tiny algebraic middle perturbation the correlation changes by \(O(hN^{-6})\) by unitary telescoping, so the uniform all-label row Fejér arc exclusion is retained. The trace short-prefix modulus is likewise \(O(hN^{-6})\). These are outputs at logarithmic clocks, not full native covariance or holonomy. In particular they retain the short-trace suppression used in TRACE-1558's marked Bessel bound, without controlling the microscopic phase clusters of the synthetic clock.

### 8. Retaining full time-average matrix moments (and hence the new derivative upper bounds)

The fourth-packet matrix moment proof extends to rectangular cross-clock blocks \(W_k^*D^*P^* B P D W_l\) for all clock indices \(k,l\). Here \(W_k=I_q\otimes f_k\) is the flat block isometry. The diagonal part is the block average of bounded centered permuted diagonal entries with deterministic unit phase weights from the product of Fourier columns; the same reveal/swap conditional range \(O(M/m)\) works for its real and imaginary parts (a change modifies the one revealed value and the expectation of the remaining weighted sample). The mean is zero, so its \(2p\) moment bound is \((CpM^2/m)^p\). For the off-diagonal part, the random-partition decoupling and conditional rank-one coefficients of the previous matrix lemma use \(W_k^*e_\alpha\) on the left and \(W_l\) on the right. Their equal norms, disjoint supports, and right unit phase factors are all that the two variance identities use. In particular the left variance remains diagonal with \(V_x=m^{-2}\|\mathcal C_x d\|^2\), \(\|\mathcal C_x\|\le M,\ \|\mathcal C_x\|_{\rm HS}^2\le mM^2\). The same Gaussian matrix/vector moment proof therefore gives
\[
 \mathbb E\|W_k^*D^*P^*BP D W_l\|_{S_{2p}}^{2p}
      \le q(CpM^2/m)^p,\quad1\le p\le m.
\]
Compressing to either Paley sign on each side does not increase this Schatten norm.

The base phases are the \(2m\)-th roots of unity. Let \(P_\alpha\) be their projections for \(S U_0S^*\), with indices \(\alpha\bmod 2m\). For each circular frequency difference \(\delta\) let \(B_\delta=\sum_\alpha P_{\alpha+\delta}B P_\alpha\). Its blocks have disjoint domain and range, so its Schatten even powers sum their block powers. The above estimate yields
\(\mathbb E N^{-1}\|B_\delta\|_{S_{2p}}^{2p}\le C(CpM^2/m)^p\).
For a fixed logarithmic window \(L_0\asymp\log N\), \(L_0\le m\), the triangular conjugation average is
\[
 \widetilde B=\sum_{\delta\bmod 2m}F_{L_0}(\delta/(2m))B_\delta,
 \qquad F_{L_0}(x)=\left|L_0^{-1}
                    \sum_{h=0}^{L_0-1}e^{2\pi i h x}\right|^2.
\]
These weights are nonnegative and their sum is exactly \(2m/L_0=O(1)\), by finite character orthogonality (only \(h=k\) in the square, since \(L_0\le 2m\)). Convexity of the Schatten even power after dividing by this sum gives
\[
 \mathbb E N^{-1}\operatorname{Tr}|\widetilde B|^{2p}
       \le (C p M^2/m)^p,\quad1\le p\le m.
\]
The deterministic norm bound \(\|\widetilde B\|\le M\) follows directly from convex unitary conjugation averaging. Expand the normalized trace of \(\exp(c m\widetilde B^2/M^2)\), using the above estimate for \(p\le m\) and norm bound for \(p>m\), as in the previous proof. Its expectation is bounded by a fixed constant for small fixed \(c>0\). Include \(B=A_N\) and this triangular-average positive exponential trace in the finite family of simultaneous expectation bounds when choosing \(P,D\), along with the base cluster compression exponential traces and the all-Weyl high-probability event of Section 7. Such a simultaneous choice exists.

Under the tiny algebraic middle perturbation and fixed common physical corridor, \(\widetilde A\) changes in operator norm by \(O(L_0(N^{-6}+1/N))\) by power telescoping, negligible for all fixed trace moments. Therefore the comparator has the full triangular time-average trace moment estimate (II.1), and the derivative upper estimates (II.4), (II.6), (II.7) hold for it too (the joint estimate also uses the retained coarse spectral-arc caps). It nonetheless has the sharp \(N/\log N\) divergent relaxed joint-return budget: the same-base pair Poisson contribution \(\gtrsim N^3/\log N\) persists, and the dyadic summability proof of the relaxed criterion still forces its normalized cost to be \(\gtrsim N/\log N-C\) for every fixed relaxation exponent \(0<\eta<1\). The preceding unconditional native \(O(N/\log N)\) complete *linear* budget bound implies the same upper for the smaller relaxed budget in this family. Thus neither these full matrix time-average moments nor exact algebraic successive spectral transversality (Part I applies because the synthetic algebraic middle matrix has all principal minors nonzero) nor all-label logarithmic Weyl-row escape alone close the target. Native word geometry remains a necessary distinct input.

## 9. Independent finite controls and negative checks

All checks were read-only and use exact arithmetic where indicated, numerical only otherwise. They verify identities and finite countermodels rather than claiming native asymptotic evaluation.

* **Exact algebraic phase Jacobian fixture:** rational Householder \(U=I-2vv^{\mathsf T}/9\), \(v=(1,2,2)\), \(A=\operatorname{diag}(-2,1,3)\), ports \(i=1,j=2\), \(\zeta=1,s=0\). Sympy rational arithmetic yields the analytic \((s,\theta)\)-Jacobian
\[
 -\frac{189r^3-4439r^2-3753r-189}{(r-9)(7r+1)(9r+7)}.
\]
Its exact small-\(r\) limit is \(-3=a_i-a_j\), and its value at \(r=1/3\) is \(-2167/325\). Small-radius transversality therefore holds in this concrete noncommuting fixture, but is not a uniform physical lower bound.

* **Cofactors:** 150 seeded random unitary tests, sizes 5,13,21, independently computed all four determinants in (I.1), directly compressed resolvents, \(p=\det T\), \(B_0\), and phase of \(h_\star\). Maximum absolute discrepancies for \(f,d,B_0,p\) were respectively \(2.01,1.53,2.59,1.60\) times \(10^{-15}\), phase-unit discrepancy \(8.71\cdot10^{-15}\). This checks the arithmetic-auditor cofactor formulas and phase orientation.

* **Derivative and absorption identities:** seed 20261227, random unitary of size 13 and centered bounded diagonal generator, 100 port/angle/coupling fixtures, \(r=e^{-1/13}\). Central difference step \(10^{-6}\): relative residual of (II.2) \(4.99\cdot10^{-10}\), of (II.5) \(3.80\cdot10^{-10}\). Absorbed Poisson defect factorization relative Frobenius residual \(1.12\cdot10^{-15}\); max observed \(|\chi_{ij}|/\|A\|=0.276772\). At a sample deletion, 4096 angular quadrature points gave largest eigenvalue of \(h_0\int G^*G\) equal \(0.91491357<1\), harmonic diagonal mean error \(1.78\cdot10^{-15}\).

* **Exact monomial Weyl-type correlation expectation:** dimension 3, \(Q\) cyclic shift of zero diagonal, \(W=\begin{psmallmatrix}1&1&0\\0&-1&i\\1&0&0\end{psmallmatrix}\) traceless. Exhausted all \(3!=6\) permutations and \(4^3=64\) independent fourth-root phase assignments in Sympy rational complex arithmetic. The conditional phase-average diagonal formula was exact in all permutation cases, and the full average was exactly \(-1/3\), as in (III.1). Fourth roots suffice for this finite expectation because only two phases and their conjugates occur. This does not substitute a finite random ensemble into the actual problem.

* **Matrix-moment and clock checks:** the preceding fourth-packet exact 64-subset partition fixture, variance block identities, seeded tower clock and \(2p\)-moment checks remain applicable. The rectangular extension changes only the Fourier phases on the right isometry; flat support and all conditional variance factors remain identical. Its proof is dimension-uniform and separate from any single numerical moment.

**Scientific boundary and proposed formalization:** cofactor and Laurent degree identities, exact finite partition identities, rational residual algebra, and dyadic/shell inequalities admit finite Lean kernels. Effective Lindemann–Weierstrass, time-average Weyl calculus, analytic inverse differentiation, Gaussian integration by parts and the weighted matrix spectral arguments are not claimed formally verified here. Independent audit should distinguish the exact LW nonvanishing from a quantitative Jacobian lower bound, and the \(o(N/\log N)\) bad-mass estimate from an \(o(1)\) bound. A relaxed *order-one* joint-return estimate for the actual metaplectic family still needs genuinely native information not captured by these static and averaged outputs.
