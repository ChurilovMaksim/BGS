# An unrestricted rough-mask optimum has a two-sided cusp at the bare map

**BGS-TRACE-555 (scoped).**

Use the original ordinary half-shift **unitary probe** \(B_s\psi(x)=s_{x-2}\psi(x-4)\) with arbitrary complex \(|s_j|=1\). This modifies the measurement, not \(U_N\). Let \(V_N(t_*)\) be the largest modulus over such masks of \(N^{-1}\operatorname{Tr}(B_s^*U_N^{-1}B_sU_N)\), where the **physical** pin is \(t_*=10^{-80}\). The [explicit binary witness](physical_unmodified_optimized_marked_gap_witness.md) previously gave a dimension-uniform finite marked test, and the exact optimum at zero. Here we optimize over **every** rough grid mask in the large-dimension limit, with no total-variation restriction:
\[
 \lim_{N\ {\rm odd}\to\infty}V_N(t_*)=V(t_*),\qquad
 \left|\frac{V(t_*)-4/\pi^2}{t_*}
             -\frac{2048\sqrt{101}}{6000\pi}\right|<5\cdot10^{-15}.      \tag{1}
\]
The coefficient is approximately \(1.09191671982771\). More generally the limiting classical variational function has a genuine cusp
\(V(t)=4/\pi^2+A|t|+O(|t|^{5/4})\) as real \(t\to0\), \(A\) the displayed positive coefficient. This is a marked one-step correlation and an optimization limit, **not** a finite-\(N\) uniform correction, an estimate of unmoved eigenphase spacings, or a cusp of the original spectrum.

## Compact relaxation and all bare optimizers

Work in complex \(L^2(\mathbb T)\) with \(\langle f,h\rangle=\int\bar f h\). Put \(K(t)=i_{-4}^* C_{F_t^{-1}}i_{-4}\) as [in the graded singular theorem](physical_native_offset_graded_singular_hierarchy.md). Then
\[
 V(t)=\max_{|f|\le1\ {\rm a.e.}}|\langle f,K(t)f\rangle|.
\]
The pointwise disk is weakly compact in \(L^2\); a compact operator makes its quadratic form weakly continuous on bounded sets. The [fixed-pin one-step norm theorem, equation (4)](physical_native_bounded_integer_force_escape.md), adjointed in the same fiber, turns the finite-grid form into this compact form with \(o(1)\) error uniform over the grid masks. If the step embedding indexes rows rather than midpoints, conjugate by the grid translation by \(2/N\): it and its adjoint converge strongly to identity and conjugation of a fixed compact operator then converges in norm. Every weak limit of such characters takes disk values; conversely every disk-valued simple profile constant on finitely many intervals is weakly approximable by genuine unimodular values on the **full sequence** of finer grids. Indeed on each block of \(\lfloor\sqrt N\rfloor\) consecutive cells realize its disk value as a convex combination of two opposite phases, round their cell counts to the nearest integer, and discard the vanishing boundary proportion. Continuous tests vary by \(o(1)\) on these blocks, and continuous tests are dense in \(L^2\). Approximate arbitrary disk-valued profiles by interval conditionals and diagonalize. Thus attainability and the upper bound yield (1)'s limit at the literal coupling. No other semiclassical coupling is needed for the conclusion (1).

At \(t=0\) the bare form is \(\rho_0(f)=\overline{\widehat f_2}\widehat f_{-2}\), and its entire maximizing family is
\[
 b_{\gamma,\phi}(q)=e^{i\gamma}\operatorname{sgn}\cos(4\pi q+\phi).
 \tag{2}
\]
In fact align the phases of \(\widehat f_{\pm2}\) in \(|\widehat f_2|+|\widehat f_{-2}|\); the resulting linear test is twice a cosine of some phase times a global complex phase. Hence the sum is \(\le4/\pi\); (2) attains it and equal absolute values \(2/\pi\). Equality in the integral bound pins \(f=b\) off the finite cosine zeros. There is also stability: if \(|\rho_0(f)|\ge4/\pi^2-\delta\), for the aligned \(b\) and \(w=|\cos(4\pi q+\phi)|\),
\[
 \int w\,|f-b|^2
 \le 2\left[2/\pi-(|\widehat f_2|+|\widehat f_{-2}|)/2\right]\le\pi\delta.
\]
Use \(|f|^2\le1\), AM--GM, and \(2/\pi-\sqrt{4/\pi^2-\delta}\le(\pi/2)\delta\). Since the \(w<\eta\) region has measure \((2/\pi)\arcsin\eta\le\eta\), splitting it from \(w\ge\eta\) yields \(\|f-b\|_2\le 2(\pi\delta)^{1/4}\) (for small \(\delta\)). Stability is essential: optimizing the derivative over binaries alone would not justify an upper bound over arbitrary masks.

## Native signed first jet and envelope

By the actual inverse orientation and the row selection rule, the first derivative has only output row 2. Thus, with the **original** coefficients \(c_{p0}\) from \(g\),
\[
 \rho_1(f)=8\pi\overline{\widehat f_2}\sum_p p\,c_{p0}\widehat f_{-2-p}.
\]
The signed multiplier is \(+8\pi p\) since the input momentum is \(-4\) and \(l=0\). On (2) the nonzero horizontal symbols that contribute are precisely \(p=\pm8\); \(p=0\) is killed and \(p=\pm4\) is absent. With \(\widehat b_2=(2/\pi)e^{i\gamma+i\phi}\),
\(\widehat b_{-10}=(2/(5\pi))e^{i\gamma-5i\phi}\), and \(\widehat b_6=-(2/(3\pi))e^{i\gamma+3i\phi}\), the signed modulus derivative becomes
\[
 D(b):=\Re[\overline{\rho_0(b)}\rho_1(b)/|\rho_0(b)|]
       =\frac{2048}{15\pi}\Re(c_{8,0}e^{-4i\phi}),\qquad
 c_{8,0}=-1/40+i/400.                                                  \tag{3}
\]
Its extrema are \(\pm A\). For \(t>0\) the linear optimal family has \(4\phi=\arg c_{8,0}\pmod{2\pi}\); for \(t<0\) add \(\pi\). The unshifted binary in the earlier finite theorem has negative first derivative. This phase choice is a leading-order test, not a claim that the exact nonzero-kick optimizing mask is binary.

For the literal control, the moment bound \(\sum_p |p c_{p0}|<52\) gives \(\|K_1\|<1308\). The [radius-\(1/3000\) holomorphic kernel estimate](physical_native_offset_graded_singular_hierarchy.md) gives \(\|K(t)-K(0)-tK_1\|\le3(t/R)^2\); in particular \(\|K(t)-K(0)\|\le1310|t|\) for \(0<|t|\le10^{-80}\). Comparing a maximizer at \(t\) to any member of (2) shows its bare deficit \(\delta\le2620|t|\). By stability it is within \(20|t|^{1/4}\) in \(L^2\) of (2), and \(|\rho_0(f)|>.4\). On this set \(D(f)=\Re[\overline{\rho_0(f)}\rho_1(f)/|\rho_0(f)|]\) differs from its value at the aligned \(b\) by \(\le15700\|f-b\|_2\): the phases of the two bare numbers differ by at most \(2|\rho_0(f)-\rho_0(b)|/.4\), each bare quadratic is 2-Lipschitz and the first-jet quadratic is \(2\cdot1308\)-Lipschitz. Taylor of the scalar modulus away from zero gives a uniform \(< 5\cdot10^7t^2\) remainder after the linear term in \(|\langle f,K(t)f\rangle|\); this includes \(3R^{-2}t^2\) from the kernel remainder (e.g. bound the real Hessian of the norm by \(1/.39\) along the short segment). Choose an extremizing binary in the desired direction for the lower bound and the preceding nearby binary for the upper bound. In particular
\[
 \left|(V(t)-4/\pi^2)/|t|-A\right|\le 4\cdot10^5 |t|^{1/4}+4\cdot10^{14}|t|.
\]
This proves the two-sided cusp and the claimed literal precision. The compact-limit input supplies no practical \(N\) at which an \(O(10^{-80})\) difference between the optimized finite values is numerically resolved.
