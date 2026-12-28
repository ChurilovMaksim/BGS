# Complete signed deletion of dense repeated offset histories, including growing repetition counts

**BGS-TRACE-2063 candidate.** Use the actual literal odd-dimensional native \(U_N=e^{iN10^{-80}A_N}M_N\), its primitive scalar modulation \(Z\) as in TRACE-2053, and the actual single-body closed path amplitudes and signed offset autocorrelation \(C_m^{\rm sb}(d)\) of TRACE-2057 (12)–(15). All traces below are ordinary. No randomness is added to the physical period. Fix \(0<a<b<\infty\) and all integer clocks \(aN\le m\le bN\). Write \(m=rp\), with arbitrary integers \(r\ge2,p\ge1\), **not necessarily fixed**. Write \(d_{i,j}=d_{ip+j}\) for \(0\le i<r,\ 0\le j<p\).

At each folded date \(j\) choose any deterministic shifts \(b_{i,j}\in\mathbb Z/N\) and arbitrary subset \(J_j\subset\mathbb Z/N\). Call that date good when
\[
             (d_{0,j},\ldots,d_{r-1,j})
      =(x+b_{0,j},\ldots,x+b_{r-1,j})\quad\text{for some }x\in J_j .       \tag{1}
\]
The choices may depend on \(N,m,r,j\) arbitrarily. In particular (1) is a broad affine coset with an arbitrary trimmed set of possible common labels, not a prescribed single exact character history. There exist fixed \(0<\delta<1/2\), \(c>0\), and \(N_0\), independent of every such choice and of \(r,p,m\), such that
\[
\boxed{\quad
 \sum_{\substack{d\in(\mathbb Z/N)^m:\
       \#\{j:\text{date }j\text{ not good}\}\le\lfloor\delta p\rfloor}}
       C_m^{\rm sb}(d)=
 \mathbf1_{\{d=0\text{ satisfies the condition}\}}+O(e^{-c m}).
 \quad}                                                               \tag{2}
\]
The sum is once counted, with the original full phases. In particular the entire \(N^p\)-size library of exact repeated offset words evaluates to \(1+O(e^{-cm})\). This does **not** follow by summing the pointwise estimate TRACE-2057: for fixed \(r\), its error factor \(N^p\vartheta_1^m\) need not tend to zero.

Taking \(b_{i,j}=0\), \(J_j=\mathbb Z/N\) and requiring all dates good, one obtains a further once-counted consequence across **all** proper periods:
\[
\boxed{\quad
  \sum_{d:\,\text{minimal cyclic period of }d<m} C_m^{\rm sb}(d)
                    =1+O(e^{-c' m}).\quad}                            \tag{3}
\]
Here every word, including the zero word, occurs once and no union of overlapping signed sums has been treated as positive. Hence the complete primitive-period offset words carry
\[
  \sum_{d:\,\text{minimal cyclic period of }d=m} C_m^{\rm sb}(d)
             =|\operatorname{Tr}U_N^m|^2-1+O(e^{-c'm}).              \tag{4}
\]
With the project's prescribed weight \(w\), their full canonical signed subtotal is \(V_N(U_N)-8/(3N)+o(1/N)\). This is an exponential deletion of a genuinely dense temporally correlated coherent family, not an evaluation of the remaining primitive family.

## 1. Exact chronological folding and the cyclic scalar/traceless sector rule

Identify \(\mathcal K=\operatorname{End}(\mathbb C^N)\) with \(\mathbb C^N\otimes\overline{\mathbb C^N}\), carrying the normalized Hilbert–Schmidt structure. Let \(Q=\operatorname{Ad} U_N\), and \(P_c\) be the actual rank-\(N\) one-axis affine projection for \(\operatorname{Ad} Z\) with character \(e_N(c)\). Use precisely the single-body offset sign of TRACE-2057 (14):
\[
 C_m^{\rm sb}(d)=\operatorname{Tr}_{\mathcal K}
                 \big(P_{-d_0}Q\cdots P_{-d_{m-1}}Q\big).        \tag{5}
\]
This identity uses the two actual one-body trace factors and the conjugate representation on the second endpoint. It is not a partial antiunitary conjugation of one adjoint tape. In particular \(P_c\) is the same projector as in the actual TRACE-2053 and 2059 one-axis gap theorems.

Let \(B_i=\prod_{j=0}^{p-1}(P_{-d_{i,j}}Q)\) in the displayed order, and let \(S_r\) be the cyclic left shift on \(\mathcal K^{\otimes r}\):
\(S_r(v_0\otimes\cdots\otimes v_{r-1})=v_1\otimes\cdots\otimes v_{r-1}\otimes v_0\).
For any matrices \(B_i\) on \(\mathcal K\), direct contraction of the standard tensor basis gives
\[
       \operatorname{Tr}(B_0\cdots B_{r-1})
       =\operatorname{Tr}\big(S_r(B_0\otimes\cdots\otimes B_{r-1})\big).
                                                                    \tag{6}
\]
For sets \(E_j\subset(\mathbb Z/N)^r\) define their exact orthogonal folded projectors
\[
     R_j(E_j)=\sum_{c\in E_j}\bigotimes_{i=0}^{r-1}P_{-c_i},\qquad
     Q_r=Q^{\otimes r}.
\]
All summands here are orthogonal; no estimate on the norm of an arbitrary union of character blocks is assumed. By multilinearity of (6), the **complete coherent sum** with each folded tuple required to be in its prescribed \(E_j\) is exactly
\[
      \sum_{d:\ (d_{i,j})_i\in E_j\ \forall j} C_m^{\rm sb}(d)
        =\operatorname{Tr}\left[S_r\prod_{j=0}^{p-1}(R_j(E_j)Q_r)\right].
                                                                    \tag{7}
\]
There is no intermediate free seam or phase averaging.

Put \(\mathcal K_0=\mathbb C I\), \(\mathcal K_*=\{I\}^{\perp}\). The decomposition into the \(2^r\) sectors \(\mathcal H_T=\bigotimes_i\mathcal K_{\epsilon_i}\), \(T\subset\{0,\ldots,r-1\}\) the positions of \(*\), is orthogonal and reducing for every \(R_j(E_j)\) and \(Q_r\). The seam sends \(\mathcal H_T\) to the cyclically shifted sector \(\mathcal H_{T-1}\). A diagonal trace from a sector is therefore zero unless \(T=T-1\), which by transitivity means either \(T=\varnothing\) or \(T=\{0,\ldots,r-1\}\). The scalar trace is exactly one if every \(E_j\) contains the zero tuple, and zero otherwise. The only possible remainder is thus the trace on
\[
                         \mathcal H_*=\mathcal K_*^{\otimes r}.
                                                                    \tag{8}
\]
There is **no factor \(2^r\)** from sector enumeration, and no use of a growing-degree spectral gap.

## 2. Tensorized fixed two-tape exact-character gap

Use the constants \(0<\vartheta_1,\vartheta_2<1\) of TRACE-2053 in degree one, and TRACE-2059 in exactly two distinct weight classes \(+1,-1\), one adjoint tape per class, respectively. Their stated matching invariant spaces are the scalar line and the two-tape scalar tensor line; in particular the two-tape gap holds on \(\mathcal K_*\otimes\mathcal K_*\). Increase either constant if necessary to make it strictly positive. These fixed choices do not depend on \(r\).

When \(E_j\) is the good set of (1), every pair of its positions obeys the fixed affine relation
\[
                      c_i-c_l=b_{i,j}-b_{l,j}.
\]
Partition the \(r\) tapes into \(s=\lfloor r/2\rfloor\) disjoint pairs, with one unrestricted spectator if \(r\) is odd. The good projector \(R_j\) is a subprojection of the tensor product of these \(s\) exact two-tape weighted character projections (with the overall minus sign from (5)) and the unrestricted spectator. Each such subprojection identity follows directly by expanding the pair projector in the commuting one-axis character projections on its two tapes. The pair projectors and good projectors reduce (8); in particular no alternative invariant span or repeated weight class is used. It follows that on (8),
\[
             \|R_{j'} Q_r R_j\|\le \vartheta_2^s
               \quad \text{if both }j,j'\text{ are good-set projectors}.
                                                                    \tag{9}
\]
Indeed insert the larger tensor product projections on both sides. The resulting operator is the tensor product of \(s\) independent two-tape exact blocks bounded by \(\vartheta_2\) and at most one unitary spectator. Multiplying by the endpoint subprojections cannot enlarge its norm. This is a genuine tensor operator norm identity, requiring no asymptotic independence of the physical tapes.

For a prescribed defect schedule \(D\subset\{0,\ldots,p-1\}\), use the good projector at each \(j\notin D\) and its exact complement \(I-R_j\) at each \(j\in D\). In (7) all these projectors reduce (8). There are at least \(p-1-2|D|\) internal adjacent edges having both good projectors; ignore the possible seam edge. By (9), submultiplicativity of the internal product (insert each repeated projection once, using idempotence), and contractivity of all other blocks, the modulus of its trace on (8) is at most
\[
           N^{2r}\vartheta_2^{s\max\{0,p-1-2|D|\}} .              \tag{10}
\]
The unitary seam preserves (8) and cannot increase the operator norm. We use the ambient bound \(N^{2r}\) for the trace rank in (10); in the all-good case it can be replaced by \(N^{r+1}\), since there are at most \(N\) allowed tuples at the first date, each tensor projection has rank \(N^r\), and the trace of the product with the seam has rank at most that of its first projection. For the unshifted exact repeated sets the seam itself commutes with \(R_0\), so trace cyclicity and insertion of \(R_0\) at the terminal end give all \(p\) gap edges and the sharper bound \(N^{r+1}\vartheta_2^{sp}\). We do not assume seam commutation for the arbitrary shifted or trimmed sets.

Every exact schedule gives a disjoint set of calendars. Accordingly its scalar contribution is one precisely when it contains the zero history, and summing over schedules with \(|D|\le\delta p\) gives precisely the scalar in (2). For \(0<\delta<1/2\) the elementary binomial entropy bound
\[
    \sum_{j=0}^{\lfloor\delta p\rfloor}{p\choose j}\le e^{pH(\delta)},
       \qquad H(t)=-t\log t-(1-t)\log(1-t),                         \tag{11}
\]
follows by expanding \((t+(1-t))^p\) and using that each selected Bernoulli weight is at least \(t^{tp}(1-t)^{(1-t)p}\). Thus the sum of all remainders in (10) is bounded by
\[
      N^{2r}\exp\{pH(\delta)-\lambda_2 s(p-1-2\delta p)\},
                 \qquad \lambda_2=-\log\vartheta_2>0.             \tag{12}
\]
The formula with a possibly negative exponent factor remains an upper bound by contractivity.

## 3. Large repetition counts: exact free-date completion before counting

For each schedule \(D\), expand every bad projector as \(I-R_j\). This is an exact inclusion–exclusion with at most \(2^{|D|}\) terms, not an absolute count of all its unconstrained character labels. Each resulting term constrains at least \(p-|D|\) folded dates to their prescribed good sets; other dates are wholly unrestricted. For every constrained folded date there are at most \(N\) tuple choices, so at most \(N^p\) choices in total. After fixing them, return to the original one-tape chronology (5) or (7). Sum the completely free character labels by \(\sum_cP_c=I\) **before** estimating the trace. In particular at least \(m-r|D|\) physical dates have prescribed one-axis character projections; at least \(m-2r|D|\) directed edges of the original cyclic time calendar join two such dates. Consecutive prescribed projections on such an edge yield the actual degree-one gap \(\vartheta_1\) on \(\mathcal K_*\) from TRACE-2053. Every unrestricted intervening factor costs at most one (a unitary step). To use all eligible cyclic edges, rotate the trace to begin at a prescribed projection, close it by a copy of that projection, and use its rank at most \(N\). Since \(\delta<1/2\), such a projection always exists. The scalar term is retained exactly according to its membership; the non-scalar trace for this choice is bounded by \(N\vartheta_1^{m-2r|D|}\).

Consequently for a given schedule its complete signed remainder has bound
\[
               2^{|D|}N^{p+1}\vartheta_1^{m-2r|D|}.               \tag{13}
\]
The scalar contributions in this expansion obey ordinary inclusion–exclusion and equal the original exact schedule's scalar membership. The full sum over defect schedules thus has remainder at most
\[
    N^{p+1}\exp\{p[H(\delta)+\delta\log2]
                 -\lambda_1(1-2\delta)m\},\qquad
                   \lambda_1=-\log\vartheta_1>0.                 \tag{14}
\]
This proof matters for large \(r\): simply counting all arbitrary labels at the bad folded dates would cost up to \(N^{r|D|}\) and would not give a dimension-uniform defect fraction. The free-date sum is coherent and exact.

## 4. Uniform choice of constants and full divisor union

Choose a fixed \(\delta\in(0,1/8)\) small enough that \(H(\delta)<\lambda_2(1-2\delta)/4\). Then choose \(C>0\) sufficiently large that \(1/C<\lambda_1(1-2\delta)/4\). For \(r\le C\log(2N)\), \(p=m/r\to\infty\) uniformly and \(s\ge r/3\). For all sufficiently large \(N\), \(p-1-2\delta p\ge (3/4)(1-2\delta)p\). In (12), because \(s\ge1\), \(pH(\delta)\le \lambda_2(1-2\delta)sp/4\). Thus its logarithm is at most
\[
             2r\log N-\tfrac12\lambda_2(1-2\delta)sp
          \le O_C((\log N)^2)-\tfrac16\lambda_2(1-2\delta)m .
\]
Since \(m\ge aN\), this is uniformly \(-c_2m\) for some \(c_2>0\). For \(r>C\log(2N)\), \(p\log N\le m/C\); moreover \(p[H(\delta)+\delta\log2]=O(m/\log N)=o(m)\) and \(\log N=o(m)\) uniformly. Formula (14) is then bounded by \(e^{-c_1m}\) for some \(c_1>0\). The minimum of the two constants proves (2). In the second range \(p\) may be one or bounded; the argument remains valid. No growing-degree application of TRACE-2059 occurred.

For (3) let \(A_m(q)\) be the sum of \(C_m^{\rm sb}(d)\) over words with period dividing \(q\), \(q\mid m\). Exact repetition uses \(r=m/q\); hence all proper divisors \(q<m\) satisfy \(A_m(q)=1+O(e^{-cm})\) uniformly by the preceding proof (with zero defects). Define \(B_m(q)\) by the corresponding exact minimal cyclic period (necessarily a divisor of \(m\)). Finite partitioning gives \(A_m(q)=\sum_{t\mid q}B_m(t)\) exactly even for complex signed weights. Arithmetic Möbius inversion yields
\[
     B_m(m)=A_m(m)+\sum_{\substack{q\mid m\\q<m}}\mu(m/q)A_m(q)
             =A_m(m)-1+O(m e^{-cm}).
\]
Indeed \(\sum_{q\mid m}\mu(m/q)=0\) for \(m>1\). This proves (3) and (4) using the exact full coherent identity TRACE-2057 (13). Summing on the prescribed canonical band with its \(N^{-2}\) factor gives (4)'s stated canonical consequence by \(N^{-1}\sum_m w(m/N)\to8/3\). Neither distinct near-period events for different divisors nor their signed union is asserted: they no longer form the product constraints used in (7) or the exact divisor lattice.

## 5. Fixed number of tapes: arbitrary weighted affine relations

A broader fixed-\(r\) version of (7) is worth recording. Fix distinct nonzero integral weights \(a_0,\ldots,a_{r-1}\), independent of \(N\). Allow any deterministic sets \(E_j\) contained in prescribed affine hyperplanes
\[
                         \sum_i a_i c_i=h_j\pmod N.              \tag{15}
\]
No bound on the number, diameter or other geometry of these allowed tuples is imposed. Each \(R_j(E_j)\) is a subprojection of the exact one-axis weighted character projector of TRACE-2059, of character \(-h_j\) in convention (5). The fixed distinct weights ensure that each weight class has only one tape; the full invariant space in that theorem is exactly \((\mathbb CI)^{\otimes r}\). In particular all these subprojections, regardless of which zero tuple they include, preserve the invariant scalar and its orthogonal complement. Thus every internal edge has norm at most a fixed \(\vartheta_a<1\) on the latter complement. The seam leaves the scalar and complement invariant; no seam commutation with \(R_j\) is needed. The rank of \(R_j\) is at most \(C_aN^{2r-1}\): fix \(r-1\) labels and the remaining nonzero weight has at most \(\gcd(a_i,N)\le |a_i|\) possible solutions for its label, and each individual tensor projector has rank \(N^r\). The trace in (7) consequently equals zero or one according to membership of the zero history, plus an error of modulus at most
\[
                     C_a N^{2r-1}\vartheta_a^{p-1}.                \tag{16}
\]
All statements uniform in the chosen sets and affine targets follow, even when some weight is not a unit modulo \(N\). One also has the same small-defect-density variant as in (10)–(12), using the complement of each allowed set at the exceptional dates and a sufficiently small fixed defect fraction depending on these fixed weights. No growing-weight gap has been invoked. (16) gives actual coherent deletion of broad linear temporal dependencies more general than repeats, but does not estimate an arbitrary nonlinear relation on the folded tuples.

**Dependencies and boundary.** TRACE-2057 supplies the original signed one-body autocorrelation identity, TRACE-2053 its constant exact one-axis gap, and TRACE-2059 its fixed two-tape distinct-weight and arbitrary fixed-weight gap. TRACE-1949 evaluates a different time relation: repeated auxiliary *marks* constrain the **sum** of offset characters after folding and give a power-trace Gaussian main term \(r\). Repeated *offsets* in this note instead constrain differences and give scalar main term one. TRACE-1893 §4 already deletes exact repetitions of count at least three, with the stronger absolute-after-inner-trace bound. The TRACE-1909 repeated-half companion already deletes count two with a stretched-exponential error of order \(N^3e^{-cN^{1/3}}\), using its former all-power cutoff gap. TRACE-1934 §3 handles imprimitive square energies rather than their unweighted signed first power. Thus the exact imprimitive deletion itself is not new; the present results give the uniform exponential rate including count two, and considerably extend the masks to arbitrary shifted/trimmed cosets, a fixed defect density and more general fixed-weight affine relations. The present cycle seam and tensorization exploit the actual native fixed-constant gaps and retain the original chronological path sum, not a marked surrogate. They permit repeated offset families of entropy \((m/r)\log N\), beyond the pointwise library bound of TRACE-2057, and all imprimitive periods jointly. The generic primitive offset histories, original broad physical near-mask, canonical value \(V_N\to8/3\), signed geometric \(-4/3\) complement and full microscopic Sine-two remain unevaluated. No identification of this imprimitive sector with a geometric repeated periodic orbit sector is made.
