# Actual uniform moving smooth chronology up to the half-expansion rate by a weighted defect convolution

Use the original actual finite native unitary, literal $\tau=10^{-80}$, zero characteristic, exact plane/comb conventions, unchanged TRACE-765 transfer $E_N$, and a fixed finite Gevrey small-box aperture alphabet as in the actual moving-itinerary deletion theorem. Thus for every allowed transition there is at most one deck recentering; it is an integer Weyl translation and acts by a scalar on the zero-character finite comb. No aperture has to contain a fixed point. Put
$$
          \gamma_0=\tfrac12\log(5.5),\qquad 0<\sigma<\gamma_0 .
$$
For each label $a$ let $T_a=\mathcal M_a E_N$ be the original actual multiplication mark and corrected transfer (with the same Fourier cutoff $|d|_\infty\le N^2$ used only to realize the physical smooth mark), in the equivalent packet Hilbert norm of the moving-itinerary theorem.

**Theorem.** Uniformly for every length $s\ge0$ and all words in this finite alphabet,
$$
      \sup_{a_0,\ldots,a_{s-1}}\|T_{a_{s-1}}\cdots T_{a_0}\|_*
                 \le C_\sigma N^{\sigma/(2\gamma_0)}e^{-\sigma s}.
                                                               \tag{1}
$$
In fact the weighted sum of these suprema over $s\ge0$ is at most $C_\sigma N^{\sigma/(2\gamma_0)}$. The rate may approach $\gamma_0$, the uniform half-expansion rate supplied by the actual global horizontal graph cone. This improves the earlier three-logarithmic block rate $c_*=\log(5.5)/3-\log(1.001)$; it does not assert the boundary rate $\sigma=\gamma_0$.

The proof avoids the saturation of a single outer-compression perturbation estimate at order $N^{-1}$: it bounds the exact coefficient-zero word and sums the small **full lifted one-step defects** in a weighted convolution. No modified marked feedback or independent resampling is introduced.

## 1. Arbitrary fixed-order finite Weyl chronology, without replacing Weyl marks by positive marks at each date

Let $B_a$ be the exact finite Weyl matrix of the prescribed Fourier cutoff of $\chi_a$. The unchanged-run theorem gives $\|B_a\|\le1+C/N$: this uses the coherent comparison at the level of a one-date norm bound only. We do not telescope a difference between the true Weyl and coherent marks in the chronological wave. Instead we apply the direct fixed-order Weyl expansion to the Weyl marks themselves. The full fixed-symbol Fourier quantization differs from $B_a$ in norm by $O(e^{-cN^{9/5}})$, because all ordinary Weyl matrices have unit norm. It too has norm at most $1+C/N$. On every fixed logarithmic window this tail is negligible at every fixed power, so we may use the full compact smooth symbol in the following direct expansion, followed by its exact finite cutoff with no change of order estimates.

For every fixed integer $M\ge1$ and fixed $C_0<\infty$ we claim uniformly over words of length $1\le s\le C_0\log N$,
$$
 \|B_{a_{s-1}}U_N\cdots B_{a_0}U_N\|
 \le C_{M,C_0}\left[\min\{1,\sqrt N e^{-\gamma_0 s}\}
                             +(1+s)N^{1/2-M}\right].             \tag{2}
$$
This extends the first-order finite-beam recurrence of the audited moving-itinerary proof to arbitrary fixed order. We give the order control explicitly.

Use the same fixed local lifts, unique deck transitions, exact normalized comb sampling and true global horizontal phase graph. After the first step its position expansion is at least $5.5$, hence the inverse derivative bound is $(5.5)^{-1}$ and its principal half-density multiplier has absolute value at most $q_*=e^{-\gamma_0}$. All fixed derivatives of the global graph, inverse position maps and successive inverse compositions have the already established uniform bounds; integer recentering preserves them. The principal transport on a graph is the scalar $\chi_a$ on the graph times the exact unitary principal half-density, then inverse-position pullback. As in the previous actual theorem, a length-$i$ product of these principal transports has $C^b$ norm bounded by $C_b(1+i)^b q_*^i$ on $C^b$ input, absorbing the first step and a fixed number of differentiated factors into the constant. This follows by Leibniz and the uniformly bounded derivatives of each composed inverse map, not by multiplying a derivative-norm loss per date.

The exact one-step plane kernel amplitude is genuinely smooth in real $h_{\rm sc}=(2\pi N)^{-1}$ to every fixed order. More precisely, the admitted exact-amplitude source (mathematics/spectral_research/proofs/research_continuation_2026_10_20/exact_amplitude.md, Section 6) constructs the convergent Dyson series and proves uniform convergence of each fixed real-$h_{\rm sc}$ derivative in a reserved analytic spatial strip (the polynomial-in-Dyson-index derivative loss is summable); Cauchy in a smaller strip supplies all fixed mixed spatial/$h_{\rm sc}$ derivative bounds. This is actual $C^\infty$ dependence, not convergence of the Taylor series. Taylor the exact kernel amplitude to order $M-1$ with $O(h_{\rm sc}^M)$ remainder in the finitely required spatial norms. Uniform one-dimensional stationary phase on the true evolving horizontal graph, whose Hessian $\mathcal F_{qq}+g_i'$ is bounded away from zero and whose fixed derivatives are bounded, gives the expansion through that fixed order. Recenterings add only affine/constant phases and cannot affect these constants. At order zero it is the actual half-density transport above; each positive-order coefficient is a fixed finite differential operator on the old amplitude evaluated at the inverse position map, with uniformly bounded fixed derivatives of its coefficients.

For the periodic ordinary Weyl aperture, use its exact Fourier action (multiplication by $e^{2\pi i k(q+\pi h_{\rm sc} l)}$ followed by shift $q\mapsto q+2\pi h_{\rm sc}l$). Expand the ordinary midpoint factor, the smooth amplitude shift and the real WKB phase increment to order $M-1$ in $h_{\rm sc}$. For a label $(k,l)$, after extracting its symbol phase and using real Taylor remainders for the exponential, the remainder on the fixed output compact interval is at most $C_M h_{\rm sc}^M$ times a fixed polynomial in $1+|k|+|l|$ times finitely many amplitude and graph derivative norms. This follows by differentiating the shifted amplitude and the real phase quotient in $h_{\rm sc}$, since the quotient is the integral of a first spatial derivative along the shift. All Fourier polynomial moments are finite, so the resulting expansion and error are uniform. Each coefficient of a positive order is a fixed-order differential operator using derivatives of the original compact symbol restricted to the graph: differentiating the Fourier factors yields just the corresponding symbol derivatives. Hence local supports are inherited at every order, not assigned to a Fourier-truncated noncompact leading support. The finite momentum-beam initialization is the same exact finite Weyl midpoint series applied to the beam, expanded to order $M-1$, with compact smooth initial coefficients and $O(h_{\rm sc}^M)$ finite vector error. No first-order anti-Wick symbol correction is needed for these direct Weyl marks.

For clarity about far samples, on the bounded input support the exact plane phase derivative grows linearly outside a fixed enlarged output position interval; repeated integrations by parts at any sufficiently high fixed order give $O(h_{\rm sc}^M)$ times summable inverse powers of the far endpoint. For the Weyl shift action outside that interval a nonzero shifted amplitude forces a label of length at least a constant times the far-endpoint distance divided by $h_{\rm sc}$; smooth Fourier tails give the same summable powers at arbitrary fixed order. Thus the remainder is still $O(h_{\rm sc}^M)$ after the exact normalized sample-periodization, as in the earlier actual plane/comb argument, not only in a local plane norm. The finite collection of bounded recentered boxes and the uniqueness of their deck overlap make these constants uniform. If a transition is impossible all leading and differential-symbol coefficients at that stage vanish; their supports cannot produce a missing deck copy.

Writing $a_{i,j}$ for the $j$th coefficient of the WKB amplitude at date $i$, the actual fixed-order recurrence takes the triangular form
$$
 a_{i+1,j}=P_{i+1}a_{i,j}
              +\sum_{v=1}^j L_{i+1,v}a_{i,j-v},
                           \qquad 0\le j<M ,
$$
where $P_i$ is the principal transport and $L_{i,v}$ the uniform finite-order differential operators just described. This notation $P_i$ is only for plane amplitudes. Induct on the fixed coefficient index $j$, using the product estimate for any consecutive string of the $P_i$. If all lower indices have each fixed derivative norm bounded by $C(1+i)^B q_*^i$, their inhomogeneous transport sums are bounded by a fixed polynomial in $i$ times $q_*^i$: each summand has the exponential factor $q_*^{i-t-1}q_*^t$ and a fixed polynomial in $i,t$, and only finitely many lower coefficient derivative orders are needed for a prescribed output derivative. Induction therefore proves for every fixed $b,j$
$$
                \|a_{i,j}\|_{C^b}\le C_{b,j}(1+i)^{B_{b,j}}q_*^i .
$$
For $j=0,b=0$ the sharper bound $Cq_*^i$ follows directly from the undifferentiated product of principal scalar half-densities (no polynomial loss). Every needed derivative is uniformly bounded in $i$. For $s\le C_0\log N$, the positive-order terms with their powers $h_{\rm sc}^j$ change the undifferentiated leading bound $Cq_*^s$ by only a bounded factor. Thus every actual momentum-beam column has a leading-plus-corrections sampled norm at most $C q_*^s$.

The one-step sampled error is $O(N^{-M})$ in the actual normalized finite vector norm. Propagate previous errors by the actual finite operators $B_a,U_N$, with per-step norm at most $1+C/N$. Their product on the stated window is bounded, so the final error per column is $O((1+s)N^{-M})$. Summing squared norms over the full $N$ orthonormal momentum beams proves the HS estimate $C[\sqrt N q_*^s+(1+s)N^{1/2-M}]$; combining with the bound $(1+C/N)^s\le C$ on operator norm yields (2). The extra rightmost unitary in (2) does not change any norm.

## 2. Exact coefficient-zero lifted word and weighted sum of its norms

Denote by $E_0$ the constant coefficient of the original TRACE-765 expansion in $\epsilon=N^{-1/2}$, keeping all finite guiding matrices at their actual values of $N$. Put $T_a^0=M_{a,0}E_0$, where $M_{a,0}=B_a\otimes I$. The actual one-step lift estimate from the uncorrected multiplicative mark theorem gives on the adapted Hilbert space
$$
                       \|T_a-T_a^0\|_*\le C N^{-1/2}.          \tag{3}
$$
Indeed use its fixed-gap Taylor composition through the first order; the linear coefficient is bounded and the remainder is $O(N^{-1})$. This uniform estimate needs no cumulative parity cancellation.

Let $P$ be the exact annular Riesz projector of $E_0$ and $Q=I-P$, not the bare projector. The coefficient-zero ordered vacuum identity of TRACE-766 for arbitrary finite central matrices gives for every finite word, exactly,
$$
 C P\, T_{a_{s-1}}^0\cdots T_{a_0}^0 P J
                = B_{a_{s-1}}U_N\cdots B_{a_0}U_N,\qquad CPJ=I.
$$
This is an exact algebraic coefficient identity, so there is no growing-word approximation error to estimate. The rank-$N$ identification $C|_{\operatorname{ran}P}$ and its inverse $PJ$ are uniformly bounded by the same Riesz contour perturbation as in the actual lift proof. The adapted norm bound $\|Q T_a^0 Q\|_*\le .4$ follows from the same small perturbation of the bare transverse contracting sector as for the original actual $T_a$, now at coefficient zero. Its off-sector blocks are uniformly bounded as well, since $T_a^0$ and the two projections are bounded uniformly. There is no claim $M_{a,0}$ commutes with the exact band projector.

For the full coefficient-zero product use the same first/last crossing sector expansion as in the moving-itinerary theorem, now with no outer comparison error: contributions have at most two geometric tails of $.4^j$ and one exact middle $P$-to-$P$ compression. This grouping is valid for varying factors, because the first and last visit determine the two inner strings and the exact middle compression contains all intermediate choices. As $.4/q_*<1$, convolution of either majorant $1$ or $\sqrt N q_*^s$ with these geometric tails preserves the respective order; the minimum may therefore be kept. The increasing error majorant in (2) is also preserved under the convolution. The all-inner block decays by $.4^s$. Write
$$
       f_N(s)=\sup_{a_0,\ldots,a_{s-1}}
                 \|T_{a_{s-1}}^0\cdots T_{a_0}^0\|_*,
                          \qquad f_N(0)=1.
$$
For each fixed $M,C_0$, by (2) and the foregoing exact identities,
$$
       f_N(s)\le C_{M,C_0}
          [\min(1,\sqrt N e^{-\gamma_0 s})+(1+s)N^{1/2-M}],
                          \quad 0\le s\le C_0\log N.          \tag{4}
$$
Here the fixed constants may depend on the chosen finite WKB order and window but not on the word or $N$. The sequence $f_N$ is submultiplicative by splitting arbitrary words.

Fix the prescribed $0<\sigma<\gamma_0$. Choose a fixed $C_0$ large enough that $(C_0/2)(\gamma_0-\sigma)>1/2$, and a fixed $M$ so large that $M>2+\sigma C_0$. Let $L_N=\lceil(C_0/2)\log N\rceil$ (eventually inside the window of (4)). It follows from (4) that
$$
                         e^{\sigma L_N} f_N(L_N)=o(1).
$$
Indeed the first term is at most a constant times $N^{1/2-(C_0/2)(\gamma_0-\sigma)}$, and the second is $O((1+\log N)N^{1/2-M+\sigma C_0/2})$. On the block of lengths $0\le s<L_N$, split the first part of (4) at $\log N/(2\gamma_0)$. Before it, the weighted majorant is $e^{\sigma s}$; afterwards it is $\sqrt N e^{-(\gamma_0-\sigma)s}$. Both summations are bounded by $C_\sigma N^{\sigma/(2\gamma_0)}$ by geometric series. The weighted error sum is $O((1+\log N)^2 N^{1/2-M+\sigma C_0/2})=o(1)$. Now split arbitrary length $s=kL_N+b$ by submultiplicativity to obtain the full weighted sum
$$
 \begin{aligned}
 F_N(\sigma)&=\sum_{s\ge0}e^{\sigma s}f_N(s)\\
 &\le\frac{\sum_{0\le b<L_N}e^{\sigma b}f_N(b)}
             {1-e^{\sigma L_N}f_N(L_N)}
     \le C_\sigma N^{\sigma/(2\gamma_0)} .
 \end{aligned}                                                    \tag{5}
$$
This is why the prefactor exponent matters: it is strictly less than $1/2$ at any fixed $\sigma<\gamma_0$.

## 3. Weighted defect convolution for the actual lift

For a fixed actual word substitute $T_a=T_a^0+D_a$, $\|D_a\|_*\le d_N=CN^{-1/2}$ by (3). Expand the exact product, without commuting the factors. A term with $k$ defect dates and intervening coefficient-zero subword lengths $b_0,\ldots,b_k\ge0$, with $k+\sum b_i=s$, is bounded in norm by $d_N^k\prod_i f_N(b_i)$. For ordered dates every such length tuple corresponds to exactly one set of defect locations; adjacent defects are represented by zero-length subwords. The supremum over words obeys the resulting scalar bound. Taking the nonnegative weighted sum over all $s,k,b_i$ yields
$$
 \begin{aligned}
 \sum_{s\ge0}e^{\sigma s}\sup_{\mathbf a\in\mathcal A^s}
                                  \|T_{a_{s-1}}\cdots T_{a_0}\|_*
 &\le F_N(\sigma)\sum_{k\ge0}
                 \big(d_N e^\sigma F_N(\sigma)\big)^k\\
 &=\frac{F_N(\sigma)}{1-d_N e^\sigma F_N(\sigma)}
      \le C'_\sigma N^{\sigma/(2\gamma_0)} .
 \end{aligned}
$$
The denominator is positive for all sufficiently large $N$ because (5) gives $d_N F_N=O(N^{-1/2+\sigma/(2\gamma_0)})=o(1)$. Every scalar summand is nonnegative, so the grouping is justified first for finite lengths and then by monotone summation of the upper bound. This proves (1). In contrast to telescoping one aggregate $O(N^{-1})$ band error over a long word, the cost of each actual one-step defect is matched against the weighted sum of all intervening coefficient-zero lengths; the rare large-length norm losses are absorbed by the strict margin $\sigma<\gamma_0$. This is an actual estimate on the unchanged lift.

## 4. Corrected trace consequences and exact graph/weight distinction

For a consecutive marked block and at least one unmarked date, one unmarked nuclear step and the bounded powers of $E_N$ give the exact marked graph trace bound $C_\sigma N^{1+\sigma/(2\gamma_0)}e^{-\sigma r}$. Here the graph trace includes the common original extra vertical/geometric factor of TRACE-765. Likewise all-marked words have the same order bound by using one marked nuclear step and (1) on the remaining contiguous word. For anchored weighted families with total absolute word coefficient at most $Ce^{h r}$ for $h<\sigma$, this yields arbitrary-power decay of the exact graph trace for $r\ge C_A\log N$. Passing to the simplified explicit corrected coefficient $\beta_{m,x}$ requires care: a crude per-word determinant-factor error $O(.54^m)$ must not be multiplied by an entropy factor $e^{hr}$ if $h$ exceeds $-\log .54$ and $r\asymp m$. It remains valid for any logarithmic anchored block $r=O(\log N)$, and for all $r\le m$ if the scalar marked-family function is bounded pointwise by a fixed polynomial (for example unweighted subsets of a partition-of-unity alphabet). In the latter case the entire sum of graph terms is simplified together. Fourier cutoff removal under a word coefficient budget $e^{hr}$ is still superexponentially accurate, by the original Gevrey argument.

For the simultaneous all-cyclic categorical union theorems, the original proof already sums the exact whole probability polynomial *before* removing the common determinant factor. The polynomial is bounded by one on the actual orbit and superexponentially close after truncation by the product $\ell^1$ estimate; hence the per-word entropy issue does not arise. Replace the former operator rate and prefactor by (1) in those proofs: each cluster contributes at most $C_\sigma\sqrt N e^{-\sigma\ell}$ (since $\sigma/(2\gamma_0)<1/2$), so the former bound $CN$ per cluster remains sufficient. All combinatorial and trimming arguments are unchanged. Consequently the arbitrary-language all-cyclic threshold improves to $h<\gamma_0/2$ and the fixed factorial/subshift threshold improves to $h_{\mathcal F}<\gamma_0$, by taking a fixed $\sigma<\gamma_0$ strictly above the required entropy cost. This is a true enlargement of the actual deletable class with the unchanged corrected weights; no equality with a sharp indicator or implicit W6 scalar is used.

There is still no full-entropy cancellation theorem. The actual entire symbolic language has growth above the half-expansion rate, and the sum over every word in a partition is exactly the original unmarked data. The present weighted defect bound, however, removes the earlier artificial three-logarithmic approximation-rate barrier and reaches every strict rate below the actual uniform half-expansion scale. It does not evaluate the remaining signed pair complement or prove BGS.
