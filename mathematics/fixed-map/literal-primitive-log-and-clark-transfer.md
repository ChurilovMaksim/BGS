# Actual one-copy Planck-radius logarithm: primitive-ground reduction, matched moments and DPP-free Clark–Krylov transfer

**Registry:** BGS-TRACE-1868. Recovered source; exact prior local integration was not available. Mandatory integrated-head checks remain required.


Use the unchanged native odd-dimensional $U_N$, $N=41^n\to\infty$, fixed literal $\tau=10^{-80}$, and true W6 primitive monodromies $T_{\gamma,N}$ of TRACE1208. Write $d_\gamma$ for the least primitive period, $\alpha_{\gamma,N}$ for its scalar ground eigenvalue with the original action and phase, and $B_{\gamma,N}$ for the transverse part, with rank-one/remaining products zero as in the actual Gaussian contour proof. Fix $\theta>0$, set $r=e^{-\theta/N}$ and use normalized uniform carrier-circle Lebesgue measure. Define
\[
 P_N(z)=\det(I-zU_N),\quad L_N(z)=\log P_N(z),\quad
 G_d=\sum_{\gamma:d_\gamma=d}\alpha_{\gamma,N},\quad F_N(z)=\sum_{d\ge1}G_d z^d .
\]
All logarithms of determinants here are the analytic branch vanishing at zero. The claims concern the actual coefficients, without averaging the actual action phases.

1. At radius $r$ the analytic logarithm $-L_N$ differs from the literal primitive-ground field $F_N$ in angular $L^2$ and $L^4$ norm by $O_\theta(1)$, **unconditionally**. In particular its natural moment targets reduce to the actual ground coefficients:
\[
 \begin{split}
 \|F_N(r\cdot)\|_2^2&=\sum_{d\ge1}r^{2d}|G_d|^2,\\
 \|F_N(r\cdot)\|_4^4&=\sum_{k\ge2}r^{2k}\left|\sum_{d=1}^{k-1}G_d G_{k-d}\right|^2.         \tag{1}
 \end{split}
\]
2. The equal-primitive multiplicity-matched pieces of these two exact positive expressions are $\log N+O_\theta(1)$ and $2(\log N)^2+O_\theta(\log N)$ respectively. This is a calculation of the **selected** W6 diagonal sector, not of the entire physical carrier average or its unmatched interference.
3. For any unitary and any unit cyclic seed $e$, the native rank-one exterior $A_e=P_{e^\perp}U|_{e^\perp}$ satisfies, for each fixed $1\le p<\infty$, the radius-uniform bound
\[
 \|\log\det(I-zA_e)-\log\det(I-zU)\|_{L^p(|z|=s)}\le C_p,\qquad 0<s<1.                   \tag{2}
\]
For the actual deep $k\asymp\log N$ coordinate Krylov opening $A_k$ of TRACE1563/1564, this remains $C_p+o(1)$, as for the uniform-weight spectral derivative opening. No hypothesis about the phase statistics, weight entropy, exterior pole depths or a Haar average is needed. It transfers the actual primitive moment targets to the **physical coordinate exterior** with an additive norm error at constant scale. It does not bound the unknown exterior logarithm.

Combining these with the counting-staircase companion `literal-counting-staircase-transport.md` gives a sufficient *growing transport tail* premise $\|F_N(r\cdot)\|_4^4=O((\log N)^\gamma)$ for some $\gamma<3$ (or more precisely $o((\log N/\log\log N)^3)$ by an adaptive threshold). The separate `winding_variance_critical_harmonic_interpolation.md` direct energy bound gives the weaker sufficient **weak harmonic prefix** premise $\|F_N(r\cdot)\|_2^2=o((\log N/\log\log N)^2)$, even without the growing matching criterion. By Hölder the fourth-moment upper $O((\log N)^\gamma)$ with any $\gamma<4$ also suffices for this latter energy implication. In both reductions, the boundary winding norm is bounded by the radial imaginary-log norm plus a constant via equation (7) of TRACE1867; the $L^2$ boundary norm gives $S_2$ by TRACE1865(4). A direct inequality in the reverse radial direction would not suffice. These are targets, not asserted bounds on the actual unmatched part. Prior TRACE1208/1209 evaluated other matched ratio functionals at microscopic offsets, including the triangular Abel derivative, not the complete unmarked log field.

## 1. Uniform deletion of all actual proper repeats and of transverse singleton terms

Use the exact period trace law (TRACE1208 (2))
\[
 p_m=\operatorname{Tr}U_N^m=\sum_{d\mid m}\sum_{\gamma:d_\gamma=d}d\operatorname{Tr}T_{\gamma,N}^{m/d},
\]
including geometric rerooting, integer winding signs and phases of the original W6 monodromies. The scalar estimates of TRACE1208 §1 hold for every $d,k\ge1$: $|\alpha_\gamma|\le(.415)^d$, and $|\operatorname{Tr}T_\gamma^k|\le C|\alpha_\gamma|^k$ with a fixed constant (no $C^k$ loss) from the exact ground/transverse splitting.

There is a sharper all-clock normalization than the earlier pre-zero-pressure error. TRACE1249 §1 (2), §7 gives the full rooted diagonal $\sum_{x\in G_m}|\beta_{N,m}(x)|^2=1+O(e^{-cm})$ uniformly all clocks and sufficiently large odd $N$, and the relative ground formula $\beta_{N,m}(x)=\alpha_{N,m}(x)(1+O(e^{-cm}))$, with the genuine ground phase. Thus the full rooted ground-square sum is also $1+O(e^{-c' m})$: for large $m$ the reverse comparison is valid; for bounded $m$ enlarge the common constant by the uniform per-step ground bounds and finite root counts. In particular $\sum_{\gamma:d}d|\alpha_\gamma|^2\le C$ for every $d$. For $d\mid m$, $d<m$, the exact repeated ground equals $\alpha_\gamma^{m/d}$, by TRACE1208's action/winding and Gaussian product law, with all rooted phases identical on each geometric orbit. Therefore the imprimitive ground-square mass is at most
\[
 C\sum_{\substack{d\mid m\\d\le m/2}}(.415)^{2(m-d)}=O(e^{-c''m}).
\]
Subtract it from the full rooted sum to obtain the uniform exact exponential asymptotic
\[
 m\sum_{\gamma:d_\gamma=m}|\alpha_{\gamma,N}|^2=1+O(e^{-c_0m}).                  \tag{3a}
\]
No $O(m/N^2)$ drift or Heisenberg restriction remains. This only uses the newer genuine zero-pressure diagonal for its positive normalization, not an actual scalar trace estimate.

The absolute entire proper-period repeat block is now bounded by
\[
 |I_m|=\left|\sum_{d\mid m,,d<m}\sum_{\gamma:d}d\operatorname{Tr}T_\gamma^{m/d}\right|
 \le C\sum_{\substack{d\mid m\\d\le m/2}}(.415)^{m-2d}\le C.
\]
For $a=.415$, the two divisor sums above are at most $a^m/(1-a^2)$ and $1/(1-a^2)$ respectively: extend to all integers $1\le d\le\lfloor m/2\rfloor$ and use geometric summation. This uniformly strengthens the earlier classical-stability $C e^{Cm/N^2}$ estimate of TRACE1223 (3), using (3a) or the full rooted bound above. At any radius $0<s<1$, the repeat log coefficients $b_m=s^m I_m/m$ have $|b_m|\le C/m$. The normalized $L^2$ bound is immediate by Parseval. The square of their analytic series has coefficients bounded by
\[
 |\sum_{j=1}^{k-1}b_jb_{k-j}|\le C\sum_{j=1}^{k-1}{1\over j(k-j)}={2C H_{k-1}\over k}.
\]
The sum of their squared bounds is finite uniformly since $\sum_{k\ge2}(1+\log k)^2/k^2<\infty$. Parseval for the square yields the unconditional repeat $L^4$ bound at all interior radii, even approaching one at fixed $N$. This does not claim that their unsigned Fourier series is absolutely convergent at the exact boundary.

For the least primitive singleton term, the exact transverse estimate of TRACE1208 §1 gives
$|\operatorname{Tr}B_{\gamma,N}|\le C |\alpha_{\gamma,N}|(.175)^d$, where $\alpha$ has the true per-edge modulus $|\alpha|\le\lambda^{-d/2}(1.0002)^d$, $\lambda=3+2\sqrt2$. The number of primitive orbits of length $d$ is at most $C\lambda^d/d$. Therefore the absolute sum of transverse singleton coefficients over all periods is bounded by $C\sum_{d\ge1}[(1.0002)\sqrt\lambda\,.175]^d/d<\infty$. This is an actual uniform sup-norm deletion. For example $\sqrt\lambda<5/2$ makes its geometric ratio strictly below $1/2$. Consequently
\[
 -L_N(z)=F_N(z)+\sum_{d\ge1}z^d\sum_{\gamma:d_\gamma=d}\operatorname{Tr}B_{\gamma,N}
          +\sum_{m\ge1} (I_m/m)z^m
\]
is exact first as a germ at zero by TRACE1208, and then at the radius $r$ (indeed every interior radius) by the true trace bound $|p_m|\le N$ and the just-proved convergence of the two remainder series; this also establishes convergence of the actual $F_N$ there without presuming absolute convergence of the entire unsigned primitive library. Both $L^2$ and $L^4$ norm triangle inequalities give the claimed constant errors. Parseval for $F_N$ and its square gives (1).

## 2. Matched fourth moment from the actual ground amplitudes, and the precise missing correlation

Using the actual exact exponential ground normalization (3a), for genuine weighted ground amplitudes $a_\gamma=r^{d_\gamma}\alpha_{\gamma,N}$ we have
\[
 M_{2,N}^{\mathrm{diag}}=\sum_\gamma|a_\gamma|^2=-\log(1-r^2)+O(1)=\log N+O_\theta(1),\qquad
 \sum_\gamma|a_\gamma|^4=O(1).                                      \tag{4}
\]
The error is summable in $d$ already at the boundary, and the fourth-power sum follows from the same ground normalization and $\max_{\gamma:d}|\alpha_\gamma|^2\le(.415)^{2d}$. These steps use actual amplitudes and their complete phase-insensitive geometric normalization, not fitted independent roots. This sharpens the older TRACE1208 §2 matched-amplitude error $O(\vartheta^d/d+N^{-2}e^{Cd/N^2}+N^{-1}d b_0^d)$ by the subsequently proved exact scalar pressure-zero theorem of TRACE1249.

At finite period truncation, expand $|F_N(re^{it})|^2$ and $|F_N(re^{it})|^4$ with the common carrier $e^{it}$. The first actual carrier projection selects $d_\gamma=d_{\gamma'}$, and the second selects $d_\gamma+d_\delta=d_{\gamma'}+d_{\delta'}$. The stricter selected sector of equal **primitive multiplicities** has respectively $\gamma=\gamma'$ and equality as two-element multisets of labelled primitives $\{\gamma,\delta\}=\{\gamma',\delta'\}$. Its contribution is exactly $M_{2,N}^{\mathrm{diag}}$ and $2(M_{2,N}^{\mathrm{diag}})^2-\sum_\gamma|a_\gamma|^4$; the subtraction corrects the repeated-primitive double count. The selected sums converge by positivity and (4); unselected total moments converge by part 1, so define the signed unmatched remainder as their difference, rather than as an unjustified unsigned infinite rearrangement. This proves the claimed matched asymptotics. Equivalently, independent formal phase markers select precisely these terms, but the **physical carrier** does not independently average the markers.

For just the weak harmonic-prefix target the missing scalar amplitude is already the actual pair-Ground interference
\[
 C_N^{(2)}=\sum_{d\ge1}r^{2d}\left(|G_d|^2-\sum_{\gamma:d}|\alpha_\gamma|^2\right).
\]
It suffices to bound its positive part by $o((\log N/\log\log N)^2)$, since the matched part (4) is smaller. For the growing transport-tail criterion a sufficient bound on the positive part of the fourth unmatched remainder is any $O((\log N)^\gamma)$ with $2\le\gamma<3$, or $o((\log N/\log\log N)^3)$. This is far weaker than exact CUE ratio asymptotics. Actual phase correlations across distinct genuine primitive orbits, and across two periods summing to the same $k$ for the fourth moment, remain to be controlled. No independence, generic arithmetic equidistribution, or bound on late rephased samples is substituted for them.

## 3. Converse sharp information barrier retaining the entire matched physical W6 library

The comparator in §6 of the counting-staircase companion has the **full literal** TRACE651 complex normalized strong pressure prefix (all $1\le j\le q=\lfloor(1/P+a)\log N\rfloor$, $a>0$), determinant, actual eigenbasis, simple uniformly spaced within-cell eigenangles, and $\|L_N^{\mathrm{comp}}(r\cdot)\|_p\gtrsim N/\log N$ (the comparator logarithm, not the $z$-derivative) for any $1\le p\le\infty$. Apply the already proved independent primitive-phase reassignment argument of TRACE1223 to this stronger exact-prefix comparator, instead of its original low-canonical-energy target. Specifically, set every primitive phase modifier $\eta_\gamma=1$ for $d\le q$. After all smaller periods assigned, the remaining period-$d$ target ordinary trace $p'_d$ has modulus at most $N$ by actual unitarity of the comparator, and the already fixed proper-repeat subtotal still has $|I_d|\le C$ by part 1; absolute values and (3a) are unchanged by any primitive-phase modifiers. TRACE1223 (2) gives the total length of the period-$d$ primitive sides $d\operatorname{Tr}T_\gamma$ at least $c e^{(P-C/N^2)d}$, whose ratio to both $N$ and the repeat bound tends to infinity uniformly for $d\ge q+1$. Indeed the first ratio at the smallest period is $\gtrsim N^{aP}$ and the exponent slopes are positive for sufficiently large $N$. The largest individual side is negligible by the same source; the polygon disk is the entire disk of that radius. So at each $d\ge q+1$ choose unit modifiers to realize $\sum_{\gamma:d}\eta_\gamma d\operatorname{Tr}T_\gamma=p'_d-I_d$. The recursive choice realizes all traces exactly, not merely a finite prefix or a formal inconsistent sequence. The original Euler factorization with $T_\gamma\mapsto\eta_\gamma T_\gamma$ has the same absolute convergence near zero as the source, and its log germ equals that of the finite unitary comparator. The modified product therefore analytically continues to its **exact** finite self-inversive characteristic polynomial.

All primitive repetition powers receive the factor $\eta_\gamma^k$, so every phase-insensitive W6 amplitude/pressure quantity and **every all-degree equal-primitive-multiplicity matched coefficient** of TRACE1208/1209 remains exactly unchanged; the actual native short primitive phases remain unchanged throughout the full TRACE651 window. The selection in part 2 is also exactly unchanged. The repeat and transverse deletions above remain valid in this comparator (bounds are invariant), yet its primitive-field $L^p$ for $p=2,4$ is $\gtrsim N/\log N$ by the constant norm-error bound. Accordingly its second and fourth unmatched signed remainder terms can be power-law huge despite the completely correct matched library, determinant identities, and full native short trace window. This strengthens the scope of the existing rephasing obstruction from a high-band lower-bound test to the **weak upper one-copy logarithm** test and explicitly uses the longer already native short prefix. It makes no claim to preserve a fixed physical kick, the exact W17 auxiliary-dimension signed identity or literal cross-orbit actions. It is an information barrier, not a result about the actual fixed map's asymptotic logarithm.

## 4. Constant-scale angular log transfer to a genuine native rank-one and deep Krylov exterior

The same elementary all-$p$ Herglotz estimate below was independently obtained in the concurrent companion TRACE1869, which additionally proves an explicit $\pi^2/2$ coefficient square bound and a regularized Clark-mean-to-pin criterion. Here we retain the short proof only to document the exact connection to the actual primitive-ground target (1), without claiming separate priority for the elementary log transfer.

For any finite unitary $U$ (multiplicities allowed here), unit vector $e$, and $A_e$ as above, Jacobi's complementary-minor identity (also TRACE1563 §2) gives
\[
 g_e(z)=\frac{\det(I-zA_e)}{\det(I-zU)}=\langle e,(I-zU)^{-1}e\rangle
       =\sum_j \frac{w_j}{1-z\lambda_j},\qquad w_j\ge0,\ \sum_jw_j=1 .
\]
For $|z|<1$, $2\Re(1/(1-z\lambda))-1=(1-|z|^2)/|1-z\lambda|^2>0$. Thus $\Re g_e>1/2$, $g_e(0)=1$. For any fixed $0<s_0<1$, define the analytic $g_e^{s_0}$ via the right-half-plane logarithm. Its real part is at least $\cos(s_0\pi/2)|g_e|^{s_0}$, while its angular mean at **every** radius is 1 by the analytic mean-value identity. In particular $\int |g_e|^{s_0}\le1/\cos(s_0\pi/2)$ and
\[
 \Pr\{\log|g_e|>t\}\le(\cos(s_0\pi/2))^{-1}e^{-s_0 t},\qquad t\ge0.
\]
The negative real logarithm is bounded by $\log 2$, and the imaginary part by $\pi/2$. Integrating the positive tails proves the constant $L^p$ bound of (2) for every finite $p$; even no cyclicity is necessary for the interior identity. Analytic logarithm branches at zero agree, so their difference is precisely $\log g_e$. This elementary bound requires neither a lower spectral weight nor exterior normality; it remains valid at the physical boundary-radius approaching one and can be passed in finite dimensions to a cyclic boundary value where needed.

For the actual native coordinate seed $e_0$ or $e_1$, take precisely the proven deep Krylov residual vector $v=p_{k-1}(U)e$ and companion $D$ in TRACE1563/1564 §3 and TRACE1062. Compression to $v^\perp$ is block triangular with diagonal blocks $D$ and the true $A_k$. The determinant therefore factors exactly and its logarithm is the sum of the analytic logarithms of those blocks. The actual short Gram construction gives $\sup_{|z|\le2}|\log\det(I-zD)|=O(k\epsilon 2^k)=o(1)$ at the stated $k=\lfloor\log N/(12\log 200)\rfloor$, $\epsilon=O(N^{-5/12})$. Apply (2) with the actual seed $v$ and subtract the deep companion term. The same proof applies to the uniform-Floquet-weight actual spectral seed of TRACE1563 §1 at its stated smaller-logarithmic $k$ and $\epsilon=O(N^{-b})$, and directly at the derivative compression $A_u$ since $g_u$ has uniform weights. Thus for every such $A_\star$,
\[
 \left|\|\log\det(I-r e^{it}A_\star)\|_p-\|L_N(re^{it})\|_p\right|\le C_p+o(1),
\]
and the same bound holds separately for real or imaginary parts. For $p=2,4$ the norm triangle of part 1 additionally transfers to $F_N$. This is an unconditional additive constant transfer of the one-copy fluctuation scale, complementing TRACE1563's distinct doubled-trace all-clock positive log energy identity ${\cal E}(A_u)=D_N$ and Clark entropy cancellation. In particular no near-boundary rank or entropy estimate in those results can be interpreted as a bound on this remaining single-particle log fluctuation. The rephased comparator of part 3 obeys the corresponding uniform-weight derivative compression identity and short Gram construction, but the large angular log norm persists by (2). Actual native geometric control of the remaining deep exterior (or of the actual primitive interference) is necessary. No infinite strength-to-zero transport approximation appears.

## 5. Genuine new arithmetic deletion in the primitive-log interference; remaining absolute-mass obstruction

The sparse-lag conditioning result TRACE1860 proves an all-period **actual** uniform bound on the positive pair weight of all shifts $a\in G_m$ for which $0\ne P(L)a\in G_m[41^\infty]$ for some integer-valued polynomial with fixed coefficient sum $\sum|P_j|\le B$ and span at most $\epsilon_Bm$. This leverages the actual separated-time Gibbs/Hellinger argument, TRACE680's prime-lifting idea, the original exact all-period physical modulus, and the full 41-primary subgroup (no imposed dimension cutoff). It gives $\sum_{a\in\mathcal U_m(B)}\sum_x |\beta_m(x+a)\beta_m(x)|\le C_B e^{-c_Bm}$. The same result for actual ground products follows by the identical all-period ground modulus bound used there; alternatively use the uniform large-$m$ reverse relative ground estimate of TRACE1249 §1 (2), and handle finitely many small periods by a fixed constant. Arbitrary masks bounded by one and restriction to least-period-$m$ roots are allowed by the positive bound.

Each geometric primitive orbit of length $m$ has exactly $m$ such rooted labels and the same genuine ground scalar under rerooting (TRACE1208). Therefore the actual $|G_m|^2$ in (1) is the rooted primitive pair sum divided by $m^2$. The new sparse-lag-selected **distinct-geometric** part has absolute contribution bounded by $C_Be^{-c_Bm}/m^2$. Hence deleting the terms of the rooted pair sum whose shifts belong to this selected set, with the same $m^{-2}$ normalization, changes $C_N^{(2)}$ by at most an unconditional $O_B(1)$, uniformly all $N$ and radii $r\le1$, with an analytic selected remainder beyond the unit circle. This is an actual arithmetic deletion for the one-copy weak-energy sufficient criterion, leaving the same-geometric contribution (4) intact. It removes the selected rooted-mask fraction of a distinct geometric pair, not necessarily the entire pair when one of its rooted representatives qualifies. It does not bound the complementary signed interference. In particular it cannot simply be substituted for an unequal-period four-orbit correlation when $d_1+d_2=d_3+d_4$ but the individual periods differ.

There is also a sharp reason that extending only the absolute-mass method is insufficient globally. TRACE1223's actual half-pressure side bound implies
\[
 \sum_{\gamma:d_\gamma=m}|\alpha_\gamma|\ge c\,m^{-1}e^{(P-C/N^2)m}
\]
for large $m$ uniformly in large $N$, by the same primitive partition and transverse-ratio bounds. The absolute rooted-pair mass before division by $m^2$ is thus at least $c e^{2(P-C/N^2)m}$. The same-geometric rooted absolute mass is $m^2\sum_{\gamma:m}|\alpha_\gamma|^2=m+O(me^{-c m})$ by (3a), and the sparse-lag selected absolute mass is exponentially small. Their complement still has exponentially large total absolute weight, even after the $m^{-2}$ normalization. Actual unitarity already forces the exact signed primitive sum $|G_m|\le N/m+C/m+O(e^{-c m})$ by part 1. Thus on $m\asymp N$ it is bounded, not exponentially large, but the desired $L^2$ criterion would require a further average power saving across such clocks. No sum of the presently discarded absolute sectors supplies that additional signed cancellation. The small selected family theorem, the actual ground log reduction, and the independent-phase counterexample sharpen which new dynamical information is needed; they do not prove that no more subtle native correlation argument can succeed.
