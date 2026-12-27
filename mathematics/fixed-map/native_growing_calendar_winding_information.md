# Growing native calendar blocks: complex winding decoding and conditional trace concentration

**Registry:** BGS-TRACE-1913. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Ninth-wave actual theorem.** The generic-clock winding intensity/entropy theorem extends from every fixed number of slots to a genuine growing calendar of distinct nearby macroscopic periods, using the *sum* of actual cross-clock gcds rather than a fixed-order bound on each pair. The stronger positive mixed-denominator affinity estimate also gives a complex, phase-preserving decoder: the actual full compatible-dual product is close in squared L² to just one native complex rooted product per attained winding offset. The uniform conditional energy bounds give growing-order joint degree-two-per-slot orthogonality and exponential conditional high-trace concentration on the actual common dual. None of these statements evaluates a single designated physical twist or the equal-time canonical pair sum.

## 1. Statement and maintained physical inputs

Keep the literal odd-dimensional native map, in particular the intended tower N=41^n, tau=10^-80, L=S^{-1}, lambda=3+2 sqrt(2), H=log lambda, kappa=3·10^10 tau<H, G_m=ker(L^m-I:T²→T²), D_m=|G_m|=lambda^m+lambda^-m−2. Fix a positive macroscopic band 0<a<=m/N<=b<=5, and any fixed 0<epsilon<1. Set L_N=floor(N^{1−epsilon}). For each N choose **any** collection of s=s_N distinct integer periods m_j in the band, contained in one interval of diameter L_N (thus 1<=s<=L_N+1). All estimates below are uniform over such collections, including their arbitrary subcollections; s is not fixed.

For slot j use the actual full-root W6 array b_{m_j}, its genuine primitive least-period restriction, its conjugate, or one of these multiplied by a fixed character. Different allowed arrays on the same slot may be used for mixed second moments. Write f_j for any such array. For fixed r≥1 allow monomial block columns C_j=(c_{ij}L^{t_{ij}})_i, with integer |c_{ij}|<=C_0 fixed, dates arbitrary integers, at least one nonzero entry per column. Choices are deterministic from the clock tuple, never from unknown roots. No rank or basis assumption. Put M=lcm_j m_j, Gamma=G_M^r, X=product_j G_{m_j}, A:X→Gamma, Ax=sum_j C_j x_j, A_j=C_jG_{m_j}. Fourier transforms use counting measure on each root group and probability on its finite dual; Z_j(gamma)=hat f_j(gamma∘C_j), gamma uniform on hat Gamma. Scalar character gauge is fixed as in TRACE1910, so phase-sensitive assertions concern that convention.

Use the previously verified actual native inputs of TRACE1910 (specifically TRACE625/1249/1132 and its affine-normalizer and rational-order affinity leaves):

- \(\|\widehat f_j\|_\infty\le N+C,\ \|f_j\|_2^2=1+O(e^{-c m_j}),\ \|f_j\|_\infty\le C e^{-(H-\kappa)m_j/2}\), uniformly per slot, including primitive restriction and conjugates/characters.
- The full-root positive overlap W_m(v)=sum_x |b_m(x+v)b_m(x)| obeys W_m(v)<=C exp(Cm/N²−c sigma_m(v)), where sigma_m is literal centered-carry support. More precisely `physical_arithmetic_radical_suppression_20261204.md`, §§1–2: for every R>=2, let J be the least integer with 5^J>3R², t=2J and q=floor(m/t)>=1. Then
\[
 \sum_{\substack{v\in G_m\setminus\{0\}\\ \operatorname{ord}(v)\le R}} W_m(v)
 \le C e^{Cm/N^2}\big[(1+80e^{-c q})^t-1\big].                  \tag{1}
\]
This is the actual mixed rational-order bound, from block injectivity and generalized Hölder. No independent phase model; its constants c,C are fixed by the native map. Primitive/character/conjugate overlaps are dominated by W_m.
- The literal all-positive-period B=-I affine-normalizer affinity, used in TRACE1910, gives sum_x |b_m(x)b_m(v-x)|<=C e^{-cm} uniformly over v in G_m.
- The actual h=(2 pi N)^−1 pressure-zero ground modulus p_h converges to the classical pressure-zero potential p_0 with O(N^-2) uniform error and the actual uniform all-period relative ground error O(e^-cm). Physical area entropy chi=h_area(F_tau)=−integral p_0 dmu∈(0,H) and the periodic weighted entropy/pressure concentration argument of TRACE1910 §4 yield, for each normalized true root energy p_j=|f_j|²/||f_j||²,
\[
 \mathsf H(p_j)=\chi m_j+O(1),\qquad
 p_j\{| -\log p_j(x)/m_j-\chi|>\delta\}\le C_\delta e^{-c_\delta m_j} \tag{2}
\]
for every fixed delta>0. These single-slot bounds are uniform on the band; they are consequences of the maintained geometric weighted periodic theorem and physical area equilibrium, not assumptions about trace phases. Zero probability points can be excluded from a law's information event.

All new stretched-exponential errors below are bounded by C exp(−c N^{epsilon/2}) (constants may change, and depend only on the fixed band, map, epsilon and C_0; information tails also on delta). No constant exponential in s is used except explicitly controlled product factors.

## 2. A divisor bound replacing the number of slots

For each actual m=m_j, every other chosen period differs by a distinct nonzero integer h of magnitude <=L_N. The exact elementary divisor identity gcd(m,h)=sum_{d|m,d|h} phi(d) follows from sum_{d|n}phi(d)=n (partition the n integers by their reduced denominator). Hence
\[
 \sum_{u\ne j}\gcd(m_j,m_u)
 \le 2\sum_{h=1}^{L_N}\gcd(m_j,h)
 =2\sum_{d\mid m_j}\phi(d)\lfloor L_N/d\rfloor
 \le 2 L_N\,d(m_j),                                          \tag{3}
\]
where d(m) is the divisor count. For every fixed zeta>0, d(m)<=C_zeta m^zeta. An elementary justification: for primes p large enough, (a+1)<=2^a<=p^{zeta a} for all a>=0. For the finitely many smaller primes, sup_{a>=0}(a+1)/p^{zeta a}<infinity, giving a constant product over that fixed finite set. Multiply prime-power contributions. With zeta=epsilon/2 and m<=bN, (3) is uniformly O(N^{1−epsilon/2}). This bound uses distinct periods, not distinct root variables alone. In particular it allows the whole consecutive interval, including periods with unusually many divisors and periods on a physical signed zero-sum subset when such a subset exists.

Let B_j=sum_{u≠j} A_u, K_j=C_j^{-1}(B_j)⊂G_{m_j}, K=ker A. By the previously proved integral gcd-annihilator argument of TRACE1910 §1, on each column pick one nonzero entry cL^t, kill all outside images by the product of their period annihilators, replace by gcd factors on G_{m_j}, and remove the invertible L^t. Thus K_j is contained in the actual toral kernel of c prod_{u≠j}(L^{gcd(m_j,m_u)}−I). This holds for any finite s, with no error or combinatorial factor. Its determinant controls both cardinality and every element order; by (3), a single uniform bound is
\[
   |K_j|,\ \operatorname{ord}(v)\ (v\in K_j)
       \le C_0^2 \exp(H\sum_{u\ne j}\gcd(m_j,m_u))
       \le \exp(C N^{1-\epsilon/2}).                            \tag{4}
\]
Empty product permitted, also s=1. And K⊂product K_j. Every attained affine fiber has size |K|<=exp(C s N^{1−epsilon/2}).

Choose R>=2 an integer upper bound in (4), with log R<=C' N^{1−epsilon/2}. In (1), t=O(log(2R))<=C'' N^{1−epsilon/2}, so uniformly for m>=aN the floor q is at least c' N^{epsilon/2} for all sufficiently large N. The inequality (1+x)^t−1<=t x exp(t x), x>=0, gives
\[
 \sum_{v\in K_j\setminus\{0\}}W_{m_j}(v)
                    \le C e^{-c N^{\epsilon/2}}.              \tag{5}
\]
Indeed t e^{-c q} tends to zero stretched-exponentially, the polynomial factor t is absorbed by reducing c, and exp(Cm/N²) is bounded on the band. Denote any common upper bound of that order by delta_N, enlarged to absorb the actual e^{-c m_j} diagonal errors. Since s<=N+1, s delta_N is still stretched-exponentially small. This is stronger than choosing the inverse-power threshold with an untracked order-dependent constant.

## 3. Growing conditional orthogonality and actual high-trace concentration

Condition on the complete restriction of the uniform gamma on hat Gamma to B_j. Exact finite group character extension and pullback give uniform extension fiber on G_{m_j} over the prescribed pullback on K_j. No difference from the exact TRACE1910 finite argument: any agreeing characters on A_j and B_j extend to A_j+B_j and then to Gamma with constant multiplicity; K_j includes ker C_j so the pullback correspondence is bijective. Every other slot's transform is measurable under this conditioning. Orthogonality of characters on this extension fiber gives
\[
 \begin{split}
 |\mathbb E(Z_j\mid\gamma|_{B_j})|&\le C e^{-cN},\\
 \mathbb E(|Z_j|^2\mid\gamma|_{B_j})&=1+O(\delta_N),\\
 \mathbb E(\widehat f_j(\gamma C_j)\overline{\widehat g_j(\gamma C_j)}
             \mid\gamma|_{B_j})&=\langle f_j,g_j\rangle+O(\delta_N),\\
 |\mathbb E(\widehat f_j(\gamma C_j)\widehat g_j(\gamma C_j)
             \mid\gamma|_{B_j})|&\le C e^{-cN}.                 \tag{6}
 \end{split}
\]
Here g_j is any other allowed array on that slot and same column, and <f,g>=sum_x f(x) conjugate(g(x)). The first conditional sum over K_j is bounded by (4) and the pointwise amplitude; the balanced second/cross sum over differences is (5) plus diagonal. The same-sign second sum over x+y=v∈K_j is bounded by the B=-I affinity times (4), exponentially small on m>=aN. Thus the first and same-sign second errors are still exponential in N, not merely stretched-exponential.

For any product with total transform degree <=2 in each of any chosen slots (including differing allowed arrays on one slot), a conditional absolute product bound on the factors of that slot is <=1+O(delta_N) by (6) and Cauchy, also for degree-one and all orientations. Multiply by all remaining absolute factors, which are measurable under the chosen conditioning, and integrate. Iterate with the same original outside-image subgroups; no independence or growing sup factor. Consequently the expectation of the absolute product over any set of slots is at most (1+C delta_N)^s=1+O(s delta_N). If any slot is a first moment or a same-sign second moment, first take its conditional signed expectation using (6), and then bound the remaining product in absolute expectation as just proved. The complete mixed moment is O(e^{-cN}) uniformly for this growing set of slots. When all active slots have one factor of each sign, successive conditional balanced removal and telescoping with |<f_j,g_j>|<=1+C delta_N gives
\[
 \left|\mathbb E\prod_{j\in J}\widehat f_j(\gamma C_j)
             \overline{\widehat g_j(\gamma C_j)}
        -\prod_{j\in J}\langle f_j,g_j\rangle\right|
 \le C s\delta_N(1+C\delta_N)^s
        \le C'e^{-c' N^{\epsilon/2}}.                           \tag{7}
\]
In particular E prod_{j in J}|Z_j|²=1+O(exp(−c N^{epsilon/2})), uniformly even for J the entire growing block. A degree-one or unbalanced moment cannot be treated by a growing N^s bound after taking conditional expectation; the conditional absolute removal is crucial. Neither independence nor higher-than-degree-two single-slot moments is claimed.

One additional consequence is a nonasymptotic probability bound on the same actual common dual. For any B>1+C delta_N, let I_j=1_{|Z_j|²>=B}, p_N=(1+C delta_N)/B<1. Conditional Markov in (6) gives E(I_j|B_j)<=p_N. For any t>=0,
\[
 \mathbb E\exp(t\sum_j I_j)
       \le(1+p_N(e^t-1))^s,                                  \tag{8}
\]
by repeated conditional removal of positive factors (all other indicators/functions measurable from B_j). Thus for p_N<u<=1,
\[
 \Pr\{s^{-1}\sum_j I_j\ge u\}\le \exp[-s D(u\|p_N)],          \tag{9}
\]
where D(u||p)=u log(u/p)+(1−u)log((1−u)/(1−p)), with endpoint by continuity. This follows by elementary exponential Markov and optimizing over t>=0, at u=1 take t→infinity. In particular if B=N^rho for fixed rho>0 and u>0 fixed, it is at most exp(−u rho s log N+O(s)). This is an upper tail for large trace-square occurrences among many actual clock returns at a common compatible character, not a statement at the pinned character.

Similarly for truncation T_j=min(|Z_j|²,B), B>=1, the secant convexity bound on [0,B] gives E(e^{t T_j}|B_j)<=1+(1+C delta_N)(e^{tB}−1)/B. Iterating and taking t=log(1+eta)/B, eta>0 fixed, yields
\[
 \Pr\{s^{-1}\sum_j T_j\ge1+\eta\}
 \le \exp\{-s B^{-1}[(1+\eta)\log(1+\eta)-(1+C\delta_N)\eta]\}
 \le \exp(-c_\eta s/B)                                        \tag{10}
\]
for all sufficiently large N uniformly in B and s. The last constant positive since (1+eta)log(1+eta)>eta. For growing s and B=o(s) this is a genuine concentration upper tail; neither a lower tail nor untruncated concentration is asserted. Both (9)–(10) apply to the native squared Bloch returns irrespective of harmless scalar return phase gauge.

## 4. Native phase-preserving decoder on the full winding coefficient array

Set p_j=|f_j|²/||f_j||², a_j=f_j/||f_j||₂, p=product_j p_j, a=product_j a_j. Let q=A_*p and R_0(eta)=|sum_{Ax=eta}a(x)|², R=R_0/total R_0. All normalization factors satisfy product_j||f_j||²=1+O(s e^{-cN}) by the uniform diagonal estimate and s<=N+1. The actual unnormalized full product of traces is F(gamma)=prod_j Z_j(gamma)=sum_eta S_eta conjugate(gamma(eta)), S_eta=sum_{Ax=eta}prod_j f_j(x_j). Its normalized squared coefficient law is exactly R. No partial Fourier set is selected. As in TRACE1910, the entire off-diagonal absolute coherence
\[
 \begin{aligned} E_N&=\sum_{v\in K\setminus0}\sum_{x\in X}\sqrt{p(x)p(x+v)}\\
 &\le\prod_j\left(1+\sum_{v\in K_j\setminus0}W_{m_j}(v)/\|f_j\|_2^2\right)-1\\
 &\le C s\delta_N e^{Cs\delta_N}\le C'e^{-c'N^{\epsilon/2}}\end{aligned}     \tag{11}
\]
uses positivity and exact product factorization, not cancellation of untracked signed terms. It is the same formula as fixed order but now controlled uniformly at genuinely growing order by (3)–(5). Thus total R_0=1+O(E_N), ||R−q||_1<=2E_N. Choose a deterministic maximum p point d(eta) in each attained fiber (ties fixed), injective between attained offsets and representatives. The true decoder loss ell=Pr_p[d(AX)≠X] is <=E_N/2 by the ordered-pair Hellinger argument. Consequently ||d_*R−p||_1<=3E_N. This is near-lossless decoding of all s root labels, even if s=Theta(N^{1−epsilon}). No efficient algorithm is asserted.

**A stronger complex statement, not just intensity.** Partition the sum E_N into twice C_N=sum_eta sum_{Ax=eta, x≠d(eta)} sqrt(p(x)p(d(eta))) (all cross pairs with the chosen representative), plus D_N consisting of ordered pairs of distinct nonchosen points in the same fiber. Then E_N=2 C_N+D_N and ell<=C_N by maximality p(d)>=p(x). With amplitudes retaining their actual phases,
\[
 \sum_\eta\left|\sum_{Ax=\eta} a(x)-a(d(\eta))\right|^2
 \le\ell+D_N\le C_N+D_N\le E_N.                              \tag{12}
\]
This is just the exact complex square expansion of the nonchosen sum; the off-diagonal signs are bounded by their positive total. Restore the factor prod_j||f_j||₂ if using S_eta. Thus the native full compatible-dual function F is L²-close to the single-native-phase-per-offset function
\[
 F_{\rm dec}(\gamma)=\sum_{\eta\in\operatorname{im}A}
             \left[\prod_j f_j(d(\eta)_j)\right]
                         \overline{\gamma(\eta)},\qquad
 \mathbb E|F-F_{\rm dec}|^2\le(\prod_j\|f_j\|_2^2)E_N.       \tag{13}
\]
In particular every complex offset test w with counting ell² norm <=exp(c_1 N^{epsilon/2}), for a sufficiently small fixed c_1>0, has stretched-exponentially small absolute error in replacing its coefficient sum by the decoded actual phase sum, by Cauchy–Schwarz. This includes arbitrary deterministic signed or complex masks of polynomial ell² size and is a phase-sensitive (not only intensity) transfer. The decoder uses only actual positive root probabilities but preserves the exact native action of the selected root tuple, no phase reassignments.

An additional direct raw marked-sector consequence: for every exact offset and arbitrary bounded weights, the fiber cardinal and actual pointwise product bounds give
\[
 |S_\eta|\le\exp[-(H-\kappa)m_\Sigma/2+C s N^{1-\epsilon/2}],
                  \qquad m_\Sigma=\sum_j m_j.               \tag{14}
\]
The term s log C from the product of pointwise prefactors has been absorbed, and m_Sigma>=aNs. Therefore an arbitrary set of at most exp((H−kappa−delta)m_Sigma/2) distinct actual offsets, for any fixed 0<delta<H−kappa, contributes exp(−c_delta m_Sigma) to the raw absolute sum of coefficients on that set, uniformly even for data-dependent choices or bounded weights. This is direct signed suppression of exponentially many selected offsets in a growing distinct-clock block without any rank condition. It covers an approximate affine selector only if its number of attained offsets satisfies this threshold; no claim about a fixed geometric aperture's cardinality is made. It does not cover all offsets, nor a normalization for arbitrary growing-order BGS diagrams.

## 5. Growing-order Shannon and typical law; remaining precision boundary

The product alphabet size is <=prod_j D_{m_j}<=e^{H m_Sigma}, where log size is O(Ns)=O(N²). Entropy continuity for TV at most 3E_N/2 under the injective decoder, with mismatch entropy h_2(a)+a log(|X|−1), proves H(R)=sum_j H(p_j)+O(e^{-c'N^{epsilon/2}}); factors O(N²) are absorbed. By (2),
\[
          \boxed{\mathsf H(R)=\chi m_\Sigma+O(s).}             \tag{15}
\]
The entropy per summed clock converges uniformly to the actual physical area entropy chi, not the topological H, including s growing in the stated range.

For fixed delta>0, (2) and the union bound show the product p information (−log p)/m_Sigma lies within delta of chi except probability <=C_delta s e^{-c_delta aN}; this uses only each single-slot information concentration. To transfer via decoded law, the p-mass of the set where |d_*R(x)−p(x)|>p(x)/2 is at most 2||d_*R−p||_1, and its decoded mass at most 3||d_*R−p||_1. This covers possible new support points. Outside that set the two log probabilities differ by a fixed constant, absorbed into delta m_Sigma for large N. Using injectivity gives
\[
 R\{\eta:\ | -\log R(\eta)/m_\Sigma-\chi|>\delta\}
                  \le C_\delta e^{-c_\delta N^{\epsilon/2}}.  \tag{16}
\]
Hence any library of at most exp((chi−2delta)m_Sigma) Fourier coordinates has R-mass <=exp(−delta m_Sigma)+C_delta exp(−c_delta N^{epsilon/2}), and cannot approximate F in relative L² with any fixed positive captured fraction. This includes growing calendars and arbitrary data-dependent supports. Formulae (13) and (16) identify actual positive intensity and preserve one native phase per offset; they are stronger than an upper bound on the number of effective coordinates.

For precision at the **designated pin**, the character gamma=1 has every multiplier equal to 1; evaluation is the sum of all the complex coefficients. The attainable alphabet is itself huge: by the kernel cardinal bound,
\[
  \log|\operatorname{im}A|=\sum_j\log D_{m_j}-\log|K|
     \ge H m_\Sigma-C s N^{1-\epsilon/2}-O(s),                 \tag{17}
\]
so its order is exponential in the summed clocks. The bare norm estimate for evaluating the decoder error at the pin incurs sqrt(|im A|); the stretched-exponential L² precision in (13) by itself is insufficient to certify a raw pin error via this inequality (that route would require exponentially small norm at the scale m_Sigma, up to the factor in (17)). This is a limitation of that estimate, not a proof that actual decoder error cannot cancel further at the pin. The high-trace concentration probabilities (9)–(10) are on a common compatible finite dual whose individual point masses can be vastly smaller; they cannot be applied to a prespecified point as a probability-one conclusion. In particular the canonical equal-clock opposite-sign pair is excluded by distinct-clock assumption; no implication V_N→8/3, weak Sine₂, or all unmarked factorial trace cancellation is made. The fundamental remaining problem is summation of the exact native phases at that point. All assertions use exact native arrays, no artificial phase comparators or altered dynamical model.
