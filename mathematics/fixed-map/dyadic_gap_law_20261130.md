# An explicit dyadic nearest-neighbor law

For the [same signed dyadic quantization and shrinking-coupling regime](capped_window_count_transfer_20261130.md) \(N=2^a\to\infty\),
\[
 |\tau_N|N^{3/2}(1+\log N)^{1/4}\longrightarrow0 ,
\]
choose one eigenlevel uniformly, counting multiplicity, and let \(G_N\) be the unfolded forward gap to the next eigenlevel in cyclic order. Then \(G_N\) converges in distribution to the probability measure
\[
 \frac12\delta_0+\frac14\delta_1+\frac18\delta_2+
 \frac1{16}\delta_3+\frac1{32}\delta_4+\frac1{32}\delta_6 .
\]
This is a level-centered law, not the uniform-origin window law. In particular it is not asserted at fixed nonzero coupling.

## The law at an occupied dyadic site

Write \(I(z)=\mathbf 1_{\{u(z)\equiv3,5\bmod8\}}\) on \(\mathbb Z_2\), with any value at the single point zero, and let \(A\) be Haar-uniform. Every odd integer with residue 3 or 5 modulo eight is occupied, even after a common integer shift of the pattern. Therefore the next occupied site is at most six lattice steps away.

To find its law given \(I(A)=1\), condition on \(A\bmod32\). Of the seven consecutive positions \(A,A+1,\ldots,A+6\), at most one is a multiple of eight. Every nonmultiple of eight has valuation at most two, so its mark is already determined by the residue mod 32. The one possible multiple of eight has conditional mark probability \(1/2\): for a nonzero residue modulo 32 its valuation is three or four and the remaining odd-part bits are uniform, while for residue zero write it as \(32\) times a Haar variable. Hence the following exact enumeration suffices. Even in a row without a multiple of eight, the two values of the extra bit are counted with equal weights.
~~~text
For r = 0,...,31 and e = 0,1:
    I_e(j) = e if 8 divides j,
             otherwise 1 if odd_part(j) mod 8 is 3 or 5, and 0 otherwise.
    If I_e(r) = 1, record the first h in 1,...,6 with I_e(r+h) = 1.
~~~
The records for \(h=1,2,3,4,5,6\) are \(16,8,4,2,0,2\), totaling 32. At a typical **level** of the double lattice, exactly one of the two tied levels at a site has a zero forward gap, while the other has the displayed occupied-site gap. This yields the claimed mixture.

## From the bare finite spectrum to the lattice law

The [bare proof](capped_window_count_transfer_20261130.md#the-limiting-dyadic-lattice) gives \(O(N2^{-\ell})\) missing or defective sites, where \(\ell=\lfloor(a+1)/2\rfloor\). It also bounds the total number of level insertions or deletions needed to replace the bare sites by twice the projected allowed pattern by \(O(N2^{-\ell})\): an occupied site of multiplicity \(m\ne2\) costs \(|m-2|\le(m-2)^2\), and each unoccupied allowed site costs two. Each insertion or deletion changes at most three terms in the unnormalized sum of a bounded gap test, including the circular seam. (All intermediate spectra have at least two levels once \(N\) is large.) Dividing by \(N\), this costs \(O(2^{-\ell})\) for fixed bounded tests.

The allowed pattern itself contains every odd site of residue 3 or 5 once \(\ell\ge3\), so its positive gaps are at most six. For uniformly sampled site \(j\), couple \(j\bmod N\) to \(A\bmod N\); the allowed marks of \(j,\ldots,j+6\) match those of \(A,\ldots,A+6\) outside a probability \(O(2^{-\ell})\) by the finite-residue comparison. In a double lattice the unnormalized sum of gap tests divided by \(N\) is the uniform-site average of \(I(j)[f(0)+f(h_j)]\), putting the expression to zero at an unoccupied site. The finite projected pattern therefore has the claimed limit, with the same normalization as the true bare law.

## Transport handles sorted gaps and ties

The [capped transport](capped_window_count_transfer_20261130.md#a-finite-comparison-for-arbitrary-unitaries) provides a bijection between the \(N\) bare and \(N\) kicked levels such that the mean cost \(\epsilon_N=N^{-1}\sum_i\min(1,d_i)\) tends to zero. Here \(d_i\) is unfolded circular distance and \(J=N\). Fix \(0<\eta<1/2\). Remove the at most \(N\epsilon_N/\eta\) matched pairs with \(d_i>\eta\), from both spectra. For large \(N\) at least two pairs remain. The union of the remaining pairs' shortest joining arcs has length at most \(N\eta<N\), so choose a seam outside it. In the resulting real interval the retained pairs have ordinary distance at most \(\eta\). Sorting both lists preserves this bound index by index: from any bijection within \(\eta\), the number of points below any threshold in either list bounds the number below the threshold enlarged by \(\eta\) in the other. Each aligned cyclic gap, including the seam gap, then differs by at most \(2\eta\).

For a test \(f\) with \(|f|\le1\) and Lipschitz constant at most one, removing the pairs changes the two sums divided by \(N\) by at most \(6\epsilon_N/\eta\) in total. The remaining sorted comparison costs at most \(2\eta\). Take \(N\to\infty\) and then \(\eta\downarrow0\). This proves weak convergence of the kicked gap law to the bare limit without inferring any level-centered claim solely from a uniform-origin weak convergence.

## Two-site occupancy check

For comparison with independent thinning, let \(h\ne0\) be an integer and \(t=v_2(h)\). For the limiting occupancy marks,
\[
 \mathbb E[I(A)I(A+h)]=
 \begin{cases}
  1/4,&t=0,1,\\
  1/2-(3/2)\,2^{-t},&t\ge2 .
 \end{cases}
\]
For odd \(h\), exactly one of \(A,A+h\) is odd. Conditioning its odd value on a residue mod eight, the even variable has mark probability \(1/2\): either divide its valuation one or two and use the free next bits, or treat residue zero as a multiple of eight times a Haar variable. This gives \(1/4\). For \(t\ge1\), if \(v_2(A)\ge t\), divide both values by \(2^t\) and use the odd-lag answer. If \(v_2(A)=t-1\), the two odd parts differ by \(\pm2\bmod8\), so their two allowed residue sets intersect in one class. If \(v_2(A)=t-2\ge0\), they differ by four and the sets are disjoint. For \(v_2(A)\le t-3\) the marks agree. Weight these cases by \(\Pr(v_2(A)=j)=2^{-j-1}\), giving the formula.
