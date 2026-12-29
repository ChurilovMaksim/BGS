# A jet filtration gives the complete shrinking-coupling fixed-word phase diagram

**Registry:** BGS-TRACE-2024. The analytic proof and finite constituent verification are distinct.

## Native theorem and its scope

Let N tend to infinity through odd dimensions, in particular through the native tower N=41^n. Use the actual centered ordinary-half symbol g, zero characteristic, exact bare cat M_N and K_N(t)=exp(iNt A_N), A_N=Op_N(g), U_N(t)=K_N(t)M_N. No origin, kick or dimension is randomized. A word w in two unitary generators q,m is **fixed** before N varies; evaluate q=K_N(t), m=M_N. Test the result W_N(w,t) against any fixed smooth torus observable Op_N(f) in normalized trace tr_N. We classify *all* shrinking sequences t=t_N→0 by the first nonzero Hamiltonian jet of each word. Subsequences are understood when the signed critical parameter has no limit.

- If the total m-exponent is nonzero, the marked trace tends to 0 for every such sequence. The empty reduced word gives the identity exactly.
- To every nonempty reduced word of zero total m-exponent there correspond an integer 1≤d=d(w)≤the number of kick-power blocks in the original word and a nonconstant real analytic, mean-zero, explicitly defined Hamiltonian h_w. If N t_N^d→s is finite, then, in operator norm,
  W_N(w,t_N)−Op_N(exp(i s h_w))→0.
  Its marked trace tends to the area integral of f exp(i s h_w). At s=0 this is norm convergence of the word to I, without scalar rephasing. If N |t_N|^d→∞, the marked trace tends to 0.
- If |t_N|→0 subpolynomially, i.e. log(1/|t_N|)=o(log N), the *entire* fixed-word moment law is thus the free Haar law, exactly as at literal fixed τ=10^-80 by TRACE-993. At |t_N|=N^(-α+o(1)), α>0 with 1/α not an integer, it is the regular group trace of the classical k-jet group below, k=floor(1/α). The zero-th group is the bare infinite cyclic group; the first group is Z wr Z, the shift on finitely supported integer lamps. The latter conclusion holds throughout N |t_N|→∞, N t_N²→0. Higher groups have a nilpotent (class ≤k) lamp kernel and infinite cyclic quotient.
- **Every** critical degree d≥1 occurs for explicit native commutator words. At Nt_N^d→s their transition profile is the actual Fourier integral above, nonconstant as a function of s. In particular no positive power-decaying coupling has the same *all-word* law as the fixed nonzero literal coupling: there are fixed words (depending on the exponent, not on N) tending to I in norm for which the literal trace tends to 0.

A group trace here means the limit of tr_N w, not an actual group action on the physical eigenvalue point process. There is no uniformity over growing word length, no claim at Heisenberg times m≈N, and no implication for the still-open microscopic BGS law. This theorem concerns an entirely different scale and observable than the near-bare Cayley *factorial statistics* in TRACE-2009/2016/2020. In particular there is no conflict with their u=N²|t| corridors. No external novelty or priority claim is made.

## 1. Centered generator of an actual word

Use the signed classical convention defined by
Ad(K_N(t))Op_N(a)=Op_N(T_t a)+O_a(|t|N^-2)
for bounded small t; T_t is the Hamiltonian pullback for the ordinary-half symbol of TRACE-106, equations (4)–(11). Thus its infinitesimal derivation is the signed Poisson derivation L_g fixed by the scaled commutator iN[Op_N(g),Op_N(a)]. The exact metaplectic covariance of M_N for this cat (odd trace/algebraic rigidity proof (5.1), (10.1)--(10.2)) is compatible with ordinary integer Weyls (the off-diagonal entries are even and diagonals odd); use the corresponding pullback T_m. All means below are normalized torus area.

Collect m-powers to the right in w. If their total is r, write
W_N=V_N M_N^r,     V_N=∏_{j=1}^b exp(iN k_j t A_{h_j,N}),
A_{h,N}=Ad(M_N^h) A_N=Op_N(g_h),    g_h=T_m^h g.
Here k_j are the signed nonzero integer kick powers, h_j the cat exponent to their left; b is fixed, and the product is in its original left-to-right order, with no commuting of kicks. Exact covariance is enough; there is no phase ambiguity in these conjugations. Each g_h is real analytic, centered and has fixed finite Fourier support. Let V_{<j} and T_{<j} denote their quantum and classical prefix conjugations/pullbacks (the latter applied in the same automorphism order). Differentiating the finite product gives exactly the Hermitian logarithmic generator
\[
 B_N(t)=V'_N(t)V_N(t)^*/(iN)
   =\sum_j k_j\,\operatorname{Ad}(V_{<j})A_{h_j,N},
 \qquad b_t=\sum_j k_j T_{<j}g_{h_j}.
\]
Successive applications of TRACE-106 (11), also to negative times and cat-conjugate symbols, give
\[
 \|B_N(t)-\operatorname{Op}_N(b_t)\|\le C_w |t| N^{-2}.
\]
Indeed each local Duhamel error is O(|k_jt|N^-2) for the finitely many transported symbols with uniformly bounded fixed derivatives; all quantum conjugations are isometries. These bounds follow from the finite Weyl product on the actual arrays, not a formal substitution of classical commutators into a long BCH series. The same product estimate gives
Ad(V_N(t))Op_N(a)=Op_N(T(t)a)+O_{w,a}(|t|N^-2) on every fixed smooth a, T(t)=T_{\rm full}. Including the final bare factor costs no error on its fixed transformed test.

The smooth real function b_t is analytic in (point,t) near t=0 by analyticity of the fixed finite Hamiltonian flows; alternatively all required assertions follow from finite Taylor expansion and the derivative witness below. Its mean is exactly zero for each t since every prefix is area-preserving and g is centered. Classical differentiation of the same product gives
\[
 \partial_t T(t)=L_{b_t} T(t).
\]
In fact the derivative times the inverse is the sum of the conjugate letter derivations, and T_{<j} L_{g_{h_j}} T_{<j}^{-1}=L_{T_{<j}g_{h_j}} by exact symplectic covariance. This convention fixes the sign of the critical scalar phase without choosing any primitive or adding a gauge constant.

For a nonidentity, zero-cat word, the classical product cannot have every jet of T(t)−I vanishing up to order b. All maps fix the origin, and the derivative there, in state or inverse-pullback convention, is a product of b shears I+k_j c t L_{h_j} with constant conjugate rank-one nilpotents. Here c=(9803/125)π up to the consistent orientation, and L_h is the corresponding conjugate of E=e_2 e_1^T by S^h (use inverses on switching conventions); this is the exact native Hessian witness of TRACE-993. Thus every entry is a polynomial of degree ≤b. This matrix polynomial is not identically I. For example specialize to literal τ, where TRACE-993 proves derivative faithfulness; equivalently, cyclically reduce the nontrivial word and use its top-degree trace coefficient, a product of nonzero kick powers and nonzero (S^a)_{12} for adjacent distinct conjugating indices. The case of a single kick power has a nonzero shear instead. This argument excludes an infinite scalar-only word as well.

Let d−1 be the first index with nonzero Taylor coefficient of b_t at 0 and set
\[
 h_w=\frac{\partial_t^{d-1}b_t|_{t=0}}{d!}.
\]
If all coefficients through degree b−1 vanished, T(t)−I=O(t^{b+1}) in C^1 on smooth coordinates by the differential identity, contradicting the nonidentity derivative polynomial. Hence 1≤d≤b. The area mean of h_w is zero, so it cannot be a nonzero constant. The same identity gives, for fixed smooth a in each fixed smooth norm,
\[
 b_t=d t^{d-1}h_w+O(|t|^d),\qquad
 (T(t)a-a)/t^d\longrightarrow L_{h_w}a .
\]
In particular d is equivalently the order of contact of the classical word map with the identity; this does not assert that the derivative at the origin alone always computes the first jet. These jets are finite combinations of Poisson brackets of trigonometric polynomials, if an explicit construction is preferred.

## 2. Bounded and divergent critical parameter

Suppose first r=0 and N|t|^d stays bounded. Compare the unitary evolution of V_N to exp(iN t^d Op_N(h_w)) by unitary Duhamel and the generator estimate:
\[
 \|V_N(t)-e^{iN t^d\operatorname{Op}_N(h_w)}\|
                 \le C_w (N |t|^{d+1}+t^2/N).
\]
Indeed smooth Taylor control implies the same bound on the ordinary quantization by summable Fourier seminorms, and ∫_0^{|t|}N(sN^-2)ds is O(t²/N). No lower-order scalar quantum phase survives this operator-norm bound, even for signed t. If Nt^d→s, continuity and the bounded-parameter Weyl functional calculus give convergence to Op_N(exp(i s h_w)) in norm: e.g. differentiate the comparison of this symbol exponential with the actual one on the bounded parameter interval using the fixed-symbol O(1/N) product estimate of TRACE-106 (6). The normalized trace limit is the ordinary torus integral by Fourier orthogonality and the fixed-symbol product law.

Now suppose N|t|^d→∞. For a fixed smooth u define μ_N(u)=tr_N(Op_N(u)V_N(t)). Every subsequential weak limit on smooth tests is given by an L² area density of norm ≤1: use normalized HS Cauchy, fixed-symbol Parseval and diagonal extraction on trigonometric polynomials, then smooth approximation. For fixed smooth u,a, cyclicity and the Egorov estimate give
\[
 \left|\mu_N\!\left(u\frac{a-T(t)a}{t^d}\right)\right|
       \le C_{u,a,w}\frac{N^{-1}+|t|N^{-2}}{|t|^d}.
\]
For clarity, multiply the intertwining identity for V_N Op_N(a) by Op_N(u), commute Op_N(a) past Op_N(u) in the cyclic trace at cost O(1/N), then replace the one product by its symbol; all fixed-order derivatives of the transported symbol are uniformly bounded. Uniform smooth convergence allows replacing the divided difference by −L_{h_w}a in this estimate after the limit, without any further factor t^-d. Thus the density is supported where L_{h_w}a=0 for every coordinate character a, namely on the critical set of h_w. At least one real analytic partial derivative of h_w is not identically zero, so this set has area zero (the analytic zero-set argument in TRACE-993). The only possible L² density is zero. This argument needs N|t|^d→∞, *not* N t^{2d}→∞, and uses no long-time wavepacket assumption.

For r≠0 the limiting classical map is the hyperbolic linear cat power at t=0. The identical argument without division by t^d forces any density for W_N to be supported on its finite fixed set. This holds irrespective of the rate t_N→0. These statements also prove the marked trace assertion for general fixed smooth f.

## 3. Group laws and a genuine hierarchy

Define G_{k+1}⊲F(q,m) as the kernel of the formal t-jet representation through degree k: a word must have zero cat exponent and its evaluated classical map agrees with the identity through Taylor order k. Equivalently w is trivial or d(w)>k when its cat exponent is zero. The k-jets use the local parameter t, not Taylor jets in the spatial coordinates at one point. Composition/inversion of analytic maps preserve equality of these jets. The pullback automorphism order gives the representation; reversing to state-map order gives an equivalent kernel. Let J_k=F/G_{k+1}. A nonzero net exponent cannot enter the kernel, since S^r≠I. The kernel of J_k→Z is nilpotent of class at most k: if two identity-at-zero pullbacks are I+O(t^a), I+O(t^b) on smooth power series, the difference of their products in the two orders is O(t^{a+b}); composing inverses preserves this vanishing. Thus their commutator starts in order ≥a+b. The shift m splits the cyclic quotient. At the polynomial scales stated above, exactly the kernel words tend to I in norm and each other fixed word has trace 0, by Section 2; this proves the regular group-trace assertion, not only vanishing of selected moments. At |t_N|=N^{-o(1)}→0 every finite d resolves, giving the original free Haar moment law. The equally useful case t=0 gives the exact bare class.

For k=1, put n_h=Σ_{j:h_j=h} k_j. If the total cat exponent is zero, the first signed generator is b_0=Σ_h n_h g_h. There are **no nonzero finite translate relations** among the g_h. Indeed choose an infinite cat orbit containing a nonzero Fourier coefficient of g, which is possible because g is nonconstant and the hyperbolic integer matrix has no periodic nonzero integer frequency. The restriction of the Fourier coefficients to that orbit is a nonzero Laurent polynomial with finite support. Its convolution with the finitely supported n_h is multiplication by a Laurent polynomial (with its variable possibly inverted). The Laurent polynomial ring has no zero divisors. Thus b_0=0 iff all n_h=0. The map w↦((n_h)_h,r) has precisely the multiplication rule of finitely supported integer lamps shifted by the current r, and is onto (M-translates of q generate every lamp). This proves J_1≅(⊕_Z Z)⋊Z. The same law holds without a fixed exponent whenever N|t|→∞ and N t²→0, by direct application of the first/second-order alternatives.

Finally let p=m q m^-1 (solely a group letter here). Define C_1=q; for even j set C_j=[p,C_{j-1}] and for odd j≥3 set C_j=[q,C_{j-1}], with [a,b]=aba^-1b^-1. Every such word has identity jet through j−1 by the commutator estimate. At the common fixed point the leading derivative matrices of q,p are cE,cB, taking B=S E S^-1 or S^-1 E S according to order. In either case E²=B²=0, EBE=κE with κ=tr(EB)=−16≠0 (the off-diagonal entry of S or S^-1 has square 16). Thus [E,[B,E]]=2κE for the matrix Lie bracket XY−YX, and [B,E]≠0. Expanding two near-identity matrix products shows that a commutator with first nonzero orders a,b has coefficient [A,B] in order a+b, up to sign on reversing the composition convention. Induction now gives a nonzero multiple of E in each odd order, and a nonzero multiple of [B,E] in each even order. Therefore d(C_j)=j exactly for all j. This distinguishes every successive jet quotient and, with the upper nilpotence bound, actually gives nilpotency class k of its lamp kernel for k≥1. For f=1, the critical characteristic function has value 1 at s=0, second derivative −∫h_w²<0, and modulus strictly <1 at any s≠0 since a nonconstant continuous real function on the connected torus cannot take values in a translate of one discrete lattice. The statement does not require the characteristic function to be nonzero at every nonzero s.

**Checks and dependencies.** TRACE-106 (exact ordinary-half Weyl product (4), norm estimates (6), normalized HS trace and fixed-time Egorov (10)–(11)), TRACE-993 (actual common equilibrium, nilpotent Hessian, exact cat covariance and complete derivative faithfulness for fixed words), and elementary Duhamel, Fourier algebra and Taylor expansion. The fixed-word free law at *fixed* nonzero algebraic τ is prior; the new assertion is its full variable-coupling jet hierarchy, the actual critical profiles and strict separation down all finite orders. A finite checker tests derivative orders and counterexamples to simplified sum-of-exponents classifications; a narrow Lean certificate concerns only constituent matrix/commutator arithmetic. Neither proves the analytic limiting statement by calculation.
