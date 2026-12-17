# Finite CUE plateau covariance and comparison at \(41^{33}\)

Let \(H\) be Haar unitary of dimension \(N\), and write \(Z_j=\operatorname{Tr}H^j\). For positive integers \(j,k\ge N\),
\[
 \operatorname{Cov}(|Z_j|^2,|Z_k|^2)
  =N^2\mathbf 1_{j=k}-(N-|j-k|)_+.
\]

The CUE eigenangle process is determinantal with projection \(P\) onto Fourier modes \(0,\ldots,N-1\). Its Laplace transform for a multiplication operator \(F\) is \(\det[1+P(e^F-1)P]\) on the range of \(P\). This follows by integrating the squared Fourier Vandermonde and expanding the two determinants. The fourth joint cumulant for signed frequencies \((j,-j,k,-k)\) therefore comes from the ordered nonempty block partitions of the four labelled positions in the logarithmic determinant. A partition into \(r\) ordered blocks has coefficient \((-1)^{r-1}/r\). Its trace is the number of initial Fourier indices whose successive translations by the block sums stay in \([0,N-1]\), namely the positive part of \(N\) minus the span of the partial sums.

No block can be a singleton, because its translation has modulus at least \(N\). The single block contributes \(N\). For two blocks of size two, the pair partition \((j,-j)|(k,-k)\) contributes \(-N\) after summing the two orders. The pair partition \((j,-k)|(k,-j)\) contributes \(-(N-|j-k|)_+\); the remaining partition has a same-sign block and contributes zero. The fourth cumulant is consequently \(-(N-|j-k|)_+\). After centering the square-product moment, the sole extra term is the crossed covariance pairing \(N^2\mathbf 1_{j=k}\). This uses rotational invariance, which kills unbalanced pairings, and the same projection formula for \(\mathbb E|Z_j|^2=N\) for \(j\ge N\). All positions are labelled, including when \(j=k\).

For \(w(x)=16(1-4|x-3/2|)_+^2\), nonnegative weights and the plateau support give the exact variance identity
\[
 \operatorname{Var}V_N(H)=N^{-2}\sum_j w(j/N)^2
  -N^{-4}\sum_{j,k}w(j/N)w(k/N)(N-|j-k|)_+.
\]
For \(N=41^{33}=4a+1\), the weights occur in two copies of \(16(4i-1)^2/N^2\), \(i=1,\ldots,a\). Sums of powers give
\[
 \mathbb E V_N(H)=\frac83-\frac{32}{3N^2}+\frac8{N^3}<\frac83,
 \qquad \operatorname{Var}V_N(H)\le\frac{512}{N^6}\sum_{i=1}^{a}(4i-1)^4<\frac{128}{5N}.
\]
Both comparisons are strict rational checks at this dimension. The proven physical lower bound is \(L=3668326628445241703/1278400500000000000\). Since \(L-\mathbb E V_N(H)>0.20279\), Cantelli's inequality yields
\[
 \mathbb P_{\rm CUE}\{V_N(H)\ge L\}<4\cdot10^{-51}.
\]
This compares a deterministic finite-dimensional physical value with the upper tail of the random finite CUE benchmark. It is not a probability assertion about the physical map, and it gives no claim about the infinite fixed-strength spectral limit. The calculation does not assume independence of the post-Heisenberg traces; their nonpositive squared-modulus covariance is accounted for.

For the determinantal Laplace-transform framework, see A. Soshnikov, [Determinantal random point fields](https://arxiv.org/abs/math/0002099), *Russian Math. Surveys* **55** (2000). Exact finite replay: `computations/verification/replay_native_n33_cue_plateau_tail.py`.
