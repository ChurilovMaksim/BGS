# Exact 41-adic moving-center elimination and static symmetric/antisymmetric seam formula for actual proper-period displacement interference

**Registry:** BGS-TRACE-1974. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Actual raw arithmetic companion.** Use the exact native proper-period subgroup fold (6) of [native proper period displacement exact cyclic difference fold](https://github.com/ChurilovMaksim/BGS/blob/main/mathematics/fixed-map/native_proper_period_displacement_exact_cyclic_difference_fold.md), fixed k≥2, m=kh on a positive compact Heisenberg band, literal odd tower N=41^n, τ=10^-80. Keep the same true Q=Ad U_N, T=(3,2;4,3), R=T^T, and actual broad adapted aperture G of radius 4096τN. We compute the entire moving-center subgroup in (6) exactly. In particular for **every** h and each fixed k relatively prime to 205=5·41 (especially k=2,3,4), the subgroup is trivial. The actual entire selected unmarked signed interference with displacement period dividing h is therefore a trace of a *single static broad difference monitor* at h, including a specified signed seam. In the half-clock case the seam is precisely the difference of the symmetric and antisymmetric broad-compression power traces, after exact scalar subtraction. This removes moving-center averaging but does not estimate those broad traces.

## 1. Exact center subgroup, including all composite arithmetic clocks

Let A=T^h, P_k(A)=I+A+…+A^{k−1}, and v_{41} be the valuation on positive integers. Define the nonnegative integer
\[
 b(k,h)=
 \begin{cases}
     v_{41}(k),&5\mid h,\\
     1+v_{41}(h)+v_{41}(k),&5\nmid h\text{ and }5\mid k,\\
     0,&5\nmid h\text{ and }5\nmid k.
 \end{cases}
\tag{1}
\]
Then for s=min(n,b(k,h)) the exact subgroup of moving centers is
\[
 \boxed{\ 
 \ker\big(P_k(T^h)\bmod 41^n\big)
   =41^{n-s}(\mathbb Z/41^n\mathbb Z)^2,\qquad
                  |\ker|=41^{2s}.
 \ }
\tag{2}
\]
Thus when gcd(k,205)=1 it is exactly {0}, independently of h; if 5|h and 41∤k it is also exactly {0}. More generally with fixed k and 5|h its center count is bounded by the fixed constant 41^{2v_{41}(k)}. When 5|k and 5∤h it can be larger; for any b₀>1+v_{41}(k), the clocks h in the band satisfying b(k,h)≥b₀ have count at most \(C_k N 41^{-(b_0-1-v_{41}(k))}+1\), by divisibility alone. This is a count of the actual arithmetic fold centers, not a phase-averaged surrogate.

**Proof.** The characteristic polynomial of T is t²−6t+1 and modulo 41 its two distinct roots are 10,37, mutual inverses and each of order 5. Directly
\[
            T^5-I=41 B,\qquad
             B=\begin{pmatrix}82&58\\116&82\end{pmatrix},
                     \qquad \det B=-4 .
\tag{3}
\]
Therefore T^d−I is invertible modulo 41 if 5∤d. For d=5u, the exact simultaneous matrix valuation is
\[
             T^d-I=41^{1+v_{41}(u)} B_d,\qquad
                     B_d\in M_2(\mathbb Z),\quad
                     \det B_d\not\equiv0\pmod {41}.
\tag{4}
\]
Indeed, if C=I+41^a D with a≥1 and D invertible modulo41, raising to a positive exponent l coprime to41 yields C^l−I=41^a D' with D'≡lD mod41 by the binomial theorem. Raising to the 41st power gives C^41−I=41^{a+1}D' with D'≡D mod41: the binomial coefficients for j=2,…,40 are divisible by41 and 41a≥a+2 for the last term. Iterate these statements from (3). No analytic p-adic exponentiation or assumption of simple spectrum modulo powers is used.

The commuting identity
\[
              (T^h-I)P_k(T^h)=T^{hk}-I
\]
now gives P_k(T^h)=41^{b(k,h)}C_{k,h} where C_{k,h} is invertible over the localization Z_(41) (integers with denominators prime to41): if 5∤h, T^h−I is a unit matrix and the numerator's valuation is exactly (4) or zero; if 5|h, subtract the exact scalar 41-valuations in (4), yielding v_{41}(k). The numerator and denominator unit matrices remain invertible in this localization, and their product is a unit matrix. The stated P_k is itself integral and reducing this unit factor modulo41^n is legitimate. Its kernel is exactly that of multiplication by 41^{min(n,b)}, giving (2). The simple modulo41 order claim in the proof follows either from (3) and characteristic polynomial or direct fifth powers and x≠1; prime 5 has no nontrivial proper divisor. This is the same split arithmetic as TRACE1458, here proved directly for the folded center polynomial.

## 2. Static cyclic seam and literal half-clock signed trace

When b(k,h)=0, write P=P_{0,j}, which is independent of j and h (the zero center). It projects onto all k-tuples of ordinary Weyl labels for which every cyclic consecutive difference belongs to G modulo N. Put
\[
             C_{k,N}=P Q^{\otimes k}P.
\]
The cyclic leg permutation S commutes with P, since the identical difference conditions are cyclic, and with Q^{⊗k}; therefore S commutes with C_{k,N}. The fold gives, on the true m=kh band,
\[
 \boxed{\quad
 \sum_{v\in G_h}\sum_{x\in G_m}
                   \beta_{N,m}(x+v)\overline{\beta_{N,m}(x)}
      =\operatorname{Tr}(S^{-1} C_{k,N}^{h})
           + O_k(N^{2k+2} m\epsilon_N(1+\epsilon_N)^m).
 \quad}
\tag{5}
\]
Here \(\varepsilon_N=2^{-\lceil64\tau N\rceil}\). Because each step in the cyclic block fold has the same zero-center aperture this is a single static finite matrix C_{k,N}, not a fresh clock-dependent operator. It holds simultaneously on all such h. Decompose the range of P into the exact eigenspaces S=ζ for ζ^k=1. These reduce C_{k,N}, giving the exact readout Σ_{ζ^k=1} ζ^{-1}Tr(C_{k,N,ζ}^h). In particular the all-identity Weyl tuple is a genuine fixed unit vector in the ζ=1 summand and contributes exactly one. This remains true without any nonstationary gap estimate.

For k=2 we have b=0 on the entire tower, for every h. The aperture is simply d₂−d₁∈G modN; G is symmetric, so the two cyclic conditions coincide. The seam S is the swap of the two adjoint-copy legs, not the physical generator-basis swap inserted in an unrelated averaged model. It has eigenspaces Sym and Alt on the tensor square of the N²-dimensional one-copy Weyl space. Let C_{+,N}, C_{-,N} be the restrictions of the actual C_{2,N} to the symmetric and antisymmetric parts of ran P. If b_N=|G mod N|, their dimensions are
\[
                \dim\operatorname{ran}P_\pm
                          =\frac{N^2(b_N\pm1)}2 .
\tag{6}
\]
Indeed each difference r∈G gives exactly N² ordered Weyl pairs; diagonal pairs r=0 contribute trace N² of S in this retained basis, and all other ordered pairs are in size-two swap orbits. The scalar vector I⊗I lies in the plus part and is fixed by true C and its adjoint, so \(C_{+,N}=1\oplus C_{+,N}^{\perp}\). On the actual W6 side v=0 mass is H_{2,N,m}=1+O(e^-cm) by TRACE1249. Subtract this, not a putative full same-geometric ramp, to obtain the exact asymptotic raw identity
\[
 \boxed{\quad
 \sum_{0\ne v\in G_h}\sum_{x\in G_{2h}}
                    \beta_{N,2h}(x+v)\overline{\beta_{N,2h}(x)}
       = \operatorname{Tr}[(C_{+,N}^{\perp})^h]
                      -\operatorname{Tr}[C_{-,N}^h]+O(e^{-c_\tau N}).
 \quad}
\tag{7}
\]
The error includes the true-versus-cut error of (5), which is exponential on a positive compact Heisenberg band, and the quantum pressure normalization of the zero displacement. Both broad matrices are contractions; neither is asserted normal, positive, or rapidly mixing. The left side retains the original actual full cyclic interference for exactly the selected nonzero periodic displacements. The sign between the two terms is essential. For example, summing over m=2h in the canonical band with its exact weight w(m/N), the normalized selected contribution equals
\[
 N^{-2}\sum_h w(2h/N)
          \big\{\operatorname{Tr}[(C_{+,N}^{\perp})^h]
                       -\operatorname{Tr}[C_{-,N}^h]\big\}+o(1).
\tag{8}
\]
This is a fixed finite broad spectral/resolvent difference problem, not an ensemble replacement or absolute norm sum.

### Exact primitive distinct-geometric retained-sector readout

In fact (7)–(8) remain valid with the left side restricted to mutually distinct primitive geometric orbits, at another exponentially small raw error. The analogous zero-center formula (5) after subtracting the v=0 mass has this same property for every fixed k≥2. Here is why the proper-period subgroup allows the **actual signed** repetition correction, rather than assuming an unconditional repeat bound controls a selected mask.

By the true W6 pointwise product modulus, each pair has modulus ≤C e^{−(H−κ)m} with literal κ≪H/6. For k≥3 we have h≤m/3. If one endpoint is improper its period divides d≤m/2; there are at most D_d D_h possible ordered pairs at this displacement subgroup. Summing over d and endpoint choice gives O(m e^{5Hm/6}) pairs, hence their entire raw absolute mass is exponentially small. A nonzero same-geometric pair has lag j, gcd(j,m)=g≤m/2, and for each v∈G_h the affine fiber of L^j−I has at most D_g roots; the same D_h D_g bound summed over lags is exponentially small.

For k=2, h=m/2. All improper endpoints of periods other than the possible h-period subgroup have d≤m/3 and the preceding absolute estimate still holds. If x∈G_h and v∈G_h then y=x+v∈G_h, and the same implication holds conversely. This whole mixed-orbit/improper block, **without** its zero displacement, sums exactly to
\[
       \left|\sum_{x\in G_h}\beta_{N,2h}(x)\right|^2
                         -\sum_{x\in G_h}|\beta_{N,2h}(x)|^2 .
\tag{9}
\]
The maintained exact W17 bound in TRACE684 ([physical native split line fejer bridge](https://github.com/ChurilovMaksim/BGS/blob/main/mathematics/fixed-map/physical_native_split_line_fejer_bridge.md) §W6), with d=h, m=2h, repetition p=2, and mark J=1, gives exponential signed suppression of the first factor's sum on this band (polynomial N prefactor absorbed). The second sum is exponentially small by D_h count and pointwise squared modulus. This uses the exact W6 repeated coefficient, not merely a corrected semiclassical approximation or an unrestricted imprimitive trace difference. For same-geometric distinct roots, the same lag fiber bound works unless gcd(j,m)=h, i.e. j=h. In that case y=L^h x and v=y−x∈G_h imply L^h v=v=−v, hence 2v=0; at most 4 choices each with fiber D_h. Their raw absolute mass is again exponentially small. Thus all removals, including overlaps, are bounded by an absolute exponentially small term except for the single whole repeated-block term (9), which is already signed exponentially small. We may remove (9) first and then take the positive absolute bound for remaining nonprimitive/same-orbit pairs; no subset of that signed term is inferred small by fiat.

Consequently on every half-Heisenberg subgroup k=2 the signed spectral difference in (7) is precisely the **retained distinct primitive** nonzero-displacement subgroup interference up to e^{-c_τ N}, not merely a full-root surrogate. More general fixed k has the same deletion with the stronger direct absolute argument when k≥3. The canonical selected normalization (8) and all structural conclusions remain unchanged.

## 3. Boundaries

This arithmetic companion eliminates the moving-center issue for the literal half-clock subgroup, leaving the true static broad mixed-sign monitor rather than the standard exact total-hop or same-sign broad monitor. TRACE1964 proves a uniform exact affine mixed-sign row gap, not its broad union. The signed difference in (7) could in principle be much smaller than the two individual broad traces; neither gap nor power-trace cancellation is claimed. The signed scalar full pin includes all displacements v in G_m, not just v∈G_h. Consequently these exact readouts are actual structural progress and a specific remaining static problem, not a proof of the unmarked BGS canonical limit or of raw O(1) suppression for unrestricted dense pairs.

**Dependencies.** Exact proper-period displacement fold (6); TRACE1458 split 41 arithmetic (here elementary matrix-lift proof); TRACE1249 normalization and pointwise modulus, TRACE684(W17) exact signed half-period repeat; TRACE1964 exact narrow affine restriction boundary. Companion finite arithmetic and seam controls only, no analytic broad-gap claim.
