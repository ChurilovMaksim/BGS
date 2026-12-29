# Cubic stationary phase for the exact split bare character sums: sharper native all-fixed-order Cayley transfer

**Companion to BGS-TRACE-1998.** Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Native scope.** Retain the actual unchanged U_N(t)=exp(iNtA_N)M_N, N=41^n, u=N²|t| and all definitions of the preceding depth-resolved Cayley factorial/canonical theorem. We prove a stronger individual depth-block estimate, using the elementary finite arithmetic below (not external prime-power character sum bounds):
\[
        m_{ll'}^{(r)}\le C p^{-r}p^{-2(n-2r)_+/3},\qquad p=41. \tag{1}
\]
Together with its exact gap mass F_d^{(r)}≤C p^{-r}, higher cut-moment and pole-inclusive count transfer, this improves the actual vanishing-coupling windows:

* canonical V_N and compact fixed second factorial tests: u≤b_N=o(N^{5/12}/log N);
* fixed third factorial tests: u≤b_N=o(N^{7/18}/log N);
* fixed fourth factorial tests: u≤b_N=o(N^{3/8}/(log N)^{3/2});
* each fixed k≥5: u≤b_N=o(N^{1/4+1/(2k)}/log N).

In particular the full fixed local factorial hierarchy of the actual native map retains the exact bare arithmetic cluster law whenever limsup log(1+b_N)/log N≤1/4, one limit per fixed order and compact Lipschitz or hard finite rectangle test. None of these windows covers the fixed literal τ=10^-80 as N→∞. The still wider weak-only window u=o(√N/log N) remains valid. No claim that these corridors or the semiclassical crossover scale are sharp.

## 1. Elementary logarithmic derivative of the actual finite character phase

We use the exact split cycle matrix elements of the preceding depth theorem, §2. For a unit-shift/unit-frequency Weyl operator W(a,b), a source depth r<n and a target unit-annulus cycle (interchange by adjoint as necessary), write x=p^r v with v unit and a+p^r v unit, and m=n−r. After extending the characters from the cycles to the full groups of units and expanding the coset indicators (absolute coefficient mass one), each unnormalized sum is a product of two multiplicative characters and e_{p^m}(bv), over v modulo p^m with these unit restrictions. Divide by √(T_r T_0) only at the end. Work on one allowed residue class of v modulo p; the number of such classes is bounded by the fixed p. Fix one lift v_* in that class. On this class the character phase, up to a constant unit scalar, is e_{p^m}(f(v)), with
\[
 f(v)=bv+c\log(v/v_*)+p^{-r}\tilde c\log\frac{a+p^r v}{a+p^r v_*}.   \tag{2}
\]
Here \(c,\widetilde c\) are suitable integral representatives of the multiplicative character coefficients, including signs, and logs have the p-adic meaning. To be completely explicit, for y∈p Z_p use the series log(1+y)=Σ_{j≥1}(−1)^{j+1}y^j/j. Each term is integral and its valuation tends to infinity. The formal logarithmic product identity over Q applies upon p-adic convergence, so log maps the multiplicative group 1+p Z_p modulo p^q to the additive group pZ_p modulo p^q for every q. Moreover v_p(log(1+y))=v_p(y) for nonzero y∈pZ_p because all higher terms have strictly larger valuation for odd p; hence the map is injective mod p^q, and cardinalities give a bijection. Every character on this subgroup of units is thus e_{p^q}(c log), by the elementary character description of the additive cyclic group. The first log in (2) uses q=m. The second uses q=n and has valuation at least r+1 on the chosen v residue; dividing by p^r converts to the common character modulus p^m, well-defined modulo p^m. This derives (2) directly for all finite character coefficients, not an approximation or an assumption of regular conductors. The original additive coefficient b is a unit. The restrictions on v are constant on the residue class modulo p.

The derivative of the local power series is the rational function
\[
 f'(v)=b+c/v+\tilde c/(a+p^r v)
      =\frac{bp^r v^2+(ba+cp^r+\tilde c)v+ca}{v(a+p^r v)}.    \tag{3}
\]
Call the numerator P_0 and denominator D. Its p-adic coefficient content d satisfies 0≤d≤r because the leading coefficient is b p^r, with b unit. If d≥m use the trivial sum bound. Otherwise let M=m−d>0, P=p^{-d}P_0 a primitive quadratic over the integers and g(v)=(f(v)−f(v_*))/p^d on the class. This is a well-defined integral local power series in the p-adic sense: at any v_0 in the class, expansion of the derivative f'(v_0+y)=p^d P(v_0+y)/D(v_0+y) has all coefficients of y^j divisible by p^d, since D has unit constant term and its reciprocal has integral power series coefficients. Termwise integration gives the phase differences as Σ_{j≥1}p^d t_j y^j/j with integral t_j, so for y∈pZ_p the differences are divisible by p^d. The reduced phase g has derivative P/D, and for y divisible by p^M all its phase differences are zero modulo p^M, since jM−v_p(j)≥M for j≥1. Therefore on the original modulus p^m the reduced phase depends only on v mod p^M, with each lower representative repeated p^d times. Summing the original character over a residue class mod p now reduces, up to the constant phase and this repetition, to an exponential sum of g modulo p^M, still restricted to that class. The unit denominator D stays invertible on it. If M is bounded (M≤6), the trivial sum bound already suffices with a fixed C below; hence assume M≥7.

## 2. A self-contained primitive quadratic-derivative cubic oscillation estimate

For the reduced phase as above, put h=ceil(M/3), L=M−h, and B=M−2h=L−h. We have 1≤B≤h, 0≤h−B=3h−M≤2. Write v=v_0+p^h t, where v_0 is a residue representative mod p^h in the allowed class and t runs modulo p^L. Because g' has integral expansion coefficients, the preceding Taylor integration shows exactly modulo p^M that
\[
 g(v_0+p^h t)=g(v_0)+p^h g'(v_0)t+p^{2h}g''(v_0)t^2/2
                  \pmod {p^M}.                              \tag{4}
\]
Indeed for all j≥3 the higher term valuation is ≥jh−v_p(j)≥3h≥M: for j=3 this uses p=41; for j≥4 the elementary inequality v_p(j)≤j−3 and h≥1 suffices. The small denominator 2 is a unit. Thus the inner t sum is an exact quadratic Gauss sum modulo p^L with linear coefficient g'(v_0) and quadratic coefficient p^h g''(v_0)/2. Write b_0=v_p(g''(v_0)), possibly infinite. Its normalized absolute value is zero unless
\[
            v_p(g'(v_0))\ge \min(h+b_0,L),                    \tag{5}
\]
and otherwise at most p^{−(B−b_0)_+/2}. To verify this directly for a quadratic sum e_{p^L}(a t²+q t), let v=min(v_p(a),L). If p^v∤q, translating by p^{L−v} forces zero; if divisible, factor to modulus p^{L−v} with unit quadratic coefficient when v<L. Complete the square (2a' invertible). The square of the remaining sum modulus equals p^{L−v}, by changing the two sum variables to their sum/difference and using additive orthogonality. When v=L this is just a linear sum. Normalizing proves the stated formula. It includes a vanishing quadratic coefficient.

We count the surviving centers v_0 satisfying (5), using that P is primitive of degree two (a possible leading coefficient not a unit causes no difficulty). Since D is a unit, v_p(g')=v_p(P), and
\[
                 g''=(P'D-PD')/D^2.                          \tag{6}
\]
All D' values are integral. First suppose b_0<B. Condition (5) gives v_p(P(v_0))≥h+b_0>b_0; (6) then gives v_p(P'(v_0))=b_0. Also b_0<h. For **each fixed** b_0<B there are at most two such centers modulo p^h. With unit quadratic leading coefficient A, complete square via 4A P(v)=(P'(v))²−Δ, Δ the discriminant. The congruence P(v_0)=0 mod p^{h+b_0} together with val P'=b_0 implies v_p(Δ)=2b_0, since 2b_0<h+b_0. After dividing by p^{2b_0}, the unit square of P'(v_0)/p^{b_0} is fixed modulo p^{h−b_0}. It has at most two roots there by the elementary simple-root lift. The affine map v_0→P'(v_0) has unit slope modulo p^h, so these two values after division give at most two possible v_0 mod p^h. If the quadratic leading coefficient is not a unit but the linear coefficient is a unit, then P' is a unit and only b_0=0 can occur; a simple root modulo p lifts uniquely modulo p^h. If neither is a unit, the constant term is a unit by primitiveness and there is no solution of (5). This argument is well-defined for each fixed representative v_0; no assumption that the higher divisibility (5) holds for every lift is needed to deduce the necessary congruences modulo p^h.

Next suppose b_0≥B. Condition (5) now requires P(v_0)=0 mod p^L. Equation (6) implies P'(v_0)=0 mod p^B. If the leading coefficient is unit, its derivative has unit slope and this condition alone leaves at most p^{h−B}≤p² centers mod p^h. In the nonunit-leading primitive cases, either the derivative is a unit (impossible since B≥1) or the constant term unit (P cannot vanish). Therefore at most p² centers of this type survive, even when b_0=∞.

The normalized sum of e_{p^M}(g) over the allowed residue class, using normalization p^{-M} of the full modulus (not conditional-on-class normalization), is bounded by
\[
 p^{-h}\left[p^2+2\sum_{b_0=0}^{B-1}p^{-(B-b_0)/2}\right]
                   \le C_p p^{-h}\le C_p p^{-M/3}.           \tag{7}
\]
This is the triangle inequality over the centers and the exact inner Gauss bound; the sum is geometric, so the constant is independent of M and of all derivative coefficients. Importantly, the estimate holds also for doubly stationary roots, which would lose a power under only half-split linearization. Summing the bounded number of residue classes modulo the fixed p and returning to modulus p^m gives total unnormalized magnitude ≤C p^m p^{−(m-d)_+/3}. This also includes d≥m and bounded M by adjustment of C.

## 3. Depth-block and cut-error estimates, and all announced rates

Dividing the unnormalized character bound by √(T_r T_0)=(5/p)p^{n−r/2}, each Weyl matrix element magnitude is at most
\[
 C p^{-r/2}p^{-(n-r-d)_+/3}\le C p^{-r/2}p^{-(n-2r)_+/3},   \tag{8}
\]
because d≤r. The fixed position r=n obeys the prior trivial T_0^{-1/2} bound. The bounded Fourier coefficient mass of the actual A_N, cycle-coset character coefficient mass one, and dimension at most eight in any depth eigenspace therefore give (1). All estimates are uniform over characters, cycle cosets and n. They apply in the split modular Weyl convention of the actual generator; its support unit condition proved in the preceding depth theorem remains essential. This is a stronger all-depth character estimate than (3) there, and is used only as its replacement below.

The positive gap mass F_d^{(r)}≤C p^{-r} of the preceding depth theorem is unchanged. With M_r=p^{-r}p^{-2(n−2r)_+/3}, its cut L^k bound (9) is unchanged in form, with this improved M_r. For r≤n/2,
\[
 M_r^{1-1/k}p^{-r/k}
       =N^{-2(k-1)/(3k)}p^{r(k-4)/(3k)},                      \tag{9}
\]
and for r>n/2 it is p^{-r}. Sum the geometric series: for k=2,3 the first is bounded by C_k N^{-2(k−1)/(3k)}, and the second by C N^{-1/2}, smaller in both cases. For k=4 the first is ≤C(n+1)N^{-1/2}, second ≤C N^-1/2. For k>4 the first is dominated by r≈n/2, exponent −2(k−1)/(3k)+(k−4)/(6k)=−1/2, and second same rate. Multiplying by N^{-1/k} from normalized cut L^k, by δ²(Σg)^2≤C u²(ε^-1+log(2N))², and adding identical tan correction as in the preceding depth theorem gives
\[
 ||D^\pm||_{k,N}\le C_k\left[u^2(\epsilon^{-1}+\log(2N))^2
 \begin{cases}
 N^{-5/6}, &k=2,\\
 N^{-7/9}, &k=3,\\
 (n+1)N^{-3/4}, &k=4,\\
 N^{-1/2-1/k}, &k\ge5
 \end{cases}
   +u^6N^{-3-1/k}(1+\epsilon^{-2})\right].                    \tag{10}
\]
No term from the scalar Taylor correction or the depth projection has been omitted. For fixed ε, each asserted window makes its leading term o(1), and the correction term is negligible because the maximal exponent used is 5/12, so u^6≤O(N^{5/2}) on all these windows. Apply verbatim the exact pole-inclusive count comparison and near-tooth matching/arrival bad-bin transfer of §§4–5 of the preceding depth theorem, with (10) in place of its earlier (11). The good label displacements are ≤ε, and unmatched source/destination localized L^k counts tend to zero; then sending ε↓0 gives each compact Lipschitz or hard rectangle factorial transfer, and global canonical transfer separately for k=2 using the summable Fourier kernel. For limsup log(1+b_N)/log N≤1/4, each fixed k≥5 has positive exponent margin 1/(2k), and each of k=2,3,4 has its own larger margin; hence all orders separately converge. This proof asserts no growing-order rate and no actual occupancy at fixed τ. The arithmetic cluster law, its exact local factorial signatures and non-CUE canonical constant were established previously and are unchanged.

**Dependencies and verification boundary.** Preceding exact native depth-resolved Cayley theorem §§1,2,4,5 supplies split arithmetic, cycle characters, depth gap mass and pole-inclusive transfer; only the character bound is strengthened here with a self-contained logarithmic derivative/quadratic Gauss sum proof. No external stationary-phase theorem used. The analytic ingredients are the logarithm modulo prime powers, content splitting, integrality of Taylor terms, discriminant center count including degenerate cases, and the resulting exponents. Finite checks and Lean prove constituent congruence/quadratic identities and exponents, not full p-adic analytic or spectral asymptotic proof. Literal BGS remains open.
