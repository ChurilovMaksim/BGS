# A fixed local energy certificate and simultaneous expansion on typical frozen winding fibers

Integrated control of each fixed word does not control the pointwise supremum over words. Nevertheless the actual common-horizontal frame has a **single nonnegative local defect** that controls *every* two-reader test at each base. It gives simultaneous expansion of all the admissible curvature posterior chains **with that base kept forever** outside one polynomially small exceptional set; neither the target spectral partition nor a disjoint quantum observer has to be fixed before the base is known.

## 1. A local field independent of target and both observers

Use the actual tower and all-base broad law h of `spectral/all_base_design.md` (8218c522…) and the one fixed positive-mixture law g of `spectral/full_lie_dispersion.md` (76a0c93f…); the latter in turn uses the native noncommutative shear of `native_quadratic_cut_orbit_incompatibility_and_two_share_readout.md` (07db6fd7…). Write κ=κ_N≤1 for its infimum of normalized Lie dispersion on traceless Hermitians and all bases, capped at one. Thus κ≥N^{-o(1)}, in the sense that it eventually exceeds every N^{-b}, b>0 up to a fixed constant. The broad law has a constant one-copy HS contraction on traceless inputs and positive-operator approximation error at most N^{-2} in operator norm for positive contractions. The label laws, not the matrices evaluated at the base, are common to all x. Each effective word has bounded length in the common polynomial library. Conjugate slots use the conjugate representation. No broad gate is identified with its zero-base representative.

Let ν(dx)=a_x²dx, a_x=||Ψ_x||, and write ψ_x=Ψ_x/a_x wherever a_x>0. Define at each such base

    Δ_x = E_h ||(R_h(x)−I)ψ_x||² + E_g ||(R_g(x)−I)ψ_x||².                     (1)

Here R is the whole collective product action; passive reference registers are allowed. The actual fixed-label integrated squared bound d²=N^{-1+o(1)} from the raw turn-0150 Heisenberg converse gives ∫Δ_x dν≤C d² by Tonelli and the unitary telescope with bounded word length. There is NO union over x-dependent witnesses.

Fix any x and normalized ψ=ψ_x. Write ρ for any one-slot marginal. The HS Lipschitz bound √2 on the map H↦√(HH*) applied to a rectangular reshaping of ψ, then the constant broad gap on traceless matrices, gives

    ||√ρ−I/√N||_F² ≤ C Δ_x.                                                    (2)

Indeed E_h||Ad_h √ρ−√ρ||_F² ≤2 E_h||(R_h−I)ψ||²; subtract the scalar part before the gap, then use ||√ρ||_F=1 and its nonnegative trace. For any one-slot projection P with normalized rank p and any separate effects on disjoint memories B,C, let e_1,e_2 be the Born disagreement probabilities. As in 07db6fd7… §2 the chain PP_g→P F_g→F_g E→E P_g→P_gP, E local on B, F_g transported on C, costs in state norm at most 2(√e_1+√e_2+||(R_g−I)ψ||). Use (2) to replace √ρ by I/√N in the squared commutator and take the *fixed* g-average. Applying full Lie dispersion to P−pI proves

    e_1+e_2+C Δ_x ≥ c κ [p(1−p)]².                                              (3)

This pointwise inequality is simultaneous in all cuts, observers and partitions into disjoint memories because Δ_x and κ contain none of those choices.

A stronger consequence holds for any traceless Hermitian target A on one slot, t=tr_N A², with ||A||op≤M, and arbitrary Hermitian estimates B,C of norm ≤M on disjoint memories. Put E=||(A−B)ψ||²+||(A−C)ψ||². Then uniformly on this very fiber,

    E + C M² Δ_x ≥ c κ² t.                                                       (4)

For t=0 it is trivial. For t>0 take n=N and form the signed normalized sums S=(nt)^(-1/2) Σ_r ε_r h_r A h_r*, with T_B,T_C transporting their respective initial readers under precisely the same independent collective h draws and signs. They need not be positive. By the signed fourth-moment calculation in 76a0c93f…, E tr_N S²=1 and E tr_N S⁴≤5, as ||A||op²≤Nt. With probability at least 3/80 every spectral threshold of S in the fixed interval [s,2s], s=10^-3, has rank and corank fraction at least 10^-6 (Paley–Zygmund, L¹ interpolation, trace zero). Sign orthogonality and the unitary conjugate of A−B give

    E ||(S−T_B)ψ||² ≤ [2||(A−B)ψ||²+8 M² Δ_x]/t,

and analogously on C. Now choose an independent threshold v uniform on [s,2s]. For any two commuting scalar spectral variables U,V, the conditional probability of opposite threshold outcomes is at most |U−V|/s. Apply to (S,T_B) and (S,T_C), which live on separate slots, then use scalar Cauchy. On averaging (3) for the corresponding spectral projections, its right hand side is ≥c κ by the positive balanced-cut probability, whereas the left hand side is at most C sqrt[(E+C M²Δ_x)/t]+C Δ_x. If Δ_x≥c'κ, the conclusion already follows from M²≥t and κ≤1; otherwise absorb that last term and square. This proves (4). In particular there is no state-dependent choice of a particular large word defect, no constraint on stable rank, and no union bound over the Hermitian or its readers. Noncentered targets may be centered by subtracting the same scalar from the readers. The best estimates constrained to norm M are also optimal among all Hermitian estimates: the two separate operators commute with the target, so scalar clipping cannot increase either squared error.

## 2. Simultaneous frozen-base posterior expansion

Let the physical signed commuting slot charges X_1,…,X_4 and the genuine curvature Ward error be as in `native_signed_curvature_ordered_pair_rigidity.md` (84e99cb8…) and `native_occupied_curvature_pair_sum_branching.md` (30437c0c…). Set ω_x²=||(Σ_j X_j)ψ_x||²; the actual integrated bound is ∫ω_x² dν≤N^{-4/5+o(1)}. At this fixed x choose a target j, a distinct i, any q named spectral projectors P_b on j summing to I and commuting with X_j, with tr_N P_b=π_b comparable to 1/q (constants fixed). In particular arbitrary equal-rank quantiles and all choices within repeated eigenspaces qualify; such tags need not be different energy values. Choose **any finite-outcome local quantum POVM** on i, not necessarily commuting with X_i. The two records below are alternative experiments; no joint law of this POVM and X_i is being assumed.

Use the actual local joint distribution of the target bit-label B with that POVM output A, and the actual local joint distribution of B with O=X_i+X_j+wZ, k(z)=3(1−|z|)_+²/2 the independent comparison density. They have the same marginal μ_b=Tr ρ P_b. With probability 1/2 choose either record, sample it conditioned on B, then resample B' conditioned on this record under its own local law. **Hold x fixed for every transition.** On supp μ the kernel K_x is reversible and positive semidefinite; writing D_x for its Dirichlet form,

    2D_x(f)=E Var(f(B)|A)+E Var(f(B)|O).

For real f subtract its π-mean. Let t=Σπ_b f_b², M=||f||∞ and test the observable Σ f_b P_b. The first conditional mean m(a) gives a valid Hermitian memory estimate Σ_a m(a)E_a, whose square is ≤Σ_a m(a)² E_a: use the measurement isometry with components √E_a and compress the diagonal scalar estimator. Since the memory and target commute, its squared error is therefore no larger than the first conditional variance. For the other memory use at −X_k−X_l the convolution of m'(s)=E[f(B)|O=s] against k_w, with k,l the complement of i,j. Its squared error is at most 2E Var(f(B)|O)+24M²ω_x²/w², by the compact square-root-density comparison in 30437c0c…, valid locally and using B commuting with X_j only. Thus (4) gives

    D_x(f) ≥ c κ² Var_π(f) − C ||f−πf||∞² (Δ_x+ω_x²/w²).                       (5)

By applying the triangle inequality to the direct sum of Hilbert-space blocks P_b√ρ in (2), or just the reverse triangle inequality in each block and summation, we have Σ_b(√μ_b−√π_b)²≤CΔ_x. If qΔ_x is smaller than a fixed sufficiently small constant, then μ_b lies between fixed positive multiples of π_b for *all* bins. Also ||f−πf||∞²≤Cq Var_π(f). In particular if

    q(Δ_x+ω_x²/w²) ≤ c' κ²,                                                     (6)

with a sufficiently small fixed c', (5) gives gap(K_x)≥c''κ², uniformly for **every** permitted choice at the same x. The variance comparison uses Var_μ(f)≤C Var_π(f) by testing the π-mean as a candidate. Since the spectrum is nonnegative, total variation from any initial bin at step L is at most C√q exp(−c''κ² L).

Fix 0<α and λ≥0 with ζ=4/5−α−2λ>0. Markov on the single field N^α(Δ_x+N^{2λ}ω_x²) shows that the ν-weight of bases failing the sufficient condition (6) at the worst scale q=⌊N^α⌋, w=N^{-λ}, is at most

    C κ^(-2) N^α [d² + N^{2λ} ∫ω_x²dν] ≤ N^{-ζ+o(1)}.                         (7)

Every remaining base satisfies the same bound simultaneously for all q≤N^α, all w≥N^{-λ}, all allowed partitions, all the finite local POVMs, and each eligible choice of the ordered two slots (the same collective defect works for them all). From *every* bin each of those frozen chains reaches TV N^{-D} in O_D(κ^{-2}log N)=N^{o(1)} steps. No regularity or covering estimate for the family of measurements is required. In particular with q≤N^0.1 and w≥N^{-1/3}, the exceptional mass is ≤N^{-1/30+o(1)}. This improves the base-forgetting necessity caution in `native_occupied_curvature_exchange_expander.md` (66de4411…): an individual arbitrarily selected base can still be exceptional. These are comparison chains of actual local records, not the unmeasured BGS quantum time evolution, and they do not prove broad F₂=o(N), signed Half, or weak Sine universality.
