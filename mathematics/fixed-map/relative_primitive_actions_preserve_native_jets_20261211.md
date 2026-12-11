# Finite-jet interpolation at the literal map: all prescribed short trace data can survive

**BGS-TRACE-493 (scoped).**

11 December 2026. **A comparison theorem about different nearby deterministic
maps, not an independence or Gaussian law for the literal BGS propagator.**
Let \(F_*\) and \(U_{*,N}\) be the actual fixed symbol and odd quantization.
Fix any integers \(M,J\ge1\). There exist arbitrarily small, computably
specified real analytic left Hamiltonian kicks, quantized by
\[
           V_N=\exp(iNt Q_N(w))\,U_{*,N},
\]
with these properties simultaneously:

1. All periodic points of the literal map of least period \(\le M\) are
   the same points with the same cyclic order, the same one-turn actions,
   and identical map jets through order \(J\). There are no additional
   short periodic orbits. Any additional finite family of prescribed
   primitive orbits may be protected in the same way.
2. Accordingly, for *every* \(m\le M\),
   \(\operatorname{Tr}V_N^m-\operatorname{Tr}U_{*,N}^m\to0\)
   along all odd \(N\), without dimension averaging. This uses only
   leading fixed-period asymptotics. It does not assert equality of
   finite matrices, exact trace equality at finite \(N\), or matching
   of subprincipal remainders.
3. All remaining primitive actions are rationally independent *relative
   to* the protected action group: an integer combination involving any
   unprotected orbit is not rational. The protected action relations
   themselves, including any exact equalities, remain unaltered.
4. Dimension-averaged normalized traces of these altered maps obey the
   independent circular-Gaussian limit for distinct clocks tending to
   infinity after dimension averaging, with the same unquantified slow
   co-growing consequence as in the [quantum comparison theorem](explicit_probe_odd_trace_gaussian_20261211.md).
   In particular the project's finite native protected actions are not,
   by themselves, an obstruction to this *sequential* trace law.

## Proof

Let \(\mathcal S\) be the union of the finitely many marked points of
all selected geometric orbits of \(F_*\). They are computable: the unique
root of each winding sector is found by the explicit cyclic contraction
of the [action proof, §3](explicit_probe_primitive_actions_20261211.md),
using the native analytic symbol instead. The same cone and nondegenerate
cyclic Hessian estimates hold even at large *fixed* period. The finitely
many points may be labeled by continuation from the bare winding
quotient. The actual four fixed and six explicitly protected two-cycles
lie in \(\{0,\tfrac12\}\times(\tfrac18\mathbb Z/\mathbb Z)\), as in
[the native protected-action table](../spectral_research/proofs/research_round13_2026_10_21/orbit_correlations/protected_actions_and_one_step_trace.md).
No assertion that these exhaust all two-cycles is needed: the construction
can protect *all* two-cycles, including those found by the winding solver.

Choose \(r\) with \(2r\ge J+2\), and set the real analytic multiplier
\[
 W(z)=\prod_{x\in\mathcal S}
 \left({2-\cos(2\pi(q-x_q))-\cos(2\pi(p-x_p))\over 5}\right)^r .
\]
On real phase space it vanishes precisely on \(\mathcal S\) and to order at
least \(2r\) there. On the width \(0.02\) complex tube every factor before
taking powers has modulus \(<1\). List a real trigonometric basis
\(\phi_j,\ j\ge0\), including the constant and one sine/cosine per
nonzero mode up to sign, in nondecreasing \(|k|+|l|\), so that the
frequency norm for index \(j\) is at most \(j+1\). For \(|u|<1/2\) take
\[
           w_u=W\sum_{j\ge0} 2^{-j}u^j\phi_j .
\]
The series is normally convergent and computable on the \(0.02\) tube
since \(|\phi_j|\le e^{2\pi\cdot.02(j+1)}\); the bound is absolute and
independent of \(\mathcal S\). Arbitrarily small \(|t|<10^{-100}\)
preserve the narrow analytic neighborhood, the twist, the prequantum
deck, the cones and the classical weighted trace bound when one composes
\(\Phi^{w_u}_{-t/(2\pi)}\) on the left of the native map. The original
displacement estimate has a strict margin (the native proof gives
\(<6\cdot10^{-79}\) before the \(10^{-78}\) strip threshold). The new
time is so small that Cauchy and Picard in the remaining tube stay within
that margin.

At a selected point the added Hamiltonian, its gradient, and all its
derivatives of orders \(<2r\) vanish. The flow fixes the point and has
identity jet through order \(J\) there, as its vector field vanishes
to order \(2r-1>J\) (differentiate the flow equation). Its prequantum
lift has zero action at such a stationary point. Therefore the exact
classical jets and one-turn actions of every selected orbit, including
the ones in the project's protected coincident groups, remain unchanged.
There are no new short orbits, by the winding count and continuation
of each fixed point for each \(m\). The odd comb and fixed-time plane
stationary-phase argument in the linked quantum proof applies unchanged
to a product of two Weyl kicks; equivalently it is one time-dependent
piecewise Hamiltonian kick, which can be smoothly reparameterized on
each time interval without altering either propagator. Its leading
scalar is still \(\zeta_N^m\), since a periodic Weyl kick introduces
no new torus descent scalar. Identical actions, multiplicities and
monodromies give assertion 2.

For any finite nonzero integer combination over **unprotected** primitive
orbits of \(F_*\), the functional
\[
 L(v)=\sum_{P\ {\rm unprotected}} n_P\sum_{x\in P}W(x)v(x)
\]
is a nonzero finite signed atomic measure on the torus. Its atoms on
different primitive orbits have disjoint supports, and \(W>0\) on them.
Some real trigonometric basis element has \(L(\phi_j)\ne0\), by density
of the trigonometric polynomials in continuous functions. Therefore
\(L(\sum 2^{-j}u^j\phi_j)\) is a nonzero real analytic function of \(u\).
Outside one countable set of \(u\)'s, its value is nonzero for *all*
finite integer combinations of unprotected orbits. At that fixed \(u\),
differentiate the scalar \(t\)-family's action combinations at \(t=0\).
The protected orbits have constant action, while the derivative from the
unprotected orbits is exactly the indicated nonzero number divided by
\(2\pi\). Thus every combination involving any unprotected orbit, also
after including arbitrary protected orbits, is nonconstant analytic in
\(t\). Removing a countable union of discrete resonance sets proves 3;
multiplying an integer vector clears any rational right side.

The two parameters can be computably specified as close to zero in \(t\)
as desired. For \(u\), apply the nested-interval construction of the
action theorem to the countably many computable analytic functions
\(L(\sum 2^{-j}u^j\phi_j)\); the differentiation majorant
\(\sum j2^{-j}(1/2)^{j-1}\) on the real axis times the known sum of
absolute atom weights is computable. For \(t\), use the same procedure
on the phase of each combination involving an unprotected orbit. The
derivative bound is \(\|w_u\|_\infty\sum |n_P|d_P\), and action evaluation
for the computable Hamiltonians follows by interval integration and the
cyclic solver. No hard-coded finite decimal parameter is certified.

For a fixed clock set on any odd progression of fixed residue modulo 8,
the unprotected primitive phases jointly tend to independent Haar variables
*independent of the entire protected phase vector*. Weyl's character test
proves this directly: a character nontrivial on any unprotected phase
has an irrational action by 3 (even after adding a protected character),
so its average is zero. For protected variables alone the limiting
measure is the Haar probability on the appropriate translate of the
closed subgroup given by that progression (geometric progression test).
On an arbitrary mixture of odd residue classes the unprotected variables
remain independent Haar; common metaplectic powers may be absorbed into
their phases as before. No uniformity of the remaining finite protected
phase law across residues is assumed.

At a growing clock \(m\), the entire protected contribution divided by
\(\sqrt m\) is \(O_{\mathcal S}(5^{-m/2}/\sqrt m)\) for every choice of
protected phases, since only finitely many fixed primitive lengths are
involved. Removing their diagonal weights changes \(D_m\) by
\(O_{\mathcal S}(5^{-m})\). The independent-array argument for all the
unprotected orbit variables therefore gives assertion 4, uniformly over
the finitely many odd metaplectic residues. The finite-clock traces of
these maps may precisely retain an obstruction to any Gaussian law at
a particular short period despite their large-clock sequential limit.
No result at \(m\asymp N\) or any spacing law for the literal matrix follows.
