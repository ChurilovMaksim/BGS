# Smooth physical endpoint tests and the ordinary marked Gram

**BGS-TRACE-711.**

## K5. Physical smooth tests give ordinary observable traces, unconditionally

Use K1–K5 of the [weighted Wiener endpoint extension](physical_native_midpoint_wiener.md). For a smooth physical observable \(a\) put \(f=a\circ H\).
Let \(\mathbf E(a)=\sum_v\widehat a(v)E_v\) be the ordinary integer
Weyl quantization; \(\pi_0\mathbf E(a)={\rm Op}_N(a)\) includes
the full ordinary aliases. Then
\[
 \boxed{
 \sup_{\eta\in\mathbb T^2}
   \|\pi_\eta(\mathbf C_N f-\mathbf E(a))\|_\tau\le C_a/N,
 \qquad
 |c_N(f)-\textstyle\int a|\le C_a/N.}                              \tag{K6}
\]
The norm is normalized Hilbert--Schmidt on each fibre. In particular
the physical interaction quantization of a smooth observable pulled
back by H has better accuracy than the K1 argument alone would give.

For two such observables \(a,a'\) define the **ordinary physical**
clock vectors \(q_{m,a}=\tau_N({\rm Op}_N(a)U^m)\). Then
\[
 \boxed{\quad
   \mathcal C_N(a\circ H,a'\circ H)
    =\sum_{m\in I_N} w_*(m/N)\overline{q_{m,a}}q_{m,a'}
       -8\gamma\,\overline{\textstyle\int a}\,
                      \textstyle\int a'
       +O_{a,a'}(1/\log N).\quad}                                  \tag{K7}
\]
In particular for \(a=e(v\cdot z),\,a'=e(v'\cdot z)\), the marks
of the original signed roots are the actual classical positions
\(F^h H X=H L^h X\) and \(F^h H Y=H L^h Y\) of the common
undisplaced periodic bases. The right clocks are the finite
zero-character Weyl traces \(\tau_N(W_v U^m)\) and
\(\tau_N(W_{v'} U^m)\). The subtraction is **zero** unless
\(v=v'=0\). Thus the signed complementary matrix on any fixed finite
family of nonconstant physical Weyl tests is positive semidefinite
up to an operator error \(O(1/\log N)\). No bounded-band assumption
enters K6 or K7. In particular K7 is not an estimate of the
remaining constant clock energy.

## K6. Exponential factorization of separated pulses

We first prove an insertion formula uniform in the entire initial
centered square, **including** zero. Let \(n\) be in that square and
\(v\in\mathbb Z^2,\ |v|_1\le\sqrt N\). Use \(\beta_X^{n,v}\) from
the two-pulse definition H1 at forward dates zero and h, namely
the inverse B4 transform of
\({\rm Tr}_\eta(\mathcal U^{k-h} E_v\mathcal U^h E_n)\).
Here \(\beta_X^{n,0}=\beta_{k,X}^n\) and
\(\beta_X^{0,0}=\beta_{k,X}\). Write \(\mathcal A(G_k)\) for the
ordinary Fourier norm on the finite bare group. Put
\[
 D_v(Y)=\frac{\beta^v_{k,Y}}{\beta_{k,Y}}\,e(-v\cdot H Y)
 \quad\text{(a scalar function, not a raw Weyl).}
\]
For clarity this local notation \(D_v(Y)\) is used only in K6–K7
of this proof. We have
\[
 \begin{split}
 \|D_v^{\pm1}-1\|_{\mathcal A(G_k)}
       &\le C(|v|_1+|v|_1^2)/N,\\
 \beta_X^{n,v}
       &=\beta^n_{k,X}\,e(v\cdot HL^h X)\,
            D_v(L^h X)(1+\varepsilon_{n,v}(X)),\\
 \|\varepsilon_{n,v}\|_{\mathcal A(G_k)}
       &\le C e^{-c k}.                                            \tag{K8}
 \end{split}
\]
The first bound is [the displaced saddle (X5)–(X6)](physical_native_raw_displaced_saddle.md)
at \(v/N\): the removed-carrier phase costs \(C |v|_1^2/N\)
in the algebra before exponentiation, and the transverse correction
is \(1+O_{\mathcal A}(|v|_1/N)\). Use the algebra exponential on
this bounded range and the Neumann inverse for the transverse
correction. Rotation in B4 identifies
\(\beta_X^{0,v}=\beta_{k,L^h X}^v\) and
\(\beta_{k,L^h X}=\beta_{k,X}\) exactly.

Here are details of the mixed bound, including the macroscopic n.
In (O5) of [the chord proof](physical_native_raw_macroscopic_chord.md)
use the two pulse vectors
\(t_0=n/N,\ t_h=v/N\), either of which can be switched to zero.
Use the four settings \(00,10,01,11\). At the pre-pulse dates
the graph in each local frame is \(x+c_j+u_j(x)\) as in H2, with
\(c_j\) the sum of the two bare constant responses. For one toggle
at date p, the difference of the two pre-pulse graphs, whether or
not the other pulse is present, obeys
\[
     |\Delta_p c_j|+\|\Delta_p u_j\|_{\mathcal A_{1/100}}
                  \le C |t_p|\,2^{-|j-p|_k}.                       \tag{K9}
\]
Indeed subtract the two O5 equations. The forcing from the constants
is the one bare response and the jump itself. In the norm weighted
by \(2^{|j-p|_k}\), the inverse still costs at most 100. The
nonlinear substitution remains \(10^{-35}\)-Lipschitz in the shift
on the small nonconstant ball, uniformly along every intervening
real constant translation by O2. This absorbs the difference of
the unknown corrections. The original graph with the other pulse
already present is in that same ball by the unweighted contraction.
This proves K9, also in local frames crossing the seam. Upon
restriction to \(G_k\), changing frames by \(L^j\) is isometric
in the **ordinary** Fourier norm. We use this last norm below.

The real critical action after removing the two carriers is the
two-pulse version of X3: with \(d_j\) the pre-pulse horizontal
change from \(HL^j X\), it is
\[
     S=\sum_j G_j(d_{j+1},d_j-t_{j,p})
                   +\sum_{j=0,h} t_{j,q}(d_j-t_{j,p}/2),           \tag{K10}
\]
where \(t_{j,q},t_{j,p}\) are the position and momentum components
of the pulse at j (zero elsewhere). Here \(G_j\) is the edge
generating function with its old constant and linear terms
subtracted as in X3. Indeed each displaced edge separately has
\(\mathcal S(Q,q-t_{j,p})+t_{j,q}(q-t_{j,p}/2)\).
The old linear terms in the d variables cancel by stationarity with
the same winding as before; the two surviving carriers are exactly
\(e(n\cdot HX)\) and \(e(v\cdot HL^h X)\). The integer Weyls
preserve the current comb fibres. No independent winding scalar
is chosen at a pulse. This is also the two-edge real recentering
of H2, so the remaining multiplier after \(\exp(2\pi i N S)\)
is the ratio of the two centered transverse traces.

For each edge summand, its change under a toggle at date p is
\(O_{\mathcal A}(2^{-|j-p|_k})\). For the action this follows
from K9 and the integral Hessian formula for \(G_j\). The bare
Hessian is constant, and the small periodic perturbation and its
shift derivative have uniform substitution bounds on the compact
real displacements by O3: real constant shifts cost one on Fourier
modes, and the nonconstant corrections stay in the same tiny ball.
A neighboring date changes the bound by at most two. The linear
terms in K10 have the same property. Thus the mixed difference of
each edge summand is bounded by the **minimum** of its two toggle
bounds times two. Since
\(\max(|j|_k,|j-h|_k)\ge\min(h,k-h)/2\),
\[
         \|S_{11}-S_{10}-S_{01}+S_{00}\|_{\mathcal A(G_k)}
                  \le C k\,2^{-\min(h,k-h)/2}.
\]
This handles an initial displacement of fixed positive size; the
exponential of its individual action was not estimated by the
algebra exponential.

For the transverse factor the same toggle estimate holds in
trace-class Fourier norm for each centered edge kernel by O3,
H2, K9 and the strip substitution derivative. In the graph
recurrences (W4) of [the exact Wiener proof](physical_native_exact_wiener_sector_harmonics.md)
each one-sided section is a contraction with factor \(<.172\)
in the section variable and is uniformly Lipschitz in the kernel
on the same ball, by the Neumann denominator bounds. For a pair of
settings differing at p, weight the section difference at j by
\(2^{|j-p|_k}\) and take its cyclic maximum. The neighboring-section
cost is at most \(2\cdot .172<1\), and the kernel forcing is bounded.
Thus both section differences, and hence the differences of
\(\log\gamma_j\) by the power series near one, are
\(O_{\mathcal A}(2^{-|j-p|_k})\). For each setting the normalized
cyclic trace relative to its own scalar product is
\(1+O_{\mathcal A}(.22^k)\) by W4 on the periodic group; its
logarithm has the same small bound. Taking the minimum of the two
toggle bounds as above gives an exponentially small mixed log
difference for the transverse factors.

All quotients here exist: the products of graph scalars and the
normalized cyclic traces are nonzero for large k, and the removed
carriers and critical phases have modulus one. Equivalently combine
the preceding mixed differences in
\[
     \frac{\beta_X^{n,v}\beta_X^{0,0}}
          {\beta_X^{n,0}\beta_X^{0,v}} .
\]
All old scalars, winding signs and carriers cancel exactly. The
mixed action is multiplied by \(2\pi iN\); since \(k\asymp N\)
the resulting algebra exponent is still exponentially small.
Exponentiating only this mixed difference and the transverse one
proves K8.

## K7. Sum the centered insertion before applying the trace bound

Take \(\|d\|_2\le1\) and the insertion \(D^\#\) in K3. Put
\(\alpha_X^{[v]}(D)=\sum_n d_n\beta_X^{n,v}\).
For every compatible \(\eta\) and every scalar mask \(r\) on
\(G_k\),
\[
  \left|N^{-1}\sum_X\chi_\eta(X)r(X)\alpha_X^{[v]}(D)\right|
                                        \le \|r\|_{\mathcal A(G_k)}.
                                                                    \tag{K11}
\]
Indeed each individual character of r simply changes the compatible
background in B4. The resulting trace contains one unitary Weyl
and the entire centered insertion of normalized Hilbert--Schmidt
norm at most one on its fibre. The same bound holds separately for
each \(\beta_X^{n,v}\). Apply K8 in the form
\[
  e(v\cdot HL^h X)\beta^n_{k,X}
   =\beta_X^{n,v}\,D_v(L^h X)^{-1}
                      (1+\varepsilon_{n,v}(X))^{-1}.
\]
The inverse of the last factor differs from one by an exponential
amount in the algebra. Only **this** error is summed individually
using \(\sum_n|d_n|\le N\). The remaining multiplier
\(D_v(L^h X)^{-1}-1\) is independent of n, so K11 costs
\(O((|v|_1+|v|_1^2)/N)\) for it, without that factor N. We obtain
\[
 \left|N^{-1}\sum_X\chi_\eta(X)e(v\cdot HL^h X)\alpha_X(D)
  -N^{-1}{\rm Tr}_\eta
       (\mathcal U^{k-h}E_v\mathcal U^h D^\#)\right|
 \le C\big((|v|_1+|v|_1^2)/N+e^{-ck}\big).                          \tag{K12}
\]
For \(|v|_1>\sqrt N\) it suffices to bound the left side by
\(1+\|e(v\cdot H)\|_s\), by K11 at zero pulse and restriction to
the group. This costs a fixed polynomial by K5. Summing with
the rapidly decreasing coefficients of a, and subtracting K3,
proves
\[
  \left|N^{-1}{\rm Tr}_\eta\big[
   \mathcal U^{k-h}(\mathbf C_N f-\mathbf E(a))\mathcal U^h D^\#
                                \big]\right|\le C_a/N .
\]
At a given compatible \(\eta\), the \(\pi_\eta D^\#\) fill the
entire normalized Hilbert--Schmidt unit ball, since the centered
square is a full orthonormal basis. Duality and inter-fibre unitarity
therefore give the K6 norm estimate at \(T^h\eta\), hence at every
compatible parameter. The intermediate identity test is why zero
was included in that square.

## K8. From compatible parameters to the full central torus

The compatible grid is exponentially fine. In fact
\((T^k-I)^{-1}T^h\mathbb Z^2\) maps onto this grid modulo one,
and the two columns of the generating matrix have norm
\(O(\lambda^{-\min(h,k-h)})\) by the eigensplitting. Rounding
the inverse coordinates approximates any real parameter by such
a grid lift with that error.

For a fixed \(f\in\mathcal A_s\) approximate its series in
\(\mathbf C_N f\) at \(|b|_1\le N^D\), choosing fixed \(Ds>4\).
The tail costs \(O_f(N^{-4})\) in the supremum of operator norms.
In each remaining J3 product keep \(|t|\le R\) with
\(R=\lceil(D+5)\log_\lambda N\rceil\); the norm cost is
\(O(|b|\lambda^{-R})\). On a real parameter lift \(\eta\), the
truncated product in periodic gauge is polynomially Lipschitz in
operator norm. To verify this directly use the continuous gauges
\(E_{-T^i\eta}\) without reducing the parameters modulo one.
The J16 bare step then has **no jump and no scalar**. On a
transported fibre at date i, any translated kick is
\(\kappa(\theta+T^i\eta)\) for its fixed shift \(\theta\), and
each \(E_b\) is \(e((JT^i\eta)\cdot b/N) W_b\). For
\(|i|\le R+1\), the Lipschitz constants are at most
\(C(1+|b|/N)\lambda^{R+1}\) by Duhamel and the Weyl formula.
Inverse flights have the same bound. The truncated product is a
word of length \(O(R+1)\) by the finite-window identity of J12,
so telescoping unitaries suffices. This argument uses real lift
gauges consistently; periodicity of a particular matrix trivialization
at the seams is not required. The series for \(\mathbf E(a)\)
is Lipschitz in these gauges by absolute first moments. Hence the
exponentially fine grid costs \(o(N^{-1})\) for the truncations.
This proves K6 on all fibres. Integrate their normalized traces as
in J10 to obtain the scalar estimate.

## K9. Squared-energy transfer without an a priori plateau

For any single matrix B and either \(l=0\) or 1,
\[
   \left(\sum_{m\in I_N}
          |\tau_N(B U^{m+l})|^2\right)^{1/2}
                      \le C\sqrt{N/\log N}\,\|B\|_\tau .           \tag{K13}
\]
Indeed in an orthonormal eigenbasis of the physical U the coefficients
are the diagonal entries of B times the fixed unit phases for l.
Their squared average is at most \(\|B\|_\tau^2\). Apply the
Fejér bound (C4) and the actual \(1/N\)-arc occupancy
\(O(1/\log N)\) of the [centered clock proof](physical_native_centered_clock_consistency.md).
Since \(D=C_N f\) is clock independent,
\[
 p_{m,f}=\tau_N(D U^m)-\overline{z_1}\tau_N(D U^{m+1}).
\]
Using \(|z_1|=O(N^{-1})\) and K6 gives
\[
   \|p_{\cdot,f}-q_{\cdot,a}\|_2=O_a((N\log N)^{-1/2}),\qquad
   \|p_{\cdot,f}\|_2+\|q_{\cdot,a}\|_2=O_a(\sqrt{N/\log N}).
\]
Thus Cauchy--Schwarz changes the mixed product in K2 by
\(O_{a,a'}(1/\log N)\), even if both energies diverge. In the
rank-one term use the scalar part of K6. This proves K7. The
better error for this **physical smooth** class uses the separated
pulse factorization, not a stronger assertion of the rough-symbol
bound J4 for an arbitrary bare frequency.
