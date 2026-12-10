# Which number fields admit logarithmic worst-case loss?

Claim: **BGS-TRACE-385**.

This refines the [quadratic-field example](adelic_sharpness_addendum.md)
without changing the local theorem or its error bounds. Let \(K\) be a
fixed number field of degree \(d=r_1+2r_2\), with \(r_1\) real places and
\(r_2\) complex places. Continue to write \(G=\lfloor N^2/4\rfloor\).

**Real places.** For \(N\ge3\), \(G\ge2\), so every block contains an
even \(m\). All \((z_i/z_j)^m\) at a real place are nonnegative then;
the largest is \(D_v^m\). Thus
\[
           D_v\le H_{v,M}\le N^{2/M}D_v
\]
for arbitrary real nodes of either sign. For \(N=2\) the separate
explicit \(O(1/M)\) bound in the main theorem applies. Combining with
the finite-place estimates gives a uniform \(O_N(1/M)\) absolute
global discrepancy over every totally real field. This order is sharp
over \(\mathbb Q\): if repeats are allowed, all nodes equal to 1 give
\(H_M^{\rm log}-h_{\rm ratio}=2\log N/M\) exactly. Even distinct rational
nodes can approach this same constant. Take the product \(L\) of primes
less than \(N\) (empty product 1), \(d_M=(LM)^3+1\), and
\(z_j=(d_M+jL)/d_M\), \(0\le j<N\). Every bad finite prime sees units,
and every good finite place has exact equality. At the real place
\(D=1+O_N(M^{-3})\) and for \(m\) in the window \(F_m=N^2+O_N(M^{-2})\)
(all factors \(z_j^{\pm m}=1+O_N(M^{-2})\)). The maximum is squeezed
between the \(M\)th term and the general upper bound, giving
\(H_M^{\rm log}-h_{\rm ratio}=2\log N/M+O_N(M^{-3})\).

**Fields with complex places.** For \(N\ge3\) and \(r_2>0\) there are
distinct \(K\)-valued configurations depending on \(M\) for which
\[
 h_{\rm ratio}-H_M^{\rm log}
       ={2r_2\over d}\,{\log M\over M}+O_N(1/M).
\]
To see this, retain the first node 2, put \(b=N-1\), and prescribe
\(\xi_{j,M}=\exp(2\pi i j/(bM))\) for the other \(b\) nodes at every
chosen complex embedding, and 1 at each real embedding. Choose each
\(z_j\in K\) within \(M^{-3}\) of its prescribed value simultaneously:
the image of \(K\) is dense in \(K\otimes_{\mathbb Q}\mathbb R
\simeq\mathbb R^{r_1}\times\mathbb C^{r_2}\), since a rational basis of
\(K\) becomes a real basis and rational coordinates are dense. For
large \(M\) the nodes are nonzero and distinct from one another (use
one complex place, where successive targets are separated by order
\(M^{-1}\)) and from 2.

At each complex place \(|z_j|=1+O(M^{-3})\), and
\(|z_j^{-1}-\xi_{j,M}^{-1}|=O(M^{-3})\) as well. Telescoping powers
through the window, using \((1+O(M^{-3}))^{M+G}=1+O_N(M^{-2})\),
gives errors \(O_N(M^{-2})\) in both the forward and the inverse cluster
sums compared with their ideal counterparts. The same calculation as
in the quadratic-field example gives
\(\log D_v-\log H_{v,M}=(\log M+O_N(1))/M\);
indeed \(\log D_v=\log 2+O(M^{-3})\). The real-place contribution is
uniformly \(O_N(1/M)\). All finite-place losses sum to \(O_N(1/M)\)
regardless of the approximants' denominators. Each complex place counts
with weight \(2/d\), which proves the assertion. This example does
not assert that \(2r_2/d\) is the *largest possible* leading coefficient.
For fixed \(N\ge3\) it distinguishes the worst-case **order** over fixed
fields: \(1/M\) for totally real fields and \(\log M/M\) for those with
a complex place. For \(N=2\) the worst-case rate is \(1/M\) regardless
of signature. No large-\(N\) physical limit is implied.
