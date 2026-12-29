# Bounded trace norm of the actual chronological fixed-point quantum aperture at critical logarithmic duration

Keep precisely the literal odd-dimensional native quantum map \(U_N\), \(\tau=10^{-80}\), the original ordinary Weyl convention, the actual plane lift \(V_h\), \(h=(2\pi N)^{-1}\), and true physical hyperbolic fixed point \(p\) of the audited critical chronological Hilbert--Schmidt theorem. Let \(\lambda=\lambda_p>5\) be its actual expanding multiplier. Choose the smooth ordinary physical aperture \(0\le\chi\le1\) supported sufficiently near this true fixed point and equal to one on a smaller fixed neighborhood. Define the actual isotropic discrete coherent-state effect \(A={\cal A}_N(\chi)\) and its chronological product \(K_l=A_{l-1}\cdots A_0\) with \(A_j=U_N^{-j}AU_N^j\), as in the earlier two quantum-aperture theorems.

**Theorem.** For any fixed integer \(b\), at the original critical duration
\[
           r=\left\lceil{\log N\over\log\lambda_p}\right\rceil+b,
             \qquad                   \|K_r\|_1 \le C_b .
 \tag{1}
\]
The same bound holds at all later durations by contraction. Here \(\|\cdot\|_1\) is the true unnormalized matrix trace norm of the exact **noncommuting** chronological quantum product; no classically collapsed strip operator replaces it. The aperture must be sufficiently small but is fixed independently of \(N\). Consequently the chronological quantum trace with these \(r\) consecutive actual aperture effects has absolute bound \(O(1)\) at every subsequent fixed-unitary trace clock. This is stronger than the previously established bounded Hilbert--Schmidt norm.

The proof refines the actual finite-beam WKB transport by one order, and uses an analytic **mixed-boundary** contraction near the true fixed point to obtain uniform smoothness of the entire leading matrix after separate input and output phases are removed. A separated Fourier expansion then bounds its trace norm. The approximation has \(o(1)\) trace norm, not merely a bounded columnwise or Hilbert--Schmidt error.

It is not a trace formula for the sharp physical orbit-run sector. In particular it does not identify a rank-one W6 ground mark with an ordinary anti-Wick aperture, does not account for the difference between marked run-root multiplicities and all unmarked roots, and does not settle the literal canonical form factor.

## 1. Analytic mixed-boundary orbit with uniform endpoint domain

Use real plane lifts near \(p\), recentering the true lifted phase-space map only by the integer Weyl translation taking the image of the chosen fixed-point lift back to that same lift, exactly as in the audited HS theorem. The finite comb sampling lattice remains unchanged. Translate coordinates for the following classical estimates only; write the local displacement in a fixed **linear** eigenbasis of \(DF(p)\) as \(z=(u,s)\). The actual map is analytic and takes the form
\[
     z_{j+1}=D z_j+f(z_j),\qquad
     D=\operatorname{diag}(\lambda,\lambda^{-1}),\qquad f(0)=Df(0)=0 .
 \tag{2}
\]
The coordinates \(u,s\) in this section are linear coordinates, not the low-regularity exact product-chart coordinates. On a sufficiently small fixed complex neighborhood \(\|Df(z)\|\le C|z|\); all constants refer to the fixed literal map.

Consider a true orbit of \(n\) steps with prescribed initial physical momentum \(\eta\) and final physical position \(Q\), sufficiently near the corresponding fixed-point coordinates \(p_p,q_p\). Write their displacements \(\eta'=\eta-p_p\), \(Q'=Q-q_p\). The two mixed boundary conditions become
\[
      a_u u_0+a_s s_0=\eta',\qquad b_u u_n+b_s s_n=Q',
 \tag{3}
\]
with \(a_s\ne0,b_u\ne0\) by the true eigendirections of the native near-cat matrix. There is a fixed complex endpoint polydisk in \((Q,\eta)\), with radius small but independent of \(n\ge n_0\), on which the mixed orbit exists uniquely in a small exponentially boundary-localized class, is holomorphic, and obeys
\[
         |z_j|\le C\delta_e(\theta^j+\theta^{n-j}),\qquad 0\le j\le n,
                    \quad \lambda^{-1}<\theta<1 .
 \tag{4}
\]
Here \(\delta_e\) is the chosen fixed endpoint radius.

For completeness solve the forced linear problem first. Write \(w_j=(w_j^u,w_j^s)\) in place of \(f(z_j)\). Variation of constants gives
\[
 \begin{split}
 u_j&=\lambda^{j-n}u_n-\sum_{t=j}^{n-1}\lambda^{j-1-t}w_t^u,\\
 s_j&=\lambda^{-j}s_0+\sum_{t=0}^{j-1}\lambda^{-(j-1-t)}w_t^s .
 \end{split}
\]
Insert the cases \(j=0,n\) into (3). The two unknowns \(s_0,u_n\) have a linear coefficient matrix with diagonal \(a_s,b_u\) and off-diagonal \(a_u\lambda^{-n},b_s\lambda^{-n}\); its inverse is uniformly bounded for \(n\ge n_0\). Give the orbit and forcing the norm \(\max_j |z_j|/(\theta^j+\theta^{n-j})\). The displayed geometric sums, using both \(\lambda^{-1}/\theta<1\) and \(\theta/\lambda<1\), show that the linear solution has norm at most a fixed constant times the sum of the endpoint sizes and the forcing norm, uniformly in \(n\). On a small ball of this weighted norm, substituting \(w_j=f(z_j)\) has arbitrarily small Lipschitz norm by (2). Choose its radius a fixed large multiple of \(\delta_e\) inside the analytic neighborhood, then choose \(\delta_e\) small so the substitution maps it to itself and contracts by at most \(1/2\). Picard iteration is holomorphic in the endpoints and converges uniformly on the fixed polydisk, which proves (4).

The actual global horizontal graph of constant initial momentum \(\eta\) has strictly monotone expanding position projection for real endpoints, as proved in Section 2 of the HS theorem. Hence on the real endpoint box the analytic orbit just constructed is precisely the mixed-boundary trajectory of that graph, not another solution substituted for it. Choose the physical aperture much smaller if necessary, so the position and momentum projections of its support lie in a strictly smaller real endpoint rectangle inside this polydisk. The entire construction uses the same fixed \(\chi\) at each date.

We next show
\[
    \left| \frac{\partial q_0}{\partial Q}(Q,\eta)\right|
                         \asymp \lambda^{-n}
 \tag{5}
\]
on the complex endpoint polydisk, possibly reduced by a fixed factor. The derivatives here use the original physical position. Along the orbit (4), \(DF(z_j)=D+E_j\) with
\(\sum_{j=0}^{n-1}\|E_j\|\le C\delta_e\), by summing the geometric boundary layers. Start the tangent at the physical horizontal vector \((1,0)\), that is, vary initial position holding initial momentum fixed. In the eigenframe its expanding component is nonzero and the ratio of contracting to expanding components is a fixed finite complex number (in fact real at initialization). If the current ratio is \(\xi_j\), its next ratio is
\[
 \xi_{j+1}
    =\frac{(E_j)_{su}+(\lambda^{-1}+(E_j)_{ss})\xi_j}
           {\lambda+(E_j)_{uu}+(E_j)_{us}\xi_j}.
\]
Choose a fixed bound greater than the initial ratio, then reduce the endpoint radius so this bound is invariant and
\(|\xi_{j+1}|\le\vartheta|\xi_j|+C\|E_j\|\) for a fixed \(\vartheta<1\). This follows by the denominator lower bound \(\lambda-C\delta_e\), using \(\lambda^{-2}<1\). The expanding component at each step is multiplied by \(\lambda(1+e_j)\), \(|e_j|\le C\|E_j\|\), with \(\sum |e_j|\le C\delta_e\). The product of \(|1+e_j|\) is therefore bounded above and bounded away from zero uniformly in \(n\), since every \(|e_j|<1/2\). Also the final ratio can be made as small as needed for \(n\ge n_0\), by \(\vartheta^{n_0}\) and the uniform smallness of \(\delta_e\). As the final physical position has nonzero expanding coefficient \(b_u\), its derivative with respect to the initial physical position (at fixed \(\eta\)) has magnitude comparable to \(\lambda^n\). The mixed derivative of the inverse position map is its reciprocal, proving (5). In particular \(\lambda^n\partial_Q q_0\) is holomorphic, uniformly bounded on the complex polydisk, and on the real rectangle is positive and uniformly bounded below (the real graph orientation is positive). Cauchy estimates on a smaller endpoint polydisk now bound every fixed derivative of this rescaled function uniformly in \(n\). This argument uses the complex derivative product itself, not just real first derivative bounds followed by uncontrolled differentiations.

## 2. Uniform mixed phase after separating endpoint phases

Let \(S_n(Q,\eta)\) be the actual mixed generating phase of the \(n\)-step horizontal propagation of the phase \(\eta q_0\). On the endpoint polydisk it is obtained by evaluating
\[
                \eta q_0+\sum_{j=0}^{n-1}{\cal F}(q_{j+1},q_j)
\]
on the mixed orbit of Section 1, using the actual one-step phase \({\cal F}\) of the exact plane kernel and any included affine phase of the recentering integer Weyl. It is holomorphic there, and differentiation with respect to the endpoints gives \(\partial_\eta S_n=q_0\), \(\partial_Q S_n=p_n\), since all interior terms and the initial variation at prescribed momentum cancel by the canonical stationary equations. This is exactly the critical value used in the one-step leading WKB recurrence of the audited HS proof; any fixed root-independent scalar phase of the exact comb quotient can be kept separately.

Separate the pure endpoint phases by putting
\[
 R_n(Q,\eta)=S_n(Q,\eta)-S_n(Q,p_p)
                   -S_n(q_p,\eta)+S_n(q_p,p_p).
 \tag{6}
\]
Its mixed second derivative is \(\partial_Q\partial_\eta S_n=\partial_Q q_0\). Integrate this derivative along the two complex endpoint segments from the fixed-point coordinates to \((Q,\eta)\). By (5), the sup norm of \(R_n\) on the complex polydisk is at most \(C\lambda^{-n}\). Holomorphic Cauchy estimates therefore give the uniform bounds for every fixed derivative on a smaller rectangle
\[
                         \|R_n\|_{C^s}\le C_s\lambda^{-n}.
 \tag{7}
\]
At the critical duration \(n=r-1\), \(h^{-1}\lambda^{-n}=O_b(1)\), so the entire residual factor \(e^{iR_n/h}\) has uniformly bounded fixed derivatives. This is a true physical mixed generating phase estimate at critical time; removing the two separate endpoint phases will be accomplished on the finite matrix by unitary row and column multipliers, not by altering the physical chronology.

## 3. Uniform rescaled leading amplitude

The leading WKB transport of the audited HS theorem uses one actual smooth aperture after each step and one at the initial date. In the one-step exact kernel the principal coefficient is the positive half-density \(B_0=2\sqrt{{\cal F}_{Qq}}\) (exact-amplitude source Sections 6 and 8); its constant metaplectic phase cancels the fixed-sign stationary-phase factor, up to a common unit scalar. Therefore along the mixed trajectory, the principal amplitude after \(n\) propagations and \(n+1\) apertures is
\[
             a_{n,0}(Q,\eta)
                 =\left(\prod_{j=0}^n\chi(z_j)\right)
                       \sqrt{\partial_Q q_0(Q,\eta)}
 \tag{8}
\]
up to a unit scalar common to this clock. The product of inverse-horizontal-map Jacobians telescopes to \(\partial_Qq_0\). The same formula is zero if any aperture factor is zero, and hence represents the full leading marked propagation in the real endpoint rectangle. Here \(\chi(z_j)\) means the compact local copy in the original physical coordinates. It agrees with the periodic aperture on all nonzero leading graph points; all these trajectories are in one sufficiently small phase lift about the actual fixed point. On real endpoints the square root is the positive one.

For the uniform derivative bound it is important that \(\chi\) is identically one in some fixed neighborhood of \(p\). By (4), for some fixed \(J\), independent of \(n\) and endpoints in the smaller rectangle, every middle date \(J\le j\le n-J\) lies in this neighborhood. Thus all those factors in the real product (8) are identically one as functions of the endpoints, not just numerically close to one. At most \(2J\) remaining boundary factors need to be differentiated. Each orbit coordinate has uniformly bounded derivatives on the smaller endpoint polydisk by (4) and Cauchy. Since \(\chi\) is fixed smooth, the remaining product has uniformly bounded real derivatives of every fixed order. By (5) and its Cauchy consequence, the other factor \(\sqrt{\lambda^{n}\partial_Qq_0}\) has uniformly bounded real derivatives as well, using its fixed positive lower bound. Combining,
\[
                 \|\lambda^{n/2}a_{n,0}\|_{C^s}\le C_s .
 \tag{9}
\]
There is no assertion that the smooth aperture itself is holomorphic; only the classical mixed endpoint trajectory and generating phase use an analytic extension.

Choose fixed smooth cutoffs of the endpoint coordinates equal to one on the physical position and momentum aperture projections and compactly supported in this smaller rectangle. The leading amplitude is already zero outside those projections by its initial and terminal \(\chi\) factors. Multiplying by these endpoint cutoffs thus preserves the leading amplitude where the finite samples can be nonzero, and gives a compactly supported smooth extension whose derivative bounds remain uniform. Equations (7) and (9) now show that
\[
                c_{n,h}(Q,\eta)=\lambda^{n/2}
                           a_{n,0}(Q,\eta)e^{iR_n(Q,\eta)/h}
 \tag{10}
\]
is a compact endpoint symbol with every fixed \(C^s\) norm bounded independently of \(N\) at the critical duration.

## 4. First-order WKB refinement of the genuine finite chronology

We give a trace-norm error estimate for replacing the true finite matrix by its critical leading WKB matrix. The audited HS proof established the exact plane sampling intertwiner, fixed-symbol coherent quantization comparison, compact-support WKB propagation on the true single branch, and uniform inverse graph derivative bounds. We refine its *one-step* expansions to one further order, never propagate a large-time semiclassical error without the true finite contractions.

First, the fixed smooth aperture's exact coherent multiplier has the Fourier scalar \(e^{-\pi|k|^2/(2N)}+O(e^{-cN})\) in the low label box. Since \(h=(2\pi N)^{-1}\),
\[
 e^{-\pi|k|^2/(2N)}
       =1-\pi^2h|k|^2+O(h^2|k|^4).
\]
The Fourier multiplier of \(\Delta\) is \(-4\pi^2 |k|^2\). Sum the Taylor remainder and the high-label tail using the fixed smooth Fourier moments as in the original coherent quantization comparison. This gives
\[
       A=\operatorname{Op}_N(\chi+\tfrac h4\Delta\chi)+O(h^2)_{\rm op}.
 \tag{11}
\]
All derivatives of the first-order symbol are fixed smooth and its compact lift has the same support closure as the original aperture. The exact \(A\), not the approximate operator, is still used to propagate prior vector errors.

For the one-step true plane kernel, expand its real-\(h\) smooth amplitude \(B_h=B_0+hB_1+O(h^2)\) in the fixed spatial norms from the exact-amplitude source. The one-dimensional stationary phase of (3) on the evolving horizontal graph, with uniformly nondegenerate Hessian and uniformly bounded higher phase derivatives as established in the HS proof, gives the order-zero transport and the order-one correction, with pointwise remainder \(O(h^2)\) times finitely many input amplitude derivatives. More explicitly the leading transport is multiplication by the smooth principal square-root inverse graph Jacobian followed by evaluation at the inverse position map. The \(h\) coefficient is a differential operator of a fixed finite order in the old amplitude, evaluated at that same inverse map, with uniformly bounded fixed derivatives of all coefficients. This is the ordinary one-dimensional stationary phase expansion in the nondegenerate critical variable, as also stated in [Vacossin, *Spectral gap for obstacle scattering in dimension 2*, Analysis & PDE 17 (2024), Lemma 5.8, equations (5-14)–(5-15)](https://msp.org/apde/2024/17-3/apde-v17-n3-p06-p.pdf). Uniformity in the number of already iterated graphs is supplied here by the actual global-horizontal graph contraction of the HS theorem. The exact one-step kernel has uniformly bounded fixed derivatives, including the first two real-\(h\) coefficients, not merely an unknown asymptotic amplitude.

The corresponding first-order periodic pseudo-differential action on a true compact WKB state follows directly from ordinary Fourier shifts, refining the estimate of the HS theorem. For shift \(\delta=2\pi h l\), expand \(a(q+\delta)\) to first order and \(\psi(q+\delta)\) to second order; in the phase exponential the latter adds the order-\(h\) term \(i\,2\pi^2 h l^2\psi''(q)\). The ordinary midpoint factor contributes \(i\,2\pi^2 h kl\) in label \((k,l)\). Taylor remainder bounds using fixed derivatives, and \(|e^{ix}-1-ix|\le x^2/2\) for real \(x\), bound the errors by \(O(h^2)\) times fixed polynomial Fourier moments and finitely many amplitude derivatives. The fixed first-order symbol \(\Delta\chi/4\) in (11) contributes its ordinary leading multiplication at order \(h\). The order-one operator thus obtained has fixed finite differential order in the old amplitude and uniformly bounded coefficients, since the evolved graph derivatives are uniform. These local stationary-phase and pseudo-differential corrections are supported where the corresponding leading graph meets the compact support of the old amplitude and of the aperture (use support closures for differentiated cutoffs); in particular they remain in the same fixed local phase-space box after the aperture. No periodic-image branch is inserted.

As in the HS proof, for the exact plane step outside a fixed enlarged output position interval the phase is nonstationary on the compact input support and its derivative grows at least linearly with the far endpoint. Repeated integrations by parts give summable decay in the far endpoint with an arbitrarily high power of \(h\), with constants depending on finitely many input amplitude derivatives. The same holds for the far positions of the ordinary periodic-symbol action by the smooth Fourier shift tail. These estimates, together with the local uniform stationary-phase remainder, imply an \(O(h^2)\) error after the exact normalized sample-periodization, not just in a continuous plane norm. The original sampling lattice and exact quotient intertwining remain the ones established in the HS theorem; no fractional coordinate translation of the finite comb is made.

For clarity write \(L_i\) for the combined first-order transport correction at step \(i\) (the actual stationary-phase and aperture corrections above), and \(T_i a=t_i(a\circ\varphi_i)\) for its principal transport, with uniformly smooth coefficients and \(|t_i|\le q<1\) as in the HS proof. The first two amplitude coefficients obey
\[
 a_{i+1,0}=T_{i+1}a_{i,0},\qquad
 a_{i+1,1}=T_{i+1}a_{i,1}+L_{i+1}a_{i,0}.
 \tag{12}
\]
Both retain compact local support. For each fixed derivative order \(s\), a product of \(j\) consecutive \(T_i\)'s has operator bound on smooth input
\[
           \|T_{i+j}\cdots T_{i+1}a\|_{C^s}
                     \le C_s(1+j)^s q^j \|a\|_{C^s},
 \tag{13}
\]
where the factor \(q^{-s}\) from differentiating at most \(s\) factors is absorbed in the constant. This is exactly the product rule and contracting inverse-map chain bound proved in the HS theorem; it does not use a cancellation of errors. Since each \(L_i\) has fixed differential order \(s_0\), uniformly \(\|L_i a\|_{C^s}\le C_s\|a\|_{C^{s+s_0}}\). Iterating (12) with (13) therefore gives, for initially uniformly smooth amplitudes,
\[
        \|a_{i,0}\|_{C^s}\le C_s(1+i)^s q^i,\qquad
        \|a_{i,1}\|_{C^s}\le C_s(1+i)^{B_s}q^i
 \tag{14}
\]
for some fixed integer \(B_s\); the latter is the sum of \(i\) products of the two polynomial bounds with exponential factors \(q^j q^{i-j-1}\). This analysis is only in the output position variable for each real input momentum, uniformly over that momentum. No high derivative of the correction coefficient in the input momentum is needed for the argument below.

Initialize each finite orthonormal momentum beam \(e_j\) with the actual aperture \(A\). Expanding the fixed smooth ordinary midpoint factors directly in its exact finite Weyl series, to order \(h\) using (11), gives the sampled compact WKB state with phase \(\eta_j q\) and first two amplitudes \(a_{0,0}(q,\eta_j)=\widetilde\chi(q,\eta_j)\), \(a_{0,1}(q,\eta_j)\) uniformly smooth and compactly supported in the local position copy; the normalized finite remainder is \(O(h^2)\). The first correction consists of the derivative of the midpoint symbol phase in the fixed Fourier series and the symbol \(\Delta\chi/4\); its uniform bounds and compact support follow equivalently from the displayed first-order Fourier expansion. Here \(\eta_j\equiv j/N\pmod1\) is taken in the original local momentum lift. All samples are at the original finite grid, since adding an integer to \(\eta_j\) leaves the finite momentum beam unchanged.

At every subsequent marked step the two-term WKB wave \(e^{i\psi_i/h}(a_{i,0}+h a_{i,1})\) propagates to the next prescribed two-term WKB wave with normalized finite \(\ell^2\) error \(O(h^2)\), uniformly up to the logarithmic duration. This follows from the one-step expansions, the exact sampling intertwining, the fixed derivative bounds (14), and the \(O(h^2)\) actual aperture comparison (11); multiplying the first-order correction input by \(h\) leaves only order-\(h^2\) omitted terms. The finite contraction \(A U_N\) multiplies accumulated old errors by at most one. After \(n=r-1\) steps the actual matrix of the chronological product \(U_N^n K_r\), written in the finite momentum input basis, differs columnwise by \(O((1+n)h^2)\) in normalized finite \(\ell^2\) from the sum of its leading and first-correction WKB columns. The position phases of both coefficients are the same \(S_n\), but the support and norm bounds above would also suffice if their common unit scalar were kept separately. We emphasize that this error has been summed at the scale of the actual finite vector norm after every exact unitary/aperture step.

## 5. Leading matrix as a uniformly summable separated kernel

The leading sampled \(n\)-step marked matrix in the momentum input basis has entries, up to the clock-common unit scalar,
\[
             N^{-1/2}a_{n,0}(q_i,\eta_j)
                                  e^{iS_n(q_i,\eta_j)/h},
 \tag{15}
\]
with the actual finite position and momentum grid coordinates lifted in the endpoint rectangle. Its support is in the single local copy, so there is at most one nonzero lift in the exact sample-periodization. Outside the endpoint support the entry is zero. Multiply rows and columns by the unit phase factors removing respectively \(S_n(q_i,p_p)\) and \(S_n(q_p,\eta_j)-S_n(q_p,p_p)\). On rows or columns outside the support arbitrary unit entries can be used. This is a true finite unitary left/right multiplication, preserving every singular value and trace norm; it is not a physical rephasing of any orbit. By (6), (10) the resulting matrix has entries
\[
                       N^{-1/2}\lambda^{-n/2}c_{n,h}(q_i,\eta_j).
 \tag{16}
\]
The compact endpoint symbol \(c_{n,h}\) extends smoothly by periodization to the ordinary unit two-torus; the local support is strictly inside the chosen lifts, so no artificial discontinuity is introduced. Its fixed high derivative norms are uniformly bounded. Its absolutely summable ordinary Fourier coefficients therefore satisfy
\(\sum_{a,b\in\mathbb Z}|\widehat c_{n,h}(a,b)|\le C\), by fixed-order integration by parts on the two-dimensional torus. This holds for the actual \(n,h\) at the critical relation, not an extrapolation of low Fourier modes.

Each separated Fourier character \(e^{2\pi i(aq_i+b\eta_j)}\) gives a finite rank-one matrix (row and column vectors of modulus-one entries), with unique nonzero singular value \(N\). Therefore the trace norm of (16), by absolute Fourier summation and the triangle inequality, is at most
\[
                           C\sqrt N\,\lambda^{-n/2}=O_b(1).
 \tag{17}
\]
This is the advantage of controlling the true joint endpoint phase remainder in (7), beyond controlling individual momentum-beam norms.

The first-order correction matrix has every column norm bounded by \(C h(1+n)^B q^n\), from (14) and the ordinary normalized sampling of a uniformly compact leading graph. For any matrix with columns \(v_j\), its trace norm is bounded by \(\sum_j\|v_j\|_2\), writing it as a sum of the column rank-one matrices against orthonormal input basis vectors. Consequently the entire first-order correction costs at most
\[
                       C N h(1+n)^B q^n=o(1)
\]
since \(Nh=1/(2\pi)\), \(q<1\), and \(n\asymp\log N\). No joint input-momentum derivative estimate for this correction is needed. The sampled vector remainder costs at most \(C N(1+n)h^2=o(1)\) by the same rank-one column bound. Together with (17) this proves (1), because multiplication by the unitary \(U_N^n\) converting \(K_r\) to its chronological product does not change the trace norm. All estimates are for the literal fixed map and the originally defined isotropic positive aperture, now in a sufficiently small fixed local box.

## Boundary

The shorter-duration chronological Egorov proof controls a true mark but fails to identify a critically thin collapsed isotropic anti-Wick strip. The HS proof controls individual finite momentum beams at exactly critical duration. Here the new analytic mixed-boundary estimate controls the *joint* phase and leading amplitude of all such beams, and the first-order refinement reduces the matrix remainder in trace norm. Thus this argument yields a bounded trace norm for the actual noncommuting critical chronology without replacing it by a collapsed strip or assuming an anisotropic Egorov approximation at the forbidden endpoint. The trace-norm analysis after all endpoints have been factored is special to a single small hyperbolic fixed-point aperture.

The actual long Heisenberg-time marked periodic-orbit formula for the sharp run-start indicator still has to be derived separately. In particular a run-start mark selects only the corresponding marked roots of a long primitive, not all its unmarked roots. A true quantum \(O(1)\) trace-norm bound, even if transferred without error to this marked orbit observable, is not by itself the \(N^{-1/2}\) amplitude scale needed to control its unmarked canonical sector. No bound on \(V_N-8/3\), no evaluation of the full signed complement, and no BGS conclusion is asserted.

