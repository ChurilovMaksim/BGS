# Opposite-sign actual one-impulse pairs with rooted smooth geometric marks

**Claim:** BGS-TRACE-1142.

## 1. Statement

Use the original literal fixed map at \(\tau=10^{-80}\), zero character, odd \(N=41^n\), and TRACE-765's actual corrected coefficient \(c_{N,m}(X)=a_m(X)e(NA_m(X))e^{B_m(X)/N}\), \(a_m(X)=|\det(I-DF^m(X))|^{-1/2}\). At a fixed pulse date use the same one-impulse displacement \(v_m=(I-L^m)^{-1}e_2\bmod\mathbb Z^2\) as TRACE-801, giving source \(X=Hx\) and aligned partner \(Y=H(x+v_m)\) for \(x\in G_m\). The mark \(M(X,Y)\) is any fixed smooth test of finitely many actual date pairs relative to the pulse (for example a smooth near-diagonal spatial relation or an analytic Gaussian with fixed strength at selected dates). It can depend on the source, not just the winding difference; it need not have pointwise norm strictly less than one. Apply marks after aligning a chosen target re-root.

Let \(\mathcal Q_{N,m}\) consist of all \(m\) pulse dates and arbitrary target re-rootings, keeping distinct primitive geometric orbits, counted once by the first eligible witness if needed. For the canonical \(m\asymp N\) shell,
\[
 N^{-2}\sum_m w(m/N)\sum_{(x,y)\in\mathcal Q_{N,m}}
       \overline{c_{N,m}(Hx)}\,c_{N,m}(Hy)\,M(x,y;\text{witness})
          =O(N^{-\eta})=o(1) ,
 \tag{1}
\]
for some fixed \(\eta>0\). Marks may vary in a uniformly bounded smooth family with the same finite relative dates. This is genuinely the **opposite-sign** product, with nonzero convolution weights allowed to depend on the true root; no pressure-zero nonzero-action harmonic is imported. It strengthens the single-direction physical-area estimate W13 for smooth marks by two mixed finite-difference integrations. It is not the hard exactly-one mismatch selector of TRACE-801, and gives no conclusion for dense winding families or complete BGS.

## 2. Actual finite root sum and the retained feedback

Use the exact phase-difference, half-density and bilateral approximation of TRACE-801 §4 and physical_homoclinic_weights W6–W12. In physical coordinates the limiting partner is \(\Psi(X)=H(H^{-1}X+P_s e_2)\). The level-one action difference is \(B_0(X)+q_m^0+O(e^{-cm})\) modulo one, with a global real lift \(B_0(q,p)=q+b_0(q,p)\), \(\partial_q B_0\ge1/2\), and \(q_m^0\) independent of the source. The half-density ratio \(a_m(Y)/a_m(X)=\sqrt{J_\Psi(X)}+O(e^{-cm})\), retaining the actual area Jacobian. The finite partner converges exponentially to \(\Psi\) on this family, also on any fixed finite dates. Thus the rooted signed sum, apart from a unit scalar, equals the stability-weighted source sum with integrand
\[
 e(NB_0(X))\,\sqrt{J_\Psi(X)}\,M(X,\Psi X)\,e^{iD_b(X)/N},
 \tag{2}
\]
with absolute error \(O(N e^{-cm})\). If the action phase is represented in the conjugated convention use \(-B_0\) and opposite scalar; the bounds are unchanged.

The fibre correction is not dropped. TRACE-847 §2 gives a real \(b_\infty\in C^\beta\), some \(\beta>0\), with \(B_m(X)=i\sum_{j<m}b_\infty(F^jX)\) on every cyclic fibre. Thus \(D_b(X)=\sum_{j\in\mathbb Z}[b_\infty(F^j\Psi X)-b_\infty(F^j X)]\) is bounded and Hölder of some positive exponent \(\theta\); split into finite times with Hölder cost \(e^{C|j|}\) and the exponentially small homoclinic tails to verify this. The corresponding finite cycle difference divided by \(i\) differs from \(D_b(X)\) by \(O(e^{-cm})\), by the same centered homoclinic approximation. This yields exactly the feedback factor in (2).

The norm-uniform weighted periodic theorem (T) in weighted_periodic_equidistribution.md applies to (2) with any sufficiently small positive Hölder exponent. Its norm is \(O(N)\) (the only growing factor is the level-\(N\) phase), while the exact source weight is \(a_m^2\). Thus replacing the weighted sum by the physical area integral costs \(O(N e^{-cm})\), uniformly in the shell. No inverse regularity of the bare conjugacy is used in this transfer.

In the area integral expand \(e^{iD_b/N}=1+iD_b/N+O(N^{-2})\) uniformly. The explicit correction integral before multiplication by \(1/N\) is \(O(N^{-\theta'})\) for some \(\theta'>0\): at each fixed \(p\) use the monotone diffeomorphism \(q\mapsto B_0(q,p)\) of the real circle and the resulting uniformly Hölder density. Its \(N\)-th Fourier coefficient is \(O(N^{-\theta'})\) by the half-step translation difference. This accounts quantitatively for both feedback terms. It remains to estimate the leading integral with that factor set to one.

## 3. Product-leaf chart: two distinct nonstationary variables

Use the quantitative \(C^{1,\alpha}\) graph construction for the literal one-pulse offset, with \(\alpha=.9\) as in the independently audited same-sign note. The stable and unstable slope transforms have bare contraction bound \(\lambda^{-2}6^{1+\alpha}<.89\); the \(C^2\) perturbative derivative terms in W5 are negligible at the literal pin. The fixed bounded-interval leaf graphs have that same joint \(C^{1,\alpha}\) regularity.

In a local product chart use the **W6 forward convention** \(G=F^{-1}\), which has the same two invariant foliations as \(F\) but interchanges their stable and unstable labels. Label the positive-slope (unstable for \(G\)) leaf by its position \(v\) on a fixed vertical transverse line, and the negative-slope (stable for \(G\)) leaf by position \(u\) on that line (the corresponding momentum coordinates). Denote their graphs by \(U(Q,v)\) and \(S(Q,u)\). For \(0\le\tau_0\le1\) determine \(Q_{\tau_0}(u,v)\) by
\[
 U(Q_{\tau_0},v)-S(Q_{\tau_0},u)=\tau_0,\qquad
 X_{\tau_0}=(Q_{\tau_0},S(Q_{\tau_0},u)).
 \tag{3}
\]
This is exactly the W6 intersection family. \(X_0=X\), \(X_1=\Psi X\) modulo the declared deck, and \(B_0(X_0)=\int_0^1 Q_{\tau_0}\,d\tau_0\) up to a constant in the chart. The graphs exist through the whole bounded interval, including \(X_1\) even if it is outside the small source chart. As noted in W6, the denominator \(R=U_Q-S_Q\) is close to \(\sqrt2\). The transverse derivatives \(U_v,S_u\) are positive and uniformly bounded above and below by the fixed-interval scalar variation equation for the leaf ODE, starting at one on the fixed vertical line. Thus
\[
 Q_{\tau_0,u}=S_u/R>c,\qquad
 Q_{\tau_0,v}=-U_v/R<-c                       \tag{4}
\]
uniformly on any compact subchart, including all \(\tau_0\in[0,1]\).

In particular \(U_{Qv}\) and \(S_{Qu}\) are jointly \(C^\alpha\). For example \(U_Q=\ell_u(Q,U)\) for the actual positive-slope field in the W6 forward convention, and differentiating the leaf ODE once in \(v\) gives \(U_{Qv}=(\partial_p\ell_u)(Q,U)U_v\); the factors are \(C^\alpha\). Likewise \(U_{QQ},S_{QQ}\in C^\alpha\) by differentiation along the leaf equation. These are only first derivatives of the slope field. Differentiating (4) once in the **other** variable now gives \(Q_{\tau_0,uv}=Q_{\tau_0,vu}\in C^\alpha\), since all required factors are \(S_{uQ},U_{vQ},U_{QQ},S_{QQ}\), \(Q_u,Q_v\) and \(R^{-1}\). For example
\[
 \partial_v R=(U_{QQ}-S_{QQ})Q_v+U_{Qv},\qquad
 \partial_v S_u=S_{uQ}Q_v .
\]
No pure second transverse derivative and no third derivative of the phase is required. Put \(\mathfrak B(u,v)=B_0(X_0(u,v))\). It follows that \(\mathfrak B_{uv}\) is \(C^\alpha\), and each of \(\mathfrak B_u,\mathfrak B_v\) is bounded away from zero with the sign given by (4).

## 4. Mixed Hölder bounds for the amplitude and both inverse phase differences

Use the local mixed class \(\mathcal M_\alpha\): bounded functions with the two directional difference bounds \(O(|h|^\alpha),O(|k|^\alpha)\) and the mixed bound
\[
 |\Delta_{h,u}\Delta_{k,v} f|\le C |h|^\alpha |k|^\alpha .
 \tag{5}
\]
All bounds are on a slightly enlarged source rectangle. The class is an algebra by the finite product difference rule. Reciprocals bounded away from zero remain in it, since \(\Delta(1/f)=-\Delta f/[f\, f_{\rm shifted}]\) and the second difference uses only products of two single differences and one mixed difference. Smooth compositions on a fixed real compact range also remain in the class, by dividing their first differences and using the second derivative bound. Any jointly \(C^{1,\alpha}\) function is in the class, by integrating its directional derivative and taking an \(\alpha\)-Hölder difference in the other variable. The same proof applies if only one directional derivative exists and is Hölder in the other variable.

For the phase derivative \(\mathfrak B_u\), integrate its derivative in \(v\) and take a difference in \(u\) using \(\mathfrak B_{uv}\in C^\alpha\); this yields \(O(|k||h|^\alpha)\). The analogous bound for \(\mathfrak B_v\) is \(O(|h||k|^\alpha)\). Thus both phase derivatives are in \(\mathcal M_\alpha\), uniformly. This step checks the mixed differences needed for **both** phase denominators.

The area Jacobian of \(X_{\tau_0}(u,v)\) is
\[
 J_{\tau_0}=\left|\frac{U_v(Q_{\tau_0},v) S_u(Q_{\tau_0},u)}
                              {R(Q_{\tau_0},u,v)}\right|.
 \tag{6}
\]
This follows by differentiating \(P=S(Q_{\tau_0},u)\), taking the determinant and using (4). Since \(X_1=\Psi X_0\), the actual half-density measure \(\sqrt{J_\Psi(X)}\,dX\) becomes \(\sqrt{J_0J_1}\,du\,dv\). Each factor in (6) belongs to \(\mathcal M_\alpha\). For \(U_v(Q_{\tau_0},v)\) its \(u\)-derivative is \(U_{Qv}Q_{\tau_0,u}\), \(C^\alpha\) in \(v\); it is already Hölder in both variables. Integrating a difference in \(u\) and using this Hölder bound in \(v\) proves (5). For \(S_u(Q_{\tau_0},u)\) exchange directions. \(R\) composed with \(Q_{\tau_0}\) is jointly \(C^{1,\alpha}\). All \(J\)'s are strictly positive in a compact chart; take products, reciprocals and positive square roots in the mixed class. The fixed smooth mark \(M(X_0,X_1)\), even if it is a smooth function of finitely many fixed \(F\)-iterates of the two, is \(C^{1,\alpha}\) in these variables and so is in the same class. No derivative loss growing with \(m\) is involved.

Cover the physical torus by finitely many source charts and use a smooth physical partition of unity compactly supported inside them. Its pullback along \(X_0\) is \(C^{1,\alpha}\) with support compactly inside the product chart. Define \(A(u,v)\) to include this factor, the smooth mark and \(\sqrt{J_0J_1}\). Extend this amplitude by zero in the collar to the slightly enlarged rectangles; its mixed bounds are unchanged. The phase and denominators are needed only on a neighborhood of these supports and their small coordinate translates. Thus shifts introduce no boundary term at a chart seam, and no global single-valued lift of \(Q_{\tau_0}\) is required.

## 5. Two actual integrations by parts and shell count

Take \(h=k=\varepsilon/N\) with fixed small \(\varepsilon>0\). By (4), \(N[\mathfrak B(u+h,v)-\mathfrak B(u,v)]\) lies in a fixed interval \([c',C']\subset(0,1/4)\) and its \(v\) analogue in the negative interval. Their values in the mixed class are uniformly bounded, because they equal \(N\) times the integral of the corresponding phase derivative over an interval of length \(h\) or \(k\). Hence
\[
 D_u=e(N[\mathfrak B(u+h,v)-\mathfrak B(u,v)])-1,\qquad
 D_v=e(N[\mathfrak B(u,v+k)-\mathfrak B(u,v)])-1
\]
and their reciprocals have uniform mixed bounds and moduli bounded away from zero as applicable. This invokes the mixed-class check of Section 4, not merely separate Hölder estimates for the phase.

Transfer an exact \(u\) finite difference from \(e(N\mathfrak B)\) to \(A/D_u\). Then transfer the exact \(v\) difference from \(e(N\mathfrak B)\) to \(D_v^{-1}\Delta_{-h,u}(A/D_u)\). Compactly supported charts justify both index shifts. The final absolute integral is bounded by the \(L^1\) norm of
\[
 \Delta_{-k,v}\big[D_v^{-1}\Delta_{-h,u}(A/D_u)\big].
\]
The term differentiating \(A/D_u\) uses the mixed difference \(O(|h|^\alpha|k|^\alpha)\); the term differentiating \(D_v^{-1}\) is the product of \(\Delta_v D_v^{-1}=O(|k|^\alpha)\) and \(\Delta_u(A/D_u)=O(|h|^\alpha)\). Thus the leading area integral is \(O(N^{-2\alpha})=O(N^{-1.8})\). Together with Section 2, the entire rooted opposite-sign subtotal is \(O(N^{-1-\eta})\) for \(\eta=\min(2\alpha-1,\theta',1)>0\), uniformly in the shell.

Again primitive and distinct-geometric-orbit excisions and duplicate witness removal cost exponentially small absolute mass by the coset count of TRACE-801 and the uniform stability product \(O(5^{-m})\). In particular two distinct witness alignments impose \((L^j-I)x=a'-L^j a\), \(j\ne0\), with \(O(\lambda^{m/2})\) possible roots per duplicate. If a separate exact same-cyclic-code exclusion is wanted for this pulse, the TRACE-801 quarter-vertical argument gives the same exponential cost; the present theorem does not impose exactly-one mismatch. Exact cyclic invariance of \(a_m,A_m,B_m\) lets us take \(m\) pulse dates and \(m\) independent target re-rootings, carrying the smooth mark with the witnessing alignment. For marks varying with the date, use the separate uniform bound per witness, not equality of all marked sums. Multiplying by \(m^2\), summing \(O(N)\) clocks, and dividing by \(N^2\) proves (1).

A hard exactly-one mask is not in the mixed class. In chart coordinates the future and past cut families have opposite principal normal directions; their cross jump finite differences can sit at the critical order \(1/N\). This estimate does not remove that sharp boundary problem. No claim is made for growing marking dates or a varying test with unbounded chart norms.
