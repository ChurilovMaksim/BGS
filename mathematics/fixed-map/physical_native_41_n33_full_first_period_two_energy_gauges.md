# Full first rare-period return for the literal 41-adic map

**Claim ID:** `BGS-TRACE-825`.

Literal p=41,N=p^33,T=5p^32,s=N10^-80, original zero-character U=e^(isA)M, M^T=ωI. With the finite J200 corrected-static comparison and signed coefficients in the accompanying antecedent proof, the result is
 1−Re(conj(ω) tr_N U^T) < .0751.
This controls the full original trace at one fixed period. It gives no comparison with CUE at this dimension and no fixed-strength asymptotic.

## 1. Antecedents and exact scalar

See the [deterministic hard-band antecedent](physical_native_41_n33_first_period_hard_band_antecedent.md).
Use the hard J200 physical-to-short-H one-step nuclear comparison and uniform H-space correction comparison proved in the accompanying antecedent note (retained correction output radius M=5). For each q the bare spectral projections with all their multiplicities are relabeled into consecutive integers R_q relative to the cut; D_q=2π R_q. Then e^(iD_q)=I, and M=μ_q e^(iD_q/T) with μ_q^T=ω for EVERY q; moving q changes neither the physical scalar nor the underlying projections. Let V be the CYCLIC hard J200 linear matrix sT times summed native A_h, and V' the matrix after opening at q. The hard physical comparison yields the corrected static D_q+V'_q+E'_q, ||E'_q||₂<.0091 uniformly q. The physical-to-corrected trace loss at T is bounded pointwise by a uniform part plus a sum of nonnegative cut charges e_old(q) with mean of whole loss <.006804. The antecedent bound .088436 at k13 scales at k1 as .088436/13 because each static unitary Duhamel term has exactly elapsed m/T (initial base term charged at 14 and multiplied by 13/14). [TRACE-813](physical_native_41_n33_full_M_orbit_local_trace.md), §§5, 8 and 9, permits reselecting q by averaging the SUM of nonnegative charges; earlier proof's seam optimality is never used in a separate step.

The exact cyclic signed Born result established in the accompanying antecedent note is ||B0||₂<.081166 and |tr_N(V0 B0)|<10^-21. Here V0 is the zero mode of V, Vo=V−V0, K_h=−V_h/(2πh) for 0<|h|≤200 (skew), and B0=E0([Vo,K])/2. It is an antecedent about a coefficient, not about the finite-time trace.

## 2. First gauge and how it treats the seam
All norms normalized. Put Co=[Vo,K], Cd=[V0,K], B=Co/2+Cd, all cyclic. For each q open K and V at the same seam. Bare energy differences on retained entries are exactly 2πh, so [D_q,K'] = −Vo'. Let α_t(X)=e^(−tK')X e^(tK'). Integration by parts of the D and offsite V pieces gives exactly
 α_1(D_q+V') = D_q+V0+ ∫₀¹ α_t(t Co_open+ Cd_open) dt,
where Co_open=[Vo',K'], Cd_open=[V0,K'] are literal products (not assumed equal to opening the cyclic products). Replace these by the CYCLIC Co,Cd inside the exact integral, in nuclear norm; cut charge at most
 ||K||₂ ||Vo−Vo'||₂ + (||Vo||₂+2||V0||₂)||K−K'||₂.
For an h-mode the cut splits exactly |h| out of T seams per directed phase block. Orthogonality of matrix blocks bounds mean squared crossing HS by J/T times total squared HS, for both Vo and K; no HS bound or operator norm on a seam commutator is used. Now compare α_t on the cyclic matrices to identity by [X,K'] nuclear ≤2||X||₂||K||₂. The exact t and 1 integrals give remaining uniform nuclear cost
 R3=||K||₂[(2/3)||Co||₂+||Cd||₂].
This is an exact integral estimate, independent of ||D|| or ||K||∞, not a series approximated at third order. Open resulting cyclic B after this comparison, costing mean nuclear ≤sqrt(2J/T)||B||₂ since its bandwidth is 2J. Altogether D_q+V' is compared to D_q+V0+B'_q with uniform bound R3 and new nonnegative seam cost s(q) of mean <1.15e−25.

## 3. Second gauge: drain only higher-output B
Keep |h|≤3 (including zero) of B, and solve [D_q,K2']=−B'_{>3} with skew opened K2 given by dividing high modes by −2πh. The second exact conjugate has difference from H_small,q=D_q+V0+B'_{≤3} bounded in nuclear norm by
 R2 = ||K2||₂ [2||V0+B||₂+||B_{>3}||₂].
For D this follows from its second integral remainder after the exact first commutator, for V0+B' from its first integral. All opened HS bounds are ≤cyclic. Since the exponential of D_q is identity, unitary HS Duhamel gives
 1−Re tr_N exp(iH_small,q)=½||exp(iH_small,q)−I||₂²≤½||V0+B'_{≤3}||₂²≤d_short.
Here the small cubic inner product tr_N(V0 B0) is charged and nonzero modes are HS orthogonal to V0. No out-of-band term is removed silently: the two integration errors and cut terms account for all.

## 4. Certifying nonzero modal sums, with finite harmonic masks before absolute values
Let 0<|ν|≤400. For Co the Fourier mask is I_ν={h: 1≤|h|≤200, 1≤|ν−h|≤200}; for Cd it is {ν} if |ν|≤200, empty otherwise. Let S=Σ_{h∈I_ν}(2πh)^−2. For a fixed ordered raw pair the exact mode kernel is the cyclic output-ν projection of [W_{S^d a},W_b] weighted by Σ_{h∈I_ν} e_T(−hd)/(2πh), times s²T c_a c_b. This exact mode expansion follows from doing the common clock sum ([TRACE-813](physical_native_41_n33_full_M_orbit_local_trace.md), §8); the actual mask has no wrap.

For a regular primitive output, depth-zero orbit multiplicity ≤2 and raw commutator modulus≤2 give squared cap 8S. At tangent depth r=1..16 (using r=16 for deepest singular branch), a norm fiber has at most two complete branches of length p^r (full quadratic-root law in TRACE-813 and the accompanying antecedent proof). Moving along one branch by d→d+T_{33−r}k changes the output by a Cartan advance T_{33−r}θ k, θ=uz/(uz+x) mod p^r for split raw pair (u,v),(x,y) at tangent anchor z. Indeed the output first-coordinate quotient is 1+p^(33−r)ηθk, its norm is unchanged, and both coordinates are units; the projected Weyl scalar is e_{p^r}(νθk). Commutator slopes are ±ρ=±η(uyz+xv/z)/2. Branch summation before absolute values restricts the signed input h to h≡νθ±ρ mod p^r. On the full tangent progression mod T_r, Parseval has no alias. Cauchy over at most two branches and two commutator signs gives additive squared cap (4p/5) Σ_{±}Σ_{h∈I_ν: h≡νθ±ρ mod p^r}(2πh)^−2. Valuation depth strata fix different norm fibers except t≥16 already grouped; total regular cap is the sum with base. Replay checks modular slope equations at all 316 accessible native raw tangent pairs to precision p^16. No-tangent pairs have only base 8S. Global Weyl orientation reverses only the ± commutator phases, while opposite Fourier convention reflects h and ν together.

For exact inverse alignments (36) the opposite reciprocal lag roots differ by a minus times a Cartan rotation and cannot share their finite odd-order orbit. Thus exact orbit multiplicity-one, with depth e output norm-squared p^e/T or zero if p^e∤ν. Since 0<|ν|≤400<p², all allowed depths are 0 and possibly 1. Primitive squared cap is 4S, divided square cap (4p/5)S only when p|ν: count the full depth-one progression of density1/5 by Parseval, no alias, and multiply by p. Regular outputs are always primitive, so sum regular and inverse primitive bounds by triangle inside the primitive class, sum inverse divided bounds within divided class, and then combine the two by exact HS orthogonality. The separate ν=0 cap is the audited joint signed Born limit above.

## 5. Final comparison and exact replay

The [exact rational replay](../../computations/verification/replay_native_41_n33_J200_first_period_two_energy_gauges.py) uses a Machin strict π floor, outward rational roots and integer checks on native modular slopes, complete masks and spectral transport constant. Displays decimals only after comparison guards. Recorded caps:
- K<.044002529, Co<1.192788, Cd<.055872, B<.616381.
- R3<.037449; R2<.007438; d_short<.021381. Combined pure hard static loss <.0664 plus cut.
- Added cut mean <1.15e−25.

Earlier corrected matrix H_q is pure D_q+V'_q plus E'_q with uniform normalized HS <ε=.0091. Apply the SAME two pure skew gauges to this corrected model, making its exact form H_small,q+E''_q+R(q) with ||E''_q||₂<.0091 uniform and nuclear ||R(q)||₁≤R3+R2+s(q). Compare the unitary exponentials with and without E'' by HS Duhamel, giving chord distance ≤ε on the real normalized HS unit sphere. Their real component α≥1−d_short can decrease at worst to α(1−ε²/2)−ε sqrt(1−α²) by resolving along original vector and its orthogonal complement. Here α is the lower bound for SHORT model, not an already degraded corrected trace. Add the separate nuclear remainder linearly by unitary Duhamel, plus the old physical-to-corrected trace difference. Choose q minimizing summed nonnegative cut functional. The guarded combined result is
 1−Re(conj(ω)tr_N U^T)
 ≤ 1−(1−d_short)(1−ε²/2)+ε sqrt(2d_short−d_short²)+R3+R2+.006804+E_q(s(q)) < .0751.
The independently replayed exact upper bound is .07498357860996548 (the decimal is displayed after exact guards). No second-clock value is used.
