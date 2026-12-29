# A dimension-free Hilbert–Schmidt mixing bound and a logarithmic library of true near-critical winding loops

Use the actual fixed-coupling zero-characteristic holonomies \(W_l=W_l(0)\) of the native kicked cat, \(N=41^n\), \(\tau=10^{-80}\), from the source `409f0374`. Throughout, \(\Pi(X)=\operatorname{tr}_N(X)I\), \(\operatorname{tr}_N=N^{-1}\operatorname{Tr}\); \(2\to2\) denotes the **operator norm of a map on the entire matrix Hilbert–Schmidt space** (unchanged if its inner product is normalized). \(K=1+10^{-62}\). All averages here are explicitly over winding indices; there is no alteration or randomization of the fixed Floquet operator \(U\).

**Actual strong mixing.** Let \(\Phi_R(X)=\mathbb E_{|l|_\infty\le R} W_l X W_l^*\) with uniform counting on the entire ordinary integer square. For any \(R=\lfloor b_N N^K\rfloor\), \(b_N\to\infty\) at most polynomial, and \(\Delta_N=N^{-10^{-65}}+\log(2+b_N)/\sqrt{b_N}\),
\[
                    \|\Phi_R-\Pi\|_{2\to2}\le C\sqrt{\Delta_N}.                    \tag{1}
\]
There is a fixed finite \(b_*\) so that already at \(R=\lfloor b_*N^K\rfloor\) the left side is at most \(1/8\) for all sufficiently large \(N\). This is genuine contraction of *all* traceless matrices, regardless of spectral rank; it does not follow from a generic operator-to-normalized-trace-norm statement. The proof uses the source's stronger covariance for arbitrary operator-norm tests.

**Small reusable physical library.** For every fixed \(D>0\), a sample of \(s=O_D(\log N)\) uniform distinct winding labels in this same \(b_*N^K\) square, without replacement, has probability at least \(1-O_D(N^{-D})\) to satisfy
\[
  \left\|s^{-1}\sum_{i=1}^s\operatorname{Ad}W_{l_i}-\Pi\right\|_{2\to2}\le\tfrac12.       \tag{2}
\]
In particular such a deterministic library exists at every sufficiently large tower level. A successful single library works on all directions, and all subsequent clock and interleaving tests, at once. The sample size is logarithmic, **not** dimension-independent or an asserted optimal lower bound.

**Accurate products and the actual canonical readout.** In independent draws from a successful fixed library, \(k=O_D(\log N)\) physical loop pulses produce a complete first-moment unitary design to error \(O(N^{-D})\) both in the unnormalized full trace-coordinate Gram operator norm and in diamond norm. Arbitrary fixed unitaries (including physical clock powers with arbitrary spacing) may be interleaved before, between, or after the draws. Alternatively, in the full square with \(b_N=N^\sigma\) for fixed \(\sigma>0\), a *fixed* \(k=k(D,\sigma,\tau)\) independent of dimension suffices. No 2-design in the unitary tensor-moment sense is proved. A product at the fixed fibre is the actual matrix product of its pulses, not necessarily the single geometric holonomy indexed by their sum.

In particular there is an honest reconstruction with error \(o(1)\) **after** the original Heisenberg-time canonical sum. If \(Y\) is the independent product, with \(k\) as specified below, then
\[
 \sum_m w(m/N)\,\Re\mathbb E\operatorname{tr}_N(Y^*U^mY U^{-m})
     = V_N+O(N^{-D}),\qquad V_N=\sum_m w(m/N)|\operatorname{tr}_N U^m|^2,            \tag{3}
\]
for the literal prescribed weight, using the same product law at **every** clock. The expectation is genuine shared-pulse, since the *same* \(Y\) occurs on both sides. Formula (3) includes the complete physical signed sum, but does **not** evaluate it. Replacing the two copies of \(Y\) by independent ones, independently rephasing fibres, or claiming the native \(U^m\) itself is a Haar draw is not justified.

## 1. A covariance-to-channel theorem valid in every matrix dimension

Let \(W\) be any random unitary in dimension \(N\), \(\Phi=\mathbb E\operatorname{Ad}W\). Suppose for every matrix \(M\) one has
\[
  \left|\mathbb E|\operatorname{Tr}(M W)|^2-\operatorname{tr}_N(MM^*)\right|
                  \le \varepsilon\|M\|_{\rm op}^2.                                    \tag{4}
\]
Write \(T=\Phi-\Pi\). For *every pair* of orthogonal projections \(P,Q\) (not required orthogonal to one another), with ranks \(r,s\),
\[
  |\operatorname{Tr}(P T(Q))|\le \min\{\min(r,s),\varepsilon\max(r,s)\}.               \tag{5}
\]
When either rank is zero there is nothing to prove. If \(r\ge s>0\), choose any isometry \(J:\operatorname{ran}Q\to\operatorname{ran}P\), extended by zero on the orthogonal complement of its domain. Let \(E_a\) run through the \(r^2\) standard shift-and-phase Weyls on \(\operatorname{ran}P\), zero-extended. This system exists in *every* dimension \(r\), not only the odd dimensions used by the physical quantization; ordinary discrete Fourier orthogonality gives its matrix Parseval identity. Apply (4) at \(M=J^*E_a\), whose operator norm is 1 and normalized squared HS norm \(s/N\). Cyclicity puts its trace in the \(P\) space: \(\operatorname{Tr}(J^*E_a W)=\operatorname{Tr}_P(E_a P W Q J^*)\). Parseval there gives
\[
 r^{-2}\sum_a|\operatorname{Tr}(J^*E_a W)|^2=r^{-1}\|P W Q J^*\|_{\rm HS}^2
                   =r^{-1}\|P W Q\|_{\rm HS}^2.
\]
Thus (4) multiplied by \(r\) yields the second bound in (5). For \(r<s\) take \(W^*\) and interchange \(P,Q\): the same (4) holds for the adjoint law by taking conjugates and the adjoint test, and \(\operatorname{Tr}P T(Q)=\operatorname{Tr}Q T^*(P)\). Also \(\operatorname{Tr}P\Phi(Q)\) and \(rs/N\) both lie in \([0,\min(r,s)]\) by positivity, unitality and trace preservation. This proves the first bound of (5). In particular (5) controls a pair of small subspaces at its *own rank scale*, not at the ambient dimension scale.

Here is the dimension-free extension of (5), which avoids logarithmic interpolation losses. Assume \(0<\varepsilon\le1\). For positive \(A,B\), split each in its own decreasingly ordered eigenbasis into the blocks with eigenvalue indices
\(I_i=\{2^i,\ldots,\min(2^{i+1}-1,N)\}\), \(2^i\le N\). Write \(A_i,B_j\) for the corresponding positive matrices, \(r_i=2^i\) for the upper block sizes (including the possibly short last block), and \(a_i=\sqrt{r_i}\|A_i\|_{\rm op}\), \(b_j=\sqrt{r_j}\|B_j\|_{\rm op}\). Each block after the first has \(a_i^2\le2\sum_{k\in I_{i-1}}\lambda_k(A)^2\), so \(\sum a_i^2\le3\|A\|_{\rm HS}^2\); similarly for B. Layer-cake the two finite spectral decompositions, \(A_i=\int_0^{\|A_i\|} P_t\,dt\), with the matching formula for \(B_j\). The ranks are bounded by \(r_i,r_j\). The right side in (5) is monotone in both ranks. It follows that
\[
 |\operatorname{Tr} A_i T(B_j)|\le a_i b_j\min\{2^{-|i-j|/2},\varepsilon 2^{|i-j|/2}\}.     \tag{6}
\]
The sum of this kernel over either index is \(O(\sqrt\varepsilon)\): split the two geometric series at \(|i-j|=\lfloor\log_2(1/\varepsilon)\rfloor\). The Schur bound on the resulting scalar matrix and Cauchy therefore give \(|\operatorname{Tr} A T(B)|\le C\sqrt\varepsilon\|A\|_{\rm HS}\|B\|_{\rm HS}\). For general complex matrices, write their Hermitian real and imaginary parts as differences of positive and negative spectral parts; the sums of the HS norms of these four parts are bounded by an absolute multiple of the respective original HS norms. Bilinearity and HS duality yield
\[
                         \|T\|_{2\to2}\le C\sqrt\varepsilon .                        \tag{7}
\]
The case \(\varepsilon=0\) follows directly from (5), or by applying (7) for every positive tolerance. No passage from entrywise error by a dimension-sized Schur factor is used.

Apply (7) to `409f0374` (1) for (1) above. For fixed \(b=b_*\) the proof of that source §2 gives the **quantitative** absolute covariance error \(C_1[N^{-\epsilon_0}+\log(2+b)/\sqrt b]\) whenever \(b\) exceeds a universal constant, even without taking \(b\to\infty\): the interior/covering square proof uses only \(q h_*\asymp b\), \(qu=\sqrt{q h_*}\), and positivity. Its constants are uniform in all such fixed \(b\), since one can take the uniform polynomial ceiling \(b\le N\) for large N. Take a sufficiently large but finite \(b_*\) and then sufficiently large \(N\); (7) is then at most \(1/8\). This extraction is from the quantitative proof, **not** from assuming the sharp window error tends to zero at a fixed inflation.

## 2. A self-contained logarithmic sparsification

On the traceless HS space of dimension \(d=N^2-1\), let \(Z_j\) be independent copies of \(\operatorname{Ad}W_l\) from the \(b_*\) box, restricted to this space, and \(P_0=\mathbb E Z_j\), \(\|P_0\|\le1/8\). For \(X_j=Z_j-P_0\) use the centered Hermitian dilation \(Y_j=\left(\begin{smallmatrix}0&X_j\\X_j^*&0\end{smallmatrix}\right)\), with norm at most two. In the expansion of \(\mathbb E\operatorname{Tr}(\sum_{j=1}^sY_j)^{2p}\), every word containing an index exactly once has zero expectation **as a matrix**, by conditioning on the other independent inputs. All other words contain at most \(p\) distinct indices. For \(s\ge2p\) their count is at most
\[
 \sum_{t=1}^p {s\choose t} t^{2p}\le(p+1){s\choose p}p^{2p}\le(p+1)(e s p)^p.
\]
Each remaining product trace has magnitude at most \(2d\,2^{2p}\). The even power of the Hermitian sum is positive and its trace dominates the operator norm to that power. Markov's inequality yields, for \(u>0\),
\[
 \Pr\left(\big\|s^{-1}\textstyle\sum_j X_j\big\|\ge u\right)
       \le 2d(p+1)\left(\frac{4ep}{u^2s}\right)^p.                                 \tag{8}
\]
Choose \(u=1/4\), \(p=\lceil(D+5)\log(2N)\rceil\), \(s=\lceil2000 p\rceil\). Since \(64e/2000<e^{-2}\), the failure bound is \(O_D(N^{-D})\). For large \(N\) the probability of distinct labels is at least \(1-\binom{s}{2}/|Q_R|\to1\). Conditional on this event the ordered list is uniform without replacement, and its failure probability is at most the unconditioned bound divided by that probability. On success the traceless restriction norm is at most \(1/8+1/4<1/2\), proving (2). The scalar/trace-free split is exactly reducing for each conjugation and its adjoint. This is a finite probabilistic existence and sampling proof, not an independence assertion about the classical timetable or the deterministic physical orbit.

## 3. Complete design and the actual shared-pulse signed readout

For the product of \(k\) independent draws let \(\Theta_k(X)=\mathbb E Y X Y^*\), allowing any fixed intervening unitaries. Independence composes the mean channels; all these factors preserve the scalar and trace-free spaces, and arbitrary fixed conjugations have norm one in HS. Hence \(\|\Theta_k-\Pi\|_{2\to2}\le\rho^k\) if the averaged pulse factor is bounded there by \(\rho\). The same holds for the adjoint channel. Take \(\rho=1/2\) for a successful library. For full-box \(b_N=N^\sigma\), choose any fixed \(\beta<\min(10^{-65}/2,\sigma/4)\), then (1) gives \(\rho\le N^{-\beta}\) for all sufficiently large dimensions.

For explicit normalizations the unnormalized Choi matrix of \(\Theta_k\) is \(J(\Theta_k)=\mathbb E|\operatorname{vec}Y\rangle\langle\operatorname{vec}Y|\), with \(J(\Pi)=I_{N^2}/N\) in the same vectorization convention. Rearrangement of entries preserves Frobenius norm, whence
\[
 \|J(\Theta_k)-I/N\|_{\rm op}\le\|J(\Theta_k-\Pi)\|_{\rm HS}
             =\|\Theta_k-\Pi\|_{\rm F,super}\le N\rho^k .
\]
The unitary change to ordinary coordinates \(X\mapsto(\operatorname{Tr}(V_a X)/\sqrt N)_a\) is an isometry for the unnormalized matrix HS norm. Thus in *unnormalized* coordinates \((\operatorname{Tr}(V_a Y))_a\) the full Gram error from identity is at most \(N^2\rho^k\). This is an amplified **full** Gram estimate, distinct from the original operator-norm quadratic tests. The diamond-norm difference of the channels is at most \(N\rho^k\): tensoring the HS operator by the identity on any reference space preserves its HS operator norm. A unit rank-one input \(|u\rangle\langle v|\) is supported on reference Schmidt subspaces of dimensions at most \(N\) on each side, which may be different. The output is between spaces of dimension at most \(N^2\), so its trace norm is at most \(N\) times its HS norm. A singular value decomposition gives the bound for every trace-norm-one input, without any restriction on the ancillary dimension.

For every physical unitary \(Z\) this also gives
\[
 \left|\mathbb E\operatorname{tr}_N(Y^* Z Y Z^*)-|\operatorname{tr}_N Z|^2\right|\le\rho^k,
\]
by (normalized) HS Cauchy applied to the adjoint channel; no matrix-dimension factor is needed here. Use \(Z=U^m\) at the actual clocks. The bounded compactly supported weight has \(\sum_m|w(m/N)|=O(N)\), so (3) incurs only \(O(N\rho^k)\) total error. To meet all the displayed design and canonical tolerances it is sufficient to take \(k\ge(D+3)\log_2 N\) at fixed \(b_*\) and the successful logarithmic library, or any fixed integer \(k>(D+3)/\beta\) at polynomial inflation. No claim is made here that the resulting bounded echo expectation has the value needed for BGS/Sine2 at the literal pin.
