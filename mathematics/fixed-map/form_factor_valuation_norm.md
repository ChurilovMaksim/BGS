# An exact good-place norm readout from a block of Laurent form factors

Claim: **BGS-TRACE-381**.

Let \(K\) be any nonarchimedean absolute-valued field with residue characteristic zero or a prime \(p\ge N\). For \(N\ge2\) take arbitrary \(z_1,\ldots,z_N\in K^\times\), repetitions allowed, \(G=\lfloor N^2/4\rfloor\), any integer \(M\ge1\), and \(F_m=(\sum_i z_i^m)(\sum_i z_i^{-m})\). Then
\[
  \max\!\left(1,\max_{M\le m<M+G}|F_m|^{1/m}\right)
   =D:=\max_{i,j}|z_i/z_j|.
\]
All real roots on the left are taken after applying the absolute value. No field extension, completeness, discretely valued hypothesis, or choice of roots of the nodes is needed.

**Proof.** The ultrametric inequality always gives \(|F_m|\le D^m\), which suffices if \(D=1\). Otherwise select nodes \(z_{\max},z_{\min}\) of largest and smallest modulus. Both \(a_i=z_i/z_{\max}\) and \(b_i=z_{\min}/z_i\) lie in the valuation ring, and \(a_i b_i\) has norm \(D^{-1}<1\). Their nonzero residue supports \(I,J\) are disjoint and nonempty. The reduction of \((z_{\min}/z_{\max})^mF_m\) equals \(\sum_{i\in I,j\in J}(\bar a_i\bar b_j)^m=\sum_{\ell=1}^s c_\ell w_\ell^m\), grouping distinct nonzero products; \(s\le |I||J|\le G\). If all reductions vanished for the block, the first \(s\) equations would form an invertible Vandermonde matrix on \((c_\ell w_\ell^M)_\ell\). Thus every integer multiplicity \(c_\ell\) would vanish in the residue field, whereas their sum \(|I||J|\) does not: each of \(|I|,|J|\) is between 1 and \(N-1\). Hence some normalized factor is a unit, giving \(|F_m|=D^m\).

This strengthens integrality: if all factors in the block are integral at a good place, **every** ratio is a unit there. The condition on all good primes cannot be extended to every small residue characteristic with arbitrary repeated nodes. In characteristic \(p\le N-1\), \(p\) copies of an indeterminate \(T\) and \(N-p\) copies of \(1\) give \(F_m=(N-p)^2\) for *all* \(m\). Even in characteristic zero take the corresponding nodes \(T=p^{-1/(M+G)}\) in a finite extension of \(\mathbb Q_p\); \(F_m=p^2+(N-p)^2+p(N-p)(T^m+T^{-m})\) is integral for the whole block, yet \(D>1\). This is arithmetic information about the input nodes; it neither assigns p-adic valuations to arbitrary complex numbers nor determines the ordering of a physical spectrum.
