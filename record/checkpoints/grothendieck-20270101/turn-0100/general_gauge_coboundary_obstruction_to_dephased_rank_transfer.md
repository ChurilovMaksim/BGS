# An exact gauge-coboundary obstruction to inferring coherent frame rank from dephased holonomy rank
**Scope.** This is an auxiliary deterministic hyperbolic unitary cocycle, not the literal BGS Hamiltonian and not a counterexample to its conjectured universality. It shares the actual physical Weyl deck structure, exact leaf transport and routing, and the low-mode/amplified hypotheses used in the exact-character heat-rank proof. It demonstrates that those hypotheses, even in a smooth gauge, cannot alone imply a small coherent marginal frame potential. A genuinely non-coboundary input is essential.

Fix odd \(N\), the same linear clock and periodic physical Weyls (scalar conventions immaterial after adjoint). Let \(f\) be a fixed real finite Fourier polynomial in the actual translated Weyl chart, with nonzero coefficients at the three primitive chord directions \(k_1=T^{-1}e_1,k_2=T^{-1}e_2,k_3=k_1+k_2\). Define \(V_N(x)=\exp(iN\tau A_f(x))\), where \(A_f(x)\) is the same deck-covariant translated Weyl quantization of \(f\); hence
\[
V_N(x+z)=G_z V_N(x) G_z^*\quad\text{projectively}.
\]
Let \(M\) be the bare metaplectic clock with exact ordinary Weyl covariance and set
\[
U'(x)=V_N(Lx) M V_N(x)^*.
\]
The deck covariance of \(U'\) follows immediately from \(M G_z M^*=G_{Lz}\) up to scalar. Chronological products telescope exactly,
\[
P'_m(x)=V_N(L^m x)M^m V_N(x)^*.
\]
Contracted leaf differences tend to zero uniformly for every fixed displacement, since the base derivative of \(V_N\) is bounded by the fixed finite symbol's Duhamel estimate. Thus the exact stable and unstable transports in the scalar-free physical convention are
\[
S'(y,x)=V_N(x)V_N(y)^*,\qquad T'(z,x)=V_N(x)V_N(z)^*.
\]
For \(y=x+s_b,z=x+u_b=y-b\), deck covariance gives \(V_N(y)=G_b V_N(z)G_b^*\). Substitution into the actual scalar-free holonomy formula proves
\[
\boxed{H'_b(x)=V_N(x)G_b V_N(x)^*.}\tag{1}
\]
In particular these are conjugates of the exact Weyl representation at every base; the coherent frame is not Haar. For the degree-two adjoint representation, the spectral measure (1) of the preceding theorem has coefficients
\[
\widehat\mu_N(b)=|\operatorname{tr}_N G_b|^4=1_{b\equiv0\pmod N}.
\]
Fourier uniqueness gives uniform mass over the \(N\times N\) dual grid: \(\mu_N(\{0\})=1/N^2\). The true coherent frame potential of uniform \(b\) in a growing box tends to \(N^2\), not \(o(N)\). For any box, in fact, it equals \(N^4\sum_{a\in(\mathbb Z/N)^2}p_a^2\ge N^2\), where \(p_a\) are the box residue probabilities.

## Compatibility with the exact dephased graph proof
The real finite \(f\) can be chosen with support precisely the six labels \(\pm k_i\), with coefficients bounded away from zero. For fixed primitive \(e\), the holonomy phase factor after removing \(G_e\) is
\[
B'_e=G_e^*V_N(x)G_e V_N(x)^* .
\]
The ordinary deck shift of the finite symbol differs by \(O(1/N)\), so \(\|B'_e-I\|\le C\tau\). Its principal scalar logarithmic symbol in the large-\(N\) limit is the directional Hamiltonian derivative of \(f\) times \(\tau\), with the fixed coordinate signs. More explicitly take the Duhamel interpolation of the displaced semiclassical kick and apply fixed-time Egorov along its time-\(\tau\) Hamiltonian flow. The resulting logarithmic phase is \(\tau\partial_{v_e} f+O(\tau^2)\) uniformly; at the fixed small literal \(\tau\), for each \(k_i\) at least one of the two independent primitive \(e_1,e_2\) gives a nonzero Fourier coefficient bounded below by \(c\tau\). The ordinary periodic Weyl commutator seminorm for the displaced relative factor obeys the actual derivative estimate \(C\tau |c|/N\) for centred chord \(c\), with the same bound after taking the principal log (the norm difference from identity is small). This follows by Duhamel for the translated difference and propagation over a single fixed \(\tau\) kick; only fixed finite symbol derivatives enter. Thus the exact-zero-total Markov edge proof has the same three-anchor baseline and amplified bounds with exponent \(b=1\) and no rough tail. The true collinear powers satisfy \(H'_{Ke}=(H'_e)^K\) projectively by (1); after removing \(G_{Ke}\), reordering the relative factors costs at most \(C K^2\tau/N\) by the fixed relative commutator estimate. These are stronger than the bounds required by the independently audited dephased exact-total rank theorem. The base variation estimates likewise follow directly from the finite-symbol kick, uniform after deck conjugation. Hence that proof applies to this example for exact separately monitored characters, even though its actual coherent frame potential is at least \(N^2\).

This exact auxiliary model isolates the false inference: a gauge-conjugated Weyl representation can have a sublinear heat rank after pinching in a non-invariant ordinary-character basis, but retain a quadratic coherent commutant. The physical entropy/non-coboundary information of the literal BGS problem is not an optional decoration. The comparator does not satisfy the literal native nonlinear map or its strict entropy deficit, does not alter the literal coupling, and is not a native disproof.
