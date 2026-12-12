# Beyond the physical pressure clock: a power saving for the raw pinned trace

Registry: **BGS-TRACE-651**. Independently checked by two internal referees; no external refereeing.

12 December 2026. **Scoped project proof.** The map, quantizer, \(\tau=10^{-80}\), zero twist and all odd dimensions are the original ones. The proof uses an external theorem, Gaétan Leclerc, [*Fourier decay of equilibrium states and the Fibonacci Hamiltonian*, arXiv:2507.23731v2](https://arxiv.org/pdf/2507.23731v2), specifically Propositions 4.1–4.2 and Theorems 4.3 and 3.1. Its assumptions and the uniformity of the amplitude are treated in §2. No claim of formal verification of that preprint is intended.

## 1. Raw conclusion

Write \(p_m=\operatorname{Tr}U_N^m\), \(H=\log(3+2\sqrt2)\), \(\phi\) for physical log unstable expansion, \(P=p(1/2)=P_{\rm top}(-\phi/2)\), and \(\chi=-p'(1/2)\). There exist fixed \(a,b>0\) such that on every sufficiently large odd dimension
\[
 \boxed{\qquad |p_m|\le C N^{1-b}
             \quad(1\le m\le (1/P+a)\log N).\qquad}         \tag{L1}
\]
In particular the range **strictly exceeds** the entire consecutive window available from the exact absolute pressure estimate. Consequently for every integer start M and every length \(D\ge1\), with \(q=\lfloor(1/P+a)\log N\rfloor\),
\[
 \boxed{\qquad
 \frac{1}{DN^2}\sum_{m=M}^{M+D-1}|p_m|^2
       \le \frac{1+O(qN^{-b})}{q}+\frac1D .
 \qquad}                                                     \tag{L2}
\]
Thus for each continuous nonnegative weight u supported on a fixed positive Heisenberg band,
\[
 \limsup_N\frac{\log N}{N^3}\sum_m u(m/N)|p_m|^2
                 \le \frac{P}{1+aP}\int u(s)\,ds.            \tag{L3}
\]
This is a genuine reduction of the leading coefficient P in the all-start bound, using input not present in the old Gram prefix. It remains logarithmic, not of the predicted CUE order \(N^2\) in the unnormalized sum. Neither a numerical size of a nor a finite onset is asserted.

The key inequality is
\[
                            2P<\chi .                       \tag{L4}
\]
Indeed the pressure function of \(-t\phi\) is strictly convex, since the periodic expansions are not all equal for the pinned physical map (I, V and **nonlinear_bracket_pressure.md**). The tangent at \(t=1/2\) lies strictly below \(p(1)=0\) there. Both P and \(\chi\) are within \(10^{-59}\) of \(H/2,H\), respectively. The strict slack, however small, lets us transfer oscillating **pulse differences** to the equilibrium state already at \((\log N)/P\), and even slightly before. The cancellation uses a family growing as a small power of N, not a fixed number of translations.

## 2. Equilibrium Fourier input on this literal map

In the notation of **physical_homoclinic_weights.md** (W), let \(\mathscr H\) be the stationary conjugacy, \(S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\), and \(G=\mathscr H S\mathscr H^{-1}\); this is the smooth area-preserving classical map, inverse to the time direction F of global assignment I. We may use either \(T=G\) or \(T=G^{-1}\); write \(S_0=S\) or \(S^{-1}\) accordingly. The physical points on a periodic orbit do not change. The period sums of the unstable log expansion for T and its inverse agree, since the multipliers are reciprocal. Also the invariant-measure integrals agree, by the determinant-one identity in the invariant frames and invariance (the frame-area terms telescope). Entropies agree in both directions. Thus P, \(\chi\) and the half-potential equilibrium \(\mu\) are common to both. The torus is a mixing basic set for the smooth area-preserving Anosov map by the conjugacy.

We first check the necessary nonlinearity without assuming genericity. **The two invariant lines cannot both be \(C^2\).** Otherwise take oriented global \(C^2\) vectors U,V along them with \(\omega(U,V)=1\), \(\omega=dq\wedge dp\); orientation is available by the near-constant cones. There is a unique torsion-free connection preserving both lines and \(\omega\). In fact it has the form
\(\nabla U=\eta U,\ \nabla V=-\eta V\), and
\([U,V]=-\eta(U)V-\eta(V)U\) uniquely fixes the \(C^1\) one-form \(\eta\). The map G preserves the connection by uniqueness. Writing \(DG\,U=J\,U\circ G\) for the unstable vector, we get
\[
                         \eta-G^*\eta=d\log |J|.
\]
Thus \(d\eta\) is a continuous invariant two-form, a constant times \(\omega\) by transitivity. Stokes gives zero. The cohomology class of \(\eta\) is fixed by \(G^*\), which has no eigenvalue one on \(H^1(\mathbb T^2;\mathbb R)\) by conjugacy with S. Hence \(\eta=df\); \(\log |J|\) differs from \(f-f\circ G\) by a constant. This would force a single periodic expansion exponent, a contradiction.

Choose T so its stable distribution fails to be \(C^2\), in particular is not smooth. By Leclerc, Propositions 4.1–4.2 and Theorem 4.3, the quantitative nonlinearity hypothesis of his Theorem 3.1 holds for T and \(\mu\). More precisely Proposition 4.1 gives the failure of \(C^1\) for the stable derivative of the one-sided temporal distance on an unstable plaque; Proposition 4.2 gives the required directional regularity for the Jacobian observable; Theorem 4.3 is for the area-preserving surface basic set and **any** equilibrium state under consideration. Our potential is Hölder; it is not necessary to identify the half equilibrium with area or maximal entropy. We use the technical Theorem 3.1, not merely the maximal-entropy formulation at the front of the paper.

For a fixed sufficiently small \(0<\alpha<1/2\) this gives \(\rho_1,\rho_2>0\) with the following consequence. On a fixed coordinate patch, for \(g\) supported on a fixed compact subset K of that patch,
\[
 \left|\int e(N\psi)g\,d\mu\right|
          \le C_K\|g\|_{C^\alpha} N^{-\rho_2},
 \qquad e(t)=\exp(2\pi it),                                  \tag{L5}
\]
provided a real \(C^{1+\alpha}\) extension of \(\psi\) has norm plus \((\inf_K|\partial_u\psi|)^{-1}\le (2\pi N)^{\rho_1}\). Here the derivative is in the unstable direction of T. To check amplitude uniformity, take the Banach space of \(C^\alpha\) functions supported on K. The family of functionals \(N^{\rho_2}\int e(N\psi)\,\cdot\,d\mu\) over these phases is pointwise bounded on that space by Theorem 3.1, since its constant may depend on the amplitude but not on the allowed phase. Uniform boundedness gives (L5). We use a fixed finite partition of unity. For a circle-valued phase, take a real lift on each larger simply connected patch, bounded at one base point by 1, and cut off to extend smoothly in the \(C^{1+\alpha}\) class while leaving it unchanged near K. Integer N makes the exponent independent of the lift. These fixed extensions cost only a constant times one plus the derivative norm.

## 3. Single-pulse estimates at the shortened times

Choose \(\Lambda_-\) strictly between \(2/\chi\) and \(1/P\), close enough to \(1/P\) that \(\Lambda_- \log(5.8)>3/2\). This is possible by (L4) and the literal bounds of I §1. Fix \(\Lambda_+>1/P\), say \(2/P\). Work for
\[
                   \Lambda_-\log N\le m\le\Lambda_+\log N.
\]
Let \(\Gamma_m=\mathrm{Fix}(S^m)\), \(x=\mathscr H z\) for \(z\in\Gamma_m\), and write \(\beta(z)\) for the exact rooted coefficient. For this proof set
\[
   w(z)=|\beta(z)|/\sum_{\Gamma_m}|\beta|,\qquad
   \zeta(z)=\beta(z)/|\beta(z)|,\qquad
   d_m=(S^m-I)^{-1}(0,1)^t,\quad d=(1/\sqrt2,-1/2)\pmod1.
\]
These weights are nonzero for the present large m by the relative scalar estimate below. The leading positive law, pressure normalization and the phase are read directly from **physical_dense_guarded_core_20261202.md**, “Physical inputs and uniformity”, using the per-period formulas in **gaussian_cocycle_and_modulus.md** (4.8), (5.11), (6.1), (8.6)–(8.7), (9.5). Explicitly,
\[
 |\beta(z)|=e^{-S_m\phi(x)/2}
                (1+O(m/N^2+e^{-c m})),\qquad
 \sum_{\Gamma_m}|\beta|=e^{mP}(1+O(m/N^2+e^{-c m})).           \tag{L6}
\]
The pointwise real scalar perturbation is \(O(N^{-2})\) per date, the imaginary perturbation \(O(N^{-1})\), and the transverse part costs \(O(.209(.174)^{m-1}/(1-.0002)^m)\) relatively. These are the per-edge and per-sector estimates, not a substitution into a conclusion restricted to Heisenberg times. The positive classical partition sum follows from **weighted_periodic_equidistribution.md** §§2–5 for the normalized half potential as in I §1.

Use the smooth physical maps of W7–W8:
\[
      R_+=\mathscr H(z\mapsto z+d)\mathscr H^{-1},
      \quad R_-=R_+^{-1},\quad R_0=\mathrm{id},\quad
      B_+=B,\quad B_-=-B\circ R_-,\quad B_0=0 .
\]
Here and below “smooth” for the homoclinic objects only means \(C^{1,1/2}\); \(B(q,p)=q+\) a periodic correction. Put \(J_e=|\det DR_e|\) for \(e=0,+1,-1\). By the near-translation estimates of W §§2–3 we have
\[
        \tfrac9{10}\le J_e^{1/2}\le\tfrac{11}{10}.
\]
For some constant \(c_1>0\), uniformly on all rooted points, one has
\[
 \begin{split}
 \mathscr H(z+e d_m)&= R_e x+O(5.8^{-m}),\\
 \frac{w(z+e d_m)}{w(z)}
                 &=J_e(x)^{1/2}(1+O(N^{-c_1})),\\
 \frac{\zeta(z+e d_m)}{\zeta(z)}
                 &=e\big(N[B_e(x)+e C_m]\big)(1+O(N^{-c_1})).
 \end{split}                                                 \tag{L7}
\]
The e in \(e(\cdot)\) denotes the exponential, the pulse label in these formulas is \(e\in\{-1,0,1\}\), and \(C_m\) is a real pulse constant independent of z.

Here are details of the rates, particularly important at these short times.

* \(d_m=d+O((3+2\sqrt2)^{-m})\) on the torus. The conjugacy in W4 is Hölder with exponent \(\log(5.8)/H\), by **exact_homoclinic_potential.md** §1 and §3's bound on u, since the second component in W4 also uses only smooth functions and \(u\circ S\). This proves the first estimate.
* W10–W11 give the squared leading ratio \(J_+(x)+O(e^{-cm})\), using the periodic unstable determinant and its backward/forward holonomy products. Indeed the factors \(1-e^{-S_m\phi}\) tend uniformly to one exponentially and W11 is the **Jacobian**, not its inverse and not a constant. Use (L6) and invert after translating to obtain either direction. The sign of the orientation of T does not affect the periodic weight.
* The exact effective action shift, with the odd comb half-sign, for \(+d_m\) is \(q_{\rm bare}+Q_m(d_m)+D_m(z)\) modulo one, by **paired_character_identity.md** P5–P6, **exact_homoclinic_potential.md** H1–H4 and the explicit parity check of **physical_dense_guarded_core_20261202.md**. W7 identifies \(q_{\rm bare}+D_\infty(z)=B(x)\). Use specifically the **full-period** estimate \(|D_m-D_\infty|\le C\,5.8^{-m}\) in **phase_map_frostman.md** §1 (the weighted periodic source resolvent of **winding_defect_locality.md**, not a crude centered sum truncated at half period). Thus the scaled phase error is \(O(N5.8^{-m})\), a negative power by the choice of \(\Lambda_-\). Adding the quantum scalar difference costs \(O(m/N+e^{-cm})\). For the minus pulse invert at \(z-d_m\) and use the first estimate and the Lipschitz bound on B, with the same \(O(N5.8^{-m})\) loss. This proves (L7).

## 4. Ordered pulse products and their transverse phases

For a word \(\epsilon=(\epsilon_0,\ldots,\epsilon_{r-1})\in\{-1,0,1\}^r\), \(1\le r\le c_*\log N\) with \(c_*>0\) sufficiently small, put
\[
 d_\epsilon=\sum_{j=0}^{r-1}\epsilon_j S_0^{-j}d_m\in\Gamma_m,\quad
 x_0=x,\quad x_{j+1}=T R_{\epsilon_j}x_j,\qquad
 A_\epsilon(x)=\prod_{j=0}^{r-1}J_{\epsilon_j}(x_j)^{1/2},
 \quad \Psi_\epsilon(x)=\sum_{j=0}^{r-1}B_{\epsilon_j}(x_j)\pmod1 .
\]
Successive pulse insertion using (L7) gives
\[
 \begin{split}
 w(z+d_\epsilon)/w(z)
       &=A_\epsilon(x)(1+O(e^{Cr}N^{-c_2})),\\
 \zeta(z+d_\epsilon)/\zeta(z)
       &= e\left(N[\Psi_\epsilon(x)+C_m\textstyle\sum\epsilon_j]\right)
                                  (1+O(e^{Cr}N^{-c_2})).
 \end{split}                                                 \tag{L8}
\]
Indeed the bare orbit at step j before the pulse is exactly \(S_0^j(z+\sum_{i<j}\epsilon_i S_0^{-i}d_m)\). Each phase and modulus is cyclically invariant on a bare orbit up to the retained per-sector errors (the effective action and the scalar cyclic sums are invariant). The discrepancy of its physical image from \(x_j\) is \(O(e^{Cr}5.8^{-m})\) by the first estimate of (L7) and bounded Lipschitz propagation. This costs \(O(N e^{Cr}5.8^{-m})\) in the phases and \(O(e^{Cr}5.8^{-m/2})\) in the logarithmic amplitudes, allowing an increased C. This proves (L8) with a fixed \(c_2>0\). Choose \(c_*\) after all such fixed exponential constants.

We have \((9/10)^r\le A_\epsilon\le(11/10)^r\), and the \(C^\alpha\) norms of \(A_\epsilon\) and its inverse and local \(C^{1+\alpha}\) lift norms of \(\Psi_\epsilon\) are \(\le e^{Cr}\), increasing C. These follow by composing r fixed \(C^{1,1/2}\) maps: the Lipschitz factors grow only exponentially, and the derivative Hölder seminorm obeys \([D(f\circ g)]_\alpha\le [Df]_\alpha\operatorname{Lip}(g)^\alpha\|Dg\|_\infty+\|Df\|_\infty[Dg]_\alpha\) for a fixed outer map f. Local lifts are normalized as in §2.

For every nonzero word,
\[
                         |\partial_u\Psi_\epsilon|\ge c>0
                          \quad\text{everywhere}.             \tag{L9}
\]
In fact \(R_\pm\) send unstable leaves to unstable leaves: bare translation does so for the linear automorphism, \(\mathscr H\) sends the linear leaves to the physical ones, and \(R_\pm\) themselves are \(C^1\) diffeomorphisms. This holds in either time direction. Use a vector along the unstable line with q-component one, which exists globally by W5. In this normalization the expansion under T is \(>5\) in absolute value by the near-cat bounds. The factor under \(R_\pm\) is between .99 and 1.01 by W7–W8's derivative bounds. Each successive propagated vector thus grows by at least 4. In this same normalization each nonzero \(B_{\epsilon_j}\) has unstable derivative of absolute value in \([.9,1.1]\). At the last nonzero index the corresponding term dominates all earlier ones: after dividing by the absolute propagated q-component there, its magnitude is at least .9 and the sum of earlier magnitudes at most \(1.1\sum_{s\ge1}4^{-s}=1.1/3\). The conversion to a Riemannian unit vector is uniformly bounded. This proves (L9) without differentiating \(\mathscr H\).

## 5. A relative cylinder comparison with strict room

For the amplitudes \(a=A_\epsilon/A_\nu\) for any two words as in §4, and \(\epsilon\ne0\), we claim
\[
    \left|\sum_{z\in\Gamma_m}w(z)
                   a(\mathscr H z)e(N\Psi_\epsilon(\mathscr H z))\right|
                           \le C e^{Cr}N^{-c_3}                 \tag{L10}
\]
for some \(c_3>0\). The estimate is uniform in the two words. First, for the stationary integral, the assertion follows from (L5) and (L9), taking \(c_*\) sufficiently small that \(e^{Cr}\) times all fixed chart factors lies within the admissible phase size. We next transfer it to the periodic law. The transfer cannot be deduced from qualitative weak convergence against a fixed test.

Choose \(\ell_0>1/\chi\) such that \(2\ell_0<\Lambda_-\), using (L4), and let \(\ell=\lfloor\ell_0\log N\rfloor\). Take a fine genuine mixing Markov coding of T. For the potential \(-\phi/2-P\), the mass of **each** specified centered word \([-\ell,\ell]\) in normalized symbolic period m differs from its stationary mass by a relative \(O(e^{-c(m-2\ell)})\). This is the one-block cyclic Gibbs comparison of **weighted_periodic_equidistribution.md** and **physical_dense_guarded_core_20261202.md**, with a free gap \(m-2\ell-1\gg\log N\). To recall the uniformity, pass to normalized one-sided weights, so for the word w the transfer operator \(v\mapsto a_w(\cdot)v(w\,\cdot)\) has norm \(O(\mu_{\rm sym}[w])\) by bounded distortion and positive terminal masses. Cut the gap in the middle, imposing periodic closure by a representative successor for each starting symbol and the exponential seam ratio of the cyclic to the line weight. This ratio depends up to \(O(e^{-c(m-2\ell)})\) on only the first and last \(\lfloor(m-2\ell-1)/5\rfloor\) letters. Expand their indicators and apply the rank-one mixing estimate on both remaining gaps adjacent to w. Each error retains the product of all three word probabilities times the exponentially small gap error. Summing over the endpoint words costs a constant. The main coefficient of \(\mu_{\rm sym}[w]\) is the same for all w, hence disappears upon normalization. The geometric boundary error is \(O(e^{-cm})\) in total normalized mass by I §1's classical argument, and (L6) changes the normalized symbolic weights only by \(O(m/N^2+e^{-cm})\) relatively.

By the stationary large-deviation bound for the fixed half potential (I §4), except on words of stationary probability \(O(N^{-c})\), the forward and backward expansion sums of length \(\ell\) at the center exceed \((1+\eta)\log N\), for some fixed \(\eta>0\). This uses \(\ell_0\chi>1\) and bounded variation of these sums on the word; hence the assertion holds for every extension of a good word. The same probability bound holds on the symbolic periodic side by the relative comparison. By III (17), valid also with time reversed, the physical diameter at the center of a good word is \(\le C N^{-1-\eta}\). Thus the oscillation of \(a\,e(N\Psi_\epsilon)\) there is bounded by
\[
        C e^{Cr}\left(N^{-\alpha(1+\eta)}+N^{-\eta}\right).
\]
On bad words use \(e^{Cr}\) as a sup bound. The one-block comparison applied to representatives now gives a transfer error \(O(e^{Cr}N^{-c})\). This proves (L10) after taking the smaller exponent. The gap here comes from the **half-equilibrium expansion**, not the weakest pointwise expansion or the topological entropy.

## 6. A weighted translation square and the clock band

Set \(r=\lfloor c_*\log N\rfloor\), \(\mathcal D=\{0,1\}^r\), \(K=2^r\). For \(a\in\mathcal D\) define
\[
                         v_a(z)=
     \frac{w(z+d_a)}{w(z)}\zeta(z+d_a).
\]
Translation permutes \(\Gamma_m\), so every \(v_a\) has expectation \(\sum_z w(z)\zeta(z)\) under w. For the diagonal,
\[
 \sum_z w(z)|v_a(z)|^2
 \le \sup_z\frac{w(z+d_a)}{w(z)}
                   \sum_z w(z+d_a)
 \le 2(11/10)^r                                                 \tag{L11}
\]
by (L8). If \(a\ne b\), put \(z'=z+d_b\), \(\epsilon=a-b\); then exactly
\[
 \sum_z w(z)v_a(z)\overline{v_b(z)}
   = \sum_{z'} w(z')\,
         \frac{w(z'+d_\epsilon)}{w(z'-d_b)}
             \zeta(z'+d_\epsilon)\overline{\zeta(z')}.
\]
By (L8) the new amplitude is \(A_\epsilon/A_{-b}\) up to a uniformly negligible relative error; the phase is given by \(\Psi_\epsilon\) times a constant phase, with the reported error. Thus (L10) bounds this correlation in modulus by \(C e^{Cr}N^{-c_4}\), for some \(c_4>0\). There is no replacement of the half-density by 1. We need not assume a distinct-displacement count: every off-diagonal difference word is nonzero, giving (L9) and the bound just proved. Alternatively the elementary \(\lambda>3\) polynomial separation in **physical_dense_guarded_core_20261202.md** applies after rotating the large blank interval.

Cauchy–Schwarz on the average over the K translations now gives
\[
 \frac{|p_m|^2}{(\sum|\beta|)^2}
      \le \left\|K^{-1}\sum_{a\in\mathcal D}v_a\right\|_{L^2(w)}^2
      \le 2(11/20)^r+C e^{Cr}N^{-c_4}.
\]
All positive rate constants were fixed independently of \(c_*\); choose it sufficiently small to absorb the last exponential loss. By (L6), for some \(b_0>0\),
\[
             |p_m|\le C e^{Pm}N^{-b_0}
          \quad(\Lambda_-\log N\le m\le\Lambda_+\log N).       \tag{L12}
\]
For \(m<\Lambda_-\log N\), the uniform absolute estimate \(|p_m|\le C e^{Pm}\) already gives a power saving over N since \(\Lambda_-<1/P\). For bounded m one may use the finite-clock Gaussian bounds directly; no division by a small sector amplitude was used there. Choose \(a>0\) so \(1/P+a<\Lambda_+\) and \(Pa<b_0/2\), and take \(b<\min(1-P\Lambda_-,b_0/2)\). This proves (L1), for the complete raw trace including repeated roots.

Finally give matrices the normalized Hilbert–Schmidt inner product. For an arbitrary block of \(r'\le q\) consecutive integer clocks the Gram of the \(U_N^j\)'s is the identity plus a matrix of row sums in absolute value \(O(r'N^{-b})\), by (L1) at the nonzero differences. Testing its frame against the identity matrix gives
\[
                 \sum_{\rm block}|p_j/N|^2
                      \le1+C r'N^{-b}.
\]
Divide into blocks of q and one possible shorter block to get \(\lceil D/q\rceil/D+C N^{-b}\), proving (L2). Step-function upper approximation of u now yields (L3). This argument requires no averaging of couplings, dimensions or twist phases, but the conclusion about Heisenberg clocks is a **band upper bound** rather than a pointwise improvement there.
