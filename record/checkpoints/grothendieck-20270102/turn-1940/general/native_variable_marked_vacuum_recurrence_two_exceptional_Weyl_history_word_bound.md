# Actual variable marked vacuum recurrence for two exceptional Weyl modes and growing short entry histories

**Native signed estimate.** This extends TRACE1521's fixed analytic family and bounded-digit word estimate to a sparse set of polylogarithmically many dates carrying the ACTUAL shrinking heat-majority entry/no-hit marks, together with a fixed number of exceptional external Weyl characters and differentiated history factors. It is designed for the two separated terminal cuts of TRACE766 and the actual same-total-clock first-entry marks in 6049ff4c. It is an upper bound on the COMPLETE signed marked root trace, not an absolute sum over roots, and does not evaluate the same-clock skew or native J₂/Sine₂.

## 1. Precise mark class and estimates

Use the actual corrected half-density packet transfer E_N of TRACE765, equivalent rapidly contracting inner norm of TRACE1521 §§1–2, vacuum P=JC and Q_0=I−P (neither is the physical aperture or adjoint Q), and h=N^-1, ε=√h. For any total clock m≥1 let a_t, t=0,...,m−1, be real scalar marks with 0≤a_t≤1, equal to 1 except at at most polylog(N) selected dates. At the selected dates use the actual heat-majority g, q=1−g, or their fixed finite products. More generally the proof allows the maintained nonnegative analytic shrinking marks satisfying for every required fixed integer D and C_*>0

    Σ_k (1+|k|)^D exp(C_* ε |k|) |ahat_t(k)| ≤ (log N)^{C(D,C_*)},              (1)

and the real symbol near-contraction ||Op_N(a_t)|| ≤1+N^-1 polylog(N). These are actual for the original moving-ball heat-majority construction: native_boolean_occupancy_logarithmic_resolution_certificate §2 gives (1) from fixed-order derivatives on every fixed multiple of the ε-strip, including the complement and its products. The exact AW comparison (the same analytic mark class in f0f0c22a and TRACE2133) gives the near-contraction since AW(a_t) is a positive contraction. No fixed-width exponentially weighted Wiener bound for the shrinking a_t is assumed.

Permit arbitrary extra real integer Fourier labels l_t at all dates from an independent-date algebra series R. Also permit a fixed number r_* of exceptional dates, carrying additional physical torus characters e(k_t·x) of arbitrary integer frequency k_t, and/or fixed-order derivatives of the selected history marks (whose tiny-strip Fourier moments are polylog but whose real sup may be polylog instead of one). Multiple marks at the same date can be combined with the actual Fourier phase; a fixed number of genuine guiding unitary insertions W_k⊗I between steps can likewise be extracted individually. No assumption that the exceptional frequencies are small is needed for the word bound; in the intended Planck application |k_t|≤C√(N log N).

For fixed ρ>0 there are constants C,C' (depending on the allowed fixed derivative orders and r_*, not on m or the labels) such that the actual real ordered word obeys, in the equivalent packet norm,

    || ∏_t M_{a_t e((l_t+k_t)·x)} E_N ||
       ≤ (log N)^{C} exp(C m/N² + ρ Σ|l_t| + C' ε Σ_exception |k_t|),          (2)

and its ordinary trace absolute value is bounded by the same RHS times C N. The notation incorporates the stated differentiated exceptional factors and k_t=0 at all other dates. For a fixed uniformly analytic per-date unit-modulus deck digit family f_t of TRACE1521 §5 inserted at ANY dates, the corresponding bound is identical except for replacing C m/N² by C m/N. In particular on any fixed m≤BN corridor this deck-character version is C_B N polylog times the label factors. The faster all-clock corrected bound with no pervasive deck digits is useful under every fixed positive microscopic Abel damping; we do NOT assert that the slower all-deck-character bound admits that summation at arbitrarily small radial height without a cutoff.

## 2. Variable label norm, parity and exact return cancellations

Let A_t=M_{a_t e(l_t·x)} E_N for a nonexceptional small-label date, and choose a positive fixed exponent δ sufficiently small below; here |l_t|≤N^δ. The same proof applies with f_t of the preceding deck family multiplied into a_t. Define L_t≥1 to majorize the required fixed-order tiny-strip Fourier moments, multiplied by a fixed polynomial in (1+|l_t|); take L_t=C_0(1+|l_t|)^b for unselected dates and ≤polylog(N)(1+|l_t|)^b for selected dates (b fixed, increased below if needed). The exact split multiplier and fixed positive radius gain of E_N (TRACE765 §D, TRACE1521 §3) give

    A_t = A_t^0 + ε A_t^1 + R_t,
    A_t^0=(Y_t⊗I)E_0,
    ||A_t−A_t^0||_*≤ε L_t,   ||R_t||_*≤ε² L_t,

where Y_t=Op_N(a_t e(l_t·x)), and A_t^1 is odd for transverse parity. To justify uniformly in small l_t, shift the Fourier coefficients of a_t by l_t: each needed polynomial moment grows by (1+|l_t|)^b and its real packet factor by exp(C ε|l_t|)=O(1). The actual finite-order displacement remainders after the E_N radius gain are exactly the estimates of TRACE1521. Products with the fixed analytic unit phase f_t have the same polynomial moments by convolution. These estimates do not require a fixed exponential strip for a_t, only (1).

The central norm satisfies ||Y_t||≤1+h L_t after enlarging L_t. Indeed exact Weyl multiplication compares Op_N(a_t e(l_t·x)) with W_{l_t} Op_N(a_t) at norm error ≤C h |l_t| Σ|u||ahat_t(u)|. With f_t, use Weyl comparison for first multiplying f_t (its Op norm ≤1+Ch), then doing the same external translation. For truly unmarked dates a_t=1,l_t=0,f_t=1, use A_t=E_N and Y_t=U's unmarked central factor as in TRACE765. Choosing δ small ensures ε max L_t→0 on all small-label dates, since selected polylog factors are N^o(1). Consequently the absolute full operator norm is uniformly bounded and inner factors Q_0 A_t Q_0, Q_0 A_t^0 Q_0 have norm at most a fixed ρ_0<1 (e.g. .4), independently of m, the marks and the labels. The vacuum one-step bound is

    ||P A_t P||_*≤1+C h L_t²                                                     (3)

by TRACE1521 exact order-zero vacuum and odd-parity first-order zero. On truly unmarked dates replace (3) by 1+C h². This last assertion uses TRACE766 §1: the unmarked order≤3 formal vacuum coefficient identity (including degree1,2,3 cancellations) and the uniform O(ε⁴) one-step remainder of TRACE765, not merely transverse parity.

For a connected inner return from vacuum before step i to vacuum after step j, R_{ji}=P A_j Q_0 A_{j−1} Q_0 ... Q_0 A_i P, j>i, let b_0=j−i+1. Its degree-zero term is zero for arbitrary chronological central Y_t: expand the exact order-zero vacuum identity TRACE1521(2), then induct on subword length, removing all proper connected returns. The first coefficient is zero by parity. Exact once/twice-telescoped finite product remainder therefore gives

    ||R_{ji}||_* ≤ C h ρ_0^{max(b_0−4,0)} b_0 Σ_{t=i}^j L_t².                 (4)

Indeed a single second-order remainder costs h L_t; two first differences cost h L_t L_u; untouched inner factors contract and at most two such factors are lost. Bound the sums by a constant times b_0 Σ L_t². The same proof controls any chronological order. Crucially this is a bound involving the actual local sum over that return, not max_t L_t².

If the connected return contains ONLY truly unmarked dates, its coefficients of degrees 0,1,2,3 are all zero. For fixed subword length use TRACE766's full degree≤3 unmarked vacuum identity, insert P+Q_0 at every intermediate cut, and induct on length: every proper connected return vanishes to that order, each one-step vacuum factor has degree-zero physical block only, and the full vacuum word has exactly its degree-zero physical product. Thus only the full connected return's degree≤3 coefficient remains and must vanish. With E_N's uniform through-degree-three expansion and ε⁴ remainder, finite-product Taylor by successive telescoping bounds all terms with four total orders (a remainder, or up to four insertions); untouched inner factors contract by ρ_0, and a fixed number of factors are lost. Hence on these unmarked returns

    ||R_{ji}||_* ≤ C h² b_0^4 ρ_0^{max(b_0−6,0)}.                              (5)

This is the all-clock improvement; it is a finite Taylor identity with bounded remainders, not an assumption of convergence of any long complex Taylor family. The finite degree-zero identity applies to every fixed subword before the uniform estimates are combined.

## 3. Summed variable recurrence, no m times worst history norm

For any contiguous small-label block, solve the exact inner recursion and substitute in the vacuum recursion as in TRACE1521 §3. With M_j=max_{t≤j}||p_t||_* for its vacuum trajectory, and b_j the excess in (3) plus the sum of (4)/(5) over incoming returns at j,

    M_j ≤ (1+b_j) M_{j−1}+C ρ_0^{j−1}||q_0||_*.

The final inner component is bounded by a geometric convolution of these vacuum suprema and the decayed initial inner component, with uniform constant.

Let I be the set of NOT truly unmarked dates (including any nonzero l_t, selected history date, or nontrivial deck digit). A return containing any t∈I has Σ_{u=i}^j L_u²≤C b_0 Σ_{u∈I∩[i,j]} L_u², because the other L_u are uniformly bounded and L_t≥1. Apply (4) with this inequality and sum over all endpoints j and starts i in the block. Each given t contributes at most

    C h L_t² Σ_{b_0≥2} b_0³ ρ_0^{max(b_0−4,0)} ≤ C' h L_t².

The third power accounts for b_0 possible windows of that length containing t. The all-unmarked returns (5) cost C h² per possible endpoint, by the summable length series. The same splitting applies to (3) and its unmarked improvement. Therefore EXACTLY

    Σ_j b_j ≤ C [m_block h² + h Σ_{t∈I∩block} L_t²].                          (6)

Iterating the scalar recurrence gives uniform block norm C_b exp(C m_block/N² + C N^-1 Σ_{I∩block} L_t²). C_b is independent of the labels and selected marks once N exceeds their fixed-class thresholds: all endpoint/full norms and inner contractions were uniform. This avoids charging the largest history derivative at every unmarked step.

For small l_t≤N^δ choose δ<1/(4b+4), decreasing if necessary. At each t∈I, L_t²≤C B_t (1+|l_t|)^{2b}, B_t=1 for unselected dates and polylog for selected dates. For any prescribed ρ>0 and all large N,

    C N^-1 L_t² ≤ C' N^-1 B_t + (ρ/4)|l_t|,                                    (7)

because for integer l_t≠0 the ratio of the polynomial growth to |l_t| is at most C N^{δ(2b−1)} polylog, which is o(N). At l_t=0 use the first term. If no pervasive deck digits are present, the sum of the first terms is contributed only by selected dates (polylog/N=o(1)) and by nonzero l_t, the latter harmlessly absorb into another ρ|l_t|/4. If deck digits may occur at all m dates, the first terms contribute at most C m/N plus o(1) from selected dates. We obtain the desired small-label block bound with exp((ρ/2)Σ|l_t|) and either m/N² or m/N growth, as specified.

## 4. Peel large labels and fixed exceptional dates, one trace-class extraction

For any integer l (no small-label assumption), the actual factor norm in TRACE1521 §4 and the tiny-strip moment (1) yield

    ||M_{a_t e(l·x)}E_N||_*≤C B_t' exp(C ε|l|),
    ||M_{a_t e(l·x)}E_N||_{1,*}≤C N B_t' exp(C ε|l|),                       (8)

where B_t'=polylog at selected or differentiated dates and bounded otherwise. The real packet modulation norm is bounded by a fixed multiple of exp(C ε|l|), the scalar mark multiplier is obtained by its absolutely convergent tiny-strip Fourier series, and trace class comes from E_N. The same holds with the original fixed deck phase f_t. For |l|>N^δ, peel this step and split the remaining word into the contiguous small-label blocks of §3. Their C_b prefactors, one per block, plus the polynomial-log B_t' factors of peeled large steps can all be paid by exp((ρ/2)|l|) for those large labels (after N large). This works independently of how many such dates occur. For the fixed exceptional dates, peel separately and use (8) with l+k, paying the finite product of B_t' by a single polylog prefactor, exp(C ε|k|) only for the fixed external frequencies, and the extra l by exp(ρ|l|) (adjust fractional allocation in (7) if needed). Genuine pure guiding marks W_k⊗I have norm one in the equivalent packet norm and can be treated as additional fixed boundary factors. If a distinguished derivative mark sits on the same date, combine before extraction. No expense e^{ρ|k|} is imposed on the exceptional external label itself.

Multiplying the contiguous block and exceptional estimates proves (2). For the trace use cyclic order to extract one actual marked E_N step as trace-class using (8), and apply the same bound to the remaining contiguous word. This changes prefactor by at most another C N polylog with unchanged label exponent (the fixed budget portions can be initially smaller), valid also when the extraction is a large or distinguished label. Thus an arbitrary chronological analytic independent-date perturbation R can be summed in its FIXED A'_m weighted Fourier norm by expanding ONLY R, while the actual shrinking q,g factors remain physical operator marks. There is no product of fixed-strip q Fourier norms on growing histories.

## 5. Exact corrected root and literal W6 versions, clock scope

For the ordinary root coefficient c_x of TRACE1496/1521 with the exact omitted vertical factor, real marked graph trace applies to each Fourier term of R, and to fixed pure guiding inserted translations by TRACE766. The vertical error is exponential on proportional clocks or m≥C_0 log N: all real q,g∈[0,1], external Fourier characters and pure guiding translations have modulus-one phases, and only finitely many differentiated real factors have polynomial-log sup. The actual absolute half-density bound and .2^m vertical contraction yield an additive O(polylog exp(−c m)) per Fourier word; summing R's norm is harmless. Hence the complete corrected ordinary signed root bound is

    |Σ_{Fix F^m} c_x [∏ a_t(X_t)] exp(2πi Σ_extra k_t·X_t) R(X)|
       ≤ C N polylog exp(C m/N²+C' ε Σ_extra|k_t|) ||R||_ρ,                 (9)

with the stated differentiated factors, for m≥C_0 log N, and the exact fixed pure guiding marked graph version as well. Shorter physical clocks can always be retained as exact quantum prefixes where required. Corrected all-clock real-word estimate permits fixed positive radial damping e^{-s m/N}, since exp(C m/N²) grows more slowly. We do not claim relative smallness of an individual signed trace.

For literal W6 β_{N,m} on the ordinary periodic root support, retain the EXACT ratio D_{N,m} from TRACE2130 §3 (native_exact_w6_analytic_low_hit_shore_deletion_v2): its full bare Wiener norm is bounded C_B on 1≤m≤BN and its bare Fourier characters are the exact bounded-digit chronological unit phases of TRACE1521 §5. Expand that ratio (and any requested extra deck character) in its absolutely convergent bare Fourier series, apply the above all-deck-character word estimate uniformly, THEN sum the coefficients. This gives (9) for the literal W6 ordinary roots on each fixed proportional corridor, with exp(C m/N) absorbed in C_B. The ratio is not dropped or identified with the corrected coefficient: in exact trace reconstruction it remains a deck-character weighted corrected word. The signed remainder estimate applies to it, but the absence of arbitrary-small-height all-clock control of the literal ratio requires the maintained compact clock cutoff and its separately established tail for the observable being studied. No assertion is made for replacing literal all-clock root sums by an uncut corrected physical resolvent merely from this bound.

This theorem supplies a uniform two-exceptional-mode signed history bound with at most polylog marked dates and no root entropy. It is specifically the norm input for the exact multi-terminal phase factorization and finite history differential corrections; it does not identify the inverse join ratio of the actual split source histories with a flat quantum swap or prove the signed skew cancellation.
