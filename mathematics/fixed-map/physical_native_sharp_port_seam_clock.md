# A native seam counterexample to a sharp classical port clock

Registered scope: **BGS-TRACE-857**.

Let \(U\) be the original fixed-strength zero-character quantization
on \(N=41^n\), with physical port and hidden projections \(P,Q\)
from the uncut three-strip return construction. For a common port
phase set \(U_\eta=(\eta P+Q)U\), \(|\eta|=1\). This is the phase
family used to extract equal **total** port count (not equal port
occupation vectors). Even at a single step, its exact quantum
clock coefficient cannot be obtained by assigning a binary
classical port label to each stationary fixed point at the sharp
P/Q seam.

In fact there are complex amplitudes \(a_N,b_N\), with \(|b_N|\) bounded below
by a fixed positive number, such that uniformly for \(|\eta|=1\),
\[
 \operatorname{Tr}U_\eta
       =a_N+\frac{1+\eta}{2}b_N+o(1).
 \tag{1}
\]
The two seam fixed points supply \(b_N\) to the unweighted
leading trace. The sharp phase allocates one half of it to each
side, so \([\eta]\operatorname{Tr}U_\eta=b_N/2+o(1)\).
A convention giving the entire seam to either aperture assigns
zero or \(b_N\) and is wrong for this quantum coefficient. Even assigning different
binary labels to the two seam fixed points cannot reproduce their
half sum: their Hessian parameters have distinct values
\(b_x/\pi^2=24306/125,24894/125\), hence \(A_1\ne A_3\) at fixed \(t>0\).
At \(\eta=-1\) the seam terms cancel at leading order; this
does not assert cancellation of the off-seam term or any
Heisenberg-time asymptotic.

## Exact aliases and phases

Write \(e(u)=\exp(2\pi i u)\), \(t=\tau/(2\pi)\), and
\(\hbar=(2\pi N)^{-1}\). Take representatives
\(q\in[-1/4,3/4)\) so \(q=0,1/2\) lie away from the external
representative boundary. The [exact four-image comb](fixed_power_plane_comb_flatness.md) gives
the physical diagonal
\[
  U_N(x,x)=\frac{\zeta_N e(1/8)}{2\sqrt N}
       \sum_{\ell=0}^3 B_\hbar(q,q+\ell)
                                  e(N F_t(q,q+\ell)).
\]
Here the finite-amplitude normalization is the maintained
one, \(B_\hbar=B_0+O(\hbar)\) with \(B_0=2\sqrt{F_{Qq}}\);
the phase correction uses the exact fixed-strength
Hamilton--Jacobi characteristic. The fixed points and the four local Hessians are recorded in [the exact model](fixed_model_symmetry_theorem.md). The bare diagonal plane
phase is
\[
   F_0(q,q+\ell)=-q^2/2-\ell q/2-3\ell^2/8 .
\]
The discrete stationary aliases solve
\(\frac{d}{dq}F_t(q,q+\ell)=s\), with \(s\) an integer.
The four half-lattice stationary pairs are the unchanged
critical fixed points of the exact kick, so their phase
values at the displayed fixed endpoints have exactly the
linear correction \(t g\):
\[
\begin{array}{c|c|c|c|c}
 q_\star &\ell&s&p_\star&F_0(q_\star,q_\star+\ell)-sq_\star\\\hline
 0&0&0&0&0\\
 1/2&1&-1&0&-1/4\\
 0&2&-1&1/2&-3/2\\
 1/2&3&-2&1/2&-13/4
\end{array}
\]
The critical value \(g\) is \(9/10\) at the two off-seam
points and \(-11/10\) at the two seam points. At the grid
\(e(N s q)=1\) exactly. No other stationary aliases are
present: the derivative is decreasing on the representative
interval, differs in \(C^1\) from its bare form by a tiny
fixed error, and has the unique listed alias in each image.

For completeness the Maslov/lattice phase can be pinned
without a limiting argument. At \(t=0,x=y=0\) the raw
\(M_{00}=1/\sqrt N\), while \(N\equiv1\bmod8\) gives
\(\sum_{\ell=0}^3e(-3N\ell^2/8)=2e(-3/8)\).
Thus the comb convention has \(\zeta_N=i\), with the
same global phase at fixed \(t\) by the exact kick
equivariance. At each displayed fixed point,
\(g''=\operatorname{diag}(b_x,0)\), and the kick
linearization is the vertical shear with derivative
\(t b_x\). The combined linearization has upper-right
entry \(-4\) and trace \(6-4t b_x\).
For a type-one phase this gives
\[
 F_{Qq}=1/4,\qquad
 \frac{d^2}{dq^2}\{F_t(q,q+\ell)-sq\}=-1+t b_x<0 .
\]
Hence the stationary Gaussian has phase \(e(-1/8)\)
for all four branches, canceling the plane prefactor
\(e(1/8)\), and the leading amplitude of each branch is
\(A_\ell=1/(2\sqrt{1-t b_x})>0\).
The two seam phases are equal (their bare difference
is the integer \(-3\)), while the off-seam bare phases
differ by \(-3/2\) and hence are opposite for odd \(N\).
In particular one can take
\[
 b_N=e(-11 Nt/10)(A_1+A_3),\qquad
 a_N=i e(9Nt/10)(A_0-A_2).
\]
The stationary estimates below need only that the
seam phases coincide and the two amplitudes are positive.

## Sharp boundary on the physical lattice

For \(Q=(0,3,5)\) the strip on the left of \(q=1/2\) is the
port strip 6 and the right wraps to hidden strip 0.
The reflected choice exchanges the two sides. The rounded
boundary differs from \(1/2\) by \(O(N^{-1})\);
\(N\) odd puts \(q=1/2\) between two grid coordinates.
The other two fixed points have \(q=0\) in the interior
of hidden strip 3 for either choice.
Changing the rounded boundary within \(O(N^{-1})\)
changes only \(O(1)\) diagonal samples, each
\(O(N^{-1/2})\).

Take a fixed smooth local representative cutoff near a
stationary \(q_\star\), then write
\(u=\sqrt N(q-q_\star)\). On \(|u|\le R\) the
appropriately normalized lattice sum is the Riemann sum
for the stationary Gaussian, with spacing \(N^{-1/2}\).
At the seam the port/hidden split is
\(u=O(N^{-1/2})\); each half thus tends to half of the same
even complex Gaussian integral. The discarded tail
\(R/\sqrt N<|q-q_\star|<\delta\) is \(O(R^{-1})\)
uniformly by the first-derivative lattice estimate:
the noninteger phase increment is bounded below by
a constant times \(|q-q_\star|\), has fixed monotone sign,
and its reciprocal has total variation \(O(\sqrt N/R)\).
Outside the two local neighborhoods, split into the
finitely many fixed strip/image intervals; Abel
summation with increments away from integers gives
\(o(1)\) after the \(N^{-1/2}\) amplitude. The same
bounds allow the constant weight \(\eta\) on the port
subinterval or weight one on the hidden subinterval.
This proves (1).

This is a fixed-time statement for the exact physical
quantization and exact sharp aperture. It diagnoses an
obstruction to importing a classical integer-count weight
into a sharp quantum trace formula. It does not show
that a similar seam contribution is dominant after summing
the Heisenberg-time primitive orbit family.
