# Exploratory checkpoint — actual strong holonomy design vs the passive fixed pin

Exact independent analytic and finite replays of 409f0374 and d77a9a9c passed (bb03e87f,2bacc322f). This note is a continuation, not a new numbered result.

The strong actual unweighted box covariance yields, also for the true spectral basis ψ_i of U, a rank-scaled identity. Test with diagonal independent unit phase matrices to obtain
\[
  \mathbb{E}_{l\in Q_R}\sum_i|\langle\psi_i,W_l\psi_i\rangle|^2
  =1+O(\Delta_N).
\]
Thus the average normalized-HS mass of the full stationary projection of W_l is (1+O(Δ_N))/N (simplicity FM008). More generally apply ordinary rank-d Weyl Parseval to op-bounded tags supported on any physical rank-d projection E to get
\[
  \mathbb{E}_l\|E W_l E\|_{\rm HS}^2=d^2/N+O(d\Delta_N).
\]
This holds for arbitrary actual moving spectral packets, with error relative to their own rank rather than forcing them to be small. These are useful but do not evaluate the scalar.

For the literal unmodified propagator, exact holonomy covariance gives
\[
  Q^mW_l=W_{B^m l},\qquad Q=\mathrm{Ad} U.
\]
Thus the complete averaged true holonomy echo identified by the amplified design is the *same-label* correlation of W_l with W_{B^m l}. The two factors are not independent samples of the loop library. The physical quasi-invariance of the compatible trace field on each B-orbit also gives exactly Tr(W_{B^j l}U^m)=Tr(W_l U^m). This identity provides at most logarithmically many repeated labels in polynomial winding boxes and cannot amplify the entropy-emission gain to defeat the larger aperture exponent identified in the prior checkpoint.

A concrete arithmetic obstruction to the naive centrality argument: for any nonzero integer l the quadratic irrational eigenbasis has |l_ul_s|≥c. If |l|≤N^C, then |B^m l|≥c lambda^{m}/N^C for positive m. Hence no nonzero label can put both ends of a Heisenberg covariance pair into any two polynomial winding boxes where lower classicality or upper nearcritical anti-centrality are controlled. Reduction of a giant actual winding modulo N does not preserve W_l; only the bare Weyl/cat algebra has this periodicity. TRACE1305's jointly balanceable rectangle product and its delayed OTOC do not apply to the cross-time pair here.

The true homoclinic base displacement of each polynomial l approaches zero under the forward stable dynamics after O(log N) steps; essentially all of the length-m trajectory is therefore shadowing the exact pin. Uniform all-compatible or all-Bloch adjoint transfer estimates cannot be imported as mixing of fresh independently chosen symbolic dates of this conditioned history. Likewise independently sampled same-fibre loop products are genuine measurement designs, but if inserted as a pure change of frame at every clock edge, the adjacent endpoint conjugations cancel exactly in the product and leave the original deterministic signed sum. No passive phase randomization follows.

A proof of actual same-label long-clock correlation at the required additive o(1/N) scale remains the missing assertion. No improved unweighted V_N, pointwise strict trace power saving, or fixed-physical asymptotic falsifier is claimed.
