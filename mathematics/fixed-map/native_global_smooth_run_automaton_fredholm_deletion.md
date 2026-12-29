# Global smooth-run automaton: exact Fredholm factorization and Planck-disk deletion

Use the original literal physical map $F$, fixed $\tau=10^{-80}$, zero characteristic, $N=41^n$, and the unchanged original TRACE-765 corrected prequantum transfer $E_N$ and its unchanged corrected rooted periodic weight $\beta_{m,x}(N)$. This result uses the actual lifted long-mark power estimate just proved in native_original_corrected_w6_smooth_log_run_signed_deletion.md, not the separate implicit W6 graph scalar. It upgrades a **single anchored smooth run** (or a fixed number of marked blocks) to deletion of the union of **all cyclic smooth runs**, through an exact Fredholm automaton. No inclusion-exclusion estimate over exponentially many words or unrelated orbit sources is needed.

Take a fixed finite collection $K\ge1$ of mutually disjoint, sufficiently local fixed-point apertures $0\le\chi_i\le1$ with the fixed Gevrey plateau construction of the long-run theorem, $1\le i\le K$. In particular one may take both protected $p,q$ in disjoint chart neighborhoods. Each aperture satisfies the corresponding actual chronological quantum aperture theorem and original lifted-mark theorem. For one aperture disjointness is automatic; for several, this assumption ensures $\sum_i\chi_i\le1$. Use the exact finite Fourier truncations $\chi_{i,N}$ at $|d|_\infty\le N^2$ of that theorem, so every sup truncation error is $O(e^{-cN^{9/5}})$. Let $\mathcal M_i$ be multiplication by this finite smooth symbol on the unchanged lift, identity on its contracting fibre, and put
$$
  E=E_N,\qquad T_i=\mathcal M_i E,\qquad F_0=E-\sum_{i=1}^K T_i .
$$
These are actual trace-class operators on the original packet space, with uniformly bounded operator norms and trace norms $O(N)$ for fixed $K$. Equivalent adapted Hilbert norms used in the long-run proof are uniform in dimension. The symbol $F_0$ denotes the zero-color step, not the classical map $F$.

For integers $r_i\ge2$ define the finite state set
$\mathsf S=\{0\}\cup\{(i,j):1\le i\le K,\ 1\le j<r_i\}$. On the direct sum of one copy of the packet space for each state define the bounded trace-class block operator $\mathsf A$ by the following transitions:
* from every state to 0, the zero-color step $F_0$;
* from any state outside color $i$ to $(i,1)$, the step $T_i$;
* from $(i,j)$ to $(i,j+1)$ for $j<r_i-1$, the step $T_i$;
* no transition for a further color $i$ at $(i,r_i-1)$.

This is a finite enlarged auxiliary transfer of the original lift; the physical Floquet matrix is not replaced by a Markov dynamics.

## 1. Exact noncommutative determinant identity

Write $\det$ for the trace-class Fredholm determinant. For every fixed $N,r_i$ let
$$
 D_i(z)=(I-zT_i)(zT_i)^{r_i}(I-(zT_i)^{r_i})^{-1}.
$$
As an analytic germ (and on every common invertibility domain),
$$
\boxed{\quad
 \det(I-z\mathsf A)=
 \prod_i\frac{\det(I-(zT_i)^{r_i})}{\det(I-zT_i)}
 \det\left(I-zE+\sum_iD_i(z)\right).
 \quad}                                                         \tag{1}
$$
For $K=1$ this is equivalently the entire identity
$$
 \det(I-z\mathsf A)\det(I-zT_1)
                  =\det(I-zE+z^{r_1+1}F_0 T_1^{r_1}).            \tag{2}
$$
The perturbation order is $F_0 T_1^{r_1}$, not a commuting substitution.

For proof, let $J$ be just the same-color subdiagonal increment part of $\mathsf A$ on the extended space; it is nilpotent. Write $V$ for the sum of all state coordinates, $V_i$ for the sum over color-$i$ coordinates, $U_i$ for the embedding of $T_i$ into state $(i,1)$, and $U_0$ for the embedding of $F_0$ into state 0. Put $U=U_0+\sum_iU_i$. Then exactly
$$
 \mathsf A=J-\sum_iU_i V_i+UV.
$$
Let $U_i'=(I-zJ)^{-1}U_i$, $U'=(I-zJ)^{-1}U$, $L=I+\sum_i z U_i' V_i$. The factorization
$$
 I-z\mathsf A=(I-zJ)L\left(I-z L^{-1}U'V\right)
$$
holds near zero. The first determinant is one by nilpotency. Distinct color blocks in $L$ act on disjoint summands, and by the Fredholm Sylvester identity
$$
 \det L=\prod_i\det(I+B_i),\qquad B_i=zV_iU_i'=\sum_{j=1}^{r_i-1}(zT_i)^j.
$$
All $U_i,U_0,J,\mathsf A$ are trace class (finite block arrays of trace-class operators), all coordinate sums are bounded, and the nilpotent resolvent is a finite polynomial; thus these Fredholm products and Sylvester identities are legitimate. One can equivalently project every step simultaneously to finite rank, use finite-matrix elimination and pass in trace norm at fixed $N,r_i$. No finite-rank approximation uniform in $N$ is needed.

The remaining determinant is $\det(I-z V L^{-1}U')$. The zero-state contribution is $zF_0$. For color $i$, Sylvester/Woodbury in the same fixed block gives $zV_iL^{-1}U_i'=(I+B_i)^{-1}B_i$. Since $I+B_i=(I-(zT_i)^{r_i})(I-zT_i)^{-1}$, this last expression is
$$
              (I+B_i)^{-1}B_i=zT_i-D_i(z).
$$
Only polynomials in the *same* $T_i$ are commuted here. Summing yields the effective perturbation in (1). For one color, multiply its last matrix factor on the right by $I-(zT_1)^{r_1}$; the product is $I-zE+zF_0(zT_1)^{r_1}$, exactly (2).

## 2. Arbitrary-power Planck-disk log estimate for the actual lift

Fix $a>0$, $B>0$. Choose each $r_i=\lceil C_{B,a,K}\log N\rceil$ with sufficiently large fixed constant (or greater). The actual lifted power bound of the original smooth-run theorem gives $\|T_i^{r_i-1}\|=O(N^{-D})$ for any prescribed fixed $D$ with a large enough logarithmic constant. Multiplication by one trace-class $T_i$, $\|T_i\|_1=O(N)$, gives $\|T_i^{r_i}\|_1=O(N^{-D+1})$. The same block bound gives a fixed spectral radius $<1$ for $T_i$ for sufficiently large $N$: a block of length proportional to $\log N$ has norm $O(N^{-1/2})$; no spectral normality is presumed.

The original $E_N$ outer annular band has a uniformly conditioned identification with $U_N+O(N^{-2})$, and its inner fixed contour yields uniformly decaying powers, by TRACE-765. Consequently on the entire disk $|z|\le e^{-a/N}$
$$
                     \|(I-zE_N)^{-1}\|\le C_a N .                \tag{3}
$$
Indeed the outer $U_N$ resolvent is bounded by $(1-|z|)^{-1}\le C_a N$; Neumann absorbs the $O(N^{-2})$ operator error uniformly on this disk. The complementary resolvent is bounded by its uniform exponentially decaying power series, and the projectors and identification are uniformly bounded. This is a genuine band-plus-inner resolvent estimate, not inference from spectral radius alone.

On the same disk $I-zT_i$ is invertible, each tail $(zT_i)^{r_i}$ is arbitrarily small in nuclear norm, and its inverse correction has uniformly bounded norm by a Neumann series. Thus $\|D_i(z)\|_1$ and the perturbation $\|(I-zE)^{-1}\sum_i D_i(z)\|_1$ are arbitrarily small inverse powers, the latter paying the factor $C_a N$. In (1) every determinant on this disk is nonzero: this holds for $I-zE$, $I-zT_i$, $I-(zT_i)^{r_i}$, and for the last factor by the perturbation relative to $I-zE$. Hence it holds for $I-z\mathsf A$ itself, independently of any large norm from its state block size.

There is therefore a unique analytic logarithm normalized to zero at $z=0$ with
$$
\begin{split}
 \mathcal L_N(z)
  &=\log\frac{\det(I-z\mathsf A)\prod_i\det(I-zT_i)}
                       {\det(I-zE)}\\
  &=\sum_i\log\det(I-(zT_i)^{r_i})
       +\log\det\left(I+(I-zE)^{-1}\sum_iD_i(z)\right).
\end{split}
$$
The last logarithms are their small trace-class Neumann series on the entire disk, so (1) gives exactly this branch (not a logarithm chosen separately at each angle). For trace-class $K$ of trace norm at most $1/2$, the standard series bound $|\log\det(I+K)|\le2\|K\|_1$ follows from $|\operatorname{Tr}K^j|\le\|K\|_1\|K\|^{j-1}$. With sufficiently large $r_i$ this proves the global contour bound
$$
                \boxed{\quad\sup_{|z|\le e^{-a/N}}|\mathcal L_N(z)|
                                           =O_{a,B,K}(N^{-B}).\quad}     \tag{4}
$$
This is a relative Fredholm determinant statement for the complete corrected cycle generator, not a phase-averaged primitive model. In particular any finite product/quotient of these determinant ratios at arguments in the given disk has relative error of the same inverse-power order, by exponentiating its log difference. A standalone bound for an *unbounded* centered character ratio outside this disk does not follow.

Near zero the trace-log expansions are valid since all operators are trace class. Comparing their analytic Taylor coefficients and using (4) by Cauchy, for all $1\le m\le bN$, any fixed $b<\infty$,
$$
 \operatorname{Tr}\mathsf A^m+
       \sum_i\operatorname{Tr}T_i^m-\operatorname{Tr}E^m
                     =-m[z^m]\mathcal L_N
                     =O_{a,b,B,K}(N^{1-B}).                   \tag{5}
$$
Here the contour factor is at most $e^{ab}$. At all canonical clocks $m\asymp N$, the all-color $T_i^m$ traces are arbitrarily small by the same block decay and one nuclear step, so increasing $B,r_i$ proves
$\operatorname{Tr}\mathsf A^m-\operatorname{Tr}E^m=O(N^{-D})$
for any prescribed $D>0$, uniformly on that band. This is complete cyclic-run deletion, not a single insertion.

## 3. Exact cyclic smooth selector and transfer to the true corrected canonical energy

For $m\ge1$, evaluate the exact expanded block trace. A cyclic word in the alphabet $0,1,\ldots,K$ is *safe* if its periodically repeated sequence contains no $r_i$ consecutive dates of color $i$. Every cyclic safe word has a uniquely determined state history: the state records either the zero color or the length of the most recent identical nonzero-color suffix. A constant nonzero-color word has no valid cyclic history, since its state would have to increase indefinitely, and is forbidden even in the cyclic interpretation at short $m<r_i$. Conversely every state cycle has just that uniquely recovered safe cyclic word. At all clocks $m\le\min_i r_i$, the only forbidden cyclic words are constant nonzero-color words (a nonconstant period cannot contain a same-color run exceeding $m-1$); thus the corrected trace difference in (5) is exactly zero at these short clocks. At the canonical $m\gg r_i$, the cyclic and ordinary within-one-period run interpretations agree including wraparound.

The exact graph trace for any such finite word follows from the same TRACE-765 Mehler/core argument as in the actual original smooth-run theorem: each factor is the original corrected transfer with a finite smooth scalar base multiplication, including zero-color multiplication $1-\sum_i\chi_{i,N}$. The base graph, vertical dynamics, feedback and once-per-$N$ action calibration are unchanged. At fixed $N,m$, all these operators are nuclear and the finite marked word contributes the product of those scalar values at the actual chronological dates, multiplied by the unchanged corrected orbit weight with its original vertical/geometric factor. No smallness estimate for arbitrary products of many mixed mark blocks is used here; the determinant identity above supplies precisely the uniform many-block bound. Cyclic re-rooting of a word is matched by the usual bijection on actual rooted fixed points.

For true apertures define the deterministic smooth selector at a rooted $F^m$-fixed point by
$$
 P_{\rm safe}(m,x)=\sum_{\mathbf i\ {\rm safe}}\prod_{j=0}^{m-1}
       b_{i_j}(F^j x),\qquad
 b_i=\chi_i\ (i\ge1),\qquad b_0=1-\sum_i\chi_i .
$$
All $b_i$ are nonnegative and sum to one, so this is a number between zero and one (equivalently a finite product-word probability). The polynomial selection is not a randomization of the physical map. With the finite Fourier truncations let the same selector be $P_{{\rm safe},N}$. Uniformly at every date $\sum_i|b_{i,N}-b_i|=O_K(e^{-cN^{9/5}})=:\epsilon_N$ including the zero color. Thus the absolute sum of *all* truncated word weights is bounded by $(1+\epsilon_N)^m$, and a telescoping product over the dates gives
$$
 |P_{{\rm safe},N}(m,x)-P_{\rm safe}(m,x)|
                          \le m\epsilon_N(1+\epsilon_N)^{m-1}.
$$
This bound comes from summing the products of absolute one-date weights over all words, hence needs no exponential word-count loss. The actual corrected absolute periodic mass grows at most $Ce^{C'm}$ by hyperbolicity; the superexponentially small cutoff error still vanishes faster than every power at $m=O(N)$. Similarly the absolute error from removing the original vertical/geometric factor in the exact graph trace is the TRACE-765 exponentially small sum times at most $(1+\epsilon_N)^m$. Consequently (5) gives at all canonical clocks
$$
 \boxed{\quad
  \sum_{F^m x=x}\beta_{m,x}(N)\,[1-P_{\rm safe}(m,x)]
                         =O_{D,K}(N^{-D})\quad}                \tag{6}
$$
for every desired fixed $D>0$, with a sufficiently large fixed logarithmic run-duration constant. This is actual globally summed signed suppression of the union of **all** smooth cyclic long runs of the chosen apertures, independent of the number of occurrences or their overlaps. It is not a discontinuous box indicator or a sharp critical-duration deletion.

Finally $P_N(m)=\sum_{F^m x=x}\beta_{m,x}(N)$ is the original TRACE-765 corrected trace. Its discrepancy from the actual physical $p_m$ is $O(1)$ on $m\asymp N$: the outer $N$-dimensional band comparison $O(N^{-2})$ telescopes over $O(N)$ dates, its trace carries at most a factor $N$, and the inner and original geometric/vertical errors decay exponentially. Thus the corrected safe trace $P_{\rm safe,N}^{\rm corr}(m)=\sum_x\beta_{m,x}P_{\rm safe}(m,x)$ differs from $p_m$ by $O(1)$ uniformly on the canonical band, by (6). The actual pressure-prefix cap $N^{-2}\sum_m w(m/N)|p_m|^2=O(N/\log N)$ and Cauchy--Schwarz then prove the genuinely global energy equivalence
$$
 V_N-N^{-2}\sum_m w(m/N)|P_{\rm safe,N}^{\rm corr}(m)|^2=o(1).
$$
Indeed the squared energy of the trace discrepancy is $O(N^{-1})$, and its cross term is $O((\log N)^{-1/2})$.

This deletes the union of long smooth run occurrences in the complete corrected cycle generating function at the Planck disk, not just a local pair sector. It uses sufficiently large logarithmic run constants as required by the actual marked-power decay. It does not establish a uniform approximation of a sharp indicator, suppress the critical shorter insertion durations, identify the separate implicit W6 graph scalar with the original corrected lift, or bound the remaining full signed source interactions. The BGS value and Sine law remain open.
