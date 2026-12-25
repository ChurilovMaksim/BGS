# Hyperbolic rectangular holonomy transport and delayed but genuinely noncentral long-clock scrambling

**Registry:** BGS-TRACE-1305.

## Hyperbolically elongated winding windows and the breakdown of direct symbols {#sec:native-hyperbolic-supercritical-obstruction}

The positive-power character corridor has an exact dynamical extension to hyperbolically elongated winding rectangles. The Euclidean size of a winding need not be bounded: an integer time shift balances the expanding and contracting components. The distinction is the common hyperbolic rectangle of a pair of windings. At sufficiently large relative stretching actual noncommutativity returns, and in fact the entire bounded direct anti-Wick symbol family fails to approximate some individually transported loops.

::: theorem
[]{#thm:native-hyperbolic-supercritical-transport label="thm:native-hyperbolic-supercritical-transport"} Use the literal fixed coupling and zero-twist tower, $B=L^{-{\mathsf T}}$, and the fixed real expanding and contracting eigenbasis of $B$. Let $\varepsilon_*>0$ be the fixed admissible positive-power exponent of Theorem [\[thm:native-supercritical-holonomy-corridor\]](#thm:native-supercritical-holonomy-corridor){reference-type="ref" reference="thm:native-supercritical-holonomy-corridor"}. For windings $l,k$, put $$A_u=\max(|l_u|,|k_u|),\qquad
          A_s=\max(|l_s|,|k_s|).$$ For every fixed $C<\infty$, uniformly over all integral winding pairs with $A_u A_s\le CN^{1+2\varepsilon_*}$, without any Euclidean size bound, $$\label{eq:native-hyperbolic-supercritical-product}
 \left\|W_lW_k-
  e^{ic_\tau(l_ul_s+k_uk_s-(l+k)_u(l+k)_s)/N}W_{l+k}
                       \right\|_{2,N}\longrightarrow0.$$ Here $c_\tau$ is the scalar in the critical and positive-power normalized Hilbert--Schmidt comparison. In particular $\|[W_l,W_k]\|_{2,N}\to0$ uniformly on these pairs.

For every individual winding satisfying $|l_ul_s|\le CN^{1+2\varepsilon_*}$ there is an integer $j$, possibly unbounded and depending on $l,N$, such that $|B^j l|\le C'N^{1/2+\varepsilon_*}$, and $$\label{eq:native-hyperbolic-supercritical-transport}
 \left\|W_l-e^{ic_\tau l_ul_s/N}
       U^{-j}\mathcal A_N(e(B^jl\cdot h))U^j
                    \right\|_{2,N}\longrightarrow0$$ uniformly over such $l$ and any chosen $j$ with that fixed balanced size bound. This is a transported operator comparison; it does not claim a direct anti-Wick comparison at an arbitrarily large unbalanced winding.
:::

::: proof
*Proof.* When $A_u,A_s>0$, round the real balancing time $\lambda^j A_u=\lambda^{-j}A_s=\sqrt{A_uA_s}$ to the nearest integer. This bounds the larger rescaled component by $\sqrt{\lambda}\sqrt C N^{1/2+\varepsilon_*}$. If one of the two maxima vanishes, choose an integer time in the contracting direction to place the nonzero maximum at most $N^{1/2+\varepsilon_*}$. Hence $B^jl,B^jk$ and their sum are uniformly of fixed positive-power corridor size. All winding labels remain integral because $B$ and $B^{-1}$ are integral. The exact covariance $W_{B^jl}=U^jW_lU^{-j}$ holds for every signed integer $j$. Apply the uniform projective multiplication theorem of the positive-power character corridor to the balanced pair and conjugate back by this actual unitary. The normalized Hilbert--Schmidt norm is invariant, as is the scalar cocycle, because $(B^jl)_u(B^jl)_s=l_ul_s$, and similarly for $k,l+k$. This proves [\[eq:native-hyperbolic-supercritical-product\]](#eq:native-hyperbolic-supercritical-product){reference-type="eqref" reference="eq:native-hyperbolic-supercritical-product"}, including its uniformity for unbounded $j$. Interchanging $l,k$ leaves the scalar unchanged, proving the commutator assertion. Apply the same exact transport to the positive-power single-character comparison for an individually balanced winding to obtain [\[eq:native-hyperbolic-supercritical-transport\]](#eq:native-hyperbolic-supercritical-transport){reference-type="eqref" reference="eq:native-hyperbolic-supercritical-transport"}. ◻
:::

::: theorem
[]{#thm:native-supercritical-direct-symbol-obstruction label="thm:native-supercritical-direct-symbol-obstruction"} Fix nonzero windings $v,w$ with principal-character means $|m_v|,|m_w|<1$; in particular one may take $v=w=(7,0)$. With normalized trace $\operatorname{tr}_N=N^{-1}\operatorname{Tr}$, $$\label{eq:native-supercritical-commutator-mean}
 \lim_{N\to\infty}\lim_{T\to\infty}
 \frac1T\sum_{t=0}^{T-1}
       \|[W_v,W_{B^tw}]\|_{2,N}^2
       =g,\qquad
       g=2(1-|m_v|^2)(1-|m_w|^2)>0.$$ For each sufficiently large fixed $N$, the set of nonnegative clocks at which the squared commutator is at least $g/4$ has lower asymptotic density at least $g/16$. The invariant quadratic actions of the two individual windings remain fixed throughout these clocks, but there is no fixed bound on their common rectangular action.

Moreover let $a_\tau=b_\tau/2>0$ be the fixed-winding coherent scalar exponent in the actual mesoscopic character estimate. For any prescribed sequence $M_N=o(N^{a_\tau})$, there exists $c>0$ such that on the stated positive-density set of clocks, $$\label{eq:native-supercritical-aw-distance}
  \inf_{\|f\|_\infty\le M_N}
       \|W_{B^tw}-\mathcal A_N(f)\|_{2,N}\ge c$$ for all sufficiently large $N$. The infimum is over every complex multiplier on the discrete coherent grid, with no regularity restriction. Thus the failure of direct anti-Wick comparison cannot be remedied merely by replacing the critical scalar phase with a different bounded symbol.
:::

::: proof
*Proof.* Put $V=W_v$, $W=W_w$ in the actual eigenbasis of $U_N$. Exact covariance gives $W_{B^tw}=U^tWU^{-t}$. By projective eigenphase independence at each fixed $N$, the time mean of the normalized trace $\operatorname{tr}_N(V U^t W U^{-t} V^* U^t W^* U^{-t})$ equals its full diagonal torus Haar mean with $U^t$ replaced by $D_\varphi=\operatorname{diag}(e^{i\varphi_i})$. The trace character polynomial is invariant under the common scalar, and this follows directly by geometric averaging of all its nonconstant characters. Its expansion is $$\frac1N\sum_{i,j,k,l}
    V_{ij}W_{jk}\overline{V_{lk}}\overline{W_{il}}
                 e^{i(\varphi_j-\varphi_k-\varphi_i+\varphi_l)}.$$ The zero character condition is equality of the multisets $\{j,l\}=\{k,i\}$, giving either $j=k,l=i$ or $j=i,l=k$. Their intersection has all indices equal. Hence the Haar mean is exactly $$\label{eq:native-supercritical-commutator-closure}
 \frac1N\left[
  \sum_{i,j}|V_{ij}|^2W_{jj}\overline{W_{ii}}
  +\sum_{i,k}V_{ii}\overline{V_{kk}}|W_{ik}|^2
  -\sum_i|V_{ii}|^2|W_{ii}|^2
 \right].$$ By fixed-loop principal-symbol approximation and quantum ergodicity, the diagonal entries of $V,W$ converge in probability to $m_v,m_w$, respectively, over uniform eigenlabel. They are bounded by one, so their mean absolute deviations tend to zero. In the first sum of [\[eq:native-supercritical-commutator-closure\]](#eq:native-supercritical-commutator-closure){reference-type="eqref" reference="eq:native-supercritical-commutator-closure"}, $$|W_{jj}\overline{W_{ii}}-|m_w|^2|
       \le |W_{jj}-m_w|+|W_{ii}-m_w|.$$ The row and column bistochastic sums of $|V_{ij}|^2$ therefore give a normalized error $o(1)$ in replacing this expression by $|m_w|^2$. The first normalized sum tends to $|m_w|^2$, and similarly the second tends to $|m_v|^2$. The third tends to $|m_v|^2|m_w|^2$ by the same diagonal absolute-mean estimate. Since for any unitaries $V,A$ $$\|[V,A]\|_{2,N}^2
             =2-2\Re\operatorname{tr}_N(V A V^*A^*),$$ the order of limits established above proves [\[eq:native-supercritical-commutator-mean\]](#eq:native-supercritical-commutator-mean){reference-type="eqref" reference="eq:native-supercritical-commutator-mean"}. For all sufficiently large $N$ the time mean is at least $g/2$; the squared norm is at most four. The fraction $f_T$ of clocks satisfying the threshold $g/4$ obeys $\operatorname{mean}_T\le g/4+4f_T$. Taking the lower limit gives the asserted lower density. Arbitrarily large times can consequently be chosen for each $N$. The individual products of expanding and contracting components are unchanged by $B^t$, whereas the joint rectangle has action at least $|v_s w_u|\lambda^t$. Both factors are nonzero for the chosen nonzero integral windings of the irrational hyperbolic eigendirections.

To establish the direct-symbol obstruction, use the actual fixed-winding uniform packet estimate $$\sup_z\|(W_v-a_v(z))\psi_z\|
                    \le C_v N^{-a_\tau},\qquad
        a_v=e(v\cdot h).$$ By unitarity and $|a_v(z)|=1$ the same estimate holds for $W_v^*$ with $\overline{a_v(z)}$. Let $C_N$ be the coherent analysis isometry, so that $\mathcal A_N(f)=C_N^*M_f C_N$. The exact factorization $$W_v\mathcal A_N(f)-\mathcal A_N(a_v f)
       =(W_v C_N^*-C_N^*M_{a_v})M_f C_N$$ gives a normalized Hilbert--Schmidt bound $C_v\|f\|_\infty N^{-a_\tau}$: the first rectangular factor's squared Hilbert--Schmidt norm divided by $N$ is $N^{-2}\sum_z\|(W_v-a_v(z))\psi_z\|^2$, and the remaining operator norm is at most $\|f\|_\infty$. Apply the same estimate to $W_v^*,\overline f$, take adjoints, and subtract. This proves $$\|[W_v,\mathcal A_N(f)]\|_{2,N}
                     \le 2C_v\|f\|_\infty N^{-a_\tau}$$ for arbitrary grid multipliers. Finally the triangle inequality for the commutator with the fixed unitary $W_v$ gives $$\|W_{B^tw}-\mathcal A_N(f)\|_{2,N}
      \ge \tfrac12\|[W_v,W_{B^tw}]\|_{2,N}
                     - C_v\|f\|_\infty N^{-a_\tau}.$$ For $\|f\|_\infty\le M_N$ the second term is $o(1)$ uniformly in $t$ and $f$. The positive-density commutator lower bound therefore proves [\[eq:native-supercritical-aw-distance\]](#eq:native-supercritical-aw-distance){reference-type="eqref" reference="eq:native-supercritical-aw-distance"}. ◻
:::

#### A finite-block bound and its scale.

Let $$\Delta_N=\min_{\substack{i,j,k,l\\\{j,l\}\ne\{k,i\}}}
  |1-e^{i(\theta_j-\theta_k-\theta_i+\theta_l)}|>0$$ for the actual eigenangles, with multiset comparison. This is strictly positive at fixed $N$ by actual projective phase independence. For a consecutive clock block of length $T$ starting at any integer, the geometric mean of any nonzero character in the expansion above has modulus at most $2/(T\Delta_N)$. For the unnormalized absolute coefficient sum put $A=(|V_{ij}|)$, $B'=(|W_{ij}|)$. Then $$\begin{split}
 \sum_{i,j,k,l} A_{ij}B'_{jk}A_{lk}B'_{il}
 &=\operatorname{Tr}(AB'A^{\mathsf T}{B'}^{\mathsf T})\\
 &\le\|AB'\|_{\mathrm F}\|B'A\|_{\mathrm F}\le N^2 ,
 \end{split}$$ because both Frobenius norms of $A,B'$ are $\sqrt N$ and bound their operator norms. The normalized coefficient sum is at most $N$. Consequently the block squared-commutator mean differs from its Haar mean by at most $4N/(T\Delta_N)$, uniformly in the starting time. For all sufficiently large $N$, each block of length $T\ge16N/(g\Delta_N)$ has mean at least $g/4$, and a fraction at least $g/32$ of its clocks has squared commutator at least $g/8$; those clocks also satisfy the conclusion of [\[eq:native-supercritical-aw-distance\]](#eq:native-supercritical-aw-distance){reference-type="eqref" reference="eq:native-supercritical-aw-distance"} with a suitably reduced constant.

The pair sums $\theta_i+\theta_j$, $i<j$, are distinct modulo $2\pi$ by the exact phase independence. Circle pigeonhole therefore gives $\Delta_N\le C/N^2$. This particular sufficient block length is at least of order $N^3$ and may be much larger; no useful uniform lower metric bound on $\Delta_N$ is supplied. In particular this is not a Heisenberg clock bound.

The exact transported character comparison in Theorem [\[thm:native-hyperbolic-supercritical-transport\]](#thm:native-hyperbolic-supercritical-transport){reference-type="ref" reference="thm:native-hyperbolic-supercritical-transport"} continues to hold for the noncommuting examples, since their individual invariant actions stay fixed. The failure concerns the \*direct\* bounded symbol family when there is large relative hyperbolic stretching, not the covariance of the transported character. The proof uses the clock mean at fixed $N$ first, and only then takes $N\to\infty$. It yields neither an effective physical onset at clocks of order $\log N$ nor a uniform estimate on the entire near-charge spectral space.

#### A lower bound on the physical onset.

For the two fixed windings $v,w$, the common rectangular action of $v$ and $B^tw$ is at most $C_{v,w}\lambda^{|t|}$. Thus Theorem [\[thm:native-hyperbolic-supercritical-transport\]](#thm:native-hyperbolic-supercritical-transport){reference-type="ref" reference="thm:native-hyperbolic-supercritical-transport"} implies, for every fixed real $D$, $$\sup_{|t|\le(1+2\varepsilon_*)\log_\lambda N+D}
           \|[W_v,W_{B^tw}]\|_{2,N}\longrightarrow0.$$ This is strictly beyond the full logarithmic clock $\log_\lambda N$, which itself is twice the uniform half-Ehrenfest scale. The numerical positive-power margin may be extraordinarily small at the literal fixed coupling. In contrast, Theorem [\[thm:native-supercritical-direct-symbol-obstruction\]](#thm:native-supercritical-direct-symbol-obstruction){reference-type="ref" reference="thm:native-supercritical-direct-symbol-obstruction"} ensures that for every sufficiently large fixed $N$ there is a positive clock for which the squared commutator exceeds the fixed threshold $g/8$. If $t_N^*$ denotes the first such clock, then $$t_N^*-(1+2\varepsilon_*)\log_\lambda N
                                      \longrightarrow+\infty .$$ There is no uniform upper horizon here on the Heisenberg scale. The finite-block bound above concerns a possibly much longer dimension-dependent clock.

#### Consequence for the actual polynomial holonomy frame.

There is also a direct relation to the broadly supported one-design library, not requiring any clock search. Let $p_l$ denote its actual probability weights and fix the same noncentral $V=W_v$. The near one-design estimate applied to $V^*$ gives $$\sum_l p_l W_lV^*W_l^*
       =(\operatorname{tr}_N V^*)I+o_{2,N}(1).$$ Taking the normalized trace after multiplication by $V$, and using $\operatorname{tr}_N V\to m_v$, yields the actual weighted commutator strength $$\sum_l p_l\|[W_v,W_l]\|_{2,N}^2
                           \longrightarrow g_v,
                  \qquad g_v=2(1-|m_v|^2)>0 .$$ By the common-rectangle theorem the squared commutator is uniformly $o(1)$ on the library labels satisfying $$\max(|v_u|,|l_u|)\max(|v_s|,|l_s|)
                           \le CN^{1+2\varepsilon_*}$$ for every fixed $C$. On the complementary labels it is bounded by four. Hence their total library weight has limit inferior at least $g_v/4$. In addition, for all large $N$ a set of weight at least $g_v/16$ has squared commutator at least $g_v/4$, by the same threshold bound as in the clock-density argument. By the general anti-Wick commutator estimate in the proof of Theorem [\[thm:native-supercritical-direct-symbol-obstruction\]](#thm:native-supercritical-direct-symbol-obstruction){reference-type="ref" reference="thm:native-supercritical-direct-symbol-obstruction"}, each of those labels has fixed positive normalized Hilbert--Schmidt distance from every direct anti-Wick symbol $\mathcal A_N(f)$ with $\|f\|_\infty\le M_N$, whenever $M_N=o(N^{a_\tau})$. Thus a positive fraction of the actual polynomial library weight itself carries this non-symbolic curvature, not merely a sequence selected at uncontrolled long clocks. This is still a curvature and operator-distance statement: it does not provide a collective norm gap or control the full broad coherent excursion.

#### Noncentrality in every fixed balanced tensor degree.

Take the nonzero-mean anchor $v=(7,0)$, so that $|\operatorname{tr}_N V|\to|m_v|>0$. For $C_l=W_l V W_l^*$, invariance of the trace implies $$|\operatorname{tr}_N V|\,|1-\omega|
             \le\|C_l-\omega V\|_{2,N}\qquad(|\omega|=1).$$ The triangle inequality then gives $$\inf_{|\omega|=1}\|C_l-\omega V\|_{2,N}
 \ge
 \frac{|\operatorname{tr}_N V|}
      {1+|\operatorname{tr}_N V|}\,
             \|C_l-V\|_{2,N}.$$ Thus the ordinary commutator lower bounds on both the long-clock sets and the positive-weight subsets of the actual polynomial library imply projective commutator lower bounds, with a positive constant depending on the fixed coupling. They cannot be accounted for by a scalar Weyl cocycle.

More explicitly, for positive integer $k$ use the balanced unitary representation $\rho_k(A)=A^{\otimes k}\otimes\overline A^{\otimes k}$ on the $N^{2k}$-dimensional tensor space. Normalize its Hilbert--Schmidt norm by $N^{-2k}$ in the squared norm. Then $$\begin{split}
 \|\rho_k(C_l)-\rho_k(V)\|_{2,N^{2k}}^2
    &=2-2|\operatorname{tr}_N(C_lV^*)|^{2k}\\
    &\ge 2-2|\operatorname{tr}_N(C_lV^*)|\\
    &=\inf_{|\omega|=1}\|C_l-\omega V\|_{2,N}^2.
 \end{split}$$ Conjugating $\rho_k(V)$ by $\rho_k(W_l)$ gives precisely $\rho_k(C_l)$, so the normalized Hilbert--Schmidt commutator of the two balanced representation matrices is bounded below by the same positive projective distance. This holds for every fixed balanced degree, on the stated positive-density or positive-weight subsets. There is no conclusion that a positive commutator norm on the whole representation implies a uniform coercive gap on its noninvariant vectors.

## Base deformation and the noncentral log-generator obstruction {#sec:native-base-deformation-tangent-strength}

Fix the literal zero-twist fibre and common polynomial one-design of actual loops $W_l(\xi)$, with common weights $p_l$, largest winding $L_N\le C_D N^{K_D}$, and inverse-power frame error. Let $v$ be the fixed nonzero-mean winding $(7,0)$, whose actual normalized trace limit $m_v$ satisfies $0<|m_v|<1$. Here and below the normalized Hilbert--Schmidt norm is $\|A\|_{2,n}^2=N^{-1}\operatorname{Tr} A^*A$.

**Actual base-path deformation with order-one projective variation.**

Take the short stable/unstable loop $\gamma$ on the actual dual torus from zero: first follow the real unstable displacement $-P_u^B v$ to its homoclinic endpoint, then reverse the real stable displacement $P_s^B v$ to zero. Its total chart-lift length is bounded by a fixed constant depending on v. Parameterize each of the two segments with constant speed, and let $G(s):E_0\to E_{\gamma(s)}$, $0\le s\le1$, be the actual partial stable/unstable transport along this path. It is continuous, unitary, $G(0)=I$, and $G(1)=W_v(0)$ by the exact holonomy definition. Scalars in chart conventions will cancel in all the following projective quantities.

For every library winding l define the physical base-deformed matrices in the parallel chart $$A_l(s)=G(s)^*W_l(\gamma(s))G(s).$$ Then $A_l(0)=W_l(0)$ and $A_l(1)=W_v(0)^*W_l(0)W_v(0)$. The macro noncentral commutator theorem (or directly the one-design Choi bound with $W_v$ of nonzero normalized trace) gives a fixed $q>0$ such that for all large N $$\label{eq:native-deformation-1}
\sum_l p_l\,\inf_{|c|=1}\|A_l(1)-cA_l(0)\|_{2,n}^2\ge q.$$ Indeed the endpoint projective distance equals $\inf_c\|W_l W_v W_l^*-c W_v\|_{2,n}$ up to a reversal of c, by unitary left/right multiplication. The nonprojective mean square is $2(1-|m_v|^2)+o(1)$ from the one-design conjugation channel. Since $\operatorname{tr}_N W_v\to m_v\ne0$, trace invariance controls the optimizing phase by $|1-c|\,|\operatorname{tr}_N W_v|\le\|W_l W_v W_l^*-cW_v\|_{2,n}$. This gives [\[eq:native-deformation-1\]](#eq:native-deformation-1){reference-type="eqref" reference="eq:native-deformation-1"} with fixed q. This is genuine actual base variation along a short loop, not variation of a frozen abstract comparator.

**Finite log-generator tangent energy, with actual modulus.**

For a short increment inside one segment of $\gamma$, actual stable/unstable transport differs from the fractional Weyl identification by $O(\tau|s-s'|)$, by the summable translated-kick tail. In the common real-lift charts the uniform loop modulus proof gives projective loop variation at most $C(1+|l|)\omega(t)$, $t=|s-s'|$, $\omega(t)=t(1+\log(1/t))$ for small t. Combining them by unitary telescope (and splitting once at the path corner) gives $$\label{eq:native-deformation-2}
\inf_{|c|=1}\|A_l(s')-c A_l(s)\|_{\mathrm{op}}
              \le C_v(1+|l|)\omega(|s-s'|).$$ No differentiability along the transverse base direction is presumed.

Choose $m=\lceil C_k (1+L_N)\log^2(2+L_N)\rceil$ increased by a fixed factor and, if needed, made even to include the corner. Partition the two segments at equal parameter mesh (or simply reparameterize their corner at $1/2$). For each l, j choose a phase $c_{lj}$ such that the incremental matrix $$V_{lj}=c_{lj} A_l((j+1)/m) A_l(j/m)^*$$ satisfies $\|V_{lj}-I\|_{\rm op}\le 1/(20k)$ by [\[eq:native-deformation-2\]](#eq:native-deformation-2){reference-type="eqref" reference="eq:native-deformation-2"}. Its principal Hermitian logarithm $H_{lj}=-i\log V_{lj}$ exists, has norm at most $1/(10k)$, and $V_{lj}=e^{iH_{lj}}$. Put $H^0_{lj}=H_{lj}-\operatorname{tr}_N(H_{lj})I$. The projective distance of $V_{lj}$ from identity is at most $\|H^0_{lj}\|_{2,n}$: remove the scalar trace phase and use the spectral inequality $|e^{iu}-1|\le|u|$. The quotient projective metric is unitary bi-invariant and obeys the triangle inequality (multiply the individual optimizing phases and telescope). Hence $$\inf_c\|A_l(1)-cA_l(0)\|_{2,n}\le
       \sum_{j=0}^{m-1}\|H^0_{lj}\|_{2,n}.$$ Cauchy and [\[eq:native-deformation-1\]](#eq:native-deformation-1){reference-type="eqref" reference="eq:native-deformation-1"} prove the positive actual normalized tangent strength $$\label{eq:native-deformation-3}
\boxed{\quad\sum_l p_l\frac1m\sum_{j=0}^{m-1}\|mH^0_{lj}\|_{2,n}^2\ge q.\quad}$$ This is finite-difference log-generator energy, not a derivative convergence or a covariance lower bound in every matrix direction.

**Exact collective-generator consequence for a near-invariant section, and its quantitative obstruction.**

Suppose a unit complementary value X at zero comes from a near-peripheral section whose normalized values on the fixed path have collective loop defects at most $\delta$ on this polynomial library and whose transport to $G(s)X$ differs in norm by at most $\delta$, uniformly along the path. The following estimate is conditional on these uniform path bounds. Conjugation gives $\|(\rho(A_l(s))-I)X\|\le3\delta$. Product defects give $\|(\rho(V_{lj})-I)X\|\le6\delta$; scalar phases disappear from the tensor adjoint. On the balanced tensor space the selfadjoint difference generator is $J_k(H_{lj})_{\rm out}-J_k(H_{lj})_{\rm in}^T$; its op norm is at most $2k\|H_{lj}\|\le1/5$. For any real $|u|\le1/5$, $|u|\le 2|e^{iu}-1|$. Spectral calculus therefore gives the **exact** Lie-generator test $$\|[J_k(H^0_{lj}),X]\|\le 12\delta ,$$ with no linearization remainder. Subtracting the scalar part has no effect on the commutator. For the scaled tangent family of [\[eq:native-deformation-3\]](#eq:native-deformation-3){reference-type="eqref" reference="eq:native-deformation-3"} its mean-square collective generator cost is at most $144m^2\delta^2$.

There are two distinct missing inputs to use [\[eq:native-deformation-3\]](#eq:native-deformation-3){reference-type="eqref" reference="eq:native-deformation-3"} for full arbitrary near-total-charge coercivity. First this particular proof requires $m\delta=o(1)$, whereas the actual currently available common polynomial library may have degree $K_D$ much larger than the exponent in $\delta=O(N^{-c/4}\log^2N)$ from the earlier near-peripheral comparison. The log-Lipschitz modulus [\[eq:native-deformation-2\]](#eq:native-deformation-2){reference-type="eqref" reference="eq:native-deformation-2"} alone cannot improve that requirement. Second [\[eq:native-deformation-3\]](#eq:native-deformation-3){reference-type="eqref" reference="eq:native-deformation-3"} is a trace/total-strength lower bound, not an isotropic tangent covariance lower bound. A traceless generator family could have all its mass concentrated in a proper Lie subalgebra.

A concrete abstract example verifies the second barrier even when the frames are exact and the short-path projective endpoint variation is order one: take the finite Weyl one-design $W_{ab}$ on odd N, and a smooth diagonal phase path $D(s)$ with $D(0)=I$, $D(1)=D_*$, where $D_*$ has a fixed nonconstant phase profile with normalized trace strictly between zero and unit modulus (e.g. sample a nonconstant continuous phase in a small arc). Set $A_{ab}(s)=D(s)^*W_{ab}D(s)$. At each s the matrices form an exact one-design by conjugation. The common average projective endpoint difference is bounded below by the same Choi/trace argument as [\[eq:native-deformation-1\]](#eq:native-deformation-1){reference-type="eqref" reference="eq:native-deformation-1"} with $D_*$. Yet every incremental matrix $A_{ab}(s')A_{ab}(s)^*$ is diagonal, because every Weyl unitary normalizes the diagonal subalgebra; its small traceless logarithm is diagonal too. Their tangent covariance is zero on every off-diagonal matrix direction even though their total energy is positive. All these matrices are monomial, so the collective tensor commutant can contain extra diagonal/repeated-index invariants. This comparator does not satisfy all actual native dynamics hypotheses; it falsifies inferring a full Lie frame simply from a one-design, base-path continuity and order-one projective endpoint variation.

**Conclusion.** Actual positive noncentral finite log-generator energy [\[eq:native-deformation-3\]](#eq:native-deformation-3){reference-type="eqref" reference="eq:native-deformation-3"}, exact conversion of collective small-loop defects into Lie-generator tests, and a precise current rate/rank barrier. No quantitative all-direction tangent frame, near-charge cluster gap, or Heisenberg limit inferred.
