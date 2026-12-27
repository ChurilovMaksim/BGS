# Single complete one-step adjoint moment: a linear metric inverse at fixed literal physical coupling on the native tower

**Registry:** BGS-TRACE-1780. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**New quantitative strengthening of native-single-moment-exact-inverse.md.** Unlike that exact algebraic result this proof does not differentiate approximately equal moment data. It extracts low Weyl probe responses of a *single observed* operator-valued first moment at the actual fixed physical \(\tau\), controls all higher-order terms by an exact difference of finite-N commutator series, and uses an explicit triangular inverse of the native horizontal/hopping covariance polynomials. This gives linear stability of the fixed-support score modulo the four half-shifts. No full-adjoint individual-atom recovery from one mixture, or inference from long-time conditional data, is asserted.

## 1. Theorem (literal physical coupling)

Take \(\tau=10^{-80}\), \(N=41^n\ge10^{40}\), the actual native centered score coefficients \(g\) on their fixed 32 Weyl carriers \(S\) (in the unwrapped ordinary Weyl convention fixed below), and any centered Hermitian \(h\) on the same support with \(\|h\|_1\le M=10\). The actual reference has \(\|g\|_1\le10\); \(\|v\|_1\le L=10\), \(s=32\), \(C=7L^2=700\). Both use the same actual bare \(M_N\). Let \(H=(\tfrac12\mathbb Z/\mathbb Z)^2\) be the complete fixed one-step h=0 fibre and \(a^y_v=e(v\cdot y)a_v\). No algebraicity of h is required here. Suppose
\[
 \left\|\frac14\sum_{y\in H}\operatorname{Ad}(e^{iN\tau A_{h^y}(0)}M_N)
           -\frac14\sum_{y\in H}\operatorname{Ad}(e^{iN\tau A_{g^y}(0)}M_N)
                 \right\|_{2\to2}\le\varepsilon,\qquad
                   0\le \varepsilon\le10^{-246}.
\tag{1}
\]
The norm is the complete normalized-HS adjoint operator norm, not a scalar moment. Then
\[
 \boxed{\quad \min_{y\in H}\|h-g^y\|_{\ell^2(S)}
                   \le 2\cdot10^{51}\,|\tau|^{-2}\varepsilon .\quad}     \tag{2}
\]
These intentionally loose constants and enormous finite onset make the proof explicit; the claim is uniform as N→∞ and \(\varepsilon\to0\) at the **fixed physical** time, even when \(N\tau\to\infty\).

With the exact two native nonzero parity-basis Fourier coefficient calibrations of the prior inverse, the translate in (2) is y=0 (the bound is at most \(2\cdot10^{-35}\) under (1), far below the calibration amplitudes). The normalized-HS Duhamel argument then gives physical matrix difference at most \(2\cdot10^{51}N|\tau|^{-1}\varepsilon\). Consequently for the canonical squared tent energy, at fixed \(\tau\), square-root error is \(O_w(N^{5/2}\varepsilon)\), ordinary additive error \(O_w(N^3\varepsilon)\), and a coupling of the normalized empirical eigenphase measures has mean unfolded circular transport \(O(N^2\varepsilon)\). Thus sufficient precisions are respectively \(o(N^{-5/2}),o(N^{-3}),o(N^{-2})\). These are coefficient-inverse stability rates, **not** the stronger direct full-adjoint atom matching of the two-moment theorem.

## 2. Exact unwrapped Weyls and low-probe extraction from a single moment

In the actual raw convention \(T_N(a,b)\psi(x)=e_N(b(x+h_N a))\psi(x+a)\), \(h_N=2^{-1}\pmod N\), for integral v=(k,ℓ) define
\[
             W_v=(-1)^{k\ell} T_N(\ell,k).
\]
Since N is odd, this unwrapped ordinary gauge obeys exactly
\[
 W_vW_w=e^{-\pi i\sigma(v,w)/N} W_{v+w},\qquad
 \sigma(v,w)=v_1w_2-v_2w_1,
 \qquad
 iN[W_v,W_w]=2N\sin(\pi\sigma(v,w)/N)W_{v+w}.
\tag{3}
\]
Indeed the raw product phase is \(e_N(-h_N\sigma)=(-1)^\sigma e^{-\pi i\sigma/N}\); the two gauge signs and the target gauge cancel \((-1)^\sigma\). This formula is on integer labels, not a false periodic ordinary convention; raw labels remain periodic and ordinary labels acquire their actual signs under wraps. Also \(W_{-v}=W_v^\ast\). Re-expressing both native and alternate fixed-support coefficients in this gauge changes only fixed signs of carriers, preserving all norms and parity blocks. In particular hopping coefficients with even k are unchanged, those with odd k are uniformly signed. All low labels below have no aliases because N is far larger than \(4L+10\).

Cancel common \(\operatorname{Ad}(M_N)\) on the right in (1). Put \(D_a=iN[A_a(0),\cdot]\), \(T(a)=\frac14\sum_y e^{\tau D_{a^y}}\) the resulting actual one-step kick adjoint average. For each integer net label u indicated below and probe \(d=\pm e_1,\pm e_2\), let
\[
           Z_{u,d}(a)=\langle W_{d+u},(T(a)-I)W_d\rangle_2 .
\tag{4}
\]
These are scalar entries of the single complete observed adjoint operator, with no numerical derivative in time. Their differences are all bounded by ε. Averaging over H retains precisely words in the coefficient slots with total input parity even-even; this statement is true even at higher order when output labels may wrap, because signs act on **input coefficient vectors**. No parity equivariance of nonlinear output probes is assumed.

Define the following finite ideal features \(\mathscr J(a)\), with a maximum absolute complex-coefficient norm for their differences:
- for every support label u of even-even parity, its score coefficient \(a_{0,u}=a_u\);
- for all even \(k\in[-16,16]\), the two coefficient lists \(R_k,S_k\) at the hopping net labels \(u=(k,2)\);
- for all even \(k\in[-18,18]\), the horizontal quadratic coefficient list \(Q_k\) at \(u=(k,0)\).

The last two are defined by the exact *ideal* polynomial expressions
\[
 \begin{split}
 R_k(a)&=\sum_{v+w=(k,2),\,v\equiv w\bmod2}\ell_v\ell_w\,a_va_w,\\
 S_k(a)&=\sum_{v+w=(k,2),\,v\equiv w\bmod2}k_vk_w\,a_va_w,\\
 Q_k(a)&=\sum_{v+w=(k,0),\,v\equiv w\bmod2}k_vk_w\,a_va_w.
 \end{split}
\tag{5}
\]
There are only finitely many fixed integer labels; absent coefficients zero. These features are H-invariant because each quadratic pair has equal input parity, and the linear block is even.

We construct actual observable features \(\mathscr J_{N,\tau}^{\rm obs}(a)\) from (4). For an even nonzero u in S choose a coordinate unit d with \(|\sigma(u,d)|\ge1\). The antisymmetrized entry
\[
  \frac{Z_{u,d}-Z_{u,-d}}{2\tau\, [2N\sin(\pi\sigma(u,d)/N)]}
\tag{6}
\]
has linear term exactly \(a_{0,u}\). The denominator factor has absolute value ≥4 by the chord inequality since |\sigma|≤L≤N/2. For the other lists use the symmetric entry
\[
                    \frac{Z_{u,d}+Z_{u,-d}}{(2\pi)^2\tau^2},
\tag{7}
\]
with \(d=e_1\) for R and \(d=e_2\) for S, Q. The entire linear term cancels, and the quadratic coefficient is exactly
\[
 \sum_{v+w=u,\,v\equiv w\bmod2}
 \frac{N^2}{\pi^2}\sin(\pi\sigma(w,d)/N)
                      \sin(\pi\sigma(v,d)/N)
                      \cos(\pi\sigma(v,w)/N)\,a_v a_w .
\tag{8}
\]
Indeed the ordered two-slot product on \(W_d\) contributes
\((2N)^2\sin(\pi\sigma(w,d)/N)\sin(\pi\sigma(v,d+w)/N)\).
For \(-d\) the first sine reverses sign; their sum is
\(2(2N)^2\sin(\pi\sigma(w,d)/N)\sin(\pi\sigma(v,d)/N)\cos(\pi\sigma(v,w)/N)\).
The Taylor factorial 2 and normalization in (7) give (8). No lower-order aliases are possible, by the bound on finite labels. Since \(\sigma(v,e_1)=-\ell_v,\ \sigma(v,e_2)=k_v\), the ideal target when replacing the sine/cosine factors by their leading values is exactly (5).

Most importantly this replacement and the higher-order remainder are **Lipschitz in the score difference**. For integers \(|b|,|c|\le L,\ |a|\le L^2\),
\[
 \left|\frac{N^2}{\pi^2}\sin(\pi b/N)\sin(\pi c/N)\cos(\pi a/N)-bc\right|
                 \le 10 L^6/N^2 .
\tag{9}
\]
Write the normalized sinc factors (continuous value one at zero), each modulus ≤1; use \(|\operatorname{sinc}z-1|\le z^2/6\) and \(|\cos z-1|\le z^2/2\) for real z, and triangle on product differences. The bound is \(|bc|\pi^2[(b^2+c^2)/6+a^2/2]/N^2\le10L^6/N^2\). The difference of ordered coefficient products sums to at most \(2M\|a-b\|_1\) over all relevant pairs, since each two-term telescope has one changed coefficient and one bounded list. Thus the quadratic-factor error in (8) has Lipschitz bound \(20ML^6N^{-2}\|a-b\|_1\).

For each actual probe \(W_{\pm d}\) the exact scaled commutator series estimates of the fixed-physical inverse give terms of degree ≥2 in a **difference** of scores of norm at most \(8C^2M\tau^2\|a-b\|_1\), and terms of degree ≥3 at most \(16C^3M^2|\tau|^3\|a-b\|_1\). Both follow by ordered r-slot telescope, no alias assumption: the incoming integer label at slot r has length at most \(1+(r-1)L\), scaled commutator bound ≤Cr, coefficient factor r and sum \(\sum_{r\ge2}rx^r\le8x^2,\sum_{r\ge3}rx^r\le16x^3\), \(x=CM|\tau|\ll1/2\). Apply in (6) (both probes, denominator ≥8|\tau|), or (7) (both probes, denominator \((2\pi)^2\tau^2\ge36\tau^2\)). Since \(2C^2M\le C^3M^2\), both difference remainders bounded by \(C^3M^2|\tau|\|a-b\|_1\). This is an exact finite-N estimate on the remainder of the observed response, with all high-order wraps included.

Combining, the observable features equal the ideal features plus a map \(\mathscr E_{N,\tau}\) with
\[
 \|\mathscr E_{N,\tau}(a)-\mathscr E_{N,\tau}(b)\|_\infty
      \le E_N\|a-b\|_2,\qquad
 E_N=\sqrt{s}\big(C^3M^2|\tau|+20ML^6/N^2\big)< 2\cdot10^{-69}.
\tag{10}
\]
The numerical inequality uses \(\sqrt{32}<5.7,\ N\ge10^{40},C=700,M=10\). The observable features are H-invariant because their entire input moment is H-invariant by permutation of the four signed coefficient inputs, regardless of high-order odd-modulus wraps. Their measured difference under (1) is at most \(|\tau|^{-2}\varepsilon\): two scalar errors ε divided by the denominators in (6) or (7), with the above lower bounds and \(|\tau|\le1\). It follows that
\[
 \eta(a,b):=\|\mathscr J(a)-\mathscr J(b)\|_\infty
           \le |\tau|^{-2}\varepsilon+E_N\|a-b\|_2
\tag{11}
\]
for the compared scores, including any H shift. This is the precise fixed-time low-probe alternative to trying to differentiate approximate analytic moment equality.

## 3. Quantitative ideal covariance inversion by descending Laurent coefficients

For the hopping +1 carriers write the even and odd Laurent polynomials
\[
 f(z)=\sum_{k\ {\rm even}}g_{(k,1)} z^k,\qquad
 q(z)=\sum_{k\ {\rm odd}}g_{(k,1)} z^k,\qquad
 \mathcal D=z\,d/dz .
\]
They have exponents within [-8,8] and [-7,7] respectively, and their native coefficients have magnitude at most 1/200=.005. The leading magnitudes are \(|f_8|=1/800,\ |q_7|=1/400\) from \(r_8=-1/4,r_7=-1/2\) and the raw hopping coefficient \((-3-4i)/1000\); ordinary gauge preserves those magnitudes. The ideal features at \(\ell=2\) in (5) are precisely the Laurent coefficients of
\[
                   R=f^2+q^2,\qquad S=(\mathcal D f)^2+(\mathcal D q)^2 .
\]
For candidate h define f′,q′ likewise. Let \(\eta=\|\mathscr J(h)-\mathscr J(g)\|_\infty\le10^{-41}\). Claim that after independent signs on the two hopping blocks, all their positive-hop coefficient errors are at most \(10^{37}\eta\).

For complex numbers a,b, the identity \(|a^2-b^2|=|a-b||a+b|\) implies \(\min_\pm|a\mp b|\le|a^2-b^2|/|b|\) for \(b\ne0\), since the larger of \(|a-b|,|a+b|\) is at least \(|b|\). The top coefficients give
\[
 R_{16}=f_8^2,\quad R_{14}=2f_8 f_6+q_7^2,\quad
 S_{14}=96 f_8 f_6+49 q_7^2,\quad q_7^2=S_{14}-48R_{14}.
\]
Thus choose a sign on f′ with leading error ≤800η, and on q′ with leading error ≤19600η. These signs preserve all ideal features (square each same-parity block) and the centered Hermitian score (negative hop coefficients conjugate). The new leading magnitudes are ≥1/1600 and ≥1/800 respectively, since η≤10^-41. Then the R14 equality with error gives
\[
 |2 f'_8(f'_6-f_6)|\le 50\eta+2(800\eta)|f_6|
                   \le58\eta,
 \qquad |f'_6-f_6|\le46400\eta .
\]
In particular initial recovered errors ≤\(E_0=50000\eta\).

For each even \(k=12,10,8,6,4,2,0\) in descending order, the next unknown coefficients are \(f_{k-8},q_{k-7}\) (include zero slots as zeros, even if absent from the support). In R_k the distinguished terms are \(2 f_8 f_{k-8}+2q_7 q_{k-7}\) and in S_k they are \(16(k-8)f_8 f_{k-8}+14(k-7)q_7 q_{k-7}\). All other product terms involve previously recovered exponents; no smaller exponent can occur since its partner would exceed the respective leading exponent. There are at most 17 ordered terms total per coefficient (9 even slots and 8 odd slots). Suppose previously recovered errors ≤E, with \(E\ge\eta,\ E\le.005\). Known candidate coefficients then have magnitude ≤.01, reference ≤.005; each known product difference is ≤.015 E. Thus the residual R,S known product differences have bounds .255E and 16.32E respectively (for S multiply by 64). Subtract equations, keeping candidate leading coefficients in the unknown difference terms to avoid multiplying previous leading error by a large unknown candidate. The remaining leading errors multiply reference next coefficients ≤.005, adding at most .02E and 1.28E. With \(a=f'_{k-8}-f_{k-8}\), \(b=q'_{k-7}-q_{k-7}\), the resulting system is
\[
   2 f'_8 a+2 q'_7 b=U,\qquad
   16(k-8) f'_8 a+14(k-7) q'_7 b=V,
 \qquad |U|\le\eta+.275E,\quad |V|\le\eta+17.6E .
\]
Eliminate: \(8(k-8)-7(k-7)=k-15\ne0\) with \(|k-15|\ge3\), and \(|8(k-8)|\le64, |7(k-7)|\le49\). Using the already secured leading magnitudes, 
\[
 |a|\le(50\eta+31.075E)/(3/800),\quad
 |b|\le(65\eta+35.2E)/(3/400).
\]
Both ≤\(20000(\eta+E)\le40000 E\). Therefore all recovered errors after seven steps ≤
\(50000\cdot40000^7\eta<10^{37}\eta\).
This bound is ≤10^-4 when \(\eta\le10^{-41}\), so every induction premise about previously recovered candidate magnitudes was justified, not presumed. The leading denominators were secured before any recursion. Hermiticity determines negative-hop coefficients by conjugation and reversal, hence their errors are bounded by the same \(E=10^{37}\eta\).

The remaining odd diagonal block is recovered from Q_k after subtracting known hopping and even diagonal contributions. The latter even scores differ by at most η in each coefficient, since they are linear features. For each \(k\) there are at most 32 contributing ordered pairs with total (k,0) (once v specified the partner is determined). The horizontal factors have modulus ≤100. On even diagonal pairs each product difference ≤20η using bounded mass M=10; their entire contribution difference ≤64000η. On the hopping pairs of same parity, the already aligned coefficients give product difference ≤.015E (candidate magnitude ≤.01). Their contribution ≤48E. Signs on whole blocks do not change any quadratic terms. Thus the residual derivative-square coefficient difference is at most \(64001\eta+48E\le5\cdot10^{38}\eta\). Let
\[
     P(z)=\sum_{k\ \text{odd}} k g_{(k,0)} z^k,\qquad
     P'(z)=\sum_{k\ \text{odd}} k h_{(k,0)} z^k.
\]
We have \(\|P'^2-P^2\|_{\ell^2}\le4\cdot10^{39}\eta\), since the exponent range [-18,18] has 37 slots. The reference \(\|P\|_2>3\): \(g_{(7,0)}\) real part \(1/2+r_7/10=9/20\), so its k-weighted magnitude at least 3.15.

Use the elementary product lower bound for polynomials of degree at most d,
\(\|AB\|_{\ell^2}\ge 2^{-2d}\|A\|_{\ell^2}\|B\|_{\ell^2}\).
Here is a self-contained justification. For a nonzero polynomial \(A=a\prod_i(z-r_i)\), define \(\mathfrak m(A)=|a|\prod_i\max(1,|r_i|)\). It is multiplicative by the root formula. The coefficient \(\ell^1\) norm is at most \(|a|\prod_i(1+|r_i|)\le2^d\mathfrak m(A)\). The geometric mean of \(|A(e^{it})|\) is exactly \(\mathfrak m(A)\): for each root, the average \(\log|e^{it}-r_i|=\log\max(1,|r_i|)\), obtained by the convergent logarithm power series when \(|r_i|\ne1\) and continuity of the integrable logarithm at \(|r_i|=1\) (bound the integral over a short arc around the root by \(C\delta(1+|\log\delta|)\)). Geometric mean ≤quadratic mean by Jensen, and Parseval gives \(\mathfrak m(A)\le\|A\|_{\ell^2}\). These three facts give the stated product lower bound by applying the upper coefficient estimate to A,B and the lower to their product. Zero cases are trivial.

Multiplying P,P′ by \(z^9\) puts both in polynomial degree≤18 without changing Laurent coefficient norms. Apply the bound to their sum and difference, with one of \(\|P'-P\|_2,\|P'+P\|_2\) at least \(\|P\|_2>3\). Then
\[
  \min_{\sigma=\pm1}\|P'-\sigma P\|_2
         \le (2^{36}/3)\,4\cdot10^{39}\eta<10^{50}\eta .
\]
All odd diagonal |k|≥1, so the same bound holds for the corresponding coefficient vectors. Combine this with ≤\(6\cdot10^{37}\eta\) total hopping coefficient error and ≤\(6\eta\) total even-block error. We have proved the following explicit **ideal inverse modulo independent parity signs**:
\[
       \min_{\sigma\in\{\pm1\}^3}\|h-g^\sigma\|_2
                        \le 10^{51}\eta,\quad
                     \text{whenever }\eta\le10^{-41}.                  \tag{12}
\]
This derivation used only the ideal covariance features (5), not yet the cubic observation and not a local inverse inferred from singular-value numerics. The global small-error entry into these signed branches follows from the actual descending equations, so there is no circular assumption of known candidate parity amplitudes.

## 4. Select the compatible sign product by the exact cubic response, then absorb

Under (1), rough use of (11) gives
\[
       \eta(h,g)\le10^{-86}+ E_N(\|h\|_2+\|g\|_2)
                         < 5\cdot10^{-68}.
\]
This is well below the threshold of (12). Choose an independently signed \(g^\sigma\) with \(\|h-g^\sigma\|_2\le10^{51}\eta<5\cdot10^{-17}\). It remains to show these three signs multiply to +1.

Use the high-output scalar observation of the native two-moment cubic proof: probe \(w=(0,4)\), output \(w_*=(24,6)\), from the first moment alone. Every order ≤2 term vanishes at this output (N≥10^40, horizontal increment 24 cannot be achieved by ≤2 labels with max |k|=9). The cubic term of the H-average has input parity sum zero. At net increment (24,2), exactly two ℓ=+1 hops and one diagonal label are required. If the diagonal has odd parity, the hops must be one even k and one odd k; maximum k sum is 9+8+7=24, so exactly the six permutations of \((9,0),(8,1),(7,1)\). If diagonal even, the two hops have same parity. Two odd hops give k sum≤8+7+7=22, impossible; two even hops force the three orderings of \((8,0),(8,1),(8,1)\). These are the only nine cubic words; no alias since N≫54. Thus all participating native and signed-native coefficients have absolute value ≤.05 (in particular the even diagonal coefficient at (8,0) has real part -1/40 and imaginary part of magnitude ≤1/400; hopping bounds above). Candidate coefficients at these labels are at most .051 by the already proved rough closeness. The cubic coefficient difference between h and signed g in this scalar test is bounded, using a three-slot product telescope, by
\[
 \frac{9}{6}(7\cdot54)^3\cdot 3(.051)^2\,\|h-g^\sigma\|_2
               <10^6\,\|h-g^\sigma\|_2 \le 5\cdot10^{-11}.
\]
The determinant bound 54 is valid for both triples because current |v_1|≤9, current ℓ is 0 or 1, incoming second coord between 4 and 6 and incoming first coord between 0 and 17, all determinants positive and ≤54. Weyl scalar coefficients have magnitude ≤\(2\pi|\sigma|\le7\cdot54\) after scaling N. Factor 1/6 from Taylor, 9 orders; input sign average cannot increase magnitude.

For all higher orders r≥4 the absolute difference tail, for any two bounded score lists, is at most \(2\sum_{r\ge4}(CM|\tau|)^r\le4(CM)^4|\tau|^4\), by the same factorial commutator probe bound (initial |w|_1=4≤L). This is \(<c_0|\tau|^3/8\) at literal \(\tau\), \(c_0=10^{-4}\). Lower degrees vanish exactly. Thus h and the signed g have high-output response difference \(<c_0|\tau|^3/4\). If the selected three signs multiply to −1, the native-two-moment-cubic-inverse.md witness gives cubic coefficient difference between g and \(g^\sigma\) of modulus ≥c0, and the same absolute tail shows actual response difference \(>3c_0|\tau|^3/4\). Hence first moment difference between h and g in this observable is \(>c_0|\tau|^3/2=5\cdot10^{-245}\), contradicting its op-norm bound \(\varepsilon\le10^{-246}\). Therefore the selected signs are compatible with the group H and 
\(D:=\operatorname{dist}(h,Hg)\le10^{51}\eta(h,g)\).
No approximate spectral-projector information was used to select signs.

Finally take any nearest translate \(g^{y_0}\). Both ideal features and observed features are exactly H-invariant by construction from signed inputs; hence comparison (11) may be made with this translate to eliminate the absolute rough score distance. This yields
\[
    D\le10^{51}(|\tau|^{-2}\varepsilon+E_N D).
\]
Because \(10^{51}E_N<2\cdot10^{-18}<1/2\), absorb to obtain (2) with the linear metric error. The previously used small rough error served only to choose the correct discrete sign branch; it is not an additive remainder in the final estimate. This also proves exact singleton inverse at this fixed physical time without algebraicity within this score class and tower range.

## 5. Consequences and verification boundary

Apply the independent-parity coefficient calibrations; a nonzero H translate flips at least one stated coefficient sign, giving a contradiction to (2) for the numerical error threshold in (1). The centered coefficient Euclidean/isometric Weyl bound gives \(\|A_h-A_g\|_{2,\mathrm{norm}}=\|h-g\|_2\). Real unitary Duhamel and telescope in normalized HS yield the stated physical matrix error and square-root canonical energy stability as in the two/three-moment coefficient inverse. The additive energy factor \(O(N^{1/2})\) follows from the trivial energy \(O(N)\). For empirical phase transport use eigenbasis-overlap bistochastic coupling: its average squared chord displacement equals the squared normalized HS matrix difference, and circular turns distance ≤chord/4; multiplying by N gives the microscopic W1 bound. Unlike the full-adjoint two-moment result, no additional tensor moment is available to apply a mixed affine-selector contraction, so the Duhamel N cost is retained.

**Scope and caution:** This theorem treats a specifically native reference and same fixed native 32-carrier alternate support, bounded mass and literal tiny fixed physical time, sufficiently high tower levels \(N\ge10^{40}\). It is not a generic singleton inverse for all finite-support scores; the hopping triangular structure and extreme cubic witness distinguish this native reference. A separate exact algebraic singleton theorem covers all tower levels, by actual symbolic derivatives under equality rather than this quantitative argument. No estimate of near-collisions of eigenphase products, full higher-copy nonperturbative Heisenberg mixing, or local pinned spacing law follows. It does establish a precise uniform information stability for the required *complete first one-step* moment once available at the explicit small error threshold; Heisenberg-time moments remain a different source of information.

**Independent checks needed:** verify the low-probe symmetric/antisymmetric finite-N entry extraction in the ordinary unwrapped gauge; interval/recursion constants of §3; global rough/sign/absorption logic and high-output cubic sensitivity. The existing native exact cubic finite replay checks all relevant cross-word carriers at N=41 and integer target at larger N; augment by a finite exact enumeration including the 3 even-diagonal words. No full Lean formalization is claimed.
