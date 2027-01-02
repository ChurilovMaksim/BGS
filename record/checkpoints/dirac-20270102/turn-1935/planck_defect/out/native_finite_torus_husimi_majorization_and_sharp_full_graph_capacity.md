# Finite-torus Husimi majorization on the true Planck grid, and the sharp full one-graph operator-ball capacity

**Results.** Let \(G_{q,p}\) be the actual normalized translates of the physical periodized isotropic Gaussian in an odd-dimensional torus, \(q,p\in\mathbb Z/N\). For every physical density matrix \(\rho\) write \(a_y=\langle G_y,\rho G_y\rangle\), so \(\sum_y a_y=N\). Uniformly in \(\rho\), for each fixed \(p>0\),
\[
\begin{split}
 N^{-1}\sum_{y} a_y^{p/2}
 &\ge {2\over p}\big(1-O_p(N^{-\min(1,p)/2})\big),\quad 0<p<2,\\
 N^{-1}\sum_{y} a_y^{p/2}
 &\le {2\over p}\big(1+O_p(N^{-1/2})\big),\qquad\quad\ \, 2<p<\infty .
\end{split}                                                         \tag{1}
\]
The constants \(2/p\) are asymptotically attained on true coherent rays. The bound at \(p=2\) is the exact frame identity. More generally the mass in *any* set \(S\) of lattice sites satisfies
\[
  N^{-1}\sum_{y\in S}a_y\le 1-e^{-|S|/N}+O(N^{-1/2}).              \tag{2}
\]
This holds for arbitrary physical rays and all mixed states, not just a dynamical eigenbasis. The continuous underlying rearrangement below has an exponentially small rather than algebraic loss before finite-grid sampling.

As an application take exactly the single classically propagated coherent graph body \({\cal K}_{m,N}=\{W_1^*M_a P_m W_1: |a|\le1\}\) of cbcce1a5 (literal \(P_m f=f\circ F^m\) of the native map). For all dates \(m\ge C_J\log N\), with \(C_J\) sufficiently large and uniformly without any upper bound on \(m\),
\[
 \boxed{\quad r_{\rm op}({\cal K}_{m,N})={2+O(N^{-1/2})\over N}.\quad}              \tag{3}
\]
Here \(r_{\rm op}\) is the largest \(r\) for which **every** \(rB\) with \(\|B\|_{\rm op}\le1\) is realized by a bounded phase-amplitude on that one genuine classical graph; arbitrary measurable unit-modulus phases give the identical body. The extremal upper witness is the identity tested as a trace direction; there is no worse hidden nonunitary dual tester asymptotically. For rank-one dual testers the worst supporting width is instead \((4+O(N^{-1/2}))/N\), with normalized coherent dyads attaining the upper witness. The earlier packet cbcce1a5 proves the separate scalar trace capacity and brackets this full radius between asymptotic constants 1 and 2. Formula (3) closes that constant, not the native form-factor problem. No claim that a single classically transported coherent graph equals the actual quantization of \(U^m\).

## 1. Theta interpolation with exact continuous mass

Work in scaled coordinates \(z=(x,y)\) on the square torus of side \(\sqrt N\) and area \(N\); its lattice mesh is \(h=1/\sqrt N\). For a unit vector \(\psi\) (use a conjugate convention consistently) set
\[
 A_\psi(x,y)= (2/N)^{1/4}\sum_{j\in\mathbb Z}\psi_{j\bmod N}
       e^{-\pi(j/\sqrt N-x)^2}e^{-2\pi i j y/\sqrt N}.
\]
It is periodic in \(y\) and is periodic up to a unit phase in \(x\). Integration in \(y\) kills all distinct integer \(j\)'s; the \(x\)-periods tile the real line for each residue, giving \(\int |A_\psi|^2=1\) exactly. On the finite physical grid its modulus equals \((1+O(e^{-cN}))|\langle G_y,\psi\rangle|\), with the same scalar factor independent of the ray and of the labels; the reflecting/relabeling of an axis from a Weyl convention does not affect the sums. Indeed the exponential in \(j\) is then a character of the residue and the Gaussian exactly periodizes with shift \(q\). Its physical norm is
\((2/N)^{1/4}(\sum_j|\sum_l e^{-\pi(j+lN)^2/N}|^2)^{1/2}=1+O(e^{-cN})\)
by unfolding and Poisson summation of a Gaussian. The phase \(e^{-\pi i qp/N}\) when present has modulus one.

For \(\rho=\sum_j\lambda_j|\psi_j\rangle\langle\psi_j|\), take the finite vector \({\cal A}=(\sqrt{\lambda_j}A_{\psi_j})_j\) and \(u=\|{\cal A}\|^2\). It is genuinely periodic, has area integral 1, and is real analytic. In every lift
\(u=e^{-2\pi x^2}\|H(x-iy)\|^2\) for a holomorphic vector \(H\), by completing the square in the displayed series. Where \(u>0\), Cauchy–Schwarz for \(H,H'\) gives \(\Delta\log u\ge-4\pi\), with equality for a scalar holomorphic component off its zeros. Constants do not depend on the rank of the density.

## 2. Torus topology and continuous concentration

Write \(s(t)=|\{u>t\}|\) and \(u^*(s)\) for its decreasing rearrangement on \([0,N]\). Fix \(L=N/(16\pi)\). Every smooth subset of area \(s\le L\) in this square torus has perimeter at least \(2\sqrt{\pi s}\). Indeed if a boundary component is essential it has length at least \(\sqrt N\), already enough. Otherwise the (finite, smooth disjoint) boundary circles are contractible. Each bounds a disk; take the outermost disjoint disks. The remaining genus-one exterior belongs entirely to one side. Components on the other side lift to bounded planar domains; planar isoperimetry on them and addition of perimeters bounds the total below by \(2\sqrt\pi\) times the square root of that side's area. That area is either \(s\) or \(N-s\ge s\). This only uses small-area Euclidean isoperimetry; applying the planar profile blindly to all areas of a torus would be incorrect.

At every regular positive level \(t\), integrate \(\Delta\log u\) over the superlevel and use the outward normal:
\[
 \int_{\{u=t\}}|\nabla u|\le 4\pi t\,s(t),\qquad
 -s'(t)=\int_{\{u=t\}}|\nabla u|^{-1}.
\]
Thus \(-t\,s'(t)\ge1\) whenever \(0<s(t)\le L\), by Cauchy and the preceding isoperimetry. For nonconstant real analytic \(u\) the critical set and every level have area zero, and Sard and coarea give absolute continuity of the distribution on compact subintervals of its positive value range. Integrating between two levels (or first regular endpoints) gives that \(e^s u^*(s)\) is nondecreasing on \([0,L]\). For a constant density the same monotonicity is immediate. Therefore concentration of \(u^*\) on \([0,a]\), \(a\le L\), divided by its mass on \([0,L]\), is no larger than \((1-e^{-a})/(1-e^{-L})\): divide by the exponential density, whose likelihood ratio is increasing, and compare the two intervals on either side of \(a\). As the total mass is one, \(u^*\) is majorized on **the whole torus** by
\[
 g_L(s)=\frac{e^{-s}}{1-e^{-L}}\;1_{[0,L]}(s).
\]
Above \(L\) this comparison is merely its total mass, not a local Euclidean inequality. By integral majorization, for concave \(x^{p/2}\) the integral of \(u^{p/2}\) is at least that of \(g_L^{p/2}\); reverse the direction for convex powers. Equivalently use the layer-cake convex kernels \((x-t)_+\): their integrals are suprema over cumulative rearrangements minus \(at\), then apply the usual integral representation of convex/concave powers (or approximate on the bounded range by piecewise-linear functions). The comparator power integral is exactly
\[
 {2\over p}\frac{1-e^{-pL/2}}{(1-e^{-L})^{p/2}} .
\]
This proves the advertised exponentially accurate continuous version for every fixed \(p>0\).

## 3. Uniform *relative* sampling; no dimension loss for a concentrated state

A global sup-gradient Riemann error would be too coarse on the growing torus. In a disk of radius 4 about any center \(z_0=x_0-iy_0\), multiply \(H(z_0+\zeta)\) by the holomorphic factor \(\exp(-\pi x_0^2-2\pi x_0\zeta)\). Its norm equals \(\exp(\pi(\Re\zeta)^2)\|{\cal A}(z_0+\zeta)\|\). All weights and their first derivatives are therefore uniformly controlled on the local disk. Complex submean and Cauchy give
\[
 \sup_{|\zeta|\le1}(\|\widetilde H(\zeta)\|+\|\widetilde H'(\zeta)\|)
 \le C_p\left(\int_{B(z_0,3)}\|{\cal A}\|^p\right)^{1/p}.
\]
This is independent of the number of components: test against arbitrary unit linear functionals, use scalar subharmonicity of the modulus to power \(p>0\) for point evaluations and vector Cauchy for derivatives. Thus in a mesh cell based at \(z_0\), the difference between \(\|{\cal A}(z)\|^p\) and \(\|{\cal A}(z_0)\|^p\) is at most \(C_p h^{\min(1,p)}\int_{B(z_0,3)}\|{\cal A}\|^p\). For \(p\ge1\) use the power mean-value bound after controlling both amplitudes by the same local norm; for \(p<1\) use \(|a^p-b^p|\le|a-b|^p\). Local disks fit in the torus for large \(N\). Integrate over each cell of area \(h^2\) and sum. At most \(C h^{-2}\) of the enlarged disks cover a point. The **sum of absolute cell quadrature errors** is consequently
\[
 \le C_p h^{\min(1,p)} \int \|{\cal A}\|^p .
\]
Combining with §2 and the common exponentially accurate grid normalization proves (1); applying the absolute-cell estimate at \(p=2\) to any subset and its union of cells proves (2). Sharpness of the constants follows by choosing \(\rho=|G_0\rangle\langle G_0|\): the actual coherent overlap near the origin is \(\exp(-\pi |k|^2/(2N))+O(e^{-cN})\), the far-chart overlap is exponentially small, and summing the periodized Gaussian at power \(p\) gives \(2/p+O_p(e^{-c_pN})\). Neither finite \(N\) exact equality nor uniqueness of all asymptotic extremizers is asserted.

## 4. Every matrix in the late single-graph body

Let \(p_m(i,j)=|\text{cell }i\cap F^{-m}(\text{cell }j)|\) be the true single-graph joint cell mass. The native exponential mixing and polynomial-cost smoothing used in cbcce1a5 give \(N^4p_m(i,j)=1+O_J(N^{-J})\) uniformly for \(m\ge C_J\log N\). By nonatomic phase realization on each joint cell the graph body equals the finite balanced zonotope
\(\{N\sum p_m(i,j)c_{ij}|G_i\rangle\langle G_j|:|c_{ij}|\le1\}\).
At dual tester \(A\) its support in the real trace pairing is exactly \(h(A)=N\sum p_m(i,j)|\langle G_i,A G_j\rangle|\). Since the body is balanced, convex and closed in finite dimensions, its operator-ball inradius equals \(\inf_{A\ne0} h(A)/\|A\|_*\), with \(\|\cdot\|_*\) the physical trace norm.

Apply (1) at \(p=1\) first to each nonzero \(A G_j\) normalized. Then use \(\sum_j\|A G_j\|\ge\sum_j\langle G_j,|A|G_j\rangle=N\|A\|_*\) by Cauchy and the frame identity. We obtain
\[
 h(A)\ge(2-O(N^{-1/2}))\,\|A\|_*/N .
\]
The matching tester \(A=I\) has support divided by its trace norm \(2/N+O_J(N^{-J})\) from the exact true coherent-overlap sum and joint-cell comparison. This proves (3). There is also the stronger lower bound \(h(A)\ge(4-O(N^{-1/2}))\|A\|_F/N\) by applying the mixed-state (1) to \(\rho=A^*A/\|A\|_F^2\) in the remaining input-leg sum. For rank-one testers the Frobenius and trace norms agree; the product \(A=|G_r\rangle\langle G_s|\) attains support \((4+O_J(N^{-J}))/N\) by two actual coherent-overlap sums and joint-cell mixing. These do not assert a state-independent improvement beyond 2 for unrestricted rank.

**Prior scope.** The continuum coarea/isoperimetric argument and sharp exponential plane profile are the Faber–Krahn theorem of F. Nicola and P. Tilli, [Invent. Math. 230 (2022)](https://doi.org/10.1007/s00222-022-01119-8). The sharp Gaussian ambiguity constants in the plane are classical ([E. Lieb, JMP 31 (1990)](https://collaborate.princeton.edu/en/publications/integral-bounds-for-radar-ambiguity-functions-and-wigner-distribu/)); generalized Wehrl theory for mixtures is likewise classical ([Frank, Nicola, Tilli](https://arxiv.org/abs/2307.14089)). The finite-torus holomorphic extension is consistent with the established Gabor framework of [Abreu, Balazs, Holighaus, Luef and Speckbacher, ACHA 69 (2024)](https://doi.org/10.1016/j.acha.2023.101622). We do not claim new continuum isoperimetry, a new Wehrl conjecture, or a new definition of torus STFT. The content proved here is the truncated-profile control at the actual growing torus scale, its dimension-uniform relative sampling on the specified finite grid, and the exact asymptotic full operator-body capacity for the literal coherent graph. This is separate from the unheated \(J_2\) or Sine₂ conjectures.
