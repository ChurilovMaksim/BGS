# Independent branch phases, and the local coordinate field of the unchanged unitary

**BGS-TRACE-557 (scoped).**

Let \(U_N=e^{iN\tau A_N}M_N\) be exactly the [native ordinary-midpoint quantization](fixed_map_path_model.md), \(\tau=10^{-80}\), through **all odd \(N\)**. Sample a pair of coordinate indices \(j,k\) uniformly from the entire matrix. For any fixed finite list \(D\subset\mathbb Z^2\), the joint probability law of
\[
  \big(j/N,k/N,\;(\sqrt N\,U_N(j+a,k+b))_{(a,b)\in D}\big)                     \tag{1}
\]
converges. This is the empirical field of the **original entries**: no random coordinate mask, external ensemble, parameter, dimension or time average. Here and below indices at finite \(N\) are cyclic. The limit has uniform base \((x,y)\); independently of the base take four independent uniform unit complex numbers \(\xi_0,\ldots,\xi_3\). The field conditional on that base is
\[
 Z_{a,b}=\sum_{r=0}^3 \sqrt{w_r(x,y)}\,\xi_r\,
             e\!\left(aS_{r,x}(x,y)+bS_{r,y}(x,y)\right),\qquad
 w_r=S_{r,xy}>0,\quad e(v)=e^{2\pi i v}.                                      \tag{2}
\]
The **same** \(\xi_r\) enter each neighbor; entries are not conditionally independent. The law holds with continuous macroscopic tests and for every mixed moment (all coordinates are uniformly bounded). One may equivalently use fixed macroscopic boxes with null boundary. The intensity is not Porter--Thomas: its limiting law is compactly supported, and
\[
 L=\lim_{N\to\infty}\sum_{j,k}|U_N(j,k)|^4,\qquad
 \left|\frac{7/4-L}{\tau^2}-\frac{2481\pi^2}{1280000}\right|<6\cdot10^{-44}.      \tag{3}
\]
By contrast \(\sum|M_N(j,k)|^4=1\) at every odd \(N\). The ordered small-nonzero-coupling limit of the bulk fourth moment is \(7/4\), not the bare value 1. This is a fixed-time, basis-dependent quantum scattering law, not an obstruction to CUE/Sine₂ of unweighted eigenphases.

## Four exact actions, including the missing even deck character

The [actual four-branch theorem](four_branch_parametrix.md) gives, uniformly,
\[
 \sqrt N\, U_N(j,k)=e(3N/8)
    \sum_{r=0}^3\sqrt{w_r(x,y)}\, e(NS_r(x,y))+O_\tau(N^{-1}),\quad
 S_r(x,y)=S(x,y+r).
 \tag{4}
\]
To identify the leading amplitude, use [TRACE-108](coordinate_return_quartic.md) and its [full characteristic bounds, (1.3)--(2.1)](../spectral_research/proofs/research_round14_2026_10_21/structural/r14_original_coordinate_phase_bridge_test.md). In the time variable \(t\) used here (literal \(t=\tau\)), \(S_t=g(x,S_x)/(2\pi)\), \(S^0=-(3x^2-2xy+3y^2)/8\), and \(R=S-S^0\) is 4-periodic in \(x,y\). In the source the time is \(u=t/(2\pi)\); on \(|t|\le T=10^{-12}\), the cited complex continuation gives \(\|R\|_{|\Im x|,|\Im y|<.003}\le10|t|/(2\pi)\). In particular \(|w_r-1/4|\le 3\cdot10^6|t|\) by Cauchy with spatial radii .002. The square-root amplitude is the positive one for real \(t\). This use of TRACE-108 is not the diagonal-intensity observable of that source.

Write \(g=\sum c_{pl}e(px+lv)\), and let \(P_0=(y-3x)/4\). The first two time coefficients solve the actual Hamilton--Jacobi equation:
\[
 [t]R=g(x,P_0)/(2\pi),\qquad
 [t^2]R=(g_p g_q-\tfrac34 g_p^2)(x,P_0)/(8\pi^2).
 \tag{5}
\]
A Fourier character from \((p,l)\) has lifted frequencies \((p-3l/4,l/4)\). In particular \(c=c_{8,1}=(3+4i)/4000\) from the physical trigonometric formula. The first coefficient at \(\nu_1=(29/4,1/4)\) is \(c/(2\pi)\). At \(\nu_2=(29/2,1/2)\), the first coefficient is zero and the second is \(-29 c^2/8\): the unique ordered product of two \(l=1\) modes with total horizontal index 16 is \((8,1)+(8,1)\). It is important to use the second derivative of the **actual** action; a first-order ansatz has an exact missing direction. On \(|t|=T\), \(\|R\|\le10^{-11}\); Cauchy bounds the whole tail starting at order \(n\) by \(2\cdot10^{-11}(|t|/T)^n\) at the pin. Thus both named coefficients are nonzero at \(10^{-80}\) (the second signal is \(29|t|^2/(8\cdot800^2)\)). In fact both are nonzero for all sufficiently small nonzero real \(t\).

## The torus law for the actual sampled phases

Let \(n\in\mathbb Z^4\setminus\{0\}\), \(P(X)=\sum n_rX^r\) and \(\Psi=\sum n_rS_r\). If \(P(1)\ne0\), its bare Hessian is nonzero and cannot be canceled identically by the periodic Hessian of the correction (take the full-period mean). If \(P(1)=0\), the bare term is affine. The two witnessed Fourier coefficients in the correction multiply respectively by \(P(i)\) and \(P(-1)\). If \(P(i)=0\), reality of its integer coefficients gives \(P(-i)=0\); a nonzero polynomial of degree at most three cannot vanish at all four fourth roots of unity. Hence \(\Psi\) is never affine. In fact neither \(\Psi_{xx}\) nor \(\Psi_{yy}\) is identically zero: both frequency components of either named witness are nonzero, and in the bare-curvature case both pure second derivatives have nonzero mean.

For a real analytic nonaffine \(\Psi\) on a neighborhood of a compact square, the sampled average \(N^{-2}\sum_{j,k}h(j/N,k/N)e(N\Psi(j/N,k/N))\to0\) for any continuous \(h\). Only finitely many integer vectors can be gradients there; each analytic set where the gradient equals one such vector has measure zero, since an open such set would force the whole phase affine. Discard a finite small-area open cover of that closed set and the chart boundaries, using rectangles or smooth cutoffs with negligible grid-area limit. On each remaining small rectangle, one partial derivative stays separated from all integers. In that coordinate the phase increments \(N[\Psi((j+1)/N,\cdot)-\Psi(j/N,\cdot)]\) are uniformly separated from integers, with uniformly bounded total variation along a line by the bounded second derivatives. One summation by parts gives an \(O(1)\) unnormalized line sum against a smooth amplitude, hence \(O(N^{-1})\) after full normalization. Approximation handles continuous \(h\); shrink the discarded area. This argument includes discrete aliases of arbitrarily high fixed characters; it does not pretend the raw grid sum is a continuous oscillatory integral.

Fourier approximation in the four angular variables proves joint Haar independence from the macroscopic base. Common rotation \(e(3N/8)\) leaves Haar unchanged (or pass to each of the four odd residues mod 8). At fixed offsets, Taylor-expand \(NS_r(x+a/N,y+b/N)=NS_r(x,y)+aS_{r,x}+bS_{r,y}+O_D(N^{-1})\), and use (4) and its exact deck gluing. A boundary strip of \(O_D(1/N)\) suffices even without gluing. This proves (1)--(2).

For all except at most countably many macroscopic \(x_0\), the conditional law also holds along **every** sequence of rows \(j_N/N\to x_0\), with just \(k\) uniform; the corresponding column statement is valid separately. For any fixed \(n\ne0\) there is a \(y_n\) for which \(x\mapsto\Psi_{yy}(x,y_n)\) is not identically zero, so its zeros in the compact fundamental interval are finite. Off the countable union, the slice \(\Psi(x_0,\cdot)\) is nonaffine; the same one-dimensional alias argument is stable for \(j_N/N\to x_0\) by smooth convergence. Interchange \(x,y\) for columns. This is not a uniform assertion for every row, and does not apply to a fixed diagonal or arbitrary submanifold.

## Bulk intensities and the literal sign

At fixed base let \(W=\sum w_r\). The four-phase average satisfies
\[
 \mathbb E_\xi|Z_{0,0}|^4=2W^2-\sum w_r^2.                       \tag{6}
\]
Its boundedness allows use directly in (1). Area preservation, or exact finite unitarity followed by (1), gives \(\int W=1\). This identity holds for all real sufficiently small \(t\), irrespective of phase equidistribution: \(W\) is the bistochastic classical position kernel, or integrate its deck derivative on the square. For each fixed \(x\), indeed \(\int_0^1\sum_r R_{xy}(x,y+r)\,dy=0\) by 4-periodicity. At \(t=0,\ w_r=1/4\); write \(w_r=1/4+d_r,\ D=\sum d_r\), so \(\int D=0\). By (5), \([t]D=0\) pointwise: the nonconstant vertical harmonics \(l=\pm1\) cancel over four sheets and the vertical derivative kills \(l=0\). Integration of (6) thus gives the constant \(7/4\), zero first-order coefficient, and second-order coefficient \(-\sum_r\int([t]w_r)^2\); the latter sum is
\[
 \begin{split}
 4\int_{\mathbb T^2}\left[(g_{qp}-\tfrac34g_{pp})/(8\pi)\right]^2dq\,dp
 &=\pi^2\sum_{p,\ l=\pm1}l^2(p-3l/4)^2|c_{pl}|^2\\
 &=\frac{2481\pi^2}{1280000}.
 \end{split}                                                       \tag{7}
\]
The first factor four comes from converting the union of the four \(y+r\) intervals to the full momentum circle via \(v=(y+r-3x)/4\). The coefficient sums for the oblique modes are \(\sum p^2|c_{pl}|^2=3/1600,\ \sum l^2|c_{pl}|^2=9/80000,\ \sum pl|c_{pl}|^2=0\). All three follow by expanding the nine real horizontal weights of \(r(q+1/2)\). On the complex circle \(|t|=T\), the analytic continuation \(2W^2-\sum w_r^2\) has modulus \(<3\) from the preceding strip bound (use algebraic squares, not absolute squares, in the continuation). Its cubic and higher terms contribute less than \(6(|\tau|/T)^3\), proving (3). The preceding analytic expression is the *ordered* moment for any fixed sufficiently small nonzero \(t\) by the same four-phase proof. The exactly flat matrix at \(t=0\) does not obey that Haar-phase averaging step.

**General mechanism.** The accompanying [finite-cover criterion](physical_cyclotomic_sheet_phase_criterion.md) identifies precisely when all sheets of any such rational quadratic finite cover are Haar, and when an aliased subtorus survives. The [offset mass theorem](physical_native_offset_schatten_bifurcation.md) gives an operational consequence at the level of every fixed compressed quantum channel.
