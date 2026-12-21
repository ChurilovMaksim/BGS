# Fixed-grid energy defect and the filtered-field form-factor bound

**BGS-TRACE-1004, deterministic implication.** The one-sided weak-limit conclusion is consistent with the previously registered plateau-deficit criterion (see `physical_native_plateau_deficit_7power.md`); the additional statements here are the fixed-grid energy identity, its one-threshold criterion, and an independent filtered-field proof. Consider any \(N\) phase labels on a circle of unfolded length \(N\). Suppose their empirical process seen from a uniformly random origin converges vaguely in law to the stationary intensity-one Sine₂ process. No claim is made here that the literal fixed map has this weak limit. For the canonical nonnegative squared tent \(w\) on \([5/4,7/4]\), with real Fourier transform \(f=\operatorname{Re}\widehat w\), one has \(\liminf V_N\ge8/3\).

More precisely, for a unit-bin grid with phase \(u\), let \(B(K,u)\) consist of all labels in bins of occupancy exceeding \(K\). For any subset use the original ambient \(N\) in \(V_N(A)\). For every fixed \(K\),
\[
 V_N-8/3=V_N(B(K,u))-\beta_K+o_K(1)
\]
uniformly in \(u\); \(\beta_K\ge0\) is the stationary sine-process energy of the points in overfull bins and \(\beta_K\to0\). Thus a negative canonical subsequential deficit for the native map would rule out weak Sine₂. The statement says nothing about whether that deficit occurs.

## Positive energy decomposition

Let \(f_N\) be the periodization of \(f\) with period \(N\). Poisson summation gives
\[
 V_N(A)=N^{-2}\sum_{m\in\mathbb Z}w(m/N)
              \Big|\sum_{x\in A}e^{2\pi imx/N}\Big|^2
       =N^{-1}\sum_{x,y\in A} f_N(x-y)\ge0 .
\]
Since \(f(u)=O((1+u^2)^{-1})\), the noncentral aliases contribute only \(O(N^{-1})\) to any subset energy. If \(G(K,u)\) is the good complement, each bin contributes at most \(K\) good labels, so each bad point sees \(\sum_{y\in G}|f_N(x-y)|\le CK\). In particular
\[
 |V_N-V_N(G)-V_N(B)|\le CK|B|/N .
\]
For random uniform grid phase \(u\), \(\mathbf E_u |B|/N=\mathbf E_X[n_X\mathbf 1_{n_X>K}]\), where \(n_X\) is the occupancy of \([X,X+1)\) at a uniform origin. This count converges in law and both means equal one. This gives ordinary (linear) uniform integrability, and for fixed \(K\) its tail expectation converges to the sine-process value. Multiplication by \(K\) then tends to zero as \(K\to\infty\), because the limiting count has finite second moment. No quadratic uniform integrability is presumed for the original finite processes.

## Good and mixed local tests; deterministic grid

For a fixed \(K\), first truncate \(f\) to a compact distance test and anchor one label against a continuous compact test of integral one under a uniform unfolded origin \(X\). If the grid phase is independent uniform, the relative phase \((u-X)\bmod1\) is independent of the shifted process. The local good–good functional is bounded and a.s. continuous under the limiting process: no point hits a random bin boundary. The localized mixed bad–good functional is bounded by \(C_{K,R}\) times the raw local count when anchored at the bad point, hence uniformly integrable. The good tails are \(O(K^2/R)\); the mixed tails are \(O(K/R)\) per anchored bad point in mean. This gives convergence of both the good and mixed energy terms for fixed \(K\).

To fix the phase uniformly, consider any deterministic sequence \(u_N\). The joint law of \((\Xi_N-X,(u_N-X)\bmod1)\) is invariant under translation by one of the first factor with the phase fixed. A subsequential joint limit therefore has Sine₂ marginal, uniform phase, and conditionally invariant process laws. Sine₂ is mixing under unit translation: the cross sine-kernel entries between distant bounded windows vanish, and the local Laplace expansions factorize by their uniform Hadamard bound. The resulting ergodicity makes its invariant law extreme, so the conditional laws equal Sine₂ for almost every phase. This gives precisely the product limit needed above for every sequence \(u_N\), hence uniformity.

## The baseline and the remaining energy

The full sine-process distinct ordered pair intensity is \(1-\operatorname{sinc}^2(\pi u)\), bounded by one. Its off-diagonal \(f\) integral is zero: \(\int f=w(0)=0\), and
\(\int f(u)\operatorname{sinc}^2(\pi u)\,du=\int w(s)(1-|s|)_+\,ds=0\).
The diagonal term is \(f(0)=\int w=8/3\). Subtracting the good and mixed limits gives the displayed identity with the stationary bad-bin energy \(\beta_K\).

Its nonnegativity follows by restricting the stationary thinned process to intervals of length \(L\), taking the expectation of the nonnegative \(w\)-weighted squared Fourier sum divided by \(L\), and letting \(L\to\infty\). The pair expression has the triangular boundary factor \((1-|u|/L)_+\), so dominated convergence applies using the full sine-process pair intensity and integrable \(f\). The same domination and the finite almost-sure count in each bin show \(\beta_K\to0\). Since the observed bad energy is nonnegative, the one-sided lower bound follows. For any one fixed \(K\), full convergence to \(8/3\), conditional on weak Sine₂, is equivalent to convergence of \(V_N(B(K,u))\) to \(\beta_K\). A positive excess can survive weak convergence through the energy of small dense clusters.


## Filter formulation without choosing cells

The lower bound also has a direct Parseval proof. Choose the Fourier convention with
\[
 \psi(u)=e^{3\pi i u}\operatorname{sinc}^2(\pi u/4),\qquad \widehat\psi=\sqrt w .
\]
Then \(\psi\in L^1\cap L^2\), \(\int|\psi|=4\), and \(|\psi|\le1\). Periodize it at \(N\) and define \(Z_N=\sum_{y\in\Xi_N}\psi_N(X-y)\) for uniform unfolded origin \(X\). Exact Fourier Parseval gives \(V_N=\mathbf E|Z_N|^2\). Smooth compactly supported truncations of this filter converge in distribution to the corresponding Sine₂ filters. The discarded absolute tail is uniformly bounded in mean by \(\int_{|u|>R}|\psi(u)|\,du\), using random origin and exactly unit intensity before the limit, and the same bound holds for Sine₂. Hence \(Z_N\) itself converges in law to the full sine-process filter \(Z\), whose squared expectation is \(8/3\) by the same diagonal and compact-fourier-support cancellation. Portmanteau for \(|Z_N|^2\) now gives the lower bound. For every fixed \(A\), convergence of the bounded continuous truncation also gives
\[
 V_N-8/3 =
 \mathbf E[(|Z_N|^2-A)_+]-
 \mathbf E[(|Z|^2-A)_+]+o(1).
\]
Thus the full limit is equivalent to uniform integrability of the filtered energy; the fixed-cell formulation above additionally locates the possible defect. For the sine process, \(|\psi|\le1,\int|\psi|=4\) and the determinantal bound \(\rho_k\le1\) give the exponential-moment envelope \(\mathbf E e^{t|Z|}\le \exp(4(e^t-1))\).
