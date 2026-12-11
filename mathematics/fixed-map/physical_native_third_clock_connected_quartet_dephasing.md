# A fourth dephasing scale invisible in the native third-clock form factor

**BGS-TRACE-514 (scoped).**

Fix the *spectral return exponent* 3 and write Y_N=|Tr(U_N(τ)^3)|². The [third-clock quadratic calculation](physical_native_third_clock_cubic_splitting_and_cycle_gram.md) distinguishes all individual action increments by Taylor order three, modulo two exactly protected equalities. This does **not** distinguish sums of two action increments. At intermediate parameters ten unmasked, four-orbit interference terms remain. They produce a positive excess in the fourth trace moment, although the mean form factor Y_N has already reached its terminal plateau.

Specifically, give all odd N≤X a common τ_X→0. If X|τ_X|³→∞ but Xτ_X⁴→0, then on **each** odd residue modulo 28 as well as over all odd dimensions,

    avg Y_N →145/49,    avg Y_N² → 42130/2401.

If instead Xτ_X⁴→∞ then avg Y_N has the same limit, but avg Y_N²→41725/2401. The difference 405/2401 is a connected second-moment excess of the energy Y_N: its mean is unchanged and the four contributing trajectories in every exceptional term are distinct primitive 3-cycles. This is a fixed-clock higher-moment crossover on a common varying-coupling dimension window. At the separate literal endpoint τ=10⁻⁸⁰ the first three dimension moments compare to the terminal walk with the explicit margins below. No Heisenberg-time law is asserted.

## Exact bounded-degree phase splitting

Compensate the exact protected twins first, as in the preceding note. There are 66 effective frequencies (64 primitive, two protected lines); on a residue each receives its actual sum of b_n e^{2πirB_n(0)} including any bare cancellations. Their angular coordinates A_i=τΣ d_{i,j}s^j/(j+1), s=2πτ, obey the same native Hamiltonian construction in K=Q(2cos(π/14)). The true complex trace, up to the harmless common scalar and stationary O(N⁻¹), is then a finite polynomial Σ C_i e^{iN A_i}.

To expand its k-th power use all unordered multisets of k indices, with the respective multinomial factors. Treat genuinely identical exponent sums as one formal monomial; the following counts concern *distinct* formal multisets, not ordered repetitions. In the exact coefficient field, after retaining angular derivatives through orders 1,2,3,4, the number of distinct sums is

| Degree k | Number of formal multisets | Order 1 | Order 2 | Order 3 | Order 4 |
|---|---:|---:|---:|---:|---:|
| 2 | 2211 | 539 | 629 | 2201 | 2211 |
| 3 | 50116 | 5828 | 7735 | 49456 | 50116 |

Besides the local exact harmonic-ODE recurrence at order four, `replay_native_third_clock_connected_fourth.py` verifies all 272 scalar orbit coefficients against an independent modular derivative calculation at two primes. For clarity write J(x,y)=(−y,x), X=J∇a. Let U_i,V_i,W_i denote coefficients of s,s²,s³ at marked site i, with incoming y=LU_{i−1}, v=LV_{i−1}, x=X_i. At order three the inhomogeneous term for W_i=L W_{i−1}+h_i is exactly

    DX v +(1/2)D²X[y,y] +(1/2)(D²X[y,x]+DX DX y)
                         +(1/6)(D²X[x,x]+DX DX x).

It follows by composing y(s) with the time-s flow advanced by its first three Lie coefficients. Using the three-site closure matrix of the preceding note, solve W_i, then d₃=Σ[∇a·W_i+U_iᵀD²a V_i+D³a[U_i,U_i,U_i]/6]. This method computes the onsite gradients, Hessians and third derivatives from the original Laurent Fourier expression in the two finite fields; it does not reuse the primary real-field time interpolation.

The counts are verified directly by sorting degree-k index multisets in integer coefficient vectors with common row denominators. For quantitative separation, enclose the real generator ξ by 155 rational bisections, evaluate each named real orbit jet by interval Horner arithmetic and round its endpoints outward to a 10⁻²² grid. At each order, inside every exact group surviving the previous order, retain one representative per new exact six-coordinate value and compare consecutive sorted real intervals, with k interval contributions per multiset. The minimum guaranteed nonzero first difference over all eight rows/stages is greater than 2.8·10⁻⁷; the full per-stage margins are in `native_third_clock_connected_fourth.json`. This verifies the inequalities without squaring a 50,116-element list of pairs or assuming generic irrationality. In the same radius |s|≤10⁻⁴ each dA_i/dτ is bounded by 18. For any difference of two sums with k≤3 and first nonzero scalar d_j, j≤3, all terms following it in A after scaling by τ s^j have magnitude ≤110 |s| (10⁻⁴)^(−j−1) at τ=10⁻⁸⁰. This is smaller than half the stated leading separation divided by j+1. The finite increments after multiplication by 28 are also <1; no alias on an odd progression occurs. Hence at the **fixed physical coupling** all the distinct degree-2 or degree-3 multisets genuinely dephase in the dimension average.

## The actual connected quartets and crossover profile

At Taylor order three the degree-two collisions consist of exactly ten isolated pairs of multisets; in each case all four indices are distinct primitive 3-cycles, and B_a+B_b−B_c−B_d=0 mod 1. An explicit example, using (i,j) as the integer representative of z=(i,j)/14, is

    {(1,1),(1,8)}  versus  {(1,6),(1,13)}.

Its fourth-derivative difference in the d₃ convention is between 0.0001564375595021412573 and 0.0001564375595021412577. The receipt lists all ten index quadruples, equal bare actions, and rigorous nonzero intervals for Δd₃. An ordinary amplitude in the two-fold trace power for each one of these multisets is 2·3²/196 times its unit phase at flat weights. Each unordered collision and its reverse therefore contribute 2·(18/196)² cos(N times angular difference)=(648/196²)cos(…). All cosines start with a **positive** prefactor on every odd residue since the total bare actions match modulo one, not merely after the all-residue average. All other unequal degree-two multisets dephase already on the cubic scale.

When X|τ_X|³→∞ and Xτ_X⁴→λ finite, geometric summation kills all earlier differences using their exact frequencies. For the ten surviving slow differences, N times the angular discrepancy is (N/X)λ(2π)³ Δd₃/4+o(1) uniformly; b_n→1/14. For λ=∞ the exact nonzero fourth-order separations and geometric sums apply, rather than a Taylor truncation of the accumulated phase. Thus, with sinc(x)=sin(x)/x and the usual limiting conventions,

    lim avg Y_N² = 41725/2401 + (648/196²) Σ_{ten quartets} sinc(λ(2π)³ Δd₃/4). (1)

The profile need not be monotone. Substituting 0 or ∞ gives the stated endpoints because 6480/196²=405/2401. In particular at the original τ the slow physical action differences in these quartets are of order τ⁴, so a natural dephasing dimension scale is about 10³²⁰ times fixed scale factors. No direct diagonalization at such sizes was used or claimed.

## Comparison model for only the certified moments

Within bounded degree k≤3, fixed-τ dimension averages equal the corresponding Haar-angular zero modes for the **true** 66 effective coefficients, since the finite set of sum characters has just been separated exactly. At flat weights the q=0 protected group has zero amplitude, the q=1/2 group amplitude 2/14, and all 64 primitive amplitudes are 3/14. The resulting comparison for these moments is the squared radius of

    (3Σ_{j=1}^{64} V_j+2V₆₅)/14,          V_j i.i.d. uniform on the circle.

No claim is made that the full fixed or varying third-clock phase distribution equals the independence model. For any integer k, its formal k-th energy moment is (k!)²196^(−k)[t^k](Σ (9t)^n/(n!)²)^64 (Σ (4t)^n/(n!)²). At k=1,2,3 its respective values are 145/49, 41725/2401 and 364705/2401. For example Σw²=580, Σw⁴=5200 before the normalization; 2·580²−5200 gives the fourth-moment numerator. Each actual rooted coefficient differs from the flat b₀ by <10⁷τ. Against the 66-angle comparison phase these differences telescope to <196·10⁷τ in the entire trace, whose magnitude is <15. Hence at τ=10⁻⁸⁰, in the dimension limit on each odd residue and overall,

    |E Y_N²−41725/2401| < 10⁻⁶⁶,       |E Y_N³−364705/2401| < 10⁻⁶⁴,

and Var(Y_N) differs from 20700/2401 by less than 10⁻⁶⁵. In the common varying window Xτ_X⁴→∞ the corresponding moments converge exactly to these flat values. By contrast Haar U(N) gives the energy of the fixed third trace asymptotically exponential with mean 3 (moments 3,18,162); (1) is about finite-clock arithmetic coherence, not microscopic spectral repulsion.
