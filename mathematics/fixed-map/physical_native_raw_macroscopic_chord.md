# Macroscopic chords at the original coupling: off-diagonal coherent tomography from displaced periodic closures

12 December 2026. Working proof for independent review. Continue X = **bgs_20261212_raw_displaced_saddle.md**, T, B, W, R and their inputs. Here \(F\) always denotes the original physical map, \(L=\left(\begin{smallmatrix}3&-4\\-2&3\end{smallmatrix}\right)\), \(H L=F H\), \(Z_m=\operatorname{Fix}(L^m)\), \(U=U_N\), \(s=\sqrt h=(2\pi N)^{-1/2}\), and \(e(v)=\exp(2\pi i v)\). Use odd \(N\to\infty\), \(m\asymp N\). Coordinates on phase space are \((q,p)\), \(J_0(q,p)=(-p,q)\), \(\Omega(v,w)=v_q w_p-v_p w_q\). Use OT (6.1)'s symmetric phase convention for \(\varphi_z\).

## O1. Formula and scope

Fix a compact set of real displacements, say \(\|t\|_\infty\le2\); any fixed bound works. Put \(t=k/N\), \(k\in\mathbb Z^2\). Let \(Z_t(X)\) be the initial point of the displaced closure
\[
        z_{j+1}=F(z_j+\mathbf1_{j=0}J_0 t),
       \qquad z_m=z_0+(L^m-I)X,\qquad X\in Z_m,                             \tag{O1}
\]
written on consistent lifts. Each X gives exactly one such orbit, and their initial points run once over all fixed points of \(F^m\circ T_{J_0t}\) on the torus, where \(T_v\) denotes translation by v. This is a closure with **one** displacement before the first step, not repeated displacement on every step. Define the transported weights by
\[
    \beta^k(X)=\beta(HX)\,e(k\cdot HX)\,
                    \exp\!\big(i S_m(t,X)/h\big)\,R_{s,m}(t,X).             \tag{O2}
\]
Here \(S_m\) and R are X3–X6's real displaced critical value and quotient of centered transverse traces, extended to the specified compact displacements below. Thus this expression uses the original rooted coefficients and their unchanged normalization; it is also exactly the sector coefficient of the return **with the one Weyl insertion** \(W_k\). These factors must not be omitted. The additional phase need not be slowly varying.

Write \(r_u,r_s\) for the physical unstable and stable slopes of T and set
\[
   D_z^t(\xi)=\frac{(\xi_q+r_u(z)\xi_p)
                          (\xi_q+r_s(z+J_0t)\xi_p)}
                         {r_s(z+J_0t)-r_u(z)},\qquad
   b^k_l=N^{-1}\operatorname{Tr}(U^m W_k W_l).
\]
For every Schwartz K on \(\mathbb R^2\), let \(K_N\) denote its usual periodization at \(\sqrt N\) as in X. Uniformly in k in this range, the observation center z, and m,
\[
 \boxed{\displaystyle
 B^k_{K,m}(z):=\sum_{X\in Z_m}\beta^k(X)K_N(Z_t(X)-z)
  =\sum_{l\in\mathbb Z^2} b^k_l e(-l\cdot z)\widehat K(l/\sqrt N)
                   e^{-i\pi D_z^t(l/\sqrt N)}+O_K(N^{-\eta}).}             \tag{O3}
\]
Here and below \(\eta>0\) can be taken fixed. The field is uniformly \(O_K(1)\) and satisfies (X2)'s mean-square clock bound with the supremum over k and z **outside** the average. In particular the compensated packet
\[
     \widehat K^{z,t}(\xi)=e^{-\pi|\xi|^2/2+i\pi D_z^t(\xi)}
\]
reads the off-diagonal matrix element
\[
 \boxed{\displaystyle
    B^k_{K^{z,t},m}(z)
      =\langle\varphi_z,U^m W_k\varphi_z\rangle+O(N^{-\eta})
      =e(k\cdot z/2)\langle\varphi_z,U^m\varphi_{z+J_0t}\rangle
                                              +O(N^{-\eta}).}              \tag{O4}
\]
In fact the first error in (O4) can be sharpened for a slightly different **root-dependent** Gaussian, as specified in O6. Neither (O3) nor (O4) asserts smallness of an individually prescribed matrix element. The area-mean comparison (F1) for \(k=0\) used the commutant; no such comparison for general k is inferred here.

## O2. A global coding through the displacement

Write the equivariant physical lift as \(F(x)=Lx+f(x)\). On a complex base strip of width \(10^{-6}\), f has sup norm \(<10^5\tau\) by W §2; it is periodic, with \(\tau=10^{-80}\). Set \(a_*=1/100\) and use the Fourier algebra \(\mathcal A_{a_*}\) from X2. There are continuous lift-equivariant homeomorphisms
\[
 H_j^t(X)=X+c_j(t)+u_j^t(X), \qquad
 H_{j+1}^t(LX)=F(H_j^t(X)+\mathbf1_jJ_0t),
       \quad \mathbf1_j=\mathbf1_{j=0\bmod m},\quad H_{j+m}^t=H_j^t.          \tag{O5}
\]
In particular \(Z_t=H_0^t\) on \(Z_m\). With \(|j|_m\) the cyclic distance to zero,
\[
  |c_j(t)|\le C |t|2^{-|j|_m},\quad
  \|u_j^t\|_{\mathcal A_{a_*}}<10^{-30},\qquad
  \|u_j^t-u\|_{\mathcal A_{a_*}}\le C |t|2^{-|j|_m},
                      \qquad H(X)=X+u(X).                                \tag{O6}
\]
The estimates and analytic continuations hold on a fixed small complex neighborhood of the real compact set (for the first inequality use the same linear extension).

Here is the construction. In local frames let
\[
             (\mathscr L w)_j=w_{j+1}\circ L-Lw_j .
\]
On the cyclic space with norm \(\max_j 2^{|j|_m}\|w_j\|_{\mathcal A_{a_*}}\) the inverse has norm \(<100\). In fact write the stable component as a past sum of the respective components of the forcing \(g_{j-d}\circ L^{-d}\) with coefficients \(\lambda^{-(d-1)},\ d\ge1\), and the unstable component as the negative future sum of \(g_{j+d}\circ L^d\) with coefficients \(\lambda^{-d-1},\ d\ge0\), where \(\lambda=3+2\sqrt2\). Projection norms are \(<3\) and \(2\cdot7^{a_*}<\lambda\). This works also without the date weight and on bounded two-sided real vector sequences with the base pullbacks suppressed. Apply the inverse first to \(g_j=\mathbf1_j L J_0 t\) to give the constant vectors \(c_j(t)\). Thus
\[
                 c_0(t)=(I-L^m)^{-1}L^m J_0t.
\]
Next solve
\[
       \mathscr L u^t = \big(f(\mathrm{id}+c_j(t)+u_j^t+
                                                     \mathbf1_j J_0t)\big)_j .
\]
The same Fourier shift estimate as in X2 bounds the right-hand side and its Lipschitz constant in the shift by \(10^{-35}\) on \(\max_j\|u_j^t\|_{\mathcal A_{a_*}}\le10^{-8}\), provided \(\max_j|\operatorname{Im}(c_j+\mathbf1_j J_0t)|<10^{-8}\); real shifts are unrestricted. For instance use four contour shifts by \(5\cdot10^{-7}\), sum the bound \(10^5\tau(1+|l|_1)^{a_*}(1+2\pi|l|_1)e^{-2\pi(4\cdot10^{-7})|l|_1}\), and apply the algebra power series. The unweighted contraction constructs \(u^t\) and identifies \(u^0=u\) by uniqueness. The difference equation in the date-weighted norm then gives (O6); the extra forcing uses only the linearly bounded \(c_j(t)+\mathbf1_j J_0t\). Analyticity in t follows by iteration in the indicated complex neighborhood.

To check the homeomorphism assertion without a seam assumption, take any real lifted two-sided orbit \(y_j\) of the periodic pulse rule. It has a unique expression \(y_j=X_j+c_j+w_j\), with \(X_{j+1}=LX_j\) and bounded \(w_j\), because the recurrence
\(w_{j+1}-Lw_j=f(y_j+\mathbf1_jJ_0t)\)
has a unique bounded solution by the same inverse. Given \(X_j\), the nonlinear recurrence for that bounded correction is a contraction, and (O5) supplies its solution. This gives a bijection of lifts, descending by lattice equivariance; the maps on the torus are continuous bijections on a compact space. The periodic intertwining now gives
\(F^m\circ T_{J_0t}\circ H_0^t=H_0^t\circ L^m\)
exactly on lifts. In particular a fixed winding gives a unique initial point, and the quotient winding labels give precisely (O1). No choice of nearest representative or differentiability of H has been assumed.

## O3. Original weights, contour ratios and the torus seam

For \(X\in Z_m\), the pre-pulse positions in (O1) differ from the old lifted positions by
\[
             d_j=(H_j^t(L^jX)-HL^jX)_q .
\]
The displaced edge base is \(E_j+(d_{j+1},d_j-\mathbf1_j t_p)\). These d are exactly stationary in (X3), since the generated edge
\[
 {\cal S}^t(Q,q)={\cal S}(Q,q-t_p)+t_q(q-t_p/2)
\]
at the pulse, and the original edges elsewhere, generate the orbit in (O1). The second derivatives are uniformly close to the bare Hessian, so the cyclic Hessian is strictly negative definite; no other real stationary point occurs. The real re-centering and translated Gaussian regularization of X3 therefore prove (O2) for every allowed k, not only for a shrinking displacement. The winding, deck signs and common trace scalar are those in (R6)–(R7), since the integer Weyl insertion preserves each comb fibre.

Here are details on the size of the transverse ratio. For every date in its local frame, the new base before F is \(\mathrm{id}+c_j(t)+u_j^t+\mathbf1_jJ_0t\). By the same strip substitution as in W and (O6), the centered transverse kernels are within \(10^{-4}\) of the reference Gaussian in trace-class Wiener norm for all sufficiently small s. In detail the real translations cost one on Fourier modes, the remaining nonconstant correction has norm \(<10^{-30}\), and a small complex neighborhood of t is allowed as in O2. The Hessian deviations at scale zero have algebra norm \(<10^{-30}\) by the edge Cauchy bound of X2 on the physical strip. The Gaussian-parameter polydisc and \(10^{12}\) trace-class bound of D0 §2 in W, with Cauchy coefficient bound \(10^{12}100^{|j|}\), still give a perturbation \(<10^{-8}\); (W3) handles nonzero scale. Hence the cyclic, possibly date-dependent graphs obey (W4); the \(L\) shift is isometric in ordinary Wiener norm. The difference between these kernels and the old ones is \(\le C |t|2^{-|j|_m}\) by the substitution derivative estimate and (O6). Summing the graph difference inequalities over j and using the contraction constant \(<.172\) gives the same \(O(|t|)\) total bound for section differences, hence for the sum of the norms of the differences of \(\log\gamma_j\). Each cyclic trace divided by its **own** product of scalars is \(1+O(.22^m)\). Consequently \(R_{s,m}^{\pm1}\) in (O2) are bounded uniformly in \(\mathcal A_m\) on the compact t set. Equation (X5)'s real phase at this t has bounded \(\mathcal A_{a_*}\) norm before division by h: use the integral Hessian bound on each real shifted edge, (O6) and the shortest signed powers as in X2. In particular the scalar correction **before** insertion of the oscillatory phase is controlled; the oscillatory phase itself need not have unit Wiener norm.

For completeness, the torus seam of the displacement is exact. For \(a\in\mathbb Z^2\) put \(\delta=(I-L^m)^{-1}L^m J_0a\in Z_m\) modulo the lattice. Then
\[
 \begin{split}
    Z_{t+a}(X)&=Z_t(X+\delta)\pmod{\mathbb Z^2},\\
    \beta^{k+Na}(X)&=\epsilon(k,a)\beta^k(X+\delta),\\
    \epsilon(k,a)&=(-1)^{a_q k_p+a_p k_q+N a_q a_p}.
 \end{split}                                                               \tag{O7}
\]
The first identity follows by the unique winding, since the translated lift adds \(L^mJ_0a\) to the final point. For the second, take any return character \(\theta=(\alpha,\delta_0)\), with winding character \(\chi_\theta(X)=e(\theta\cdot(L^m-I)X)\). In R2's comb \(v_{j+N}=e(-\alpha)v_j\); direct evaluation gives
\[
       W_{k+Na}=\epsilon(k,a)e(\theta\cdot J_0a)\,W_k.
\]
Indeed the sample point is \((j+\delta_0)/N\) and the midpoint is the ordinary, not modular, half shift. Since \(\theta L^m=\theta\bmod\mathbb Z^2\) in row notation, the character factor is \(\chi_\theta(-\delta)\). Apply (R6) with its same scalar for both insertions and use uniqueness of the finite Fourier expansion. This proves (O7); on the zero character only the sign remains. In particular no independent sectors are manufactured by choosing a different torus representative of a macroscopic chord.

## O4. Relative carrier and its two endpoint slopes

In (R6) insert \(W_k W_l\), in this order. Write its sector coefficient as \(\beta^{k;l}\). Thus
\[
        \beta^{k;l}=e([k,l]/(2N))\beta^{k+l},
         \qquad [k,l]=k_p l_q-k_q l_p ,
\]
and the all-character trace is that for \(U^m W_k W_l\), or the corresponding single-unitary comb return. Put \(\nu=s l\) and \(r=2\pi s\nu\) in the next few displays. Relative to the closure \(Z_t(X)\), the ratio has the form
\[
       \beta^{k;l}(X)=\beta^k(X)e(l\cdot Z_t(X))
                                      C^t(\nu,X).                          \tag{O8}
\]
The response \(C^t\) satisfies (X5)–(X8) for a further **small** r, with the current displaced bases in place of the old ones. Indeed
\[
  {\cal S}^t(Q,q-r_p)+r_q(q-r_p/2)
                 ={\cal S}^{t+r}(Q,q)+[t,r]/2 .
\]
The constant is exactly the Weyl product scalar in the phase. The derivative \(-{\cal S}^t_q\) is the momentum **before** the initial pulse; thus (X3)'s removed carrier for the additional shift is just \(e(l\cdot Z_t(X))\). All centered second and higher derivatives in (X3) are evaluated at the already displaced edge, since the pulse adds only a linear function. The same local-frame contraction as in X2 holds with its same bounds by (O6), as do the analytic perturbation of the kernels, the normalized product argument of X3, and the real-phase polynomial estimate of X4. Write \(P^{\rm real}_{m,t}\) for the quadratic term in (X5) of this **relative** action. In particular, uniformly for \(|s\nu|\le c\) and each fixed number of real derivatives,
\[
 \begin{split}
   \|\partial^\alpha_\nu (C^t)^{\pm1}\|_{\mathcal A_m}
                       &\le C_\alpha (1+|\nu|)^p,\\
   \|\partial^\alpha_\nu[(C^t)^{-1}-e^{-iP^{\rm real}_{m,t}}]\|_{\mathcal A_m}
                       &\le C_\alpha s(1+|\nu|)^p .
 \end{split}                                                               \tag{O9}
\]
The exponent p need only be finite. This uses reality and the bounded \(\mathcal A_{a_*}\) extensions of the relative phase and its quadratic coefficients, not an estimate of an absolute sum of the sector moduli.

We identify the quadratic with an accuracy suited to a physical Fourier expansion. At the initial point y of the displaced closure the past through \(m-1\) steps is the ordinary F past from y. The future through \(m-1\) steps follows the ordinary F future from \(y+J_0t\). The derivative of the translation is the identity. Define \(D^t_{y,j}\) by the formula in O1 with the j-step approximate ordinary slopes of X4 at \(y\) and \(y+J_0 t\), respectively. For \(1\le j\le m-1\), we have
\[
 \left\|\partial^\alpha_\nu
 \left[e^{-iP^{\rm real}_{m,t}(\nu,X)}-
                  e^{-2\pi^2 iD^t_{Z_t(X),j}(\nu)}\right]\right\|_{\mathcal A_m}
       \le C_\alpha(.22^{m-1}+2^{-j})(1+|\nu|)^p .                          \tag{O10}
\]
Here is the verification. The zero-scale fixed-period Gaussian completion of (X7) works for these nonautonomous bases without alteration. Its infinite repeated-product rank-one ratio has quadratic exponent given by T2's Schur complement, using the actual unstable line of the repeated pulse history entering date zero and the stable line of that history leaving date zero, both represented in the pre-pulse chart. The forward unstable and backward stable slope updates are the same fractional maps as in T2, with Hessians at the new edges. Thus (X7)'s coefficient error \(O_{\mathcal A_m}(.22^{m-1})\) remains valid by (W4) on those bases. For these repeated-history slopes the local-frame weighted contraction of X4 still holds, since (O6) and the strip bound give the identical Hessian deviations. Both slopes and their j-step truncations therefore have uniformly bounded \(\mathcal A_{a_*}\) extensions in the zero frame, and their differences have norm \(O(2^{-j})\). The two truncations use, on \(Z_m\), precisely the ordinary finite iterates in \(D^t_{y,j}\) just specified, with \(y=Z_t(X)\); no equality off \(Z_m\) is required. The infinite repeated-history quadratic is a real function with bounded weighted coefficients, so (X4)'s polynomial exponential estimate applies on real segments to its difference from the truncation. Treat the finite-period coefficient error by the algebra exponential of the difference alone, uniformly since \(m\asymp N\) and \(|\nu|\le c/s\). This proves (O10). On the physical torus \(D^t_{y,j}\) converges in coefficients uniformly to \(D_y^t\) at \(O(2^{-j})\), with each fixed smooth norm of the truncation bounded by \(C e^{Cj}\). We have not assumed that the limiting physical slope fields themselves have bounded higher derivatives.

## O5. Packet proof and clock bound

Here are the details of the reduction to X5–X6 to specify which norms are unchanged. First,
\[
       \|e(l\cdot Z_t(\cdot))\|_{\mathcal A_m}
                   \le C(1+|l|)^p
\]
by (O6) and X4's real exponential estimate. Thus the tail of the Fourier series of each Schwartz window past packets \(|w|>N^{1/8}\) is negligible by (R6) applied to \(\beta^k\), uniformly in the initial carrier. In (X11) replace \(\beta^n\) by \(\beta^{k;n}\); the proof is identical since the return before \(W_n\) now ends in the same fixed unitary \(W_k\) for every n. It still uses *one* fixed return character per Fourier coefficient.

For a unit packet of \(\widehat K\) near w with \(|w|\le N^{1/8}\) and \(\xi=l/\sqrt N\), write the left side of (O3) using (O8) and the weight \((C^t)^{-1}(\xi/\sqrt{2\pi})\). Choose \(j=\lfloor\gamma\log N\rfloor\). By (O9)–(O10) the weight may be replaced by \(e^{-i\pi D^t_{Z_t(X),j}(\xi)}\) at cost \(O(s+2^{-j})\) times a polynomial packet factor as in X5. Expand the resulting physical multiplier in y at \(y=Z_t(X)\). The bound (X12) holds, with 16 spatial derivatives replaced if necessary by any larger fixed integer, say \(p+30\) rounded up, where p bounds the polynomial cost of \(\|e(l\cdot Z_t)\|_{\mathcal A_m}\). This follows by the same differentiations in y and \(\xi\), using the finite slopes just proved. Thus the tail of harmonics \(|a|>N^{1/4}\) costs \(O(e^{Cj}N^{-2})\) including that polynomial cost. On retained a one has
\[
 \beta^{k;l} e(a\cdot Z_t)-\beta^{k;l+a}
       =\beta^{k;l}e(a\cdot Z_t)
                [1-C^t(\nu+s a)(C^t(\nu))^{-1}].
\]
This identity joins the two **relative** frequencies as one; it does not multiply the corresponding two Weyl operators. Use (O9) and the segment estimate as in X5, at total cost \(O(s e^{Cj})\). After summation the exact traces are those of \(U^m W_k W_{l+a}\); re-index l and translate the scalar frequency multiplier back by \(a/\sqrt N\) with (X10), as before. Thus \(e(a\cdot Z_t)\) has been replaced by \(e(a\cdot z)\) without multiplying the error by the number of Fourier samples. Restore the harmonic tails and take the limiting slopes on the physical torus using the uniform coefficient estimate above and (X10). Choosing \(\gamma>0\) sufficiently small and summing the polynomial packet factors by the Schwartz bounds proves (O3).

For the clock estimate each packet now gives matrix elements
\(\langle W_{n_0}^*\varphi_y,U^m W_k\varphi_y\rangle\)
in the notation of X6. On the zero-character comb the exact translation law is
\[
             W_k\varphi_y=e(k\cdot y/2)\varphi_{y+J_0t}.                   \tag{O11}
\]
Indeed in plane notation \(W_k\) is the physical translation by \(J_0t\), and OT (6.1) is the physical translation of the ground packet by y. Their group law, followed by projection, gives the displayed phase. Hence T8 applies with the indicated source and target independent of m. The same proof as X6 gives (X2)'s bounds and (O4) by the exact frame Fourier formula. These bounds hold also for window families depending on z and t with uniform Schwartz seminorms, independent of m in the clock estimate.

## O6. A more accurate root-dependent Gaussian and general centers

For an alternative readout allow the compensated window to depend on the displaced root, using the **finite cyclic** quadratic:
\[
  \widehat K_{X,t,m}^{\#}(\xi)
       =\exp[-\pi|\xi|^2/2+iP^{\rm real}_{m,t}(\xi/\sqrt{2\pi},X)].
\]
This uses only the classical cyclic Hessian and the displacement pulse; the \(s^2=h\) cancels from the homogeneous quadratic. Then
\[
 \sum_X\beta^k(X)(K_{X,t,m}^{\#})_N(Z_t(X)-z)
          =\langle\varphi_z,U^m W_k\varphi_z\rangle+O(N^{-1/2}).             \tag{O12}
\]
Indeed the quadratic has uniformly bounded weighted extensions as above. Its real exponential and derivatives have polynomial Wiener bounds, so even these root-dependent multipliers have negligible far tails under the all-character cap. On the remaining packets multiply (O9)'s second line by that real exponential and the Gaussian. The resulting error is \(O(s)\) after (X11) and summation; the only multiplier left is the Gaussian multiplying the exact \(b^k_l\). Apply (R5). This argument needs no truncation of physical slopes or symbol at a varying root in an absolute sector sum.

Finally take arbitrary centers z,w lifted in the unit square, and choose k nearest to \(-NJ_0(w-z)\) coordinatewise. Thus \(z'=z+J_0 k/N\) differs from w by \(O(N^{-1})\). In (O4) or (O12), multiply the readout by
\[
                  e\!\left((N\Omega(z',w)-k\cdot z)/2\right)
\]
to obtain \(\langle\varphi_z,U^m\varphi_w\rangle\) at the same precision (decrease \(\eta\) to at most \(1/2\)). To see the phase and uniform bound, put \(v=w-z'\) and differentiate \(e(-N\Omega(z',v)r/2)\varphi_{z'+rv}\) for \(0\le r\le1\). In the plane Gaussian (OT 6.1) the constant phase derivative cancels, leaving at most \(C N |v|\) times distance from the center multiplying the Gaussian. The projected norm is \(O(\sqrt N|v|)\) by the same periodized Gaussian lattice sum as R2, with a first scaled moment. Therefore \(\varphi_{z'}=e(-N\Omega(z',w)/2)\varphi_w+O(N^{-1/2})\) in norm. This argument uses consistent lifts also near the seam; the exact change of k by multiples of N is (O7).

The recovery is of the complex matrix element with its coherent gauge fixed, not a transition probability or an unmarked trace bound. At general macroscopic separation the classical centers in the sum are the displaced closures (O1) and the additional weights in (O2) are essential.
