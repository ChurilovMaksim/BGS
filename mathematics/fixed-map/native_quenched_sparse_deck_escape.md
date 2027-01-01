# A fixed sparse sequence of genuine lifted-base windings forces quenched Heisenberg escape

The sparse annealed control 46f193c395e9a04efd7cf489b91fa2bdd8e63ee2487f70758d9ee8ceec7be633 did not bound the expectation of the *squared norm* after choosing the common Weyl gauges. There is a stronger second-moment theorem: keep the original lazy average over winding b, but take **one single common Weyl gauge** at each of a predetermined sparse set of dates. No operator-block pinching or gauge averaging within the realized evolution is required. With probability tending to one the squared Frobenius norm is o(N); in fact along the genuine geometric tower this holds almost surely with a fixed polynomial margin. There is an adaptive deterministic (no random choices) construction with the stronger mean bound. The selected conjugations can be realized by actual relative integer deck offsets of the native winding base. This does not allow free changes of section in an uncompensated formula for the original signed physical map.

Use the same N=41ⁿ, logarithmic genuine holonomy library L, λ=N^(-.9), d=N⁴ and s_N=O(N^.988 polylog N) which bound the total dephased low spectrum uniformly at *every* real base per 46f193c3… §1. At each date take M_y=(I+E_b R(H_b(y)))/2, with no total-sector projectors inserted. On specified marked dates choose a fresh z uniform on (Z/N)² and use the single contraction M_(y,z)=Q_z M_y Q_z*, where Q_z=Ad(G_N(z)⊗G_N(z)). The native deck G_N(z)=W_N(−z₂,z₁) merely permutes the uniform dual characters. At other dates use M_y without any such conjugation. Before and after each elementary stage one may apply any unitaries. The base, input unitary and decision to mark can even be chosen from the past observed choices (the location of the current z must not be known yet when preparing the input); output unitaries do not alter its trace. All results are in ordinary, unnormalized Frobenius norm.

## 1. Conditional trace budget, not the norm of an averaged amplitude

For a fixed prefix P and any unitary prepended at this stage on its output, let D=(VP)(VP)*. Because all prior maps are contractions, 0≤D≤I and Tr D=S=||P||_F². For each y, define E(y)=Σ_b (I−Re R(H_b(y))). The elementary unitary-variance inequality already before any randomization is

    I−M_y*M_y ≽ E(y)/(2|L|).

The same holds after a fixed Q conjugation. Conditional on the past, averaging the **loss** over that date's fresh choice conjugates the RHS into E_diag(y). With Π=1_[0,λ](E_diag(y)) of rank ≤s_N there follows

    E_z[||M_(y,z)VP||_F² | past] ≤ S−Tr[D E_diag(y)]/(2|L|)
                                    ≤ S−a(S−s_N),    a=λ/(2|L|).                   (1)

The last step uses Tr DΠ≤rank Π since D≤I, with no commutation between D and E_diag. In fact (S−s_N) may be replaced by its positive part. Unmarked steps are contractions pathwise. For any prescribed schedule with exactly k marks, iterated conditioning at these marks gives

    E ||P_final||_F² ≤ s_N+(d−s_N)(1−a)^k.                                         (2)

The same is true after k executed marks at stopping times determined before their fresh choices, with no unbounded-time issue if the schedule guarantees that the k marks are reached (or is bounded and guaranteed to have at least k). Indeed handle the prefixes immediately before/after each mark; pathwise contraction at intervening unmarked steps proves exactly the same recursion. Prefix-dependent physical bases or backgrounds at a later time cost nothing. Arbitrarily correlated choices guessed ahead, or a base/preceding unitary chosen after inspecting the current z, are not covered. The same derivation for predictable randomized inclusion with fixed probabilities θ_j bounds the tail by (d−s_N) times Π_j(1−aθ_j), independent of how the selected past has been used.

If k/(N^.9(log N)^2)→∞, the remainder in (2) is smaller than every inverse polynomial. Thus E||P_final||_F²=O(N^.988 polylog N). By ordinary Markov,

    Prob{||P_final||_F²>N^.995} ≤ O(N^(-.007) polylog N).                          (3)

On N=41ⁿ this is summable: under any coupling across n, with probability one eventually ||P_final||_F²≤N^.995. This covers k=N^(.9+ξ) at T=N/polylog N for every fixed 0<ξ<.1, so a vanishing fraction of relative offsets is sufficient. It also covers any cluster of k dates, including just one early burst. If the physical bases/backgrounds or beginning prefix were not random one can entirely remove the z randomness: at each marked stage choose a common z minimizing the next squared Frobenius trace for the current actual prefix and base. A minimum exists over the finite deck and is no larger than its average in (1). Iteration proves (2)'s RHS **deterministically**, even under predictable feedback. This is an existence/greedy prescription, not an algorithm for finding the unmarked original spectrum.

## 2. Each realized stage is a genuine holonomy mean at an integer-translated lift

The scalar-free exact identity U(x+z)=G_N(Lz) U(x) G_N(z)* holds for integral z (native_exact_all_clock_deformed_weyl_holonomy_and_frame_growth.md §1 ff4dcfdc…). Forward products telescope to P_m(x+z)=G_N(L^m z)P_m(x)G_N(z)*; for backward products the same identity holds with L^(-m). Taking a relative stable product P_m(x)*P_m(x+s) (or the corresponding unstable backward product) cancels the displaced end deck exactly. Thus both relative stable and unstable holonomies at base x+z conjugate by G_N(z). In the re-joined closed winding H_b(x)=S_x(s_b)G_N(b)T_x(u_b)*, commuting ordinary deck matrices costs only a unit phase depending on z,b. Therefore

    R(H_b(x+z)) = Q_z R(H_b(x)) Q_z*,    M_(x,z)=M_(x+z)                              (4)

exactly. In particular every stage of a successful quenched choice uses one actual unprojected mean, either at x or at a deck-translated lift x+z; the two physical shores are locked to the same offset. There is no auxiliary change in the kick, clock or winding label distribution. The background transitions in (1) are kept as prescribed. If one instead changes the local basis coherently and compensates it on every transition, the conjugations telescope and give no new escape; (2) explicitly concerns *relative uncompensated* offsets. Nor can one erase the lazy average over the winding labels: a single unitary word has Frobenius squared d. Given these scope boundaries, (2)–(4) are stronger than the squared norm of the annealed forward amplitude and exhibit a native deterministic sparse perturbation which forbids an extensive surviving transport rank.
