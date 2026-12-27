# Actual all-clock charged mixed channel suppression in normalized Hilbert–Schmidt norm after uniform deck marking

**Companion to BGS-TRACE-1815.** All-m finite N arbitrary real strength, scalar-charge k nonzero homogeneous marked representation moments, optional scalar/conjugation-invariant bounded G; normalized HS upper C||G||∞p^{2v_p(k)} log²(2N)/N canonical, no logs even, Schatten via interpolation. No balanced/per-fibre full operator norm/pin law.

**Separate prospective companion to the exact scalar-deck theorem** `native-compatible-exact-scalar-deck-symmetry-revised.md` SHA256 `90b994dee28a68f725b8284568022d591927a2ab650ca8bac6804b0d0affb867`. All its full ordinary matrix covariance and arithmetic inputs are retained. Unlike its scalar-conjugation-invariant charged phase observables, this is a bound on the **full expectation matrix of any ordinary homogeneous unitary representation** in the explicitly chosen return gauge. It applies at arbitrary real β including literal β=Nτ and all compatible clocks, after uniformly marking all decks; it is not a full operator-norm or relative-entry growing-degree bound and not an unaveraged pin result.

## 1. Statement

Let ρ:U(N)→U(H) be any finite-dimensional unitary representation (dimension may depend on N), homogeneous scalar charge k∈Z\{0}, meaning ρ(e^{iθ}I)=e^{ikθ}I_H. For example ρ_{p,q}(V)=V^{⊗p}⊗bar V^{⊗q} with k=p−q≠0. Write D=dim H, and normalized Schatten norms ||A||_{r,norm}=(D^-1 Tr|A|^r)^{1/r}. Let V be the actual sampled return B_m(x)W_Jh with h uniform all deck residues and x uniform F_h. For bounded scalar/conjugation-invariant G(V), set M_G=E[G(V)ρ(V)]. Put t=v_41(k). Then

  **||M_G||_{2,norm}≤C||G||∞ 41^{2t}(log(2N))²/N**                (1)

in the canonical integer gauge and the same without log² in the even integer gauge, uniformly all m≥1 and real β, with no representation dimension factor. For r≥2, interpolation with ||M_G||≤||G||∞ gives normalized Schatten-r bound

  ||M_G||_{r,norm}≤C_r||G||∞ (41^{2t}(log(2N))²/N)^{2/r},          (2)

again remove logs in even gauge. When bound exceeds trivial ||G||∞ just use that trivial bound. In particular for fixed nonzero charge k this yields normalized HS vanishing uniformly, even a growing representation dimension. It does not imply raw ordinary operator norm decay for arbitrary growing representations, or control charge-zero balanced moments; the previously reviewed weak triangular charged theorem is stronger in ordinary op norm in its different strength/deck corridor. For the defining representation D=N, (1) does imply ordinary operator-norm mean ≤C ||G||∞ log²(2N)/√N all clocks at fixed physical τ, after uniform deck marking. No arbitrary point-dependent phase gauge or pin statement.

## 2. Exact finite character decomposition and coset support

Use notations s=s_m, p=41, R,D_m,P_{m,h_0} as in the main source. The exact character-coset sampling chooses h_0 among p^{2s} cosets of H_m=p^s(Z/N)², x_0 uniformly its fibre, independent uniform a modN². Then the actual V is e_N(P_{m,h_0}(a)) W_Ja V_0 W_Ja* in even gauge, with additional deterministic parity sign s(h') in canonical gauge (h'=h_0+D_m a). Since G invariant, put A_{h_0}=E_{x_0}[G(V_0)ρ(V_0)] in even gauge. Every ||A_{h_0}||_{2,norm}≤||G||∞ by triangle inequality and unitarity, also ordinary op norm similarly.

The superoperators C_a=Ad(ρ(W_Ja)) acting on End(H) are an exact unitary representation of the additive finite group (Z/N)²: ordinary Weyl product and alias scalars become unit scalars under homogeneous ρ and cancel in conjugation. Thus the C_a commute exactly, and their simultaneous eigenspace projections P_w (orthogonal for normalized HS) are the finite character projections indexed by w∈(Z/N)², with C_a P_w=e_N(w·a) P_w. This can be seen directly by finite character Fourier projection P_w=N^-2 Σ_a e_N(-w·a) C_a, orthogonality and completeness. Some eigenspaces may vanish, no assumption on multiplicity or irreducibility. Charge k of ρ gives

  P_w M_G = p^(-2s) Σ_{h_0} γ_{h_0,w} P_w A_{h_0},                (3)

where in even gauge

  γ_{h_0,w}=N^-2 Σ_a e_N(k P_{m,h_0}(a)+w·a).

In canonical gauge multiply each summand by s(h')^k. This is the exact scalar polynomial of the primary proof with the additional arbitrary linear character w. There is no conjugation invariance assumption on ρ(V) itself; this character decomposition is exactly the missing structure.

As in the primary proof, P quadratic part b_m(a_1²−2a_2²), v_p(b_m)=s truncated at n, and linear coefficients ℓ_{h_0} an invertible linear transformation of h_0 modulo N. Let u=min(n,s+t). The separated unit quadratic Gauss sum proof gives |γ_{h_0,w}|≤p^u/N in even gauge. Its term is identically zero unless kℓ_{h_0}+w is divisible by p^u in both coordinates, in particular divisible p^s. In canonical gauge, expand s(h')^k into the same parity-character Fourier series of absolute sum O(log² N), each term merely adding linear D_m^t ξ which is divisible p^s. Thus

  |γ_{h_0,w}|≤C(p^u/N) (log(2N))²,                               (4)

and the necessary support condition kℓ_{h_0}≡−w mod p^s remains unchanged. This congruence, for each fixed w, either has no solutions among starting cosets h_0 modulo p^s, or has exactly p^{2 min(s,t)} solutions: ℓ invertible mod p^s, and multiplication by k has kernel that size. Therefore at most fraction f=p^(-2(s−t)_+) of cosets contribute to (3) for that w. No assumption that the same cosets contribute for different w.

## 3. Orthogonality recovers a dimension-free square-root coset gain

For each w, Cauchy–Schwarz on the at most f p^{2s} contributing cosets in (3) gives

  ||P_w M_G||_{2,norm}²
   ≤ [C p^u log²(2N)/N]² f p^(-2s) Σ_{h_0} ||P_w A_{h_0}||_{2,norm}²

in canonical gauge, with no logs in even gauge. Sum over the orthogonal character projections; their squared norms sum to total normalized HS squared norm exactly. It follows

  ||M_G||_{2,norm}² ≤ [C p^u log²(2N)/N]² f ||G||∞².              (5)

The crucial square-root fraction gain costs no representation multiplicity. Since p^u sqrt(f)≤p^{2t} (if s<t then u≤s+t<2t; if s≥t and s+t≤n then u−(s−t)=2t, otherwise u≤s+t gives same upper bound), (1) follows. This inequality holds for all n,k, trivial if RHS≥||G||∞. For any r≥2, singular-value inequality Tr|M|^r≤||M||^{r−2}Tr|M|² gives (2). For defining representation D=N, ordinary op norm≤ordinary HS norm=√N normalized HS, proving the claimed N^-1/2 bound. These are square-average matrix bounds, not Haar-design or balanced comparisons, and no spectral pin can be selected from them.

At generic clocks s=0 there is one coset and the even-gauge superoperator mapping A_0 to M_G has **exact** normalized HS scaling p^{min(n,t)}/N when k not zero moduloN and the relevant linear frequencies are divisible by p^t; more precisely with t<n each character multiplier has magnitude p^t/N on the sectors w divisible by p^t and zero elsewhere (h_0=0). In particular when p∤k all existing character sectors have magnitude exactly 1/N, so ||M_G||_{2,norm}=||A_0||_{2,norm}/N. This is immediate from the unit-coefficient Gauss evaluation and exact character orthogonality. When t≥n the quadratic phase is trivial and the map projects the zero character. Canonical parity signs add Fourier mixture; only the bounds above asserted in that gauge. No generic fixed-deck extra cancellation implied.

**Audit boundary.** Only new mechanism relative to exact scalar-deck source is commuting conjugation character projections and square-sum coset gain; all native matrix covariance/phase arithmetic is precisely inherited, and no external source is newly required. A finite guard should check arbitrary homogeneous reps, exact conjugation characters of ordinary Weyls, congruence solution fractions and vector-valued Cauchy inequality. The full fixed-physical BGS problem remains open.
