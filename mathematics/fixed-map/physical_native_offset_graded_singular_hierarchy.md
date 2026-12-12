# A graded singular spectrum for an original one-step coordinate-offset channel

**BGS-TRACE-554 (scoped).**

Fix the original [ordinary-midpoint model](fixed_map_path_model.md), not a phase-averaged propagator. Write \(e(x)=e^{2\pi ix}\), \(G_t\) for the time \(t\) flow of \(X=(g_p,-g_q)/(2\pi)\), \(S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\), \(F_t=S\circ G_t\), \(T=S^\top\). Give all tori Haar probability. For \(i_zf(q,p)=f(q)e(zp)\), define
\[
 K_{z'z}(t)=i_{z'}^*C_{F_t^{-1}}i_z,\qquad C_Hf=f\circ H .
\]
At the literal nonzero \(t_* =10^{-80}\), each \(s_j(K_{z'z}(t_*))\) is the limit over all odd \(N\) of the \(j\)-th singular value of the **original** inverse-Heisenberg block \(P_{z'}\operatorname{Ad}(U_N^{-1})P_z\) on normalized Hilbert--Schmidt coordinate-offset spaces. This follows by taking adjoints of the swapped-offset [compact one-step operator-norm theorem, equation (4)](physical_native_bounded_integer_force_escape.md). Both directions of the same-offset block have the same singular values. Our Taylor parameter below belongs to the **limiting classical operator**: no interchange of \(N\to\infty\) with \(t\to0\), nor a practical dimension threshold, is needed or asserted.

For \(z=z'=-4\), \(K(0)\) has rank one. At \(t_*\), writing \(s_j=s_j(K(t_*))\),
\[
 \left|\frac{1-s_1^2}{t_*^2}-\frac{609\pi^2}{5000}\right|<2\cdot10^{-72}.
 \tag{1}
\]
The following are five additional **pairs** of nonzero channels. The two middle columns display *asymptotic coefficients, rounded*; the last column bounds the error between the literal \(s_{2r}/t_*^{4r},s_{2r+1}/t_*^{4r}\) and the corresponding **unrounded** coefficients. Full outward rational enclosures are in the replay.

| \(r\) | \(\gamma_{r,+}\) | \(\gamma_{r,-}\) | literal scaled error, either value |
|---:|---:|---:|---:|
|1|0.702382436354|0.00000203663004437|\(10^{-62}\)|
|2|0.469691371529|0.00261578800417|\(10^{-48}\)|
|3|0.521121432769|0.00426767958634|\(10^{-34}\)|
|4|0.644256438339|0.00600403967208|\(10^{-20}\)|
|5|0.830689520397|0.00821168869747|\(4\cdot10^{-7}\)|

For **every fixed** \(r\ge1\) as real \(t\to0\), the next pair of singular values divided by \(|t|^{4r}\) tends to explicitly defined \(\gamma_{r,+}\ge\gamma_{r,-}>0\). The infinite hierarchy is an all-orders statement at zero; it implies infinite rank at all but countably many parameters in the local real interval, **not automatically at the named nonzero pin**. There the table proves at least eleven nonzero limiting singular values; \(s_{12}(K(t_*))\le3(3000t_*)^{24}\). These are singular channels of a specified **one-step compressed adjoint**, not eigenphase gaps, a multistep trace, or an unweighted form factor.

## Analytic control in operator norm

Put \(R=1/3000\). The exact Laurent polynomial \(g=\sum c_{pl}e(pq+lv)\) has \(|p|\le9,\ |l|\le1\); with \(h_{pl}=|\Re c_{pl}|+|\Im c_{pl}|\) its two sums \(\sum h\max(|p|,|l|)\) and \(\sum h\max(|p|,|l|)(|p|+|l|)\) are \(7449/1000,51619/1000\). They follow by direct multiplication of the [native trigonometric formula](fixed_map_path_model.md); a rational replay reconstructs all 32 modes. On the maximum imaginary strip .01 the exponential multiplier is at most \(e^{2\pi/10}<1.9\), giving \(\|X\|_\infty<14.2,\ \|DX\|_\infty<620\) in induced maximum norm.

For a real output position \(x\) and input position \(y\), write \(F_t^{-1}(x,v)=(y',v')\). Its four bare roots for \(y'=y\bmod1\) are \(v_j^0=(3x-y+j)/4\), \(0\le j<4\). For \(v=v_j^0+\eta,\ |\eta|\le.0012\), start at \(Z=S^{-1}(x,v)\). Its maximum imaginary part is at most .0048; the complex flow displacement \(\Delta(Z)=G_{-t}(Z)-Z\) is bounded by \(14.2R<.004734\) for \(|t|\le R\) by integrating along a straight time radius; the strict strip margin justifies continuation. Likewise \(\|D_Z\Delta\|_\infty\le e^{620R}-1<.231\). The lifted root equation is \(\eta=\Delta_1(Z)/4\). The right hand side preserves its disk and is a contraction \(<.231\), since \(\|\partial_vZ\|_\infty=4\). Its fixed point is holomorphic in \(t\), and \(|\partial_vy'|\ge4(1-.231)\). For real small \(t\) these are all roots by negative vertical monotonicity and degree \(-4\). The compressed kernel, continued analytically, is
\[
 \sum_{j=0}^3 e(zv'_j-z'v_j)/[-\partial_v y'(x,v_j)] .
 \tag{2}
\]
It is independent of branch representatives after summation. The imaginary bounds on \(v_j,v'_j\) are .0012 and \(3(.0012)+.004734=.008334\). Thus (2) is bounded uniformly in \(x,y,|t|\le R\) for each fixed pair; for the named pair its modulus is \(<e^{2\pi\cdot4(.0012+.008334)}/(1-.231)<2\). This gives a Hilbert--Schmidt holomorphic family by Cauchy integration or dominated kernel power series. In particular every analytic remainder after deleting orders \(<d\), also after any output projection, has norm \(\le3(|t|/R)^d\) at \(|t|\le R/3\) for the named pair.

## Row support and the dominant defect for all offsets

Use horizontal Fourier indices \(k,K\) at input and output. For smooth Fourier input \(C_{F_t^{-1}}=(\,\cdot\,\circ G_{-t})\circ S^{-1}\) as a composition on functions; hence apply \((-X)^n/n!\) before the final \(T^{-1}\) frequency transformation. A single mode \((p,l)\) of the generator hitting current carrier \((k',z'')\) contributes \(2\pi(lk'-pz'')c_{pl}\) and adds \((p,l)\). In particular an order-\(n\) word contributing to \((K,z')\) must have total increments
\[
   L=4K+3z'-z,\qquad P=3K+2z'-k,\qquad |L|\le n,\ |P|\le9n. \tag{3}
\]
Smooth Fourier tests determine each HS Taylor coefficient of (2). For arbitrary fixed offsets this gives \(\|K_{z'z}(t)\|=O_{z,z'}(|t|^{\mathrm{dist}(z-3z',4\mathbb Z)})\). If the bare row \(K_0=(z-3z')/4\) is integral, it has one bare input \(k_0=3K_0+2z'\); all other rows vanish to order at least four.

The squared norm of this one row equals the squared norm of the projection of \(e(k_0q+zv)\circ G_t\) onto vertical frequency \(z\), by adjunction and \(C_{F_t}e(K_0q+z'v)=e(k_0q+zv)\circ G_t\). The full vector has real-time norm one. The order-one complementary projection has norm squared
\[
  4\pi^2\sum_{p,\ l=\pm1}(lk_0-pz)^2|c_{pl}|^2
   = \pi^2(9k_0^2+150z^2)/20000. \tag{4}
\]
Indeed \(c_{pl}=(-3-4li)t_p/1000\), \(t_0=1,\ t_{\pm1}=-1/2,\ t_{\pm7}=1/2,\ t_{\pm6}=t_{\pm8}=-1/4\); \(\sum t_p^2=9/4,\sum p^2t_p^2=75/2\), and the mixed term vanishes. The orthogonal omitted rows can change the **squared** top singular value by at most their squared operator norm \(O(t^8)\). Therefore \(1-s_1^2=(4)t^2+O_{z,z'}(|t|^3)\), where \((4)\) means its right-hand side. At \((z',z)=(0,0)\) the constant is exactly fixed and \(s_1=1\). At the named pair \(K_0=2,k_0=-2\), the complex-time vector in the preceding projection has norm \(<2\) on the radius \(R\) (use the same displacement estimate on real initial points); its omitted orders \(\ge2\) are bounded by \(3(|t|/R)^2\). The complement first-jet norm is \(<2\). The squared defect error at \(t_*\) is thus at most \(13|t_*|^3/R^2+9(|t_*|/R)^8\), giving (1).

## Independence and the actual singular-value grading

Label the named output row \(K=2+m\), and let \(a_m\) be its leading row, the coefficient of order \(4|m|\). Row \(a_0\) is the single unit coefficient at input \(-2\). For \(m\ne0\), an order \(4|m|\) word is forced to use **only** \(l=\operatorname{sgn}m\); its horizontal input is \(3m-2-\sum p_i\) and \(|p_i|\le8\). The extreme input \(k=35r-2\) in row \(m=r>0\) requires the constant word \(p_i=-8\); every determinant before multiplication is \(35r-34\). For \(m=-r<0\), \(k=-35r-2\) requires \(p_i=8\) and every determinant is \(35r+34\). These are nonzero. The opposite row at the same grade and both rows of every lower grade cannot reach that extreme. The two new rows are therefore linearly independent modulo **all** earlier rows, recursively: use both extreme columns, not just one large entry in one row. The explicit two-output map \(R_r\) has rows \(a_{-r},a_r\) in their own output coordinates. If \(P^0\) is the projection onto the earlier row space (Riesz-identified with a subspace of the input), define \(\gamma_{r,\pm}\) as both singular values of \(R_r(I-P^0)\). They are positive.

We give the block argument needed to turn the row calculation into **both** singular asymptotics. Let \(A_t\) contain all rows \(|m|<r\) of \(K(t)\), \(P_t\) its row projection, and \(q=|t|^{4r}\). By (2),(3),
\(K(t)=A_t+qR_r+E_t\), \(\|E_t\|\le3(|t|/R)^{4r+1}\) for the named pair. Rescale each row of \(A_t\) by \(t^{-4|m|}\); the resulting row map converges in norm to the independent earlier family. Thus \(P_t\to P^0\) and the least nonzero singular value of \(A_t\) is \(\gtrsim_r |t|^{4(r-1)}\). On domain \(P_t\) the range of \(A_t+qR_r\) is the graph over the earlier output rows of \(qR_r(A_t|_{P_t})^{-1}\); its tilt is \(O_r(t^4)\). On domain \(I-P_t\), the only output is \(qR_r(I-P_t)\), in the orthogonal new rows. Project this latter map off the graph: the resulting change has norm \(O_r(qt^4)\), and now the two domain blocks have orthogonal images as well. The first block has \(2r-1\) singular values \(\gg_r q\), while the other block, divided by \(q\), differs in norm by \(o(1)\) from \(R_r(I-P^0)\). Singular-value perturbation by operator norm proves the claimed pair, not merely a bound on a determinant. The nonzero extreme-column minor at each finite grade gives a not-identically-zero analytic finite determinant. Its real zeros are discrete in \((-R,R)\); outside the countable union over grades the rank is infinite. This generic consequence does not imply infinite rank at any prescribed nonzero \(t\).

## Exact finite constants and their effective use

Up to a unit phase constant on the row, \(a_{\pm r}\) has real integer entries times \(h_r=(2\pi/800)^{4r}/(4r)!\): extract the common phase of \(-3-4li\), and use the weights \(4t_p\). At grade one independently enumerate all \(2\cdot9^4=13122\) ordered words. After removing the bare input \(-2\), the integer row Gram is
\[
 \begin{pmatrix}19626855216817316964&-57716413608\\-57716413608&165016804\end{pmatrix},\qquad
 \det=3238757589265520927526685392 .
\]
For all five grades the independent reverse recursion starts at the output carrier \(u=3m-2,\ v=-4+4m\), uses \(u\mapsto u-p,\ v\mapsto v-l\), and multiplies by \(4t_p(lu-pv)\). This determinant equals the forward value since a seed has zero determinant with itself. For the unscaled integer family, the projected two-row Gram is the Schur complement of the full earlier row Gram; their row scales/phases do not affect its span. Multiply the singular values of that complement's square root by \(h_r\). Rational LDL pivots, integer square brackets, and outward Machin \(\pi\) bounds certify the displayed results. The verifier also proves \(\|R_r\|_{\rm HS}<1\) using \(\pi<22/7\), and minimum singular value \(>10^{-6}\) of each graded-rescaled **entire** row family through \(r\le5\): at \(\pi=3\) test its Gram minus \(10^{-12} I\) by strictly positive exact LDL pivots; enlarging the positive individual row scales cannot decrease the least full-row singular value (apply the adjoint to row coefficients). The empty and bare initial cases require no numerical conditioning.

More explicitly at \(t_*\) the norm error of the earlier rescaled row map is at most
\(d=3\sqrt{2r-1}|t_*|R^{-(4r-3)}\), by rowwise Cauchy remainders. Its least row singular value is \(>10^{-6}-d\), so \(\|P_t-P^0\|\le4\cdot10^6d\): estimate the distance of each unit row-space vector to the other space by expressing it with coefficient norm \(\le(10^{-6}-d)^{-1}\), in both directions. The graph tilt in the preceding argument is \(\le 3\cdot10^6|t_*|^4\). Projecting the lower block off that graph and comparing its singular values with the projected limiting rows costs at most \(6\cdot10^6|t_*|^4+4\cdot10^6d\) after dividing by \(q\), counting both the orthogonalization perturbation and its change to the small block. Adding \(3|t_*|R^{-(4r+1)}\) gives the last column by rational comparison; the large block stays larger than \(q\) even after all bounds. Finally, all rows \(|m|\ge6\) start at order 24, giving the asserted rank-eleven approximation bound without relying on cancellation among these rows.

**Verification boundary.** Analytic continuation, compact block convergence, and the singular-perturbation argument are mathematical proofs; the supplied Lean file checks finite index/Gram arithmetic only. A separate direct original-matrix replay checks commutator signs, ordinary midpoint phases and modular aliases on odd grids. Arithmetic escaping modes at small \(N\) must not be used to pronounce a reversed-order small-\(t\) quantum hierarchy. No multi-step trace, BGS law, full spectral gap, or Haar-random eigenvectors follow.
