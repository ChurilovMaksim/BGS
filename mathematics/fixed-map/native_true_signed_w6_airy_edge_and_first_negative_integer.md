# The calibrated Airy edge of the actual signed W6 strata, with integer-accurate first negative layer

Use the physical model and true all-order per-binomial symbol of LS (ce000c736c816fe9d4dc5510f394677cf1fb3ebc9777e4622c753ddf01331606). Thus \(N<m<2N\) along odd \(N\); \(x=|\operatorname{Tr}U_N^m|^2/A\le(1+o(1))m\); \(c_q=C_{r,r-q}/(r!A^r)\) is the true signed layer with \(q\) unmatched copies per shore, including all genuine orbit multisets and proper repeats. No clock expectations are taken. Assume \(x\to\infty\), \(\log(1+r)=o(m)\). Denote
\[
 d=(16/x)^{1/3},\qquad y=d(x/4-q-1/2),\qquad
 A_0(y)=\operatorname{Ai}(y).
\]
Here \(A_0\) is the ordinary decaying Airy function; it is unrelated to the orbit-square mass \(A\). Let \(a_1<0\) be its rightmost negative zero. Classical Laguerre Airy asymptotics are **not new**: see [C. L. Frenzen and R. Wong, Uniform Asymptotic Expansions of Laguerre Polynomials, SIAM J. Math. Anal. 19 (1988)](https://doi.org/10.1137/0519087). The scalar first-zero correction through order \(d\) agrees, after inversion, with [F. G. Tricomi (1949), eq. (5), p.152](https://doi.org/10.1007/BF02568054), also [DLMF 18.16.14](https://dlmf.nist.gov/18.16.E14); the classical scalar zeros or their coefficients are not claimed as new. We give a direct generating-function proof in this narrower moving-degree window, including differentiated remainders for a specified interpolation. The new physical content is its transfer to the true signed multiplicities, their possible rounding ambiguity, and especially which actual integer layer is first negative.

**Theorem.** Uniformly on every fixed compact range of \(y\) with \(0\le q\le r\),
\[
 \frac{2e^{-x/2}}{d}\frac{c_q}{\binom rq}
   = A_0(y)+d^2\left[\frac y{120}A_0(y)+\frac{y^2}{30}A'_0(y)\right]
       +d^4\left[\tfrac5{384}A_0^{(4)}(y)-\tfrac{19}{2520}A_0^{(7)}(y)
                               +\tfrac1{1800}A_0^{(10)}(y)\right]+O(d^6).                \tag{1}
\]
There are expansions to every fixed even order, obtained from the one scalar analytic generating kernel below. The error is absolute in the normalization shown; in particular this is **not** a relative assertion at a zero.

A deterministic real number \(Q_x\), given solely by \(x\) and an explicit one-dimensional noninteger interpolation in §2, has expansion
\[
 Q_x=\frac x4-\frac12-\frac{a_1}{d}
        +\frac{a_1^2}{30}d+
            \left(\frac{3a_1^3}{2800}-\frac{11}{2240}\right)d^3+O(d^5).                  \tag{2}
\]
If \(r\ge Q_x+2\), the first actual negative stratum \(q_{\rm neg}=\min\{q:c_q<0\}\) exists and for some fixed \(c_*>0\) satisfies
\[
 \lfloor Q_x-e^{-c_*m}\rfloor+1\ \le q_{\rm neg}\le\
                            \lfloor Q_x+e^{-c_*m}\rfloor+1 .                            \tag{3}
\]
Thus except at an exponentially close integer tie for the specified interpolant, it is exactly \(\lfloor Q_x\rfloor+1\). If one uses only the explicit truncation (2) instead, its rounding tolerance is \(O(d^5)\), not exponentially small. In particular
\[
 q_{\rm neg}=x/4+2^{-4/3}|a_1|x^{1/3}+O(1).
\]
The same local interpolation and error rule applies at each of any fixed set of simple negative Airy zeros, with alternating orientations in successive compact lobes, whenever those layers are present. No premise that the actual trace diverges on every clock is made. These are orbit-multiplicity strata, not eigenvalue-edge statistics or a new proof of Airy-kernel eigenvalue universality.

## 1. A direct, uniformly controlled coalescing-saddle integral

For \(V_q=(-1)^qL_q(x)\), the defining polynomial and \(\sum_{q\ge j}\binom qj t^{q-j}=(1-t)^{-j-1}\) give exactly
\[
 \sum_{q\ge0}V_q t^q=(1+t)^{-1}\exp\left(\frac{x t}{1+t}\right),\quad |t|<1 .
\]
In its Cauchy coefficient use \(t=e^{d v}\), \(v=-1+iw\), \(-\pi/d\le w\le\pi/d\). Define the real interpolation for arbitrary real \(y\) (using precisely this fixed contour parameter \(\Re v=-1\)) by
\[
 H_x(y)=\frac1{2\pi}\!\int_{-\pi/d}^{\pi/d}
   \operatorname{sech}(dv/2)\exp\left[
        yv+x\left(\frac{e^{dv}}{1+e^{dv}}-\frac12-\frac{dv}{4}\right)
   \right]dw .                                                                         \tag{4}
\]
Conjugate symmetry makes it real on the real axis. At \(y=d(x/4-q-1/2)\) for integer \(q\ge0\), it is exactly \(2e^{-x/2}V_q/d\): indeed \(2/(1+e^{dv})=e^{-dv/2}\operatorname{sech}(dv/2)\). The resulting displacement \(-1/2\) in the continuous index must not be dropped when rounding to an actual stratum. Interpolating a finite signed quantum sum at noninteger \(q\) is not part of this definition.

Here are bounds needed also when differentiating in \(y\). Put \(\rho=e^{-d}\) and \(\theta=dw\). On the Cauchy circle
\[
 \Re\frac{\rho e^{i\theta}}{1+\rho e^{i\theta}}
 =\tfrac12-\frac{1-\rho^2}{2(1+2\rho\cos\theta+\rho^2)} .
\]
Subtract its value at \(\theta=0\). The difference is at most \(-c d\theta^2\) on \([-\pi,\pi]\) for all small \(d\), by the exact denominator difference \(2\rho(1-\cos\theta)\). At \(\theta=0\) the exponent after subtraction of \(1/2+dv/4\) is \(O(1)\), since \(x d^3=16\). Thus the absolute exponential is bounded by \(C_B e^{-c w^2+C_B|w|}\) for \(y\) in any compact complex set. The hyperbolic secant costs a bounded constant on \(|dw|\le\pi/2\) and at most \(C/d\) on its complement, where \(|w|\ge\pi/(2d)\) makes that loss negligible. Differentiating any fixed number of times in \(y\) only supplies powers of \(v\).

Locally,
\[
 \frac{e^s}{1+e^s}=\tfrac12+\tfrac s4-\tfrac{s^3}{48}
          +\tfrac{s^5}{480}-\tfrac{17s^7}{80640}+O(s^9),\qquad
 \operatorname{sech}(s/2)=1-\tfrac{s^2}{8}+\tfrac{5s^4}{384}+O(s^6).
\]
With \(s=dv,\ xd^3=16\), after removing \(e^{yv-v^3/3}\) the integrand factors are
\[
 1+d^2(v^5/30-v^2/8)
   +d^4(5v^4/384-19v^7/2520+v^{10}/1800)+O(d^6(1+|v|)^{C}).
\]
For a uniform integrated remainder, first restrict \(|w|\le d^{-1/5}\), where \(d|v|\to0\) and \(d^2|v|^5=O(d)\). Taylor remainder bounds for both analytic functions and Taylor's formula for the exponential give the displayed polynomial majorant times \(e^{-c w^2+C_B|w|}\). The same procedure at any fixed order \(2J\) leaves \(O_J(d^{2J+2}(1+|v|)^{C_J})\) there. Outside this interval the exact integrand and every retained Gaussian times polynomial have tails smaller than every \(d\)-power by the preceding circle bound. This proves compact-uniform expansions in all fixed \(y\) derivatives, with no undamped contribution from the essential singularity at \(t=-1\).

The limiting integral is \(A_0(y)=(2\pi)^{-1}\int_{\mathbb R}e^{yv-v^3/3}dw\), the vertical form of the standard Airy contour ([DLMF 9.5.4](https://dlmf.nist.gov/9.5.E4)); set \(z=-v\) and reverse the integration variable. The contour may be moved to rays of angles \(\pm\pi/3\), since a horizontal connector at \(|\Im z|=T\) has \(\Re(z^3)\le-c(\Re z)T^2\) from \(\Re z=1\) to \(T/\sqrt3\). In particular \(A_0(0)>0\) directly from the two rays. Integration by parts gives \(A_0''=yA_0\). Therefore the \(d^2\) coefficient \(A_0^{(5)}/30-A_0''/8\) reduces to that in (1). LS's normalized physical error is \(O(d^{-1}e^{-x/2}e^{-\gamma m})\) for any fixed \(0<\gamma<(\log5-1)/2\) along the allowed sequences. Since \(x\le(1+o(1))m\), this is smaller than every fixed \(d\)-power. This proves (1); only \(H_x\), not the discrete true data, has been differentiated.

## 2. Interpolated zero, the first negative true integer, and near-tie control

For completeness the negative Airy crossing exists and is simple. Starting at \(A_0(0)>0\), \(h(z)=A_0(-z)\) solves \(h''=-z h\). If positive for all \(z\ge0\), its derivative would decrease; once negative it forces crossing, while nonnegative derivative forever would imply \(h\ge h(0)>0\) and hence ultimately negative derivative. At the first zero uniqueness of the ODE prevents a double zero, so \(A_0'(a_1)>0\). The same simplicity applies to any other zero. In a sufficiently small fixed neighborhood of \(a_1\) (4) and its first derivative converge uniformly to the Airy function and its derivative. There is exactly one \(y_x\) there solving \(H_x(y_x)=0\), with \(H'_x\ge c_0>0\). Define \(Q_x=x/4-1/2-y_x/d\).

To verify the calibration, write \(F=y A_0/120+y^2 A_0'/30\) and \(G=5A_0^{(4)}/384-19A_0^{(7)}/2520+A_0^{(10)}/1800\). The uniform expansion and nonzero slope first give \(y_x-a_1=O(d^2)\); Taylor and \(A_0''(a_1)=0\) yield \(y_x=a_1+b d^2+c d^4+O(d^6)\). With \(a=a_1\), one has \(F(a)/A_0'(a)=a^2/30,\ F'(a)/A_0'(a)=3a/40\). The Airy ODE gives at the zero \(A_0^{(4)}/A_0'=2,\ A_0^{(7)}/A_0'=10+a^3,\ A_0^{(10)}/A_0'=80+20a^3\). Thus \(G(a)/A_0'(a)=-11/2240+a^3/280\), \(b=-a^2/30\) and \(c=11/2240-3a^3/2800\). This proves (2). Continuing the Taylor calculation with the even expansion of §1 produces the usual fixed-order root expansions without claiming convergence of the formal series.

For all integer \(q\le x/4\), the true sign is strictly positive by the exact cone in LS. Between that cone and the first small zero neighborhood, the compact positive Airy lobe on \([a_1+\eta,0]\) is bounded away from zero (the first grid point may lie \(O(d)\) beyond an endpoint, covered by the same surrounding positive interval). There the actual sign is positive as well. In the zero neighborhood, \(H_x(d(x/4-q-1/2))\) is positive to the left of \(Q_x\) and negative to the right, with magnitude at least \(c_0 d|q-Q_x|\). The LS physical error after our normalization is at most \(C d^{-1}e^{-x/2}e^{-\gamma m}\), and \(d^{-2}\) is only polynomial in \(m\). Hence for some \(c_*>0\) and sufficiently large \(m\), the sign is preserved whenever \(|q-Q_x|\ge e^{-c_*m}\); the threshold is chosen with a strict margin. The first integer just above \(Q_x+e^{-c_*m}\) is still inside this zero neighborhood for large \(x\), and is available by hypothesis. This gives both floor bounds in (3). An exactly vanishing interpolated value is allowed; then (3) does not pretend to determine the true sign at that integer. The same proof at any fixed simple negative Airy zero and on the complementary compact sign-definite arcs gives their local lobe assertions. No lower bound on the number of original clocks with \(x\to\infty\), low-order sign, or general BGS closure follows.
