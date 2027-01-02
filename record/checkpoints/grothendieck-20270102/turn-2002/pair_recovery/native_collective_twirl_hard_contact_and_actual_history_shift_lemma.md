# Signed complete opposite-Weyl twirl: hard stationary contact localization with actual chronological entry-history shifts

**Native candidate; strengthening of cff81cda.** Keep exactly its corrected ordinary shifted-root state space (the actual two independently translated source cycles), exact ordinary deck/label permutation T_j, opposite full coefficient product C(ω), and exact relative one-grid increment

    1+d_j=C(T_jω)/C(ω)=e(e_j·(x−y+v)) exp(r_j),
    ||r_j||_{ρ_fixed}≤C/N.                                  (1)

Here x,y are the true shifted postmark roots, v=Jk/N, and r_j is the analytic relative phase/amplitude difference from adding the two opposite one-grid pure guiding translations, evaluated on the *old actual shifted* independent date arrays. This identity includes the ordinary adjacent Weyl cocycle e(e_j·v), small magnetic connector ribbons, determinant and vertical feedback changes. It is not a derivative of a raw modular parity sign. See cff81cda §1 for the exact branch-wrap argument and fixed-strip bounds. We use General 5d9ba97a's variable marked recurrence with the inverse-polylog shrinking Fourier strip (its small/large peel proof persists since ρ_N N^δ dominates every fixed polylog and ε=N^-1/2≪ρ_N), and its fixed exceptional external character allowance exp(C ε|l|). This source is **corrected** full shifted-root trace only; literal W6 on translated branches is not assumed to acquire a free adjacent-shift invariant ratio.

We prove arbitrary inverse-power signed localization of the complete opposite-Weyl twirl to a hard true shifted joining contact of the admitted slowly shrinking radius. We also establish a finite differential shift lemma to preserve actual real source entry histories in the collective integration by parts. The local stationary evaluation of the resulting contact sum and the original exceptional scalar cubic remain open.

## 1. Large polylog contact powers cost only polylog relative Wiener norm

Set D=Σ d_j d_j^# as in cff81cda, with analytic coefficient conjugation # (equals ordinary complex conjugation on the real independent date variables and real v). Its leading finite seam function is

    D₀(w)=Σ_{j=1,2}|e(e_j·w)−1|²,    w=x−y+v.

Thus D real∈[0,16] on actual roots for N large, and by (1) Δ=(D₀−D)/16 has norm O(N^-1) in a fixed strip uniformly. Put

    P=1−D/16=P₀+Δ,
    P₀(w)=1−D₀/16=3/4+(1/16)Σ_j (e(e_j·w)+e(−e_j·w)).

The crucial simple fact is that P₀ is a finite Fourier polynomial with NONNEGATIVE coefficients summing to one. For each integer a≤L and L=ceil((log N)^3), its powers have Fourier coefficients of l1 norm one and support |l|₁≤a in the two-dimensional w variable. On the full independent-date product algebra including periodic v, this is a character at the fixed pair of terminal dates and v only; its total independent-variable label length is at most 3a. Take shrinking strip ρ_N=c/L (decrease the fixed c across the finitely many iterations if needed). Then

    ||P₀^a||_{ρ_N}≤exp(3aρ_N)≤C,
    ||P^a||_{ρ_N}≤C(1+C/N)^a≤C'.

The second inequality is simply the binomial theorem in the unital Wiener algebra using ||Δ||≤C/N, not the norm of P raised L times crudely. Define

    χ=P^L, h=(1/16)Σ_{a<L}P^a, b_j=d_j^# h.

Then ||χ||_{ρ_N}=O(1), ||h||+||b_j||=O(L) there, and 1−χ=Σ d_j b_j exactly. This uses the special one-grid increment near a finite character; no more general localized phase functional calculus is needed here.

## 2. Exact signed contact expansion at the shrinking strip

The state-permutation identity of cff81cda is exact:

    Σ C R=Σ C χ R + Σ C 𝒟R,
    𝒟R=Σ_j[(b_j R)∘T_j^-1 − b_j R].

A one-grid relative root shift has fixed-strip sup-date displacement O(1/N). For analytic R with product-date norm at ρ, a strip loss ρ−ρ' at least c_J/L gives

    ||R∘T_j^-1−R||_{ρ'}≤ C_J L/N ||R||_ρ,

by the Fourier monomial inequality including real v shift (cff81cda §3). Thus starting any bounded fixed-strip analytic mark R₀, for fixed J, R_a=𝒟^aR₀ has smaller shrinking-strip norm ≤N^-a polylog. With 5d9's actual shifted signed trace bound at these strip widths, the complete normalized twirl (N² labels, two independent source signed trace costs C N², prefactor 1/N) obeys

    (1/N)Σ C R₀ = (1/N)Σ C χ Σ_{a<J} R_a + O_D(N^-D),

taking fixed J>D+4. No unsigned half-density count pays this remainder. The pure old guiding marks remain exact boundary translations, not external large scalar Fourier digits.

## 3. Signed analytic heat-majority guard, then legitimate hard support

Let g_rel(w) be the actual same type of analytic heat-majority torus ball bump as the original moving-hole construction, now applied to the two-dimensional relative physical coordinate w=x−y+v, with inner radius5r plateau 1−E_N and radius9r exterior ≤E_N, r the admitted slowly shrinking radius. E_N≤C exp(−cN(logN)^2). All fixed-order ε=N^-1/2 strip Fourier moments are polylog as in the actual mark family of 5d9. IMPORTANT: we do NOT need or claim an inverse-polylog strip norm for this heat-majority bump itself.

To show the complementary guard contributes negligible signed sum in each retained term χ R_a, expand

    P^L = Σ_{b<B} binom(L,b) P₀^{L−b} Δ^b + tail,

where B is a sufficiently large FIXED integer. By §1 the shrinking-strip norm of the tail is ≤C(L/N)^B exp(CL/N), hence arbitrary inverse powers after increasing B. The multiplier 1−g_rel(w) on that tail is a finite seam scalar Fourier mark: expand it in w, hence each mode supplies only one **exceptional external** character at the first shifted root of each source, with scalar e(l·v) of unit modulus. The 5d9 external-label cost exp(C ε|l|) is paid by its true ε-strip Fourier moments; the remaining analytic date tail still uses the shrinking strip. Thus this tail contributes O_D(N^-D) in the normalized twirl. No inverse-polylog norm for g_rel is used.

For each fixed b<B, the finite-variable factor

    H_b(w)=P₀(w)^(L−b) (1−g_rel(w))

has real sup ≤E_N+exp(−c L r²). Indeed on the inner radius5r, 1−g_rel≤E_N; outside it D₀≥c r² because ordinary torus characters separate the relative point from zero, so P₀^(L−b)≤exp(−c Lr²). Since r^-2=(logN)^{o(1)}, the bound is exp(−log^{3−o(1)}N), smaller than any inverse power. Each fixed weighted ε-strip Fourier moment of H_b is polylog: P₀^(L−b) has Fourier l1≤1 and support |l|≤L, so its moment is ≤C (1+L)^D exp(C ε L), and use convolution with the actual g_rel moment. Therefore

    Σ_l exp(C ε |l|) |Hhat_b(l)| = O_D(N^-D)                 (2)

for any fixed C,D. Proof split |l|≤N^σ with fixed 0<σ<1/2, where the real sup bound pays the polynomial count and exp(C ε |l|) bounded; on its complement use a sufficiently high fixed Fourier moment. This uses only finite-variable Fourier coefficients, not a dimension-dependent full-date strip estimate.

Expand H_b in its separate external seam characters as above, and expand only Δ^b R_a in the smaller full-date analytic Wiener norm. The actual shifted word trace bound with exceptional external characters pays (2), any fixed binomial polylog factors and all label counts. Consequently replacing χ by g_rel χ in each retained term costs O_D(N^-D), uniformly.

Now, AND ONLY NOW, impose the hard support dist_T²(x+v,y)<9r on the real shifted pair: on its exterior g_rel≤E_N. The full absolute shifted half-density mass grows at most exp(CM), and all retained R_a marks on real arrays are at most polynomial, as are χ and all label counts. Deep E_N=exp(−cN(logN)^2) absorbs that cost. We have proved the complete normalized twirl rewrite

    (1/N)Σ C R₀
      = (1/N)Σ_{dist(x+v,y)<9r} C g_rel(x−y+v) χ Σ_{a<J}R_a
                                  + O_D(N^-D).             (3)

This is an actual hard stationary **joining contact** of the shifted sources, not merely a coarse mark on their original unshifted roots. All differential corrections are retained. The argument does not evaluate the hard-contact stationary sum itself.

## 4. Finite signed differential shift of actual growing real history products

Here is the extension needed when R₀ includes the actual chronological g,q histories on the shifted sources. Their number of dates is ≤polylog, and each actual real a_t∈[0,1] has the maintained every-fixed-order ε-strip Fourier moments. We work with finite linear combinations of marks

    S(X,Y,v) ∏_{t∈history} ∂^{β_t} a_t(X_t),

with S bounded in the shrinking full-date algebra, all but a fixed number of β_t zero, and total nonzero derivative order bounded by a fixed constant (depending on the desired finite number of IBP steps). The actual differentiated-history marked word bounds of 5d9 apply to this class. For each convergent shifted Taylor expansion we give a rigorous signed tail bound instead of asserting an analytic norm for the full product.

A one-grid branch transport replaces X_t by X_t+Δ_t, with ||Δ_t||_{fixedρ}≤C/N uniformly over dates (and likewise the second shore). Taylor at each physical date:

    ∂^{β} a_t(X_t+Δ_t)
       = Σ_{α≥0} (∂^{β+α}a_t)(X_t) Δ_t^α/α!.

The series converges pointwise on the real arrays since the heat-majority mark is holomorphic on the ε strip and C/N≪ε. For any fixed total added derivative degree K, each coefficient is an actual one-date derivative mark and all its required fixed ε-strip Fourier moments are polylog; the analytic full-date coefficient Δ^α products have norm O(N^-K), and the number of such terms for fixed K is polynomial in ℓ. Thus those finite corrections have the stated class and gain N^-K polylog.

To justify discarding the infinite high-degree tail in a signed sum, fix the previously existing finite total derivative degree B₀. From the actual ε-strip exponential Fourier moment bound, for arbitrary added multi-index α the normalized derivative Fourier moment obeys

    || ∂^{β+α}a_t/α! ||_(Cε) ≤ polylog · (C'/ε)^|α| · (C'/ε)^|β|

(using |l|^|α|/α! against a larger fixed multiple of the ε exponential, absorbing fixed component combinatorics in C'; any already fixed β can instead be bounded by a larger fixed polynomial factor). This is a deliberately crude arbitrary-order estimate; low fixed orders use the stronger true polylog bounds. In each Taylor product term of total added degree K, peel every newly touched date (at most K) and the pre-existing fixed differentiated dates. The trace/operator norm of each extracted marked step is its actual ε Fourier moment times a fixed constant (and one trace-class extraction gives N). Arbitrary external Fourier modes from S or the shift coefficient are paid by exp(ρ_N|l|) there since ε≪ρ_N. Between extracted dates, the remaining real q/g chronological products satisfy the uniform variable marked-word bound of 5d9, with their actual sparse history support and arbitrary date characters. There are at most K+B₀+1 such contiguous blocks. Their constant or polylog factors per block, and all differentiated-date polylog prefactors, can be absorbed into (polylog)^{K+C(B₀)}. This argument uses no fixed-strip Fourier norms for the q,g history product.

The full signed cost of a Taylor term of degree K is therefore bounded by O(N^C) (polylog)^{K+C(B₀)} N^{B₀/2} N^{-K/2} times the input analytic S norm. Here Δ^K supplies N^-K, ε^-K=N^{K/2}, and the crude pre-existing derivative penalty is only a fixed N^{B₀/2}. Count the multi-index products of total K over T≤polylog dates and fixed physical components: their generating sum is bounded by the coefficient of (1−z)^(-cT), or the simpler upper bound (C max(T,1))^K (since a multiset of K labeled derivative choices is covered by ordered choices). Thus the sum of all K≥K₀ terms is bounded by a geometric tail with ratio polylog/√N, multiplied by a fixed polynomial N cost. Choose fixed K₀ large depending on the target inverse power and B₀; the signed tail is O_D(N^-D). For every fixed N, absolute convergence and termwise signed summation are legitimate, since the finite root library and the convergent Taylor expansions are finite in dates, and the just-derived summable bound gives uniform control of the signed tail. This is not a coefficientwise unsigned approximation multiplied by entropy.

Consequently T_j^-1 applied to a mark of the displayed class has an arbitrary-accuracy finite differential expansion, with constant term the unchanged physical history (plus the analytic S shift), positive added degrees gaining N^-K polylog, and fixed differentiated-date complexity. The analytic coefficient S itself changes by O(L/N) in the smaller shrinking strip as in §2. Multiplying b_j of norm O(L) and taking the discrete difference therefore gives an O(polylog/N) gain in this finite marked-word class, with an arbitrarily small signed remainder. Iterate any fixed J times, choosing a sufficiently high fixed Taylor truncation at each stage to dominate all later polynomial costs (or using exact identities first and replacing each finite-stage remainder at its final signed evaluation). The number of retained derivative-word terms is polylog^{O(J,K₀)}. Each gain accumulates in its analytic coefficient norm; all derivative orders remain fixed for fixed desired J,D. Thus the collective signed contact expansion in §2 holds with actual original shifted source history factors, retaining their finite derivative corrections. The signed guard removal in §3 also holds for this class, since its additional external seam labels can be combined with any distinguished derivative mark at that date or peeled as one fixed extra step; their actual exp(C ε|l|) cost remains what (2) pays.

After the analytic guard, the hard support step is still legitimate: all retained finite derivatives have polynomial-log sup on real arrays, their analytic coefficients bounded, and the actual exterior E_N absorbs the exponential absolute shifted-root mass.

## 5. Remaining critical stationary evaluation

The exact complete opposite-Weyl twirl (3), with its actual original histories and finite relative difference corrections if desired, is now localized by signed estimates to true shifted seam x+v≈y. Its critical join map and determinant are the exact nonlinear Half f19733 stationary duality; no Fourier-grid flat chirp substitution was made. This does not yet evaluate the resulting **hard-contact** signed stationary sum or identify it with the original independent source-target scalar exceptional contraction. In particular a pointwise stationary expansion around the local join cannot be multiplied by exponential unsigned mass. A genuine collective analytic stationary/Poisson remainder estimate (for instance relative to the exactly joined root arrays, with correct shifted histories and signed marked transfer) remains the needed next step. No native scalar cubic/J2/Sine2 value follows here.
