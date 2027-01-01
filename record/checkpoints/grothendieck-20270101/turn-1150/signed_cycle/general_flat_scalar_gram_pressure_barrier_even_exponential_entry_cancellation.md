# Pressure barrier: a flat scalar Gram with exponential off-diagonal cancellation and local Fourier smoothing can retain a Heisenberg-order coherent spike

This auxiliary exact finite construction shows why genuine anti-fiber UNI and even stronger entrywise estimates, together with global squared pressure and the exact unweighted Fourier bound, do not by themselves imply the desired native Half. It is not a realization by the literal BGS orbit potential, clock covariance, or all-time multiplicative primitive table.

Let N grow, let M_N be odd and exponentially large in N, put D=M_N², and work on G=(Z/D)² with coordinates z,w. Write e_D(x)=exp(2pi i x/D), c_w=e_D(w²). The odd cyclic quadratic Gauss sum has all Fourier magnitudes sqrt D: square the modulus, write difference r=w-w', and sum over w'; invertibility of 2 modulo odd D leaves exactly r=0, hence squared magnitude D. No primality needed.

Define a flattened scalar amplitude matrix

```
A(z,w)= Z^-1/2 [D^-1 e_D(zw) + sqrt(N) D^-3/2 c_w],
Z=1+N/D+2 sqrt(N) D^-3/2.
```

The two terms have squared norms 1, N/D and inner product sqrt(N)D^-3/2 (sum over z forces w=0 and c_0=1). Accordingly sum_{z,w}|A|²=1 exactly. Moreover every modulus lies between D^-1(1−sqrt(N/D))/sqrt Z and D^-1(1+sqrt(N/D))/sqrt Z, exponentially close to flat. In particular not even nonuniform action amplitudes are needed for this barrier.

## 1. Full Fourier bound and uniform near-grid smoothing

Let T(k,l)=sum_{z,w} A(z,w)e_D(kz+lw). Exact summation in z gives

```
T(k,l)= Z^-1/2 [e_D(-kl) + 1_{k=0} sqrt(N/D) sum_w c_w e_D(lw)].
```

Thus |T|<=1+sqrt N<N for sufficiently large N, and away from the single sparse subgroup k=0 we have |T|²=Z^-1, differing from one exponentially little. On that subgroup |T|²<=C N.

To make this subgroup genuinely sparse in the integer b-coordinate exactly as native compatible boundary nodes, choose (k,l)=(b_1-M_N b_2 modD, b_2 modD). This is an invertible modular coordinate change. The subgroup k=0 has minimum nonzero centered separation >=M_N: if b_2 is not divisible by M_N, the first coordinate M_N b_2 has centered modulus >=M_N; otherwise the second coordinate has centered modulus >=M_N unless both zero. Its lifted lattice in Z² has the same spacing.

Hence on any polynomial square in b of side B growing faster than sqrt N and far smaller than M_N, only one exceptional node may occur. The uniform square average of |T|² differs from 1 by O(N/B² +N/D). For smooth Schwartz windows uniformly over centers, separated lattice point counting bounds the weighted exceptional sum by O_w(1+(B/M_N)²), giving the same estimate up to the extra O(N/M_N²)=O(N/D). Thus the model obeys even stronger local quadratic smoothing than the relay scale B=N^(1+epsilon), and the exact global squared sum is one by Parseval. The full Fourier cap does not merely hold for a few centers.

## 2. Exponentially tiny signed difference correlations, but nonvanishing coherent sum

For v≠0 in the center subgroup, define

```
r(v)=sum_(z,w) A(z+v,w) conj A(z,w).
```

The chirp main term has zero center autocorrelation for v≠0 by w-summation. The rank-one perturbation is center-invariant and both mixed terms have the same w=0 inner product irrespective of v. Thus

```
r(v)= Z^-1 [N/D+2 sqrt(N) D^-3/2]     for every v≠0.
```

Each is exponentially small, and indeed constant positive across the entire large difference family. The normalized conditional center Gram also has exponentially small **relative** off-diagonal entries: for z≠z′,

```
|sum_w A(z,w)conj A(z′,w)| <= (N+2 sqrt N)/(Z D²),
sum_w |A(z,w) A(z′,w)| >= (1−sqrt(N/D))²/(Z D).
```

The cross terms in the Gram are controlled by the exact chirp Fourier magnitude. So the relative gap upper bound is O(N/D), exponentially stronger than any stretched-exponential scalar cancellation exp(-cN^beta), beta<1. The Gram is positive because it is an actual scalar matrix times its adjoint.

Yet

```
sum_w |sum_z A(z,w)|² = Z^-1 [1+N+2 sqrt(N/D)] = N+1+o(1).
```

Equivalently sum_{v≠0}r(v)≈N. It therefore has a nonzero normalized Heisenberg band contribution if the model is used consistently across a proportional number of clocks with D at the corresponding entropy scale. It respects the full Fourier cap (indeed stronger sqrt N), flat squared pressure, positive Gram, local smoothing, and even exponentially tiny complete signed correlations and relative off-diagonal Gram entries.

This example identifies the true missing gain: an operator/conditional Fourier estimate that destroys the coherent rank-one mode on the *entropy-normalized* scale, not merely per-fiber relative cancellation or individual complete-correlation deletion. It is not an adverse model respecting the actual scalar action's specific long-range conditional interaction, clock S-covariance, or exact all-time quantum determinant; those are precisely additional structures available for further native work.
