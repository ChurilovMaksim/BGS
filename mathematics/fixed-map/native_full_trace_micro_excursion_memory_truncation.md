# Exact signed renewal of the full native Heisenberg trace, with polylogarithmic micro-excursion memory

**Registry:** BGS-TRACE-1284.

**Theorem.** Let (Q_N) be the literal four-copy tensor adjoint at the distinguished fixed physical twist (ordinary or its exact bare conjugate); alternatively let (C_G=P_G Q_N P_G) be the exact broad physical Green total compression on its range. Write (C_{
m full}) for either of these actual contractions, with both known fixed permutation invariants (W) reducing it. Let (P) be an exact microscopic total projection containing w=0, supported in bandwidth (R\le N^a) covered by the independently audited complete microscopic ordinary norm mixing theorem; for the broad compression choose (P\le P_G). On (W^\perp) split into the small range (P'=P-P_\pi) and its orthogonal complement inside the relevant full space. In this orthogonal decomposition write
\[
                     C_{\rm full}|_{W^\perp}
                        =\begin{pmatrix}A&B\\ C&D\end{pmatrix}.
\]
Here (A=P'C_{\rm full}P') is exactly the true microscopic complement compression. All blocks have ordinary op norm ≤1, and (A)'s actual powers obey
\[
                 \|A^k\|\le C_0\exp[-c_0k/(\log N)^6].
\]

For every fixed (A_*>0) there is an integer (K=O_{A_*}((\log N)^7)) such that uniformly on any fixed Heisenberg band (m\asymp N),
\[
 \boxed{\quad
  \operatorname{Tr} C_{\rm full}^m
    =2-m[z^m]\log\det\left(I-zD-
                    \sum_{k=0}^{K-1} z^{k+2} C A^k B\right)
                                      +O(N^{-A_*}).\quad}               \tag{1}
\]
The determinant is on the actual orthogonal **outside-micro** range and its logarithm is the normalized analytic branch equal to 0 at z=0 (or formal power series). No approximation of the outside blocks is used. For the unmonitored fixed-twist choice (C_{\rm full}=Q_N), the left side is exactly (|\operatorname{Tr}U_N^m|^4). For the broad Green choice it is that entire true monitored signed trace.

The polynomial memory on the right contains only completed visits of at most K consecutive microscopic dates between outside dates. Thus all histories of the full signed trace which contain even **one longer consecutive microscopic dwell**, and the all-microscopic nonscalar histories, may be removed collectively with arbitrary inverse-power error. This covers low incidence as well as high incidence of micro visits and does not assume access, independence, positivity of signed path amplitudes, or that microscopic trajectories have large probability. It is a direct exact reduction of the unmarked fixed-twist quartic statistic (or entire broad total transfer) to the remaining outside-heavy/rapidly-switching complement. It does **not** evaluate that complement, the second-moment canonical BGS target, or all-twist data without a separate exact lift comparison.

## 1. Schur complement and uniform analytic truncation on a near-unit circle

The actual W complement is reducing because (Q_N) is unitary and fixes both permutation vectors, and the projections P and P_G contain them and are orthogonal (if present). Restrict to this complement. Put (T=(\log N)^6), and
\[
  R_A(z)=(I-zA)^{-1}=\sum_{k\ge0}z^k A^k ,
             \qquad R_{A,K}(z)=\sum_{k=0}^{K-1}z^k A^k .
\]
The true microscopic norm mixing proves absolute op convergence of the series in (|z|<\exp(c_0/T)). On the full disc (|z|\le\rho_N=e^{-1/N}), its memory tail is bounded by
\[
                  \|R_A(z)-R_{A,K}(z)\|
                            \le C T e^{-c_0 K/T}.           \tag{2}
\]
This follows by the ordinary geometric summation of the actual power estimate, with constants independent of r,N and of the particular allowed P. It is crucial that this is ordinary norm mixing, not only microscopic trace convergence (which would not bound these mixed-memory operators).

For clarity in this section denote the bottom-left block by C_out if it could be confused with C_full. Exact block Gaussian elimination of (I-z C_{\rm full}|_{W^\perp}) gives
\[
 \begin{split}
  \det(I-z C_{\rm full}|_{W^\perp})
       &=\det(I-zA)\det S(z),\\
          S(z)&=I-zD-z² C_{\rm out} R_A(z) B .
 \end{split}                                                           \tag{3}
\]
All blocks act on their exact physical orthogonal finite subspaces. For |z|<1 both the full matrix and I−zA are invertible by contractivity and norm Neumann series. Schur block inverse gives (S(z)^{-1}) as exactly the bottom-right block of ((I-zC_{\rm full}|_{W^\perp})^{-1}); hence
\[
                      \|S(z)^{-1}\|\le(1-|z|)^{-1}
                                            \le C N\quad(|z|\le\rho_N).
\]
No control of the resonance spectrum of the outside complement is assumed. Define the polynomial
\[
              S_K(z)=I-zD-z² C_{\rm out}R_{A,K}(z)B.
\]
By (2) and ordinary bounded block norms,
\[
             \|S^{-1}(S_K-S)\|
                                 \le C N T e^{-c_0K/T}
\]
uniformly in the entire disc. Choose (K=\lceil C_{A_*} T\log(2+N)\rceil) with fixed large enough coefficient so this is less than 1/2 and smaller than (N^{-A_*-7}). Then (S_K) is invertible throughout the closed disc by the exact factorization (S_K=S[I+S^{-1}(S_K-S)]). Both log determinants have analytic branch zero at z=0. The uniformly convergent operator logarithm series on the latter I+small gives
\[
      \log\det S_K-\log\det S
                                   =\operatorname{Tr}\log(I+S^{-1}(S_K-S)).
\]
This identity follows also by exponentiation and uniqueness of the normalized branch. The dimension is at most (N^4), so the absolute difference is at most (C N^5 T e^{-c_0K/T}) in the entire near-unit disc. Thus Cauchy bounds its mth coefficient multiplied by m by
\[
          C m\rho_N^{-m} N^5 T e^{-c_0K/T}
                                   =O(N^{-A_*})
]
uniformly m∼N, at the chosen (or slightly enlarged) K. The exact elementary trace identity (-m[z^m]\log\det(I-zT_0)=\operatorname{Tr}T_0^m) applies to any finite matrix (T_0) (eigenvalues algebraic, or derivative of the norm-convergent log series near zero). The microscopic contribution (|\operatorname{Tr} A^m|\le N^4 C e^{-c m/T}) is itself smaller than any inverse power on the band. Restoring the exact two invariant eigenvalues on W, using (3) and the truncated log estimate proves (1).

This proof works equally for a full finite *contraction*, in particular the exact broad Green monitor, provided it contains the same P and invariant W. Indeed (P'C_{\rm full}P'=P' Q_N P') for both choices. It is not a claim based on an unknown spectrum of the complement. If another finite broad truncation of an actual lifted all-twist transfer is already compared in ordinary norm to these micro blocks and has exact reducing invariants, the same argument applies to it under those separately verified hypotheses; no such transfer identity is assumed here.

## 2. Exact interpretation as coherent signed deletion of long completed microscopic dwells

For clarity, the right side of (1) is not a hypothetical approximate classical kernel. As formal power series write
\[
       \mathcal R_K(z)
               =zD+\sum_{k=0}^{K-1}z^{k+2} C_{\rm out} A^k B .
\]
Every matrix product here is exact finite quantum evolution with genuine orthogonal micro/outside range insertions, and all relative directions are included. The ordinary formal logarithm near zero gives
\[
    -m[z^m]\log\det(I-\mathcal R_K(z))
        =m\sum_{j=1}^m\frac1j
                            [z^m]\operatorname{Tr}(\mathcal R_K(z)^j).  \tag{4}
\]
There is no assertion that the path coefficients are nonnegative, and no absolute summation is used. Each factor in the product describes either one outside-to-outside clock D, or an excursion leaving the outside range (B), spending k internal A clocks in the true microscopic range, and returning outside (C_out). That excursion has k+1 consecutive microscopic label dates and k+2 total steps. The coefficient m/j accounts for the possible marked cyclic origins in the original m-step trace.

Here is the exact counting verification also when histories are cyclically periodic. Expand the full trace over binary choices of microscopic and outside orthogonal projections at each of the m labeled dates. Restrict to histories with exactly j outside dates and at least one outside date. Cyclic rotation preserves their signed traces, since it is ordinary finite matrix trace and follows their compatible block dimensions. Counting the histories with an additional distinguished outside date in two ways, each original labeled history contributes j choices, while rotating a distinguished date to origin gives m times the sum over histories whose origin is outside. Periodic words pose no exception because the distinguished index is itself one of the m labeled positions, so both counts retain the same multiplicities. The outside-origin histories with j outside dates have exactly the sequence of j blocks in (4) when each intervening microscopic run has length ≤K. Thus multiplying by m/j recovers precisely the full coherent signed sum of those original labeled histories with that bound on every microscopic run. Terms all outside correspond to j=m, all factors D. Purely microscopic nonscalars are exactly the separate trace of A^m in (3); the two known fixed invariants belong to microscopic W and contribute exactly two before any splitting.

If (K\ge m), all possible dwell lengths are recovered and (4) plus \(\operatorname{Tr}A^m\) is the full exact trace by the block identity. For the smaller (K=O((\log N)^7)), the difference represents **all** mixed histories containing at least one longer consecutive small-range run, and the exact analytic estimate in §1 makes their coherent total arbitrary inverse-power small even if the overall microscopic incidence is small. This is in contrast to the previous high-density mark result, which required many active dates; the two reductions cover different sectors. No commutation of microscopic projection with Q or independent phase cancellation is assumed. The difficult remaining contribution in (1) consists of cycles staying outside most of the time or returning often with individually short microscopic excursions. The true broad Green and fixed distinguished twist problems reduce to estimating precisely these effective outside cycles, not to an estimate just on the isolated microscopic spectrum.
