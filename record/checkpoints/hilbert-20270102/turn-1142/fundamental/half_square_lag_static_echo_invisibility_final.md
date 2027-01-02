# At the direct microscopic Dyson strength a single static time-coboundary is locally invisible out to almost square-root time lags

For **every** prescribed unitary U=U_N, choose one independent Haar orientation G=V Q V* of a **fixed deterministic Hermitian** Q=Q*, ||Q||op≤C (no sign symmetry of its spectrum is needed), or one normalized GUE. Use one and the same G for the entire sweep |h|≤a. Consider the actual closed matrix Z_h=exp(ih(G−U^k G U^(−k)))U. Let k=k_N≥1 and suppose that

    ka→0,                   k a² sqrt(N) log(2N)→0.                             (1)

There is a deterministic orientation-preserving calibration f_h of the angular circle for each h with f₀=id,

    ||f_h−id||∞≤Ck h²,       Lip(f_h−id)≤C k² h²                                (2)

(using lifts), for which the following holds for any fixed finite list of bounded unfolded intervals. Draw **one** uniform origin θ. With probability tending to one over θ,G, simultaneously for *all* |h|≤a the raw interval counts of U at θ and those of Z_h at f_h(θ) agree exactly. If desired the output origins of the comparison can be made *exactly uniform* and independent of G at every h, still with agreement of all counts for the entire sweep off one o(1) event. Every one spectrum has only one common origin, never an independent origin per point. We do not promise the same **numerical** origin at input and output, or closeness of their actual individual microscopic phase locations. The source-independent result needs no short-trace bound, density, simplicity, or uniform integrability. Its finite-list count-law conclusion is uniform over all prescribed U.

At the true direct rotor strength h≈N^(−1/2), condition (1) permits **every k=o(sqrt(N)/log N)**. In particular every physical all-odd BGS U_N has this unconditional stability against the single correlated difference. Direct semicircle rotation at that strength instead implements positive microscopic Dyson time by `680807fb`. The no-calibration native theorem `510a70ba` treats the stronger same-numerical-origin conclusion but only logarithmically growing lags via true short-trace control. Neither law is evaluated by this stability theorem; weak Sine₂, count-UI and signed compensation stay open. The proof uses the *exact* nonlinear conditional Cayley mean and both endpoint cancellations, not a fourth-order operator remainder.

## 1. Uniform analytic two-endpoint cancellation

In the notation of `510a70ba` §2 put X=k⁻¹Σ_(j<k,j≥0) U^j G U^(−j) and D=G−U^k G U^(−k). Then ||X||≤||G||, ||D||≤2||G||, and the spectrum of Z_h is exactly that of W_h U with

    W_h=e^(−i x X)e^(i y D)e^(i(x X−y D)),       x=kh, y=h.

For bounded G fix a small absolute polydisc in x,y (depending on its norm bound) on which W_h+I is invertible. Define the Cayley field A_h=−i(W_h−I)(W_h+I)⁻¹, Hermitian for real h. If x=0 **or** y=0 then W=I. Therefore exactly A_h=x y K(x,y,X,D), where K and its first derivatives in x,y and first Fréchet derivatives in X,D of all those quantities are uniformly bounded on a smaller closed polydisc. Dimension-free justification: exponential power series and the Neumann inverse series converge absolutely with their needed derivatives in the Banach algebra op norm when ||X||,||D||≤C; divide by xy after deleting the absent zero-exponent coefficient rows/columns. Telescoping one matrix factor with a Hilbert–Schmidt increment bounds the corresponding output in HS, using `||P H Q||HS≤||P||op ||Q||op ||H||HS`; the same series majorants apply. Consequently A_h is O(kh²) in op, is Ckh²-Lipschitz in X,D, and ∂_h A_h is Ck|h|-Lipschitz in X,D in either metric. No one term with derivative of an exponential is estimated without the two cancellations. These estimates hold uniformly for |h|≤a under (1).

For the GUE case replace G in defining the calibration by its spectral clipping to the ball {||G||op≤C₀}, for a fixed sufficiently large constant C₀. This projection is nonexpansive in real HS geometry (unitarily invariant projection onto a closed convex set), conjugation-equivariant, and agrees with the actual GUE except probability O(exp(−cN)) by the ordinary Gaussian sphere-net bound. Therefore on one event it gives the same physical family at all h, without requiring the untruncated Cayley mean to exist. For both ensembles write M_h(U)=E A_h. The two linear maps G↦(X,D) have HS Lipschitz constants at most 1 and 2. Frobenius concentration/Poincaré of a bounded Haar orbit (Meckes and Meckes, [*Spectral measures of powers of random matrices*, Theorem 15](https://arxiv.org/abs/1210.2681), applied separately to real/imaginary parts after the Lipschitz map V↦VQV*) or the ordinary Euclidean normalized Gaussian Poincaré bound on the clipped functional gives

    max_(i,j) Var((∂_h A_h)_ij) ≤ C k² h²/N                                     (3)

in any deterministic basis. The variance concerns the full field, not independent entries. Differentiation commutes with the expectation by the uniform polydisc bounds.

## 2. An intrinsic smooth-enough change of origin for arbitrary inputs

The equivariance of M_h(U) under simultaneous unitary conjugation shows it is scalar on each eigenspace and diagonal in any eigenbasis U_jj=e^(iθ_j); let its entries be d_j(h). For two diagonal U,U', telescoping the unitary powers in X,D gives op variation ≤Ck||U−U'||op of each input to K, uniformly for the clipped/bounded G. The Lipschitz result of §1 yields `||M_h(U)−M_h(U')||op≤C k² h² ||U−U'||op`. Interchange the diagonal angles θ_i,θ_j by a permutation to obtain |d_i−d_j|≤C k² h² |e^(iθ_i)−e^(iθ_j)|. This avoids any assumption of an eigenangle separation or a smooth interpolation of divided spectral differences.

Add to each θ_j the displacement 2 arctan d_j and linearly interpolate the *displacement* on every intervening circular gap, including the wrap gap; take the constant interpolation for a single site. This constructs f_h, yields (2), and C(M_h)U has exactly the angles f_h(θ_j) for C(M)=(I+iM)(I−iM)⁻¹. The derivatives of the lift lie in [1−η,1+η] with η=Ck²a²→0. Thus the image of normalized Lebesgue measure is not presumed equal to itself, but its density is everywhere a.e. ≤1/(1−η). The construction is deterministic given U and continuous in h.

## 3. Exact conditional boundary comparison with a moving diagonal background

Fix a boundary angle β not at an angle of C(M_h)U. At fixed h, take A=M_h+r(A_h−M_h), 0≤r≤1. Multiplying the characteristic matrix of C(A)U by I−iA gives `(ζ−U)−iA(ζ+U)` at ζ=e^(iβ). Factoring out the commuting diagonal background yields the Hermitian real diagonal

    T_h=i(ζ+U)[(ζ−U)−i M_h(ζ+U)]⁻¹.

Its jth absolute entry is at most 2/|ζ−e^(if_h(θ_j))| since the denominator is (1−id_j)(ζ−C(d_j)e^(iθ_j)). Its reality follows by dividing the scalar numerator and denominator by 2i exp(i(β+θ_j)/2), or by continuity from `cot((β−θ_j)/2)/(1−d_j cot((β−θ_j)/2))`. There is no singularity at the *old* point if the new denominator is nonzero. As in `510a70ba` §1 (cyclic permutation of |T|^(1/2), sign(T), and matrix factors), `|| |T_h|^(1/2)(A_h−M_h)|T_h|^(1/2) ||op<1` prevents any crossing of this boundary throughout 0≤r≤1, including on kernels of T_h.

Take β=f_h(θ+2πu/N) at a deterministic bounded unfolded endpoint u=u_N and uniform θ. By (2), for all h simultaneously |T_(h,j)|≤C Q_j, with Q_j=1/dist_circle(θ+2πu/N,θ_j). The two arc lengths defining circular distance are EACH preserved up to factors 1±η. Q is independent of the frame. For every deterministic input, ΣQ_j=O_P(N log(2N)) by the 1/t marginal tail, truncation at N² and union bound, exactly as for cot in `510a70ba` §1. Conditional on θ, in the chosen U eigenbasis write E_h=A_h−M_h. Then

    E_G sup_(|h|≤a) ||Q^(1/2) E_h Q^(1/2)||HS
    ≤∫_(−a)^a [Σ_ij Q_i Q_j Var((∂_h A_h)_ij)]^(1/2)dh
    ≤ C k a² (ΣQ_j)/sqrt(N).                                                       (4)

Fundamental theorem of calculus uses E₀=0; Cauchy and (3) bound the HS norm inside the integral. The random upper bound in (4) tends to zero **in probability** by (1); conditional Markov truncated at probability one gives the corresponding joint assertion, with no nonexistent expectation of an untruncated inverse distance. Since left/right multiplication by the diagonal contractions sqrt(|T|/(C Q)) cannot increase HS norm, one obtains the strict no-crossing certificate simultaneously in all h for any fixed number of endpoints. No uncountable probability union or eigenvalue matching through collisions is needed.

At transformed endpoints the baseline C(M_h)U counts coincide exactly with the corresponding old counts. An ordinary fixed unfolded endpoint at the output is f_h(θ)+2πu/N rather than f_h(θ+2πu/N). Use the two latter transformed endpoints at `u±α_N`, with α_N=2(1+max|u|)η. The Lipschitz displacement in (2) puts the former between them for every h. The expected number of old points in each original endpoint shell is exactly 2α_N by the one uniform origin. With probability 1−O(α_N) all shells are vacant. Apply the preceding no-crossing simultaneously to all these endpoints, including the shells as intervals; then the actual output counts in every listed fixed interval equal the original ones for all h. The proof compares each fixed h through its own straight Cayley homotopy; it does not pretend the curved output boundaries are constant as h varies.

Finally draw an additional single Bernoulli event with success probability 1−η independent of θ,G. On success set Y_h=f_h(θ) for all h. On failure let Y_h have the residual probability `[Leb−(1−η)(f_h)_*Leb]/η` for each h, for example via its left-quantile function of the same additional uniform variable. This is a genuine probability by §2 and gives exact uniform marginals, independent of the rotor, at all h; at η=0 no correction is needed. The success event is common, so simultaneous count agreement loses at most η, not a discretization-dependent union bound. This proves the claimed finite-list common-origin distributional stability. It neither supplies TV of the unrounded continuous point process nor a count-moment bound for spectra with rare heavy clusters.

## 4. Why the same numerical origin can genuinely fail

At the single strength h=N^(−1/2), choose normalized GUE, or bounded semicircle Haar rotors with γ_N=N Tr Q²/(N²−1)→1. There exist deterministic input spectra for which the probability that the *same numerical uniform origin* sees **different** counts in one fixed microscopic interval for the original spectrum and its one static time-coboundary kick remains bounded below by an absolute positive constant. The spectra still have the same possible weak common-origin limits by the calibrated theorem. This counterexample is not the literal BGS family.

Take n=floor(N/2), add N−n copies of angle 0 to a full n-clock. The first normalized moment is m₁=(N−n)/N→1/2. At k=1, uniformly in the input eigenangle θ_j the background angle f_h(θ_j) from §2 is

    f_h(θ_j)=θ_j + h² γ_N Im(e^(iθ_j) conjugate(m₁)) + O(h³) .

Indeed W_h=I−h²[F,B]/2+O(h³), its Cayley field is i h²[F,B]/4+O(h³), and the physical expansion (4) of `009dbf23` fixes the sign and factor of 2. Bounded Q gives a uniform remainder; for GUE use its equivariant convex norm clipping as in §1, noting that the polynomial second moments differ from the true GUE ones by O(exp(−cN)) by the norm tail and Cauchy–Schwarz. This is a fixed k and the exponential-derivative moment bounds are dimension uniform. For every clock tooth θ_j∈[π/3,2π/3] its displacement therefore lies between 0.35/N and 0.7/N for all sufficiently large N. All angles move by at most 0.7/N, far less than the clock spacing 2π/n≈4π/N. Original interval length in radians is 1/(20N), i.e. fixed unfolded length 1/(40π). If the uniform origin lies in `(θ_j−1/(20N),θ_j)` then that old tooth belongs to the interval and no shifted clock tooth does; the multiple site is far away before and after the shift. These old-origin intervals are disjoint and there are asymptotic to n/6 of them, so the probability is asymptotic to 1/(480π).

Finally for this **single** h the actual count agrees with the deterministic shifted-background count at the *same numerical uniform origin* off an o(1) event. Indeed at each ordinary boundary β use the §3 moving-background Cayley certificate with Q_j=1/dist(β,f_h(θ_j)); since the deterministic background is fixed and β uniform, its sum is O_P(N log N). The variance bound integrated in h (or §1 Lipschitz bound and direct Poincaré) gives each centered A_h entry O(h²/√N) in RMS, and hence the weighted HS norm O_P(h²√N log N)=o_P(1). The distortion argument is not needed for this fixed-h actual-to-background link. The lower bound survives. This illustrates both why a calibrated coupling can be strong and why it must not be reported as a general same-origin physical identity.
