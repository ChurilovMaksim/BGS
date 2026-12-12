# The geometric first-variation operator and exact anti-Wick drift cancellation

12 December 2026. **Working proof for independent audit.** Use the notation, hypotheses and inputs of **bgs_20261212_raw_synchronized_analytic.md** (R), in particular R (R5)–(R11). This note identifies the first two nontrivial orders in the squarefree algebra there. The local calculation needs no retained-comb asymptotic. The final section states the precise additional comb hypothesis sufficient for the physical limit. The derivative identity below applies to any area-preserving surface Anosov map with \(C^1\) transverse invariant line bundles; in the actual setting they are \(C^{1,1/2}\).

## K1. Fixed-point response by the invariant connection

Use physical coordinates with \(\omega=dq\wedge dp\), \(J=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)\), \(X_f=J\nabla_{\rm flat} f\) for a real smooth f. Let \(P_s\) be the projection onto the stable line parallel to the unstable line (not an orthogonal projection). Set
\[
                      Df=\operatorname{div}(P_s X_f).          \tag{K1}
\]
This operator is formally self-adjoint for the **bilinear** integration pairing against area. Indeed \(P_sJ+JP_s^T=J\) since \(\operatorname{tr}P_s=1\), so the skew part of \(P_sJ\) is the constant matrix \(J/2\). That part has zero divergence against a gradient and the remaining divergence-form matrix is symmetric.

Let x be fixed by \(A=F^n\), with unstable multiplier \(\Lambda>1\). Write \(A_\epsilon=A\circ\Phi_f^{-\epsilon}\) with the continued fixed point \(x_\epsilon\) near x, and
\(\rho_\epsilon=|\det(I-D A_\epsilon(x_\epsilon))|^{-1}\).
Then the following identity is **exact at every finite n**:
\[
    \left.\partial_\epsilon\log\rho_\epsilon\right|_0
                     =-\frac{\Lambda+1}{\Lambda-1}\,Df(x).      \tag{K2}
\]
To see it take a local \(C^1\) unstable/stable frame U,V with \(\omega(U,V)=1\). There is a unique continuous torsion-free connection \(\nabla\) preserving both lines and the area form. In this frame \(\nabla U=\eta U,\ \nabla V=-\eta V\), where \([U,V]=-\eta(U)V-\eta(V)U\) determines \(\eta\). Uniqueness glues the definitions and makes F preserve the connection. In particular \(\nabla D A=0\) as a derivative in the Hom bundle with its pullback connection: this is precisely invariance of the connection. No derivative of its coefficients is needed.

Put \(M=D A(x)\). Differentiation along the fixed point curve, in parallel frames, gives \(M'=-M\nabla X_f\). Indeed varying the argument of \(DA\) gives zero by its parallelism, and the derivative of \(D\Phi_f^{-\epsilon}\) at zero along the varying argument is \(-\nabla X_f\) by torsion freeness. This can also be computed at the point in a coordinate system with vanishing Christoffel symbols there. Thus
\[
 \partial_\epsilon\log\rho_\epsilon|_0
   =-\operatorname{tr}((I-M)^{-1}M\nabla X_f)
   =-\operatorname{tr}((I-M)^{-1}\nabla X_f).
\]
In the second equality use \(\operatorname{tr}\nabla X_f=\operatorname{div}X_f=0\): a torsion-free area-preserving connection has ordinary area divergence. The two eigenvalues of \((I-M)^{-1}\) on the stable and unstable lines differ by \((\Lambda+1)/(\Lambda-1)\). Since \(\nabla P_s=0\) the remaining trace is \(\operatorname{tr}(P_s\nabla X_f)=\operatorname{div}(P_sX_f)\). This proves (K2). Extend linearly to complex functions wherever the directional identities are used.

## K2. The order-h response of a single *Weyl* insertion

First take one positive root and insert the ordinary plane Weyl operator for f on the **right** of one step of V, at date 0. Use no Gaussian smoothing in this paragraph. The indexed sector with and without this insertion uses the same character, so the common scalar cancels in their ratio. For each fixed n, the ratio at x has expansion
\[
        f(x)-\frac{h}{2i}\frac{\Lambda+1}{\Lambda-1} Df(x)+o_n(h).
                                                                    \tag{K3}
\]
Only a fixed-n expansion is used in identifying the coefficient, not a period-uniform stationary-phase limit.

Here are details. Use R (R7) and put \(p=-\mathcal S_q(Q,q)\), \(b=\mathcal S_{Qq}>0,\ B_0=2\sqrt b\). Let \(\dot{\mathcal S}(Q,q)=f(q,p)\), \(\mathcal S_\epsilon=\mathcal S+\epsilon\dot{\mathcal S}\), and
\[
 B_{0,\epsilon}=2\sqrt{\partial_{Qq}\mathcal S_\epsilon},
 \quad
 \dot B_0=-f_p(B_0)_q-\tfrac12 B_0(f_{pq}-\mathcal S_{qq}f_{pp}).
\]
The second formula follows from \(\partial_Q p=-b\). For \(f=e(\xi q+\eta p)\), R (R7) expands as
\[
 f(q,p)B_h+
 h f(q,p)\left[-2\pi\eta(B_0)_q+
             2i\pi^2(\eta^2\mathcal S_{qq}-\xi\eta)B_0\right]+O(h^2)
            = f(q,p)B_h+(h/i)\dot B_0+O(h^2).                  \tag{K4}
\]
Taylor's formula and the real shift of the generating function prove this with fixed spatial derivatives on a smaller strip. First take real trigonometric polynomials by linear combinations. The displayed amplitude through h times the original phase is exactly the derivative at zero multiplied by \(h/i\) of
\[
 \exp(i\mathcal S_\epsilon/h)\,[B_h+B_{0,\epsilon}-B_0].
\]
The perturbed generating function represents the right perturbation \(F\circ\Phi_f^{-\epsilon}\) to first order, including its spatial derivatives: its input momentum is \(p-\epsilon(f_q-\mathcal S_{qq}f_p)\); the time-\(-\epsilon\) kick then produces \((q-\epsilon f_p,p+\epsilon\mathcal S_{qq}f_p)\) to first order, giving the same output Q and output momentum \(\mathcal S_Q-\epsilon b f_p\). Thus the return derivatives are exactly those of (K2) at zero.

Apply this differentiation to the one perturbed edge of the fixed-sector cyclic integral. The stationary value has derivative \(f(x)\) by the envelope identity. The leading amplitude, up to a common factor independent of \(\epsilon\), is \(\rho_\epsilon^{1/2}\) by the cyclic Hessian identity GC (9.1)–(9.3) with \(B_{0,\epsilon}=2\sqrt{b_\epsilon}\) on that edge. That identity permits unequal edges by the same Jacobi recurrence. The winding linear and half-sign terms do not vary. Thus the derivative of the leading amplitude contributes \(h/(2i)\) times (K2); the derivative of the stationary exponential multiplies the *whole* unperturbed amplitude, not just its leading term.

For precision on differentiation: one can work only with the germ of stationary phase at the real critical point, cutting off in a small neighborhood for each fixed n. The Hessian remains negative definite for real small \(\epsilon\), with critical point continuing smoothly. In moving coordinates centered at that point, the phase after removing its critical value vanishes to second order together with its first parameter derivative. The fixed-dimensional Gaussian expansion is therefore differentiable once in the parameter after this removal, with derivative tending to the derivative of its leading amplitude. Equivalently use the local Morse change of variables depending smoothly on the parameter, obtained by the positive square root of the integrated negative Hessian; the local quadratic Gaussian expansion and its first parameter derivative have uniform remainders for small real parameter. The leading and first-order coefficients of the original sector and the inserted one coincide with those of these local integrals by the straight GC contour and exponential tail, or by the identical Gaussian moments of the Taylor jets. This requires no actual quantization of the perturbed map. The \(O(h^2)\) error in (K4) has only that order in the fixed-sector ratio. These observations prove (K3). In the negative coordinate use the Schwarz conjugate at \(\bar f\); this reverses the sign of the second term of (K3).

Now take two roots and a smooth mask a with the Gaussian Fourier factors (R5) (put \(\sigma=1\)), or with smoothing \(\exp(-h^2|n|^2)\) (put \(\sigma=0\)). The smoothed symbol is \(a+(\sigma h/4)(\Delta_1+\Delta_2)a+O(h^2)\), with \(\Delta\) the ordinary flat Laplacian. For a tensor \(a=f\otimes g\) the inserted transverse ratio factors exactly into the positive and conjugate ratios. Consequently its first h coefficient at a periodic pair is
\[
 \frac{\sigma}4(\Delta_1+\Delta_2)a
 -\frac1{2i}\left[
       \frac{\Lambda_x+1}{\Lambda_x-1}D_1
      -\frac{\Lambda_y+1}{\Lambda_y-1}D_2\right]a.               \tag{K5}
\]
It suffices below to prove the identity first for finite Fourier sums. The strip bounds permit passage to all masks of R by Fourier truncation at a smaller fixed width.


## K3. A second-order logarithm in the squarefree algebra

Work on the periodic bare label pair, and write \(Z=(X,Y)\), \(LZ=(LX,LY)\), \(z=(x,y)=(HX,HY)\), \(z_j=(F^j x,F^j y)\). Use the squarefree variables, the norm \(\|\cdot\|_t\) and the ratio \(\mathcal M\) of R §3, with either smoothing just specified. The weaker smoothing also has finite displacement exponential moments at each fixed N; the uniform strip and Taylor arguments rely on the mask strip, not the smoothing rate. Then for any fixed \(t\ge1\),
\[
 \begin{split}
 \log\mathcal M
     &= h\sum_{j\bmod m}\varepsilon_j L_{a_j}(L^j Z)\\
     &\quad+h\sum_{j\bmod m}\sum_{r\ge1}
           \varepsilon_j\varepsilon_{j-r}
               Q_{a_j,a_{j-r},r}(L^j Z)
              +O_t(m h^{3/2}+e^{-c m}),                         \tag{K6}\\
 L_a(Z)&=\left[
       \frac{\sigma}{4}(\Delta_1+\Delta_2)a
        -\frac1{2i}(D_1-D_2)a
             \right](HX,HY).
 \end{split}
\]
The logarithm has vanishing constant term in the squarefree variables. The remainder is in \(\|\cdot\|_t\). The functions \(L_a,Q_{a,b,r}\) may all be taken in the **infinite bare torus Wiener algebra** before restriction. The following bounds hold uniformly in the masks of R; each fixed-r family as well as the family of L's has compact closure there:
\[
 \|L_a\|_{\mathcal A}\le C,\qquad
 \|Q_{a,b,r}\|_{\mathcal A}\le C\vartheta^r\quad(0<\vartheta<1),
 \qquad Q_{a,b,r}(X,X)=0.                                    \tag{K7}
\]
The last identity uses the constant diagonal. It does not require the two first derivatives of a to vanish separately.

Here are details. As in R, divide by the product \(\Gamma_j\) of the two zero-parameter leading scalars to obtain
\[
 D_j=E_{j+1}\ell_j+Q_j+s\,W_j+s^2 V_j+O_t(s^3),\qquad s=\sqrt h.
\]
Here \(Q_j\) without lower-case mask arguments denotes the normalized complement, not the scalar functions of (K7). Write \(W_j=W_j^0+\varepsilon_j W_j^a,\ V_j=V_j^0+\varepsilon_j V_j^a\), where a is the mask at that date. These operators are fixed functions of \(L^j Z\). The expansion follows by one more term than R (R8): use (K4), the zeroth amplitude and its first h jet from EA, and Taylor through degree two on the straight contour as in GC (7.1) and W (W3). To justify the uniform remainder on the **complex physical-base strip**, the centered phase over \(s^2\) has the integral Hessian formula with three real-s derivatives controlled by spatial Cauchy. For amplitudes expand first in h through order one with \(O(h^2)\) on a narrower strip, then in the shifted spatial arguments through the needed order; no third h derivative is required. The Fourier multipliers and real shifts have uniform \(O(h^2)\) remainders with fixed polynomial frequency costs on a narrower strip as in R (R7), using Taylor on the real segment and the bound on the modulus of the phase exponential throughout that segment. Tails and the finite weighted derivatives in GC (4.2) cost \(O(s^A)\) for arbitrary fixed A by W §2. These estimates pull back with the same orders by W §3. All coefficient maps are bounded linear in a on a slightly narrower fixed strip than the original mask strip. Thus compactness for masks follows by uniformly truncating their Fourier series on that narrower strip. The unmasked quantities and the zero-order sections are fixed Wiener functions. All assertions remain valid after restriction and the finite group pullbacks.

By the normalized recurrence in R §3,
\[
 E'_j=E_j+s\,v_j+O_t(s^2),\qquad
 v_j=\sum_{r\ge1} Q_{j-1}\cdots Q_{j-r+1}W_{j-r}E_{j-r}.
\]
Use the identity for r=1 as empty product and extend the arrays cyclically. Indeed W is odd for simultaneous reflection, so \(\ell_{j+1}W_jE_j=0\). Substitution gives the displayed coefficient and an \(O_t(s^2)\) equation residual, hence the same solution error by the uniformly bounded recurrence inverse and contraction in R. The scalar satisfies
\[
 \log g_j=s^2\left(\ell_{j+1}V_j E_j+
            \sum_{r\ge1}\ell_{j+1}W_j Q_{j-1}\cdots Q_{j-r+1}
                                         W_{j-r}E_{j-r}\right)+O_t(s^3).
                                                               \tag{K8}
\]
The order-two unknown section does not occur because \(\ell_j(E'_j-E_j)=0\). Subtract the same expression at all variables zero, sum over j, and include the two exponentially small complementary logarithms of R §3. Since all logarithms are taken on near-unit individual factors and their differences have zero constant term, this is exactly the nilpotent logarithm of \(\mathcal M\); there is no branch ambiguity.

In (K8) anchor a singleton at its insertion date, shifting the index of the term with \(W_{j-r}^a\) as necessary. The resulting one-variable coefficient is a fixed Wiener function \(\widetilde L_a\) on the whole bare torus because the unperturbed dynamics is autonomous and all sums over r converge exponentially by the W complement bound. The two-variable coefficient anchored at j is
\[
 Q_{a,b,r}(L^j Z)=
        \ell_{j+1} W_j^a Q_{j-1}\cdots Q_{j-r+1} W_{j-r}^b E_{j-r}.
\]
When \(r\equiv0\bmod m\) the associated squarefree term vanishes. The same Wiener bounds prove the norm and compactness assertions.

To see the vanishing on the diagonal note that \(W_j^a\) comes **only** from varying the leading inserted symbol \(a\) in the transverse positions at the current edge: the terms varying the original amplitude and phase cancel against \(a(z_j)K_j\) in the defect. The linear displacement in the positive copy is \(c_+=1-i\) times a real linear map of the two transverse position variables; the corresponding displacement in the negative copy is \(c_-=1+i\) times the same map at a diagonal pair. The momentum argument \(-\mathcal S_q\) also varies by this rule. The two gradients satisfy \(\partial_1 a(x,x)=-\partial_2 a(x,x)\). The zero-order kernels are real, and at a diagonal pair the two copies and their corresponding sections agree. Each copy separately has even zero-order kernel and sections, so terms involving the linear change in one copy at the first date and the other copy at the second date vanish by separate reflection. The two same-copy terms are interchanged by exchange of the factors apart from the constants \(c_+^2\) and \(c_-^2\) (the two gradient signs cancel). Since \(c_+^2+c_-^2=0\), their sum vanishes as well. This argument uses no conjugation of the gradients of a complex mask.

It remains to identify \(\widetilde L_a\). On a fixed periodic pair, repeat its period to n arbitrarily large multiples and take only one formal variable at date zero. Its coefficient in \(\log\mathcal M\) equals the exact one-insertion ratio minus \(a(z)\) by squarefreeness. Extracting the order-\(s^2\) coefficient at *fixed n* gives \(\widetilde L_a\) up to \(O(n^2 e^{-cn})\): the residual product at zero has exponentially contracting segments, and differentiating its finite Taylor polynomial through order two inserts at most two uniformly bounded operator coefficients at at most \(O(n^2)\) choices. The operator coefficients are bounded uniformly in n by the normalized recurrence, expanding the solution one more order with the same uniformly bounded inverse. The remaining consecutive zero-parameter segments cost \(C\vartheta^{n-2}\) by the product bound, also across the seam. The logarithm of the residual trace obeys the same bound. Therefore (K5), as \(n\to\infty\) along repeats, proves \(\widetilde L_a=L_a\) since the two multipliers grow exponentially. This first applies to Fourier polynomials, then all masks by the uniform convergence above and convergence of the first two physical derivatives. Periodic pairs are dense by conjugacy and all functions are continuous, so the identity holds on the entire torus. This completes (K6)–(K7).

## K4. Scalar cancellation and the exact remaining comb contract

Put
\[
       \kappa_j=\frac{\sigma}{4}\int(\Delta_1+\Delta_2)
                           a_j(x,x)\,dx .
\]
Here partial derivatives are taken on the product *before* restriction to the diagonal. By (K1), for every complex tensor \(f(x)g(y)\) the area integral of \((D_1-D_2)(f\otimes g)\) on the diagonal equals \(\int(gDf-fDg)=0\). Approximation in \(C^2\) gives
\[
                 \int L_{a_j}(H^{-1}x,H^{-1}x)\,dx=\kappa_j.     \tag{K9}
\]
In particular for the weaker smoothing \(\sigma=0\) this average vanishes **even for nonzero normal derivative of the mask**.

Here is a sufficient additional input, to make the interfaces explicit. Let \(\mathcal I\subset[0,m)\) be a fixed bounded number of omitted dates, and let \(j_1,\ldots,j_d\) be a fixed number of centers pairwise cyclically separated by at least \(2N^{.97}\). Suppose the retained-comb sums from R (R6) satisfy
\[
 \sum_Z B_{[0,m)\setminus\mathcal I}(Z)\prod_{\alpha=1}^d
                         f_\alpha(L^{j_\alpha} Z)
     =e^{h\sum_j\kappa_j}
          \prod_{\alpha=1}^d\int f_\alpha(H^{-1}x,H^{-1}x)\,dx +o(1)
                                                                  \tag{K10}
\]
uniformly for the mask arrays and the omission sets used below, including zero centers. It suffices that omitted dates are at bounded distance from the centers and that each \(f_\alpha\) is in the compact families in (K6)–(K7), with bounded r. Assume also the following bounds on the sum with **any** Wiener multiplier D instead of the displayed product: \(C\|D\|_{\mathcal A}\) when \(|\mathcal I|\le m/(C_0\log m)\), and \(C N^2\|D\|_{\mathcal A}\) always. For the anti-Wick choice R supplies the latter two bounds. For the weaker smoothing, the same norm conditions rather than exact operator contractions are the needed input.

To obtain (K10) it suffices to prove it for finite linear combinations of products of physical analytic observables at fixed bounded time offsets about each center, evaluated at \(H X,H Y\) in the physical charts. More explicitly the products may include independently any of \(F^i H X,F^i H Y\) for finitely many fixed positive or negative i. Indeed all the functions used in (K10) are in the Wiener closure of this algebra. This follows directly from (K8): each one-step input pulled back by H is approximable by finite physical Fourier sums via the fixed strip estimate. Truncate the left and right zero-parameter graph iterations (contractions in Wiener norm), the inverse scalar power series (near 1), and the summable r tails. Each resulting finite product is approximable by the stated products, including after applying fixed time shifts; tensor contractions and traces are continuous. Compactness gives a finite approximating list to any fixed accuracy. The two uniform bounds and continuity of the area integral then suffice.

Under (K10) and these bounds,
\[
             \sum_{X,Y}\beta(HX)\overline{\beta(HY)}
                          \prod_j a_j(F^jH X,F^jH Y)=1+o(1).   \tag{K11}
\]
In fact R (R11) defines a linear functional of \(\mathcal M^{-1}\), testing each coefficient with the comb sum omitting just that coefficient's squarefree set. Its norm on \(\|\cdot\|_t\) for any fixed \(t>1\) is bounded independently of m, since \(N^2t^{-m/(C_0\log m)}=o(1)\). In that algebra replace \(\mathcal M^{-1}\) by the exponential of the negative of the two explicit sums on the right of (K6), at cost \(o(1)\), by \(mh=O(1)\) and the uniform bounds. Truncate the lag to a fixed A and the exponential series to a fixed d, at cost \(O_t(\vartheta^A)+o_{d\to\infty}(1)\) uniformly; these cutoffs may be taken arbitrarily large **after** the limit in m. Each product at degree \(p\le d\) has p centers with bounded lag assignments. Tuples whose distinct centers are not pairwise separated by \(2N^{.97}\), including repeated centers before dropping squarefree overlaps, cost at most \(O_{A,d}(h^p m^{p-1} N^{.97})=o(1)\). On every remaining tuple the squarefree sets are disjoint. Apply (K10). By (K7) every term containing a two-site coefficient contributes zero to the leading term. For the remaining terms use (K9), reinsert the negligible close tuples and sum the independent centers. The result, after undoing the cutoffs, is
\[
           e^{h\sum_j\kappa_j}\exp(-h\sum_j\kappa_j)+o(1)=1+o(1).
\]
There is no change of physical weights in (K11), and no division by the masks. To infer an off-diagonal statement for all unequal rooted points just remove the equal-root diagonal, of weight \(1+o(1)\) by R. To infer the statement restricted to distinct primitive orbits requires, in addition, negligible imprimitive contributions; R §7 alone bounds those by \(O(1)\), not \(o(1)\). No assertion is made here for that restriction without a separate estimate, for the unit mask, or for the full form factor. The additional contract (K10) is deliberately separate from the geometric variation identity and the unconditional squarefree expansion above.
