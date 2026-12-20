# The fixed-pin tangent of the outer W6 sector

Registered scope: **BGS-TRACE-970**.

Retain the literal pin \(\tau=10^{-80}\), odd \(N=41^n\), zero
character and original matrices. Put \(s=N^2(t-\tau)\) and let
\(w(u)=16(1-4|u-3/2|)_+^2\). The anchor labels are continued by
their fixed winding classes without recomputing the mask. Write
\(W\) for the frozen Gaussian union (TRACE-897), \(B\) for the
same protected-cube membership (TRACE-966), and
\(L=(1-W)(1-B)\). For a mask \(P\) define
\[
\mathcal V_P(s)=N^{-2}\sum_m w(m/N)\sum_{x,y}
       P_m(x,y)\beta_x(s)\overline{\beta_y(s)}.
\]
The exact trace tangent \(J_N\) of the native map satisfies
\[
\mathcal V_L'(0)=J_N+O(N^{\kappa-1}\log N),
\quad
J_N=-2\sum_m w(m/N)\frac{m}{N}
        \Im(\overline z_m r_m),
\tag{1}
\]
where \(z_m=\operatorname{tr}_N U(\tau)^m\),
\(r_m=\operatorname{tr}_N(A_NU(\tau)^m)\),
and \(\kappa<0.01\) is the same Gaussian envelope exponent.
Equation (1) treats different-cube and exceptional pairs together.
The same proof also applies when \(B\) is replaced by the sparse
unrotated \(B^M\) that generates the separate saturated mask.
In that case the accompanying power-window theorem identifies
the open exterior value with \(\mathcal V_1-4+o(1)\), without
adding it to any other sector.

## Exact derivative and squared mass

The [odd Fresnel identities (7.8), (8.5)](../spectral_research/proofs/research_continuation_2026_10_20/odd_trace_and_algebraic_rigidity.md)
and [GC (4.8)](../spectral_research/proofs/research_continuation_2026_10_20/gaussian_cocycle_and_modulus.md)
give the physical expansion at each sufficiently nearby real \(t\).
The common unimodular zero-fibre phase of TRACE-960 cancels in
the square. The actual operator has scaled derivative
\(\partial_s U=iA_N U/N\), so differentiating the complete squared
trace gives \(\mathcal V_1'(0)=J_N\) exactly.

The unnormalized physical action angle has \(t\)-derivative
\(N S_m g(x)\), with \(g\) the fixed real kick; the position terms
telescope at fixed winding. The exact centered Gaussian correction has log-derivative
\(O(m)\) in \(t\). Here is the trace-norm argument behind that input.
In the fixed centered trivialization of GC (4.1), let \(K_j(t)\) be
the centered edge kernel. The nested-strip amplitude equation in
[the exact amplitude proof](../spectral_research/proofs/research_continuation_2026_10_20/exact_amplitude.md)
bounds its \(t\)-derivative before centering, with bounded edge
velocities from the uniformly invertible cyclic critical Hessian.
The total \(t\)-derivative of the centered phase has vanishing
constant and first spatial jets, even with those velocities.
On the straight \(\sqrt h\) contour, dividing by \(h\) therefore
costs only a quadratic weight in the scaled coordinates, with
bounded fixed kernel derivatives. On contour tails the original
coercivity absorbs the finite powers of \(h^{-1}\), by the same
trace-class weighted estimates as GC (4.2)--(4.3).
Thus \(\|\partial_t K_j\|_1\le C\) uniformly.

The projective graph of GC (5.1)--(5.5) on the cyclic edge sequence
is uniformly contractive in the sup norm with denominators bounded
away from zero; its parameter derivative is bounded by the
contractive inverse. Its factors \(\gamma_j\) and remainders \(R_j\)
have uniformly bounded derivatives, in trace norm for \(R_j\).
Write \(\Gamma=\prod_j\gamma_j\), \(R=\operatorname{Tr}\prod_j R_j\).
The strict margins \(|\gamma_j|\ge0.9998\) and
\(\|R_j\|\le0.174\) give
\(|\Gamma'/\Gamma|\le Cm\),
\(|R|\le C(0.174)^{m-1}\), and
\(|R'|\le Cm(0.174)^{m-1}\); a differentiated edge supplies the
trace norm in each term. The relative correction
\(1+R/\Gamma\) and its differentiated remainder are therefore
controlled exponentially. It follows that
\((\log(\Gamma+R))'=O(m)\) on a local continuous branch.
This argument does not divide a crude absolute error by an
exponentially small orbit coefficient.
After scaling this yields
\[
\beta_x'(0)=\beta_x(0)\big(iS_mg(x)/N+c_x\big),\qquad
|c_x|\le Cm/N^2 .
\tag{2}
\]
In particular the real part of \(c_x\) is the logarithmic modulus
derivative; (2) is not inferred by differentiating an \(O(N^{-1})\)
magnitude remainder. The squared ambient weight is governed by
\(-\phi\) as in TRACE-614. Its equilibrium is area and the native
\(g\) is centered (TRACE-416). The real pressure tilt
\(-\phi+vg\) with vanishing linear term yields
\(\sum_x |\beta_x|^2|S_mg(x)|^2\le Cm\). Thus
\[
\sum_x |\beta_x'(0)|^2\le C(m/N^2+m^2/N^4)=O(N^{-1}).
\tag{3}
\]

## Negligible local tangents

For a frozen protected cube \(C\) let
\(S_C(s)=\sum_{x\in C}\beta_x(s)\) and let \(k_C\) count its live bits.
The anchored product proof gives
\(|S_C(0)|\le4^{-k_C}|\beta_{b_C}(0)|\), while Cauchy over its
vertices gives \(|S_C'(0)|^2\le2^{k_C}\sum_{x\in C}|\beta_x'(0)|^2\).
The disjointness of cubes, distinctness of bases, the bounded
squared base mass and (3) bound the absolute per-clock derivative
of \(\sum_C |S_C(s)|^2\) by
\(C(\sqrt2/4)^{\min_C k_C} N^{-1/2}\).
This proves \(\mathcal V_B'(0)=o(1)\).

For a fixed Gaussian origin and orientation, centrality means
observed distances \(\le N^{-1/2+\epsilon}\). The two-ended
cone estimate makes their sum \(O(N^{-1/2+\epsilon})\).
The omitted \(O(\log N)\) dates therefore give
\(|S_mg(x)-S_mg(y)|=O(\log N)\); the cyclic match does not
change a full orbit sum. By (2) a central pair has absolute
derivative at most \(C(\log N/N)|\beta_x\beta_y|\).
A noncentral pair costs at most \(C|\beta_x\beta_y|\), but
splitting the frozen Gaussian at half strength gains
\(e^{-cN^{2\epsilon}}\). TRACE-893 bounds absolute Gaussian
weight at both strengths by \(O(N^\kappa)\) per origin.
Sum over both orientations, \(O(N)\) origins, \(O(N)\) clocks
and normalize by \(N^{-2}\). The resulting absolute derivative
bound is \(O(N^{\kappa-1}\log N)\); it remains valid after
multiplication by any bounded fixed submask, in particular \(B\).

Now use the exact inclusion identity
\(1=W+B(1-W)+(1-W)(1-B)\). This proves (1), including
the overlap between \(W\) and \(B\). No derivative of the
masks or of a selection threshold is taken.

## Detectability on a finite parameter window

In the algebraic eigenbasis of the kick generator, the full
\(\mathcal V_1(s)\) is a real-axis finite exponential polynomial
with frequencies bounded by \((7/2)\|A_N\|\), independently of
\(N\); each clock trace uses sums of \(m\) generator eigenvalues
divided by \(N\), and the square uses their differences.
For real \(s\), the quantum unitary formula (not the continued
orbit labels) gives \(|\mathcal V_1(s)|\le CN\) globally.
Use the Fourier convention
\(\widehat K(\xi)=\int K(s)e^{-i\xi s}\,ds\), with
\(\widehat K\) smooth, compactly supported, and equal to one on
the uniform frequency interval. Then
\[
J_N=(K'*\mathcal V_1)(0)
  =\int K'(-s)(\mathcal V_1(s)-\mathcal V_1(0))\,ds.
\]
The last equality uses \(\int K'=0\). For each fixed \(\delta>0\),
the tail outside \(|s|\le N^\delta\) is
\(O_M(N(N^\delta)^{1-M})\) for every \(M>1\). Consequently
\[
|J_N|\le\|K'\|_1\sup_{|s|\le N^\delta}
           |\mathcal V_1(s)-\mathcal V_1(0)|
        +O_{\delta,K_0}(N^{-K_0})\quad(K_0>0).
\]
An order-one tangent would force an order-one oscillation somewhere
in every such power window. For \(0<\delta\le0.9\), the frozen
sector stability (including the frozen \(WB\) overlap via the
absolute Gaussian comparison) makes this an exterior or exceptional
oscillation up to \(o(1)\). This identity reconstructs a derivative at the
literal pin; a coupling-averaged statistic does not replace it.

Finite exact nonvanishing of \(J_N\) does not give a nonzero
limit, a sign, an order-one lower bound, or an asymptotic
value of the complement in (1). The equality is a tangent
identity, not the canonical fixed-strength conclusion.
