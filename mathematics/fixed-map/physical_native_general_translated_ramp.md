# Generality boundary: fixed linear part and a small finite Fourier kick

**BGS-TRACE-697.**
Generality of the translated-ramp proof. All constants
here may depend on the fixed data; there is no assertion of a
uniform perturbation radius as the linear part, generator support
or desired lag fraction varies.

## U1. Statement

Let \(L=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)
\in SL_2(\mathbb Z)\), \(L\equiv I\bmod 2\), \(t=a+d>2\).
Let \(\lambda>1\) be its expanding eigenvalue, \(T=L^{-t}\)
(the superscript denotes inverse transpose), and
\(g=\sum g_n e(n\cdot z)\) any fixed real trigonometric polynomial.
Use the ordinary Weyls of the adjacent proof,
\(U=e^{iN\tau\sum g_nW_n}M_L\) where \(M_L\) is the periodic
metaplectic quantization of L up to an overall unit scalar. Take
odd N, fixed \(0<a_0\le b_0<\infty\), \(a_0N\le k\le b_0N\),
and \(0<\gamma_0\le\gamma_1<1/2\), \(\gamma_0 k\le H\le\gamma_1 k\).
Use the exact one-insertion winding coefficients of this map.
In (R1)–(R8) take \(u,s\) to be expanding and contracting linear
coordinates for T normalized so
\(r(v)=\max(|u(v)|,|s(v)|)\le1\) on the centered unit square.
Keep the strip bounds \(4,4\lambda^j\) in these coordinates.

There exists \(\tau_0>0\) such that at every fixed real
\(|\tau|<\tau_0\) the following hold, including \(\tau=0\).
Use the ordered pair families and the operator convention of
(G1)–(G5). On the full traceless normalized Hilbert–Schmidt space,
\[
 \begin{split}
 \mathcal M(\mathcal R_k(H)\cup\mathcal O)
          &=\sum_{|j|\le H} V^j+O_{\rm op}(e^{-c'k}),\\
 \mathcal M(\mathcal R_k(H))
          &=\sum_{1\le |j|\le H} V^j+O_{\rm op}(\log N),
 \qquad V=\operatorname{Ad}_U|_{\mathscr H_0}.                          \tag{U1}
 \end{split}
\]
The directed, single-lag formula (G4) also holds when
\(\gamma_0 k\le j\le\gamma_1 k\). Thus for \(A=\Pi U^*\)
the once-counted distinct-primitive family gives
\(2H(1-|z_1|^2)+O(\log N)\) before normalizing, and (R2) follows
on the same adjacently shifted band with \(H=\lfloor\gamma k\rfloor\)
and a band range containing it (for \(H=\lfloor\gamma k\rfloor\) take the fixed lower cutoff slightly below \(\gamma\)). The selected contribution does
not imply the CUE band; the bare case itself is included.

Subtracting the first line from the **unrestricted** product gives
the corresponding full-minus-selected identity of (G1), with
imprimitive mixed shores left in the complement. This note does
not invoke a generalization of the separate signed (W17) theorem
needed to remove those mixed shores from the complement.
In particular no generic pressure gap, Wiener coding or
nonarithmeticity is hypothesized in (U1).

## U2. Why the actual displaced amplitude bound is available

The needed analytic input is just this estimate, for every
\(\epsilon>0\) after decreasing the fixed kick threshold:
\[
           \sup_{n,X}|\beta^n_{k,X}|
                       \le C_\epsilon\lambda^{-k/2}e^{\epsilon k}.
                                                                    \tag{U2}
\]
It is automatic here. We give the changes from the plane proofs
[OT](../spectral_research/proofs/research_continuation_2026_10_20/odd_trace_and_algebraic_rigidity.md),
[EA](../spectral_research/proofs/research_continuation_2026_10_20/exact_amplitude.md)
and [GC](../spectral_research/proofs/research_continuation_2026_10_20/gaussian_cocycle_and_modulus.md).
In particular no estimate on a growing number of stationary points
is assumed.

Since \(b=0\) is impossible for this integral hyperbolic matrix, the
plane kernel is a phase scalar times
\[
   (2\pi |b|h)^{-1/2}e^{iF_0(Q,q)/h},\qquad
   F_0(Q,q)=\frac{dQ^2-2Qq+a q^2}{2b},\qquad h=(2\pi N)^{-1}.
\]
It is unitary by Fourier inversion. Its identities
\(p=-\partial_q F_0,\ P=\partial_Q F_0\) give \((Q,P)=L(q,p)\);
direct substitution gives the covariance of physical translations
and hence \(E_v\mapsto E_{Tv}\) on integer Weyl generators.
Since \(L\equiv I\bmod2\), the OT lattice signs are preserved.
The character comb \(\Theta_\theta\) and its normalized coherent
frame do not depend on L, and the step goes to the character
\(L^{-t}\theta\). Thus the fixed-plane unfolding in (B4) gives
exactly the same winding and product conventions. More explicitly
the character-weighted periodization form is
\(\sum_n e(-\theta\cdot n)\langle f,R_n g'\rangle\);
the winding term \(R_{-n}\) has multiplier \(e(\theta\cdot n)\).
Covariance and unitarity preserve this form between the two
fibres, and local bumps give surjectivity. Any scalar convention
for the prescribed zero-fibre \(M_L\) is absorbed into the one
plane step. The ordinary Weyls span the matrix algebra, so two
implementers of this same covariance differ only by a scalar.

The coherent unfolding of OT §§6–8 uses a translated metaplectic
word with linear matrix \(L^k\), for which \(L^k-I\) is invertible:
the coherent diagonal is a Gaussian in the displacement from
its unique lifted center. Its whole-plane absolute integral and
its integer sum on one cell are bounded independently of that
center at fixed N,k, by translation and the invertible linear
change of variables. Each kick has an absolutely summable power
series at fixed N. In the corresponding Abel word integral (OT 8.5)
the Hessian of the k position variables is
\((t I-R-R^{-1})/b\) for the cyclic shift R, including \(k=1,2\).
It is definite, and the damped Gaussian bound is independent of
the linear term of any word. Hence the same absolute interchange
and Abel limit hold. One Weyl insertion is just another translation.
The sectors are indexed by \(\mathbb Z^2/(L^k-I)\mathbb Z^2\),
identified with \({\rm Fix}(L^k)\); the reindexing proof uses only
the covariance above.

At the fixed short time \(\tau/(2\pi)\), EA yields on a fixed
strip a phase \(F=F_0+G\) real on real arguments and exact
amplitude \(B_h\), with
\[
                 \|G\|+\|B_h-1\|\le C|\tau| .
\]
To see uniformity for the new data, choose a positive spatial strip
small enough that the imaginary parts of \(Q\) and the affine
\((dQ-q)/b\) lie strictly inside a fixed phase-space strip where
g and its first two derivatives are bounded. The small-time
characteristic displacement and derivative error are \(O(|\tau|)\)
there. The initial-position inversion is a contraction on a
slightly smaller strip and integration at fixed endpoints gives
\(\|G\|=O(|\tau|)\). Reserve a further fixed strip gap for two
phase derivatives. In EA (7) the affine term is now
\(2\pi(k' Q+l(dQ-q)/b)\) for generator frequency \((k',l)\),
and the real coefficient of h is
\(2\pi^2(k'l+d l^2/b)\). All horizontal translations are real.
Hence the two removable differences (EA 9–13) bound the
transformed amplitude generator by \(C/\Delta\) between nested
amplitude strips at distance \(\Delta\). On a fixed total gap D
the ordered terms are bounded by \((Ce|\tau|/(2\pi D))^j\).
The convergent series, by bounded-operator uniqueness on the real
line at fixed h, gives the stated exact kernel. Cauchy on smaller
strips controls all required fixed derivatives.
An inserted \(W_n\) to the right of that step simply replaces its
phase and amplitude by
\[
 F(Q,q-n_2/N)+(n_1/N)(q-n_2/(2N)),\qquad B_h(Q,q-n_2/N).
\]
Thus all Hessian and amplitude estimates persist uniformly.

The full real action at each winding has Hessian a small
perturbation of the definite cyclic Hessian above, independently
of the length, because each variable occurs on only two edges.
It is coercive up to sign and has a unique critical point.
At these positions remove each edge's constant and linear jets.
As in GC, the linear terms cancel with the winding boundary
correction. It is essential not to assume definiteness of an
individual original edge. Instead add to every **centered**
edge phase
\[
                  (a-d)(z'^2-z^2)/(4b).
\]
These terms telescope exactly because the transverse variables
are cyclic. The common quadratic is now
\([t(z'^2+z^2)-4z'z]/(4b)\). The remainder vanishes to second
order and has Hessian \(O(|\tau|)\).

Use a smooth odd nondecreasing saturation \(\psi\) as in GC,
one-to-one linear near zero with slope one, constant on distant
tails, within the reserved strip. Use the contour
\(z=u+i\,\operatorname{sgn}(b)\psi(u)\) and similarly for \(z'\).
Writing \(D_*=u\psi(u)+u'\psi(u')\), the real part of i times
the symmetrized quadratic is at most
\(-(t-2)D_* /(2|b|)\), since
\(|u||\psi(u')|+|u'||\psi(u)|\le D_*\).
For the remainder, integrate its gradient vertically from the
real point; the gradient bound from the vanishing first jet and
bounded Hessian gives an error \(\le C|\tau|D_*\), by the same
inequality. This is absorbed by reducing \(|\tau|\).
As in GC the simultaneous contour deformation is first performed
with Gaussian regularization at fixed k,N. On bounded imaginary
shifts the linear-in-real-part exponential growth is absorbed by
the regulator; on the final contour the coercive bound permits
removal of the regulator. This works also after translating the
real critical point.

Scale \(u=\sqrt h\,y\) on each edge. Up to a constant unit scalar,
the bare straight part of the resulting operator has kernel
\[
   K_G(y',y)=(\pi|b|)^{-1/2}
     \exp\left[-\frac{t}{2|b|}(y'^2+y^2)+\frac{2y'y}{|b|}\right].
\]
Its operator norm is exactly \(\lambda^{-1/2}\): the positive
test \(e^{-\nu y^2}\), \(\nu=\sqrt{t^2-4}/(2|b|)\), is an
eigenfunction with that eigenvalue by completion of the square,
and the weighted Schur bound for the symmetric positive kernel
gives the reverse inequality. The actual kernels have bounded
Hilbert–Schmidt norm and differ from this one, up to the same
scalar, by \(O(|\tau|+e^{-c/h})\) in Hilbert–Schmidt norm.
On the linear contour core the phase remainder divided by h is
bounded by \(C|\tau|(y^2+y'^2)\), and comparison along its real
interpolation uses the common Gaussian majorant. Off the core
the coercive bound in \(D_*/h\) gives the exponentially small
integrated tails, with the saturation Jacobian bounded.
The cyclic integral at \(k\ge2\) is the trace of the product:
two Hilbert–Schmidt norms and the other operator norms yield (U2)
for all sufficiently large N after choosing \(|\tau|\) small.
For k one the same bound up to a constant follows directly from
the one-variable integral. This is a proof of (U2) for the stated
class, not an assumed contour hypothesis. In particular
\(|z_1|=O(1/N)\) since there are only \(|\det(L-I)|\) sectors.

## U3. Transfer estimates with adjustable constants

For every nonzero integral v, \(|u(v)s(v)|\ge c_L>0\).
Indeed \(\det(v,Tv)\) is a fixed nonzero constant times \(u(v)s(v)\);
it is a nonzero integer since a hyperbolic unimodular integer matrix
has no rational eigenline. This proves precisely the thin-strip
spacing used in R5, with a different constant.

Let \(M\ge1\) bound the generator shifts in r, and W bound
\(2\pi\sum_n|g_n||\sigma(n,v)|/r(v)\) over nonzero v.
For \(h_A(v)=\exp(A(|s(v)|-|u(v)|))\), a bare flight loses at
least \(A(1-\lambda^{-1})r(v)\) in logarithmic weight. Each
insertion costs at most \(e^{2AM}\) in weight. The actual sine
generator at a current frequency y has total absolute magnitude
at most \(W r(y)\); hence the sum of weighted absolute ordered
kick terms following the flight is bounded by
\[
   \sum_{j\ge0}\frac{(W|\tau|e^{2AM})^j}{j!}
       \prod_{i=0}^{j-1}(\lambda r(v)+iM)
       =(1-MW|\tau|e^{2AM})^{-\lambda r(v)/M}.
\]
Choose any \(P>4+2\log\lambda\), then A large and \(|\tau|\)
small so the total weighted absolute column from every nonzero
integer v is at most \(e^{-P-r(v)}\); here
\(\inf_{v\ne0}r(v)>0\). Nonzero multiples of N have only the
bare flight, and no nonzero ordered flight can reach integer zero.
The bound survives any truncation dropping whole words.

These choices do not require a fixed numerical threshold such
as \(10^{-80}\). The following order of parameters makes all
long-segment estimates simultaneous. With
\(C_L=M/(1-\lambda^{-1})\) choose \(\delta>0\) so small that
\[
    2A C_L\delta < P\min(1/8,\gamma_0/2),
                        \qquad C_L\delta b_0<1/2 .
\]
At degree \(D=\lceil\delta k\rceil\), or any \(D'\ge D\),
the uniform operator tail is \(\le2e^{-E(D'+1)}\) for any
preassigned E after another decrease of \(|\tau|\):
use the absolute row and column bound \(2N\sum|g_n|\)
and \(N/(D'+1)\le1/(a_0\delta)\). Choose
\(E\delta>2+2\log\lambda\).
The finite transfer and adjoint have the same bounds.

In (R4), replace \(11D'\) by \(C_LD'\) and \(4N\) by \(C N\)
for the two impulses. The near set \(r(v-b_w)\le C' k\)
has \(O(k^2)\) points; for the rest use
\(D'=\lfloor r(v-b_w)/(2C_L)\rfloor\).
Choose \(C'\) large enough for \(D'\ge D\), impossibility of
(R4) at that degree and exponential summability of the far tail
after all \(O(\lambda^{k/2})\) offsets. At the two cap dates
\(j+\lceil2\log_\lambda k\rceil\) and \(k-\lceil2\log_\lambda k\rceil\)
the radii are at most \(C_LD+1\), since the deterministic impulses
and the homogeneous offset have size \(O(N/k^2)\) there.
For the long nonzero segment the supporting trace norm is bounded
by
\[
        C\exp[-P(k-j-O(\log k))+2A(C_LD+1)] .
\]
It still decays exponentially after the indicated offset count.
The two backward-support bounds of R4 use now
\(M D/(\lambda-1)\) and \(M D/(1-\lambda^{-1})\); the choice of
\(\delta\) makes the strip width 4 ample. Thus the short fold is
the finite adjoint power with exactly the same ordinary signs as
(R5)–(R6). At lag zero and w zero the two jumps are at the seam;
the same cap argument applies and the integer zero segment gives
the identity matrix on insertion labels.

For \(w=0\) and \(1\le j\le k/2\) the same reasoning gives the
full lag matrix \(K_j=P_N Q^{-j}P_N+O_{\rm op}(e^{-c'k})\)
in the sesquilinear insertion convention. Indeed the remaining
long nonzero segment was just estimated and (R5) at zero offset
is the short compression. For \(\gamma_0k\le j\le k/2\) this
compression is exponentially small by the same degree-D cut:
between two bounded endpoints its middle radii are bounded by
\(C_LD+1\) after \(\lceil2\log_\lambda k\rceil\) steps from
both ends. The exponent is
\(-P(j-O(\log k))+2A(C_LD+1)\), strictly negative at linear scale.
Negative lags use adjoints.

For the \(O(\log N)\) bound on the sum of the short lag norms one
may repeat (B9) with an input-dependent truncation. Here are the
parameter details. Choose \(\eta>0\) small enough that
\(\kappa=\max(\lambda^{-1}+\eta,(\lambda-\eta)^{-1})<1\).
Set \(J_N=\lceil\log N\rceil\), and at input v retain degree
\(\lfloor(\eta r(v)+J_N)/M\rfloor\).
The discarded jth order is bounded by
\((C|\tau|(1+r(v)/j))^j\) from the same product estimate and
the factorial bound; \(r(v)/j<M/\eta\) for discarded orders.
Hence the discarded column has \(\ell^1\) norm at most
\(C e^{-10(J_N+\eta r(v))}\) after decreasing \(|\tau|\).
Summing squares over columns gives operator error \(O(N^{-10})\)
and \(O(N^{-9})\) for all powers through k. Every retained path
with centered endpoints obeys at interior dates
\[
 r_i\le\kappa\max(r_{i-1},r_{i+1})+C J_N,\qquad
 r_i\le C'J_N+N\rho^{\min(i,j-i)}\quad(\kappa<\rho<1).
\]
Use the larger stable or unstable coordinate as in (B10) and the
second displayed majorant as a supersolution. After \(C''\log N\)
steps from each endpoint, the weighted bound costs \(e^{O(J_N)}\)
at the two caps, so \(\|P_N Q^{\pm j}P_N\|\le C N^{-3}\) once
\(j\ge C'''\log N\) with a sufficiently large fixed constant.
The remaining powers have norm at most one. This proves
\(\sum_{j<k}\|K_j\|=O(\log N)\).

## U4. Passing to the actual sets

Choose \(\epsilon\) in (U2) so that
\(2\epsilon<(1/2-\gamma_1)\log\lambda\). For a unit insertion,
\(|\alpha_A(X)|\le C N\lambda^{-k/2}e^{\epsilon k}\) by
\(\|a\|_1\le N\). The arithmetic of R5 used only the spacing above,
the isomorphism \(J(L^k-I)=(T^k-I)J\), the estimate
\(|{\rm Fix}(L^d)|<\lambda^d\), and unimodularity.
Thus duplicate and imprimitive assignments **inside the selected
strips** and collisions with other same-orbit dates cost
\(O(e^{-c'k})\) in bilinear norm. The sum over all imprimitive
rotations has the same absolute bound by (U2).
The R6 fold and the lag-zero, middle-lag and short-lag bounds of
U3 now give (U1) exactly as in (G2). This proves the claimed
selected-family generalization for both signs of b.
It does not use or imply the generic full signed form factor.
