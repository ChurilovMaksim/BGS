# The hidden paired physical port reaches its full leading joint dimension

Use the genuine static zero-pin packet, four centred endpoints, separately prepared opposed open transfers, exterior access, and quantifiers of 2e48b148, with one unchanged isometric logical input at every port. Write \(p=C N^{-\eta}\), \(0<\eta\le1/2\), for the paired calibrated trace bound in 6ec47d08 (5). Fix ANY \(0<\alpha<\eta\). Then one can simultaneously use a physical winding alphabet \(|\mathcal A|=N^{\alpha+o(1)}\) and a single logical **quantum** dimension
\[
 q\ge c_0 N^{1-\alpha}(\log N)^{-12},
\]
with one common input subspace, a fixed local decoding instrument, the same exact zero symbol on that entire subspace, and local diamond error \(O((\log N)^{-3})\), uniformly for every word of windings. In particular both the lower alphabet exponent and the sum of the two dimension exponents are explicit. In the interior \(\alpha+\beta<1\), \(\beta>0\), one may instead take \(q\asymp N^\beta\) with a polynomially small error. Nothing claims the bare trace estimate at all \(\alpha\ge\eta\).

For \(m\) ports in the genuine all-resolutions packet \(m\asymp\log(q_h w)/\log N\), there are a single common outer instrument/recovery, a genuine classical alphabet of static twists \(\mathcal C\) including zero and an unknown outer logical system of dimension \(Q\), such that, **uniformly in all allowed integral lengths**,
\[
  \log |\mathcal C|\ge (\alpha-o(1))m\log N,\qquad
  \log Q\ge (1-\alpha-o(1))m\log N .
\]
The worst-case final joint trace-norm error, including any external quantum reference, is at most \(C\exp[-c m\sqrt{\log\log N}]\). The hidden twists still agree with the zero coarse exterior in the prescribed experiment; a quantum payload is put into the prepared ports, not smuggled into their classical static value. At zero the joint recovery is exact. This leading sum cannot be improved: even allowing arbitrary collective common readout, for any such isometric physical encoding with classical failure at most \(u\) one necessarily has \((1-u)|\mathcal C|Q\le N^m\). This is leading optimality for the hidden classical–quantum tradeoff at the stated paired physical windows; not a capacity theorem for the uninterrupted dynamics, not an optimal classical exponent over all observables, and not a spectral BGS/Sine law.

**1. Common subspace compression rather than paying a full Frobenius rank.** Choose \(s=\lfloor N^\alpha\rfloor\), and first use an intermediate Haar orthonormal frame \(J_K\) of size \(K\), with \((s+1)K\le N\). Apply the pin-preserving Gram calculation of 2e48b148 §1 at these sizes BEFORE its choice of powers. It gives one common realization and at least \(s/2\) retained slots with \(B_i=U_iJ_K\) and pairwise orthogonal isometries \(V_i\), including the exact \(V_0=B_0\). For each retained slot the positive error operator \(D_i=(B_i-V_i)^*(B_i-V_i)\) satisfies
\[
    0\le D_i\le4I_K,\qquad K^{-1}\operatorname{Tr}D_i\le C_1 s(p+K/N)=:\mu .
\]
Here the expectation of the *total* Frobenius loss is bounded before expurgating letters. Do not equate this averaged error with the OP error.

We prove the elementary simultaneous compression needed for all these noncommuting matrices. Let \(A_1,\ldots,A_s\) on \(\mathbb C^K\) lie between zero and \(4I\) with normalised trace \(\le\mu\). For \(q\ll K\), \(\log(2s)\ll K\), there exists a SINGLE isometry \(R:\mathbb C^q\to\mathbb C^K\) such that
\[
    \max_i\|R^*A_iR\|_{op}\le C_2\{\mu+(q+\log(2s))/K\}.                 \tag{1}
\]
Here and below constants are absolute in the concentration argument. In the eigenbasis of a fixed \(A_i\) write a uniform unit vector as the normalised standard complex Gaussian. Its squared coordinate magnitudes before normalization are independent mean-one exponentials \(E_j\). The denominator \(S=\sum E_j\) is \(<K/2\) with probability \(\le \exp[-(\log2-1/2)K]\). For eigenvalues \(a_j\le4\),
\[
   \mathbb E\exp(\tfrac18\sum a_j E_j)
   =\prod(1-a_j/8)^{-1}\le\exp(K\mu/4).
\]
Consequently the uniform quadratic form exceeds \(4\mu+16y/K\) with probability at most \(e^{-y}+e^{-(\log2-1/2)K}\). For a Haar \(R\), each fixed \(Rv\) has exactly this uniform law. Take a Euclidean \(1/4\)-net of the complex unit sphere of \(\mathbb C^q\) of size \(\le9^{2q}\) by the elementary disjoint radius-\(1/8\) ball volume argument. Choose \(y=\log(4s)+2q\log9\). A union bound over the net ALL matrices at once has positive success probability because \(q+\log(2s)=o(K)\). For a positive form the full maximum is at most twice its maximum on the net, by two applications of the operator norm bound to the difference of the quadratic evaluations. This proves (1); no independence between the tested directions or the matrices is required.

Apply (1) with \(A_i=D_i\) and freeze the common smaller frame \(J=J_KR\), with orthogonal reference isometries \(V_iR\). The maximum OP error on this shared subspace, squared, is at most
\[
 C_3\{s p+sK/N+(q+\log(2s))/K\}.                                         \tag{2}
\]
If two retained arrays or a retained array and zero had been identical, (2) tending to zero would contradict their orthogonal targets, so there are indeed \(\gg s\) distinct retained letters. For the leading boundary take \(K=\lfloor N/(s(\log N)^6)\rfloor\) and \(q\) the largest power of two not exceeding \(K/(\log N)^6\). Then \((s+1)K\le N\), and \(s p\ll(\log N)^{-6}\), \(q/K\le(\log N)^{-6}\), \(\log(2s)/K\ll(\log N)^{-6}\); (2) is \(O((\log N)^{-6})\). For the polynomial interior, choose \(q\asymp N^\beta\) a power of two and an intermediate exponent strictly between \(\beta\) and \(1-\alpha\); every term of (2) is then polynomially small. By the actual local four-chart error bound, including the small physical lift and the unaltered interior windings, the isometry at EACH actual word is projectively within \(e_N=O((\log N)^{-3})\) of \(V_iR\) in the boundary choice. The setup of 2e48b148 §2 gives the factor \(2e_N\) in the logical diamond norm, \(e_N^2 I\) as the wrong-flag effect, genuine Cartesian injectivity and exact zero. The selected frame and readout do not depend on \(h,w\). A constant or label separately reassigned logical subspace would not suffice.

**2. Uniform all-length reliability while losing a vanishing fraction of both rates.** Write \(\theta=(\log\log N)^{-1/2}\), for \(N\) so large that \(0<\theta<1/10\). For the Hamming code choose distance \(d_C=\max(1,\lfloor\theta m\rfloor)\); its greedy code containing zero has size at least \(|\mathcal A|^{(1-\theta)m}2^{-m}\). For the quantum code take \(d=\max(1,\lfloor\theta m\rfloor)\). If \(d=1\) simply use the full space \(Q=q^m\), with no correcting promise. Otherwise \(\theta m\ge2\), and take \(k=\lfloor(1-4\theta)m\rfloor\ge(1-5\theta)m\), \(Q=q^k\). The primary finite stabilizer existence criterion of KKKS, Lemma 30 (8), as given exactly in 2e48b148 §3, holds uniformly: its left side is at most \(2^m q^{m+k+2(d-1)}\le2^m q^{(2-2\theta)m}\), strictly below \(q^{2m}-1\) for all these \(m\) once \(q^\theta>4\). Thus the quantum code corrects arbitrary maps supported on \(t=\lfloor(d-1)/2\rfloor\) slots. Both \(t+1\) and \(\lceil d_C/2\rceil\) are at least \(\theta m/4\), including the distance-one cases. Now apply the exact positive wrong-effect tensor bound and the low-support quantum map cancellation from 2e48b148 §3. They give a joint error no more than
\[
     2^{m+1}(e_N^2)^{\lceil d_C/2\rceil}
       +2^m(2e_N)^{t+1}
     \le C\exp[-c m\sqrt{\log\log N}].
\]
In particular no union bound over all possible input quantum states or independence of the errors on an entangled state is being assumed. The bounds on \(k/m\), on \(\log q=(1-\alpha)\log N-O(\log\log N)\), and on the Hamming code give the stated two rates, even if \(m\) remains bounded. At fixed polynomial slack and code distances a fixed fraction of \(m\), the stronger reliability exponent \(cm\log N\) of the predecessor is available instead; it is not also asserted at the present zero-slack leading face.

Finally take any common receiver and the maximally mixed \(Q\)-dimensional logical payload for each classical symbol \(x\). Its state before measurement in the \(N^m\)-dimensional physical tensor space is \(P_x/Q\) with a rank-\(Q\) projector, because the encoder is isometric and each actual physical transfer is unitary. If \(F_x\) is the receiver's effect for that symbol, \(1-u\le\operatorname{Tr}(F_x P_x)/Q\le\operatorname{Tr}(F_x)/Q\). Summing \(\sum_x F_x\le I\) proves the dimension ceiling. A fixed receiver ancilla initially independent of \(x\) only induces a POVM on that same physical space. This converse does not apply to a different experiment giving the receiver a separate twist-dependent side channel.
