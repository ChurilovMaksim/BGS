# Two-sided local covariance for independent literal closed-pulse probes

**Native companion to logarithmic-clock block Krylov recovery (TRACE-2035).** Take the same fixed zero-characteristic \(U_N=e^{iN10^{-80}A_N}M_N\), on \(N=41^n\). Let \(J=J_N\to\infty\) with \(J\le c\log N\), for the coarse native one-body regime of TRACE-1914/2033. A deterministic family of at most \(C_1J\) subspaces \(S_\alpha\subset\mathbb C^N\) may depend on the passive map, not on the probe draws. Suppose \(\dim S_\alpha\le C_2N/J\); this includes all fixed-buffer coarse spectral cells needed by the companion Krylov frame construction, by covering larger angular arcs in the one-body estimate. Let \(q=\lceil C_2N/J\rceil\) (increase \(C_2>0\) if necessary), \(r=\lceil Rq\rceil\), with \(R\) a sufficiently large **fixed** constant. For all sufficiently large \(N\), independently draw \(r\) copies \(Y_j\) of the actual closure-conditioned physical pulse of [TRACE-2011, §1, (2)](native_short_closed_pulse_full_weak_spectral_law.md) at the same coupling, on one predetermined unit input \(v\). Put \(W=\sqrt{N/r}[Y_1v,\ldots,Y_rv]\).

With probability at least \(1-CJ^2/N\) simultaneously for every stated subspace,
\[
  \frac12 I_{S_\alpha}\ \le\
   (P_{S_\alpha}WW^*P_{S_\alpha})|_{S_\alpha}
      \ \le\ 2I_{S_\alpha}.
\]
In particular the deterministic two-sided-frame block Krylov theorem applies to these **native** probes, not just external random phases. Each fixed schedule of these events holds eventually almost surely along the tower under arbitrary cross-dimension coupling. This does not claim that a single shared pulse acting on \(r\) deterministic inputs has the same concentration.

## 1. Fixed balanced moments give a useful column-norm tail

Pad each \(S_\alpha\) deterministically to dimension \(q\) and denote its projection by \(P\); padding is possible since \(J\to\infty\). A bound on the larger subspace restricts to the smaller one. For a single pulse let
\[
        a=\sqrt N\,Yv,\qquad Z=\|Pa\|^2.
\]
TRACE-2011 (2), a uniform tensor **operator norm** comparison, implies for each \(1\le k\le4\) and every fixed \(A>0\) that
\[
 \mathbb E Z^k=N^k\frac{q(q+1)\cdots(q+k-1)}{N(N+1)\cdots(N+k-1)}+O_A(N^{-A}).
\]
Indeed expand the \(k\)-th power in an orthonormal basis of the range of \(P\). There are at most \(q^k\) matrix coefficients, each multiplied by \(N^k\); both losses are polynomial and are absorbed by the available errors at **fixed degree**. The resulting Haar expression is the beta moment of \(N\) times the projected squared length of a Haar column (equivalently sum the Dirichlet moments of TRACE-2011 (3)). The same comparison gives, uniformly over deterministic unit \(u\),
\[
 \mathbb E|\langle a,u\rangle|^2=1+O_A(N^{-A}),\qquad
 \mathbb E|\langle a,u\rangle|^6\le 6+o(1).
\]
The covariance operator therefore differs from identity by \(o(1)\) after projection.

Expanding the fourth central moment from the displayed raw moments and absorbing the fixed polynomial factors into the error gives
\[
 \mathbb E(Z-q)^4=
 \frac{3q(N-q)\{2(N-2q)^2+q(N-q)(N+2)\}}
 {(N+1)(N+2)(N+3)}+O_A(N^{-A})=O(q^2).
\]
This particular *centered* expression is important: an uncentered fourth moment \(O(q^4)\) would not pay for all the samples. Markov's inequality and a union bound show
\[
      \max_{\alpha,j}\|P_\alpha\sqrt N\,Y_jv\|^2\le2q
\]
except with probability at most \(C Jr/q^2=O(J^2/N)\). No independence of the various spectral windows is used.

## 2. A real sample-covariance theorem, with its hypotheses checked

We use the isotropic upper-covariance bound of K. Tikhomirov, *Sample covariance matrices of heavy-tailed distributions*, IMRN 2018, 6254–6289, [published DOI](https://doi.org/10.1093/imrn/rnx067); the explicit primary locator is [arXiv:1606.03557, Corollary 2, printed p. 3](https://arxiv.org/pdf/1606.03557#page=3). Its application here is only to ordinary independent real vectors. For \(r\ge2d\) independent copies of a centered isotropic real \(d\)-vector with bounded sixth directional moment, outside an event of probability \(1/d\) their sample covariance differs from identity in operator norm by at most
\[
       C\left(r^{-1}\max_{j\le r}\|X_j\|^2+\sqrt{d/r}\right),
\]
where \(C\) depends only on the fixed directional moment bound. In particular no subgaussian tail or growing-degree design property is being assumed for the native law.

For each projected sample insert an independent auxiliary uniform fourth root \(\omega_j\) and take the real vector
\[
   T_j=\sqrt2\,(\operatorname{Re}(\omega_j P a_j),
                      \operatorname{Im}(\omega_j P a_j))\in\mathbb R^{d},
       \qquad d=2q .
\]
This uses a deterministic orthonormal coordinate basis of the padded space. The expectation is zero. For any complex unit \(u\) identified with its real and imaginary parts, averaging over \(\omega_j\) makes the second moment in the corresponding real direction exactly \(\mathbb E|\langle Pa_j,u\rangle|^2\). Hence its real population covariance \(\Sigma\) has \(\|\Sigma-I\|=o(1)\) uniformly over the prescribed spaces. The sixth directional moment is bounded since \(2^3\mathbb E|\langle Pa_j,u\rangle|^6\) is bounded uniformly. Whiten **in the proof only** by setting \(X_j=\Sigma^{-1/2}T_j\). The vectors for a fixed \(P\) are independent identically distributed, centered, exactly isotropic, and have a uniformly bounded sixth directional moment after whitening as well. On the good norm event from §1, \(\|X_j\|^2\le 8q\) uniformly for large \(N\).

Apply the cited corollary separately to the at most \(C_1J\) padded subspaces. Its additional failure probability is at most \(C_1J/(2q)=O(J^2/N)\); intersect with the norm event, without conditioning when invoking the corollary. Choose the fixed \(R\ge4\) so large that \(C(8q/r+\sqrt{2q/r})\le1/4\). Undo deterministic whitening. Because \(\|\Sigma-I\|=o(1)\), the real sample covariances of the \(T_j\)'s then lie between \(\tfrac12 I\) and \(2I\). Finally for every complex unit \(u\), summing the real quadratic forms at \(u\) and \(iu\) and dividing by two yields exactly \(r^{-1}\sum_j|\langle Pa_j,u\rangle|^2\). This last event does not depend on the auxiliary phases: multiplying any sample by a scalar phase leaves its rank-one projector unchanged. Thus the same probability statement is true of the literal frozen pulse columns, with no change to the actual cross-return data. Since \(\sum_n (\log(41^n))^2/41^n<\infty\), first Borel–Cantelli gives the claimed tower event.

**Scope.** The argument supplies the formerly missing *upper* local frame, as well as a lower one, for independent native preparations, using only balanced degrees \(1\) through \(4\). The deterministic recovery uses the same columns at all passive clocks and the full cross-channel matrices; closed-pulse preparation duration is not counted as passive observation time. No eigenvector-dependent probes, randomization of the passive map, uniform claim over adaptively selected spaces, CUE comparison, or microscopic BGS limit is obtained here.
