# A trace-class limit for the full single-step reflection channel

**BGS-TRACE-763.** Use the original zero-character fixed kick
\(U_N=\exp(i\tau N A_N)M_N\), \(\tau=10^{-80}\), through odd \(N\).
On one matrix space use the normalized Hilbert--Schmidt inner product
\(\operatorname{tr}(X^*Y)\). The tensor matrix space uses the product
inner product. Write \(R(q,p)=(q,-p)\) and \(T=\left(\begin{smallmatrix}3&2\\4&3\end{smallmatrix}\right)\)
in native Weyl labels. Put \(V_N=\operatorname{Ad}_{U_N\otimes\bar U_N}\).
Let \(D_b\) denote a raw Weyl and \(W_b=(-1)^{b_q b_p}D_b\) its
ordinary midpoint version for integer representatives. The graph
projection \(E\) keeps the periodic vectors
\(V_b=W_b\otimes W_{-b}=D_b\otimes D_{-b}\); put \(E^0=E-|V_0\rangle\langle V_0|\).

The odd modular permutation \((x,y)\mapsto(x-y,x+y)\) sends
\(V_b\) to \(D_{(b_q,2b_p)}\otimes I\). Thus the graph compression
is a unital trace-preserving completely positive map \(\Phi_N\):
conjugate the relative input times the center identity and take the
normalized partial trace over the center. If \(D_N\) is depolarization,
the restriction to \(E^0\) represents \(\Phi_N-D_N\) (zero on the scalar).
Equivalently its entries are \(Q_{a b}\overline{Q_{Ra,Rb}}\) for
\(Q=\operatorname{Ad}_{U_N}\) in raw Weyls.

Embed the nonzero centered raw labels into \(\ell^2(\mathbb Z^2\setminus\{0\})\)
and use zero extension of the finite matrix. This complete compression
converges **in operator norm** to a trace-class operator \(C(\tau)\), with
\[
  \|C(\tau)-\tau C_1\|_1
     \le \frac{(20000|\tau|)^2}{1-20000|\tau|},\qquad
  \|C_1\|=\frac{6\pi\sqrt{202}}{25}.
\]
It follows that \(\lim_N\|\Phi_N-D_N\|_{\mathrm{HS}\to\mathrm{HS}}\)
is \((6\pi\sqrt{202}/25)\tau+O(\tau^2)\). The dimension limit is
taken at fixed nonzero \(\tau\); it is not asserted uniformly at
couplings of order \(1/N\).

## Macroscopic raw chords: exact conditional expectation

Let \(J(q,p)=(p,-q)\), \(\Omega(c,v)=c\cdot(-Jv)\), and let
\(0\le\chi_\delta\le1\) be a smooth torus cutoff equal to one near zero
and supported in its \(\delta\) neighborhood. The commuting Weyl
characters give an exact positive operator
\(B_\delta=\sum_d\widehat\chi_\delta(d)\operatorname{Ad}_{D_d\otimes D_d}\ge E\).
A second smooth multiplier \(B_\eta\), from
\(\sum_d\widehat\eta(d)\operatorname{Ad}_{D_d\otimes I}\), multiplies
a graph label by \(\eta(h)\), \(h=-Jb/N\) in the ORIGINAL raw coordinates.
Choose \(\eta\) vanishing on \(\|h\|_\infty\le1/200\) and equal to one
on \(\|h\|_\infty\ge1/100\). For the graph projection \(P_{\rm hi}\) onto
\(\|b\|_\infty>N/100\) we have
\[
 \|E V_N P_{\rm hi}\|^2
       \le \|E B_\eta V_N^*B_\delta V_N B_\eta E\|.                     \tag{1}
\]
Here the center identity is an exact input vector of the doubled matrix
space, not a phase-ensemble model.

Use the fixed-time ordinary Weyl calculus for the actual map
\(F=\Phi_\tau\circ L\), \(L=T^{-t}\), and \(F_2=R_0FR_0\) for the conjugate
matrix, with \(R_0\) momentum reversal in physical coordinates.
Equivalently, one-step kick Egorov follows by replacing
\(2N\sin(\pi\Omega/N)\) with \(2\pi\Omega\) against the smooth transported
symbol and using Duhamel; the bare Weyl covariance is exact.
The ordinary symbol \(g\) and its oblique half-period are fixed by
[FM-001](fixed_model_symmetry_theorem.md). Fixed smooth Fourier
truncations suffice; the Wiener tails control the operator error.

The compression of a fixed monomial acting by left \(W_\alpha\otimes
W_\beta\) and right \((W_{\alpha'}\otimes W_{\beta'})^*\) survives
exactly when \(\alpha+\beta=\alpha'+\beta'\). Setting
\(\Delta=\alpha-\alpha'\) and \(\ell=\alpha'-\beta\), the action is
\[
 V_b\longmapsto
 e^{\pi i[2\Omega(\ell,b)-\Omega(\alpha,\alpha')
                       -\Omega(\beta,\beta')]/N}\,V_{b+\Delta}.
\]
In particular there is no modular-half ambiguity: the input phase
doubles by the survival condition and \(V_{b+\Delta}\) is periodic.
The principal symbol of the compressed right side of (1) is the
ordinary graph-label symbol with dual variable \(\xi=h-s\),
\[
 k(s,h)=\eta(h)^2\int_{\mathbb T^2}
       \chi_\delta\big(\Delta_h F(y)+\Delta_{-h}F_2(y+s)\big)\,dy .
\]
Indeed the monomial evaluated on
\((y+h,y+s-h;y,y+s)\) gives the same phase after averaging over \(y\).
The graph quantization is a sum of shifts and sampled characters;
their fixed-symbol product law has \(o(1)\) error. Applying this
to \(\sqrt{\|k\|_\infty^2+\varepsilon-|k|^2}\) proves the usual
limsup operator-norm bound \(\|k\|_\infty\) after \(\varepsilon\downarrow0\).

For every \(s\) and \(h\ne0\) the mismatch in this symbol is not constant.
Write \(B=\Phi_\tau-\mathrm{id}\), \(y'=Ly\), \(d=Lh\), and
\(A=LR_0L^{-1}\). The nonlinear part is
\(\Delta_d B(y')+R_0\Delta_{-Ad}B(Ay'+LR_0s)\). At \(k=e_1,e_2\) its
two Fourier contributions have equal chord-modulator modulus
\(|e(k\cdot d)-1|\); their coefficient norms come from
\(\widehat B(k)\) and \(\widehat B(A^tk)\), respectively.
The latter frequencies \((17,24),(-12,-17)\) are outside the kick
support. The former have first-flow coefficients of modulus at
least \(1/200\). The flow integral has uniform remainder
\(\|B-\tau B_0\|_\infty\le13000\tau^2\), with
\(B_0=-J\nabla g/(2\pi)\), so a nonzero chord has a nonzero witness.
This excludes constant torus matches as well as a constant zero lift.
By analyticity each exact match has center measure zero. Compactness
in \((s,h)\) away from raw zero gives uniform vanishing of the
sublevel measure as \(\delta\downarrow0\). First taking the dimension
limit at fixed \(\delta\) and then shrinking it in (1) proves
\(\|E V_N P_{\rm hi}\|\to0\).

## Central labels and the exact first coefficient

After the two bare transfers, let the two ordered kick words have
lengths \(n,m\), sum \(L_w=n+m\), and total shifts \(\delta_1,\delta_2\).
A graph match requires
\((T-RTR)b=R\delta_2-\delta_1\bmod N\), with
\(T-RTR=\left(\begin{smallmatrix}0&4\\8&0\end{smallmatrix}\right)\).
It is invertible modulo odd \(N\): each fixed pair of words has at most
one graph input and output. For central \(\|b\|_\infty\le N/100\) and
\(L_w<N/100\), intermediate lifts are smaller than \(.16N\); matching
is an integer equality. It forces \(\|b\|_\infty\le9L_w/4\) and
\(\|a\|_\infty\le25L_w\). The scalar is excluded, so degree zero is absent.

The exact ordinary kick-generator entry is
\(-2N g_c\sin(\pi\Omega(c,v)/N)\) at \(v+c,v\).
Fourier shifts have \(\|c\|_\infty\le9\), \(\|c\|_1\le10\),
and \(\sum_c|g_c|<2\). The absolute column factor per insertion
is bounded by \(64\cdot25L_w |g_c|\). Since each paired word is rank
one, the total degree-\(L_w\) trace norm is bounded by
\[
 (1600 L_w|\tau|\textstyle\sum|g_c|)^{L_w}\frac{2^{L_w}}{L_w!}
 \le (20000|\tau|)^{L_w}.
\]
For \(L_w\ge N/100\), use instead the global finite operator tail
\(\sum_{L_w\ge N/100}(8N|\tau|)^{L_w}/L_w!\), exponentially small.
Fixed degrees converge in finitely many entries by the exact sine
limit. If \(G_{v+c,v}=-2\pi g_c\Omega(c,v)\) is the integer word generator,
then, for \(a,b\ne0\),
\[
 C(\tau)_{a b}=
 \sum_{n,m\ge0}\frac{\tau^{n+m}}{n!\,m!}
       (G^n)_{a,Tb}\overline{(G^m)_{Ra,TRb}} .
\]
This is an absolutely trace-norm convergent sum of finite-degree
rank-one words, not an unbounded-operator domain assertion.
Combining the central limit with the macroscopic bound proves full
**operator-norm** convergence; there is no assertion of finite-channel
trace-norm convergence.

At degree one only one shore is kicked. The force relation selects
horizontal frequencies \(\pm4b_p\) with \(b_q=0\). The \(\pm4\)
coefficients vanish, and \(g_{-8,0}=-1/40-i/400\). Thus only
\(b=(0,\pm2)\) contribute, with two disjoint rows per column
(the rows for \(b=(0,2)\) are \((-4,6),(4,6)\), and their negatives
for \(b=(0,-2)\)). Each entry has modulus \(96\pi|g_{8,0}|\).
This yields the stated coefficient and the geometric remainder.

The compression tests the reflection graph at both ends of a
single actual step. It controls repeated steps only if this projection
is reinserted. It is not a bound for unmonitored large-clock crossed
channels, the no-meeting trace, or the value of the form factor.
