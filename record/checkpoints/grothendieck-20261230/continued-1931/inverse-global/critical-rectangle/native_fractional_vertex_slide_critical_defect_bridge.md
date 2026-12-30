# Uniform basepoint fractional vertex-slide defect and its actual mixed tangent area

**Scoped exact companion to the critical rectangle SHA3cf06aea5f7548d4c585394ca63e1803512206caa964cdcb012a88c4b25c52ac and deck network SHA ffda6e7f1481a1ac5a69c5242a4b39876faffbfc700ffa59643df0fcd8f19283.** We identify precisely the local mismatch factor for a non-exact (fractional) center network vertex slide, and its change under a neighboring base center. At Planck scale the latter is the actual critical phase computed in the rectangle, uniformly over every lifted base. This does not identify a general distinct primitive W6 encounter with a specific such network or assert cancellation of its corrected seam amplitudes.

## 1. Exact local fractional mismatch factor

Use the actual scalar-free U_n(x), deck covariance and integer-length cocycle of the holonomy/deck sources. Assign real lifts x_v to vertices. Now allow an actual real mismatch R_e in the edge relation,
 x_w=L^ℓ_e x_v+z_e+R_e, z_e∈Z².
Define the edge's exact shifted-symbol transport T_e=G_(z_e)U^(ℓ_e)(x_v) in the common real parallel gauge. It ends at the indicated lift without the mismatch; the real gauge matrices still act on the same physical n-dimensional space. We make no assumption that this identifies an individual true orbit link with a different endpoint.

Slide one vertex v to L x_v. For an incoming edge e:u→v increase length by one and deck to L z_e, mismatch to L R_e. Exact (1) of the deck source gives
 T'_e=G_(L z_e)U^(ℓ_e+1)(x_u)=U_n(x_v−R_e)T_e.
For an outgoing f:v→w decrease its length by one (old length≥1), retain deck and mismatch, so T'_f=T_f U_n(x_v)* exactly. Consequently relative to the ideal shared-vertex gauge the exact incoming factor at the slid vertex is
 D_(x_v)(−R_e)=U_n(x_v−R_e)U_n(x_v)*,
and a closed chronological product crossing that vertex has the correction U_n(x_v)*D_(x_v)(−R_e)U_n(x_v) inserted between its old neighboring transports. If R_e=0 this reduces precisely to the exact deck slide. No local scalar has been thrown away.

For arbitrary real base x and displacements r,w define D_x(r)=U_n(x+r)U_n(x)*. Comparing the same relative mismatch at two nearby bases in the common output matrix gauge gives the exact difference-of-relative-transports product
 D_(x+w)(r)D_x(r)*=U_n(x+w+r)U_n(x+w)*U_n(x)U_n(x+r)*.   (1)
This is the critical rectangle plaquette, now directly arising in a fractional edge mismatch slide. Depending on the actual network contraction one must retain any adjacent output gauge conjugations as well; (1) identifies the factor itself, not arbitrary independently changed other endpoints. The exact cocycle relation D_(x+w)(r)D_x(w)=D_x(r+w) is a separate identity and must not be confused with (1), which need not equal identity.

## 2. Uniform all-base Planck estimate and tangent area

Let r=sqrt(n)v, w=sqrt(n)w0 with v,w0 in any fixed compact real set. The bare matrix cancels in (1). Its base kick symbol is exactly the original reflected g_* translated by xi=( (Lx)_1/n,−(Lx)_2/n ) in the physical torus, since the finite Fourier coefficient is multiplied by e((u(Lx)_1+l(Lx)_2)/n). All derivative constants in the critical Weyl proof are uniform under this translation, irrespective how large the real lift x is. The translated Hamiltonian flow is h_(tau,xi)(y)=h_tau(y+xi)−xi, and its derivative is Dh_tau(y+xi). Applying that proof verbatim to this translated finite symbol gives
 D_(x+sqrt(n)w0)(sqrt(n)v) D_x(sqrt(n)v)*
 =Op_n(exp(i Theta(Lv,Lw0; y+xi)))+O_op(n^-1/2),         (2)
uniform ALL real x and the indicated compact v,w0. Here Theta is the real bilinear phase of (13) of the critical source. There are no independent free phases and no varying time threshold.

For concreteness write a=Lv, b=Lw0, and let the reflected physical tangent displacement vectors be mathsf a=(a1,−a2), mathsf b=(b1,−b2), so the corresponding local physical offsets are epsilon mathsf a, epsilon mathsf b with epsilon=n^-1/2. For the physical symplectic area form omega(A,B)=det(A,B), the Hamiltonian vector field (with the stated 2pi normalization) of s_a(y)=−2pi(a2 q+a1 p) is mathsf a, and the field of s_a∘h_tau is Dh_tau(y)^-1 mathsf a by symplectic covariance. Since {s_b,s_a∘h_tau}/(4pi²)=omega(mathsf b,Dh_tau(y)^-1 mathsf a), the phase takes the direct tangent-area form
 Theta(a,b;y)=2pi[omega(mathsf b,mathsf a)−omega(mathsf b,Dh_tau(y)^-1 mathsf a)].       (3)
Thus the large separate first-order relative-shift phases cancel at this specific neighboring-base comparison, and the order-one residual is the difference of true tangent symplectic areas when only one side is pulled back. This is exactly n times the corresponding physical epsilon-scale area difference in the tangent approximation with the ordinary 2pi prequantum convention. There is no general reason for this difference to be zero; the explicit antisymmetric formula with 2−tr Dh_tau and the literal nonzero Hessian witness are in the critical source. If both sides are transported together by the same symplectic derivative, their common area is conserved, which is the different simultaneous-vertex slide case.

Any multiplication of (2) by fixed arbitrary surrounding unitary matrix words retains the same operator-norm error, irrespective their clock lengths. A finite number of such local comparisons can be inserted successively with the summed error by telescoping. This does not supply a uniform relative phase/amplitude approximation for an exponentially large family of primitive root weights, nor a bound for an unbounded number of arbitrary fractional corrections.

**Actual connection and limit.** Formula (1) is the exact changed-base factor naturally produced by the incoming fractional mismatch algebra, unlike a generic semiclassical rectangular ansatz. Formula (3) matches the local tangent symplectic area change that must be used in a one-link seam comparison; a proposed direct change of integration variables a→Dh_tau^-1 a has determinant one in full two-dimensional area, but on stable/unstable one-dimensional encounter leaves the actual induced Jacobian and corrected scalar amplitudes must also match. The direct corrected fractional leaf seam transport of coherent agent SHA502926ac4a2bf5e7a118f7b5110c15015d6f7b0a1d02939d9d58204cd6739714 retains those actual scalar/line transports and the primitive denominator; no equality of each literal raw W6 coefficient with either a quantum center network or an independent-area integral is assumed here. This source gives the actual local quantum mixed defect consistent with that geometry, not an exhaustive primitive near-encounter sum or J₂ cancellation.
