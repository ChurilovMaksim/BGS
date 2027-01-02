# The nonlinear calendar reads the unmarked spectrum almost to twice the Lyapunov time

Continue the **original single-endpoint normalization and physical half-hinge** of 806af14a, at the same fixed strength and unheated pin. Write \(a_t=a_{N,d}(t)\), \(L=(\log N)/H,\ H=\log(3+2\sqrt2), R=\lfloor bN\rfloor,\ J=\lceil4L\rceil+2\). For \(H^+_{d,N}(j)=-N^2\sum_{0\le r,s\le R}(r+s-d-j+1)_+a_r\bar a_s\) and \(\mathcal R_d=N^2\sum_{0\le r,s\le R}rs\,a_r\bar a_s=|N\sum_{t=0}^Rt a_t|^2\), the following are true at the literal levels:
\[
\begin{split}
 \sum_{d\le .97L}e^{d/1000}
 \left(\left|\mathcal R_d-|\mathrm{Tr}U_N^d|^2\right|
       +\left|\sum_{j=0}^{J} H^+_{d,N}(j)+|\mathrm{Tr}U_N^d|^2\right|\right)
     &=O(N^{-.006}),\\
 \sum_{d\le 1.94L}e^{d/1000}
 \left|\sqrt{\mathcal R_d}-|\mathrm{Tr}U_N^d|\right|
     &=O(N^{-.006}).                                                        \tag{1}
\end{split}
\]
All slip sums start at \(d=1\). These observables are single-slip positive-calendar sums of the actual long-clock flags in 65ef97c7, *not* newly defined projectors on the unheated matrix. The long two-flag data in \(\mathcal R_d\) may include individual sub-half durations, permitted by that source's individual Gram law; the second observable uses only actual hinge placements. Moreover with \(H^{\rm all}_{d,N}\) the **full slip** of 1e568679, with no restriction at all on either calendar,
\[
 \sum_{d\le .4 L}e^{d/50}
 \left|\sum_{j=\lceil1.05L\rceil}^{J} H^{\rm all}_{d,N}(j)
                     +|\mathrm{Tr}U_N^d|^2\right|=O(N^{-.008}).              \tag{2}
\]
Here the threshold measurements include both clock parities with the prescribed \(N^2/m_j^2\) conversion. Formula (2) uses no \(rs\) weighting or date selection. It enlarges the previous untruncated \(L/10\) cutoff and gives a power rate. The negative-date exterior estimate of 1e568679 is used **only** on its proved positive-threshold strip. The value of the full oriented slip at \(j=0,1\), the sum over slips in the original once-counted union, and the cold BGS law are not asserted.

## 1. A fixed endpoint first moment with almost one full power of accuracy

Let \(a=(H+10^{-5})/2\), and \(Z_{d,N}=\sum_X A_X(N)/\sqrt{|\det(I-DF_X^d)|}\) with the actual inverse orientation of 226ed1d8; the sum is over *all rooted* returns. For any fixed \(C_0\), uniformly over \(d\le C_0\log(3N)\),
\[
 \left|N\sum_{t=0}^R t\,a_t-Z_{d,N}\right|
       \le C_{C_0} e^{ad}(1+\log N)^C N^{-.98}.                              \tag{3}
\]
First cut positive \(t\) at \(T=\lceil K\log(3N)\rceil\) with \(K\) sufficiently large for all prescribed finite accuracies, by 907d3fe2 (6). The \(N\)-rescaled profile replacement from 806af14a (7) with the \(t\) weight costs at most \(C e^{ad}N^{-1}\log(3N)\) plus arbitrary inverse power, since \(\sum t e^{-(H-\eta)t}<\infty\). Use \(NG(t)=P_t-P_{t+1}\) and sum from \(t=0\): the linear moment is \(\sum_{t=1}^{T}P_t-TP_{T+1}\). The latter boundary is arbitrarily tiny by \(v(T+1)\ll N^{-M}\).

Transport each of these *actual* primitives to the terminal root \(Y=F^tX\) as in 4d36fddb §1. The holonomy and \(r_*=R_d(Y)>1\) are the same around the period. Its signed stable shells are adjacent over consecutive \(t\), and the combined integral, with no nonlinear substitution error, is on the fixed full \(u\)-interval \(U=[-a_-,a_+]\) and the two \(y\)-intervals \([-V_-,-\delta_-]\cup[\delta_+,V_+]\). Now \(V_\pm\asymp N\) because the **first** retained date is \(1\), with bounded true one-step expansion and uniformly positive signed shell radii. The small inner holes are \(O(N^{-M})\) by choosing \(K\) large. Write \(\rho=\rho_Y\) for the normalized product area density and \(c=1-1/r_*\). The terminal coordinates and integrand before the W6 correction are exactly
\[
 A(u,y)=\sqrt{\rho(u/r_*,y/N)\rho(u,y/N)},\qquad
 \Phi(u,y)=\int_0^u\int_{y/r_*}^{y}\rho(w,z/N)\,dz\,dw .
\]
The three current points are \((u/r_*,y/N),(u,y/(Nr_*)),(u,y/N)\) at the terminal root, the same actual switch after the time slide. Therefore its true phase \(\exp(iD_d v_h)\) depends on \(u,y\), not on which of the adjacent translated shells contained that point. All these points, the axes to them and the intervening \(d\) steps from the contracted input lie in fixed bounded lifted charts. The aim is \(1/c+O((1+\log N)^C N^{-.98})\) per terminal root even at this macroscopic outer \(y\)-cut. The previous cut at \(N^{.497}\) and its absolute first-change remainder would not be accurate enough.

For each sign split \(|y|\ge1\) into dyadic pieces \(K'\le |y|\le2K'\), abbreviating \(K'=k\), allowing a short final piece. Write \(y=k b,\ l=k/N\le C\). The key point is
\[
    \|\rho(u,l b)-1\|_{C^\alpha_u(C^\alpha_b)}
                       \le C l^\alpha,\qquad \alpha=.99,\quad 1\le |b|\le2. \tag{4}
\]
Indeed the reference \(\rho(u,0)=1\) is **constant in \(u\)**. Thus the \(u\)-difference of the left member is the rectangular increment between \(b=0\) and \(lb\), bounded by \(C|\Delta u|^\alpha l^\alpha\) by the true mixed-holonomy lemma of 806af14a §1. Its pure \(b\)-difference and its mixed difference gain \(l^\alpha\) by the separate linear scaling in that variable. The sup bound follows from the same axis value. This proves (4), also for \(u/r_*\) and intermediate \(l\,s b\) with \(s\in[r_*^{-1},1]\). A smaller exponent price from isotropic Hölder interpolation is neither needed nor being hidden here.

On this piece put \(\phi(u,b)=\Phi(u,k b)/k\);
\[
 Q(u,b)=\phi_u/b=\int_{1/r_*}^1\rho(u,l s b)\,ds .
\]
Then \(\|Q-c\|_{\rm mix}+\|A(u,kb)-1\|_{\rm mix}\le C l^\alpha\). Separate the amplitude into \(Q/c\) and \(D=A-Q/c\). On the second term we can apply the full mixed oscillation argument of 806af14a §2 with its actual norm \(O(l^\alpha)\). Indeed \(\phi_u=bQ\) is bounded away from zero, its mixed inverse is uniformly bounded, and \(\phi_b/u\) is positive and uniformly \(C^\alpha_b\) by the period identity; all outer \(u\) faces are bounded away from zero. The initial-coordinate proof there applies verbatim with density arguments \((u,l b)\) rather than \((lu,b)\), since \(\rho(u,y/r_*)=\rho(u/r_*,y)\) on these closing rectangles. The signed \(b\) interval may be shorter than a full dyadic piece; the constants in the translation/endpoint strips are uniform for all subintervals. After the \(dy=k\,db\) Jacobian the cost per piece is at most
\[
           C k\,l^\alpha k^{-2\alpha}=C N^{-\alpha} k^{1-\alpha}.
\]
Summing all pieces up to \(C N\) gives \(O(N^{1-2\alpha})\); retaining an extra logarithm would also be harmless.

For the imaginary W6 insertion use precisely 806af14a (5) and its *directional* linear expansion. On \((u,b)\) the bounded stable input is proportional to \(lb\), hence its directional Lipschitz constant is bounded uniformly; the unstable variable is bounded as well. The past correction is \(O(h)\) in \(C^\theta_u\), the future and finite short ones \(O(h(1+d))\) in \(C^\theta_b\), \(\theta=.985\), and the uniform quadratic remainder is \(O((1+d)^2h^2)\). Apply the corresponding one-direction oscillation before or after multiplying by the bounded \(A\). The integral over a piece costs \(C[(1+d)h k^{1-\theta}+(1+d)^2 h^2k]\), summing to \(O((1+d)^2 N^{-\theta}+(1+d)^2/N)\) with at most a logarithmic factor. No absolute \(O(h)\) perturbation has been integrated over a set of \(y\)-length \(N\).

The remaining \(Q/c\) integrates **exactly** in \(u\), giving the two hard faces with denominator \(2\pi i\epsilon c y\) and numerator \(e(\epsilon\Phi(a_+,y))-e(\epsilon\Phi(-a_-,y))\), where \(\epsilon\) is the common physical orientation. We next remove the apparent error of order one at its large \(y\) cutoff. For each of these genuine nonzero \(u_*\) use the monotone face coordinate \(z=\Phi(u_*,y)/(cu_*)\). By period invariance, \(z'(y)\) is a positive bounded average of \(\rho(w,y/N)\) on the signed segment from \(u_*/r_*\) to \(u_*\), divided by \(cu_*\). In particular \(z'(y)\asymp1,\ z(0)=0\), uniformly throughout the strip; closeness of \(y/N\) to zero is *not* required for this lower bound. On a dyadic piece,
\[
   \left\|z'(k b)-1\right\|_{C^\alpha_b}
   +\left\|\frac{z(k b)}{k b}-1\right\|_{C^\alpha_b}\le C(k/N)^\alpha .
\]
For the second, average \(z'(tk b)\) over \(0\le t\le1\); the same estimate, with the factor \(t^\alpha\), follows from the true axis density on this entire segment. The map \(b\mapsto z(kb)/k\) is uniformly bi-Lipschitz even at the last piece, so \(dy/y-dz/z\) in the rescaled \(z/k\) variable has \(C^\alpha\) density \(O((k/N)^\alpha)\) there: explicitly it is \(\{z/(yz')-1\}\,dz/z\), with \(|z|\asymp k\). Against \(e(\epsilon c u_* z)\) the half-wavelength difference bound costs an extra \(k^{-\alpha}\). Summing those errors gives \(O(N^{-\alpha}\log(3N))\) instead of the absolute integral of their magnitudes. At \(y=\pm1\), the lower endpoints shift by \(O(N^{-\alpha})\); at the true upper cut \(|z|\asymp V_\pm\asymp N\), extending each face to its improper infinite tail costs \(O(N^{-1})\) by Dirichlet. Keep the two faces together near \(y=0\): on \(|y|\le1\) their original integral differs from \(\int_U e(\epsilon c u y)\,du\) by \(O(N^{-\alpha}+(1+d)/N)\), including the removable tiny holes, by axis normalization and the sup bounds. The resulting full-line integral equals \(1/c\) by the actual two-sided Dirichlet and Gaussian regularization of 226ed1d8. This proves the claimed per-root estimate. Multiplication by the true prefactor \(A_Y(N)/\sqrt{r_*}\) yields \(A_Y(N)/\sqrt{|\det(I-DF_Y^d)|}\); its unsigned prefactor sum is \(\le C e^{ad}\). This finishes (3).

## 2. Unweighted original threshold sweeps

The first moment square in (1) follows from (3), \(|Z_{d,N}|\le Ce^{ad}\), and d8239f9c (1)–(3) for the actual uncorrected classical modulus versus the genuine quantum trace. In particular (3) itself is a complex, correctly gauged estimate; the modulus comparison does not fix a new relative phase between the quantum trace and an inverse transport. Uniform errors for the square are \(O((1+\log N)^C e^{2ad} N^{-.98})\), for the modulus \(O((1+\log N)^C e^{ad} N^{-.98})\), including the true odd quantum comparison at the indicated logarithmic periods. At \(d\le .97 L\) respectively \(1.94 L\), even after \(e^{d/1000}\) the total exponents are below \(-.0088\) in the larger of the two cases. Logarithms and slip counts fit the stated rate.

For the unweighted part use exactly (7)–(8) of 806af14a up to the arbitrary-accuracy large terminal cut. Replacing both factors by \(\Delta P\) for any \(0\le j\le J\) costs \(O((1+\log N)^C e^{2ad}/N)\) including the hinge weight; summing these \(j\)'s loses only another logarithm. Extend the *finite \(P\) identity*, not the raw physical \(j\) measurement, to \(j\ge0\). Its antidiagonal sum across \(j\) is
\[
 \sum_{\substack{r,s\ge1\\r+s\ge d}}P_r\overline{P_s}
   =\left|\sum_{t\ge1}P_t\right|^2-
                     \sum_{\substack{r,s\ge1\\r+s<d}}P_r\overline{P_s}.
\]
The edge terms in (8) sum to \(2\Re(\overline{P_0}\sum_{s\ge d}(s-d+1)P_s)\), the corner is zero for \(d\ge1\). These are \(O((1+\log N)^C e^{2ad}N^{-.98})\) by (6) there. The small excluded triangle costs at most \(C(1+\log N)^C e^{2ad}N^{-1.96}\exp(.98(H+\eta)d)\), using the two early tails even when their \(r,s\) differ. To restrict this identity back to \(j\le J\), the missing antidiagonal has \(r+s\ge d+J+1\), hence one date exceeds \(2L\), costing one factor \(O((1+\log N)^C e^{ad}N^{-.9999})\) by the actual late primitive \(v(t)\le N e^{-(H-\eta)t}\). The boundary tails for \(s\ge d+J+1\) are even smaller, including their date weight. At \(d\le .97L\) all these errors remain below the claimed weighted margin. The full finite sum \(\sum_{t\ge1}P_t\) is the one treated in §1. Together with the original negative sign defining \(H^+\), this proves (1).

Finally for \(d\le .4L,\ 0\le j<1.05L+1\), the individual bound from (8) of 806af14a is at most a logarithmic polynomial times the sum of
\[
  e^{2ad}N^{-1.96}\exp(.98(H+\eta)(d+j)_+),\quad e^{2ad}N^{-.98},
                   \quad e^{2ad}/N .
\]
The worst first exponent is \(<- .138\) before the logarithms. Hence in this smaller range one may omit every low \(j\) in (1), even with the stronger weight \(e^{d/50}\). At the high \(j\)'s, \(H^{\rm all}-H^+\) consists exclusively of terms from outside the central rectangle \(I^2\) of 1e568679; its total absolute error per threshold and slip is \(\le C N^{-.015}\) by that source. The stronger weight is at most \(N^{.00455}\), and both counts are logarithmic. Thus (2) follows with a power margin. No cancellation between unrelated slips, optional third-party spectrum, or unsupported negative-date extension of a local chart was used.
