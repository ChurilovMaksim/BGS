# Finite sheet dominance for genuine Dirichlet arc channels of analytic kicked cats

**BGS-TRACE-506 (scoped).**

Take any integer \(T=\left(\begin{smallmatrix}a&b\\ c&d\end{smallmatrix}\right)\in
SL_2(\mathbb Z)\) with \(L=a+d>2\). Necessarily \(c\ne0\). Fix the
polarization in which momentum is the first Weyl coordinate. For every odd
\(N\) coprime to \(c\), let \(M_T\) be the finite quadratic cat kernel in
that polarization and let \(U_N(t)=e^{iNtA_N}M_T\), where \(A_N\) is the
Weyl quantization of a fixed real analytic torus symbol. For some
\(t_0>0\) depending on the symbol and \(T\), every fixed
\(|t|\le t_0\) has the following uniform bounds for
\(\ell\ge C_{T,g}\log(2N)\). Use the physical unwrapped arc channels
\(\mathcal H_\ell(r)\), defined below, and write
\(\Phi=\mathcal H_\ell(0)\), \(\mathcal D(X)=\operatorname{Tr}(X)I/N\).
There is a genuine unital channel \(\Theta\) such that
\[
   \|\Theta-\mathcal D\|_\diamond=O(e^{-\eta\ell}),\qquad
   0\le_{\rm CP}\Phi\le_{\rm CP}|c|\Theta
         \le_{\rm CP}(|c|+O(e^{-\eta'\ell}))\mathcal D .
\]
In particular when \(|c|=1\) the *full* unwrapped principal arc channel
is exponentially close to depolarization at a fixed kick. For general
\(c\), all individual \(\mathcal H_\ell(r)\) have normalized Choi operator
norm at most \((|c|+o(1))/N^2\). This gives a dimension-independent
absolute bound on each mixed shadow skeleton made of a fixed number of
long arcs. It does not sum the skeletons and does not prove a spectral
point-process law. Identification with the centered raw physical bins
incurs the separate exact-bin Ward alias error, exponentially small
in \(N\) on any fixed Heisenberg band \(\ell=O(N)\).

## 1. Quantization, local Ward equation and finite cyclic channels

Write \(e_N(s)=e^{2\pi i s/N}\), with ordinary integers in its arguments
unless explicitly indicated. Use the periodic modular Weyl convention
\((W_{k,z}h)(x)=e_N(k(x+\overline2 z))h(x+z)\), with
\(\overline2=2^{-1}\pmod N\). This convention differs from the ordinary
half-shift Weyl phase by \((-1)^{kz}\), so using it merely absorbs that
fixed sign into the coefficients of the symbol. In this convention
\[
   M_T(x,y)=N^{-1/2}e_N\big[(-a x^2+2xy-d y^2)/(2c)\big],
\]
where the displayed denominator is modular; its scalar phase is
irrelevant. Direct multiplication, using \(ad-bc=1\), proves
\(M_T W_v M_T^*=W_{Tv}\). This also fixes the sign convention for \(c\)
and is valid when \(c\) is negative. The commutator insertion magnitude
on an integer lift is at most \(2\pi |t|\,|\sigma(n,v)|\,|\widehat
g_n|\), with the Taylor denominator kept per edge: the exact sine
factor in modular convention differs only by a sign from
\(2N\sin(\pi\sigma(n,v)/N)\). Terms touching the scalar residue vanish.

For a doubled arc, put \(D_i=x_i-y_i\bmod N\). Its boundary differences
\(A=x_0-y_0\), \(B=x_\ell-y_\ell\) are the actual numerical
differences of the two representatives in \(\{0,\ldots,N-1\}\).
If the total adjoint insertion label at edge \(i\) is \((p_i,z_i)\),
the common shifts of interior positions by \(c\) times an arbitrary
residue assert exactly
\[
       L D_i-D_{i-1}-D_{i+1}=H_i\bmod N,\qquad
       H_i=c p_i-a z_i+z_{i+1}.
\]
This follows either from the native quadratic kernel or by eliminating
the first coordinate in successive Weyl flights. A term with a given
force history belongs to one exact modular force record. When
\(\gcd(c,N)=1\) all such shifts are available.

Set \(u_0=0,u_1=1,u_{j+1}=Lu_j-u_{j-1}\), and let \(G\) be the
positive Dirichlet inverse of \(LI-S-S^{-1}\). The unwrapped label is
the residual periodic point relative to the integer force \(H_i\)
and the real harmonic interpolation of \(A,B\). After subtracting
\((GH)_j+(u_{\ell-j}A+u_jB)/u_\ell\) from \(D_j\), divide by \(N\).
The resulting residual is a zero-boundary homogeneous solution on
the real circle, with possible first values in
\(u_\ell^{-1}\mathbb Z/\mathbb Z\). Its character group is
\(\mathbb Z/u_\ell\); this is not the kernel on the original mod-\(N\)
grid, and some labels may have no finite path. In particular the unwrapped principal label
selects exactly those histories with an integer solution \(D\) to
the unwrapped Dirichlet equation with specified end differences,
congruent to the finite differences.

For the character indexed by \(q\), set
\(\theta_i=q u_{\ell-i}/u_\ell\), \(\theta_0=\theta_\ell=0\).
The associated factor is
\[
       e_N(qD_1-\theta_1 A-\theta_{\ell-1} B-\textstyle\sum_i\theta_i H_i).
\]
Its linear terms are realized by real diagonal endpoint phases, the
interior diagonal multiplier on site \(1\), and real translations
of each kick symbol by
\((-c\theta_j,a\theta_j-\theta_{j-1})/N\). Thus the Fourier-character
operator is the adjoint of one actual unitary, and
\(\mathcal H_\ell(r)\) is its inverse finite Fourier coefficient.
Changing \(q\) by \(u_\ell\) leaves every allowed factor unchanged
by the modular force equations. This is the general form of the
finite Dirichlet arc-echo construction.

## 2. Register characters are additional real kick translations

Given a principal history, let \(C_i=-D_i\),
\[
 K_i=(-D_{i+1}+dD_i-z_{i+1})/c\quad(0\le i<\ell)
\]
and obtain \(K_\ell\) from the last flight. Then
\((K_{i+1},C_{i+1})=T(K_i,C_i)+(p_{i+1},z_{i+1})\) follows exactly
from the force equation. The \(K_i\) lie in \(c^{-1}\mathbb Z\).
The register \(\alpha_i=cK_i\bmod |c|\) evolves as
\(\alpha_{i+1}=a\alpha_i\bmod |c|\). It is identically zero precisely
for the exact integer Weyl lifts.

Put \(\beta_i=u_{\ell-i}/u_\ell\) for \(1\le i<\ell\) and
\(\beta_0=\beta_\ell=0\). The entrance register is the integer
\[
  \alpha_0=(d-\beta_1)A-B/u_\ell-\textstyle\sum_i\beta_i H_i-z_1
                 \pmod {|c|}.
\]
Multiplying the principal histories by \(e^{2\pi i s\alpha_0/|c|}\)
amounts to separable real diagonal factors at both endpoints and
a further shift of each kick symbol by
\(s(-c\beta_j,a\beta_j-\beta_{j-1}-\mathbf1_{j=1})/|c|\).
Thus every \(\Psi_s\), obtained by this character multiplication
within the principal channel, is itself an average of actual unitary
adjoint channels. \(\Psi_0=\Phi\) and
\(\Theta=|c|^{-1}\sum_{s=0}^{|c|-1}\Psi_s\) is exactly the zero-register
selector. Therefore \(\Phi\le_{\rm CP}|c|\Theta\).
The nonzero register pieces individually need not be positive.

## 3. Integer channels at and beyond Heisenberg clocks: exponential-weight caps

In this preliminary proof assume \(\ell\ge N\). Section 4 removes
that lower Heisenberg ratio on the clock.

Let \(r(n)=\|n\|_\infty\). Choose real eigen-coordinates \(u,s\) for
\(T\), expanding by \(\lambda>1\) and contracting by \(\lambda^{-1}\).
There exist \(a_0>0\) and a small \(h_0>0\) such that for
\(w(v)=\exp(h_0(|s(v)|-|u(v)|))\),
\[
       w(Tv)/w(v)\le e^{-a_0 r(v)}.
\]
We give the analytic-symbol variant of the weighted insertion estimate.
A shift \(n\) changes log weight by at most \(C h_0 r(n)\).
In any ordered list \(n_1,\ldots,n_j\) with sum of sizes \(S\), each
symplectic insertion factor is bounded by
\(C\,r(n_i)(r(Tv)+S)\). For sufficiently small fixed \(\beta>0\),
\[
   (r(Tv)+S)^j/j!\le \beta^{-j}e^{\beta(r(Tv)+S)} .
\]
First take \(h_0\) small enough for its shift rate to lie inside the
analytic Fourier radius. Then choose \(\beta\) inside the remaining
radius and so small that \(\beta r(Tv)\le a_0 r(v)/4\).
The absolute weighted cost of a physical kick is therefore bounded
by \(e^{\beta r(Tv)}\sum_{j\ge0}q^j\), with
\(q=(C|t|/\beta)\sum_n r(n)|\widehat g_n|e^{(\beta+C h_0)r(n)}\).
For \(|t|\le t_0\) small enough, \((1-q)^{-1}\le e^{a_0/4}\).
Thus each nonzero integer lift contracts in weighted column sum
by \(e^{-a_0r(v)/2}\). The initial stronger summable factor bounds
the trace norm of any core block once both terminal weights are
bounded. The estimates use absolute insertion terms before any
cancellation in the core.

The exact lifted finite-sine kick on \(\ell^2(\mathbb Z^2)\) is
unitary: its bounded commutator generator is skew adjoint by the
reversal \(n\mapsto-n\) and the reality of the symbol. The cat
flight is an integer permutation. The same holds for all finite
real symbol translations in the character channels. Truncate
each edge at cumulative insertion size \(\sum_i r(n_i)\le J\)
with \(J=\lceil\epsilon\ell\rceil\). For any fixed sufficiently
small Fourier radius \(h>0\), the operator-norm error is at most
\[
   \exp[-hJ+2N|t|\textstyle\sum_n|\widehat g_n|e^{h r(n)}].
\]
This is the positive series obtained by inserting \(e^{hS-hJ}\)
on its discarded part. The finite character twists share this
bound uniformly. Choosing \(t_0\) small after \(\epsilon\), the
total channel error from all the edges is exponentially small,
both for each \(\Psi_s\) and for the averaged integer sector.
There is no need to sum the tails over possibly infinite
integer endpoints of untruncated paths.

For retained integer lifts, the two position boundaries satisfy
\(|D_0|,|D_\ell|<N\), and the force is uniformly \(O_T(J)\).
The Dirichlet Green bound implies
\[
   |D_i|\le C_T(J+N\lambda^{-i}+N\lambda^{i-\ell}).
\]
The displayed incidence formula then bounds \(K_i\) the same way
up to a fixed factor. Beyond caps of \(C_T\log(2N)\) clocks at both
ends, every carrier lies in a fixed radius \(C_T(J+1)\); insert
orthogonal projections onto that finite box at the two core ends.
The endpoint Weyl plane waves have support size \(O_T(N+J)\) by the
same integer incidence at the original endpoints. Their
\(\ell^2\) norms, including the usual \(N^{-1/2}\) normalizations,
cost only polynomial factors. This describes exactly all retained
zero-register terms: the chosen endpoint \(C\) labels are fixed,
and any integer lifted path joining them has the unique prescribed
Dirichlet difference word. The two caps have bounded operator norms
by the unitary truncation estimate. On the non-scalar part the core
operator has trace norm at most
\(C\exp(C'J-\eta_0(\ell-O_T(\log N)))\) by the weighted entry sum;
take \(\epsilon\) sufficiently small. The scalar carrier \((0,0)\)
remains one exactly and contributes the depolarizing kernel. There
are no other scalar lifts between these boundaries: integer carriers
in \(N\mathbb Z^2\) stay there by the pure bare flight with no
nonzero commutator insertion. The boundary bounds then force
\(A=B=0\), and the bare second-coordinate relation
\(c u_\ell K_0=0\) forces \(K_0=0\).
Thus every matrix entry of the remainder decays exponentially.
The finite dimension conversion to diamond norm costs only a
polynomial in \(N\), absorbed by the exponent.

The normalized Choi matrix of depolarization is \(I/N^2\);
hence the exponentially small Choi perturbation proves the
claimed CP order. For any label \(r\), its Choi form is an inverse
finite Fourier average of rank-one positive matrices with scalar
coefficients of modulus one. Cauchy--Schwarz on the coefficient
sum gives \(\|J_r\|\le\|J_0\|\). For \(e\) long arcs sew tensor
products of these Choi matrices against the two permutation
contraction vectors, each of norm \(N^{e/2}\). The normalization
costs \(N^e\), giving the bound \((|c|+o(1))^e\) on the single
mixed skeleton. Its unrestricted sum is a different problem.


## 4. General logarithmic clocks: a polynomially weighted block contraction

The open integer-sector comparison in §3 can be strengthened, without
an \(N\)-dependent smallness condition on the kick. Here are details
for arbitrary \(T\) and an analytic symbol; the polynomial-cone proof
does not require a finite list of Fourier modes.

In eigen-coordinates set \(r(v)=\max(|u(v)|,|s(v)|)\).
Changing from the sup norm in integer coordinates to this norm
only introduces fixed \(T\)-dependent equivalence constants in
all Fourier moments and tail exponents. Since the
integer lattice has \(r\)-minimum \(r_*>0\) off zero, choose
\(k(v)=\lfloor\log_B(r(v)/r_*)\rfloor\ge0\), with \(1<B<\lambda\).
Call the point stable if \(|s|\ge |u|\), unstable otherwise.
Assign the positive weight
\(Q(v)=B^{p(k(v)+1)}\) on the stable blocks and
\(Q(v)=B^{-p(k(v)+1)}\) on the unstable blocks. Both \(Q\) and
its inverse have at most polynomial growth in \(r(v)\).

For a sufficiently small fixed \(\delta>0\), a step
\(v'=Tv+n\) with \(r(n)\le\delta r(v)\) has these properties:
stable to stable gives \(r(v')\le(\lambda^{-1}+\delta)r(v)<r(v)/B\);
unstable to unstable gives \(r(v')\ge(\lambda-\delta)r(v)>B r(v)\);
unstable to stable is impossible;
and in all cases
\((\lambda^{-1}-\delta)r(v)\le r(v')\le(\lambda+\delta)r(v)\).
The last bounds use the largest component of \(Tv\), not the
potentially cancelled smaller one. Admit the entire pairs of
stable/unstable size blocks with these finite offset possibilities,
whether or not each of their entries is near. Each block row or
column has only \(C_{T,B}\) admitted partners, and its weight ratio
is at most \(B^{-p}\) for every admitted pair. Exact lifted kicks
are unitaries, and the total-insertion-size cutoff has operator
norm at most \(1+\varepsilon_{\rm tail}\). Therefore each
admitted block has that same unweighted norm. The block Schur
test bounds the weighted norm of their union by
\(C_{T,B}B^{-p}(1+\varepsilon_{\rm tail})\), chosen below \(1/4\)
by fixing \(p\) first. There is no use of unitarity for an
entrywise near mask.

For disallowed entries the total insertion magnitude \(S\)
satisfies \(S\ge r(v'-Tv)>\delta r(v)\); also
\(S\ge c_{T,\delta}r(v')\) by the upper triangle bound. Each
weight ratio is bounded by
\(C(1+r(v))^{2p}(1+S)^p\), or the same expression with \(v'\):
apply the triangle bounds to the other endpoint. The analytic
ordered-list estimate used in §3, but now applied with an
additional factor \(e^{hS}\), excluding the zero insertion
list, gives a column bound
\[
  \sum_{\text{nonempty lists from }v}|\mathrm{amplitude}|e^{hS}
       \le C_{T,g,h,\beta}|t|e^{\beta r(v)}.
\]
Indeed the proof in §3 simply replaces
\(e^{C h_0 r(n)}\) there by \(e^{h r(n)}\);
the geometric series starts at \(j=1\). Choose \(h>0\) inside
the analytic Fourier radius and then \(\beta>0\) sufficiently
small. The polynomial \(S\)-factor consumes only a portion of
this exponential moment. A second portion leaves
\(e^{-c' r(v)}\) on all disallowed entries, dominating the factor
\(e^{\beta r(v)}(1+r(v))^{2p}\) in each column. The row estimate
is the same using the adjoint kick followed by \(T^{-1}\), with
\(v'\) as its kick argument and the same reserve
\(S\ge c_{T,\delta}r(v')\). The weighted row and column sums are
therefore at most \(C_{T,g,p}|t|\); decreasing \(t_0\) makes their
Schur bound at most \(1/4\). These estimates also hold for the
total-size-truncated kick, since deleting ordered lists cannot
increase the absolute estimates used on the far blocks and the
admitted blocks remain uniformly bounded by truncation of the
unitary.

Consequently the weighted \(\ell^2\) norm of an integer lifted
step on the non-scalar part is at most \(1/2\), uniformly in \(N\).
Choose now \(J=\lceil C(|t|N+\ell+\log(2N))\rceil\) in the kick
truncation; the finite translated-character channels give total
tail \(O(e^{-c\ell}(2N)^{-D})\) with fixed \(D>0\) as large as
needed. The forced integer Dirichlet bound gives
\(|D_i|+|K_i|\le C_T(N+J)\) across the entire arc. Compress every
step to this box, undo \(Q\) at the endpoints only, and use the
\(2^{-\ell}\) contraction. The endpoint Weyl vectors and the
conversion to diamond norm cost only a fixed power of
\(1+N+\ell\). Thus
\[
   \|\Theta-\mathcal D\|_\diamond
     \le C(1+N+\ell)^K e^{-c\ell},
\]
which is exponentially small for \(\ell\ge C'\log(2N)\) after
enlarging \(C'\). The leading claim and the same all-skeleton
Choi consequences follow. This proof generalizes the dyadic
idea in the native [logarithmic blank-winding estimate](physical_logarithmic_blank_winding_suppression_2026-12-04.md)
without identifying position-sector probabilities with periodic
Weyl deck sums.

## 5. Information bound for the principal selector

For any ancillary reference \(R\) and joint input state, let
\(\omega_{RB}=(\operatorname{Id}\otimes\Phi)(\rho_{RA})\).
Complete positivity of the domination implies the operator inequality
\[
  \omega_{RB}\le (|c|+o(1))\,\rho_R\otimes I/N .
\]
By operator monotonicity of the logarithm on the support of the
right-hand side,
\(D(\omega_{RB}\Vert\rho_R\otimes I/N)\le\log(|c|+o(1))\).
Since this relative entropy is
\(I(R:B)_\omega+D(\omega_B\Vert I/N)\), the transmitted mutual
information with an arbitrary reference is at most \(\log_2|c|+o(1)\)
bits. This is a property of the exact principal channel, not of the
full original unitary spectral operator. For \(|c|>1\) neither a
positive lower bound nor attainability of the information bound
is asserted.

## 6. Safe momentum bands for diagonal inputs

In any fixed polynomial clock band \(C_D\log(2N)\le \ell\le N^M\),
use a total-insertion-size cutoff
\(J\le C_{D,M}(|t|N+\log(2N))\) with tail as small a power of
\(N^{-1}\) as desired. For a diagonal input, \(A=0\), the exact
principal shooting formula gives
\[
  |D_1|\le N/u_\ell+C_TJ,\qquad
  |K_0|\le C_T(J+N/u_\ell).
\]
In each nonzero sheet the actual modular momentum \(k\) satisfies
\(k=K_0+N j/c\bmod N\) for some nonzero \(j\bmod |c|\).
Thus every truncated contribution to the principal channel on
\(W_{k,0}\), outside the bands of radius \(C_T(J+N/u_\ell)\)
around those \(|c|-1\) equally spaced carriers, comes from the
integer sheet. This is an equality of full output matrices,
not merely for their diagonal parts. Finite exact Fourier
orthogonality at the input enforces the carrier value.
The uniform cutoff error and the integer-sheet estimate
therefore erase those safe diagonal Fourier modes to any
specified polynomial accuracy when \(C_D\) is large enough.
For a completely bounded statement on their span, the
Hilbert--Schmidt projection onto the safe span has diamond
norm at most \(N\), by summing the \(N\) rank-one Weyl
coefficient projections, and the same conclusion follows
after increasing the error exponent. This projection need
not itself be positive.

## 7. Optimize the polarization by an arithmetic invariant

An integral symplectic change of polarization can improve the
sheet factor without changing the finite physical spectrum.
For primitive \(v\in\mathbb Z^2\), complete \(v\) to the first
column of \(P\in SL_2(\mathbb Z)\). The lower-left entry of
\(P^{-1}TP\) is
\[
  \det(v,Tv)=c x^2+(d-a)xy-b y^2,\qquad v=(x,y).
\]
It cannot vanish: an integral cat with a rational eigenline
would have a rational eigenvalue, hence an integer unit, which
is impossible for trace greater than two. The smallest
positive absolute value attained on primitive vectors
therefore gives a well-defined polarization bound. The
discriminant of this indefinite integer form is
\((a+d)^2-4\). On grids coprime to the selected value, and for
a sufficiently small fixed kick in that polarization, the
previous result applies with this smaller sheet factor.

The conjugacy is exact in finite dimension: the substitution
\(W_n\mapsto W_{Pn}\) preserves the modular Weyl multiplication
and adjoint, and hence is an inner automorphism of the finite
matrix algebra. It conjugates the cat flight up to an
irrelevant scalar and transforms the analytic symbol by the
linear replacement of its Fourier labels. The resulting
Dirichlet partition is a different physical polarization, not
an identification of its individual labels with the old
ones. For the native \(T\equiv I\bmod2\), every such determinant
is even. Taking \(v=(0,1)\) gives absolute value two, so two is
optimal among integral polarizations for that cat; the native
position construction itself has four sheets.
