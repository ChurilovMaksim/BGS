# Actual two-tower per-primitive principal-charge-neutral canonical sector factorizes at leading order

**Stable claim:** BGS-TRACE-1234

**Scope.** Literal fixed map, \(N_1=N=41^n,\ N_2=P N\) for fixed integer \(P=41^j,\ j\ge1\), zero characteristic. Use exact physical W6 primitive monodromies at both dimensions with the same geometric primitive labels and exact shared winding-corrected principal action. In the product of the two exact center-averaged determinant ratios, perform the separately audited finite direct/reflect-both triangular representation at each dimension. Select the terms on these two representations by **per-primitive principal charge neutrality**
\[
 r_{1,\gamma}-s_{1,\gamma}
    +P(r_{2,\gamma}-s_{2,\gamma})=0
\]
in the primitive marker degrees on the positive and negative sides of the chosen representation, instead of demanding individual marker matching at each dimension. The resulting additive, represented, weighted joint canonical contribution tends to
\[
 (8/3)^2 .
\]
In fact the excess over the product of the two individually/triangularly matched contributions is \(O(N_1^{-1}N_2^{-1})\). Nontrivial interlevel carries of marker multiplicity at least \(P+1\) do not contribute at leading order after the two canonical triangular functionals.

No independent phase reassignment is made. This is a selected sector of the actual joint (deterministic product) statistic; the principal action cancels exactly by actual cross-dimension compatibility. In reflected representations the charge condition is applied to the primitive markers of the chosen preimage ratio, just as the original single-dimension matched projection is defined there. It is not a representation-independent subset or the full joint statistic. Terms with nonzero principal charge at some primitive (distinct-primitive action interference) remain unresolved. No phase independence, no BGS conclusion, no growing dimension ratio.

## 1. Formal markers and separate center projections

For a geometric primitive \(\gamma\) of period \(d\), let exact \(T_{\gamma,i}=T_{\gamma,N_i}\) be its W6 trace-class monodromy. It has dimension-common scalar phases and the **same** winding-corrected principal action \(\mathcal S_\gamma\), entering as \(e(N_i\mathcal S_\gamma)\). Use
\[
 \frac{\det(I-y\xi T_{\gamma,i})}{\det(I-\xi T_{\gamma,i})}
    =\sum_{k\ge0}P_{\gamma,i,k}(y)\xi^k,
 \quad P_{\gamma,i,0}=1,\qquad P_{\gamma,i,k}(1)=0\ (k>0).
\]
Polynomial degree in \(y\) is at most \(k\); the coefficient is homogeneous of marker degree \(k\) in the entire monodromy, including its actual phase and transverse part.

Keep separate positive and negative clock variables \(u_i,v_i\) initially, along with numerator-ratio variables \(T_i,T'_i\). For each \(\gamma\), define its charge-neutral local germ
\[
 G_\gamma^{\rm ch}=
 \!\!\!\sum_{\substack{r_1,s_1,r_2,s_2\ge0\\r_1-s_1+P(r_2-s_2)=0}}\,
 \prod_{i=1}^2
 u_i^{d r_i}v_i^{d s_i}
 P_{\gamma,i,r_i}(T_i^d)\overline{P_{\gamma,i,s_i}}((T'_i)^d).
\]
The bar conjugates polynomial coefficients only. In a term the \(\gamma\) principal-phase power is \(e(N\mathcal S_\gamma(r_1-s_1+P(r_2-s_2)))=1\). Common scalars and real-Planck corrections are retained, not assumed to cancel. If at least one individual difference is nonzero (a carry), then
\[
 r_1+s_1+r_2+s_2\ge |r_1-s_1|+|r_2-s_2|
 \ge P+1
\]
because \(r_2-s_2\ne0\) and \(|r_1-s_1|=P|r_2-s_2|\).

The subset individually balanced at both levels gives the product \(G_{\gamma,1}^{\rm mat}G_{\gamma,2}^{\rm mat}\), where \(G_{\gamma,i}^{\rm mat}=\sum_{k\ge0}(u_iv_i)^{dk}P_{\gamma,i,k}(T_i^d)\overline{P_{\gamma,i,k}}((T'_i)^d)\). The global product of the charge-neutral local germs is defined at small clock variables by finite-degree formal expansion (and by convergence there). Separately center-average in **each** dimension: retain equal total powers of \(u_i,v_i\) and replace \(u_i^{p_i}v_i^{p_i}\) by \(x_i^{p_i}\). This is the original two independent center-phase integrations, not a joint clock-degree identification or a principal-phase average.

## 2. Analytic light factor for the interlevel carries

Use the actual matched-overlap W6 coefficient bounds, uniformly \(i=1,2\):
\(\rho_{\gamma,i}=\Lambda_\gamma^{-1/2}e^{C d/N_i^2}\), \(\|T_{\gamma,i}\|_1\le C\rho_{\gamma,i}\), \(\|T_{\gamma,i}\|\le .415^d\). Put \(\rho=\Lambda_\gamma^{-1/2}e^{C d/N^2}\). At a fixed small polydisk radius \(R_*>1\) in all eight variables, the same Cauchy estimate on a marker circle of radius \(c/(\rho_{\gamma,i} R_*^d)\) gives
\[
 |u_i^{dr}P_{\gamma,i,r}(T_i^d)|\le C(c^{-1}\rho R_*^{2d})^r,\quad r\ge1
\]
and likewise for the negative coefficients. For all sufficiently large fixed \(d\ge d_0\), absorb constants into \(q_\gamma=C'\rho R_*^{2d}<1/2\). The total absolute magnitude of carry terms of total multiplicity at least \(P+1\) is at most
\[
 C_P\sum_{\ell\ge P+1}\binom{\ell+3}{3}q_\gamma^\ell
 \le C'_P q_\gamma^{P+1}.
\]
Allow a finite prefactor depending on fixed \(P\). At such large \(d\), the individually balanced product differs from one by uniformly \(O(q_\gamma^2)\), so is bounded away from zero. Hence
\[
 G_\gamma^{\rm ch}=G_{\gamma,1}^{\rm mat}G_{\gamma,2}^{\rm mat}(1+E_\gamma),
 \qquad \|E_\gamma\|_\infty\le C_P q_\gamma^{P+1}.
\]
Choose \(d_0,R_*\) so \(\|E_\gamma\|<1/2\). The logarithms \(\log(1+E_\gamma)\) sum absolutely and uniformly on this fixed polydisk: by \(\sum_{\gamma:d}\Lambda_\gamma^{-1}\le C/d\),
\(\rho^{P+1}\le\Lambda_\gamma^{-1}5^{-(P-1)d/2}e^{C(P+1)d/N^2}\), dominating the radius cost for a sufficiently small fixed \(R_*>1\). This is stronger than just boundedness in the physical disk. All variables here are formal multiplicity variables; no assumption of a physical phase ensemble.

For the finitely many \(d<d_0\), keep \(G_\gamma^{\rm ch}\) **unlogged and undivided**. Their uniform analyticity and boundedness on a fixed slightly smaller polydisk follow from the exact trace norm/operator bound: choose a marker radius \(>1\) still making \(\|T_{\gamma,i}\|\,|\xi| R_*^d<1\) and then make all \(|u_i|^d,|v_i|^d<|\xi|\) for these finitely many periods. Cauchy gives absolute marker coefficient convergence. Thus no division by a possibly vanishing finite-period matched factor is used.

The audited native diagonal matched factorization for each level has universal
\[
 R_i(x_i,T_i,T'_i)=
 \frac{(1-x_i T_i)(1-x_iT'_i)}{(1-x_i)(1-x_iT_iT'_i)},
\]
analytic light \(L_i\) on a fixed tridisk and heavy logarithm
\[
 H_i=\sum_{d\ge d_0}\eta_{i,d}x_i^d(1-T_i^d)(1-(T'_i)^d),
 \qquad |\eta_{i,d}|\le C N_i^{-2} e^{C d/N_i^2}.
\]
Use the same \(d_0\) or enlarge it by a fixed amount (absorbing finitely many coefficients into light). Applying its large-period log construction separately in \(u_i v_i\), and using the carry log corrections just proved, the raw charge-neutral product factors as
\[
 Z_{\rm ch}^{\rm raw}
  =R_1R_2 e^{H_1+H_2} \mathcal L_\times^{\rm raw}.
\]
Here \(\mathcal L_\times^{\rm raw}\) is analytic and uniformly bounded on a fixed polydisk \(>1\): it is the product of finite small-period charge-neutral factors, exponentials of the summed carry and large-period balanced light log corrections, and the finite reference subtractions for \(d<d_0\) at both levels. This is a germ construction of the light factor; it does not divide by the full matched physical product at possibly singular points.

Every \(R_i,H_i\) depends on \(u_i,v_i\) only via \(x_i=u_iv_i\). The separate center selection therefore acts only on \(\mathcal L_\times^{\rm raw}\). Let \(\mathcal L_\times^\circ\) be the resulting analytic light series in the six variables \(x_i,T_i,T'_i\); fixed-radius Cauchy bounds in the original variables give uniformly exponentially summable absolute coefficients there (possibly shrink radius). The charge-projected centered ratio is
\[
 Z_{\rm ch}=R_1R_2e^{H_1+H_2}(L_1L_2+D),\qquad
 D:=\mathcal L_\times^\circ-L_1L_2 .                     \tag{A}
\]
Every coefficient has support \(p_i\ge\max(a_i,b_i)\), where \(p_i\) is the \(x_i\)-degree and \(a_i,b_i\) the \(T_i,T'_i\)-degrees. Indeed prior to center selection, each numerator degree is bounded by its corresponding positive or negative clock degree (true of the local polynomial), and this additive semigroup is preserved under product, log and formal inverse of constant-one series. Therefore none of the factor constructions breaks the support. The same holds after center selection.

## 3. Exact margins (each level separately)

Setting \(T_1=1\) in the charge-neutral raw product makes every positive marker \(r_1>0\) vanish. Separate center selection then forces total negative clock degree at level 1 zero; since every period is positive and all multiplicities nonnegative, \(s_1=0\) for every primitive. Charge neutrality consequently forces \(r_2=s_2\) individually for every primitive. Thus the centered ratio specializes to the individually matched ratio at level 2 exactly, while the factor \(R_1e^{H_1}\) specializes to one. It follows that \(\mathcal L_\times^\circ|_{T_1=1}=L_2=L_1|_{T_1=1}L_2\). The same reasoning holds setting any one of \(T'_1,T_2,T'_2\) to one (positive and negative swapped as needed). Also setting \(x_i=0\) forces all markers in that level zero, so \(D\) vanishes at \(x_i=0\). In particular \(D\) has the exact four zero source margins, separately at every fixed value of both clock degrees and all other numerator indices:
\[
 D|_{T_i=1}=D|_{T'_i=1}=0,\qquad i=1,2.                  \tag{B}
\]
These identities are after the separate center projections; no analogous local one-source identity of the unbalanced carry factor is assumed.

## 4. Weighted triangular response and heavy-shell corrections

For dimension \(K\) denote by \(\Phi_K(p;a,b)\) the audited response of \(x^pT^aT'^b R_K\) to its canonical normalized weighted triangular mixed derivative. The single-dimension exact monomial calculation gives, for \(p\le B K\) in the compact clock support and \(p\ge\max(a,b)\),
- \(|\Phi_K|\le C\) if \(a+b<K\), \(|\Phi_K|\le C K\) if \(a+b=K\), and zero if \(a+b>K\);
- for \(p\le c_*K\), with fixed sufficiently small \(c_*<1/8\),
\[
 \Phi_K(p;a,b)=(K-a-b)\,W_K/K^2,\qquad W_K=\sum_m w(m/K).
\]
The kernel then is affine in \(a+b\), which is exactly annihilated by zero row/column margins. Higher \(p>B K\) cannot contribute, since reflected clocks are never below the input degree.

Let \(F_i=e^{H_i}-1\) at level \(K=N_i\), truncated at \(x_i\)-degree \(\lfloor BK\rfloor\). The audited heavy-factor shell estimates are total coefficient \(\ell^1\) norm \(O(K^{-1})\), and at any **positive** numerator-sum shell \(u+v=s>0\), absolute coefficient sum \(O(K^{-2})\). They follow from the bound on each \(\eta_{i,d}\) and selecting a positive-shell factor in every convolution term; this includes the zero-shell terms in the other factors. Define \(\Psi_K(p;a,b)=\Phi_K(p;a,b)+\Delta_K(p;a,b)\), the response to the monomial times \(R_K e^{H_i}\), i.e. convolve \(F_i\) into the input indices for \(\Delta_K\). For \(p\le c_* K\), every base monomial has \(a+b\le2p<K\), so the exceptional seam in this convolution requires a **positive** heavy shell \(u+v=K-a-b\). Ordinary responses cost \(O(K^{-1})\) by total norm, and the seam costs \(O(K)\,O(K^{-2})\). Hence
\[
 |\Delta_K(p;a,b)|\le C/K\quad(p\le c_* K).
\]
For arbitrary \(p\) within the finite degree range a crude uniform \(|\Psi_K|\le C K\) follows from the kernel bound and total \(e^{H_i}\) norm \(O(1)\).

Write \(d_{p_1,p_2,a_1,b_1,a_2,b_2}\) for the coefficients of \(D\) in (A). Its absolute total coefficient norm is uniformly bounded and its tail where either \(p_i>c_* N_i\) is exponentially small by the fixed analytic radius. Applying the product of the separately defined triangular mixed-derivative/time functionals to the carry correction \(R_1R_2 e^{H_1+H_2}D\) gives exactly
\[
 \sum d_{p_1,p_2,a_1,b_1,a_2,b_2}\,
          \Psi_{N_1}(p_1;a_1,b_1)\,
          \Psi_{N_2}(p_2;a_2,b_2).
\]
The high light tail is exponentially small even with crude \(C N_1N_2\) response bound. On the rectangle \(p_i\le c_* N_i\), expand each \(\Psi_i=\Phi_i+\Delta_i\). Every term having at least one \(\Phi_i\) cancels **exactly** by the affine formula and the corresponding level's source margins (B), with the other level's response held fixed. These margins persist because the other level's correction depends only on its own three indices and the low rectangle restriction is only on clock degrees. The sole \(\Delta_1\Delta_2\) term costs \(O((N_1N_2)^{-1})\,\|D\|_{\ell^1}=O((N_1N_2)^{-1})\). Thus the charge-neutral joint sector differs from the product of the two individually matched sector values by \(O((N_1N_2)^{-1})\). The audited matched high-band theorem gives each \(8/3+O(N_i^{-1})\), proving the stated limit.



# Extension to any fixed finite set of tower levels

# Fixed multi-level charge-neutral connected factorization

**Independently audited scoped theorem.** extension of the audited two-level actual W6 principal-charge-neutral triangular canonical sector. Let `I` be any fixed finite set of distinct nonnegative tower exponents `j_i`, `K_i=41^{j_i} N`; keep the same literal primitive monodromies with their true dimension-dependent scalar phase. This gives the all-order connected factorization of the selected *per-primitive principal-charge-neutral* represented sector, not of the full physical joint trace statistics. All constants may depend on I, the ratios, and the fixed high window.

For every nonempty subset S of I form the independent-source ratio products at its dimensions, retaining at each fixed geometric primitive gamma only marker counts r_i,s_i>=0 with

    sum_{i in S} 41^{j_i}(r_i-s_i)=0.                      (1)

Select (1) before taking the independent clock-center constant terms at all levels. This is a well-defined linear selection in the same raw primitive expansion and represented triangular preimage as in the two-level proof. At each level retain the actual monodromy amplitudes and subprincipal phases. Let J_S denote the resulting selected scalar after applying the product of the individual represented canonical triangular/time functionals. For |S|=1 this is exactly the ordinary identical-primitive matched scalar, tending 8/3. Define J_empty=1.

## 1. Uniform fixed-size factorization

The two-level proof extends verbatim with the following justification of its only new local summability point. In a nontrivial carry there exists a smallest j_i with r_i-s_i nonzero. Dividing (1) by 41^{j_i}, the sum at higher active levels is divisible by 41. Hence |r_i-s_i|>=41 and at least one other active charge is nonzero. The total count sum_i(r_i+s_i) is therefore at least 42. This holds even for nonconsecutive fixed exponents and any number of levels; individual balanced counts do not reduce that lower bound.

On a fixed sufficiently small polydisk radius>1, the same primitive marker Cauchy estimate bounds a term of total count h by C_I (c^-1 rho_gamma R_*^{2d})^h, uniformly in N, where rho_gamma=Lambda_gamma^-1/2 exp(Cd/N^2). Summing count vectors of given h costs binomial(h+2|S|-1,2|S|-1), a fixed polynomial in h. At d above a fixed threshold depending on I, the ratio c^-1 rho_gamma R_*^{2d} is exponentially small, so the carry portion and its normalized logarithm difference from the product of separate local ordinary matched factors are bounded by C_I (c^-1 rho_gamma R_*^{2d})^42 (enlarge threshold to make all logs near 1). Their sum over geometric primitives converges absolutely and uniformly on the polydisk by the inverse-stability sum <=C/d and the extra factor Lambda_gamma^-20, with R_* sufficiently close to 1 and large N. Finite small-period factors are retained unlogged/undivided, using the identical finite-factor marker estimate; this does not require absence of their zeros.

Consequently after the independent clock center selections, every subset S admits the exact formal/analytic factorization

    Z_S = (product_{i in S} R_i exp(H_i)) L_S,

with L_S uniformly bounded and analytic on a common fixed radius>1. Here R_i and H_i are the dimension-i universal and heavy factors of the two-level theorem, chosen once and the same for every S. This follows by splitting the large local matched logs into their universal/heavy terms plus analytic light differences, exactly as in the two-level construction; the finite local charge factors remain inside L_S before center selection. The center selection acts only on that raw analytic light factor, since R_i exp(H_i) is already separately balanced. Its coefficient support is p_i>=max(a_i,b_i) in all i, by the support semigroup argument of the two-level proof. Put L_empty=1. All estimates hold uniformly over the finite family of subsets.

## 2. Exact single-source removal and connected light margin

For every nonempty S and every i in S, specializing either numerator source T_i=1 or T'_i=1 in the centered product kills every marker in level i on that side. The independent center equality in that level then forces the other side to be empty as well. Condition (1) reduces exactly to the charge-neutral condition for S minus i. All other sources/clock degrees are unchanged, and the level-i R_i exp(H_i) factor specializes to 1. Thus

    L_S|_{T_i=1} = L_{S minus i} = L_S|_{T'_i=1}.          (2)

This is a statement after center selection, not a false local charge margin before CT.

For |S|>=2 define the connected light series by the usual finite set-partition sum

    D_S = sum_{pi partition of S}
            (-1)^(|pi|-1) (|pi|-1)! product_{B in pi} L_B. (3)

Each L_B is interpreted in its own independent variable set. The connected light series is uniformly analytic with the same support semigroup on a slightly smaller fixed radius. It has exact zero source margins in every level separately. Indeed, fixing a partition of S minus i into b>=1 blocks, the partitions of S reducing to it when i is removed consist of the singleton i plus those blocks, with coefficient (-1)^b b!, or i attached to one of these b blocks, each with coefficient (-1)^(b-1)(b-1)!. By (2) their specialized product is the same, and these coefficients sum to zero. This proves D_S|T_i=1=D_S|T'_i=1=0 as formal series, i.e. exact zero row and column sums for each fixed p_i and all other level indices.

## 3. Product heavy-shell estimate and connected scalar cumulant

The corresponding selected scalar set-partition cumulant is exactly

    K_S = sum_{pi partition of S}
             (-1)^(|pi|-1)(|pi|-1)! product_{B in pi} J_B

        = (tensor product_{i in S} canonical_i)
             [(product_i R_i exp(H_i)) D_S].              (4)

Equality uses only disjoint variable sets and linearity of the same represented triangular projections; no ensemble probability is needed. Write each per-level monomial weighted response as Psi_i=Phi_i+Delta_i as in the audited two-level proof, where for low light degree p_i<=c_*K_i,

    Phi_i=(K_i-a_i-b_i) W_{K_i}/K_i^2,
    |Delta_i|<=C/K_i.

The latter is the positive heavy-shell bound: exceptions from a+b=K need a strictly positive heavy numerator-sum shell, whose absolute mass is O(K_i^-2), times the O(K_i) exceptional monomial response. Otherwise total heavy mass O(K_i^-1) suffices. Uniform arbitrary p_i response is O(K_i), and p_i>BK_i cannot contribute. The high light region where any p_i>c_*K_i is exponentially small (fixed analytic radius and fixed set I); even the product of the O(K_i) response bounds preserves exponential decay.

On the low light rectangle expand the product of (Phi_i+Delta_i). Every term containing a Phi_i vanishes exactly by the i-level individual margins of D_S, because Phi_i is affine in a_i+b_i, its normalization depends only on that level, and all other responses are independent of a_i,b_i. The low rectangle restriction is solely on clock degrees and does not impair margins. Only the all-Delta term remains; its cost is at most C_I ||D_S||_1 times product_i K_i^-1. We have proved, for every fixed |S|>=2,

    |K_S| <= C_I product_{i in S} K_i^-1.                 (5)

All connected selected cumulants vanish at this inverse product rate. Finite set-partition inversion (or the same formula rearranged by induction over size S) expresses J_S as sum over partitions of products of these connected scalars, with singleton K_{i}=J_{i}. Hence J_S-product_i J_{i}=O_I(N^-2), and J_S -> (8/3)^|S|. Pair correlations at this selected charge-neutral level have O(1/(K_i K_j)) as before; connected higher orders gain all inverse dimensions.

No full physical joint cumulants, cross-dimension independence of actual traces, arbitrary phase averaging, or growing number of levels is asserted. The unselected per-primitive principal charges can still contribute macroscopically; in particular this theorem is not a solution of the native Heisenberg BGS limit.
