# All-time microscopic force screening and shadowing of bare periodic differences

**BGS-TRACE-472 (scoped).**

Use the [signed two-word Ward identity](physical_native_block_ward_pell_fibers.md)
for the literal odd-dimensional native map. For each actual history
pair let \(d_i=x_i-y_i\) modulo \(N\) and
\(\nu_i=-6d_i+d_{i-1}+d_{i+1}\) cyclically. Fix \(0<\delta<1/4\).
Call \(i\) bad if \(|\nu_i|_N\ge\delta N\). Define the **censored force
profile** \(\gamma_i=\nu_i\) at bad sites, and a clean symbol \(*\) at every
other time. Write \(Z(\gamma)\) for the signed subtotal of the true unphased
\(|\operatorname{Tr}U_N^m|^2\) on this exact profile. Put
\[
  A_s=\sum_{k,l}|c_{kl}|e^{s(|4k-3l|+|l|)},\qquad
  c=s\delta-4|\tau|A_s,\qquad q_N=N^2e^{-cN}.
\]
Whenever \(c>0\),
\[
 \sum_{\gamma\ne *^m}|Z(\gamma)|
  \ \le\ N^2\!\left[(1+(N+1)q_N)^m-1\right].                    \tag{1}
\]
In particular, at the exact \(\tau=10^{-80}\), taking \(\delta=10^{-75}\)
and \(s=1/36\) gives \(c>\delta/50\), by
\(|4k-3l|+|l|\le36,\ \sum|c_{kl}|\le52,\ e<3\).
For \(m\asymp N\) or any polynomial clock the discarded total is
\(O(mN^5e^{-cN})=o(1)\) in raw unnormalized units.
More generally, (1) tends to zero if \(mN^5e^{-cN}\to0\).
Thus the **entire** original coherent trace is carried, up to \(o(1)\),
by histories with a small bare force at **every** time, even at the
Heisenberg scale. There is no cancellation between the distinct
discarded censored profiles in (1). Neither the nonnegative mass of
the individual histories nor the value of the surviving coherent sum
is determined.

## A consecutive cluster of forbidden kicks is a small transfer

Let a run have \(k\ge1\) consecutive bad *interior* times between two
endpoint double labels \(a=(x_0,y_0)\), \(b=(x_{k+1},y_{k+1})\).
The associated \(N^2\)-dimensional transfer \(H_k(a,b)\) uses \(k+1\)
genuine \(U\)-edges and \(k+1\) conjugate edges, summed over the \(k\)
interior doubles. One may require selected bad times to have prescribed
specific force values: the proof uses only the individual lower bounds
and masks of modulus at most one depending on the pertinent differences.
For fixed endpoints expand **only those \(2(k+1)\) edge exponentials**.
For each fixed pair of insertion histories, shift each interior pair of
labels jointly by \(4u_i\). The root Ward computation gives
\[
 d_{i+1}-6d_i+d_{i-1}=-(h_i^+-h_i^-),\quad 1\le i\le k ,
\]
with both endpoint differences fixed. Consequently at most \(N\) interior
difference vectors are allowed: choose the first interior difference
and continue the recurrence; checking the last endpoint cannot increase
the count. The \(k\) joint sums yield \(N^k\), whereas the bare factors
give \(N^{-(k+1)}\). Thus the number of admissible differences times the
remaining normalization is at most one **per endpoint matrix entry**.
For every retained word, the total insertion cost over its edges is at
least \(\sum_{i=1}^{k}|\nu_i|_N\ge k\delta N\). The finite-edge exponential
majorant therefore gives
\[
 |H_k(a,b)|\le \exp(-sk\delta N+2(k+1)N|\tau|A_s)
                  \le e^{-ckN},\qquad
 \|H_k\|_{\rm op}\le N^2e^{-ckN}.                                \tag{2}
\]
The two endpoint labels need not be distinct. In particular this
estimate is valid on diagonal entries when the complement of the run
is a single time.

For a nonempty proper subset \(S\) of required bad times, split it
into maximal consecutive cyclic runs of lengths \(k_j\ge1\). Each
constrained run is exactly one \(H_{k_j}\) between its neighboring
unmarked times. Gaps contribute powers of the **unitary**
\(V=U_N\otimes\bar U_N\), including the identity when runs share a single
unmarked endpoint. The original signed subtotal requiring bad times
on \(S\), with no conditions off \(S\), is the ordinary trace of this
product. For its \(r\) nonempty runs (2) bounds the modulus by
\(N^2 (N^2)^r e^{-cN|S|}\le N^2 q_N^{|S|}\); the same estimate holds
when exact force values are specified on some of \(S\). For \(S\) the
whole time circle, use the periodic full Ward estimate with
\(R=m\delta N\) and \(K_{N,m}\le N^2\), which is at least as strong.
This covers \(m=1\) as well. This localization of the expansion to the
bad runs is essential: a global absolute kick-series estimate with
only one required bad time pays an unacceptable \(e^{O(mN|\tau|)}\).

For an exact nonempty bad-time set \(T\) with prescribed bad values
\(v_i,\ i\in T\), expand \(\prod_{i\notin T}(1-{\bf1}_{i\ {\rm bad}})\).
Every resulting term requires bad times at a superset \(S\supset T\),
retaining the prescribed values at \(T\). The preceding bound applies
uniformly. There are at most \(N^{|T|}\) choices of those values, so for
fixed nonempty \(S\) all \(T\subset S\) together cost at most
\((N+1)^{|S|}\). Summing the resulting binomial series proves (1).
If only bad time locations, not their values, are distinguished, replace
\(N+1\) by 2. Arbitrary bounded functions of the censored profile can
therefore be used after removing their value on the clean profile;
arbitrary weighting of **clean** coordinates is not justified by this
argument.

## The retained differences have canonical true periodic shadows

For each completely clean word, write \(z_i=d_i/N\) in \(\mathbb T\).
Take the unique small real representative \(r_i\) of \((Lz)_i\pmod1\);
thus \(\|r\|_\infty<\delta\). On real periodic vectors,
\(L=-6I+S+S^{-1}\) with \(S\) the cyclic shift. Its inverse exists and
\[
 \|L^{-1}\|_{\infty\to\infty}=1/4,
\]
because \((-L)^{-1}=\tfrac16\sum_{j\ge0}[(S+S^{-1})/6]^j\)
has nonnegative entries and every row sum is \(1/4\). With
\(\varepsilon=L^{-1}r\) put \(p_i=z_i-\varepsilon_i\pmod1\).
Then \(Lp=0\pmod1\), i.e. \((p_i,p_{i-1})\) is a true \(m\)-periodic
orbit of the bare difference cat \(B=\begin{pmatrix}6&-1\\1&0\end{pmatrix}\)
on \(\mathbb T^2\). The uniform shadow error is \(<\delta/4\).
It is unique within \(\delta/4\) of \(z\): the difference of two such
shadows would have real lifts of size at most \(\delta/2\); applying \(L\)
gives integers of modulus at most \(4\delta<1\), hence zero. Invertibility
over the reals then kills the difference. Even for a fixed fine modular
force vector \(\nu\), different admissible starting differences may
give different shadows: on a nonempty fiber they form one translate
of the subgroup of the \(g_{N,m}^2\) bare periodic **grid** differences,
since \(r\) is fixed on that fiber. The shadows themselves need not
be grid points.

Thus the unphased trace can be studied in small, nonoverlapping
shadow classes of periodic difference orbits, with a precise very small
**additive** discarded error. The theorem does not evaluate phases
inside or between those retained tubes, identify them with actual
individual quantum eigenphases, prove a CUE law, or separately control
non-invariant injectivity or primitive-rotation selectors.

## Open paths: a uniform approximation of the whole quantum channel

Keep both endpoint double labels free, and consider \(m\) genuine edges.
Restrict all \(m-1\) **interior** times to be clean. The resulting signed
transfer \(V^{(m)}_{\rm clean}\) is a matrix on doubled coordinates; with
the usual vectorization these are the Hilbert–Schmidt coordinates of
matrices. There is the operator estimate
\[
  \|(U_N\otimes\bar U_N)^m-V^{(m)}_{\rm clean}\|_{2\to2}
              \le (1+q_N)^{m-1}-1 .                               \tag{3}
\]
Indeed for a prescribed nonempty set \(S\) of bad interiors the same
product of open cluster transfers and untouched unitary powers has
operator norm at most \(q_N^{|S|}\), with no circle trace factor and
no special full-set case. Expand the clean indicators. More strongly,
the **sum of operator norms** of all discarded exact censored-profile
transfers is at most \([1+(N+1)q_N]^{m-1}-1\), by exactly the same
additional value-count and inversion as in (1). At \(m=1\) (3) is exact
with zero error. There is no assumption that the truncated map is positive,
completely positive or trace preserving.

If viewed as a map on \(N\times N\) complex matrices, the error in
diamond norm (arbitrary ancilla and trace-norm input) is at most \(N\)
times (3). For any linear map \(\mathcal E\) the Hilbert–Schmidt
operator norm of \(\mathcal E\otimes I\) equals that of \(\mathcal E\).
A rank-one unit trace-norm ancilla input \(|u\rangle\langle v|\) has
left and right ancillary Schmidt supports of dimension at most \(N\)
each. Applying the map on the system preserves these respective ancillary
supports, giving output rank at most \(N^2\), so its trace norm is at most
\(N\) times its Hilbert–Schmidt norm. Decomposing all inputs into rank-one
singular terms gives the claim, uniformly in ancilla dimension. The
universal factor \(N\) need not be improved in complete generality
(matrix transpose realizes it); no sharpness for this physical truncation
is claimed.

For such a clean open history solve
\(-6\varepsilon_i+\varepsilon_{i-1}+\varepsilon_{i+1}=r_i\) at all interior
times, with \(\varepsilon_0=\varepsilon_m=0\). The Dirichlet inverse
has sup norm at most \(1/4\) by the same Neumann series (the two endpoints
are held at zero). As on the circle, subtracting this correction gives
an **exact bare difference segment with the same two coordinate endpoint
differences**, within \(\delta/4\) throughout, unique in that tube.
This is a norm approximation of unphased two-history propagation over long
times, not a long-time Egorov assertion about every individual quantum path.
