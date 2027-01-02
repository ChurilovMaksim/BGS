# Shrinking logarithmic independent-date Fourier weight in the native variable marked-word estimate

**Exact extension of the frozen source 5d9ba97ae628cb00a042c1f857938c526d32ba36ff79e0a96ddba33f76aab00c, raw checkpoint 54ed090a.** No new spectral assumptions. The same actual corrected real packet operator, sparse analytic shrinking history class, variable vacuum return estimates, optional bounded-deck digit words and fixed exceptional external Weyl characters are used. For each fixed K>0 take the independent-date Fourier weight

    ρ_N=(log(2N))^(-K).

The 5d9ba97a marked word and signed root trace estimates hold with this ρ_N replacing the fixed Fourier weight, and with constants independent of N (depending on fixed K and the stipulated symbol classes). In particular no C_{ρ_N} imported from the original fixed-cutoff TRACE1521 proof is used. This is a genuine shrinking-Wiener whole signed trace estimate, not a phase cancellation result or BGS universality. It extends the marked-word norm argument only; it does not assert that every marker or complex coordinate substitution has a bounded norm on the shrinking strip.

## 1. Exact input and statement

Write ε=N^-1/2, h=N^-1. Retain the actual equivalent rapidly contracting inner packet norm, vacuum P=JC, complement Q_0 and E_N of TRACE765/1521. At all chronological dates let a_t be real [0,1] scalar marks; except at ≤polylog(N) selected dates they are identically one. At selected dates the maintained tiny-strip Fourier moments of the original heat-majority g,q (or admissible fixed products) satisfy for every required fixed D,C_*>0

    Σ_k (1+|k|)^D exp(C_* ε |k|) |ahat_t(k)| ≤ (log N)^{C(D,C_*)},

and their actual ordinary quantizations have op norm ≤1+h polylog(N) by the positive AW comparison. A fixed number of exceptional dates may additionally have fixed-order derivative history marks, fixed external Fourier characters k_t, or pure guiding unitary Weyl factors at boundaries; the same tiny-strip derivative estimates are retained there. At arbitrary dates let l_t be the independent-date integer Fourier labels. The actual scalar multiplication marks are a_t exp(2πi(l_t+k_t)·x), keeping actual pure guiding Weyl marks distinct from scalar multipliers. Then for fixed K and fixed exceptional count/derivative orders,

    ||ordered word||_* ≤ polylog(N) exp(C m/N² + ρ_N Σ_t |l_t|_1
                                           + C' ε Σ_exception |k_t|_1),    (1)

and the ordinary trace absolute value is bounded by the same RHS times C N. The constant C is uniform over all m≥1; the selected date count bound stays polylog(N) as stipulated. If the maintained uniformly analytic unit-modulus deck digit phases f_t of TRACE1521 are inserted at arbitrary dates, replace C m/N² by C m/N. On a fixed proportional corridor m≤BN this latter factor is bounded C_B. The all-clock corrected no-pervasive-deck version is the faster exp(Cm/N²), compatible with every fixed microscopic Abel height s>0; the all-deck-character version requires the maintained clock cutoff when used for literal W6.

The proof uses exactly the variable return bound of 5d9ba97a, with its finite parity cancellations through order three on truly unmarked intervals, and modifies only the numerical absorption of label costs. We spell it out to check the quantifiers for shrinking ρ_N.

## 2. Small-label blocks: a polynomial threshold independent of ρ_N

Select once a sufficiently small fixed δ>0, as in 5d9ba97a, depending only on the fixed finite number of needed displacement Taylor seminorms. At a nonexceptional small-label step |l_t|≤R_N=N^δ choose the variable Taylor seminorm L_t≥1 obeying

    L_t² ≤ C B_t (1+|l_t|)^{2b},

where b is fixed, B_t is bounded at unselected dates and ≤polylog at the selected heat-majority dates. If deck digits are included, their per-date uniformly analytic fixed family only changes the constants. Real marks keep the near-vacuum central contraction up to h L_t and the real packet Taylor difference is ε L_t. Choose δ<1/(4b+4), decreasing if necessary so the inner Q_0 block contraction and full norm ceilings are uniform, as already proved in 5d9ba97a. In particular these choices use no ρ_N.

For any contiguous small-label block, that proof gives the exact summed variable-return recurrence

    ||block||_* ≤ C_b exp(C m_block h² + C h Σ_{t∈I∩block} L_t²),               (2)

where I comprises the dates not truly unmarked (l_t≠0 or selected history or nontrivial deck digit). On all-truly-unmarked connected returns the degree≤3 vacuum cancellation yields O(h²) per endpoint after the summable geometric return-length weights; on returns containing selected or Fourier-marked dates, the degree-zero plus odd parity cancellation gives O(h) times a localized sum of L_t² over that return. Summing endpoints charges each marked date by a fixed summable kernel, hence the actual term hΣ_{I} L_t² in (2), NOT h m max_t L_t². The fixed uniform prefactor C_b follows from the same inner contraction and full norm bounds; it does not depend on the Fourier weight. We need no new approximation of the long real word.

For every integer l≠0 with |l|≤N^δ use

    h B_t (1+|l|)^{2b} / |l| ≤ C N^{-1+δ(2b−1)} polylog(N).                  (3)

With our choice of δ the exponent of N in the RHS is strictly negative. Consequently for every fixed K, the RHS is o(ρ_N). With arbitrary predetermined fixed portions of the label budget (for example ρ_N/8), for all sufficiently large N uniformly in all t and these labels,

    C h L_t² ≤ C' h B_t + (ρ_N/8)|l_t|.                                     (4)

At l_t=0 this simply uses the first term. In the sum over I, the first terms at selected heat-majority dates cost polylog(N)/N=o(1), uniformly over m. First terms at unselected nonzero-label dates cost O(h) per date and can be absorbed into another (ρ_N/8)|l_t|, since h=o(ρ_N) and nonzero integer |l_t|≥1. If pervasive unit-modulus deck phases are present, their unselected first terms instead cost C m/N. Thus each small-label block obeys (1) with a fixed fraction (say ρ_N/4) of its label budget, modulo a uniform prefactor and either m/N² or m/N growth. Across all blocks the selected-date base costs sum once, not once per block.

## 3. Large-label peeling, fixed exceptional dates and trace

At any integer label l the actual real marked step operator and trace-class norm bounds from 5d9ba97a/TRACE1521 give

    ||M_{a_t exp(2πi l·x)} E_N||_* ≤ C B'_t exp(C ε |l|),
    ||M_{a_t exp(2πi l·x)} E_N||_{1,*} ≤ C N B'_t exp(C ε |l|),

where B'_t is uniformly bounded on ordinary unselected dates and polylog on selected/or fixed-order differentiated dates. The same holds with the uniformly analytic deck phase f_t. For every ordinary extra label |l|>N^δ peel this SINGLE step (leave the neighboring contiguous small-label blocks untouched). The actual costs per peeled date are the uniform block-boundary prefactor C_b, C B'_t and exp(C ε|l|). They fit in the remaining shrinking label budget because

    ε/ρ_N = N^-1/2(log(2N))^K →0,
    log(C_b C B'_t)/(ρ_N N^δ) = O(log log N/(N^δ(log N)^-K)) →0,              (5)

uniformly in t (with fixed selected class). Thus for N large the large-step costs plus one adjacent block prefactor are ≤exp((ρ_N/2)|l|). There are at most one more small blocks than large steps plus the fixed exceptional count. Allocate the fixed factor fractions in (4)–(5) slightly smaller if necessary, leaving a fixed margin below the total ρ_N Σ|l_t|. The prefactor of the first/last block is one fixed constant. This works even if the number of large ordinary labels grows with m; no alphabet-price multiplier or dependence on worst label is hidden.

At each of the fixed exceptional high-frequency dates extract the actual full operator factor separately. Its external mode k_t retains the explicit exp(C ε |k_t|) expense, not exp(ρ_N |k_t|); attached ordinary l_t is harmless since Cε≤ρ_N/8 for large N. Differentiated history factors pay polylog(N) per fixed exceptional date. Pure guiding W factors have exactly norm one in the equivalent packet norm and can be extracted individually. The finite number of extra block prefactors and selected derivative constants is thus at most one global polylog prefactor, independent of the external mode sizes and m. Combining with small blocks proves (1).

For the ordinary trace, cycle the word and extract one actual marked E_N step as trace-class using the same displayed bound with extra N. Apply the remaining contiguous-block argument to its complement. The extracted ordinary label uses its own reserved fixed fraction of ρ_N (or the same lower estimate as in (5)); an extracted exceptional label keeps its exp(Cε|k|) factor. Only one trace-class N is paid. This remains valid for a contiguous word of length one. No fixed L increasing like 1/ρ_N is required, and no constants from such a hypothetical bounded-label family enter the proof.

## 4. Corrected signed root trace, deck character and literal W6 cutoff

For the independent-date series R on the actual chronological variables define

    ||R||_{ρ_N}=Σ_{(l_t)} |R_l| exp(ρ_N Σ_t |l_t|_1).

Expand ONLY R and retain the real shrinking a_t as actual scalar operator markers, as in 5d9ba97a. The now uniform word estimate (1) yields the full corrected ordinary-root bound

    |Σ_{Fix F^m} c_x [∏ a_t(X_t)] exp(2πiΣ_exception k_t·X_t) R(X)|
      ≤ C N polylog(N) exp(Cm/N² + C' εΣ_exception|k_t|)||R||_{ρ_N},          (6)

with fixed differentiated factors and prescribed genuine pure guiding translated-word versions interpreted via the exact TRACE766 marked graph. The real graph identity applies Fourier termwise and the vertical determinant omission is exponentially small for m≥C_0 log N: all real marks are contractions except finite derivative factors of polylog sup, and Fourier characters/guiding phases modulus one. Its absolute comparison against the real unmarked half-density growth gives a polynomial-log times exp(−c m) error uniformly in all integer Fourier labels; summing the coefficients costs no more than ||R||_{ρ_N}. Arbitrarily short prefix clocks may instead stay in their exact quantum representation, where required. Corrected all-clock real-word growth on the RHS is exp(Cm/N²), as above.

With full-period deck characters, the exact bounded-digit unit-phase words of TRACE1521 §5 give the same estimate with exp(Cm/N); on every fixed m≤BN this is bounded C_B. For literal W6 on the actual ordinary fixed-root support, retain the exact bounded bare-Wiener ratio D_{N,m} from TRACE2130 §3, expand in its bare Fourier/deck characters and apply this uniform deck estimate before taking the absolute coefficient sum. Its full Wiener norm C_B on the fixed proportional corridor is unaffected by ρ_N (deck character words are a different family). Thus (6) is valid there for the literal signed W6 marker and arbitrary prescribed deck character, with the exact ratio included in signed conversion, not dropped. We do not upgrade this to an uncut literal all-clock Abel estimate at arbitrary microscopic height; use the independently maintained radial clock cutoff and its tail.

The extension is useful for actual signed discrete summation-by-parts marks whose analytic denominators/local partitions have only a shrinking logarithmic strip, provided their weighted Fourier norms are established in that strip. It does NOT prove such a bound for an arbitrary C^∞/Hölder marker, and it does NOT make an analytic substitution by a fixed nonzero complex displacement automatically bounded on that shrinking strip. Any such coordinate composition must separately retain a true strip margin or use real shifts and the established inverse-map analytic bounds. No two-cut shear cancellation, unsigned orbit estimate, or native spectral universality is inferred from this strengthened signed upper bound.
