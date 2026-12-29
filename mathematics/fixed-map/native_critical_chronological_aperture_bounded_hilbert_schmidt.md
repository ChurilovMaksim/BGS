# Bounded Hilbert--Schmidt norm of the actual chronological fixed-point aperture at its critical logarithmic duration

Keep precisely the literal odd-dimensional native unitary \(U_N\), \(\tau=10^{-80}\), the original ordinary Weyl convention and the exact plane lift \(V_h\), \(h=(2\pi N)^{-1}\), already used in TRACE1258 and the exact one-step analytic-amplitude proof. Fix one actual hyperbolic fixed point \(p\) of the physical map \(F\), with positive expanding multiplier \(\lambda_p>5\), and take the smooth physical aperture \(\chi\) of the chronological quantum-aperture theorem, now chosen in a sufficiently small product-chart box about \(p\).

Let \(A={\cal A}_N(\chi)\) be the genuine isotropic discrete coherent-state effect; \(0\le\chi\le1\) and \(\|A\|\le1\). Let \(A_j=U_N^{-j}AU_N^j\) and \(K_l=A_{l-1}\cdots A_0\) as in that theorem. The physical duration of interest is \(r=\lceil\log N/\log\lambda_p\rceil+b\), with any fixed integer offset \(b\).

**Theorem.** For every \(1\le l\le C_0\log N\), for each fixed \(C_0<\infty\),
\[
 \|K_l\|_{\rm HS}\le C_{C_0}\sqrt N
       \big(\lambda_p^{-(l-1)/2}+l/N\big).
 \tag{1}
\]
In particular at the critical duration \(r\),
\[
              \|K_r\|_{\rm HS}=O(1),\qquad \|K_r\|_1=O(\sqrt N).
 \tag{2}
\]
The bounded Hilbert--Schmidt norm also holds for all \(l\ge r\) by contraction. For every fixed \(t>0\), only \(O_t(1)\) of the true singular values of this chronological critical mark exceed \(t\), with their squares summing to \(O(1)\). These statements concern the **actual finite noncommuting quantum product**, not the classically collapsed isotropic anti-Wick strip. They require a sufficiently small fixed aperture about the chosen fixed point, not arbitrary broad supports.

The proof uses the actual exact plane one-step amplitude and exact comb quotient, local WKB transport of finite momentum beams, and the quadratic hyperbolic expansion along each trapped local trajectory. The number of propagation steps is the full critical logarithmic duration, not a short fixed fraction of it. It does not claim that \(\|K_r\|_1=O(1)\), nor compare the chronology-marked trace with a sharp orbit-run trace at Heisenberg times. The operator bound alone does not close the native scalar plateau.

## 1. Exact plane sampling and local ordinary aperture action

The exact physical plane kernel from the audited exact-amplitude source and TRACE1258 has the form
\[
 K_h(Q,q)=\frac{c_*}{\sqrt{2\pi h}}\,
     e^{i{\cal F}(Q,q)/h} B_h(Q,q),\qquad
 {\cal F}(Q,q)=-\frac{3Q^2-2Qq+3q^2}{8}+G(Q,q).
 \tag{3}
\]
Here \(c_*\) is a fixed metaplectic complex constant of modulus \(1/2\), and \(G\) is real on the real plane with all fixed derivatives bounded, its second derivatives uniformly extremely small. The exact \(B_h\) has all fixed spatial derivatives uniformly bounded and smooth real-\(h\) dependence including \(h=0\), by the exact-amplitude proof. The canonical map of (3) is the true near-linear physical \(F\), not the bare map. Choose a real lift of \(p\) in the original plane coordinates; local estimates are centered at this real point but the comb sampling lattice remains exactly the original \(j/N+\mathbb Z\), with no fractional translation of it. If necessary recenter \(V_h\) only by the integer Weyl translation taking the lifted image of \(p\) back to this same lift. On the exact zero-character comb this translation is a unit scalar, so the resulting finite operator differs from \(U_N\) only by a unit scalar and the singular values in question are unchanged. Recentered phase (3) has the same second and higher derivative bounds; harmless affine/constant phase terms are permitted. We use the sign convention in (3), with expanding slope negative; the other ordinary orientation is obtained by the corresponding fixed coordinate reflection.

For a Schwartz function \(v\) define the normalized sampling-periodization
\[
 ({\cal P}_N v)_j=N^{-1/2}\sum_{a\in\mathbb Z}v(j/N+a),
                           \qquad j=0,\ldots,N-1 .
\]
This exactly intertwines the plane and finite propagators up to their common unit scalar. Indeed its components are pairings with the normalized comb basis
\(N^{-1/2}\sum_a\delta_{j/N+a}\). The actual plane unitary and its adjoint preserve the comb space with matrix given by the exact quotient proof (TRACE odd trace / fixed power plane comb flatness). Taking these pairings with the adjoint gives the claimed identity on Schwartz functions, with no truncation of the comb image sum. The same argument for periodic ordinary Weyl symbols gives
\[
 {\cal P}_N\operatorname{Op}_h(c)v
           =\operatorname{Op}_N(c){\cal P}_N v
 \tag{4}
\]
for fixed smooth periodic symbols \(c\); alternatively it follows termwise by the exact integer Weyl shifts in the Fourier series. The exact plane propagator preserves the Schwartz class by its metaplectic and fixed-shift exponential representation. Its kernel is not an approximation by a different quantization.

For any smooth compactly supported local amplitude \(a\) and real smooth phase \(\psi\) with uniformly bounded second derivative, the ordinary plane aperture satisfies the sampled estimate
\[
 \left\|{\cal P}_N\!\left[\operatorname{Op}_h(\chi)
             (a e^{i\psi/h})-
             \chi(q,\psi'(q))\,a(q)e^{i\psi(q)/h}\right]\right\|_{\ell^2}
       \le C h\|a\|_{C^1}.
 \tag{5}
\]
Here \(\chi\) is the fixed smooth periodic physical aperture and \(a\) is supported in a fixed bounded position interval. To verify (5), expand \(\chi\) in its full ordinary Fourier series. The exact Weyl action for label \((k,l)\) is multiplication by \(e^{2\pi i k(q+\pi hl)}\) followed by the shift \(q\mapsto q+2\pi hl\). Taylor expand the amplitude by the mean value theorem and use \(|e^{iu}-1|\le |u|\) for the phase's quadratic remainder. This bounds the pointwise error by \(Ch(|l|+|l|^2+|kl|)(\|a\|_{C^1}+\|a\|_\infty\|\psi''\|_\infty)\) per label and gives \(O(h)\|a\|_{C^1}\) on any fixed compact interval after absolute Fourier summation. Outside a fixed larger position interval the shifted support forces \(|l|\ge {\rm dist}(q,\operatorname{supp}a)/(2\pi h)\); the smooth Fourier tail gives summable arbitrarily high power decay in that distance, times \(O(h^M)\|a\|_\infty\). The error bound therefore also holds after the sample-periodization and normalized finite \(\ell^2\) norm, not only pointwise on the lift. The symbol is periodic, but on a sufficiently small local phase-space box around the chosen fixed-point lift it agrees with its compact local copy; all WKB graph points used below are in that lift whenever the amplitude is nonzero.

The actual anti-Wick effect differs from \(\operatorname{Op}_N(\chi)\) in norm by \(O(h)\), by the already proved coherent quantization comparison for the *fixed smooth* aperture. Thus in each chronological step (5), followed by an \(O(h)\) operator error on the current sampled wave, is an actual estimate for applying \(A\). It does not invoke that comparison for a classically collapsed critical strip.

## 2. Uniform horizontal WKB graph estimates

The true lifted map \(F(Q,P)\) in ordinary position/momentum coordinates is uniformly \(C^2\)-close, at the literal coupling, to the bare inverse cat matrix \(L=\begin{pmatrix}3&-4\\-2&3\end{pmatrix}\), and all its higher fixed derivatives are uniformly bounded. For the graph \(p=g(q)\) with slope in \([-1,0]\), the image position derivative is \(Q_q+Q_p g'>2\) and the image slope \((P_q+P_p g')/(Q_q+Q_p g')\) remains in \([-1,0]\), with a fixed interior margin after one step. These claims follow directly from the bare ratios (between \(-2/3\) and \(-5/7\)) and the literal tiny derivative error. In particular starting with any constant momentum \(g_0=p_j\), its forward lifted graph remains a smooth global graph \(g_i\), with a contracting smooth inverse position map \(\varphi_i\) at each step. The positivity of the expanding derivative ensures the position map is onto the line, so no additional stationary branch is introduced. Their first derivatives obey \(\|\varphi_i'\|_\infty\le\nu<1\) uniformly.

For each fixed derivative order, the derivatives of \(g_i\) of positive order, and all positive-order derivatives of \(\varphi_i\), are uniformly bounded. To see the essential contraction explicitly, differentiate the graph relation \(G(Q(q,g(q)))=P(q,g(q))\). The highest old graph derivative \(g^{(s)}\), for \(s\ge2\), has coefficient
\[
              \frac{\det DF(q,g(q))}
                   {(Q_q+Q_p g')^{s+1}} ,
\]
in the expression for \(G^{(s)}\); the remaining terms use only lower graph derivatives and fixed derivatives of the map. This follows by the first-derivative quotient and repeated chain differentiation. The determinant is one and the denominator is uniformly expanding. Induction on derivative order, with this uniform contraction in the highest derivative, gives uniform bounds in \(i\). Inverse-map derivative bounds follow by implicit differentiation, using the same positive derivative lower bound. Compositions of the inverse maps also have uniformly bounded fixed derivatives: upon composing with one more inverse map, the highest derivative of the previous composition is multiplied by \((\varphi_i')^s\), and lower-order terms are bounded inductively. This is the single-global-branch version of the adapted graph-transform argument used in [L. Vacossin, *Spectral gap for obstacle scattering in dimension 2*, Analysis & PDE 17 (2024), §5B2, Proposition 5.7 and Lemma 5.8](https://msp.org/apde/2024/17-3/apde-v17-n3-p06-p.pdf). The derivative and cone bounds here are verified from the literal near-linear map, not assumed for an arbitrary Anosov quantization.

Choose the fixed physical box \(U\) small enough that its image lies within one slightly larger coordinate lift about \(p\). Whenever a leading trajectory stays inside the marked box through \(n\) successive steps, the **actual** local product-chart covariance gives
\[
 DF^n(z)
   =D\Psi_p(F^n_{\rm coord} z)\,
          \operatorname{diag}(\lambda_p^n,\lambda_p^{-n})\,
                D\Psi_p(z)^{-1}.
 \tag{6}
\]
The chart is \(C^1\) and its axis tangent vectors at \(p\) are the true expanding and contracting eigenvectors. Shrink the fixed box further if necessary so the unstable component of the initial horizontal tangent is bounded away from zero in the chart and its expanding output vector has position projection bounded away from zero. The same is true near the fixed point for the chosen adapted ordinary orientation. In (6) the stable component decays, whereas the expanding component of the position derivative has magnitude comparable to \(\lambda_p^n\). Thus along any such leading trapped trajectory from the initial horizontal graph,
\[
    \left|{dq_0\over dq_n}\right|
       =|\varphi_1'\cdots\varphi_n'|
                    \le C \lambda_p^{-n}.
 \tag{7}
\]
For bounded \(n\) enlarge \(C\). This exact local-diagonal covariance is the source of the true \(\lambda_p\) normalization; a product estimate with a fixed slightly weaker uniform Lyapunov exponent would not suffice at the critical duration. We only differentiate the \(C^1\) chart once in (6); all higher graph regularity used above comes from the smooth physical map, not from an unproved smooth linearization.

## 3. Leading plane WKB transport with an actual sampled remainder

Let \(u_i(q)=a_i(q)e^{i\psi_i(q)/h}\), with \(\psi_i'=g_i\) and \(a_i\) supported in the local position chart and on graph points inside the aperture. The exact plane one-step integral (3) has phase \({\cal F}(Q,q)+\psi_i(q)\). Its stationary equation selects \(q=\varphi_{i+1}(Q)\). The second derivative in \(q\) is \({\cal F}_{qq}+g_i'\), uniformly separated from zero and negative, by (3) and \(g_i'\in[-1,0]\). There is precisely one critical point for each \(Q\), with smooth dependence and the inverse graph derivative bounds just proved.

Uniform one-dimensional stationary phase applied to the exact kernel gives leading output \(b_i(Q)e^{i\psi_{i+1}(Q)/h}\), where the phase \(\psi_{i+1}\) is the stationary critical value and \(b_i(Q)\) is a smooth principal transport factor times \(a_i(\varphi_{i+1}(Q))\). On the fixed larger output chart its absolute pointwise remainder is bounded by \(C h\|a_i\|_{C^M}\) for a fixed sufficiently large derivative order \(M\), uniformly in \(i\), because the second derivative is uniformly nonzero, all needed higher derivatives of the phase and of \(B_h\) are bounded, and \(B_h-B_0=O(h)\) in those fixed derivatives. This is precisely the one-step stationary phase expansion for a graph Lagrangian used in Vacossin Lemma 5.8, here with the explicit actual plane kernel (3). Outside a fixed larger position chart the phase is nonstationary on the compact input support and \(|\partial_q({\cal F}+\psi_i)|\) grows proportionally to \(|Q|\) by the explicit linear term of (3), since the input nonzero support has momentum in the fixed box. Integrating by parts a fixed large number of times gives \(O(h^M(1+|Q|)^{-M})\|a_i\|_{C^{M'}}\) after absorbing the kernel prefactor into the choice of order. Thus the remainder has the stated bound also in the normalized finite \(\ell^2\) norm after \({\cal P}_N\), by summing the bounded local contributions and the far deck tails. This handles the actual finite comb images for the localized beam, rather than estimating a naked full torus kernel by a plane bound.

The modulus of the principal transport multiplier is exactly \(\sqrt{|\varphi_{i+1}'(Q)|}\). The audited exact-amplitude source, Sections 6 and 8, directly gives this principal identity (\(B_0=2\sqrt{{\cal F}_{Qq}}\) in the chosen convention). One can also see it directly from the ordinary one-step plane unitarity: the kernel principal half density in (3) obeys \(|c_*B_0(Q,q)|^2=|{\cal F}_{Qq}(Q,q)|\). Indeed for any localized test Lagrangian beam the stationary phase coefficient divides \(c_*B_0\) by \(\sqrt{|{\cal F}_{qq}+\psi''|}\). The change of variable \(Q=Q(q,\psi'(q))\) has absolute derivative \(|{\cal F}_{qq}+\psi''|/|{\cal F}_{Qq}|\), by differentiating the stationary equation. The exact unitary plane evolution preserves its norm, and the one-step stationary-phase approximation therefore forces the displayed principal density identity at every point by varying the localized amplitude. Equivalently this is the usual microlocal unitary graph half-density identity. It applies to the actual exact plane kernel, whose principal \(B_0\) exists by the verified smooth real-\(h\) amplitude construction. The resulting factor is smooth with uniformly bounded fixed derivatives by the phase and inverse-map estimates above.

Now apply the actual finite aperture using (5), the intertwining (4), and the fixed-symbol anti-Wick/Weyl \(O(h)\) comparison. The new leading amplitude can be written
\[
       a_{i+1}(Q)= t_{i+1}(Q) a_i(\varphi_{i+1}(Q)),\qquad
       |t_{i+1}(Q)|=
           \chi(Q,g_{i+1}(Q))\sqrt{|\varphi_{i+1}'(Q)|}.
 \tag{8}
\]
The unit scalar factors associated with exact plane/comb propagation can be included in the amplitude or discarded when bounding its norm. On the nonzero support of the input amplitude its graph lies in the fixed aperture box, and the next output graph points lie within the single slightly larger coordinate lift about \(p\). Therefore the periodic aperture in (8) agrees with the local compact copy there; no additional periodized aperture branch is used in this WKB leading term. The leading output support after applying (8) is again within the fixed aperture box. All one-step sampled errors are bounded by \(C h\) times finitely many amplitude derivative norms. In using the anti-Wick/Weyl difference on the sampled leading state, its norm is bounded by the amplitude's sup norm on a fixed compact q lift. Existing finite propagation errors are multiplied only by the actual contractions \(A,U_N\).

The fixed derivative norms of \(t_i\) on the relevant graph ranges are uniformly bounded and \(|t_i|\le\sqrt\nu<1\). The latter uses \(\chi\le1\) and the exact unitary principal transport. Iterating (8), the amplitude is the initial one composed with a contracting inverse-map chain, times the product of the \(t_i\)'s composed with shorter such chains. For any fixed derivative order \(M\) the derivatives of the composed factors are uniformly bounded by the inverse-map derivative estimates. The Leibniz rule differentiates at most \(M\) of the factors, with at most \(O_M((1+i)^M)\) choices; the remaining factors have sup norm at most \(\sqrt\nu\). Hence for uniformly smooth bounded initial amplitudes the fixed derivative norms of every \(a_i\) are uniformly bounded in \(i\) (indeed a polynomial times \(\nu^{(i-M)/2}\) is bounded). Phase derivatives of order at least two are the already controlled graph derivatives. This justifies using the leading expansion at each step and summing \(O(h)\) local errors, without multiplying an uncontrolled error through logarithmically many stationary phases. On the leading amplitude's nonzero support the entire marked trajectory is in \(U\), so the sharper pathwise bound (7) and the cutoff factors at most one give
\[
                         \|a_n\|_\infty\le C\lambda_p^{-n/2}.
 \tag{9}
\]
If its support is empty the bound is immediate.

## 4. Actual finite momentum beams and the Hilbert--Schmidt bound

Use the complete orthonormal ordinary finite momentum basis \(e_j(n)=N^{-1/2}e^{2\pi i jn/N}\), \(0\le j,n<N\). Choose \(p_j\equiv j/N\pmod1\) in the unit momentum lift interval centered about the chosen fixed-point momentum. The exact Weyl action on a finite momentum beam and the fixed-symbol anti-Wick/Weyl \(O(h)\) comparison give
\[
        A e_j={\cal P}_N\!\left[
                 \widetilde\chi(q,p_j)e^{ip_j q/h}\right]
                      +O(h)_{\ell^2},
 \tag{10}
\]
where \(\widetilde\chi\) is the fixed compact local copy of \(\chi\) in that position/momentum lift. Explicitly, on a momentum beam each discrete ordinary Weyl Fourier character acts by its symbol phase at \((n/N,p_j)\) times its usual midpoint factor differing from one by \(O(|kl|/N)\). Summing the fixed smooth Fourier coefficients gives the \(O(h)\) normalized vector error. The leading symbol samples are exactly the periodized samples of this compact local copy; at momentum representatives outside its support both leading symbols are zero. This also shows that the initial amplitude derivatives in \(q\) are bounded uniformly in \(j\). There is no assumption that the torus momentum beam is a normalized state on the entire real line.

Apply (8) and the exact sampling identities to the \(l-1\) subsequent marked dates. At each date the leading wave is compact and smooth, and the actual finite vector differs from its samples by at most the previous error plus a uniform \(Ch\), since the matrices in the true chronology are \(A,U_N\), both contractions. By induction the error is \(O(lh)\) in the actual finite \(\ell^2\) norm. The sampled leading amplitude lies in a fixed bounded position interval (only a bounded number of lattice images), so its norm is at most a fixed constant times its sup norm from (9). Thus
\[
      \| A U_N A\cdots U_N A e_j\|_{\ell^2}
               \le C\big(\lambda_p^{-(l-1)/2}+l/N\big)
\]
uniformly over all \(N\) basis vectors. This argument uses the one-step physical plane kernel, exact finite sampling, and local stationarity at every date; it does not periodize a bare long-time open-plane dispersive bound and discard the resulting winding branches. Their localized propagation is controlled before each exact finite aperture step.

Since \(U_N^{l-1}K_l=A U_N A\cdots U_N A\) is its exact chronological form, its Hilbert--Schmidt norm is that of \(K_l\). Squaring this bound and summing over the \(N\) actual orthonormal momentum beams proves (1). At \(r=\lceil\log_{\lambda_p}N\rceil+b\), \(\lambda_p^{-(r-1)/2}=O(N^{-1/2})\) and \(r/N=o(N^{-1/2})\), proving the first assertion of (2). The trace norm bound follows from Cauchy--Schwarz on at most \(N\) singular values, and their fixed-threshold count from their squared sum. Extra left chronological factors are contractions in Hilbert--Schmidt norm.

## Exact scope and remaining physical bridge

The result improves the earlier short-logarithmic trace norm bound on the actual chronology by controlling the full critical-duration Hilbert--Schmidt norm using the local fixed-point branch. The role of the original W6/plane data is concrete: its exact one-step amplitude with real-\(h\) smoothness, the exact finite comb quotient, and the true local \(\lambda_p\) expansion. Primary open quantum map and hyperbolic parametrix methods include Vacossin §5B2 above and [S. Nonnenmacher and M. Zworski, *Quantum decay rates in chaotic scattering*, Acta Math. 203 (2009), §4, §7](https://arxiv.org/abs/0706.3242); their spectral-gap statements are not imported as a finite-torus trace norm theorem. The proof here uses one local trapped branch and sums the resulting exact finite momentum-beam bounds.

A stronger trace norm \(O(1)\) at the critical scale would require control of the joint mixed input-momentum/output-position kernel (or its singular-value tail), beyond the uniform momentum-by-momentum estimate here. Even such a trace norm would not by itself identify or delete the actual canonical sharp orbit-run insertion sector: exact run-start marking has different root multiplicities than the unmarked trace, and the required physical trace comparison at Heisenberg clocks remains unproved. No BGS completion is claimed.

