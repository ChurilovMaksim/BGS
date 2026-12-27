# Independent audit of growing-degree sharp Haar gap and genuine compatible weak Heisenberg convergence

**PASS** for original `growing-degree-sharp-haar-gap.md` SHA-256 `abf19cfde3d2d56129e2c384de621c57abc709c1e267c6312218ae816a4fd210`. Also independently derived stronger multiscale Bell improvement below. This is a true whole-Haar-complement argument (not zero-charge restricted).

## Bell rank and spectators

In normalized vectorized coordinates, E_{ij,v} inserts the unit vector Omega_v into the specified left/right pair and is an isometry on the tensor product of all remaining slots. For j≠k and the same i, the composite E_{ij,v}^*E_{ik,u} contracts exactly the shared left slot. Direct coefficient expansion Omega_v=N^{-1/2}sum_{a,b}(W_v)_{ab}e_a⊗bar e_b gives the matrix on unmatched right slot j→k as N^-1 times W_v^*W_u or its transpose, hence has operator norm exactly 1/N (indeed all singular values 1/N). The spectator factors retain/permute all input tensor legs, and the bound is an operator bound even for entanglement with them, not an estimate only for product inputs. Orthogonal direct-sum insertion over K gives each cross block norm 1/N and the full cross-map between |K| summands norm ≤|K|/N by scalar block row sum. Stacking the r possible right slots for each i gives Gram diagonal I, off-diagonal ≤|K|/N, and row norm squared ≤1+(r−1)|K|/N. Summed over the left index this proves equation (5) without pair commutation, valid for arbitrary r (even r>N).

## Casimir normalization, floor, and zero Bell occupancy

For vectorized C_v the r left terms carry W_v and r negative conjugate right terms W_v^T, as right multiplication on the underlying operators. On squaring collectively:
- each diagonal square is I;
- a same-side mixed average over full finite Weyl basis equals Swap/N from orthogonality of ordinary matrices W_v/√N; both orders are this selfadjoint operator, giving coefficient 2/N;
- each opposite-side average is the rank-one Omega_0 Bell projection on that pair tensored identity elsewhere by exact Weyl conjugation character orthogonality; both orders yield it and the cross signs negative.
Thus equation (6) is exact, with 2r identity terms, r(r−1) ordinary same-side swaps and all r² zero-Bell projectors. No hidden dimension factor or unitary phase convention.

Quadratic Lie Casimir C_all=1/N sum C_{Eij}C_{Eji} follows from same orthonormal-basis identity. Centrality by direct commutator cancellation, so it is scalar on each finite-dimensional U(N) irrep. On a highest-weight vector with ordered integer weight lambda, the raising terms vanish and paired operators contribute lambda_i−lambda_j. Scalar is exactly (sum lambda_i²+sum_{i<j}(lambda_i−lambda_j))/N. The collective balanced representation is trivial on scalar U(1), so sum lambda_i=0. For nontrivial balanced ordered integer weight, all partial sums S_k≥1 for k<N: a nonpositive prefix would imply lambda_k≤0 and every suffix entry≤0; total zero forces prefix and suffix sums zero and all suffix entries zero, so lambda_k≥0 and then every prefix entry nonnegative, hence all zero, contradiction. Also two opposite nonzero entries give sum squares≥2. The linear part is exactly 2 sum S_k≥2(N−1), yielding normalized floor 2. Unitary complete reducibility identifies all trivial irreducible constituents with precisely Haar invariants, not a basis restricted to linearly independent permutations. Thus all-Haar-complement floor valid even for r>N. Bound each same-side swap expectation by 1, use Casimir ≥2 to obtain sum zero-Bell expectation ≤r−1+r(r−1)/N. This provides a universal missing pairing bound that would not follow from a mere ambient frame count.

## Actual weighted native generator and the sharp upper/lower

The input native score weights are positive with sum sigma_g²/2, previously audited exact. Each actual seed has both split coordinates units at p. The already audited full-period pure orbit bound gives |R_N(a)|≤17 p^{-floor(s/2)} for additive conductor p^s, s≥2, while all nonzero labels have R_N(a)≤rho_* and zero equals 1. The native one-body exact maximal mode and lambda_* enclosure come from the independent audit of critical-two-copy-norm-profile.md. Each opposite pair is exactly this R_N diagonal in its own Bell chart tensored identity, without simultaneous diagonalization. Every same-side mixed pair (and its adjoint) acts on its two physical slots, full-period norm ≤C ((1+n)/N)^(1/4) from audited mixed additive energy; tensor spectators do not affect norm. Expansion of 2r terms with unit same-side pair real parts yields the lower form (10). The number of same-side unordered terms is r(r−1), with factor 2, as stated.

For original cutoff S_n=floor(n/3), b_n=17 p^{-floor((S_n+1)/2)}=O(N^-1/6), |K_n|/N ≤N^-1/3; equation (11) gives one uniform upper form on each chart, including R_N(0)=1 and possibly negative values of R_N. Positivity of rho_* and 1−rho_* is verified. Sum and apply (5),(9); the result r−(1−rho_*)+O(r² N^-1/6) gives lambda_N,r≥sigma_g²(1−rho_*)−C r²N^-1/6. No operator comparison is made across unknown commuting charts beyond the summed quadratic inequalities. Exact upper vector Y⊗I^(r−1), where Y is the maximizing nonzero conductor-one Weyl, is in Haar complement (traceless one-body Haar average zero). Both C_v and its adjoint preserve the whole one-slot lane, so it achieves the exact one-body generator eigenvalue lambda_*. Therefore the upper bound is exact for every N,r.

## Stronger independent multiscale improvement

One can upgrade the cutoff estimate *without any new native arithmetic*. Let K_s be all additive p^s-torsion labels (including zero). Put f_s=min(rho_*,17 p^{-floor(s/2)}) for 1≤s≤n and f_{n+1}=0; f_1=rho_* and f_s is nonincreasing. The conductor bound implies the exact chartwise form
```
V_ij ≤ (1−rho_*) P^0_ij + sum_{s=1}^n (f_s−f_{s+1}) P^{K_s}_ij.
```
At label of order p^k the sum on the right telescopes to f_k, and at zero its value is (1−rho_*)+f_1=1. Combine Bell Gram with trivial r² I for each s, giving
```
sum_{ij} P^{K_s}_ij ≤ [r+r(r−1) min(1,p^{2s}/N)] I.
```
For the remaining scalar error split at t=floor(n/2). Since f_s≤17√p p^{-s/2}, the terms s≤t are bounded by C N^-1 sum_{s≤t}p^{3s/2}≤C N^-1/4 by a geometric series. The tail s>t telescopes to f_{t+1}≤C N^-1/4. Both are uniform. With the same zero-Bell Casimir constraint the resulting gap is
```
lambda_*−C r² ((1+n)/N)^(1/4) ≤ lambda_N,r ≤ lambda_* .
```
Hence the homogenized critical generator gap converges sharply for r=o((N/(1+n))^(1/8)), substantially stronger than original r=o(N^(1/12)). The same-side estimate carries the (1+n) loss. This sharper bound does not itself enlarge the actual weak convergence degree window in the downstream error budget. It is an independent improvement of the gap, not a separate higher-degree Haar assertion based on only the full Casimir. Even the intermediate cutoff choice floor(2n/5) would give N^-1/5, but multiscale has better power.

## Above-critical full compatible comparison

Independently rechecked every occurrence of bounded beta²N in the original `growing-degree-critical-effective-law.md` (SHA 47f440e77a9d67f08c1f87aea5cabed8d55d310a000b6800742c29b9102ac5be). Weighted transfer exp(i beta K) has K norm O(r) and Q-block norm ≤q<1 whenever r|beta|≤b0. Ordinary L² unitarity gives x_j=P T^j P contraction all j. Memory telescopes geometric Q factors, yields first-step O(r² beta²) and each-step O(r³|beta|³), multiplies contractions (positive G exponential times unitary). First-P visit estimates full diagonal extras O(r² beta²+q^(m−1)) after dimension-free Fourier diagonal sum and actual deck closing. No exponential in total kinetic time enters. Arithmetic average of every pair over length L=ceil N^(3/4) differs from its full-period average by O(N^-1/8) independently of r; sum over O(r²) pairs. Within each block product versus exponential of sum costs O((beta²r² L)²) whenever beta²r²L≤1. Duhamel versus full average and contraction telescoping over all blocks give exact six-term budget (12) with no bounded-X assumption. Last remainder O(beta²r²L) uses same smallness. Thus the original bounded-X premise was only for that theorem's statement and scalar-moment application; these intermediate operator inequalities are genuinely uniform.

At m∈[aN,AN], X=N beta², Y=Xr², the six terms bound by Y/N, Y^(3/2)/√N, q^(aN−1), Y²N^-1/4, YN^-1/8, YN^-1/4, respectively; all vanish under Y=o(N^1/8). This automatically supplies both previous smallness conditions. The sharp gap original even with N^-1/6 gives uniform ≥lambda_*/2 whenever X→∞ and Y=o(N^1/8); sharpened multiscale bound also does. The actual deck factors D^m rho(W_Jh) are unitaries acting as identity on Haar invariants (so preserve both subspaces), and the positive averaged generator reduces that orthogonal direct sum. Consequently the distance of comparison channel to Haar is exactly exp(−m beta² lambda_N,r), and the error bound proves true actual compatible growing-degree weak norm convergence, uniform every h and m in the band. Bounded X and r=o(N^1/16) yield the sharp norm profile (not relative entry accuracy). Power example beta=N^−a0, r≈N^gamma gives 1−2a0+2gamma<1/8 iff gamma<a0−7/16 as stated.

## Independent finite replays

`audit-growing-degree-sharp-dense-replay.py` SHA-256 `f2c06e63dfa919b400f02d9426753bfec84c0c4b9d5e9d1a072bab671cc47bd4`:
- 1083 exact balanced highest weights (N=2…8, entries −4…4), all prefix sums, normalized Casimir formula and smallest value 2 verified exactly.
- 8 independent sparse tensor fixtures at (N,r)=(2,1),(2,2),(2,3),(3,1),(3,2),(3,3),(4,1),(4,2) (including r>N), dimensions up to 729. Explicitly constructed collective commutator, full Weyl average and independent swap/Bell formula; max entry difference ≤1.78e−15; every nonzero minimum eigenvalue 2 and zero-Bell occupancy bound on its complement. Numeric corroboration, not proof.
- 450 shared-slot isometry blocks including spectator spaces explicitly verify B*B=I/N² within numerical tolerance; 20 multi-label block-row Gram norms checked.
- 608 exact rational exponent checks of six-term error budget and 120 exact rational tower envelope guards for the independent multiscale N^-1/4 estimate.

**Boundary:** complete mathematical PASS for original sharp full-complement gap and real conditional weak Heisenberg growing-degree convergence; multiscale improvement also mathematically PASS. No ordinary trace norm or relative Haar-entry/genus error, no exact fixed-tau limit, no literal pin transfer. No claim that these finite tests are a full Lean formalization of representation-theoretic or native analytic input.
