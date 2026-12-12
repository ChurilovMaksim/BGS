# Integer certificate of the physical four- and five-cycle signs

**BGS-TRACE-644**. Independently reviewed analytic source.

12 December 2026. Independent working proof for audit. Use N11 in [natural run minimum](physical_native_dense_phase_natural_run_minimum.md) with the same affine formula for any cycle length \(2\le z\le5\). The pure Python integer replay is **bgs_20261212_dense_phase_run_kernel_replay.py**. This note computes actual integrated local coefficients for the unmodified unit-radius binary comparisons, not a replacement dynamics.

## 1. Statement and transfer identity

In the notation \(A_a=2\pi c_a,\ q_a\) of N11,
\[
 \boxed{\quad -.10328<F_4<-.10325,\qquad
                    -.13068<F_5<-.13065 .\quad} \tag{V1}
\]
The method also independently verifies \(.02120<F_2<.02123\) and \(-.07815<F_3<-.07813\).

Scale the unstable coordinate by the outer cutoff q in a full cell, leaving the stable coordinate unchanged. With \(R=A_a q\), write
\[
 \begin{split}
 B_z(R)&=(R/(2\pi))^{z-1}
        \int \exp\left(-iR\sum_{j=1}^{z-1}x_j(y_j-y_{j+1})\right)
                                \prod_{j=1}^{z-1}dx_j\,dy_j ,\\
 F_z&=\int\left[B_z(A_a q_a)-B_z(A_a)\right]\,da .
 \end{split} \tag{V2}
\]
The integral is over the closed walk \(x_0=y_0=x_z=y_z=0\) with both coordinate increments of size \(\le1\). Reverse the cyclic coordinate order if needed to get the displayed phase from N11. All Jacobians, including physical area, are in the first factor. Reflection of either coordinate conjugates the integrand.

Write \(C_x,C_y\) for integration from current coordinate minus one to current coordinate plus one in the indicated variable, keeping the other fixed. Let
\[
 \begin{split}
 H_1&=1_{[-1,1]^2},\qquad Z_j(x,y)=e^{-iRxy}H_j(x,y),\\
 Y_j(x,y)&=e^{iRxy}(C_y Z_j)(x,y),\qquad H_{j+1}=C_x Y_j .
 \end{split} \tag{V3}
\]
Then \(B_{j+1}(R)=(R/(2\pi))^j\int_{[-1,1]^2} Z_j\). Indeed the two exponentials in (V3) produce the jth edge factor, and the closing step to the origin supplies the final square restriction. At each j retain only \(|x_j|,|y_j|\le r_j=\min(j,5-j)\) and extend by zero outside. This works for all lengths \(\le5\) since a walk returning to zero must obey those bounds. In computing \(Y_j\) its arguments are \(x_j,y_{j+1}\), of radii \(r_j,r_{j+1}\), respectively. In particular there are at most two positive unit segments on either axis. Each function in (V3) changes to its conjugate on reflecting either variable. The final integrals are four times the real part over the positive unit square.

We may compute at \(R_0=4\pi\sqrt2,\ R_1=R_0(3+2\sqrt2)\). Indeed the perturbations of those arguments to \(A_a,A_a q_a\) are at most \(10^{-66}\) by N §4. For \(17\le R\le104\) the derivative of \(B_z\) has magnitude at most
\[
        17^4\,4^4(8+4/17)<10^9 :
\]
the volume is at most \(4^{z-1}\) by the successive unit-step restrictions, and \(|\sum x_j(y_j-y_{j+1})|\le8\) since \(|x_j|\le2\). The resulting error is below \(10^{-56}\), uniformly before the average.

## 2. A rigorous analytic interpolation bound

Interpolate **before each single integration** by Chebyshev polynomials on each unit segment separately, at the \(n=192\) mapped cosine nodes
\[
           \xi_i=(1+\cos((2i+1)\pi/(2n)))/2,\qquad 0\le i<n .
\]
Only univariate estimates are required. For fixed real x the true \(Z_j(x,\cdot)\) on each active open segment continues analytically to the closed Bernstein ellipse of parameter 2 in this segment, with bound \(2^{130}\). The same holds for \(Y_j(\cdot,y)\) at fixed real y and for \(Z_j(\cdot,y)\) used in the final square integrations.

Here is a proof tracking the growth of the **entire path phase**, not multiplying unrelated worst-case exponential bounds for each step. Continue a single endpoint coordinate, leaving the opposite coordinate real. Split every earlier box integration in this variable into the preceding unit interval from fractional coordinate \(\xi\) to 1, the current full unit interval, and the following one from 0 to \(\xi\), omitting any outside the retained support. Integrate on the straight segments in the complex plane. On each resulting path of fractional coordinates, each preceding one is a real convex combination of 0, 1 and its immediate successor. This validates the analytic continuation by finite repeated integrals, including the lateral limits used on the real segments. The ellipse and its interior are convex, contain \([0,1]\), and have imaginary height \(3/8\). Thus every earlier complex coordinate is still in the corresponding ellipse. The sum of lengths at a single step is at most \(1+|\xi|+|1-\xi|\le 1+5/4<4\).

Specifically, for \(Z_j(x_j,y_j)\) with complex \(y_j\), the imaginary parts of the previous \(y_i\) equal \(b_i\operatorname{Im}y_j\), with
\(0\le b_1\le\cdots\le b_j=1\).
The real \(x_i\) form an ordinary constrained path. The imaginary-part coefficient in the phase polynomial, with \(y_{j+1}=0\), is
\[
 x_j-\sum_{i<j}x_i(b_{i+1}-b_i)
       = b_1 x_j+\sum_{i<j}(b_{i+1}-b_i)(x_j-x_i).
\]
Its absolute value is at most 2, since \(|x_j|\le2\) and
\(|x_j-x_i|\le\min(j-i,5-j+i)\le2\) by the real steps and endpoint radii. For \(Y_j(x_j,y_{j+1})\) with complex \(x_j\), use the analogous ordered coefficients on \(x_i\). The coefficient is
\[
 \sum_{i=1}^j b_i(y_i-y_{i+1})
    =\sum_{i=1}^j(b_i-b_{i-1})(y_i-y_{j+1}),\qquad b_0=0,
\]
again of absolute value at most 2 by the real constraints. The same formula with \(y_{j+1}=0\) works for \(Z_j(\cdot,y_j)\), using \(|y_i|\le2\). This proves the bound \(4^8 e^{104\cdot2\cdot3/8}<2^{130}\) for the analytic continuations, with room in the number of integrals.

For completeness, if the analytic bound on that ellipse is M, the Chebyshev coefficients of order \(l>0\) have modulus \(\le2M2^{-l}\) by Laurent expansion of the function at \((2+z+z^{-1})/4\) on \(|z|=2\). Each term of degree \(\ge n\) at the cosine nodes aliases to zero or a signed term of lower degree by the cosine identities; the alias and the original each have sup norm at most 1 on the real segment. Hence the interpolant error is at most \(8M2^{-n}\le2^{-59}\). The integrated error across at most three unit intervals is \(\le3\cdot2^{-59}\).

A quadrature for **any subinterval** of one segment has absolute weight sum at most \(\pi/(2\sqrt2)\). Indeed if the node data have modulus at most 1, the interpolating polynomial \(p((1+\cos\theta)/2)\) has squared \(L^2([0,\pi],d\theta)\) norm at most \(\pi\) by exact discrete cosine orthogonality through degree \(2n-2\) for the square. Bound \(\frac12\int |p|\sin\theta\,d\theta\) by Cauchy–Schwarz. Thus a full box pass has absolute operator norm at most 4 on perturbations of the data, and the final doubled positive-axis integrations have norm below 4 each. For the final square use two successive one-dimensional errors: integrate the true function in one variable and apply the other quadrature, or reverse that order. Only the single-variable continuations just proved are needed.

## 3. Exact integer implementation and roundoff

The replay uses only unbounded integers. First work in units of \(P_0^{-1}=2^{-180}\). Use Machin's identity
\(\pi=16\arctan(1/5)-4\arctan(1/239)\), obtained by the tangent addition formula, with 105 terms and integer floor per term. The alternating remainder and \(20\cdot105\) units of rounding give error below \(2^{-168}\); the integer square root gives \(\sqrt 2\) to one unit. To compute a complex exponential with real argument of magnitude \(\le420\), divide by 512, Taylor expand to degree 60, then square nine times. After division the argument is below 1; the recursively floored coefficients have errors at most j units at order j, and the tail is at most \(2/61!\). This costs less than 3000 units for the complex value before squaring, including the initial division. At most \(3\) times the previous error plus two units is incurred at each squaring, by \(|z^2-w^2|\le(2+|z-w|)|z-w|\) for \(|w|=1\). The final error is below \(2^{-150}\) for an exact input on this integer scale. The cosine table uses angles \(j\pi/(2n)\), reduced by integral indices modulo \(4n\); the same bounds with the preceding \(\pi\)-error show the node errors are \(<2^{-145}\). Thus all needed phases \(e^{\pm iRxy}\) have error \(<2^{-130}\) before the final storage rounding: \(|x|,|y|\le2,\ R\le104\), and \(|R-R_{\rm stored}|<2^{-160}\).

Write \(T_l\) for the ordinary Chebyshev polynomials. If
\(J_l(t)=\int_0^t T_l(2x-1)\,dx\), then \(J_0=t,\ J_1=t^2-t\), and for \(l\ge2\)
\[
 J_l(t)=\tfrac14\left[
 \frac{T_{l+1}(2t-1)-(-1)^{l+1}}{l+1}
       -\frac{T_{l-1}(2t-1)-(-1)^{l-1}}{l-1}\right].
\]
At \(t=1\) these are zero for odd l and \(1/(1-l^2)\) otherwise. The integrated interpolation row at endpoint t has entries
\[
  \frac1n\left[J_0(t)+2\sum_{l=1}^{n-1}
                J_l(t)\cos((2i+1)l\pi/(2n))\right].
\]
The code uses the stored cosine table throughout, first computing these \(J_l\) by divisions in units \(P_0^{-1}\), then accumulating the weighted sum of products exactly. Each \(J_l\) error is \(<2^{-140}\) by the displayed formulas, so every weight error before final storage is \(<2^{-130}\).

Store the rows \(A_i\) for \([0,\xi_i]\) and W for \([0,1]\), as well as real and imaginary parts of the phases, in units \(D^{-1}=2^{-90}\). Each storage error including prior errors is \(\le 2/D\) per component. The routine **box** implements each integration on the positive half-axis, separately on the real and imaginary parts with parity \(\sigma=+1,-1\), respectively. For the two positive input segments \(f_0,f_1\), with absent segments zero, its outputs at node i are
\[
 W f_0+\sigma A_{n-1-i}f_0+A_i f_1,\qquad
 W f_0-A_i f_0+W f_1 .
\]
Indeed \(1-\xi_i=\xi_{n-1-i}\). This is an exact identity for the interpolant quadratures. The integer dot products are not rounded until the final division by D; the same is true for each complex multiplication. The final product quadrature of the real part uses two W rows and one division by \(D^2\) with the factor 4 included.

For clarity let E bound the current maximum error in complex modulus. True data have modulus \(\le 2^8\) on the real domain by the lengths of the at most eight integrations and the unit phases. As long as \(E<1\) the integer values in real units have modulus \(<512\). The row storage and output rounding therefore cost \(<2^{-68}\) per full box integration, since \(3n\cdot 2\cdot512/D+2/D<2^{-68}\). For the final positive-axis rows include the factor 2 in each, still fewer than \(3n\) weights with repetition; the unused intermediate exact division can only eliminate a rounding term. A phase multiplication costs \(<2^{-68}\) as well. Thus a box or final single integral takes E to at most \(4E+2^{-57}\), including the interpolation error, and a phase multiplication takes it to at most \(E+2^{-68}\). With at most eight integrations and seven multiplications this gives
\[
 E\le\frac{4^8-1}{3}2^{-57}+7\cdot4^8 2^{-68}<2^{-41}.
\]
This also closes \(E<1\) at every earlier stage. In **integral**, only the first positive unit interval of each axis is used, as required by the closing step. The scaling factor is at most \(17^4<2^{17}\), with error \(<2^{-130}\) from its stored arguments; there is one last integer floor. Combining the two evaluations in (V2), including the physical perturbation error from §1, costs **less than \(10^{-6}\)**.

## 4. Replay

The rows of the tested integer calculation are:

```
cycle 2 floor(10^10 * replay) 212121732 certified interval 2120 2123 over 10^5
cycle 3 floor(10^10 * replay) -781384634 certified interval -7815 -7813 over 10^5
cycle 4 floor(10^10 * replay) -1032665334 certified interval -10328 -10325 over 10^5
cycle 5 floor(10^10 * replay) -1306645025 certified interval -13068 -13065 over 10^5
```

Here “replay” is the integer approximation divided by D, not an assertion of ten rigorous decimals. The interval checks use the exact integer comparisons with a \(10^{-6}\) guard in both directions. They give (V1).
