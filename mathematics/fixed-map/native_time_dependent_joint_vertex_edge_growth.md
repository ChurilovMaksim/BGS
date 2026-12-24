# Arbitrary time-dependent joint vertex/edge marked growth via high-contact renewal and compact finite bridges

**Stable claim:** BGS-TRACE-1199

On the original literal native traceless HS space, allow a bounded number of selected displacement vertex cosets and a bounded number of disjoint bounded-degree directed edge masks at every block date, with arbitrary time variation of graph choices, labels and complex marks. Allow every block to be any of a fixed finite set of positive native lengths with arbitrary interspersed grid center translations. There is a fixed mark radius \(R>1\) such that for every \(b>1\), uniformly all large \(N\), all lengths \(m\), and all such sequences,
\[
          \|V_{N,m}\cdots V_{N,1}\|\le C_b b^m.              \tag{A}
\]
This extends the just-audited time-dependent edge-only joint growth theorem to vertex marks, which are not compact perturbations on the escaping physical modes. We first prove a direct norm growth bound for the high-vertex factors at every date by a simple subset/renewal majorant, then use the edge theorem's first/last compact boundary-defect mechanism for the remaining low/edge defects. The native comparison uses a version of the escape lemma with bounded but nonunitary high-only base. Consequence: exact once-counted joint signed recurrence deletion for arbitrary prescribed time-dependent vertex and edge partitions (vertex colors each bounded number of actual cosets/date; edge graph degree bounded). In particular a co-moving offset label \(s=d_j-\text{prescribed drift}_j\) or \(d_j=\mu_N^j s+f_j\) can be marked at all dates even when raw displacement and arithmetic innovations are both diffuse. Scalar all-zero membership tested exactly. No union over unprescribed templates, no full BGS sign.

Inputs: independently audited uniform translated all-fixed-r affine high-input theorem (and its ordinary graph compactness), independently audited time-dependent edge joint growth \(\texttt{the corresponding preceding theorem}\), and actual forward weighted Fourier contraction \(q=e^{-0.0003}+10^{-66}<1\).

## 1. Marked factors, compact physical tails and high-only base

For each block date \(j\), let \(Q_{N,j}\) be the actual unitary adjoint propagator of an allowed fixed block length with exact inserted grid center translations. Let at most \(K_v\) vertex cosets \(S_{N,j}\) carry marks \(|\sigma_{j,s}|\le R\). Write
\[
      D_{\sigma,j}=I+\sum_{s\in S_{N,j}}(\sigma_{j,s}-1)P'_s .
\]
The traceless \(P'_s\) are orthogonal and partition identity, so \(\|D_{\sigma,j}\|\le R\). Let at most \(K_e\) disjoint directed edge graphs \(G_{j,l}\) of degree \(\le d_0\) carry marks \(|t_{j,l}|\le R\); put \(E_{j,l,N}=\sum_{(a,c)\in G_{j,l}}P'_c Q_{N,j}P'_a\). Their norm is at most \(d_0\), and their family over arbitrary translated block choices is collectively uniformly approximable by finite physical Fourier coordinate cutoffs after \(N\) large, exactly as in the audited time-dependent edge theorem: affine high-input tail and fixed-column high-output tails, block-degree Cauchy. The marked factor is
\[
    V_{N,j}=D_{\sigma,j}\big(Q_{N,j}+\sum_l(t_{j,l}-1)E_{j,l,N}\big).
\]
Choose fixed \(R>1\) with \(R^2 q<1\), e.g. \(R=1.0001\) (radius squared times \(e^{-0.0003}+10^{-66}<1\)). More simultaneous families later use smaller radius.

For the common physical centered Weyl embedding into \(H=\ell^2(\mathbb Z^2\setminus\{0\})\), fix a cutoff \(F_A\) onto all nonzero \(|u|\le A\). Vertex projections commute with this coordinate cutoff; let \(P'_{s,H}=P'_s(I-F_A)\) and \(P'_{s,L}=P'_s F_A\). Define high-only marked factors
\[
    U_{N,j}^{H}=(I+D^H_{N,j})Q_{N,j},\qquad
    D^H_{N,j}=\sum_{s\in S_{N,j}}(\sigma_{j,s}-1)P'_{s,H}.
\]
Let \(E^H_{N,j}=\sum_{s\in S_{N,j}}P'_{s,H}\) be the projection onto those high selected cosets. Then \(D^H=E^H D^H E^H\), \(\|D^H\|\le R+1=:c\) by disjointness. High-only factors differ from unmarked \(Q\) by high-vertex marks, **without** any edge marks at this step.

### Uniform arbitrary-sequence high-only growth, with cutoff chosen after the target radius

For any desired \(b_0>1\), choose first a fixed integer \(H_0\) so large that
\[
       c\sum_{h>H_0} b_0^{-h}<1/4.
\]
For \(1\le h\le H_0\) the bare quantum block concatenation \(Q_{N,i+h}\cdots Q_{N,i+1}\) is exactly a translated native fixed-power product with total number of steps bounded by \(r_{\max}H_0\), translations still arbitrary grid. By the audited uniform high-input affine theorem, for **any** two high vertex unions \(E^H_{N,i+h},E^H_{N,i}\) (each at most \(K_v\) affine cosets), their intervening compression satisfies
\[
 \lim_{A\to\infty}\limsup_{N\to\infty}
    \sup_{i,h,\text{all choices}}\|E^H_{N,i+h}Q_{N,i+h}\cdots Q_{N,i+1}E^H_{N,i}\|=0
       \qquad (1\le h\le H_0).
\]
Indeed it is a block matrix with finitely many affine blocks, each high-input restricted to \(|u|>A\); the uniform high-input theorem plus block Schur gives at most \(K_v\) times max block. Its uniform two-stage limit follows from the sequential formulation (if it failed, choose \(A\to\infty,N\to\infty\) and offending translated blocks). For large gaps \(h>H_0\) use the unitarity bound one. Choose \(\delta>0\) with \(c\delta\sum_{h=1}^{H_0} b_0^{-h}<1/4\), then choose one fixed cutoff \(A\) sufficiently large and \(N\) sufficiently large giving the short-gap bound \(\delta\). Set \(a_h=\delta\) for \(h\le H_0\), \(a_h=1\) otherwise; thus \(c\sum_{h\ge1} b_0^{-h} a_h<1/2\).

Expand \(U^H_{N,m}\cdots U^H_{N,1}\) into its exact distributive words, each date either an unmarked \(Q_{N,j}\) or \(D^H_{N,j}Q_{N,j}\). A word with defect indices \(1\le i_1<\cdots<i_p\le m\) has norm at most
\[
        c^p\prod_{\ell=1}^{p-1} a_{i_{\ell+1}-i_\ell}.
\]
Indeed insert the support projections of every \(D^H\); the between-defect propagator is unmarked actual translated product, and the surrounding first/last unmarked factors have norm one. Each internal gap includes the unmarked factor at the next defect's date, so the gap length is at least one. There is no summation over all selected cosets in a word after using the union block bound, and \(c\) is paid once per defect. Hence
\[
\begin{split}
 b_0^{-m}\|U^H_{N,m}\cdots U^H_{N,1}\|
 &\le 1+
    \sum_{p\ge1}\sum_{i_1<\cdots<i_p\le m}
           b_0^{-m}c^p\prod_{\ell=1}^{p-1} a_{i_{\ell+1}-i_\ell}\\
 &\le 1+c\sum_{i_1\ge1}b_0^{-i_1}
            \sum_{p\ge1}\left(c\sum_{h\ge1} b_0^{-h}a_h\right)^{p-1}\\
 &\le 1+\frac{2c}{b_0-1}=:C_0.                               \tag{1}
\end{split}
\]
The second inequality uses \(m\ge i_p=i_1+\sum h\) and enlarges the sum to all positive gaps; the all-unmarked term bound one is harmless. This is a direct renewal majorant for arbitrary time variation of the high-vertex selections and translations. It gives \(\|U^H_{N,m}\cdots U^H_{N,1}\|\le C_0 b_0^m\), uniformly. The cutoff \(A\) is fixed before taking \(N\) large, and depends on \(b_0,K_v,r_{\max}\); there is no circular dependence on a later compact low cutoff. This bound applies to every consecutive subsequence of dates and also to their ordinary adjoint reversed products.

## 2. Remaining low/edge perturbations are collectively compact

For this fixed high cutoff \(A\), write exactly
\[
    V_{N,j}=U^H_{N,j}+C_{N,j},\qquad
    C_{N,j}=\sum_s(\sigma_{j,s}-1)P'_{s,L}Q_{N,j}
                 +D_{\sigma,j}\sum_l(t_{j,l}-1)E_{j,l,N}.      \tag{2}
\]
These defects have a uniform ordinary norm bound. Their family is collectively finite-cutoff approximable as \(N\) large. For low vertex term output lies in \(F_A\), and high input tail vanishes uniformly by strong-adjoint fixed-column convergence for the translated block propagator: \(\|F_A Q(I-F_{A'})\|=\|(I-F_{A'})Q^*F_A\|\) is small for large \(A'\), uniformly large \(N\) by compactness of translation parameters and adjoint strong convergence on finitely many inputs. Marks and low projections diagonal, bounded and supported in \(F_A\). For edge term the already established edge mask approximation remains valid after multiplication by \(D_{\sigma,j}\), since this diagonal matrix commutes with all physical Fourier cutoffs and has norm \(\le R\). Consequently for every \(\delta'>0\) there is a further fixed cutoff \(F\ge F_A\) such that all large \(N\) and all choices obey
\[
            \|C_{N,j}-F C_{N,j} F\|\le\delta'.                 \tag{3}
\]
The further cutoff may depend on all the previously chosen parameters; it does not change the high-only cutoff or (1).

Along any sequence of fixed finite block length \(k\) as \(N\to\infty\), pass to simultaneous subsequences of all translations, marks, graph mask coefficients, and selected vertex cosets. As usual each selected coset either has one fixed nonzero integer physical Fourier label or its minimum centered norm escapes; labels of its remaining coset part escape. The traceless zero coset is purely escaping. Thus \(D_{\sigma,j}\) and \(D^H_{N,j}\), zero extended with the increasing ambient finite identities as appropriate, strongly and adjoint-strongly converge to diagonal classical masks at the fixed bounded labels (for \(D^H\), only the labels outside \(F_A\)). Bare \(Q_{N,j}\) and adjoints converge strongly to classical ordinary unitaries from translated \(F\). The compact physical edges converge in ordinary norm after extraction, and multiplying them by strongly convergent \(D_{\sigma,j}\) preserves compact-norm convergence. The low vertex term converges compactly in norm by finite output and adjoint-strong convergence. This gives
\[
         U^H_{N,j}\longrightarrow U_j^H,\quad
         (U^H_{N,j})^*\longrightarrow (U_j^H)^* \quad\text{strongly},
         \qquad C_{N,j}\longrightarrow C_j \quad\text{in compact norm}.
\]
Every consecutive subproduct of the extracted classical \(U^H_j\) inherits the bound (1) by strong limit, and the same holds on adjoints/reversal. Formula (3) holds equally for the limiting compact defects. No need to claim uniform ordinary compactness of **all** vertex masks without the low cutoff; only \(C_j\) is compact.

## 3. Classical weighted middle with high-only ordinary base

Take the ordinary adjoint factors in reverse product order for the growth proof (arbitrary sequences remain arbitrary). Let \(L_j=V_j^*\) on ordinary \(H\); on the anisotropic weighted physical Fourier space \(W=\ell^1_w\) it is the forward translated physical Koopman coefficient multiplied by the corresponding edge mark (at most one) and corresponding vertex column mark (at most one). By disjointness and the prior weighted actual contraction for each translated block (\(\|T_j\|_w\le q^r\le q\)), the column absolute sum gives
\[
                 \|L_j\|_w\le R^2q=:q'<1.                  \tag{4}
\]
The coefficients define the same operator on \(H\cap W\), by simultaneous finite coordinate truncations and boundedness in the respective norms. There is no global embedding between spaces.

In this adjoint product order write \(L_j=\widetilde U_j^H+\widetilde C_j\) with high-only consecutive products bounded by \(C_0 b_0^\ell\) and compact low/edge defects admitting (3). Let \(B_j=F\widetilde C_j F\), \(E_j=\widetilde C_j-B_j\), \(\widetilde T'_j=\widetilde U_j^H+E_j\). Uniform finite bridge norms \(\|B_j\|_{H\to W},\|B_j\|_{W\to H},\|B_j\|_H\le M_F\) follow from fixed finite coordinates. By expanding the products of \(\widetilde T'\) at \(p\) error dates, each term has at most \(p+1\) high-only unperturbed segments and costs \(\le C_0^{p+1}b_0^{\ell-p}(\delta')^p\). Summing binomially gives
\[
     \|\widetilde T'_{j+\ell-1}\cdots\widetilde T'_j\|_H
                   \le C_0(b_0+C_0\delta')^\ell = C_0 b_1^\ell. \tag{5}
\]
Empty segments fit since \(C_0\ge1\). Thus choose \(\delta'\) small enough that \(b_1\) remains below a chosen \(b_2>b_0\) (fixed). This uses only ordinary growth of the high-only base, not a false one-step norm bound near one.

Apply the exact first/last finite-defect expansion of the audited time-dependent edge theorem, now around \(\widetilde T'\). The no-\(B\) term is bounded \(C_0 b_1^k\); the single-\(B_i\) term bounded \(C_0^2 b_1^{k-1} M_F\). For distinct first/last indices \(i<l\) the entire interior product is the full \(L_{l-1}\cdots L_{i+1}\), with weighted contraction \((q')^{l-i-1}\). Bridge \(B_i:H\to W\), \(B_l:W\to H\) uses only finite support and actual common vector consistency. The surrounding \(\widetilde T'\) segments cost \(C_0^2 b_1^{k-(l-i+1)}\). Therefore
\[
\begin{split}
 \|L_k\cdots L_1\|_H
 &\le C_0 b_1^k + k C_0^2 M_F b_1^{k-1}
       + C_0^2 M_F^2
           \sum_{i<l} b_1^{k-(l-i+1)}(q')^{l-i-1}\\
 &\le C_F(k+1)b_1^k .                                       \tag{6}
\end{split}
\]
All constants uniform over finite simultaneous subsequence limits, because high-only subproduct bound transferred from (1), the compact cutoff (3) fixed uniformly, and weighted contraction fixed. The exact distributive-word grouping is first and last finite bridges, so the interior includes every mark, not an unmeasured product replacing them.

## 4. Native comparison and joint growth

For target \(b>1\), choose \(1<b_0<b_1<b_2<b\) as allowed by the preceding choices (take \(b_1=b_0+C_0\delta'\) inside interval). Choose a sufficiently large but fixed \(k\) that both \(C_0 b_0^k\) and \(C_F(k+1)b_1^k\) are \(\le b_2^k\). These quantities depend on \(b\) and fixed graph/lag bounds, not \(N\). Suppose some native \(k\)-block violates norm \(\le b^k\) along \(N\to\infty\). Extract at its \(k\) dates as in §2. Its unmarked-high-only base product converges strongly with adjoints to the classical high-only product, with native norm at most \(C_0 b_0^k\). Its full marked product minus that high-only product converges in compact norm to the analogous classical difference: expand the fixed \(k\) product from (2), every difference word has one compact-norm-converging factor \(C_{N,j}\), all surrounding factors bounded strongly with adjoints. Finite-rank approximation of that compact factor proves norm convergence termwise.

Use the escape lemma of the time-dependent edge theorem with a bounded rather than unitary base: if \(A_N,A_N^*\to A,A^*\) strongly, \(\|A_N\|\le B\), and \(K_N\to K\) in norm compact, then
\[
      \limsup_N\|A_N+K_N\|\le\max(B,\|A+K\|).
\]
Indeed unit almost-maximizers \(f_N\) have weak subsequence limit \(f\), \(g_N=f_N-f\) weak0 with \(\|g_N\|^2\to1-\|f\|^2\), compact \(K_N g_N\to0\), \(A_N g_N\) weak0 by adjoint strong, and \((A_N+K_N)f\to(A+K)f\) in norm. Squared limsup bounded by \(\|(A+K)f\|^2+B^2(1-\|f\|^2)\). Zero extensions cause no issue. Apply with \(B=C_0 b_0^k\), use (6) for classical full block (adjoint reversed order has same norm). The exceptional limsup is \(\le b_2^k<b^k\), contradiction. Thus for every sufficiently large \(N\) every permissible \(k\)-block has norm \(\le b^k\). Split arbitrary \(m\) into these blocks and a bounded-length remainder (the single-date ordinary norms of full marks are uniformly bounded by \(R(1+K_e(R+1)d_0)\)). This gives (A).

All fixed-cutoff choices used here proceed in order: choose \(b_0\) and high-contact gap cutoff \(H_0\), then high physical cutoff \(A\); obtain (1) with explicit \(C_0\); then choose compact-tail tolerance \(\delta'\) and larger finite bridge \(F\); finally choose fixed \(k\). Thus no circular dependence between a growing finite-coordinate norm-equivalence constant and high-block approximation. No approximation of \(Q_N\) or \(V_N\) at growing physical time.

## 5. Exact moving vertex/edge recurrence union and scope

At each date of the original actual \(Q_N\) path pair expansion (unit length, no inserted translations if considering the original unmarked statistic), prescribe independently:
* a partition of displacement vertices into bounded-size sets (singletons in particular), possibly different labels/order at each date;
* a partition of directed displacement edges into bounded-degree graphs, possibly different labels/graphs at each date.
Labels may be identified arbitrarily across dates; each family needs at most \(mN\) or \(mN^2\) nonempty labels. For a fixed selection of at most \(K_v,K_e\) labels, mark occurrences by a common variable per label using the date-specific vertex/edge factors \(V_{N,j}\). Every selected vertex label comprises a bounded number of cosets/date, so the previous proof still uses a fixed total bound on marked cosets. The product trace in original state-unit space is exactly the full cyclic rooted pair count polynomial (each destination vertex gets its one specified date mark, all directed edges get their respective marks including closing edge). No stationarity of labels is needed; cyclic root is prescribed. On scalar channel every factor acts by its actual all-zero displacement date's marks, so centered trace removes exactly that monomial. There is no assertion that the scalar necessarily satisfies any selected frequency event.

For fixed \(\epsilon>0\) choose each threshold \(h=\lceil\epsilon m\rceil\). The actual full trace polynomial on circles \(|t|=|\sigma|=R\) has centered modulus \(\le C_b N^2 b^m\) by (A). With \(b=R^{\epsilon/2}\), multivariate Cauchy and at most \((m+1)^{K_v+K_e}\) exact count vectors for any nonempty mixed intersection give centered signed subtotal \(O(e^{-c_\epsilon N})\) uniformly \(m\asymp N\). Each family partitions its dates, hence at most \(\lfloor1/\epsilon\rfloor\) labels per family can be frequent. Inclusion-exclusion over both label families stops at this fixed degree, polynomially many candidates for \(m\asymp N\); therefore the true once-counted union has exponentially small centered signed subtotal and full scalar equal to 1 precisely if the actual all-zero displacement word belongs to the prescribed event union, else 0. If it does belong, its actual equal-root subtotal may be subtracted as before. This includes any preassigned family of moving affine vertex templates \(d_j=\mu_N^j s+f_j\) (or arbitrary singleton permutation by date), together with time-dependent bounded-degree edge innovation partitions, where \(s\) is a single fixed label used in the recurrence count. Such paths may be diffuse in raw displacement and raw arithmetic innovations. It does not allow choosing templates after inspecting individual path amplitudes or summing an uncontrolled family of all possible templates.

With finitely many simultaneous vertex/edge partitions (disjointness only within each family), choose a smaller fixed radius with \(R^{L_v+L_e}q<1\); the total vertex mark at each coset is the product of its at most \(L_v\) marks, and the edge factor's compact perturbation is a finite linear combination of bounded-degree intersection-graph masks by distributing the mark products, as in the time-dependent edge theorem. Same high-only expansion uses bound \(c=R^{L_v}+1\); same proof applies. Fixed \(\epsilon\), fixed number of families, arbitrary time variation. No assertion for arbitrary temporal alignments, shrinking threshold at a rate, all overlapping higher-lag low innovations, or the full canonical BGS value.
