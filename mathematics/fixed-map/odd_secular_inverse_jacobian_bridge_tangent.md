# Exact Jacobian, independent uniform-phase bridge, and uniform microscopic tangent conditioning

Companion to the preserved odd inverse theorem (TRACE-2072 candidate SHA256 92de4e77e66a28a3538a65149b06ecaf3aea849956925fed3d0ce3f3188db0ce). No randomization is inserted in the physical fixed map by these statements.

## 1. Exact Jacobian throughout the positive simplex

Use normalized node amplitudes A_i=|P'(z_i)|^{-1}/sum|P'|^{-1}, and edge weights A_i=B_{i−1}+B_i, sum B=1/2, in odd dimension N=2m+1. For 0=t_1<t_2<...<t_N<2pi take angular coordinates t_2,...,t_N, and probability coordinates A_2,...,A_N, with A_1=1−sum_tail A. Set C_N=prod_{r=1}^m(r−1/2)^2. In (1) of the inverse theorem let M_j=(−1)^j C(t_j) be its real Fourier column, M=[M_2,...,M_N] the invertible tail matrix, and a the tail column of A. Then M_1=−M a/A_1. For the uneliminated quantity F=sum M_j A_j,

  D_a F=M−M_1 1^T=M(I+a1^T/A_1),       det D_a F=det(M)/A_1,
  D_t F=R M diag(a),                    det R=C_N,

where R is the blockwise derivative matrix of the sine/cosine pairs, each block determinant omega². The rank-one determinant follows from 1+sum(a)/A_1=1/A_1. Thus the implicit derivative D_t a=−(D_aF)^{-1}D_tF gives the exact positive volume Jacobian

  |det D_t a|=C_N prod_{j=1}^N A_j.                                  (J)

For gap coordinates g_j=t_{j+1}−t_j, j=1,...,N−1, the triangular angle-to-gap determinant has magnitude one. The map B->A on the full N-space is I plus cyclic shift, determinant 2 in odd dimension; in coordinates total sum and tail the total-sum factor is 2. Hence its determinant on the respective affine tail coordinates is one. Consequently |det D_g B_tail|=C_N prod A_j, and integrating on the gap simplex gives

  integral prod A_j dg_1...dg_{N−1} = 2^{−(N−1)}/[(N−1)! C_N],
  integral_{B>0,sum B=1/2} dB_tail / prod_j(B_{j−1}+B_j)
       = C_N (2pi)^{N−1}/(N−1)! = pi^{2m} binom(2m,m)/4^m.          (V)

The first integral follows from ordinary change of variables under the proved diffeomorphism; no bound away from the boundary is required. The second yields the volume of the angle simplex. Both use the coordinate measures indicated, not hypersurface Hausdorff measure (which would add a constant).

There is an exact flat coordinate as well. For L_j=log(A_j/A_1), j>=2, the usual softmax tail Jacobian is det D_L A_tail=prod_i A_i. Dividing (J) gives |det D_t L|=C_N constant everywhere. Thus the admissible log-ratio region (the log image of A) has finite Euclidean volume C_N (2pi)^{N−1}/(N−1)! even though it is unbounded: for example real two-point coalescence sends ratios relative to a site outside the pair to infinity. With p_j^{(r)}=A_j^r/sum A_i^r, r>0, the corresponding log ratios are r L_j, so the determinant is r^{N−1} C_N. Uniform independent angles push forward to flat measure on this finite-volume log region; this is a distinct coordinate description of the same reference law below.

## 2. Exact finite reference law: independent circle points are a nearest-neighbor hyperbolic-secant bridge in reciprocal edge coordinates

This is a comparator/finite exact distribution, **not** a model imposed on the native spectrum. Take N independent Haar angles and choose a prespecified original label as root, rotate it to zero, then order the other angles positively. Their joint density in the t-tail simplex is (N−1)!/(2pi)^{N−1}. In particular the anchoring is at an original labeled point, not at a sample chosen as a function of its neighboring gaps. Equation (J) gives the joint B-density as the reciprocal product in (V), divided by its integral.

For a fixed general total c=sum B (here c=1/2), choose x_1=0, x_j=log(B_j/B_1), j>=2, so B_j=c exp(x_j)/sum_l exp(x_l). Its projective-coordinate Jacobian is prod B_j/c: the tail derivative is diag(B_tail)−B_tail B_tail^T/c, and the rank-one determinant formula applies. Factor B_{j−1}+B_j = 2 sqrt(B_{j−1}B_j) cosh((x_j−x_{j−1})/2). Products cancel all B_j, giving the normalized density in x-tail proportional to

  prod_{j=1}^N k(x_j−x_{j−1}),       k(s)=1/[2 cosh(s/2)], x_0=x_N.

Equivalently, take N increments of density f(s)=k(s)/pi with respect to Lebesgue measure, condition on their total being zero using the usual density disintegration (the convolution f^{*N}(0) is positive and finite), integrate around the cycle starting at x_1=0, and normalize the exponentials as above. These give exactly the edge weights and hence A,p of the anchored independent-uniform roots in law, not just asymptotically. The last increment is the negative sum of the preceding N−1. Its conditioned bridge density is prod f(increments)/f^{*N}(0), without assigning positive probability to a continuous event.

Independent normalization: the real Fourier transform with phase exp(−i xi s) is khat(xi)=pi/cosh(pi xi), by u=exp(s) and Euler beta/reflection with a=1/2−i xi. Thus k^{*N}(0)=(2pi)^{-1} integral khat(xi)^N dxi = pi^{N−2} B(1/2,N/2)/2 (substitute tanh(pi xi)). The unnormalized B-simplex integral equals k^{*N}(0)/c by the same Jacobian. At c=1/2 and N=2m+1 this is exactly (V), independently confirming all constants.

## 3. Uniformly conditioned microscopic *linearization at the clock*

Choose the representative of an angular tangent with zero mean (equivalent modulo common rotation). At the N-clock define mean-zero q_j=N delta t_j/(2pi) and h_i=2N delta B_i. Logarithmic differentiation of the chord products, and the vanishing sum of the clock cotangents, give

  N delta A_j = delta log |P'(z_j)|^{-1}
              = (1/2) sum_{l!=j} cot(pi(j−l)/N) delta t_l
              = (h_{j−1}+h_j)/2.

The first equality uses the vanishing mean of the logarithmic derivatives over j, visible from oddness of the cotangent kernel. For the discrete Fourier convention exp(−2pi i k j/N), the unhalved cotangent convolution has symbol c_k=−i(N−2k) for 1<=k<=N−1. Indeed c_0=0 and multiplying i(z+1)/(z−1) by z^{-1}−1 gives −i(1+z^{-1}); summing this identity for z=e^{2pi i j/N}, j!=0, gives c_1=−i(N−2), c_k−c_{k−1}=2i at 2<=k<=N−1. It follows that the absolute Fourier multiplier from h to q is

  N |1+e^{-2pi i k/N}|/[2pi |N−2k|]
      = sin(pi x/2)/(pi x),       x=|1−2k/N|.

By elementary sinc monotonicity its range is within [1/pi,1/2], uniformly in all odd N and all nonconstant modes. Parseval gives (1/pi)||h||_2 <= ||q||_2 <= (1/2)||h||_2 at the differential level, with the same norm normalization on both sides. The coordinates here are normalized edge increments, not raw A increments, and the globally variable inverse is NOT claimed to be uniformly Lipschitz.

Even dimension is genuinely different: for N=4, roots {1,−1,e^{it},−e^{it}} with 0<t<pi have polynomial (z²−1)(z²−e^{2it}), and all four derivative moduli equal 2|1−e^{2it}|. The same constant normalized source weights therefore admit a continuum of distinct pinned spectra up to rotation (choose 0<t<pi/2). No even-dimensional inverse is asserted.
