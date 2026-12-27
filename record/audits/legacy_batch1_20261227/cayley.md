# Independent historical review: CAYLEY-001–004

Snapshot: main 91d25a6b. Existing prior historical review already resolved part of CAYLEY-003; this review does not claim it as new. No externally refereed status and no complete Lean formalization of imported analytic inputs is claimed.

## CAYLEY-001 — PASS within exact scope

The map from admissible off-diagonal x,y to u,v satisfies (u-v)y=1-v; conversely nonzero u,v not equal to 1 and u != v yields nonzero y,x and neither is 1. The inverse d=(u-1)(v-1)/(v-u) follows algebraically. If u=v then the relation forces u=v=1, giving the weighted diagonal count p−2.

Independent derivation of the coupled total: for each H-coset A set n_A equal to K except n_H=K−1. The off-diagonal key multiplicity in two cosets is n_A n_B−1_{A=B} n_A. Inversion preserves these coset sizes. Thus ordered off/off sum equals S²+S−2T with S=Σ n_A²=K(p−3)+1 and T=Σ n_A³=K²(p−4)+3K−1. Add two ordered mixed blocks 2(p−2)(K−1)(K−2) and the diagonal block (p−2)². Expansion gives exactly the stated polynomial. Character averaging follows orthogonality; for a real distribution B, Parseval and nonzero-frequency means give Var Σ4 = p Var_{t≠0} B(t). This is not a local-statistics proof.

Current Lean files are finite (53,13), including two native_decide declarations in FourthMoment. The general algebra is covered by the draft universal module in this packet, which is not compiled yet. General cardinality/equivalence and Fourier identities are still not Lean-formalized.

## CAYLEY-002 — PASS within exact scope

The Cayley difference identity yields the inversion permutation on nonzero differences and energy subtraction E_+(A)−|A|². The PGL2 formula is inversion of c(h')=c(h)−x; explicitly exclude its zero denominator in human mathematical prose (a pole is not an element of H). Characteristic-zero Chowla cotangent independence is the cited external theorem; the cross-polytope argument is elementary and sound: a nonzero sum of two signed coordinate vertices uniquely determines its unordered summands, while zero is exactly the opposite-vertex case. Clearing denominators verifies the ten-term polynomial with sum of absolute coefficients at most twelve, hence the integer resultant bound and exceptional-prime cutoff. Above cutoff the inversion-swap has n fixed antipodal pairs and n(n−2) other ordered pairs, giving n(2n−3). K=11,13 exact exceptional sets are finite and not newly enumerated here.

CayleyEnergy.lean checks five designs only; two K=23 energy declarations still rely on native_decide. Universal field identities and the explicit collision numerator are in the uncompiled proposed module, not the full arithmetic cutoff.

## CAYLEY-003 — PASS, after earlier historical correction

Re-read pinned arXiv:1504.01354v2, Theorem 2, p.2 (visual PDF check confirms degree-at-axis condition is ≥1, not strict >1 as OCR may imply). In the strict size window the bilinear determinant −4 is nonzero; the t=−2 exception maps to t=2 under central negation, and t=2 is bidegree (1,1), linear total degree, with nonzero constant and nonconstant axis. Every nonzero good fiber in H² contains exactly one extraneous (1,1) relative to A²; the zero fiber has mass K−1 exactly. The existing HistoricalProofKernels.cayley_energy formalizes the final real inequality; VM theorem is external. The recent coefficient improvement 34 to 32 is already correct and should not be repeated as a new result.

## CAYLEY-004 — PASS, with metadata clarification

The quadratic in y is primitive over the x-ring: its leading coefficient is nonzero scalar times x and its middle coefficient at x=0 is 1−sigma ≠0. The squarefree quartic discriminant furnished by the maintained symbolic identity therefore proves irreducibility in the polynomial ring (there is no vertical content factor). The quartic has four simple finite roots; odd characteristic gives a degree-two separable cover. Genus one of its normalization equals arithmetic genus (2,2), so the projective curve is smooth. On the four toric boundary points the equations restrict to the two endpoints; explicit first derivatives are nonzero and show coordinate valuations (±1,±1), which span rank two and exclude a subtorus translate. With degree-two projections and K | p−1, coordinate K-th powers retain nonzero differential. Re-read Corvaja–Zannier publisher PDF Theorem 2 and Corollary 2, JEMS 15 (2013), pp.1929–1930: https://ems.press/doi/pdf/10.4171/JEMS/409. Substitution (K,K,2,2,chi=4) yields the stated maximum; no residual size assumption. The diagonal component count loses exactly gcd(2,K) adjustment as stated: Σ_{rho≠1} #{x∈H: rho x²=1}=K−gcd(2,K). Restoration subtracts four zero-zero points per ratio pair. Integer bound also verified at K=2 (no nontrivial ordered pairs or off-diagonal ratios).

CayleyCurveEnergy.lean is finite (53,13,10). Its header cites the earlier VM route; clarify that the current registered global CAYLEY-004 relies on CZ, not VM. Its general geometry and external theorem are not Lean-certified.

## Reproduction and limits

Run verify_cayley_independent.py with ordinary Python. It independently enumerates all original ordered pairs for 135 designs, odd primes through 79, every subgroup order including 1 and 2. It uses multiplicative coset grouping to check the coupled total, independent Cayley difference transform, exact extended ratio total/diagonal/restoration and integer global bound. PASS on this machine (max K=78). No randomized floating checks. The draft CayleyGeneralAlgebra.lean uses generic field and integer ring identities, contains no new axioms, sorry, or native_decide; no Lean executable was present locally, so CI must compile exact bytes before marking it formally checked. Imported point bounds, Chowla independence, uniform counting/Parseval and complete genus proof remain independent mathematical (not Lean) components.
