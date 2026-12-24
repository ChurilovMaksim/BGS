# Signed hard-core replacement of all macroscopic primitive multiplicities in the actual triangular ratio

**Stable claim:** BGS-TRACE-1215

Theorem. Literal native U_N, N=41^n, fixed τ=10^−80, zero characteristic, exact W6 primitive monodromy T_{γ,N}, and the exact direct/reflected triangular finite representation already audited. Fix B>0 and δ>0. In every positive represented primitive ratio retain its original full Fredholm factor for periods d<δN or d>BN, and for δN≤d≤BN replace the whole factor
   det(I−C^d T_γ)/det(I−A^d T_γ)
by
   1+(A^d−C^d) β_γ,   β_γ=Tr T_γ.                         (1)
Do the conjugate version on the negative side. This removes ALL same-orientation primitive marker multiplicities ≥2 on the selected macroscopic primitive periods, including arbitrary numerator/denominator overlap, while retaining actual complex β phases. No closure of a probabilistic surrogate is assumed. For every integer 1≤m≤BN, the resulting selected triangularly represented mixed source derivative differs from the actual full |Tr U_N^m|² by O_{B,δ}(exp(−c_{B,δ}N)), uniformly. Its similarly hard-core truncated primitive-matched part differs from the already evaluated K_match(m)=min(m,N)+O_B(1) by exponentially small error. Hence the difference of unmatched parts also changes only exponentially little, including every interaction with the unmodified short-period factors. This is not the claim that the remaining distinct macroscopic primitive phases cancel; all unmatched complete BGS remains open.

## 1. Exact signed quadratic primitive sum at macroscopic period

Use physical W6 repetition identity from the audited exact W6 Fredholm note, and the explicit signed repeat estimate W17 of mathematics/fixed-map/physical_native_split_line_fejer_bridge.md §W6. Its proof is the odd-dimensional deck-phase and auxiliary integer-dimension Wiener identity, independent of the split-line arithmetic in the surrounding 7-adic discussion; consequently it applies without modification on the actual 41-adic tower. For every d≥δN, d≤BN and e|d, take m_0=2d, p=2d/e (e<m_0). With J=1, W17 yields
  |Σ_{X∈G_e} β_{2d}(H_conj X)|≤C (2d/e)N exp(−c(2d−e)),
  c=0.5 log(3+2√2)−.001>0,
on this fixed upper clock band; its actual Wiener error bound uses m_0/N≤2B, so constants may depend on B. Here β_{2d}(root) is the exact W6 rooted monodromy trace, including winding and Maslov phases, and on an exact-period-d orbit equals Tr T_γ² by the exact repetition theorem. Möbius inversion over e|d isolates least period d, then divide by d cyclic root copies. Since e≤d, the bound is a polynomial in N,d times exp(−c d); uniformly on the macroscopic band the polynomial is absorbed into a smaller exponential in d. Thus
              |Σ_{γ:d} Tr T_γ²| ≤ C_{B,δ} exp(−c_1 d).       (2)
No assumption on individually independent primitive phases is involved.

Additionally GC exact ground/residual splitting (prior audited W6 note §1) gives T_γ=ground plus transverse with mixed products zero, ground eigenvalue α of modulus Λ_γ^−1/2 exp(O(d/N²)), and residual B_γ trace norm ≤C |α| (.175)^d. Thus β_γ=α+Tr B_γ, and
 |β_γ²−Tr T_γ²| ≤2|α| ||B_γ||_1+||B_γ||_1²+||B_γ||_1||B_γ||
 ≤C Λ_γ^−1 exp(Cd/N²)(.175)^d .
Sum with Σ_{γ:d} dΛ_γ^−1≤C to conclude also
              |Σ_{γ:d} β_γ²| ≤ C_{B,δ} exp(−c_2 d).          (3)
For k≥3, the absolute estimates are enough:
   |Tr T_γ^k| ≤C ρ_γ^k, |β_γ|≤Cρ_γ, ρ_γ=Λ_γ^−1/2 exp(Cd/N²),
with no C^k loss for Tr powers (previously audited), and |β_γ|^k≤C^kρ_γ^k. The summed cubes Σ_{γ:d}ρ_γ³≤C 5^−d/2 exp(Cd/N²)/d.

## 2. Aggregate positive ratio perturbation on a fixed disk beyond unit radius

Define the actual positive germ Q(A,C)=D_U(C)/D_U(A). Let Q_hc use (1) at selected periods, otherwise exact W6 primitive factors. Because every primitive factor is indexed by its formal powers and there are finitely many orbits of bounded period, this defines an exact formal ratio germ first. The substitution is made before any center projection or degree reflection. We will bound its multiplicative aggregate correction.

For a primitive of period d put a=A^d,c=C^d. For |A|,|C|≤R>1 fixed sufficiently near 1, d≥δN large, the exact local log series converge uniformly: ||T_γ||≤.415^d and |a−c||β_γ|≤2 C R^d ρ_γ are exponentially small. Therefore
 log[det(I−cT_γ)/det(I−aT_γ)]
     = Σ_{k≥1}(a^k−c^k)Tr T_γ^k/k,
 log[1+(a−c)β_γ]
     = Σ_{k≥1}(−1)^{k+1}(a−c)^k β_γ^k/k.
Their first-degree terms coincide exactly. Their signed quadratic aggregate difference at fixed d is a linear combination of (2),(3) with coefficient moduli ≤C R^{2d}. Choosing R near1 keeps it exponentially small in d. All k≥3 differences on the full bidisk sum absolutely: by the uniform monodromy bounds and the geometric k-tail for d large, per primitive ≤C R^{3d}ρ_γ³; after summing γ and using §1, this is ≤C exp(−c_3 d) for R^3<sqrt5 and N large. In particular the aggregate log correction
   H_N(A,C)=Σ_{γ:δN≤d≤BN} [log(1+(A^d−C^d)β_γ)
          −log det(I−C^dT_γ)+log det(I−A^dT_γ)]
is uniformly analytic on the fixed bidisk R>1 and bounded there in absolute value by C exp(−c_4 δN). The signs here are exactly log hard minus log full. Q_hc=Q exp H_N as formal germs and analytic on any strictly smaller disk within |A|<1, by the exact actual Fredholm determinant identity. All terms of H have nonnegative total degree, constant zero; H(A,A)=0. By Cauchy on a fixed smaller radius >1, the entire coefficient absolute ℓ¹ norm of exp H−1 is O(exp(−c_4 δN)) after reducing c_4 if desired. Only selected periods up to BN are needed; periods >BN cannot enter any retained clock via triangular reflection.

## 3. Subexponential full physical coefficients and exponential triangular stability

For the actual unitary D_U, at every fixed 0<r<1, its log power series obeys uniformly |z|≤r
 |log D_U(z)|/N ≤ Σ_{k≥1} r^k |Tr U_N^k|/(Nk) →0
by dominated convergence: unitarity gives |Tr U^k|≤N, and every fixed-k normalized trace→0 by the actual all-time short pressure envelope TRACE-113 (or exact W6 stationary trace for fixed k). The same is true for the reciprocal log. Thus Q(A,C) on the fixed bidisk |A|,|C|≤r has sup exp(o_r(N)), and its coefficient absolute sum within total degree ≤BN has bound
   O_B(N²) r^−BN exp(o_r(N)).
For any ε>0 choose r sufficiently close1 but fixed with B log(1/r)<ε; eventually this norm is ≤exp(2ε N). The same bound holds for the coefficientwise conjugate negative ratio. No asymptotic radius near unit circle or unproved lower bound on |D_U| is used.

Because powers are nonnegative and reflection can only increase balanced clock, we may truncate each positive/negative total degree at floor(BN) throughout. By §2, the norm of each positive ratio difference Q_hc−Q after truncation is at most exp(2ε N)·C exp(−c_4 δN). Choose ε<c_4 δ/20, say. When multiplying positive and negative ratios, take the difference of products by distributing this error once (and the other ratio norm exp(2εN) up to a bounded factor). The norm after center extraction is no larger, since one merely retains equal positive and negative total degrees p≤BN and reindexes A^i C^r B^j D^s as x^pT^rT'^s. Thus all coefficients in this center-balanced ratio difference have total absolute norm exp(−c_5 δN) through p≤BN.

Apply the triangular H_N direct and reflected representation exactly as in the previous theorem, also to the modified formal germ. Retained numerator degrees ≤N on both images and output clock ≥input p, so the derivative at any fixed output m≤BN is bounded by at most 2N² times this coefficient norm. Consequently the stated uniform exponentially small full source derivative error follows. The actual ratio before modification is exactly the physical |Tr U^m|² after this projection (self-inversive physical determinant); the modified germ is NOT assumed self-inversive, but is fed into the SAME represented projection. This controls every interaction of removed multiplicities, without estimating individual multiorbit products by absolute mass.

## 4. Matched part and conclusion for the unmatched term

The identical-primitive matched factor G_γ(x,T,T') from the earlier audited proof has per primitive exact coefficient k=1 as x^d(1−T^d)(1−T'^d)|β_γ|². The hard-core selection replaces it by exactly 1 plus that term, for selected d. On a fixed tridisk |x|,|T|,|T'|≤R_*>1 sufficiently near1 the higher matched powers and the quadratic log errors cost O(R_*^{6d}ρ_γ^4) per primitive, and large-d factors are all nonzero there. The sum of log ratio differences over δN≤d≤BN is therefore O(exp(−cδN)) on fixed radius, by stability sum and extra Λ^−1≤5^−d. The multiplicative matched correction minus1 has absolute coefficient norm exponentially small by Cauchy as in §2. The previous trivariate matched factorization Z_match=R L_light exp E_heavy gives through x-degree BN coefficient absolute norm O_B(N²) (R row expansion has O(N²) total terms, light has bounded ℓ¹, heavy exp norm O(1)). Thus its triangular derivative perturbation likewise exponentially small. Alternatively the same conclusion follows directly from the per-clock shift formula and trivial polynomial bound on its multipliers.

Subtract the hard-core matched result from the hard-core full result: the remaining unmatched part now has no repeated marker degree on either orientation for any primitive period δN≤d≤BN. A long primitive can occur once on both orientations (matched) or once on one side (unmatched); shorter periods retain every actual Fredholm multiplicity. This is a rigorous macroscopic **signed exclusion of all long repeated primitive multiplicities** in the complete triangular representation, not an actual upper bound on the magnitude of the remaining unmatched part. Aggregation of the removed sector is essential: the sum of absolute individual square weights at period d is of order 1/d, not exponentially small; cancellation comes from exact W17 at doubled level.

Relation to previous work: old scalar numerator determinant cutoff in conditioned_pseudoorbit_cutoff_20261130.md and fermionic_pseudoorbit_cutoff.md used ground scalar Euler factors, finite determinant degree cutoff and conditioned pseudo-orbit numerator cancellations; it did not justify hard-core replacement of the complete positive/negative RATIO including denominator and numerator-denominator overlap after exact triangular reflection. TRACE1132/1148 removed signed imprimitive trace repeats, not these all-degree pseudo-orbit ratio terms. Here the new signed replacement uses the actual W6 full monodromy, explicit signed squared repetition estimate (2), and subexponential coefficient stability of the physical inverse determinant at fixed radius. It does not assert any new result for the generic unbalanced macroscopic primitive single occurrences.

## 5. Mesoscopic improvement: hard-core cutoff C_B N/log N, not δN

The preceding theorem strengthens to periods d≥M_B N/log N (up to BN), for a sufficiently large fixed M_B depending only on B and the native map, with uniform derivative errors O_B(exp(−c_B N/log N)). All actual signed long-repeat estimates and interactions are retained. Here is the quantitative coefficient-control improvement needed.

Use the actual short-trace pressure envelope TRACE-113, |p_h|≤C a^h with fixed a>1 all h,N sufficiently large. Fix a small κ>0 with κ log a<1/2, and set K=floor(κ log N), r=exp(−1/K). The Fejér kernel
 F_K(t)=Σ_{|h|<K}(1−|h|/K)e^{iht}
has height ≥c K for |t|≤c'/K. For actual eigenangles θ_j, the exact convolution sum Σ_j F_K(t−θ_j)≤N+2Σ_{h<K}|p_h|≤2N at large N by the pressure envelope. Therefore every angular arc of length 1/K contains ≤C N/K eigenangle labels (cover by a fixed number of the lower-kernel arcs). This cap holds uniformly in position.

Choose a fixed smooth χ:[0,∞)→[0,1], χ=1 on [0,1/2], χ=0 on [1,∞). In
 log|D_U(r e^{it})| = −Σ_{h≥1} r^h Re(e^{iht} p_h)/h
(up to replacing sign of t/angles, immaterial), separate coefficients with χ(h/K). Their contribution in absolute value is ≤C Σ_{h≤K} a^h/h≤C'a^K=o(N/K). The tail is a sum over actual eigenangles of the scalar kernel with real Fourier coefficients
 b_h=(1−χ(h/K))e^(−h/K)/h = K^−1 φ(h/K), h≥1,
 φ(u)=(1−χ(u))e^−u/u, smoothly zero near u=0. Extend b_h=0 for h≤0. Then Σ|b_h|≤C, and Σ|b_{h+2}−2b_{h+1}+b_h|≤C/K² by the integral second-difference formula and integrability of φ'' (each scaled interval overlaps at most twice), with no jump at h=0. Twice summation by parts gives
 |Σ_{h≥1} b_h e^{iht}| ≤ C min(1, [K dist(t,2πZ)]^−2).
The absolute sum of this kernel over any translated actual eigenangle configuration is ≤C N/K: partition angular distances from the center into shells j/K to (j+1)/K, each containing ≤C N/K labels by the exact Fejér cap, then sum the bound C/(1+j)^2. Consequently
          sup_t |log|D_U(r e^{it})|| ≤ C N/K.               (4)
This is a bound for the modulus, sufficient for both D_U and its reciprocal; no imaginary branch control is required. It follows that the maximum modulus of Q=D_U(C)/D_U(A) on |A|,|C|≤r is ≤exp(C N/K) by separate maximum principles (the reciprocal analytic for |A|<1). Cauchy gives the total absolute positive-ratio coefficient norm through degree floor(BN) ≤O_B(N²) exp[(C+B)N/K], hence ≤exp(C_B N/log N) after adjusting constants. This directly improves the fixed-r subexponential result of §3.

Let D_min=ceil(M_B N/log N). If D_min>BN the replacement is empty; for N large it is not. The W17 proof quoted in §1 applies uniformly to m_0=2d≤2BN and e|d: its explicit Wiener bound uses m_0/N bounded above, not a lower fixed macroscopic fraction. Thus the signed square bound after Möbius inversion now still costs only a polynomial in N times e^(−c d) for each d≥D_min, absorbed into e^(−c' d) since D_min≫log N. All fixed-radius higher-order logarithmic estimates of §§1–2 are unchanged, and the replacement exp H−1 coefficient ℓ¹ norm is ≤exp(−c'' D_min). Multiply by the quantitative bound exp(C_B N/log N) for each orientation, choose M_B large compared with C_B/c'', then center extraction and at most 2N² derivative amplification again cost only exp(−c_B N/log N). The matched side proof uses only polynomial growth, so also remains exponentially stable on this mesoscopic scale. Therefore both full and unmatched represented derivatives may be reduced to hard-core multiplicities on every period d≥M_B N/log N. This extends previously fixed δN result to a shrinking fraction of Heisenberg scale, while leaving the dominant distinct signed primitive interference open.

Independent Annular audit §§1–4 PASS; §5 quantitative cutoff improvement awaiting separate audit.
