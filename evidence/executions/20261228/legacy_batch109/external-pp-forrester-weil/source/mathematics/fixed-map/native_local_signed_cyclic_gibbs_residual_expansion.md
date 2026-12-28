# Local signed cyclic Gibbs residual expansion preserving logarithmic-gap cancellations

**Registry:** BGS-TRACE-1501.

## Local signed cyclic Gibbs expansion through residual runs {#bgs-1501-local-gibbs-local-signed-cyclic-gibbs-expansion-through-residual-runs}

This is an exact transfer-probability tool for a mixing finite symbolic coding with a real Hölder pressure-normalized potential. In particular it applies to the actual pressure-zero area coding of the native map. Unlike an atomwise relative-product approximation with one global $O(k e^{-cg})$ error, it retains local signed cancellations when the number of mark blocks grows and the free gaps are only logarithmic. The new tool alone does not settle geometric once-counting or bad-source masks for short-track physical relinkings.

#### 1. Word-gap operators {#bgs-1501-local-gibbs-word-gap-operators}

Let $f$ be the normalized future Hölder potential, with transfer operator $\mathcal L1=1$, $\mathcal L^*\nu=\nu$. On the fixed Hölder Banach space $\mathcal H$ for the primitive one-sided finite shift assume its usual spectral estimate $$\|\mathcal L^g-\mathbf1\otimes\nu\|_{\mathcal H\to\mathcal H}
                                  \le C q_0^g,\qquad 0<q_0<1 .$$ This is the standard pressure-normalized mixing spectral gap used in the relative cyclic block lemma. Let $h_i$ be the indicator of any admissible word of length $u_i$, for $1\le i\le k$, $k\ge2$. These mark words occupy disjoint intervals of a cyclic period $m=\sum_i(u_i+g_i)$, with $g_i\ge g_*$ free symbols after each word. Use $g_*$ larger than a fixed sufficiently large constant. All admissible word probabilities $\nu(h_i)>0$.

For every word and any $v\in\mathcal H$ the relative word norm satisfies $$\|\mathcal L^{u_i}(h_i v)\|_{\mathcal H}
                                      \le C\nu(h_i)\|v\|_{\mathcal H}.$$ Indeed on allowable tails the function is $e^{S_{u_i}f(w_i x)}v(w_i x)$, and it vanishes on the disallowed one-symbol tail cylinders. Geometric potential distortion after the prefixed word is uniformly bounded in the chosen Hölder norm relative to its positive word mass, while the word-prefix operation contracts distances and hence bounds the $v$-factor by its norm. The allowable tail cylinders have uniformly positive combined measure. This proves the claimed relative bound, including across the admissibility boundary, with no inverse word-mass loss.

Define normalized word-gap operators $$B_i v=\frac{\mathcal L^{u_i+g_i}(h_i v)}{\nu(h_i)}
       =\mathbf1\,\ell_i(v)+E_i v,\qquad
 \ell_i(v)=\frac{\nu(h_i v)}{\nu(h_i)} .$$ Here $\ell_i(\mathbf1)=1$, $\|\ell_i\|\le1$, $\nu E_i=0$, and $$\|E_i\|\le e_i=Cq_0^{g_i}.          \tag{1}$$ All $B_i$ are positive. Take $g_*$ so that the various fixed constants times $e_i$ below are smaller than, say, $1/4$. Let $T=B_k\cdots B_1$.

#### 2. Cyclic eigenline and finite-rank residual comparison {#bgs-1501-local-gibbs-cyclic-eigenline-and-finite-rank-residual-comparison}

On the closed ball $\nu(v)=1,\ \|v-\mathbf1\|_{\mathcal H}\le1/4$ of real functions, $v\ge3/4$ and the normalized positive map is $$\frac{B_i v}{\nu(B_i v)}
          =\mathbf1+\frac{E_i v}{\ell_i(v)} .$$ It maps the ball into itself and is Lipschitz with constant $C e_i$, because the denominators are bounded between $3/4$ and $5/4$ and $\|\ell_i\|\le1$. Thus the cyclic composition has a unique positive normalized fixed vector $v_0$, and uniquely determined successive normalized vectors $v_i$, with $v_k=v_0$ and $$B_i v_{i-1}=\lambda_i v_i,\qquad
       \lambda_i=\ell_i(v_{i-1}),\qquad
       \|v_i-\mathbf1\|\le C e_i .$$ In particular $\lambda_i=1+O(e_{i-1})$, with cyclic indexing, and $\Lambda=\prod_i\lambda_i=\exp O(\sum_i e_i)$ is positive.

There is also a compatible cyclic dual family $\varphi_i$, positive functionals with $\varphi_i(v_i)=1$ and $\varphi_k=\varphi_0$, satisfying $\varphi_i B_i=\lambda_i\varphi_{i-1}$. Indeed run the positive backwards maps $\varphi_i\mapsto\varphi_i B_i/\lambda_i$ on their affine normalized positive dual spaces. Their norms are uniformly bounded by $2$ by positivity and $v_i\ge3/4$. For a difference $\psi(v_i)=0$, one has $|\psi(\mathbf1)|\le C e_i\|\psi\|$. Thus (1) gives contraction with constant $C e_i$ on that affine space. The cyclic composition contracts a nonempty complete closed normalized positive set to the unique dual family. This argument works on the real space and then complexifies.

Put $P_i=v_i\otimes\varphi_i$, and $$B_i=\lambda_i v_i\otimes\varphi_{i-1}+R_i,\qquad
       R_i=(I-P_i)B_i .$$ Then $R_i v_{i-1}=0,\ \varphi_i R_i=0$, and $$\|R_i\|\le C e_i,\qquad
        R_i-E_i=(I-P_i)\mathbf1\otimes\ell_i-P_i E_i .        \tag{2}$$ Indeed $|\varphi_i(\mathbf1)-1|\le C e_i$, hence $\|(I-P_i)\mathbf1\|\le C e_i$. The right side in (2) is the sum of two explicit rank-one operators whose products of vector and functional norms together are $O(e_i)$. No trace on all bounded operators is invoked.

The annihilations give $$T=\Lambda P_0+R_k\cdots R_1.$$ Independently, expand $T$ into choices of $\mathbf1\otimes\ell_i$ or $E_i$ at each index, and write $G$ for the sum except the term with every choice $E_i$. Each term of $G$ is finite rank (in fact at most one), so its ordinary finite-rank trace is well-defined. Since $$G=\Lambda P_0+\bigl(R_k\cdots R_1-E_k\cdots E_1\bigr),$$ telescoping the product difference and using the explicit rank-one decomposition in (2) yields $$\operatorname{tr}G
                      =\Lambda+O(k C^k\prod_i e_i).            \tag{3}$$ For each telescoping summand the trace of the rank-one product is at most the product of its vector/functional norms, with the other operators contributing their norms. This proves (3) without a dimension factor or an assertion that $R_k\cdots R_1$ itself is trace class.

The finite-rank trace expansion has an exact local form. If $S\subsetneq\{1,\dots,k\}$ is the set of residual choices, decompose it into maximal consecutive residual runs in cyclic order. A run $i,i+1,\dots,i+r-1$, with following rank-one index $i+r$, contributes the scalar $$\ell_{i+r}(E_{i+r-1}\cdots E_i\,\mathbf1).$$ For an empty run this is one. The term's trace $c_S$ is the product of these scalars over its nonempty runs. Consequently $$|c_S|\le\prod_{i\in S}e_i,\qquad
       c_S \text{ depends only on the words at }
       D(S)=S\cup\{i+1:\ i\in S\}\quad(\bmod k).
                                                               \tag{4}$$ One may use the smaller set including only terminal next words; the displayed set suffices, with $|D(S)|\le2|S|$. This is an exact algebraic locality statement, not an independence approximation.

#### 3. Periodic joint atom precision with no single-gap global error {#bgs-1501-local-gibbs-periodic-joint-atom-precision-with-no-single-gap-global-error}

Let the normalized genuinely periodic atom be $$Z(h_1,\ldots,h_k)
    =\frac{\sum_{\sigma^m z=z}e^{S_m f(z)}
                \prod_i h_i(\sigma^{a_i}z)}
           {\prod_i\nu(h_i)},
 \quad a_1=0,\quad a_i=\sum_{j<i}(u_j+g_j).$$ Then uniformly in every chosen word and length, $$Z=\Lambda\bigl(1+O(e^{-c k g_*})\bigr).
                                                               \tag{5}$$ Here is a periodic closing proof of this stronger estimate. Take $t=\lfloor k/2\rfloor\ge1$ and a prefix length $j$ ending in the middle of the free gap after word $t$, namely $j=\sum_{i<t}(u_i+g_i)+u_t+\lfloor g_t/2\rfloor$. This is at least $c k g_*$. For each admissible length-$j$ prefix $w$, choose a compatible representative future $z_w\in[w]$. Normalize the entire monodromy by its exact positive cyclic eigenline: $$\overline T v=\frac{T(v_0 v)}{\Lambda v_0},\qquad
      \overline T\mathbf1=\mathbf1 .$$ Then $$\sum_w [\overline T 1_{[w]}](z_w)
                  =\frac{Z}{\Lambda}(1+O(\theta^j)),           \tag{6}$$ where $0<\theta<1$ is the symbolic variation rate, adjusted if needed. To check this, each allowed predecessor of $z_w$ in the indicated summand has $w$ as its own first $j$ symbols. Its first $m$ symbols close to a legal periodic word, because the terminal future's first symbol is also the initial one. Conversely each rooted periodic word satisfying all marks produces exactly one predecessor with its own prefix $w$. The actual predecessor and its periodic closure share $m+j$ symbols: their $m$-step potential sums differ by $O(\theta^j)$ by geometric distortion, independently of $m$. The normalization ratio $v_0(\text{predecessor})/v_0(z_w)$ differs from one by $O(\theta^j)$ too, since these two futures share their $j$-prefix and $v_0$ has bounded Hölder norm and fixed positive lower bound. Word constraints are exact, and all weights positive, proving (6).

For a prefix $w$ incompatible with any earlier prescribed mark the summand vanishes. Otherwise the transfer through its first $j$ symbols is simply $\mathcal L^j(1_{[w]}v_0)/\prod_{i\le t}\nu(h_i)$, since the first $t$ marks are determined by this prefix. Its positive mass is comparable to $\nu[w]/\prod_{i\le t}\nu(h_i)$; its Hölder norm is bounded by the same quantity times a fixed constant by the one-word norm estimate. Propagate through the unused half of the free gap $g_t$. After normalizing its $\nu$-mass the resulting function is $\mathbf1+O_{\mathcal H}(q_0^{g_t-\lfloor g_t/2\rfloor})$, which is close as well to the unconstrained cyclic vector $v_t=\mathbf1+O_{\mathcal H}(e_t)$. Under each subsequent normalized word-gap map $B_{t+1},\dots,B_k$ this difference contracts by the factor $C e_i$. The final normalized prefix vector therefore differs from $v_0$ by at most $$C q_0^{g_t-\lfloor g_t/2\rfloor}
                          \prod_{i=t+1}^k(Ce_i)
                  \le e^{-c'k g_*}.$$ Thus for each prefix, including the zero cases, $$[\overline T1_{[w]}](z)
       =a_w(1+O(e^{-c' k g_*}))\quad\text{uniformly in }z,
     \qquad
   a_w=\nu(T(v_0 1_{[w]}))/\Lambda\ge0 .$$ The prefix masses sum to one exactly, since $Tv_0=\Lambda v_0$ and $\nu(v_0)=1$. Evaluating at the respective terminal futures and summing loses no factor for the number of prefixes, proving (5) by (6). In particular the closing error is exponentially small in the number of blocks times their minimum separating gap, rather than only in a single gap. This proof uses genuine periodic words throughout.

Combining (3)--(5), and absorbing $\Lambda=\exp O(\sum e_i)$ and fixed constants in the exponentially small errors, gives the local periodic atom identity $$Z(h_1,\ldots,h_k)=
               \sum_{S\subsetneq\{1,\ldots,k\}}c_S(h)
                         +O(e^{-c_1 k g_*}),                 \tag{7}$$ uniformly over all word choices, with $c_\varnothing=1$ and the bounds (4). The error bound is relative to the product word masses in the unnormalized atom.

#### 4. A signed grouped-observable consequence {#bgs-1501-local-gibbs-a-signed-grouped-observable-consequence}

Fix the word lengths and free gaps, and let every mark word vary over all admissible words of its length. Partition the mark indices into disjoint nonempty groups $C$, and let $H_C$ be any complex-valued function of the words at those indices. Set $$a_C=\mathbb E_{\rm ind}|H_C|,\qquad
 b_C=|\mathbb E_{\rm ind}H_C|,$$ where the independent word laws are their respective true positive stationary word masses $\nu[h_i]$. Let $Z_H$ be the unnormalized pressure-weighted physical symbolic periodic sum of the product $\prod_C H_C$ at the $k$ prescribed marks (with no independent averaging of the periodic words). Summing (7) atomwise gives $$|Z_H|\le
  \sum_{S\subsetneq[k]}\left(\prod_{i\in S}e_i\right)
       \prod_{C\cap D(S)=\varnothing} b_C
       \prod_{C\cap D(S)\ne\varnothing} a_C
     +C e^{-c_1 k g_*}\prod_C a_C .                            \tag{8}$$ Indeed each local run factor depends only on its touched words; every untouched group's signed average factors exactly, while the touched groups are taken in absolute value against their independent positive word laws. This is a local cancellation estimate, not the application of a total variation bound to a growing signed product.

For example, suppose $0<a_C<\infty$, $b_C/a_C\le\rho_C\le1$, and for some fixed $D>0$ all $\rho_C\ge N^{-D}$ (one may choose a deliberately weaker lower floor for the comparison upper bounds). Each residual mark touches at most two groups and hence costs at most $N^{2D}$ times its small $e_i$. Therefore $$|Z_H|\le \left(\prod_C a_C\rho_C\right)
                       \prod_{i=1}^k(1+e_i N^{2D})
              +C e^{-c_1 k g_*}\prod_C a_C .                   \tag{9}$$ Zero-mass groups have trivial zero contribution by positivity. If $g_*\ge C_D\log N$ for a sufficiently large fixed $C_D$, then the product factor can be made $1+o(1)$ uniformly for $k\le O(N)$, and the last error is negligible compared with $\prod_C a_C\rho_C$, since there are at most $k$ groups. Thus local signed cycle gains of fixed-power magnitude survive a logarithmic separation of a growing number of marks. More generally (8) keeps the actual touched-group losses explicitly rather than using a common floor.

For the pressure-zero finite symbolic coding of the original classical map, the stationary word law here is the true Gibbs-area law and the spectral gap/word bound are the same inputs as the established relative cyclic block estimate. Applying (8) to actual physical orbit sums still requires control of coding boundary, cylinder approximation, geometric aperture and multiplicity conditions at the required absolute scales. In particular the present result removes the globally accumulated signed periodic-law error, but does not itself control bad-source exclusions for many short tracks, nor the complete canonical weighted trace. It may be combined with a separately verified geometric construction without introducing an independent-orbit assumption.
