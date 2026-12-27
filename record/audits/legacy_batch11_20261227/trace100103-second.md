# Independent proof and exact replay audit TRACE100–103

Object throughout: auxiliary symplectic Fourier phase ensemble, odd prime p, dimension N=p^{2d}, iid diagonal uniform phases. NOT the literal fixed-kick map, not full higher-defect trace sum. No repository edits. Independent algorithms written in this directory, all relevant scalar / combinatorial tests pass. Full historical sparse-graph generator and channel engine also rebuilt in isolated /tmp and reproduce archived data byte-identically; this latter rerun is reproduction of original implementation, not a second algorithm.

## TRACE100 — recommend proved (computer-assisted, fixed m≥17)

Exact phase occupation formula: for fixed retarded cycle σ, sum over advanced permutations matching occupations with inverse product block factorial; convert advanced σ-conjugate to an m-cycle τ (m cyclic roots). Invert collision partitions via Möbius to obtain a_Π product defined by log F(z), F=Σ z^n/(n!)²; Gauss evaluation exact over p using alternation rank. The rank restriction bound follows by deleting codimension c hyperplanes each reducing skew rank by ≤2. Cumulant bound: tF''+F'=F, H=F'/F=Σh_n t^n, h0=1, h_n=−(Σ_{i+j=n−1}h_i h_j)/(n+1), signs alternate, |h_n|≤1, |a_n|≤(n−1)!; sum over all partitions bounded by number m! of permutations. Thus after cancelling h=1,2 remainder ≤m* (m−1)! *m! /N³.

Minimal-core bound: active row basis 2g rows supports ≤8g columns; c_C active equality codimension, g−s≤c_C; passive nontrivial labels t≤2(c−c_C); q≤6g+2h≤8h. Removing passive singletons contracts common directed paths (for odd p, no spurious zeros of entries ±1,±2); preserves rank and collision weights, common-edge stars/bars with cyclic marking gives m/q binomial(m−q+e−1,e−1). e=0 allows only m=q. For h2, q≤16, g≤1 gives q≤10; g=2 has maximal rank drop and no passive label.

Independent reconstruction of rank-four open lemma: a common oriented edge endpoint a is active degree2 (one common in/out edge removes two of four incidences, nonzero row with sum zero forbids degree1). In symplectic rank-four realization, all v_i outside its two neighbours b,c lie in v_a^⊥, whose restriction has rank2. Let C be nonzero rows of restriction, R isolated. q_C≤8; each R has exactly two neighbours b,c, hence |R|≤4. If q_C=8, rank2 graph complete multipartite and degree≤4 forces K4,4; all internal degree4, no σ edges to complement, contradiction to σ being one cycle. If q_C=7, graph K3,4, internal degree≥3, and |R|=4 saturates b,c and again disconnects σ; hence |R|≤3. Remaining q_C≤6 immediate. Thus q≤12, and m≥17 excludes all closed cores. Prime-transfer proof valid: any nonzero rank≥6 over Q admits nonzero principal Pfaffian of order6 containing fixed nonzero degree2 row (take nonzero partner 2×2 pivot and skew Schur complement). Expansion has ≤2 products each 4-Pfaffian magnitude≤12 since entries ≤2; witness≤24. Rank≥4 witnesses ≤12; pair compression order4 Pfaffian≤24, zero compressed at c2 tests entries ≤8. Therefore p≥29 stable. p3,5,7,11,13,17,19,23 enumerated separately. First-order cancellation inherited elementary rank2 classification, also follows from neutral/first defect enumeration.

Fresh independent direct C++ open_hist.cpp fixes standard σ and enumerates **all** (q−1)! advanced cycles q=3..12 over all nine primes, with Gaussian row elimination and explicit partitions of c≤2; no historical orbit-reduction or Pfaffian filter. Every exact row matches old table. p3 deviations reproduced; symbolic polynomial in m identically 0 for p29 and p3, hence all fields. Recommend proved, CA with universal prime transfer and fixed-m scope; no Lean proof of general theorem.

## TRACE101 — recommend proved (analytical structural fixed-defect theorem)

Independent derivation: incidence K=B diag(w) Cᵀ, signed and unsigned oriented incidence matrices ranks q−k and q−b, Sylvester bound rank K≥2q−k−b−M, thus n2+n3/2≤2g+k+b. Common edges among active vertices form matching at degree2 endpoints. Within connected merged cluster, restrict by c_C active identifications, and the map from radical to quotient V/L has rank≥k−1 (independent constants on initial components). On quotient by radical, codimension is c_C−r0; rank drop ≤2(c_C−r0). Obtain u=c_C−(g−s)≥k−1 and j=g+u+t. For a cluster ℓ common incidences even: all crossing cycle edges common, directed cycle crosses each cut even number; internal common count two. e_i=ℓ/2+t (passive mixed vertices each counted one), ℓ/2≤g+k, hence δ_i=2j−e_i≥j−1. Pure passive block size b≥2 has j=b−1,e=b. Therefore each cluster's δ_i integer nonnegative and sums to δ.

Zero defect: j=1. Rank2 active extremal graph K2,2 or K2,4, all leaf common incidences. For K2,2 admissible identifications are absence or one of two same-part pairs, each preserves maximal rank drop, weights 1,−1/2,−1/2 cancel at fixed core/other blocks. K2,4 centres paired by transposition; only admissible equality is centres, effective weight 1/2. Two switched three-vertex paths can be removed in both cycles by contracting common neighbouring segments; remaining graph, blocks, rank and common incidence unchanged (including when deleted segments adjacent). Pure passive pair weight −1/2 likewise deleted. In δ>0 a nonempty remaining primitive necessarily has all δ_i≥1; number≤δ, j≤2δ and q≤8j≤16δ. No hidden assertion of sum over unbounded δ.

Inverse decoration: for e0 positive common edges, stars-and-bars locates 2n ordered marked neutral centres into common paths, binomial(e0+2n−1,2n); arbitrary pairing (2n−1)!!; type replacement passive singleton or active triple with signed effective weights ±1/2, yields exactly (e0)_{2n}/(4^n n!)(z^6−z²)^n. If e0=0, no decoration. Cyclic root factor already incorporated by W/q polynomial normalization and final z∂z. Expansion identity (9) follows. Gaussian representation (10) by formal finite-at-fixed-coefficient sum and even moments of density exp(−x²)/√π; denominator split Q_y and powers of 1−z. Analytic proof not general summability or universality.

## TRACE102 — recommend proved (CA channel enumeration + analytic fixed total δ=2)

Independent mathematical catalogue review:
- saturated e=j+1 forces u=k−1 and equality in incidence bound: each initial component bipartite, n3=0, n2=2g_i+2. Row/column sums zero as integers (each even degree2 or4, ±1), B rank g_i. q bound j≤3, allowed one component rank1,2,3 or two rank1, t passive as stated.
- orientation t2≥s2, at least g+1 degree2 rows. Their roots ±(e_i−e_j) generate componentwise zero-sum span R, independent of characteristic by spanning forests. Full R type partitions table follows from b≤2g and number four-rows b−g−1. In incomplete span r0=g−1 (r0=1,g3 saturates 2 columns and disconnects), exterior column count L≥2 from degree/capacity conditions; all exterior rows mod R proportional with scalar ±1, same external support and equal degrees. Count L=m+1 or L=m+d0 as source; m=2, L=2 or3 in listed four families. Integer membership stable at p3 because at most four signed entries and two opposite nonzero multiples of p would require ≥6. Full q_A≤16 rank3, ≤11 rank2, ≤6 rank1; passive/two-component additions within q≤16.
- maximal rank drop 2c iff equality normals annihilate radical and span an isotropic subspace in inverse symplectic factor. Partition root equivalence classes by row space (within bipartite parts); all partitions therein enumerated, bound Bell(g+1)^2≤225. Two-component case first intercomponent equality spends one rank-drop deficit, then maximal remainder; enumerate and dedup. p-transfer via bounded Pfaffians (order6≤30 for c1, order4≤12 at c2, c3 zero-entry test); p≥31 stable. Minor wording c3 lists two pairs instead of three pairs; bound≤4 still true.
- edge sign variables two choices, degree constraints x_i+x_j=1, enumerate disjoint even cycles; reject internal both path-cover cycles. Closing σ paths all cyclic orders, relative π from τ paths and average roots. W/q=1/q! sum over σ,τ labelled; graph groupoid automorphisms handled by row multiplicities and exact column canonicalization; orientation denominator factor 1/2 when tie, extra equal-component factorial and passive t! correct. No theoretical omissions identified.

Fresh direct C++ four_direct.cpp enumerates every advanced permutation, four common edges, both open path covers, all c≤3 partitions independently for q4..9, connectedness and compressed rank exact. 432 coefficients (24 channels × 6 q × p3,5,31) all match. Further full original graph_catalogue.py and extremal_kernel.cpp rebuild in isolated /tmp reproduced exactly archived graph_catalogue.dat (SHA bec15cdcf948f081e1d0730ebb7836d9c9cfcc0b7ecf2b7b25d04137e2c59bde) and kernel_run/result.json (SHA 7e1925668801c1459423c03a290fa408716cdc9dd3cdd893081da9e12f3fcdbf). This is same algorithm rerun, independently checked by prefix and mathematical completeness. Independently combine all 24 archived channel polynomials across 10 fields: centrality, each zero at z1, q4 polynomial and l1 bound, physical closed quotient −191/12. Six-port gluing matrix independently enumerate all cycles and reproduce exact coefficients (j4 double zero, quotient 1061/8 by existing polynomials). j2 primitive quotient23/12 from rank table; j3 connected+disconnected quotient−74/3.

Analytic resummation: j2,3,4 have e0=2j−2 and P=(1−z)^{j−2}Q_j; finite Gaussian expression expand with a=yD and 1−z=Q_y−a. Each reduces to finite rational combinations indexed (Q exponent k,a power l,pole=0/1). Independent exact symbolic identity confirms:
 j2: Q^-2−a/(1−z)Q^-2;
 j3: Q^-3−7aQ^-4+a²/(1−z)Q^-4;
 j4: Q^-4−17aQ^-5+31a²Q^-6−a³/(1−z)Q^-6.
Global reverse-root bound |α|<1+y for y>0 (Schur polynomial recursion, signs independently checked exact). Small y≤1/128 four roots<1/2 and one α∈(3/4,1], α=1−4y+O(y²); convolution coefficient [z^m]Q_y^-k ~m^{k−1}e^-4τx²/(k−1)! at fixed y=x²/N. With one residual pole, partial sum yields Riemann integral of u^{k−1}e^-4ux². Uniform bound on small y region by C(1+|x|^6), large y region at most polynomial in N,x times e^{−(1−τ0)x²}; integrable, negligible for τ0<1. After Gaussian moment evaluation, exact derivative B_j′=τ^{j−2}/((j−2)!(1+4τ)^{j−1/2}), verified independently termwise symbolically, B_j(0)=0. Multiplying c_j τ (23/12, −74/3, 1061/8) gives displayed R2 limit. Closed primitive j1 q≤8 absent at m/N→τ>0. Stable degree: δ0,1,2 after zeros each ≤h; others e≤2h−3 ⇒ ≤2h−3 each. No claim that h≥3 coefficients vanish.

## TRACE103 — recommend proved with exact CA inputs, no higher clusters

All connected individual defects≤2 with open ports: (j,δ,e)=(1,1,1),(2,2,2),(2,1,3),(3,2,4), along with zero-defect neutral decorations. Closed singleton type no decorations and absent m>8. Exact gluing: first port cycle Γ order E; second ΓΠ one cycle, Π block-diagonal relative permutations. Local kernel weights central so prescribed cyclic orientation can be removed at cost (e_i−1)! per cluster, by symmetric conjugation over all labels. Divide identical cluster factorials; root weights W/q already account for symmetries. Number of Γ with ΓΠ long-cycle via character algebra central cycle class:
 (E−1)!/E Σ_{r=0}^{E−1} χ_hook(Π)/binom(E−1,r).
Hook characters exterior powers of standard representation with generating function ∏cycle(1−(−s)^ℓ)/(1+s). Beta integral gives (E−1)!∫∏[(1−x)^ℓ−(−x)^ℓ]dx. Independently exhaust all permutation cycle types E≤7; exact counts agree. General central conjugacy argument valid. Multiply local kernel factors and decoration formula of 101 to obtain exact five-index gluing (4); pure neutral case E=0,n≥1 follows separately from marked pairings and gives same formula. No double-counting of δ2 sector.

Absolute coefficient majorant via fixed per-channel l1 bounds after individual cancellations (degree h−1≤d≤5h), absolute Beta factors≤1, cancellation of 4^n from P(z)^n. Formal residue substitution t=wP(w) shows coefficient of exp(w+v w²)*t/(w D)-1 equals [w^h] exp(w+v w²)P(w)^−h, including zero-source sectors. Independent symbolic leading expansion to τ^5 exactly matches 0,0,−3,20893/864,−164887/2160 from direct five-index coefficient sum. Positive convergence bound and Cauchy contraction checked exactly for τ≤1/9 and improved T=3/26,R=7/40. Uniform finite-binomial loss ≤5h(h−1)/m, exact for m>8,h1; sum with B_h T^h≤24 yields ≤240/m·u²/(1−u)², O(N^-1) uniformly 9≤m≤τ0N<3N/26. No analytic continuation claim beyond majorant radius. All fixed individual defects≤2 with arbitrary total defect; excludes remaining individual defect≥3. Lean finite algebraic contraction and binomial-loss witnesses only, not complete channel or analytic proof.

## Deliverables
- open_hist.cpp + hist*.log (nine full independent rank histograms); four_direct.cpp + four*.log (fresh independent direct prefixes).
- replay.py, replay.log: exact symbolic scalar recombinations and analytic identities, fail-closed under optimized Python; C++ source rejects -DNDEBUG.
- rebuilt/ isolated replay: copied original archived code, byte-identical catalogue+kernel output, not new independent algorithm.
- Recommend promotion of all four historical pending states with exact scope and evidence, if integrated with corrected independent-check metadata; none is a new BGS theorem.

### Exact replay command provenance

Commands executed (all binaries and output under /tmp, no source checkout modifications):
```sh
cd /tmp/legacy-trace100103
g++ -O3 -std=c++17 open_hist.cpp -o open_hist
./open_hist 29 3 10 > hist29.log
./open_hist 29 11 12 >> hist29.log
./open_hist 3 3 12 > hist3.log
for p in 5 7 11 13 17 19 23; do ./open_hist "$p" 3 12 > "hist$p.log"; done
g++ -O3 -std=c++17 four_direct.cpp -o four_direct
./four_direct 31 4 9 > four31.log
for p in 3 5; do ./four_direct "$p" 4 9 > "four$p.log"; done
python replay.py | tee replay.log
python -O replay.py  # nonzero exit, canonical guard
```
C++ compile-time -DNDEBUG rejection added to delivered sources after successful ordinary assertion-enabled run. Original archives were copied to `rebuilt/` exactly as follows:
```sh
SRC=/tmp/bgs-audit-main/archive/evidence/executions/20261019/chat-research/bgs_frontier_20261019
mkdir -p /tmp/legacy-trace100103/rebuilt/{catalogue_run,dependencies,kernel_run}
cp "$SRC"/{graph_catalogue.py,extremal_kernel.cpp,run_extremal_kernel.py} /tmp/legacy-trace100103/rebuilt/
cp "$SRC/dependencies/three_port_reference.json" /tmp/legacy-trace100103/rebuilt/dependencies/
cd /tmp/legacy-trace100103/rebuilt
python graph_catalogue.py catalogue_run > catalogue.log
python run_extremal_kernel.py kernel_run/result.json > kernel.log
diff -q catalogue_run/graph_catalogue.dat "$SRC/catalogue_run/graph_catalogue.dat"
diff -q kernel_run/result.json "$SRC/kernel_run/result.json"
```
Both diff commands silent exit 0, hashes above. The latter reconstructs original code and is not represented as a new implementation. The direct prefix and independent Gaussian elimination full rank-table codes are genuinely fresh. No fresh Lean module or full build was performed by this reviewer. TRACE103's historical theorem at 0<τ<1/9 is proved from the independently verified five-index gluing, bounds and channel inputs; the 3/26 enlargement is a later **conditional analytic refinement on that same exact machinery**. Since this audit independently checks those inputs, its assumptions are supported within the auxiliary specified ensemble and fixed individual defect family, never the complete BGS trace statistic.
