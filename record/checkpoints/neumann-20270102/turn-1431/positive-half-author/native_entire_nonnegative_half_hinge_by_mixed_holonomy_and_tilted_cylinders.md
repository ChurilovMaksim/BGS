# The entire nonnegative overhang sector of the physical half, including the earliest date

Let \(N=41^n,\ \tau=10^{-80},\ H=\log(3+2\sqrt2), L=\log N/H\), and \(R=\lfloor bN\rfloor\) be the actual macroscopic box of 65ef97c7 (2). The true single-endpoint profile \(a_{N,d}\) in that formula uses the **tilted equilibrium**, the original odd-comb phase, both sharp maximality failures and the exact positive exchange normalization of 45f85dec. For every physical \(5N/4\le m\le7N/4\), uniformly in integers \(|j|\le .02L\),
\[
 \boxed{\quad \sum_{1\le d\le .97L}\left|
 m^2\sum_{0\le r,s\le R}(r+s-d-j+1)_+\,
                 a_{N,d}(r)\overline{a_{N,d}(s)}\right|=O(N^{-.008}).\quad} \tag{1}
\]
In particular this is a signed erasure at the actual half thresholds \(j=0,1\), without an early cutoff at either end, extending the central-to-late wedge and allowing almost a whole Lyapunov time of short slips. Contributions on or immediately above the active hinge \(r+s=d+j\) are included. A finite-\(N\) area-versus-tilted *one-endpoint* comparison is essential: a per-entry absolute error on the scale of that hinge would not suffice. Negative \(r\) or \(s\) and larger slips are separate. We do not assert vanishing of the full unmarked union or of its no-flight complement.

## 1. The actual density has stronger rectangular regularity

Use the genuine normalized product chart \(\Psi_X(u,b)\) of the physical foliations on the fixed bounded covers of 11f97d1f §1 and bb7a85f5 §1. The chart and transverse unit vector fields \(V,W\) are \(C^{1,.995}\) there; signs may be fixed on each chart. Write \(\partial_u\Psi=B V(\Psi),\ \partial_b\Psi=C W(\Psi)\). Both speeds are uniformly positive \(C^{.995}\); no individual second pure derivative of the chart is assumed. The commuting mixed distributional derivatives of \(\Psi\) give
\[
  (\partial_b B) V(\Psi)-(\partial_u C)W(\Psi)
      =BC[DW\cdot V-DV\cdot W](\Psi).
\]
Testing against the dual frame is legitimate for derivatives of continuous functions, since the frame pulled back to the chart is \(C^1\). Hence \(\partial_b B,\partial_u C\) exist with jointly \(C^{.995}\) representatives. This weak identity implies the ordinary one-dimensional integral identity along every coordinate line by continuity. In particular for \(\alpha=.99\), the normalised area density
\[
 \rho_X=B C\,|\det(V,W)|\circ\Psi
\]
is bounded in the **mixed** norm \(C^\alpha_u(C^\alpha_b)\), uniformly on the fixed rectangles: besides the two ordinary differences this controls
\[
  |\Delta_{t,u}\Delta_{k,b}\rho_X|\le C |t|^\alpha |k|^\alpha .
\]
For \(B\) integrate \(\partial_b B\) and use its \(u\) seminorm, yielding \(C|k||t|^\alpha\); for \(C\) reverse the roles, and the frame determinant is \(C^{1,.995}\). The product rule including both cross terms proves the displayed estimate. A positive inverse or a fixed smooth function of a bounded positive density preserves this norm by the two-variable finite-difference chain rule. Independent bounded linear scalings of its two arguments also preserve it. This is stronger than joint \(C^\alpha\); an arbitrary rough amplitude of joint exponent .99 need not have this property. No assumption of smoother transverse conjugacy or of a \(C^2\) foliation has entered.

## 2. Two longitudinal oscillations on the *true* full interval

At a root \(X\in\mathrm{Fix}F^d\), use \(r_*=R_d(X)\ge5^d,\ l=1/R_t(X)\le1,\ v=Nl\), \(t\ge0\). Restrict initially to \(t,d\le C_0\log N\) for any fixed \(C_0\). In the exact primitive of 4d36fddb (2), put \(x=v u\). The integration is on one *full* unstable interval \(U=[-a_-,a_+]\) with both outer magnitudes bounded above and separated from zero, and the two physical signed stable intervals \(V\) separated from zero. The actual phase after removing \(v\) and the true half-density are
\[
 \phi(u,b)=\int_0^u\int_{b/r_*}^{b}\rho_X(lw,y)\,dy\,dw,\qquad
 A(u,b)=\sqrt{\rho_X(lu/r_*,b)\rho_X(lu,b)}.
\]
The three switch points at this same initial root are \(p=(lu/r_*,b),q=(lu,b/r_*),z=(lu,b)\). They and the bounded comparison rectangles are the original lifted ones; all \(d\) intermediate images from \(p\) up to \(q\) have uniformly bounded axes, also when \(t=0\). Actual period invariance as in 11f97d1f (4) gives
\[
 \phi_u=\int_{b/r_*}^b\rho_X(lu,y)\,dy,\qquad
 \phi_b=\int_{u/r_*}^{u}\rho_X(lw,b)\,dw .                                  \tag{2}
\]
On each physical stable sign \(|\phi_u|\ge c_0\), \(\phi_u^{-1}\) and \(A\) have uniformly bounded mixed norm. The first claim on the seminorm of \(\phi_u\) also follows by differentiating its integral in \(b\) and using the \(u\)-Hölder bound. For \(u\ne0\), \(\phi_b/u\) is uniformly positive and \(C^\alpha_b\) bounded above and below, even arbitrarily close to \(u=0\). Thus at fixed \(u\), for any \(C^\alpha_b\) density \(g\) on a signed \(V\)-interval, changing variable to \(\phi(u,b)/u\), and translating by half a wavelength with both hard faces retained gives
\[
 \left|\int_V g(b)e(\pm v\phi(u,b))db\right|
       \le C\|g\|_{C^\alpha_b}(1+v|u|)^{-\alpha}.                            \tag{3}
\]
The trivial bound is used at \(u=0\). The corresponding one-variable bound in \(u\) has \((1+v)^{-\alpha}\) uniformly in \(b\).

Here is the gain that cannot be obtained from joint Hölder regularity. At \(v\ge1\) set \(F=A/\phi_u\), on each sign separately. Extend in the \(u\) variable by clamping to the two endpoints, and convolve there at scale \(v^{-1}\); call the result \(F_*\). The extension preserves its \(C^\alpha_u(C^\alpha_b)\) norm. Uniformly in \(u\),
\[
 \|F-F_*\|_{C^\alpha_b}\le C v^{-\alpha},\qquad
 \|\partial_u F_*\|_{C^\alpha_b}\le C v^{1-\alpha}.
\]
Inside \(\int A e(\pm v\phi)\), the residual \((F-F_*)\phi_u\) can be bounded by (3). For \(F_*\phi_u\) integrate by parts once in \(u\), a valid ordinary integration since \(\phi\) is \(C^1\) and \(F_*\) smooth in \(u\). The interior derivative has the second displayed bound and is divided by \(2\pi v\); each genuine outer face has (3) and \(|u_*|\ge c_0\). Because \(\alpha<1\), \(\int_{-C}^{C}(1+v|u|)^{-\alpha}du\le C_\alpha(1+v)^{-\alpha}\). In particular
\[
 \left|\int_{U\times V} A\,e(\pm v\phi)\,du\,db\right|\le C(1+v)^{-2\alpha}. \tag{4}
\]
The same proof tolerates finite separate unstable sign intervals. There was no interface cut at \(u=0\), no independent signs on different roots, and no integration by parts across a discontinuous \(b\) indicator.

## 3. Retain the imaginary ground correction at early dates

Write \(h=1/N,\ s=\sqrt h,\ v_h=\Im(a_h-a_0)\), with \(a_h=\log\gamma_s\). In the *physical* base norm
\[
                 \|v_h\|_{C^\theta}\le C h,\qquad \theta=.985.               \tag{5}
\]
Here is a justification of this normalized estimate (uniform unnormalized Hölder continuity alone is insufficient). Use the actual transverse kernel of 3f4db4cf (W3), which is \(K_0+sK^{[1]}+O(s^2)\) in trace norm **uniformly on the fixed complex physical base strip** for real \(s\); by the Cauchy estimate on a smaller strip its full remainder has physical Lipschitz norm \(O(s^2)\). The graph for the normalized right vector is the smooth fractional-linear GC (5.1–5.9) on its fixed ball with denominator separated from zero. Its fibre Lipschitz constant is \(q<.172\) by (W4), uniformly in real base and small \(s\), and its finite derivatives in vector and kernel are uniformly bounded there. One can use the physical base \(F^{\pm1}\) directly: the adapted physical Lipschitz constant is \(\le\lambda+10^{-5}\), and \(q(\lambda+10^{-5})^{.985}<.981\). Equivalently pull back once to the bare chart using its near-one Hölder exponent. For clarity write \(T_s U(x)=g(K_s(x'),U(x'))\) at \(x'=F^{-1}x\), changing the choice of which endpoint labels the kernel if necessary. Iteration of the Hölder-seminorm recurrence gives the uniform bound on the graph of exponent \(\theta\): the coefficient multiplying the old seminorm is at most \(q\operatorname{Lip}(F^{-1})^\theta<1\). The base-dependent terms use the uniform kernel norm. At \(s=0\) the linearized graph map has sup contraction \(q\), and its Hölder estimate has this same leading coefficient plus \(C\) times the sup norm, by the already Hölder zero-parameter section and the smooth bounded fibre derivative. Thus \(I-DT_0\) has a bounded inverse in \(C^\theta\) (use a sufficiently small fixed multiple of the seminorm in the supremum-plus-seminorm norm). Solve for the coefficient \(U_1\) of \(s\) using \(K^{[1]}\). Substitution of \(U_0+sU_1\) gives residual \(O_{C^\theta}(s^2)\): this is a smooth bounded-derivative Nemytskii operation on the fixed ball and the full kernel remainder has that norm. The comparison with the exact graph first gives sup error \(O(s^2)\); its seminorm obeys \(q\operatorname{Lip}(F^{-1})^\theta[\mathrm{err}]_\theta+C\|\mathrm{err}\|_\infty+O(s^2)\) by the same uniform graph estimates. The scalar therefore has a \(C^\theta\) linear expansion and \(O_{C^\theta}(s^2)\) remainder. The normalized ground scalar is exactly even in \(s\) by GC (8.1)–(8.2); \(a_0\) is real. This proves (5) without a holomorphic Planck parameter or any nonphysical heat.

In the actual defect \(D_dv_h\) of bd53b09d (4), the past term is the difference of \(v_h\) on \(F^{-i}z,F^{-i}p\). For fixed \(b\), both points vary along bounded true unstable plaques as \(u\) varies. Their past mutual distance and their past coordinatewise Lipschitz constants in \(u\) are \(O(5^{-i})\) by the native arclength cone contraction and bounded original plaques. Hence the sum of past differences has supremum and \(C^\theta_u\) norm \(\le C h\), including the exact prefactors in the initial coordinates. For the future differences \(F^i z,F^i q\), use their bounded common stable plaque and vary \(b\) on stable plaques; their sum has supremum and \(C^\theta_b\) norm \(\le C h\). The finite short word on \(p\) has sup \(\le Cdh\) and \(C^\theta_b\) norm \(\le C(d+1)h\) (individual stable lengths contract). All claims on a varying coordinate concern only the specified direction. Expand the unit phase to its three linear terms, with uniform remainder \(O((1+d)^2h^2)\). Against \(A e(\pm v\phi)\) integrate the past term in \(u\) where \(b\) is separated from zero; integrate the future and finite terms in \(b\) using (3) with exponent \(\theta\), then the integrable bound in \(u\). Do not assign both high exponents to the full two-sided correction.

With \({\cal P}_X(t)\) denoting the *actual* positive-switch primitive in 4d36fddb (2), we obtain, also by the trivial small-\(v\) bound,
\[
 |{\cal P}_X(t)|\le C\min\left(v,\;
 v\{(1+v)^{-1.98}+(d+1)h(1+v)^{-.985}+(d+1)^2 h^2\}\right).              \tag{6}
\]
In particular all early dates including the genuine \(t=0,\ v=N\) are controlled: for \(1\le v\le N\) the right-hand side is at most \(C(1+d)^2v^{-.98}\). The per-root sum of \(\min(v,v^{-.98})\) on nonnegative dates is bounded by an absolute constant, since \(v\) decreases by a factor at least five at each date. We have not extended the bounded physical charts to negative \(t\).

## 4. Transfer the actual complex one-endpoint profile, before multiplying

For fixed \(C_0\), uniformly for \(0\le t\le C_0\log N,\ 1\le d\le C_0\log N\),
\[
 |a_{N,d}(t)-G_{d,h}(t)|\le C_{C_0}h^2\log(3N)\,W_d(t)+O_{C_0,M}(N^{-M}),
 \qquad W_d(t)\le C e^{(H+\eta)d/2} e^{-(H-\eta)t},\quad\eta=10^{-5}.      \tag{7}
\]
Here \(G_{d,h}\) is the original physical-area seam of bd53b09d, \(W_d\) its unsigned geometric half-density majorant, with no change in its actual annuli.

First observe the following *relative* finite-resolution comparison, which makes no total-variation assertion for complete Gibbs measures. On the common normalized mixing Markov code used by 65ef97c7 §2, take a centered cylinder of length \(J\le A\log(3N)\) and an auxiliary symbolic period \(P=\lceil B\log(3N)\rceil\). For each potential \(p_i,\ i=h,0\), the periodic probability of this cylinder differs from its stationary probability by \(O(\exp(CJ-cP))\) for \(P\) large compared to \(J\). This is the one-window version of the uniform positive periodic code estimate proved there: the indicator has symbolic Hölder norm \(e^{CJ}\); alternatively apply the cutoff-and-pin recurrence of its §2 retaining this cylinder instead of smoothing a geometric function. The cylinder lower Gibbs bound for each admitted word is \(c e^{-C'J}\) (uniform normalized potentials). Take \(B\) sufficiently large depending on \(A\) and any desired precision. On *each* of the positive auxiliary cycles the two weights before common normalization differ by a factor in \([e^{-CPh^2},e^{CPh^2}]\), since \(\|p_h-p_0\|_\infty=O(h^2)\) by 82698a05 and GC (8.7). The total periodic partition functions obey the identical bounds, irrespective of convention for additive potential constants (remove the common difference first). Hence on every such cylinder,
\[
               |\mu_h(C)/\mu_0(C)-1|\le C_A h^2\log(3N).
\]
Coding endpoints have null equilibrium mass; do this comparison on the symbolic side first. For a finite signed cylinder function the change of its integral costs this bound times its actual \(L^1(\mu_0)\) majorant. In the actual tests of 45f85dec §1, the number of deck branches, Hölder norms of the isolated signed weights including the odd \(N\)-th powers, and face condition numbers are polynomial for the fixed \(C_0\). Approximate each off its true collars by cylinders of length \(A\log N\); its oscillation there costs any prescribed \(N^{-M'}\) by choosing \(A\). First choose bare normal collars of width \(N^{-A'}\) to have total positive \(\mu_0\) error \(O(N^{-M'})\), using the Hölder physical-area covering and counting all branches, then choose \(A\) large enough for the union of touching cylinders to lie in the doubled collars. The same relative bound controls their \(\mu_h\) mass. This proves the claimed integrated comparison with the actual unsigned majorant rather than a polynomial supremum; all purely additive errors can be made arbitrarily small. The auxiliary \(P\) tests classical positive probabilities, not a short quantum period being substituted for the actual clock.

For completeness verify the normalization of (7). With \(f=-\tfrac12\log J^u F\), GC (9.5) gives exactly \(S_k(a_0-f-H/2)=0\) on every periodic orbit of the transitive Anosov map. All these real functions are Hölder. The scalar Livšic theorem gives a Hölder coboundary; e.g. apply the multiplicative theorem to its exponential and take a real log of the absolute transfer ([Kalinin, Annals of Mathematics 173 (2011)](https://annals.math.princeton.edu/2011/173-2/p11)). Direct telescoping in the two tails and the short sum shows \(D_e\) annihilates this coboundary, while \(D_e(H/2)=-eH/2\). Thus the zeroth positive weight in \(I_e\) is precisely \(\lambda^{-e/2}\sqrt{\operatorname{Jac}R_e}\) by bd53b09d (5). The actual imaginary factor is the same \(\exp(iD_ev_h)b_e^N\) in both fields. The remaining real local correction has size \(D_e\Re(a_h-a_0)=O_{C_0}(h^2\log(3N))\) on the admitted positive and negative normalization lifts, by the same true finite/past/future estimates of bd53b09d §3. Therefore
\[
 I_d(t)=\lambda^{-d/2}\{G_{d,h}(t)+O_{C_0}(h^2\log(3N)W_d(t))\}
                      +O_M(N^{-M}).
\]
In comparing the positive \(L_{-d}(-d),L_d(0)\), the corresponding unsigned area integrals after removing \(\lambda^{-e/2}\) are **equal**: the actual exchange, inverse branch and time slide of bd53b09d §2 carry exactly those two hard annuli and \(\sqrt{\rm Jac}\) into each other, not just comparable densities. Positive polynomial lower bounds for the denominators are in 45f85dec §2, also directly from an interior rectangle in area. Thus their ratio is \(\lambda^d[1+O_{C_0}(h^2\log(3N))]\). Taking its positive square root in \(a_{N,d}\) proves (7). The upper bound on \(W_d(t)\) follows from the actual bounded sign rectangles, their half-density formula in (2), \(R_t^{-1}\), \(R_d^{-1/2}\), and rooted count \(<e^{Hd}\); no dephasing of different roots was assumed. In particular (7) remains valid near the bottom of the hinge, where an \(N^2\)-rescaled preexisting two-end Gram error need not tend to zero.

## 5. True one-sided summation and exact boundary terms

Discard dates beyond \(T=\lceil K\log(3N)\rceil\) in the raw sum at arbitrary inverse power using the genuine positive-tail profile estimate 907d3fe2 (6), and choose this fixed \(K\) large enough also to make \(v(T+1)\) arbitrarily small. Do not cut negative labels away from a formerly two-sided contribution: (1) is precisely the originally restricted nonnegative square. Put \(c_d=(H+\eta)d/2\),
\[
 P_t=\sum_{F^dX=X}A_X(N)R_d(X)^{-1/2}{\cal P}_X(t),\qquad
 N G_{d,h}(t)=P_t-P_{t+1}
\]
by the exact physical identity 4d36fddb (3). On \(0\le t\le T\), (7) has total error in the \(N\)-rescaled profile at most \(C e^{c_d}\log(3N)/N+O(N^{-M})\). The \(\ell^1\)-norm of \(N G\) is \(O((1+d)^2 e^{c_d})\) by (6); hence replacing both factors in the bounded-date hinge costs at most \(O(e^{2c_d}(\log(3N))^C/N)\), after the bounded \(m^2/N^2\). Only the exact \(P_{T+1}\) at the terminal end needs to be removed at arbitrary accuracy to set \(P_{t>T}=0\).

For every integer \(k=d+j\) the one-sided double summation by parts is exactly
\[
 \sum_{r,s\ge0}(r+s-k+1)_+\,\Delta P_r\,\overline{\Delta P_s}
 =\sum_{\substack{r,s\ge1\\r+s=k}}P_r\overline{P_s}
   +2\Re\left(\overline{P_0}\sum_{s\ge\max(1,k)}P_s\right)
   +(1-k)_+ |P_0|^2,\quad \Delta P_t=P_t-P_{t+1}.                         \tag{8}
\]
This follows from the first forward value of the test minus the previous one in each index, with the original test retained when both indices are zero. In particular neither the boundary band nor the \(k<0\) intersection may be dropped.

We have \(|P_0|\le C(1+d)^2e^{c_d}N^{-.98}\) and \(\sum_{t\ge0}|P_t|\le C(1+d)^2e^{c_d}\). For every \(u\ge0\), on the retained range,
\[
 |P_u|\le C(1+d)^2 e^{c_d}N^{-.98}\exp(.98(H+\eta)u)
\]
because \(v^{-1}\le N^{-1}e^{(H+\eta)u}\); this is also a harmless upper bound when \(v<1\). Therefore the first term in (8) costs
\(C(1+d+|j|)^C e^{2c_d}N^{-1.96}\exp(.98(H+\eta)(d+j)_+)\); the other terms cost \(C(1+d+|j|)^C e^{2c_d}N^{-.98}\). At \(d\le .97L,\ |j|\le .02L,\ \eta/H<.000006\), the three exponent ceilings (ignoring logarithms) are respectively
\[
 -1.96+(.97+.98\cdot .99)(1.000006)<-.0197,\qquad
 -.98+.97(1.000006)<-.00999,\qquad
 -1+.97(1.000006)<-.02999 .
\]
All logarithmic factors, including the slip count, fit the claimed saving. This gives (1) as an actual per-clock result with the correct placements. Although \(s-d\) may be negative, (7) is the genuine balanced single-endpoint profile, not an illegal use of an above-half hypothesis at that signed length. No third-party comparator, arbitrary twisted origin, short-root phase cancellation, or smoothing of the actual hard flags is used. Absolute values are taken only after the signed two-calendar cancellation for each retained slip.
