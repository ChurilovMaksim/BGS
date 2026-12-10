# Coherent cancellation of every nonzero even occupation charge, including unbounded transfer orders

**BGS-TRACE-458 (scoped).**

Use the genuine odd-dimensional U=exp(iNτA_N)M_N at fixed τ=10⁻⁸⁰. For rooted m-step trajectories x define their original amplitude A(x), occupancy n(x), and T_n=Σ_(x:n(x)=n)A(x). With F_m(e)=Σ_(n−n'=e)T_n conjugate(T_n'), write E₂(m,N)=Σ_(e≠0, e∈(2ℤ)^N) F_m(e). These are precisely the unequal trajectory pairs that visit every coordinate with the same **parity** on the two sides. Their transfer order ||e||₁/2 is unrestricted, even comparable to m. This is an unnormalized coherent signed sum at the unmodified matrix, not the Fourier power Σ |F_m(e)|².

For some fixed C and all sufficiently large odd N,
~~~
       |E₂(m,N)| ≤ C (C m)^27 / N,        m≥14, (C m)^26/N≤1/2.             (1)
~~~
Consequently the entire even-charge residual is o(1) without normalization when m=o(N^(1/27)), and o(m) when m=o(N^(1/26)). The full parity-compatible sector, including F_m(0), has the unitary ramp for m→∞ in the latter window. Equivalently it is the second trace moment of the ensemble with just **one independent random sign per site**, Tr[(D_ε U)^m], ε_z uniform on {−1,+1}. This is not a real-unitary matrix approximation to the native U. The charge identity is exact because E∏ε_z^(n_z+n'_z) selects precisely n−n' even. Unequal charges with odd components remain uncontrolled by (1); in particular the full fixed form factor is not evaluated.

### Real even cumulants, paired refinements and native signs

For any assignment of coordinate values to the 2m labelled positive/negative slots, expand E∏ε_{x_i} by the elementary moment–cumulant identity: sum over partitions of the slots into even blocks, each block forcing all its coordinates to be equal and carrying the scalar cumulant κ_|B|. No distinctness of different blocks is required. Odd cumulants vanish by symmetry, κ₂=1, and uniformly for b≥1, |κ_(2b)|≤(2b)! C^(2b): the formal exponential generating function of cumulants is log cosh z, holomorphic on a fixed disk about 0. The expansion follows as well by multiplying the per-site moment–cumulant formulas, so no external independence rule is implicit.

Refine each block of 2b slots into b unordered pairs in *all* (2b−1)!! possible ways, distributing its cumulant weight equally among them. The sign expectation is now exactly a sum over perfect matchings of all 2m time positions, followed by coarsenings of the m base-pair variables. If one coarsening has t=m−(#blocks), the sum of absolute distributed weights over all coarsenings of rank t, for a given matching, is bounded by
~~~
                  (C m²)^t/t!.                                         (2)
~~~
Indeed the singleton factors on base pairs equal 1. For a merged group of b≥2 pairs, |κ_(2b)|/(2b−1)!!≤C^b b!≤C'^b(b−1)!. Across all nontrivial groups Σb≤2t. The exact sum of ∏(b−1)! over partitions of rank t is the unsigned Stirling coefficient [x^t]∏_(j=0)^(m−1)(1+jx), by counting permutation cycles. It is ≤(m²/2)^t/t! by the elementary symmetric bound. This avoids charging an isolated base pair any constant larger than 1.

Let h be the number of positive-positive base pairs. Since the two cycles have equal lengths there are also h negative-negative pairs, and M=m−2h mixed positive-negative pairs. Pairing the internal slots on each of the two time cycles costs at most m^(4h)/(h!)² choices, by first selecting 2h slots and choosing a pairing on each side. The remaining M slots on each side are bijected. For M≥14 compress away the deleted internal slots solely to compare two circular orders on the M mixed time labels; an edge of a compressed cycle is called virtual if it spanned any deleted original slots. There are at most 2h virtual edges in each compressed cycle. No such edge is used as if it were an original one-step kernel. Let d count the positive compressed-cycle edges absent in the negative compressed cycle. With internal slots fixed, the number of rooted mixed bijections of defect d is ≤C m (2m)^d by cutting and rearranging d fragments, including d=0. If M<14 the number of bijections is at most 13! and we will not use an induced matching.

Fix one base pairing, one coarsening of rank t and all of its prescribed equalities. Let W be the number of base variables belonging to the nontrivial merged groups, w_p pure same-sign ones and w_m mixed, so W=w_p+w_m≤2t, w_p≤2h. Condition **all** their values, with at most N^(W−t) consistent assignments to sum at the end. In addition to the analytic estimates below, return every fixed mixed value its actual pinning cost; merely summing the N^(W−t) possibilities without that cost would invalidate (1).

### The genuine same-sign curvature and the surviving opposite-sign saddles

The 2h original pure variables, h on each side, each occupy precisely two same-sign time slots. At most 8h signed original one-step factors touch them altogether (self-loops count with double incidence). For given mixed and marked values, sum *all* the 2h−w_p unfixed pure variables in the subproducts touching pure positions. The plus and minus free variables occur in separate factors, since an original edge always joins slots on the **same** trajectory. Apply the [genuine one-step identified-path grid contour](physical_native_identified_path_kernel.md), or its conjugate, on these pure variables, freezing every mixed coordinate as an external argument. This is a restriction of the original native one-step phases to any such free pure blocks and arbitrary fixed values of all the other positions, using the same incidence proof, not an assertion about arbitrarily reweighted paths. The original finite-image kernel, including all images, is separately grid-periodic; insert the Gaussian windows before expansion. The Hessian of the pure sector in one sign has incidence-weighted definite curvature regardless of cycles, loops, shared positions, disconnected pieces or fixed vertices. No asymptotically small kick has replaced the fixed τ. Thus the summation factor is C^(1+h) N^(h−w_p/2), in addition to one N^(-1/2) prefactor per touched signed original step. This is uniform in the mixed values, but the result may depend on mixed variables **touching** a pure position. Never insert such a rough output in a later stationary-pair contour.

At most 8h mixed time variables have a neighbor at a pure slot (four incidents per pure pair across both signs). Avoid all these mixed vertices, and the w_m touched by the coarsening. Each excluded vertex removes at most two positive candidate edges in the compressed order. If M≥14, the [12-color conflict graph](physical_native_balanced_trace_moments.md) then supplies an induced matching of positive exclusive **native ordinary** edges of size
~~~
             ν ≥ ceil((d−16h−4t)_+/12).                                 (3)
~~~
Both endpoints of any virtual positive arc were among the exclusions; ordinary candidates chosen this way do not touch any pure-integral output or any fixed coarsening coordinate. No other edge of the full original graph connects two chosen pairs, since any direct ordinary edge is a compressed edge. Each pair therefore has seven actual incident native factors and the [opposite-sign two-variable saddle](physical_native_equal_occupation_ramp.md) bounds its sum by C N^(-5/2). This result does not require the remaining ordinary/corridor variables to take distinct grid values.

Let a count original signed factors touching pure variables, s the remaining single ordinary factors after the selected pairs were integrated, and c the remaining common ordinary edges. There are 2m=a+7ν+s+2c, with a≤8h, s≤2d+4h: each unshared native edge either was exclusive in the compressed order or had only a *virtual* partner there. Absolute common kernels are doubly substochastic (P,P^T or the reversed |U_xy U_yx|), every entry ≤C/N. The common graph on k=M−2ν remaining mixed vertices is a forest of paths when h>0 or d>0: if a pure slot was deleted, the surviving ordinary edges of that compressed time cycle miss at least one edge. For h=d=0 the intact common cycle is instead bounded by O(1), in agreement with k−c=0.

Summing a common path costs N, so the unpinned common factor is at most C N^(k−c). Conditional on its w_m prescribed distinct mixed positions, each fixed position saves N⁻¹ relative to this power, with a C per pin. On a path with j≥1 pins the two tails have conditional sums ≤1 and the j−1 nonempty intermediate bridges have entries ≤C/N. In an intact cycle j pins yield j such bridges. These estimates do not require distinct numerical values. When M<14 and h>0 put ν=d=0; if M≤2 each time cycle has at most one ordinary edge between the two mixed slots and no mixed loop (unless the original length was one), hence the common graph is still a forest. The bounded number of extra single edges (≤26) in this finite-M case costs only a fixed prefactor.

The resulting exponent of N is exactly
~~~
 (h−w_p/2) −a/2 −5ν/2 −s/2 + (M−2ν−c) −w_m +(W−t)
       = −h−t+w_p/2−ν ≤ −max(h,t)−ν.                                  (4)
~~~
Used here w_p≤min(2h,2t). The C constants in this diagram are bounded by C^(1+h+t+d), not C^m: unrestricted common corridors were treated by substochasticity.

### Summation, the exact oriented base and dipole resolution

For M≥14 grouping successive defect bands of length 12 yields
~~~
 Σ_(d≥0)(Cm)^d N^(-ceil((d−16h−4t)_+/12)) ≤ C (Cm)^(16h+4t)
~~~
if (Cm)^12/N≤1/2 (sum the finite initial geometric progression and the decaying subsequent groups). The M<14 case needs no defect sum. Combine (2)–(4), the m rooting factor and the internal pairing count. After dividing by m the total absolute **diagram** contribution with h+t>0 is ≤
~~~
 C Σ_(h+t>0) C^(h+t) m^(20h+6t) N^(-max(h,t)) /[(h!)² t!]
                ≤ C (Cm)^26/N                                           (5)
~~~
under (Cm)^26/N≤1/2, on enlarging C: group by max(h,t)=q, use h+t≤2q and 20h+6t≤26q, and sum O(q) geometric terms. Distinguish this from a sum of absolute physical Fourier charges: the actual signed sums within each pattern were estimated before the diagram triangle inequality.

The h=t=0 contribution is *exactly* the oriented complex Wick sum G=Σ_n(∏n_z!)|T_n|², not F_m(0). In that case all m pairs independently match one time slot of each sign, with no additional constraints. The previously proved [quantitative positive-repeat estimate](physical_native_first_unequal_shell.md) gives |G−F_m(0)|≤Rpt≤C(Cm)^7/N. This and (5) prove (1). The missing odd-component charges can have either sign and could still change the unmodified return drastically.

The argument is uniform under every linear diagonal character multiplying the original U, D_k(z,z)=exp(2πikz/N), k∈ℤ/N. Each paired mixed label has equal numbers of positive and negative identical character factors, so they cancel exactly in the full path amplitude. Pure and subsequently merged labels add only an arbitrary **linear modulation** in their single-sign Gaussian-window Poisson integrals, already permitted by the native contour. There is no smoothness claim for arbitrary grid-dependent twists. Consequently (1) holds after weighting each even charge by exp(2πik∑_z z e_z/N), uniformly for all k. Defining
~~~
  H_b = Σ_(e≠0 all even; Σ_z z e_z≡b mod N) F_m(e),
~~~
finite Fourier Parseval gives (Σ_b |H_b|²)^(1/2)≤C(Cm)^27/N. This is an additional coherent resolution of the original high-transfer parity sector; the ordinary balanced part is unchanged by every such diagonal phase.
