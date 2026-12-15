# Escape from prescribed macroscopic slab sequences in the pinned signed sum

BGS-TRACE-756. Quantitative project proof, 15 December 2026. Actual zero-character odd matrix \(U=e^{i\tau N A_N}M_N\), \(\tau=10^{-80}\). All matrix norms below are operator norms except where indicated. The proof uses the native one-step *exact* analytic plane kernel, not a propagated asymptotic approximation.

## L1. Statements

Let \(Q_i\) be any predetermined sequence of diagonal projections onto the coordinate positions in intervals of length at most \(1/7+O(1/N)\) in turns. The centers may vary at every step and with N, and intervals can wrap around zero. Endpoint conventions are arbitrary for individual projections. Set \(D_i(u)=Q_i+u(I-Q_i)\). There are fixed \(c,C>0\) such that, uniformly in the schedule and \(|u_i|\le1/2\),
\[
 \big\|D_n(u_n)U\cdots D_1(u_1)U\big\|
 \le C\exp[-c n/(\log N)^2]\qquad(n\ge1).                         \tag{L1}
\]
This holds, in particular, for the sharp product with \(u_i=0\). The left side is a norm **after** coherent summation over the admitted positions.

Three consequences will be proved below.

1. For each fixed prescribed schedule of length \(m\asymp N\), the sum of absolute values of its normalized signed trace coefficients with at most \(c_1m/\log^2N\) outside visits is \(O(\exp[-c_2m/\log^2 N])\). For any one prescribed slab Q, all first-return matrices on \(P=I-Q\) with gap \(j\ge A\log^3N\) are collectively \(O(N^{-D})\) in the sum of operator norms, for any desired D by choosing A. The full signed band can discard long avoidance of P, not merely one marked time.
2. In a partition into seven such intervals (in particular the rounded native Jacobi slabs), histories changing slab at most \(\kappa m/(\log^2N\log\log N)\) times cyclically have exponentially small total even after summing the **absolute values of schedule subtotals**, for fixed sufficiently small \(\kappa>0\).
3. On the full canonical band \(5N/4\le m\le7N/4\), the signed normalized trace of the union of *all* cyclic histories containing at least one run of \(\lceil A\log^3N\rceil\) consecutive dates in any one of these seven slabs is \(O_D(N^{-D})\), for each D and sufficiently large \(A=A(D)\). The corresponding additive full energy error for arbitrary bounded clock weights is also smaller than any prescribed fixed inverse power, increasing A if necessary. No boundedness of the original energy is assumed.

These restrictions do not bound the full sum over unrestricted high-entropy schedules. In particular no value of the target primitive complement follows.

## L2. Smoothed arbitrary schedules and exact lifted Poisson representation

Write \(h=(2\pi N)^{-1}\), \(R=\lceil20\log N\rceil\). For interior dates \(1\le i<R\) choose a real lift \(c_i\) of each center, \(J_i=[c_i-.075,c_i+.075]\), \(\sigma=N^{-1/4}\). Define the entire real-line Gaussian convolution
\[
 W_i(z)=(2\pi\sigma^2)^{-1/2}\int_{J_i} e^{-(z-a)^2/(2\sigma^2)}\,da.
\]
Let \(H_i\) be the diagonal of \(\sum_{k\in\mathbb Z} W_i(x/N+k)\). Since the real translates of \(J_i\) are disjoint, \(0\le H_i\le1\); on the prescribed Q sites, \(1-H_i\ll e^{-c\sqrt N}\) by the fixed positive margin. On a complex displacement v,
\[
 |W_i(u-iv)|\le \exp\big((v^2-\operatorname{dist}(u,J_i)^2)/(2\sigma^2)\big).
                                                                    \tag{L2}
\]
This follows from the real Gaussian half-line tail bound (or the trivial real bound one inside).

Use [fixed_power_plane_comb_flatness.md, §§1,3] at one step, in the conventions of TRACE-113 §2. For any lifted endpoint grid pair \(Q',q'\), the exact element is
\[
 U_{NQ',Nq'}=\frac{\zeta_N C_h}{N}
       \sum_{\ell=0}^3 e^{iF(Q',q'+\ell)/h} B_h(Q',q'+\ell),
 \quad |C_h|=(8\pi h)^{-1/2},\quad
 F=-(3Q'^2-2Q'q'+3q'^2)/8+G.
\]
The right side is separately periodic under any integer change of a grid lift. In the comb proof the input index represents \(\sum_{k\in\mathbb Z}\delta(q-q'-k)\), unchanged by integral translation; the output comb coefficient is periodic by preservation of the same quotient. Equivalently, the four-residue periodization at an arbitrary grid lift is the same comb matrix coefficient, not necessarily termwise the same image. We periodize **before** selecting images.

The maintained TRACE-113 §2 Dyson estimate, using the exact amplitude source mathematics/spectral_research/proofs/research_continuation_2026_10_20/exact_amplitude.md §§1–8, bounds the nth nonconstant Dyson term by \((4.4\cdot10^{-72})^n\) on the fixed working strip. Its initial value is one. Hence \(|B_h|\le1.001\) on a smaller fixed spatial strip, uniformly in real h. The same source (4) gives \(\|G\|_{.003}\le10|\tau|/(2\pi)\); in particular first and second partials are \(<10^{-60}\) on a sufficiently small fixed substrip by Cauchy. These small constants, rather than a crude upper bound 2 for the amplitude, matter.

For a kernel element of \(U H_{R-1} U\cdots H_1 U\), fix real grid lifts \(q_0,q_R\) of the row and column endpoints in chronological order (input \(q_0\), output \(q_R\)), and use \(c_0=q_0,c_R=q_R\). No slab constraint on them is required. Expand every wrapped Gaussian over its translates. By periodicity just proved the \(R-1\) finite position sums can be replaced by sums over the whole lifted meshes \(N^{-1}\mathbb Z\), with just one real \(W_i\) at each variable. Only now expand the four images at each step. Each real integrand is Schwartz for fixed R,N: its phase has polynomially growing derivatives, its amplitude has bounded derivatives on real endpoints, and each integrated variable carries a real Gaussian tail. Poisson summation in these \(R-1\) variables gives an absolutely convergent sum of integrals with common prefactor of modulus \(|C_h|^R/N\), indexed by \(\ell_i\in\{0,1,2,3\},1\le i\le R\) and \(n_i\in\mathbb Z,1\le i<R\). The integrand is
\[
 e^{iS(q)/h}\prod_{i=1}^{R} B_h(q_i,q_{i-1}+\ell_i)
               \prod_{i=1}^{R-1} W_i(q_i),\qquad
 S=\sum_{i=1}^R F(q_i,q_{i-1}+\ell_i)-\sum_{i=1}^{R-1} n_i q_i.
\]
All estimates below are uniform in the chosen endpoint lifts and centers.

## L3. Image entropy and invalid-branch bounds

The real action is strictly concave, with negative Hessian
\(H_0+O(10^{-58})\), \(H_0=\operatorname{tridiag}(-1/4,3/2,-1/4)\ge I\).
It has a unique real maximizer \(x=(x_i)\) by the coercive quadratic part, with endpoints fixed. Put
\[
 d_i=\ell_i-3\ell_{i+1}-4n_i,\qquad
 a_i=6c_i-c_{i-1}-c_{i+1}.
\]
Given \(\ell_1\) and all \(d_i\), the remaining images and n's are uniquely determined, since 3 is invertible modulo four. Stationarity gives
\(6x_i-x_{i-1}-x_{i+1}=d_i+O(10^{-58})\).
Call a branch valid if \(|d_i-a_i|\le.8\) at every interior date. Each such interval contains at most two integers, hence at most \(4\cdot 2^{R-1}\) branches are valid.

For each branch separately deform to \(q_i=x_i+v_i-i\psi(v_i)\), with smooth odd monotone fixed saturation, derivative between 0 and 1, equal to identity near zero and constant at a small fixed height within the common strip on the tails. Write \(P(v)=v\psi(v)\ge |v|\min(|v|,\delta)\) for some fixed \(\delta>0\). Gaussian factors justify the shift: on the bounded imaginary strip the oscillatory modulus grows at most exponentially linearly in the real variables for fixed N,R,n, dominated by their real Gaussian tails. As in §2 of the plane-comb proof, stationarity cancels all linear terms, monotonicity controls neighboring cross terms of the quadratic action, and the strip Hessian controls the two perturbation edges per variable. Explicitly
\[
 \operatorname{Im} S\ge(1-10^{-50})\sum_i P(v_i).
\]
For \(D_i^{\rm dist}=\operatorname{dist}(x_i+v_i,J_i)\), (L2) and \(\psi(v_i)^2\le P(v_i)\) therefore bound the nonamplitude integrand by
\[
 \exp\!\left[-\frac{.9}{h}\sum_iP(v_i)
              -\frac{\sqrt N}2\sum_i (D_i^{\rm dist})^2\right].           \tag{L3}
\]
The contour Jacobian is bounded by \((\sqrt2)^{R-1}\).

Here is a summable invalid-branch estimate. The stationarity relation and \(|x_i-c_i|\le.075+D_i^{\rm dist}+|v_i|\) give
\[
 \sum_i (|d_i-a_i|-.7)_+
  \ \le C_\delta\sum_i\big(P(v_i)+(D_i^{\rm dist})^2\big).
\]
Indeed the total nominal half-width at a vertex is at most \(8\cdot .075=.6\); in each of the neighboring absolute errors use \(t\le.005+C_\delta P(t)\) for \(|v|\), and \(t\le.005+50t^2\) for the distance. The resulting additional constant .08 leaves room for the Hessian-independent derivative error; endpoints contribute zero. Sum the local inequalities. Reserve half the damping in (L3) for integration; the remaining factor is at most
\(\exp[-c\sqrt N\sum_i(|d_i-a_i|-.7)_+]\).
Uniformly in a, the integer sum of that weight at one site is at most an absolute constant; restricted to \(|d-a|>.8\) it is \(O(e^{-c'\sqrt N})\) by a geometric tail. Summing by a union over the invalid date, and using
\(\int_{\mathbb R}e^{-.4 P(v)/h}dv\ll\sqrt h\),
gives an invalid contribution to the entry bounded by
\(N^{-1/2} R C^R e^{-c'\sqrt N}\). This argument does not assume that there are finitely many Poisson frequencies.

## L4. Valid branches and the sharp determinant factor

On valid branches the part outside the common identity region of \(\psi\) costs \(N^{-1/2} R C^R e^{-c/h}\) by (L3) and a union bound, including the valid count. Within the identity region, before discarding the quadratic cross terms the imaginary action is bounded below by \(v^T(H_0-10^{-50} I)v\). The loss from the imaginary Gaussian factor in (L2) is only \(h\sqrt N/2=o(1)\) on that diagonal. Thus a single branch integral, apart from the common \(|C_h|^R/N\), has modulus in this region at most
\[
  1.001^R(\sqrt{2\pi h})^{R-1}
            \det(H_0-.01 I)^{-1/2}.
\]
The successive positive pivots start at 1.49 and obey
\(p_{j+1}=1.49-1/(16p_j)>1.44\) whenever \(p_j\ge1.44\);
hence the determinant is at least \(1.44^{R-1}\). Inserting the prefactor and all \(4\cdot2^{R-1}\) valid branches, use
\(|C_h|\sqrt{2\pi h}=1/2\) and \(\sqrt{1.44}=1.2\)
to bound each kernel entry by
\[
 C N^{-1/2}(.84)^R+N^{-1/2} R C^R e^{-c'\sqrt N}.
\]
The constants are independent of the centers. The matrix norm is bounded by N times the maximum entry; at \(R=\lceil20\log N\rceil\) the resulting smoothed norm tends to zero.

## L5. From the smoothed escape to hard products

For a unit input let \(v_0=f,\ v_j=D_j(u_j)U v_{j-1}\) and \(\Delta=1-\|v_R\|^2\). The exact norm loss gives
\[
 \sum_{j=1}^R\|(I-Q_j)U v_{j-1}\|^2\le4\Delta/3.
\]
In the first \(R-1\) steps replace each \(D_j\) by \(H_j\). Telescope with earlier factors the original hard/attenuated ones and later factors the smoothed contractions. The cost in norm is at most
\(C R e^{-c\sqrt N}+2\sqrt{4R\Delta/3}\).
Keep \(D_R\) as the last contraction. The smoothed comparison has norm \(o(1)\) by L4, so
\(\sqrt{1-\Delta}\le o(1)+2\sqrt{4R\Delta/3}\).
This forces \(\Delta\ge c_0/R\) for every unit input. There is no appeal to monotonicity under intermediate projection enlargement. Grouping arbitrary n into full blocks of length R and a contraction remainder proves (L1).

## L6. Consequences for actual signed histories

For a fixed m-schedule identify all \(u_i=u\). The normalized trace of the product is the ordinary polynomial in which the coefficient at k sums exactly paths with k outside visits. On \(|u|=1/2\) its modulus is bounded by (L1); by Cauchy, summing the absolute coefficients through \(c_1m/\log^2N\) costs at most \(C2^{1+c_1m/\log^2N}e^{-c m/\log^2N}\), proving the claim with small enough fixed \(c_1\). With Q fixed and \(P=I-Q\), \(B_j=PU(QU)^{j-1}P\) has norm \(\ll e^{-c(j-1)/\log^2N}\), so
\[
 \sum_{j\ge r}\|B_j\|\ll(\log N)^2 e^{-c(r-1)/\log^2N}.
\]
For \(r=\lceil A\log^3N\rceil\) this is smaller than any desired fixed inverse power by increasing A. In R1 of [the short-return channel proof](physical_native_pinned_return_channels.md) replace \(\Phi\) by its polynomial through gap \(r-1\); the latter has norm at most \(1+\delta\) on the unit circle, \(\delta=\sum_{j\ge r}\|B_j\|\). The difference of kth powers has norm at most \(k\delta(1+\delta)^{k-1}\). Since \(k\le m=O(N)\) and the trace costs at most N in op norm, the normalized error is \(O(N^2\delta e^{O(N\delta)})\), and the no-visit trace is already negligible. This handles the actual first-return **long** gaps, not just finite projections.

For a partition into seven intervals the number of schedules with at most k cyclic label switches is bounded by \(7\sum_{j\le k}\binom mj 6^j\): choose the initial label, change dates and new labels, ignoring consistency costs on closure. With \(k=\lfloor\kappa m/(\log^2N\log\log N)\rfloor\) and \(m\asymp N\), its logarithm is at most \(C\kappa m/\log^2N\) for any sufficiently small fixed \(\kappa>0\) and all N sufficiently large (use \(\binom mj\le(em/j)^j\)). Apply (L1) at \(u=0\) and take \(\kappa\) small.

Finally mark a start of a run of r positions in one slab a by requiring the preceding date outside a, and the next r positions, including that start, inside a. The event that there is a cyclic run of length at least r is the union of these events plus the seven all-constant schedules. Use inclusion–exclusion over their starts. A compatible nonempty set of t starts has cyclic spacings at least r: if closer, the overlapping dates require the same label, contradicting the preceding-outside condition. At exact spacing r a preceding-outside mark coincides with the last site of the earlier run; it is **redundant** when the labels differ, and yields zero when they agree. All other outside marks occupy dates in the complement of the selected runs. Thus the product factors into t intact r-blocks of norm \(\le C e^{-c r/\log^2 N}\) and contractions between them. The normalized trace is at most the product of those bounds. Summing the absolute inclusion–exclusion terms gives
\[
  (1+7C e^{-c r/\log^2N})^m-1
\]
plus \(7C e^{-c m/\log^2N}\) for the constant schedules. This proves consequence 3, since \(|z_m(U)|\le1\), the clock weights are bounded and there are only \(O(N)\) clocks. It is not a bound for the sum of the moduli of individual coordinate words.

### Sharp finite-contour strengthening for seven-slab words

Sharper additive support proof, 15 December 2026. This strengthens the earlier log-squared open estimate on genuine seven-slab words. The matrix is exactly the original pinned \(U=e^{i\tau N A_N}M_N\), \(\tau=10^{-80}\), zero character, odd N. The basic estimate uses neither an auxiliary coupling nor a smoothed mask, nor restrictions on the number of changes of the prescribed slab. The consequence is a signed removal theorem for actual coordinate histories, not a bound for the sum of absolute microscopic path amplitudes.

### S1. Sharp statement

Each date i has a prescribed projection \(Q_i\) onto a consecutive cyclic interval of the physical coordinate basis whose number of sites lies between \(.142N\) and \(.144N\). This includes every native rounded seventh slab for all sufficiently large N. The centers may be arbitrary, changing with i and N. With \(\rho=.995\), one absolute threshold, and an absolute C,
\[
 \max_{x,y}|(Q_n U\cdots Q_1 U)_{xy}|\le C N^{-1/2}\rho^n,
 \qquad
 \|Q_n U\cdots Q_1 U\|\le C\sqrt N\,\rho^n
 \quad(n\ge1).                                                     \tag{S1}
\]
The norm estimate need only be useful for \(n>C'\log N\); no short-block norm saving is implied. A smaller arbitrary projection at an intermediate date need not improve the norm. No change of quantum phases or averaging is performed.

For a fixed partition into seven such intervals (not necessarily exact sevenths), prescribe a dictionary of at most \(\exp(10^{-4} r)\) words of length r in that seven-letter alphabet. On clocks \(m\asymp N\), for each desired \(D>0\) put \(r=\lceil A_D\log N\rceil\) with \(A_D\) sufficiently large. The normalized signed trace of the union of **all cyclic coordinate histories having any dictionary word at any start** is \(O_D(N^{-D})\); this is uniform in the chosen dictionary, which may depend on N and m. The resulting unrestricted additive energy change is smaller than any prescribed fixed inverse power, increasing \(A_D\) if necessary. Neither value of the energy is estimated by this statement. Sections S6–S7 detail the consequences and the wrap and inclusion–exclusion issues.

### S2. Exact finite contour identity and image accounting

Use the exact one-step input in fixed_power_plane_comb_flatness.md §§1,3 and fixed_kick_uniform_trace_bound.md (TRACE-113 §2), with \(h=(2\pi N)^{-1}\):
\[
 U_{NQ,Nq}=\zeta_N\frac{C_h}{N}
   \sum_{\ell=0}^3 e^{iF(Q,q+\ell)/h} B_h(Q,q+\ell),\qquad
 |C_h|=(8\pi h)^{-1/2},\quad |\zeta_N|=1,
\]
\[
 F(Q,q)=-(3Q^2-2Qq+3q^2)/8+G(Q,q).
\]
Here Q and q denote any real lifts of output and input grid points. The four-image sum as a whole gives the same element on any lifts: changing the input lift reindexes the source comb, and the output coefficients are periodic by preservation of the quotient. Equivalently use the periodization proof with those lifts. Separate images need not be periodic.

On a fixed sufficiently small complex strip \(|B_h|\le1.001\), and the first and second partial derivatives of G have modulus below \(10^{-60}\), uniformly in the real lifts and in sufficiently small positive h. Indeed the exact analytic amplitude proof (mathematics/spectral_research/proofs/research_continuation_2026_10_20/exact_amplitude.md, §§1–8) starts at one, and TRACE-113 §2 records its uniform nth nonconstant Dyson term bound \((4.4\cdot10^{-72})^n\) on the working strip. The G bound there, \(\|G\|_{.003}\le10|\tau|/(2\pi)\), gives the indicated derivative statement by Cauchy. These small constants matter; merely assuming a bound two on the amplitude would not establish (S1).

Fix a matrix entry with freely lifted \(x_0,x_n\), the input and output coordinates, setting the entry to zero if the last projection omits \(x_n\). For each of the \(L=n-1\) internal coordinates choose a consecutive lift of its grid interval and write \(J_i=[c_i-a_i,c_i+a_i]\) for the real interval cut exactly halfway between neighboring grid points at each end. Thus \(a_i\in[.071,.072]\), and both endpoints are half-grid points \((k+\tfrac12)/N\). Put \(c_0=x_0,c_n=x_n\).

For a function f holomorphic in a neighborhood of J and a fixed strip about it, use the exact finite identity
\[
 \frac1N\sum_{x\in J\cap N^{-1}\mathbb Z} f(x)
   =\int_J f(x)\,dx
   +\sum_{\pm}\int_{\Gamma^\pm}
         \frac{f(z)}{\exp(\mp2\pi iN z)-1}\,dz .                         \tag{S2}
\]
The paths run from the left to the right endpoint by first going vertically to height \(\pm\delta\), then horizontally, finally vertically back, with \(0<\delta<1\) fixed inside the common strip. For example, integrate f against the Abel-regularized comb \(\sum_{k\in\mathbb Z}v^{|k|}e^{2\pi iNkx}\) on J and let \(v\uparrow1\). Its limit is the indicated grid sum because the endpoints are not grid points and the Poisson kernels are an approximate identity of total mass \(1/N\) per period. Deform positive frequencies upwards and negative ones downwards, sum the geometric series and take the limit. On each vertical segment the endpoint half-grid sign gives modulus at most \(e^{-|\operatorname{Im}z|/h}\) for the summed multiplier, uniformly in v; on each horizontal segment at most \(2e^{-\delta/h}\) for large N. This proves (S2), with no asymptotic endpoint correction.

For each choice of plane images \(\ell_1,\ldots,\ell_n\in\{0,1,2,3\}\), choose integers \(k_i\) and use the analytic phase
\[
 S(x)=\sum_{j=1}^n F(x_j,x_{j-1}+\ell_j)-\sum_{i=1}^{L}k_i x_i.
\]
The subtracted turns do not change any sampled value. Write
\[
 b_i=6c_i-c_{i-1}-c_{i+1},\quad
 d_i=\ell_i-3\ell_{i+1}-4k_i,\quad D_i=d_i-b_i.
\]
Choose the unique \(k_i\) giving \(D_i\in[-2,2)\). Conversely, given \(\ell_1\) and one integer \(d_i\) in each of these four-value ranges, the successive \(\ell_{i+1}\) and \(k_i\) are unique, since 3 is invertible modulo four. Thus we will sum four initial images and at most four digit choices per internal date, not four extra images on top of those digits.

Apply (S2) at the L internal positions, with common overall prefactor of modulus \(|C_h|^n/N\). Each coordinate is integrated either on its real interval or one of six alias pieces, the two horizontal and four vertical segments. For real coordinates \(x_i\in J_i\), including the real parts along alias paths, put \(t_i=x_i-c_i\), with \(t_0=t_n=0\). Then
\[
 g_i:=\partial_i S(x)=(D_i-6t_i+t_{i-1}+t_{i+1})/4+e_i,
 \qquad |e_i|<10^{-58},\qquad |g_i|<.65 .                          \tag{S3}
\]
The sign and the factor four follow by differentiating the two adjacent quadratic actions separately. The negative real Hessian is tridiagonal with diagonal \(1.5+O(10^{-58})\) and off-diagonal \(-.25+O(10^{-58})\).

### S3. Mixed contour and uniform damping

Fix the alias variables on their chosen segments. In each remaining real variable use the joint deformation \(z_i=x_i+i v_i\), with
\[
 v_i=\operatorname{sgn}(g_i)\min\{|g_i|/a,\ \operatorname{dist}(x_i,\partial J_i),\ \delta\},
 \qquad a=2.3.                                                     \tag{S4}
\]
For alias variables \(x_i,v_i\) already denote their real and imaginary parts. All \(g_i\) are evaluated at the full real x, not the complex coordinates. The map on the real rectangle is Lipschitz. During the graph homotopy \(x_i+i s v_i\), \(0\le s\le1\), one has \(v_i=0\) on either face for the ith variable. The holomorphic top form in the real-group variables vanishes on the swept side of that face because \(dz_i=0\) there. Thus Stokes proves the equality of integrals; alternatively interpolate the graph on a refining shape-regular triangulation respecting those faces, apply Stokes simplex by simplex, and pass by dominated convergence. For fixed N and n the affine interpolants have bounded gradients and converge in derivative at differentiability points of the Lipschitz field: subtract its linearization and use the bounded shape ratio. The strip is preserved. Alias denominators contain no variable being deformed.

The imaginary part of the quadratic phase is **exactly** its real gradient dotted with all imaginary shifts; there is no imaginary quadratic cross term, including across real and alias groups. Taylor's integral bound edge by edge for G gives
\[
 \left|\operatorname{Im} S(x+iv)-\sum_i g_i v_i\right|
       \le 10^{-50}\sum_i v_i^2.
\]
For real-group indices \(g_i v_i\ge a v_i^2\); for aliases use \(|g_i|<.65\) and their denominator damping. Hence the modulus of the exponential times the alias multipliers is bounded by
\[
  \prod_{\rm real}\exp(-.999\, g_i v_i/h)\,
  \prod_{\rm alias}2\exp(-.34\,|v_i|/h).                             \tag{S5}
\]
In particular a fixed alias coordinate costs \(O(h)\) after integration in arc length, vertical or horizontal. We have not taken separate absolute values of different stationary branches at the grid stage or assumed sign conditions on mixed quadratics.

For the real-group Jacobian use Hadamard row bounds almost everywhere. On the gradient branch the row norm of \(I+i Dv\) is at most \(\sqrt{1+2.376/a^2}\), since \(1.5^2+2(.25)^2=2.375\). On a distance branch it is at most \(\sqrt2\); on saturation it is one. At coincidences of branches use either agreeing derivative at differentiability points, or discard the null nondifferentiability set. The determinant involves only the deformed variables, so derivatives in alias variables are not needed.

### S4. Interior, one-sided boundary, and bad coordinates

Call a date good if it is in the real group, is not on the saturation branch, and \(|g_i|\le.001\). Keep a record of whether the gradient or boundary branch is used there. All remaining dates are called bad. A real bad date in saturation costs \(O(h)\) in its one-dimensional integration since \(g_i v_i\ge a\delta^2\). At \(|g_i|>.001\) the gradient branch is exponentially damped and the distance branch has integrable bound \(C\exp[-.000999\operatorname{dist}(x_i,\partial J_i)/h]\), also costing \(O(h)\). Together with aliases, after charging the common \(|C_h|\,1.001\) per date these terms cost \(O(N^{-1/2})\) each. There are only boundedly many contour/branch choices per bad date. The estimates leave factorized majorants in the individual bad variables and are independent of all other coordinates.

For any good gradient subset T condition on the other real parts. The map \((x_i)_{i\in T}\mapsto(g_i)_{i\in T}\) is injective by strict negative definiteness on the rectangle. The absolute Jacobian is at least \(1.45^{|T|}\): the principal tridiagonal blocks start with a pivot bigger than 1.49 and each next pivot is at least
\(1.499-(.251)^2/1.45>1.45\).
Use the stronger actual diagonal bound 1.499 throughout. Change variables on the integration subset for this classification and enlarge the gradient image to \(\mathbb R^{|T|}\) after bounding the other factors. The per-site cost of these gradient indices, including the contour Jacobian row, amplitude and \(|C_h|\), is at most
\[
 c_g=\frac{1.001\sqrt{1+2.376/a^2}}{1.45}\sqrt{\frac{a}{8\cdot .999}}
 <.446 .                                                         \tag{S6}
\]

On any good boundary branch, \(\operatorname{dist}(x_i,\partial J_i)\le .001/a\), so \(|t_i|\ge.071-.001/a>.070\). By (S3), \(D_i\) has the sign of \(t_i\), as \(6\cdot.070-2\cdot.072-.004>0\). Thus for a fixed choice of the digit only **one** end of the interval is possible, independently of the neighboring variables. By \(g_i v_i\ge a v_i^2\), integrate its factored Gaussian majorant on that half-line. The cost including the same factors is at most
\[
 c_e=1.001\,(8\pi h)^{-1/2}\sqrt2
       \int_0^\infty e^{-.999 a t^2/h}\,dt
     =\frac{1.001}{4\sqrt{.999 a}}<.166.                            \tag{S7}
\]
The two constants are, respectively, below .445820 and .165093. The argument integrates gradient variables first after taking the factorized bounds for all other dates, so no independence of the classifications is assumed.

### S5. Digit pruning and uniform exponential

For any good index,
\[
 |D_i|\le8\cdot .072+.004+10^{-56}<.581.
\]
There are at most two such integer choices for \(d_i\). Mark a good date binary if its centered interval \(|d_i-b_i|\le.581\) contains two integers, regardless of which actually occur. At a binary date both choices satisfy \(|D_i|\ge.419\), one of either sign. Equation (S3) then forces
\[
 \operatorname{sgn}t_i=\operatorname{sgn}D_i,\qquad
 |t_i|\ge(.419-.144-.004-10^{-56})/6>.045 .
\]
Three consecutive binary dates cannot all have the same sign: the middle would have
\(6|t_i|\ge.419+2\cdot.045-.004-10^{-56}>6\cdot .072\).
Thus the number of possibilities along a binary run of length s is at most \(2F_{s+1}\) with \(F_1=F_2=1\), by composing into same-sign lengths one or two. This is at most \(\varphi^{s+1}\), \(\varphi=(1+\sqrt5)/2\), by the first two cases and the recurrence. For a fixed bad set the total number of good-digit patterns is at most \(\varphi^{L+1}\), since distinct binary runs are separated by an index not binary. The estimate applies even when the binary choices lie next to the endpoint positions, which have fixed real centers.

For each of those patterns sum the independent upper bounds for the good-gradient and good-boundary choices to get at most \((.446+.166)^{\#\rm good}\); restrictions can only lower this bound. Bad positions have four possible digits and boundedly many integration types, already absorbable into a per-position \(C_2/\sqrt N\). Summing over the bad set, the four first images, and the remaining endpoint prefactor gives
\[
 |\mathrm{entry}|
  \le \frac{4\cdot1.001 |C_h|}{N}\,
           \varphi^{L+1}(.612+C_2/\sqrt N)^L .
\]
Here \(L=n-1\), so only one extra factor \(\varphi\) is outside the exponential base. Since \(\varphi\cdot .612<.991\), one common threshold makes the base at most .995 for **all** n. The case \(n=1\) uses the one-step formula alone. This proves (S1). The proof retains the integer information and sharp endpoint orientations before taking absolute values; summing two endpoint Gaussian halves at every good site would not yield this numerical conclusion.

### S6. Long gaps and extensive exclusions

For any prescribed single seventh slab Q put \(P=I-Q\). In the exact matrix first-return formula of [the short-return channel proof](physical_native_pinned_return_channels.md) R1,
\[
 \Phi(z)=zPU(I-zQU)^{-1}P=\sum_{j\ge1} B_j z^j,\qquad
 B_j=PU(QU)^{j-1}P,
\]
one has
\(\sum_{j\ge r}\|B_j\|\ll\sqrt N\,\rho^{r-1}\).
Also \(|N^{-1}\operatorname{Tr}((QU)^m)|\ll N^{-1/2}\rho^m\).
Thus at \(r=\lceil A\log N\rceil\) all sufficiently long gaps have inverse-power-small combined norm of any prescribed order. In detail the inner function \(\Phi\) is a contraction in the disk, and its truncated version through gap \(r-1\) has norm at most \(1+\delta\), \(\delta=\sum_{j\ge r}\|B_j\|\). In the normalized trace coefficient
\((m/Nk)[z^m]\operatorname{Tr}_P\Phi^k\)
for k visits to P, the difference of the kth powers has norm at most \(k\delta(1+\delta)^{k-1}\). At \(m=O(N)\) summing all \(k\le m\) costs \(O(N^2\delta e^{O(N\delta)})\). This deletes the actual cyclic paths containing a long gap, including repeated excursions, with no bound on k, and leaves the no-visit trace separately controlled.

For a fixed partition into seven such intervals one may sum any family of at most \(\exp(.002m)\) complete prescribed words in absolute value **after** signed summation inside each word, retaining exponential decay by (S1). In particular this removes all itineraries with at most \(10^{-4}m\) mismatches from any one prescribed label schedule, or all itineraries with at most \(10^{-4}m\) cyclic changes. Indeed either count is bounded by \(7\sum_{j\le10^{-4}m}\binom mj 6^j\), with logarithmic rate at most \(10^{-4}\log(6e\cdot10^4)<.0013\). Consequently the long-return suppression is not restricted to paths with a single contiguous visit to a prescribed slab.

### S7. Arbitrary dictionary at every cyclic start

Use a predetermined dictionary \(\mathcal W\) with \(1\le B=|\mathcal W|\le e^{10^{-4}r}\). At each cyclic start take the event that the next r labels beginning at that start form an allowed dictionary word. For the union use inclusion–exclusion over nonempty subsets of starts, with sign \((-1)^{t+1}\) for t selected starts. The sum is finite for each m. When successive selected starts have a gap \(\ge r\), separate them into distinct clumps. Gap exactly r gives adjacent but disjoint date sets and is included in this rule. First consider selections with at least one such separating gap.

A clump has a well-defined first start, last start, and span L from the first start through the final constrained date, \(r\le L\le m\). These labelled dates carry one complete assigned label sequence. For each fixed assignment let J be the internal relative starts at which a dictionary word matches exactly, \(J\subseteq\{0,\dots,L-r\}\). A clump beginning at 0 must have \(0\in J\). Write \(c_j\) for the alternating sum with signs \((-1)^{\#\text{starts}}\) over selected lists from 0 to j in J, requiring all successive gaps \(<r\). Set \(c_0=-1\), \(c_j=0\) at disallowed j, and for allowed \(j>0\) use
\[
 c_j=-\sum_{i=\max(0,j-r+1)}^{j-1}c_i .
\]
The prefix sums \(C_j=\sum_{i=0}^j c_i\), set to 0 at negative j, satisfy \(C_j=C_{j-r}\) at allowed positive j and \(C_j=C_{j-1}\) otherwise. They lie in \(\{0,-1\}\). Thus the clump coefficient \(c_{L-r}\) has modulus at most one. For a given disjoint set of clump spans and assignments the coefficients multiply up to the single outer sign, since all choices internal to a clump preserve its first and last starts. Unselected matches impose no restriction.

Every assignable span can be covered by at most \(2L/r+1\le3L/r\) of its selected length-r words: start at the leftmost and repeatedly choose the farthest next selected start at distance \(<r\), stopping at the last. Two successive greedy advances together cover at least r new dates, or else the later of them would have been available in the first advance. The choices specify the whole assignment. There are at most \(\sum_{t\le3L/r}(rB)^t\le2(rB)^{3L/r}\) possibilities for large r, since each step specifies one word and a gap of at most r. By (S1) a fixed clump costs at most \(C\sqrt N\,\rho^L\) in operator norm; between clumps the unconstrained propagators remain unitary. A normalized trace costs at most the product of those norms. Hence the sum over all proper clump collections is bounded by
\[
 (1+E_r)^m-1,\qquad
 E_r=C\sqrt N\sum_{L\ge r}\rho^L (rB)^{3L/r}.
\]
Indeed choose clump first starts as an unordered subset of the m dates, then sum spans and assignments, dropping incompatibility constraints only after taking bounds on the factored terms. Since \(3\log(rB)/r\le .0003+o(1)\), \(E_r\ll\sqrt N e^{-.004r}\) for large N.

It remains to handle a cyclic selection whose every successive gap is \(<r\). It covers all m dates. For a prescribed cyclic assignment and fixed least numbered selected start i, the allowable largest starts j form the terminal interval with \(j\ge m+i-r+1\), \(j\le m-1\), together with the requirement of an internal match. Taking disallowed coefficients as zero, the sum over j is a difference of two prefixes by the same recurrence translated to start i; its modulus is at most one. This includes the wrap condition and costs at most m after summing i. Cutting at i, a greedy linear cover through the last selected word spans at most \(m+r\) dates, so there are at most \(2m(rB)^{3(m+r)/r}\) admissible cyclic assignments, with possible overcount permitted in this bound. The complete prescribed product costs \(C N^{-1/2}\rho^m\) in normalized trace by (S1). The cyclic-clump contribution is therefore exponentially small for \(m\asymp N\), since \(r=O_D(\log N)\). Together the two cases prove the asserted inverse powers by choosing A large enough.

For example, the dictionary can contain every length-r word with at most \(10^{-6}r\) changes, because the rate \(10^{-6}\log(6e\cdot10^6)\) is strictly below \(10^{-4}\). Thus the remaining trace may be restricted to paths with a positive switch density in **each** sliding logarithmic interval. This does not impose a probability law on those surviving words, nor does it estimate their coherent sum.

**Scope.** The calculations prove sharp long-return and low-description exclusions in the literal signed trace. The numbers 7 and \(\rho\) are not spectral gap or CUE constants. Even the elementary count \(7^m\) of unrestricted label words exceeds the decay afforded by (S1), so these estimates do not settle the many-switch signed plateau.

### Threefold repeated slab blocks across two shores

Use S1 of the sharp proof above with the **actual** pinned zero-character U. This is a union estimate, not just a moment bound on a number of occurrences. No cutoff on the cardinality of the repeated word alphabet is imposed.

### T1. Statement

Fix \(D>0\), \(b>0\), \(\rho=.995\), and take \(r=\lceil A_D\log N\rceil\) with \(A_D\) sufficiently large. On a clock \(1\le m\le bN\), prescribe any disjoint length-r blocks of dates on the ordinary cyclic coordinate path, and independently any disjoint length-r blocks on the conjugate cyclic path of the signed expansion of
\[
 |z_m|^2=N^{-2}\operatorname{Tr}(U^m)\operatorname{Tr}(\overline{U}^{\,m}).
\]
Times on different shores may coincide; disjointness is required only within each shore. A mark records the complete length-r word of the seven position slabs in its block, in chronological order. Each block may even use a different deterministic partition into seven intervals of the allowed widths and an arbitrary deterministic permutation of the word labels, including reversal.

The normalized signed subtotal of the union of **all pairs of paths on which any one recorded word occurs in at least three chosen blocks in total** is \(O_{D,b}(N^{-D})\). Thus the actual bounded-weight band changes by smaller than any prescribed fixed inverse power on deleting this union, increasing \(A_D\) once for the \(O(N)\) clocks. One shore alone has the identical statement for \(z_m\). The choice of blocks may depend on N and m but is fixed before the path summation. No independence of the words, oscillatory phases, or orbits is assumed.

### T2. Two-sided normalization and the equality tensor

For a block i let \(Y_{i,w}\) be the product of its r one-step matrices with the output projection at each date enforcing the prescribed word w; read chronological factors from right to left. Use the entrywise conjugate on the second shore. For every block,
\[
  \sum_w Y_{i,w}=U^r\ \text{or }\overline U^{\,r},\qquad
  \sum_w Y_{i,w}^*Y_{i,w}=\sum_w Y_{i,w}Y_{i,w}^*=I,\qquad
  \max_w\|Y_{i,w}\|\le\varepsilon:=C\sqrt N\,\rho^r .
\]
The two quadratic identities follow by summing the outermost, respectively innermost, letter first and iterating unitarity and the projection partition. The inequality is S1 on the prescribed chronological word, independent of any bijective relabelling. They remain true after tensoring by the identity on the other shore.

Given a set partition \(\pi\) of the chosen block indices, impose just equality of all labels within each part, with no inequalities between parts. There is a cyclic cut outside the interiors of the chosen blocks on each shore, including when blocks tile that shore; at a cut one starts just before a block. This is legitimate by cyclicity of the trace with the corresponding labelled coefficients. Interleave the two ordered lists, keeping chronological order within each. Their factors act on different tensor factors, so the resulting normalized trace with the stated label identifications is exactly the required signed phase sum.

A singleton is summed freely to a unitary. For a nonsingleton part B, at the first encounter introduce a new word register with the isometry
\[
 v\longmapsto\sum_w |w\rangle\otimes Y_{i,w}v.
\]
At each subsequent nonterminal occurrence of B apply \(\sum_w |w\rangle\langle w|\otimes Y_{i,w}\), of norm at most \(\varepsilon\). At the last occurrence erase this register by
\(\sum_w\langle w|\otimes Y_{i,w}\); it is a **coisometry** by the second normalization identity, not an adjoint assumption between the words at different blocks. Other active registers have identity factors, with tensor permutations when needed. Thus the procedure applies to arbitrary interlacing of parts. Expanding it implements each common-label sum exactly and leaves no word registers at the endpoint. All unblocked steps are unitary. Since a normalized trace is bounded by the operator norm, the signed subtotal for this equality prescription has modulus at most
\[
 \prod_{B\in\pi:\,|B|\ge2}\varepsilon^{|B|-2}.                         \tag{T1}
\]
The first and last occurrence use up exactly two factors for each nonsingleton; no estimate on unrestricted pairs is hidden in this bound.

### T3. Exact sieve over all repeated words

Define
\[
 c_k=k![x^k]\log(1+x+x^2/2).
\]
Then \(c_1=1,\ c_2=0\), and
\(|c_k|\le2^{1-k/2}(k-1)!\) for all \(k\ge1\) by factoring at roots \(-1\pm i\). The elementary labelled exponential formula gives
\[
 {\bf1}_{\text{each word occurs at most twice}}
  =\sum_{\pi}\ \prod_{B\in\pi}c_{|B|}
                   {\bf1}_{\text{all labels in B agree}} .
\]
Indeed for one label occurring a times the sum over partitions of those a occurrences is \(a![x^a]\exp(\sum c_kx^k/k!)\), equal to one for \(a=0,1,2\) and zero thereafter. Different labels factor. The term of all singletons is one, so the desired union is the negative sum of all nontrivial terms.

Let B now denote the total number of chosen blocks, \(B\le2bN\). For any contributing nonsingleton partition, let t be the number of indices in parts of size at least three. There are no size-two parts of nonzero coefficient. Thus \(t\ge3\), and, for \(\varepsilon\le1\), (T1) is at most \(\varepsilon^{t/3}\). Choose the t indices in at most \(B^t\) ways, partition them in at most \(t^t\le B^t\) ways, and bound the absolute coefficient product by \(t!\le B^t\). Hence the whole signed union has modulus at most
\[
 \sum_{t=3}^B \left(B^3\varepsilon^{1/3}\right)^t .
\]
For example choosing \(A_D|\log\rho|> D+12\) gives \(O_{D,b}(N^{-D})\) uniformly. Neither this bound nor its proof counts the \(7^r\) possible common labels by an absolute sum.

### T4. Scope and a mesh consequence

On each shore take the full nonwrapping mesh of blocks starting at dates \(0,r,2r,\ldots,(\lfloor m/r\rfloor-1)r\), with consistent partitions and untranslated chronological labels. Every occurrence of a common word of length \(2r\) starting at a date \(0\le i\le m-2r\) contains a complete mesh block beginning at \(i+(-i\bmod r)\). For starts of the same residue modulo r the interior word extracted at that relative offset is identical. Distinct starts of the same residue on one shore give distinct mesh blocks, and starts on opposite shores count separately. Therefore after the sieve, a common word has at most \(2r\) such nonwrapping occurrences over both shores; there are fewer than \(4r\) extra possible starts wrapping the end of one shore or the other. In particular every surviving itinerary pair has a uniform \(O(\log N)\) bound on the number of occurrences of any length-\(2r\) word at **arbitrary** starts. This is not a statement that the raw union of all triples at arbitrary overlapping starts may be removed by this particular sieve. The actual statement is for predetermined disjoint block lists.

The class \(|B|=2\) in (T1) has no gain. Widely repeated triples have been controlled by the norm of the middle propagation, not by cancellation of the first/last contraction. The latter, and the coherent signed amplitude on the surviving words, remain open.

## Arbitrary cyclic triple encounters across both shores

Use the sharp word norm estimate S1 and the register contraction T1 above. **No fixed list of disjoint windows is required.** In particular it is an estimate on the signed **union itself**, rather than a bound on a number of occurrences or an indirectly thinned survivor set.

### C1. Claim

Fix \(m\asymp N\) and a partition of the position grid into the seven native slabs, or any seven consecutive cyclic intervals of widths in \([.142,.144]\). Label the two cyclic coordinate paths of the exact expansion
\[
 |z_m|^2=N^{-2}\operatorname{Tr}(U^m)\operatorname{Tr}(\overline U^{\,m}),
 \qquad U=e^{i\tau N A_N}M_N,\quad\tau=10^{-80},
\]
using these letters at the output of each step. A start is a shore and a cyclic date \(0,\ldots,m-1\). Put
\[
 b=\lceil 10^6\log N\rceil,\qquad q=b^3,\qquad H=2q .
\]
For all sufficiently large odd N the normalized signed sum of **all path pairs for which some chronological word of H letters occurs at three or more distinct starts** has modulus at most \(e^{-c q}\) for an absolute \(c>0\). The three copies may overlap, may wrap either seam, and may be on either or both shores. The one-shore version for \(z_m\) holds as well. Hence on deleting precisely this union the full squared-tent energy changes by \(O_D(N^{-D})\) for every fixed D. No statement about all pair encounters (two copies) or the remaining coherent sum is implicit.

All logarithms are natural. We can assume \(m>10q\), as \(m\asymp N\); constants were not optimized.

### C2. A sparse three-fold difference cover

Let \(\mathcal D\subset\mathbb Z/q\mathbb Z\) consist of residues with at least one of their three base-b digits zero; its size is at most \(3b^2\). On each shore record the starts whose canonical date reduced modulo q belongs to
\(\mathcal D'=\mathcal D\cup(\mathcal D-m)\pmod q\);
write \(\mathcal A\) for all recorded starts, \(|\mathcal A|\le2m\).
Given any three original starts with date representatives \(s_1,s_2,s_3\) one can choose a **common** \(0\le t<q\) so each \(s_i+t\) belongs to \(\mathcal D\) modulo q before seam reduction. Choose the units digit of t to zero that of \(s_1+t\), then the second digit to zero the second digit of \(s_2+t\), carrying the chosen lower digit, then similarly the third digit of \(s_3+t\). Each sum crosses the true seam at most once. Thus all three cyclic shifted starts are in \(\mathcal A\) even after subtracting m where necessary. They remain distinct.

For every triple of distinct recorded starts and every \(0\le t<q\), take the event that the three words agree from relative offsets \(-t,-t+1,\ldots,H-t-1\). Every such event exhibits an actual length-H triple, and by the preceding construction their union is exactly the event in C1.

### C3. Grouping by two nested sequences of equivalence relations

Order partitions by refinement: \(x\le y\) means every identification required by x holds in y. Write 0 for the singleton partition. Join is transitive closure of the union, meet is intersection. The observed **forward** equality partitions on \(\mathcal A\) compare prefixes at offsets \(0,\ldots,i-1\), for \(1\le i\le H\). The observed **backward** equality partitions compare the previous letters at offsets \(-1,\ldots,-i\), for \(1\le i\le q-1\). Each is a decreasing chain since equality of longer strings is stricter. Use the product lattice \(\mathcal L\) of these two decreasing-chain lattices, with coordinatewise meet and join. Not every element has to be realized by an observation.

Each event in C2 is a principal upper set: its lower generator demands identification of the three recorded starts at forward levels \(i\le H-t\), at backward levels \(i\le t\), and no further identifications. Let f on \(\mathcal L\) be the indicator of the union of **these abstract upper sets**. Expand
\[
 f(y)=\sum_{x\le y}\gamma_x .
\]
The following two facts are essential.

* By ordinary finite inclusion–exclusion, each \(x\) with \(\gamma_x\ne0\) is a join of a nonempty family of event generators. Indeed an intersection of upper sets is the upper set of their join, and the triangular expansion is unique. This fact will ensure genuine triple coverage, not just a pairwise constraint from an unrelated chain.
* We need not pay for all families with that join. On a partition lattice P, \(\mu_P(u,v)=\prod_{D\in v}(-1)^{k_D-1}(k_D-1)!\), where \(k_D\) counts the blocks of u inside D. This follows by factoring the interval over D; summing the proposed coefficient over partitions of k singleton blocks is the signed count of permutations by cycle decomposition, zero for \(k>1\) and one for \(k=1\). For decreasing chains of length l in P, the Möbius function of the chain lattice is
\[
 \mu_{\rm ch}(u,v)
 ={\bf1}_{\,v_{i+1}\le u_i,\ 1\le i<l}\prod_{i=1}^{l}\mu_P(u_i,v_i)
 \qquad (u\le v).                                                    \tag{C1}
\]
To verify, sum the proposed \(\mu_{\rm ch}(u,z)\) over \(u\le z\le v\). The extra conditions \(z_{i+1}\le u_i\) make the individual ranges independent: \(u_1\le z_1\le v_1\) and \(u_i\le z_i\le v_i\wedge u_{i-1}\) thereafter. These inequalities already imply monotonicity of z. Each sum gives a Kronecker delta. Their product equals \(1_{u=v}\) by induction from the first level, since \(v_i\le v_{i-1}\). For the two-chain product multiply the two formulas. Thus \(\gamma_x=\sum_{y\le x}\mu_{\mathcal L}(y,x) f(y)\).

Write s for the number of nonsingleton participants of x, i.e. recorded starts identified to another start in either chain at some level. Every \(y\le x\) uses only these s starts, and the remaining singletons do not affect its coefficient. On this set of size s write \(r(v)=s-\#v\) for the rank of a partition v. A factor \(|\mu_P(u_i,v_i)|\) is bounded by \(s^{r(v_i)-r(u_i)}\). For a nonzero (C1), \(r(v_{i+1})\le r(u_i)\), so the sum of all the rank increments is at most s. Thus
\(\left|\mu_{\mathcal L}(y,x)\right|\le s^{2s}\).
A length-l decreasing chain can be encoded by a list of at most s mergers of two labeled elements with a level in \(1,\ldots,l\). Read the chain from the last level back to the first, starting with singletons; add enough merger edges to form each successive partition. There are at most \((1+s^2 l)^s\) such lists after padding by blanks. On a fixed s-element set the number of pairs of chains is therefore at most \(J_s=(1+s^2 H)^{2s}\), and \(|\gamma_x|\le s^{2s} J_s\). In particular
\[
 \sum_{x:\,\text{s participants}}|\gamma_x|
 \le(2m)^s\,s^{2s}\,(1+s^2H)^{4s}
 \le N^{30s}                                                        \tag{C2}
\]
for all sufficiently large N. To see the last estimate use \(s\le2m\le N^2\) and \(H\le N\), so \(1+s^2H\le N^6\) for large N. This estimate does not enumerate the alphabet of words.

### C4. From a join to many completely controlled interior strings

For any \(x\) of nonzero coefficient fix *one* family of generators whose join is x. The constraint \(x\le y_{\rm observed}\) is exactly equality of letters on classes of the date equivalence relation \(\pi\) generated by the indicated triple windows, one equality per corresponding offset. No inequality of labels between classes is required. Write T for the number of dates covered by these windows on the two disjoint cycles. They are all nonsingletons in \(\pi\), since the three dates at any offset in a generator are distinct, and outside dates are singletons. In particular \(T\ge H\).

All s participating recorded starts lie in these windows. Every connected covered component on a shore has length at least H (including a full shore). In an ordinary interval of length \(u\) there are at most \(6b^2(u/q+1)\) recorded starts, by subdividing into length-q pieces. A cyclic component split at the original seam has at most \(6b^2(u/q+2)\). As \(u\ge2q\), summing gives
\[
 s\le12T/b.                                                        \tag{C3}
\]

Put \(h=\lfloor q/100\rfloor\). On each component choose a subcover by at most \(4u/H\) of the generating length-H intervals. For a proper component start with the leftmost interval and greedily choose the farthest next start whose interval leaves no hole until the end. Every two advances pass at least H dates, unless the procedure has stopped; otherwise that later interval was available at the earlier choice. On a full circular component begin at one interval, lift the periodically repeated list and stop on covering the full circle. The same argument bounds the number by \(2u/H+2\le4u/H\). Thus at least \(T-4hT/H\) distinct dates start an h-word contained in some single generating interval: exclude the last \(h-1\) dates of each interval in this subcover. At each such start the h-word has at least two other starts whose corresponding dates are pointwise \(\pi\)-equivalent.

Form equivalence classes of **all h-window starts** by pointwise \(\pi\)-equivalence of their h dates, allowing wraps for the moment. The preceding paragraph counts starts lying in classes of size at least three. Cut both shores at their labelled date zero and order the first shore followed by the second. Delete the h-windows crossing these cuts, at most \(2h\) starts. If a class formerly of size at least three drops below three, at most two additional starts are lost per removed member. Consequently at least
\[
 T-4hT/H-6h\ \ge\ .95T
\]
nonwrapping starts remain in classes of size at least three, using \(T\ge H=2q\). In each such class of size k take the middle \(k-2\ge k/3\) starts in the total order. Each date of each of these h-windows is itself **neither first nor last in its own date class of \(\pi\)**. Indeed the earlier and later windows witness this at every corresponding offset, even when intervals overlap, because now none wraps. There are at least \(T/4\) such middle starts. Greedily select disjoint h-windows among them, always taking the earliest remaining one on each shore. Each selected window removes at most h starts, so at least \(T/(4h)\) disjoint fully middle strings are available.

### C5. The register contraction and total cost

At an individual date the matrices for the possible letters are \(Y_a=Q_aU\), or their complex conjugates on the second shore, with identity on the other tensor factor. They satisfy
\[
 \sum_a Y_a^*Y_a=\sum_a Y_aY_a^*=I,\qquad \sum_a Y_a\text{ is unitary}.
\]
Order the dates as in C4. For each nonsingleton date class in \(\pi\), append a seven-valued register at its first date by the isometry \(\sum_a |a\rangle\otimes Y_a\), apply the controlled map \(\sum_a |a\rangle\langle a|\otimes Y_a\) at its middle dates, and erase the register at the final occurrence by the coisometry \(\sum_a\langle a|\otimes Y_a\). Extend by the identity on the other active registers. Free singletons sum to the unprojected unitary. This produces the exact signed sum under \(x\le y_{\rm observed}\) after taking the normalized trace, regardless of crossings of the classes. The operations on different shores may be ordered consecutively because they act on separate factors.

Each string selected in C4 consists solely of controlled dates; no register is appended or erased inside it. In any fixed basis assignment of the active registers the whole string is a prescribed chronological length-h slab product, so its operator norm is at most \(C\sqrt N\, .995^h\) by S1. This bound holds also on the direct sum over register assignments. Since \(h\gg(\log N)^3\) up to absolute constants, it is at most \(\exp(-.004h)\) for all sufficiently large N. All remaining maps are contractions. The absolute value of the normalized trace under the entire equality prescription is therefore at most
\[
 \exp(-.001T)
 \le \exp(-.001q)\exp(-.0005s b/12),                              \tag{C4}
\]
by \(T\ge2q\) and (C3). No label configurations have been summed by the absolute triangle inequality at this step.

Summing (C4) with (C2) gives the bound
\[
 e^{-.001q}\sum_{s\ge3} N^{30s}e^{-.0005s b/12}
 \le e^{-.001q}
\]
for all sufficiently large N, since \(.0005\cdot10^6/12>41\). This proves C1 with a uniform superpolynomial error. For one shore the same argument uses one cut and an ordinary normalized trace.

**Boundary.** The proof removes the exact union of arbitrary chronological length-H triple encounters in the signed position-slab expansion. It uses no test of whether individual quantum paths are classical orbits. It neither bounds individual microscopic path moduli nor evaluates the remaining sum where a word occurs only once or twice. At a class of size two the two register operations above are just an isometry and a coisometry, with no middle string and hence no S1 gain.
