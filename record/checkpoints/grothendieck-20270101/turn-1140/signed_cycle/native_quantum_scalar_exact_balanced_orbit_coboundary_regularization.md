# Exact periodic quantum potential regularization by balanced frequency orbits

Literal scalar quantum potential psi(s,eta;x) defined by the absolutely convergent infinite-line tree expansion §§73.2,74.1 of user relay SHA 285e599fed89355bf2b936c6c39a9d8c9435ea3515180d4ce72ff7a96d61b857. Use s=tau=10^-80, eta=1/N; all bounds also for real |eta|<=1. Main pin fa83288b1f7bf56c3998f97c3a9764f74e6e8ffb.

The original unbalanced Fourier regularity is only positive Holder (<1 at the best tree exponent). The exact periodic orbit action, however, has a **C^{1,alpha} cohomologous representative** for every fixed alpha<.998, retaining all quantum terms and the imaginary amplitude exactly.

## 1. Balanced integer orbit representatives

Let R=S^T, eigenvalues lambda,lambda^-1. Fix eigenprojections and corresponding nonzero real eigen-coordinates u(k),v(k) with u(Rk)=lambda u(k), v(Rk)=lambda^-1 v(k). For nonzero integer k both are nonzero and |u(k)v(k)|>=c>0, by the nonzero integer quadratic norm in Q(sqrt2). On each R-orbit choose one representative kappa with 1<=|u(kappa)|/|v(kappa)|<lambda², breaking the endpoint convention consistently. Then

```
|kappa| <= C inf_{j∈Z}|R^j k|,
|j(k)| <= C log(2+|k|), where k=R^{j(k)} kappa.
```

Indeed kappa has eigen-coordinates comparable up to fixed lambda², their product equals that of k, and each <=C sqrt(|u(k)v(k)|)<=C inf_j |R^j k|. Also |u(k)|,|v(k)| between c/|k| and C|k|, so their log ratio is O(log(2+|k|)); each R shift changes it by 2log lambda. Choose the reps symmetrically under k->-k (nonzero R-orbits cannot contain opposite vectors).

## 2. Half-span improvement of the true tree Fourier weight

The actual infinite-line tree expansion of psi has harmonics

```
k=sum_i R^{-t_i} n_i
```

with finite |n_i|<=C, number r of vertices and tree length L_T=sum_edges |t_i-t_j|. The occupied time span max t_i-min t_i<=L_T by the tree path joining extreme vertices. Choose integer q nearest its midpoint. Then |q-t_i|<=L_T/2+1, so

```
|R^q k|<=C r lambda^{L_T/2}, hence 1+|kappa(k)|<=C' r lambda^{L_T/2}.
```

Thus a balanced-frequency weight (1+|kappa|)^s costs only exp(s H L_T/2), rather than exp(s H L_T) of the original unbalanced Fourier weight. Here zero harmonic is included separately at weight one.

With nu=.999 H the source §81.3 gives tilted tree leaf summation edge bound 10^9, since each genuine infinite edge decays exp(-H|d|), and summing exp(-(H-nu)|d|) costs a fixed geometric sum. For every fixed derivative order j in eta, the polynomial factor from Q_T is O_j(r^{2j}), still summable after any fixed power of r. At literal tau=10^-80, the same Penrose tree series bound as (73.4) therefore proves, for each fixed s<2nu/H=1.998 and j>=0,

```
sum_{k≠0} |∂_eta^j psi_hat(s=tau,eta;k)| (1+|kappa(k)|)^s <= C_{s,j} tau
```

uniform real |eta|<=1. No averaging of amplitudes or dropping of higher-order vertices is used; sum of absolute tree contributions bounds the absolute Fourier series even if many trees give the same k.

## 3. Exact continuous coboundary

Let c_k=psi_hat(k) (including complex phase and amplitude), C_kappa=sum_{j∈Z}c_{R^j kappa}. Define the balanced representative

```
psi_bal(x)=c_0+sum_kappa C_kappa e(kappa·x),
where sum_kappa |C_kappa|(1+|kappa|)^s <= C_s tau, s<1.998.
```

Then psi_bal has uniform C^{1,alpha} norm <=C_alpha tau for every fixed alpha<.998 (choose 1+alpha<s). The weighted Fourier derivative and Holder difference estimate |e(h)-1|<=C_alpha |h|^alpha justify this directly. All fixed eta derivatives enjoy the same bound.

For each k=R^j kappa, j integer, the difference e(k·x)-e(kappa·x) telescopes as u_k(Sx)-u_k(x), where for j>0

```
u_k(x)=sum_{r=0}^{j-1} e(R^r kappa·x)
```

and for j<0 use the negative sum from r=j to -1. Thus ||u_k||infty<=|j|. The original source has positive unbalanced Fourier weight (e.g. power 1/2), so sum_k |c_k||j(k)|<infinity by the logarithmic height bound of §1. Set u=sum_{k≠0} c_k u_k, uniformly absolutely convergent, hence continuous. Direct summation gives the exact complex identity

```
psi(x)-psi_bal(x) = u(Sx)-u(x).
```

Optional stronger regularity: every intermediate R^r kappa between the balanced representative and k has norm <=C |k|, so the same argument gives u weighted Fourier summability of every exponent strictly smaller than any available unbalanced exponent (absorb the log height in the margin). In particular u can be chosen uniformly positive-Holder; its continuity already suffices for exact periodic invariance.

## 4. Dynamical consequence and limits

For every exact x∈Fix(S^m), the coboundary sum telescopes identically: sum_{t<m}psi(S^t x)=sum_{t<m}psi_bal(S^t x). The full all-time scalar quantum weight A_(m,N), including imaginary amplitude and bare chi, is unchanged. For compatible anti-periodic difference fibers, the sum of psi on each of the two argument orbits z+w and z-w also combines into the unchanged full period. Thus no modification of the actual unitary or randomization is involved.

The strict near-two regularity of the scalar potential representative is available despite the structural conjugacy's low spatial regularity. It is an exact dynamical normalization, not an ordinary smooth approximation with errors multiplied by exp(Hm).

For the temporal stable/unstable rectangle, the infinite telescoping coboundary also contributes zero: telescope over t=-T,...,T, leaving endpoint rectangles of u, each tending to zero by uniform continuity and the contracting leaf at the appropriate endpoint. Hence the UNI result and its exact Fourier orbit coefficient formula are unchanged.

This is useful for constructing differentiable conditional transfer observables. It does NOT imply that the bilateral double-leaf temporal distance itself is C^1 in all its variables: a growing leaf derivative can be balanced by only one contracting difference, leading to a critical sum. Nor does it prove the needed pressure-normalized anti-drive operator contraction or resolve the near-coincidence sector. It explicitly removes the prior obstacle of a merely Holder local scalar action representative, while retaining the exact all-clock model.
