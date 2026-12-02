# A finite physical negative result for the full original post-Heisenberg mask

The coupling stays literally \(\tau=10^{-80}\). Let \(w(t)=|\widehat b_*(t)|^2\) be the original weight in [the standalone problem](archive_continuation/pell/problem.md), §6, and \(W=\int_1^2w(t)\,dt>0\). No time in the open window \(N<m<2N\) is discarded. With the convention of [the exact signed reduction](post_heisenberg_signed_minor_reduction.md),
\[
  Q_N=\frac1{N^2}\sum_{N<m<2N} w(m/N)\bigl(|\operatorname{Tr}U_N^m|^2-N\bigr).
\]
For every one of the finite tower dimensions \(N=3^j,\ 8\le j\le81\) we have
\[
 Q_N<-0.42W. \tag{1}
\]
A more finely weighted bound below includes the next two finite dimensions: \(Q_{3^{82}}<-0.39W\) and \(Q_{3^{83}}<-0.08W\). At \(N=3^{81}\), in addition, the complete **signed distinct-primitive** orbit subtotal over displacements having *no* admissible 200-blank description anywhere is \(<-0.48W\) in the same \(N^{-2}\) normalization (the diagonal and same-cycle terms are excluded by definition). There is no claim of an infinite subsequence at fixed coupling. The small parameter in this proof is \(mN|\tau|\), which eventually grows when \(N\to\infty\).

## 1. Exact nonperturbative time bound from finite Weyl character covariance

Put \(K_m(N)=|\ker(S^m-I\bmod N)|\). On the ordinary odd discrete Weyl operator basis the bare metaplectic adjoint permutes labels exactly, so
\(|\operatorname{Tr}M_N^m|^2=K_m(N)\). For a Weyl word \(W_uM_N^m\) the same adjoint trace sums a character over the kernel and is either zero or \(K_m(N)\). In particular \(|\operatorname{Tr}(W_uM_N^m)|\le\sqrt{K_m(N)}\) at **every** Weyl word and time, including whether the return itself is scalar. Unfold the \(m\) actual kick exponentials in the absolute Wiener algebra of Weyl words. The total coefficient cost is at most \(e^t\) and the nonempty-word cost at most \(e^t-1\), where \(t=mN|\tau|\sum_k|\widehat g(k)|<2mN|\tau|\). Here \(g\) is the original ordinary midpoint symbol; its exact Fourier \(\ell^1\) norm is below 2. Hence
\[
 |\operatorname{Tr}U_N^m|\le e^t\sqrt{K_m(N)},\qquad
 |\operatorname{Tr}U_N^m|\ge (2-e^t)\sqrt{K_m(N)}
       \quad(e^t<2).                                                 \tag{2}
\]
In this tower \(t<4N^2\tau<0.008\). In the upper bound we use \(e^{2t}<1.017\), which follows directly by \(e^{0.016}\le(1-0.016)^{-1}\).

For \(N=3^j\), if \(4\nmid m\) then \(K_m(N)=1\) since the mod-3 bare map has order four with no nonzero vector fixed at shorter times. If \(4\mid m\) then \(K_m(N)=3^{2\min(j,1+v_3(m))}\). Indeed \(S^4-I=3C\) with \(C\) a 3-adic unit matrix, and for exponent \(a\), \(((I+3C)^a-I)/3^{1+v_3(a)}\) reduces to \((a/3^{v_3(a)})C\bmod3\) by binomial expansion and successive cubing. For all \(4\mid m\) in the open window, the scaled times and masses are therefore the ternary atoms
\[
 t_{k,d}=\frac{4k}{3^d},\quad
 \frac{3^d}{4}<k<\frac{3^d}{2},\quad 3\nmid k,\qquad
 N^{-2}K_m(N)=9^{1-d},\qquad 1\le d\le j.
\]
The remaining times contribute at most \(w(1)/N\) in normalized weighted mass. The rare high-weight atoms are explicitly retained; their counting fraction is not used as a substitute for their weighted contribution.

## 2. An independent exact enclosure of the original weight

The companion replay treats \(\widetilde w=(\phi*\phi)^2\); the common positive normalization \(1/(4I^4)\) cancels from every reported ratio. As \(\phi\) is even and decreasing in the absolute argument, \(\phi*\phi\) is even and decreasing for \(t\ge0\), by decomposition of each factor into superlevel symmetric intervals. On a rational grid of spacing \(1/800\), enclose each input \(\phi(u)=\exp[-1/(1-u^2)]\) by a positive Taylor series for the reciprocal and a geometric tail when the positive exponent is less than 16; for larger exponents the universal bracket \([0,10^{-6}]\) is sufficient. Convolution on each cell uses the products of endpoint lower and upper bounds for the two factors, valid in the nonnegative overlap when \(1\le t\le2\). Squaring these positive brackets and using monotonicity enclose the integral, the time moment, and atom evaluations. The first seven ternary layers are summed exactly with 547 atoms. A geometric majorant pays **all** deeper layers:
\[
 w(1)\sum_{d>7}9^{1-d}(3^d/4+1).
\]
This proves an upper ratio below \(0.558784\) for the normalized weighted bare sum at \(3^{81}\), and \(\int_1^2 t w(t)\,dt/W>1.074270\). Every smaller tower truncates the same atom series. Its remaining possible regular contribution and the open-window Riemann error each cost at most \(20/N\) relative to \(W\), using the certified \(w(1)/W<20\). Thus (2) and the rational inequality in the replay give (1) on the whole indicated finite range. No machine floating comparison is the test predicate.

The original symbol also satisfies the stronger rational upper bound \(\sum|\widehat g(k)|\le593/500\), summing absolute real and imaginary parts of its exact coefficient table. At \(N=3^{82}\) and \(3^{83}\) respectively,
\(2N^2\tau(593/500)<0.042,0.38\). Thus at the atom location \(t_{k,d}\) the multiplier \(e^{2mN|\tau|\sum|\widehat g|}\) in (2) is bounded by \(e^{a t_{k,d}}\) with \(a=0.042\) or \(0.38\), rather than paying a window supremum for all atoms. In the exact replay multiply each of the 547 original atom brackets by an upper rational Taylor enclosure for this factor; use \(e^{2a}\) only for the geometric tail and the regular times. The resulting upper bounds on \(Q_N/W\), including the original open-window Riemann loss, are below \(-0.39\) and \(-0.08\), respectively. These additional bounds concern the full original mask, not the no-200-blank subtotal, which was certified separately at \(3^{81}\).

### Finite Haar comparison at the same dimension

For genuine Haar CUE the same normalized statistic has mean zero. The [exact finite variance formula](post_heisenberg_signed_minor_reduction.md#2-haar-variance-and-the-continuum-weight), (2), gives
\(\operatorname{Var}_{\mathrm{Haar}} Q_N\le w(1)^2/N\): each nonzero pair of mask values has at least one endpoint in the support of \(w(m/N)\mathbf 1_{N<m<2N}\), and for each such endpoint the sum of coefficients in the two directions of time is at most \(2\sum_{d=1}^{N-1}(N-d)=N(N-1)\). Each squared nonnegative-mask difference is at most \(w(1)^2\); there are fewer than \(N\) endpoints, and the normalization is \(N^{-4}\). Chebyshev and the verified \(w(1)/W<20\) then give
\[
  \Pr_{\mathrm{Haar}}(Q_N\le-0.42W)
     <2300/N<6\cdot 10^{-36}\quad\text{at }N=3^{81}.
\]
This is a distributional comparison for one finite statistic, not a significance claim for an infinite subsequence or convergence to another local process.

## 3. Actual signed subtotal on the no-200-blank majority for the full window

For this section use \(N=3^{81}\), \(G_m=\operatorname{Fix}S^m\), \(D_m=|G_m|\), and the exact sector coefficients \(b(z)\) in the [odd-comb trace proof](../spectral_research/proofs/research_continuation_2026_10_20/odd_trace_and_algebraic_rigidity.md). For primitive endpoints \(R\) let \(A_R(v)=\sum_{z,z+v\in R}b(z+v)\overline{b(z)}\), let \(C(v)\) be its positive same-cycle contribution (the phase is cyclically invariant), and let \(A_{\rm dist}=A_R-C\). We first need a finite, actual sign-sensitive bound that is uniform over masks.

In the same plane Wiener expansion, each Weyl word collapses by exact covariance to one left Weyl translation followed by the bare metaplectic. The bare scalar sector is the normalized quadratic character \(D_m^{-1/2}e(NQ(z))\), since the metaplectic contour has a real quadratic generating function and computes the odd lattice action. Translating its first coordinate by \(u/N\) and multiplying by \(e(vQ)\) shifts the stationary Gaussian by a word-dependent amount. At its unshifted stationary point \(z=(q_z,p_z)\) the linear phase correction is \(e(vq_z-up_z)\). The Hessian and the resulting completion-of-square scalar are independent of \(z\). This exact Gaussian step can be done in the full plane sectors as in the trace proof; Gaussian Abel majorants are uniform over linear terms at each fixed \(N,m\), so the finite Wiener word cost justifies exchange with the integral. Thus \(b(z)=D_m^{-1/2}e(NQ(z))a(z)\) up to a common scalar with
\(\|a\|_{\mathcal A(G_m)}\le e^t\), \(\|a-1\|_{\mathcal A(G_m)}\le e^t-1\).
In particular \((2-e^t)/\sqrt{D_m}\le|b(z)|\le e^t/\sqrt{D_m}\).

Use the perfect polarization of the quadratic action on \(G_m\). After fixing a word for each endpoint and subgroups \(H,J\le G_m\) restricting these endpoints, the resulting autocorrelation at \(v\) has absolute value either zero or \(|H\cap J|/D_m\). The nonzero possibilities lie in at most \(D_m/|H\cap J|\) cosets of \(G_m[N]\): the sum is over a translate of \(H\cap J\) and survives only when the character \(B(\cdot,Nv)\) agrees with one prescribed restriction there. The second assertion follows by perfection and character extension from the subgroup; the map \(v\mapsto B(\cdot,Nv)\) has kernel \(G_m[N]\) of size \(K_m(N)\). Restricting both legs to primitive endpoints by the exact Möbius divisor sum costs \(4^{\omega(m)}\). Consequently \(\|A_R\|_1\le K_m(N)4^{\omega(m)}e^{2t}\). This is a true signed autocorrelation estimate, not the pair mass obtained by dropping phases.

Let \(E\) be displacements admitting any length-200 blank in the bounded six-digit winding cover at any cyclic location. The [winding cover](complete_six_digit_winding_coverage_20261202.md), §3, places \(E\) in at most \(4m\) balls after the allowed cyclic rebases; radius \(r=400\lambda^{-100}\) follows from the two geometric tails and stable/unstable projector norms below 2. Each such rebase preserves coset separation: different points in any translate of \(G_m[N]\) are separated by \(1/N\) in torus sup metric, and \(2r<1/N\). Thus the signed bound above localizes to
\[
 \sum_{v\in E}|A_R(v)|\le 4^{\omega(m)}e^{2t}\min(K_m(N),4m).
\tag{3}
\]
The same-cycle positive mass of \(E\) is at most \(10^{-37}m\). For completeness, if the cyclic rotation index is \(j\not\equiv0\bmod m\), its displacement is uniform on the image of \(S^d-I\) in the bare uniform label group with \(d=\gcd(j,m)\le m/2\): containment follows by divisibility and equal image sizes by identical kernel cardinality. A Haar/uniform-label coupling with displacement \(O(\lambda^{-m/2})\) follows using the balanced period matrix \(E_m=S^{\lceil m/2\rceil}-S^{-\lfloor m/2\rfloor}\): a cell \(E_m^{-1}[-1/2,1/2)^2\) has maximum radius \(O(\lambda^{-m/2})\) by the stable/unstable eigenvalues. Apply the balanced image map \((S^d-I)S^{-\lfloor d/2\rfloor}\), whose norm is \(O(\lambda^{d/2})\) and whose action on Haar is Haar; the image measure of a radius-\(r\) ball is at most \(4(r+100\lambda^{-m/4})^2\). This is true after each rebase and at every ball center. The true cyclic paired weight is bounded by \(e^{2t}/D_m\) at each marked starting point. Multiply by at most \(4m\) balls and sum over rotations, including the identical-mark term bounded by \(e^{2t}\). The asserted \(10^{-37}m\) upper bound then holds explicitly, using \(\lambda>5\), \(m>N\) and \(r<10^{-60}\).

To sum (3) over every time, \(\omega(m)\le26\) because the product of the first 27 primes exceeds \(2N\). On each set \(4\mid m\), \(s=v_3(m)\), its nonnegative weighted sum is bounded by that over *all multiples* of \(4\cdot3^s\) in the window, at most \(N W/(4\cdot3^s)+w(1)\) by monotonicity and a one-cell endpoint loss. This gives
\[
 \frac1{N^2}\sum_{N<m<2N} w(m/N)\sum_{v\in E}|A_R(v)|
 <0.00081W
\]
by retaining \(s=0,\ldots,80\), with the coefficient \(\min(9^{1+s},8N)\), and paying all \(4\nmid m\) by \(K_m(N)=1\). This is the replay's independent weighted test; there is no exceptional-time discard.

The imprimitive single-endpoint amplitude total is below 2 uniformly in this finite band: each factor is at most \(e^t/\sqrt{D_m}\); the proper divisor \(m/2\) has at most \(\lambda^{m/2}\) labels and all others have total at most \(m\lambda^{m/3}\). Consequently the normalized weighted difference between \(\big|\sum_R b\big|^2\) and the full squared trace is at most \(10^{-16}W\), by Cauchy-Schwarz, the full weighted squared-trace bound, and the total open-window weight \(\le NW\). The cyclic mass is at least \(.983m\), from the pointwise lower amplitude bound above and the same exponentially small imprimitive label fraction. Combining these estimates with the exact convolution weight replay and \(\operatorname{Re}A_{\rm dist}(G_m\setminus E)\le |{\textstyle\sum_R b}|^2-C(G_m)+\sum_E|A_R|+C(E)\) gives the claimed \(<-0.48W\) on the complete no-blank subtotal. The discrete-to-integral error for \(t w(t)\) is at most \(3w(1)/N\) by bounded variation and is negligible in that strict inequality.

The finite window contains individual large positive resonant times despite (1). For example \(m=4N/3\) is a bare return with \(K_m=N^2\), and (2) shows an actual squared trace of that order. This observation is why the all-time weighted estimate, not a density-one assertion, is the appropriate finite certificate. Neither the finite tower nor the no-blank subtotal proves a sign or convergence in the limiting fixed-pin problem.

The [independent rational replay](../../computations/verification/replay_ternary_post_heisenberg_interval_20261202.py) verifies the finite integer enclosures and the reported uniform inequalities. The primary argument uses exact algebraic Weyl covariance and does not rely on the onset of a semiclassical asymptotic.
