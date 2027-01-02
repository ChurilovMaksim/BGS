# The exact vector extreme measure of bare threshold fronts at growing physical tower heights

**Statement.** Fix any nonempty finite set \(Q_*\subset\mathbb Z\) of normal threshold coordinates, not only the two critical parities. At \(N=41^n\) choose for each \(q\in Q_*\) any genuine band clock \(m_{n,q}\equiv q\pmod2\). Use the actual distinctly orbiting primitive, once-counted flight union \(U(m,l;0)\) at the **bare specialization** and no radical pruning. Define the real vector
\[
 Z_n(q)=-\frac{\pi^2}{4}\left(\frac{N}{m_{n,q}}\right)^2
                  \Re U(m_{n,q},(m_{n,q}+q)/2;0).
\]
For every sequence of integer heights \(h=h(X)\to\infty\) such that \(41^{h(X)}=o(\log(2X))\), the measures
\[
               \frac{41^h}{X}\sum_{n=1}^{X}\delta_{41^{-2h}Z_n}
           \ \longrightarrow\ \nu_{Q_*}
               \quad\text{vaguely on }\mathbb R^{Q_*}\setminus\{0\}             \tag{1}
\]
as \(X\) runs through integers. This is a simultaneous growing-exceedance law for genuine exponents, uniform in the indicated clock choices; a weak limit at fixed height alone would not justify (1). The explicit locally finite nonzero limit is
\[
 \nu_{Q_*}(f)=\frac{40}{205}\sum_{j\in\mathbb Z}\sum_{\ell\in\mathbb Z}
       41^{-\ell}\int_0^1
              f\!\left(41^{2(1+\ell)}(C_{j+q}(t))_{q\in Q_*}\right)\,dt .
                                                                            \tag{2}
\]
Here \(f\) is any continuous compactly supported test vanishing near zero, and \(C_i\) is the original bare odd-comb convolution of 3995c311 §1, defined explicitly below. In particular \(\nu_{Q_*}(41^2 A)=41^{-1}\nu_{Q_*}(A)\). Formula (2), including all angular directions, logarithmic radii and time fractions, is more information than two comparison constants for a tail exponent. No continuous-scale homogeneity or failure of such homogeneity is claimed. The common finite-dimensional stationary law of the comparator has this very same discrete-scale tail measure when its threshold is sent to infinity. The constant \(40/205=(1/5)(40/41)\) comes from an **exact** native order at a fixed relative lag, not a model postulated for different physical pins.

The source 3995c311fabfd66c976c65683260d8df23731c08903cdf7e612e58d9fc4324d0 establishes the equal-exponent-weight bare distribution for \(q=0,1\), signed cones of order \(x^{-1/2}\), moment threshold, and the precise exact nonproportionality consequence at the true coupling. Here neither bare sizes nor this extreme law are transferred to \(10^{-80}\). At the end we separate the exact implication there.

## 1. Common bare convolution and a uniform extreme-tail cutoff

Let \(\lambda=3+2\sqrt2,\ T_n=\log_\lambda(\pi/\sqrt2)+n r,\ r=\log_\lambda 41,\ u_n=\lfloor T_n\rfloor,\ t_n=T_n-u_n\). Put \(H(z)=\int_{z/\lambda}^z\sin v/v\,dv,\ h_0(x)=H(\lambda^x)\), and \(C_i(t)=\sum_s h_0(t-s)h_0(t-i+s)\). The genuine full proportional formula (2) of 5cb7581a applies at every fixed \(q\) here. As in 3995c311, \(|h_0(x)|\le C\lambda^{-|x|}, |h_0'|\le2\log\lambda\), so \(C_i\) has uniform Lipschitz bound and \(c_j(t)=(C_{j+q}(t))_{q\in Q_*}\) satisfies \(\|c_j(t)\|\le C_{Q_*}e^{-\gamma|j|}\) on \(0\le t\le1\). If \(K_{d,N}=1\) when \(5\nmid d\) and \(K_{d,N}=41^{2\min(n,1+v_{41}(d/5))}\) otherwise, then
\[
        Z_n=\sum_{d\ge1}K_{d,N}c_{d-2u_n}(t_n)+E_n,\qquad
                                 \sup_{\text{all clocks}}\|E_n\|\to0.            \tag{3}
\]
Indeed shifting the field argument from \(t_n-\log_\lambda(1-\lambda^{-d})\) to \(t_n\) costs \(O(\lambda^{-d})\) near \(d=2u_n\); outside \([u_n,3u_n+O_{Q_*}(1)]\) use the two original and unshifted decays and \(K_{d,N}\le C(1+d)^2\). The error is \(O_{Q_*}(\mathrm{poly}(n)e^{-\gamma' n})\) after finitely many levels. The original source errors are uniform in the real clock choices. Thus \(E_n\) is bounded for all \(n\), and can be ignored in the scaled statement after the tightness bound below.

For \(n\le X\), terms with \(d>D_X=C_1X\) in (3) have uniformly \(O(e^{-cX})\) total for sufficiently large fixed \(C_1\). For the remaining terms, if the absolute tail at \(|d-2u_n|>R\) exceeds \(\delta\,41^{2h}\), some individual
\[
      K_{d,N}\ge c\delta\,41^{2h}\exp(\gamma|d-2u_n|/2).
\]
This follows by summing the exponential kernel, not by comparing signs. For large \(h\) the winning \(d\) is divisible by 5 with \(v=v_{41}(d/5)\ge h+\gamma'R-C_\delta\), and \(|d-2u_n|\le C_\delta+C'(v-h)\). At fixed \(d\) there are at most \(C_\delta(1+(v-h)_+)\) such exponents since \(u_n=rn+O(1)\). The number of positive \(d\le D_X\) of valuation \(v\) is at most \(D_X/(5\cdot41^v)\), with NO additive one cost per valuation, as the interval starts at 1. Consequently the scaled counting mass of this exceptional tail is at most
\[
   C_\delta\sum_{b\ge\gamma'R-C_\delta}(1+b_+)41^{-b}=o_R(1).                   \tag{4}
\]
The same calculation with no cutoff \(R\) gives uniformly bounded scaled mass above each fixed positive radius, and \(O_{Q_*}(y^{-1/2})\) above \(y\ge1\) in the scaled variables: replace \(h\) in the count by \(h+\lfloor\log_{41}\sqrt y\rfloor\), adjusting an absolute multiplicative constant. In particular the bounded \(E_n\) in (3), divided by \(41^{2h}\), costs \(o(1)\) when testing away from the origin: use the test's modulus of continuity on the uniformly finite mass of points outside a smaller ball. Analogously (4) and that modulus permit removal of all \(|j|>R\) after taking \(X\to\infty\); one does not multiply a uniform tiny error by the full divergent mass \(41^h\) at the origin.

## 2. Simultaneous distribution of a moving rare residue and the true fractional clock

We give a quantitative elementary argument for the sole growing arithmetic input. With \(u_n,t_n\) as above, any odd modulus \(q_0=o(\log(2X))\) here satisfies, for residues \(a\bmod q_0\) and any fixed interval \(J\subset[0,1]\),
\[
 \frac1X\#\{n\le X:u_n\equiv a\bmod q_0,\ t_n\in J\}
             =\frac{|J|}{q_0}+O(1/\log(2X)+q_0 X^{-1/3}).                      \tag{5}
\]
The bound is uniform in \(a,J\), hence is \(o(1/q_0)\) in absolute error in this range. For \(k\ge1\),
\[
       \|kr/q_0\|_{\mathbb R/\mathbb Z}\ge c e^{-Ck}/q_0 .
\]
Indeed take the nearest integer multiple \(bq_0\) to \(kr\). If \(|k\log41-bq_0\log\lambda|>1\) this is immediate. Otherwise \(b\ge0\), \(\lambda^{bq_0}\le e\,41^k\); the nonzero algebraic integer \(41^k-\lambda^{bq_0}\) has algebraic-integer norm of absolute value at least one, while its conjugate \(41^k-\lambda^{-bq_0}\) has absolute value at most \(41^k+1\). Nonzero follows also by conjugating a hypothetical equality, since \(\lambda^{-bq_0}\le1<41^k\). The mean-value bound for the logarithms gives at least \(c41^{-2k}\) for the log difference. This estimate concerns the single fixed irrational rotation only.

For completeness view \(\rho\) as the empirical probability of \(T_n/q_0\) on the unit circle. Its nonzero Fourier means satisfy \(|\widehat\rho(k)|\le C q_0e^{C|k|}/X\) by the geometric series. Take \(M=\lfloor c_0\log(2X)\rfloor\) with \(c_0>0\) sufficiently small. The normalized square \(K_M\) of the standard Fejér kernel \(M^{-1}(\sin(\pi Mt)/\sin(\pi t))^2\) is nonnegative, has integral one, degree at most \(2M\), and
\[
 K_M(t)\le C M(1+M\|t\|)^{-4},\quad
 \int\|t\|K_M(t)\,dt\le C/M,\quad
 \int_{\|t\|\le1/M}K_M(t)\,dt\ge c>0 .
\]
These follow by the elementary sine quotient bound \(C\min(M,1/(M\|t\|^2))\) on the unsquared kernel and its matching lower on \(\|t\|\le1/(2M)\); the squared normalization is comparable to \(M\). Since \(|\widehat K_M|\le1\), summing the above geometric bounds gives \(\|\rho*K_M-1\|_\infty\le C M q_0 e^{2CM}/X\le C q_0 X^{-1/3}\). This also implies \(\rho(B)\le C(|B|+1/M)\) for every arc \(B\): each point of \(B\) sends at least fixed positive convolution mass to its \(1/M\)-enlargement. For an arc \(I\) its symmetric difference with \(I-t\) is covered by two arcs of length at most \(\|t\|\); applying the local bound and the first moment of \(K_M\) gives \(|\rho(I)-(\rho*K_M)(I)|\le C/M\). These estimates also handle endpoint atoms and arcs that cross zero. The residue-and-fraction event in (5) is precisely an arc of length \(|J|/q_0\). Piecewise constant approximation in \(t\) now gives the same relative convergence for integrating any fixed continuous mark in that cell, since its total cell mass is \(O(1/q_0)\). Fixed-\(q_0\) irrational equidistribution alone would not justify this at the moving height.

## 3. Only one extreme relative lag survives in a finite window

Fix \(R\). A term with \(|j|\le R,\ d=2u_n+j>0\) can be capped only at boundedly many early \(n\), since \(v_{41}(d/5)\le O(\log(2+n))<n-1\) eventually. Their scaled empirical mass is negligible. For a test supported outside the ball of radius \(\delta\), at least one of the finite terms must have exact associated valuation \(v=h+\ell\) above \(h-M_\delta\), with \(M_\delta\) sufficiently large for \(\sum_j\sup\|c_j\|\). Indeed even if every contributing coefficient attains the putative smaller bound, the scaled vector remains inside that ball. For \(h\) large at most one such \(j\in[-R,R]\) can occur: their two integers \(2u_n+j\) would both be divisible by \(5\cdot41^{h-M_\delta}\), larger than \(2R\). Conditional on this high order, every competing finite \(j'\ne j\) has a bounded weight depending only on \(R\), since its 41-valuation, where applicable, is that of \(j'-j\). Thus the scaled vector on this cell is \(41^{2(1+\ell)}c_j(t_n)+o_R(1)\). The high positive excess orders \(\ell>L\) have scaled mass \(O_R(41^{-L})\): count all \(d=2u_n+j\le C_1X\) divisible by \(5\cdot41^{h+L}\); within the finite window each \(d\) is compatible with only \(O_R(1)\) exponents. The same estimate for all \(\ell\ge-M_\delta\) bounds the mass when testing the \(o_R(1)\) displacement. In particular two remote high orders are **not** asserted to be statistically independent: they are incompatible locally and controlled by (4) at long range.

For fixed \(\ell,j\) the exact mod-5-zero-and-valuation cell \(v_{41}((2u_n+j)/5)=h+\ell\) is the difference of two single residue cells on \(u_n\), of moduli \(q_0=5\cdot41^{h+\ell}\) and \(41q_0\), as both are odd. Each modulus is \(o(\log(2X))\) by the growth hypothesis for fixed \(\ell\). By (5), integrating \(f(41^{2(1+\ell)}c_j(t_n))\) on this cell and multiplying by \(41^h\) tends to
\[
       \frac1{5}(1-41^{-1})41^{-\ell}\int_0^1 f(41^{2(1+\ell)}c_j(t))\,dt .
\]
Summing finite cells, sending \(L\) then \(R\) to infinity using the preceding bounds, and reinstating (3) yields (1)–(2). The sum in (2) is Radon away from zero: for a fixed \(j\), the sum of \(41^{-\ell}\) over those \(\ell\) with \(41^{2(1+\ell)}\sup\|c_j\|\ge\delta\) is at most \(C\sqrt{\sup\|c_j\|/\delta}\); these bounds sum over \(j\). All vectors are genuine values along the continuous annular profiles. Shifting the integer \(\ell\) proves the stated scale law. Nonzero mass follows, for example, by choosing a fixed positive \(j\) with \(C_{j+q}(t)>0\) for all \(q\in Q_*,\,0\le t\le1\), as in 3995c311's positive small-argument central interval domination; the continuous vector then stays bounded away from zero on a compact subinterval.

The companion experiment with Haar residue \(w\in\mathbb Z/5\times\mathbb Z_{41}\) and independent uniform \(t\), and \(Z(q)=\sum_j K(w+j)C_{j+q}(t)\), has the same tail measure as \(h\to\infty\): for fixed \(R\) the two finite-order cells have *exactly* the probabilities in the preceding display before scaling, all competing finite weights are bounded as above, and the discarded tail costs after scaling \(O_\delta(\sum_{|j|>R}e^{-\gamma|j|/4})\) by the single-site \(x^{-1/2}\) upper bound and union bound. This establishes that (2) describes both the limiting comparator and the moving empirical extremes of its actual deterministic sequence, without interchanging those two limits.

## 4. Consequences and the boundary of specialization

For any Borel set bounded away from the origin with \(\nu_{Q_*}\)-null boundary, (1) gives the extreme count after scaling (also for unbounded sets by the uniform large-radius tail bound). For \(Q_*=\{0,1\}\) the rigorously signed annular values \(C_{-1}(t)<-1/4,\ C_0(t)>1/2\) on an open interval and the strictly jointly positive \(c_{j_+}\) of 3995c311 yield positive \(\nu\)-mass in bounded open subsets of both strict sign cones. Consequently \(\gg X/41^h\) actual exponents exhibit each such class of simultaneous unshifted bare critical scores of order \(41^{2h}\) along the whole growing-height regime, uniformly over even/odd clock choices. Use a smaller compact region and the uniform clock errors in (3) to make the lower bounds simultaneous for all clocks. On those levels the respective exact nonnegative algebraic sum or parity-inequivalence statements at the literal coupling follow by the *finite* nonzero bare witnesses and Lindemann–Weierstrass as in 3995c311. This makes no estimate whatsoever of their physical magnitudes, and the vector extreme law itself is a theorem for the bare comparator, not for unheated \(10^{-80}\), full deterministic trace variance, or weak Sine universality.
