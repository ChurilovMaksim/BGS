# Uncompressed positive-word holonomy core inside the original signed short-block trace

**Native scope.** Literal N=41^n, original sharp static P, K=P U₂P, swap S and all-traceless flags removed. Retain the actual deep holonomy core and flux theorem ec90dc2f, true HS survival a16ca120 and exact PRP short-block insertion 3589ef89. This companion upgrades that replacement to the *uncompressed* genuinely random-unitary soft transfer, paying only a quadratic aperture-leakage error. No full sharp transfer replacement or signed half-clock deletion is proved.

## 1. Positive Fourier core with no plateau needed

On the unit circle choose a real even nonnegative nonzero smooth bump ψ supported in the angle interval |θ|<4τ. With normalized circle convolution, put

    g=(ψ*ψ̃)/||ψ||_2²,  ψ̃(z)=ψ(z^-1).

Then g is smooth real even, 0≤g≤1 by positivity and Cauchy–Schwarz, g(1)=1, and its support has chord radius ≤8τ<10τ. Its Fourier coefficients are exactly p_n=|ψ_hat(n)|²/||ψ||_2²≥0 and sum to one by Parseval. They are rapidly decaying; in particular Σ p_n n² is finite. Thus

    1−g(z)=Σ_n p_n(1−Re z^n)≤(1/2)Σ_n n² p_n |z−1|².   (1)

There is no assertion that g has a plateau. The proof of ec90dc2f (7),(8) needs only fixed smooth support (and separate smooth cutoffs equal to one on that support), not any plateau of g itself: the original small-support comparison of each g(M_i) against Q_i uses inverse separation with the support radius; the truncated logarithms equal Arg on that support; transformed axes use another larger cutoff equal to one over the whole truncated exponential spectrum. All those estimates therefore hold unchanged with this g. For quadratic insertion, (1) replaces the old plateau: 1−g²≤2(1−g) and (I−g)²≤1−g². In the two consecutive positive-contraction losses R=g_1 g_2² g_1, this gives

    <(I−R)x,x>≤C Σ_i||(M_i−I)x||²

by the same elementary decomposition as 3589ef89. R is a positive contraction commuting with S, and

    ||(I−P)R||+||(I−P)U₂R||+||(I−P)U₂*R||≤Cη_N,       (2)

with η_N=O(log²N N^-b_*), b_*>.99, including the fixed ordinary commutator rate. Constants may depend on fixed τ and on the chosen bump.

Each g_i=g(M_i) is the exact op-norm convergent convex average Σ_n p_n M_i^n. Since the literal mixed axes M_i are tensor products of two genuine physical adjoint unitaries with inverse signs, the finite product R=g_1 g_2² g_1 is an exact convex average of product adjoint unitaries on the two tapes. Define L_c=R U₂R on the full all-traceless Hilbert space. Its ℓth power is consequently the expectation of the corresponding physical random unitary word (\operatorname{Ad}V_1\otimes\operatorname{Ad}V_2\), with independent integer exponent draws from p at the eight g factors per soft date, the two physical shores correlated as specified by M_i. This is a true positive mixture of unitary superoperators, no exponential Fourier ℓ¹ penalty. It is not a two-copy independent law. On the full two-tape operator space its ordinary swap trace is exactly E|Tr(V_1 V_2)|²≥0, by the elementary swap and adjoint traces; subtract the scalar 1 and mixed flags zero for the all-traceless trace. The original bulk K^{h−ℓ} remains sharp and no positivity for its composition with this word is asserted.

## 2. Two-crossing cancellation at the sharp aperture

Let P⊥=I−P, R_P=PRP, and L=R_P K R_P acting on ran P. From (2) and selfadjointness of R, both P⊥R and RP⊥ have op norm Oη_N. Expand exactly

\[
 P L_c P-L = PRP^\perp U_2 RP+PRP U_2 P^\perp RP .       \tag{3}
\]

The first product has norm O(η_N²), since both PRP⊥ and P⊥U₂RP are Oη_N. The second also: its right P⊥RP is Oη_N, and its left PRP U₂ P⊥ is the adjoint of

    P⊥U₂* PRP=P⊥U₂*RP−P⊥U₂*P⊥RP,

both terms Oη_N by (2). Therefore

\[
 \boxed{\|P L_cP-L\|\le C\eta_N^2.}\tag{4}
\]

In addition ||P⊥L_cP||+||P L_cP⊥||≤Cη_N directly from the outside R factors in L_c=R U₂ R. All factors are contractions. For integer j≥1 the exact offblock recurrence

    P⊥ L_c^{j+1} P=P⊥L_cP·P L_c^j P+P⊥L_cP⊥·P⊥L_c^j P

implies ||P⊥L_c^jP||≤C j η_N. Now the compression recurrence

    P L_c^{j+1}P=P L_cP·P L_c^jP+P L_cP⊥·P⊥L_c^jP

shows by telescoping that ||P L_c^ℓ P−(P L_cP)^ℓ||≤C ℓ²η_N², where compressed powers act on ran P. The last term requires *both* crossings; a one-crossing op leakage cannot return to this block. Apply (4) once more by the unitary/contraction telescope on ran P to obtain

\[
 \boxed{\|P L_c^\ell P-L^\ell\|\le C\ell^2\eta_N^2.}\tag{5}
\]

For ℓ=1 the formula is just (4), and all constants are uniform in ℓ and N. The inequality may become trivial on very large ℓ; the actual allowed short scales below are far inside its useful range.

## 3. Exact consequence for the original signed clock trace

The true HS survival implies the trace norm bound at every h'=h−ℓ on a fixed positive proportional N band:

    ||K^{h'}||_1≤||K^floor(h'/2)||_F ||K^ceil(h'/2)||_F ≤ C N^{2−c_*}.

Since K^{h−ℓ} is supported on ran P and S commutes with P, the trace difference from replacing L^ℓ by full, uncompressed L_c^ℓ is ≤ the op norm in (5) times that trace norm. Apply 3589ef89, whose proof used only positive quadratic core loss and is unchanged for the autocorrelation g. Thus

\[
 \boxed{\begin{aligned}
 |\operatorname{Tr}(S K^h)-\operatorname{Tr}(S L_c^\ell K^{h-\ell})|
 &\le C\ell^{5/2}N^{1-c_*}(1+\log N)^C
       + C\ell^2\eta_N^2 N^{2-c_*}.
 \end{aligned}}\tag{6}
\]

For example ℓ≤N^{c_*/4} gives o(N) uniformly on the fixed clock band. The second error divided by N is at most O(N^{1−c_*/2−2b_*}log^4N)=o(1), with NO comparison required between c_* and 1−b_*. The exact canonical clock weighted replacement has o(1) total error at N^-2 normalization, including the nonsmooth literal tent weight. The uncompressed geometric one-sided flux bounds ec90dc2f now apply directly inside the actual inserted block, and its word expansion is a genuinely normalized positive probability mixture rather than a sharp Fourier monitor expansion. This improves the permissible native signed manipulation, not the evaluation of the surviving signed trace.

## Remaining parity/entropy frontier

The random integer words define a unital random-unitary channel on the *physical pair* Hilbert space, and their adjoint linear representation is the soft transfer. This permits actual channel or entropy inequalities within the inserted block. It does not imply mixing at the required tensor level: the two shores use the same exponent draws with opposite signs in the same word order, and the known scalar moment ladder bounds only linear one-shore terminal marks. With an arbitrary sharp remaining factor K^{h−ℓ}, the signed inserted trace cannot be replaced by the free positive squared trace of the random word. The chiral index sector and the below-sqrtη physical covariance/phase condition remain unresolved. No all-date soft replacement, native stationarity, complete W6 or J₂ conclusion follows.
