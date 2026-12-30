# Exponential thinness of deep physical resonances, and almost logarithmic angular resolution by positive annular transfer

Keep the native unaveraged open pair, notation and assumptions of the exact quantitative source 02d7d669: actual same-level synchronous Gram mark at \(R=\sqrt{N}\), or any fixed nonnegative Schwartz Weyl multiplier \(b\) of supremum \(<1\) at \(1\ll R=o(N^{2/3})\). Let \(T=(I-B)Q\), with all eigenvalues \(e^{-s_j+i\theta_j}\), \(\epsilon=1/R+R^3/N^2\to0,\ L=1+\log(1/\epsilon),\ c_b=\int-\log(1-b)\). The letter \(M\) below is a **clock**, not a second quantization level. There are constants \(\eta,c,C>0\), depending on the fixed map and profile only, such that with \(M=\lfloor cL\rfloor\) and \(\Phi(v)=e^v-1-v\),
\[
 {1\over R^2}\sum_j\Phi(\eta M s_j)\le C M,\qquad
 {1\over R^2}\sum_{s_j\ge t}s_j\le C e^{-c' M t}\quad(t\ge0),\qquad
 {1\over R^2}\sum_j s_j^p\le {C\,p!\,\eta^{-p}\over M^{p-1}}\quad(p=2,3,\dots).                    \tag{1}
\]
The same \(M,\eta,C\) apply **simultaneously to all orders \(p\)**. In particular at the genuine Gram contact the total damping of resonances of any fixed depth \(\delta>0\) is \(O_\delta(N^{1-c''\delta})\), not merely \(o(N)\) or \(O(N/\log N)\). The angular law has the stronger all-arc bound
\[
 \sup_{I\ {\rm arc}}\left|
 R^{-2}\sum_{\theta_j\in I}s_j-c_b {|I|\over2\pi}\right|
 \le C{\log(2+L)\over L}.                                            \tag{2}
\]
For \(T_c=(I-B+\alpha_N I)Q,\ \alpha_N=\operatorname{Tr}B/N^2\), the same angular estimate holds for signed depths \(s_j^c\) with mass \(c_b-\int b\). Bounds (1) hold for their *absolute* values after adjusting \(\eta,c,C\), including their possibly expanding modes of very small negative depth. The actual scalar-floor-subtracted Gram mass is \(2\operatorname{Li}_2(1/2)-1>0\); its guaranteed angular resolution is \(O(\log\log N/\log N)\). These statements survive removing the distinguished one-dimensional Bell line. They concern the true nonnormal spectrum and **not** microscopic individual trace cancellations or Sine2.

## 1. Exponential occupation on phase space, without estimating long noncommuting words

Let \(A=-\log(I-B),\ A_j=Q^{-j}A Q^j,\ F_M=\sum_{j=1}^M A_j,\ D_M=-\log |T^M|\). The quantitative genuine HS Egorov and frozen-kernel proof 02d7d669 §§1–2 gives, on the embedded torus Fourier Hilbert space, extending finite logs by zero,
\[
 \|D_M-F_M\|_2\le C e^{CM}R\epsilon,\quad
 \|F_M-\operatorname{Op}^l_R(a_M)\|_2\le C e^{CM}R\epsilon ,
\quad a_M(x,\zeta)=\sum_{j=1}^M\ell_j,\quad
 \ell_j=\ell((Dg^{-j}(x))^{-T}\zeta),\quad\ell=-\log(1-b).
\]
Here \(g\) is the true ordinary pullback; \(\|\cdot\|_2\) is unnormalized HS. The second estimate is just the sum of its individual one-date frozen-kernel estimates *before* taking the commutator. Both positive operators have norm at most \(a M\) for a fixed \(a\); their HS norms are \(O(e^{CM}R)\). These exponential constants will be harmless by first choosing \(c>0\) small in \(M=\lfloor cL\rfloor\). No estimate of a pseudodifferential product with a number of differentiated factors growing with \(M\) is inferred.

Use the left torus quantization \(\operatorname{Op}^l_R(v)e_d=v(x,d/R)e_d\) on the full Fourier space. For smooth symbols uniform Schwartz in \(\zeta\), all the following bounds use a **fixed** finite seminorm \(S(v)\) (increase it a fixed number of times), independent of \(M,N\):
\[
 \|\operatorname{Op}^l_R(v)\|\le C S(v),\quad
 \|\operatorname{Op}^l_R(v)\|_2\le C R S(v),\quad
 \|\operatorname{Op}^l_R(v)\operatorname{Op}^l_R(w)
      -\operatorname{Op}^l_R(vw)\|_2\le C S(v) S(w).
\]
Indeed its kernel is \(R^2\sum_z\check v(x,R(x-y+z))\), bounded by the rapidly decreasing localized kernel as in 02d7d669. In the product replace the spatial parameter of the second factor at the intermediate point by that at the output point; one \(x\)-derivative gives the displacement factor and hence an \(R^{-1}\) gain. With parameter frozen ordinary convolution gives exactly the pointwise symbol product. Integrating the squared kernel costs \(O(R^2)\) before this gain as in that source. Also exactly
\[
 \langle\operatorname{Op}^l_R(v),\operatorname{Op}^l_R(w)\rangle_{\rm HS}
   =\sum_d\int_{\mathbb T^2}\overline{v(x,d/R)}\,w(x,d/R)\,dx
   =R^2\int\bar v w+O(R S(v)S(w)).
\]
This follows by applying both operators to single Fourier modes and estimating the mesh error using first derivatives and rapid decay.

All needed seminorms of \(a_M\) are \(O(e^{CM})\) by fixed-order derivative bounds for the iterates and inverse cotangent matrices. Since \(0\le a_M\le aM\), the symbols \(v_t=a_M e^{t a_M}\) and \(a_M v_t\) also have these bounds uniformly on any fixed finite range of \(0\le t\). Put \(H_t=\operatorname{Op}^l_R(v_t)\). From the preceding product estimate and \(\|F_M-\operatorname{Op}^l_R(a_M)\|_2\), the differential equation for \(v_t\) gives
\[
 \|\partial_t H_t-F_M H_t\|_2\le C e^{CM}R\epsilon,\qquad
 \|e^{tF_M}F_M-H_t\|_2\le C e^{C'M}R\epsilon .
\]
The latter is an ordinary Duhamel estimate from \(t=0\), with propagation norm \(e^{taM}\); \(R^{-1}\le\epsilon\) absorbs the fixed-order product error. Consequently uniformly for bounded \(t\),
\[
 R^{-2}\operatorname{Tr}(F_M e^{tF_M}F_M)
   =\int a_M^2 e^{t a_M}\,dx\,d\zeta+O(e^{C''M}\epsilon).             \tag{3}
\]
Indeed compare the HS inner product of \(F_M,e^{tF_M}F_M\) with that of the two left quantizations and use the exact sampled formula. It is important to insert \(F_M\) on both sides: the identity part of an exponential cannot be traced with an \(O(R^2)\) normalization.

There exists a fixed \(\eta>0\) such that \(\int(e^{2\eta a_M}-1)\le C M\) for all \(M\). Write \(X_j=e^{2\eta\ell_j}-1\). Positivity and boundedness of \(\ell\) give \(0\le X_j\le C\eta\ell_j\), \(\|X_j\|_\infty\le C\eta\), \(\int X_j\le C\eta\), and \(\int X_i X_j\le C\eta^2e^{-c_0|i-j|}\) by the true tangent overlap of Schwartz marks in 02d7d669 (unit cotangent change of variables). Expand the positive scalar product \(\prod(1+X_j)\). In terms with at least two occupied dates collect the earliest \(i\) and latest \(j\); all intermediate dates are summed exactly as \(\prod_{i<l<j}(1+X_l)\le (1+C\eta)^{j-i}\). The endpoint decay beats this for small fixed \(\eta\), giving total \(O(M)\) after summing. Therefore \(\int a_M^2 e^{t a_M}\le C_\eta M\) for \(0\le t\le\eta\) by the scalar bound \(u^2 e^{\eta u}\le C_\eta(e^{2\eta u}-1)\) on \(u\ge0\). There is no factorial or exponential-in-\(M^2\) loss from differentiating long words.

The identity \(\operatorname{Tr}\Phi(\eta F_M)=\int_0^\eta(\eta-t)\operatorname{Tr}(F_M e^{tF_M}F_M)dt\) and (3) bound this trace by \(C R^2(M+e^{CM}\epsilon)\). Replacing \(F_M\) by \(D_M\) in this trace costs at most \(C e^{CM}R^2\epsilon\): along their straight self-adjoint segment \(P_t\), trace differentiation/cyclicity gives derivative \(\eta\,\operatorname{Tr}[(e^{\eta P_t}-I)(D_M-F_M)]\), bounded by \(\eta^2e^{\eta aM}(\|F_M\|_2+\|D_M\|_2)\|D_M-F_M\|_2\). Both operators are embedded finite rank. Choose \(c\) sufficiently small once for all finitely many exponent constants. By exterior-power log-majorization, the vector of nonnegative \(M s_j\) is majorized by the eigenvalues of \(D_M\); these are the negatives of the singular-value logs. Convexity yields \(\sum\Phi(\eta M s_j)\le\operatorname{Tr}\Phi(\eta D_M)\le C M R^2\). The moment inequalities in (1) follow directly from the positive power series of \(\Phi\). For \(\eta M t\ge2\), on \(s\ge t\) use \(s\le C_\eta M^{-1}e^{-\eta M t/2}\Phi(\eta M s)\); for smaller thresholds use the bounded total mass already determined by the ordinary determinant. This proves the claimed uniform tails.

## 2. Chronological transport costs only one exponential in the nonzero total time

For \(1\le k\le c_1 M\), with \(c_1>0\) small,
\[
 R^{-2}|\operatorname{Tr}[(T^{-*})^k-T^k]|\le C e^{C k}\epsilon .      \tag{4}
\]
The proof improves the \(e^{C k^2}\) in 02d7d669 rather than substituting a larger clock into it. Expand the two powers. Every nonempty term is a cyclic word \(V_1 Q^{a_1}\cdots V_r Q^{a_r}\), \(a_i\ge1,\ \sum_i a_i=k,\ r\le k\), with each \(V_i\) the physical scalar Fourier multiplier of \(b\) or \(b/(1-b)\). Their fixed-profile operator norms are bounded. The previous single-step trace-norm transfer next to a localized multiplier costs \(C e^{C a_i}R^2\epsilon\), so true-to-classical replacement on an entire word still costs \(C e^{Ck}R^2\epsilon\); include the at most \(2^{k+1}\) terms and cell/physical Gram errors. Crucially, estimate the classical kernels in their **original chronology**. Each kernel \(V_i C^{a_i}\) from point \(x_{i-1}\) to \(x_i\) is bounded by \(C_A R^2(1+R d_i)^{-A}\) with \(d_i=\operatorname{dist}(x_{i-1},g^{-a_i}x_i)\). Its row and column \(L^1\)-norms are bounded by a fixed constant independent of the dates, by volume preservation. Lipschitz propagation gives
\[
 \operatorname{dist}(g^k x_0,x_r)\le r e^{Ck}\max_i d_i
\]
because the total elapsed time is \(k\). To bound the complete kernel at \((x_0,x_r)\), split by one index carrying this maximum. Bound that single factor in sup norm using the lower bound on \(d_i\); integrate all factors on the two open ends by their row and column \(L^1\)-norms. Summing over \(r\) choices bounds the kernel by \(e^{C_A k}R^2(1+R\operatorname{dist}(g^k x_0,x_r))^{-A}\) for any fixed \(A\). Thus the growth is exponential in \(k\), not in \(k^2\). Taking its diagonal and applying the proved near-return area bound at \(R^{-1/2}\) gives (4), absorbing the remaining exponentially many terms. This step uses positively elapsed powers \(a_i\) in this particular reciprocal identity, not generic mixed long-time products.

## 3. Recover the angles using a *positive* harmonic strip measure

Set \(m=M\) for this part. Choose \(H=\lfloor c_1 m\rfloor\), so (4) is \(O(e^{-c_2 m})\) throughout \(1\le k\le H\), reducing \(c,c_1\) as necessary; also \(c_1<\eta/2\). Let \(w=A\log(2+m)/m\) with a large fixed \(A\), and temporarily call \(s_j\le w/2\) shallow. All other depths carry normalized mass \(O(m^{-4})\) if \(A\) is large by (1).

We need the positive circle probability kernel \(P_{w,u}\) with Fourier coefficients \(\cosh(ku)/\cosh(kw)\) for \(0\le u\le w/2\). It has
\[
 \Pr_{P_{w,u}}\{\operatorname{dist}(\theta,0)>r\}\le C e^{-c r/w}.   \tag{5}
\]
For an elementary construction, periodize on radian angles the real part of \((2w)^{-1}\operatorname{sech}(\pi(x+iu)/(2w))\) on the real line. Its positivity follows from \(\Re\operatorname{sech}(a+ib)=\cosh(a)\cos(b)/(\sinh^2(a)+\cos^2(b))\), with \(|b|\le\pi/4\). Its tails before periodization are bounded by \(Cw^{-1}e^{-c|x|/w}\). The unshifted Fourier transform in angular frequency \(k\) is \(1/\cosh(kw)\): with exponent \(-ikx\), shift the \(\operatorname{sech}(\pi x/(2w))\) contour by \(2iw\); the pole at \(iw\) has residue \(2w/(\pi i)\), giving \((1+e^{2kw})I=4w e^{kw}\) for the unnormalized integral. Average the corresponding contour shifts within the analytic strip at \(\pm iu\) to obtain the asserted \(\cosh(ku)\) multiplier. In particular its mass is one, with (5) uniform. This kernel is the positive Dirichlet transport in a circular strip, not a signed Fourier deconvolution.

Define the positive smoothed measure
\[
 \sigma=R^{-2}\sum_{s_j\le w/2}\int_0^{s_j} P_{w,u}(\,\cdot-\theta_j)\,du .
\]
Its mass is \(c_b+O(m^{-4})\) (the original determinant has mesh error \(O(\epsilon)\)). For \(1\le k\le H\) its Fourier coefficient equals the sum over shallow roots of \(e^{ik\theta_j}\sinh(ks_j)/(k R^2\cosh(kw))\), up to a common conjugation convention. For all roots, twice the unnormalized numerator is exactly \(\operatorname{Tr}[(T^{-*})^k-T^k]\). The discarded contribution is \(O(m^{-4})\), **even with the exponential weights**: for \(s>w/2,\ k\le\eta m/2,\ \sinh(ks)/k\le e^{\eta m s/2}\le C e^{-\eta m w/4}\Phi(\eta m s)\) for large \(m\). Use (1) and choose \(A\) so \(m e^{-\eta m w/4}=O(m^{-5})\), which suffices for summation in \(k\). Thus the sum of all \(|\widehat\sigma(k)|\) for \(1\le k\le H\) is \(O(m^{-3})\) by (4). For \(k>H\), shallow \(u\le w/2\) gives \(\cosh(ku)/\cosh(kw)\le2e^{-kw/2}\). Summing this geometric tail costs \(O(e^{-Hw/2}/w)=O(m^{-3})\) for the same \(A\) chosen large enough also relative to \(c_1\). Negative \(k\) follow by conjugation. The measure \(\sigma\) consequently has a density differing uniformly from \(c_b/(2\pi)\) by \(O(m^{-3})\).

To *undo* the positive strip smoothing, let \(\mu_{\rm sh}=R^{-2}\sum_{\rm shallow}s_j\delta_{\theta_j}\). By (5) each root puts at least half its smeared mass within distance \(C_0 w\) of its own angle for a fixed \(C_0\). Hence for every arc \(I\), \(\mu_{\rm sh}(I)\le2\sigma(I_{+C_0w})\le C(|I|+w)\). The absolute difference between \(\sigma(I)\) and \(\mu_{\rm sh}(I)\) is bounded by the integral of \(\min(1,Ce^{-c\,{\rm dist}(\theta,\partial I)/w})\) against \(\mu_{\rm sh}\): a change in membership requires moving across one endpoint. Split into the \(O(w)\)-width distance bands from the two endpoints and apply the local bound and the exponential tail. The sum is \(O(w)\), without an extra logarithmic first-moment loss. Restore the discarded \(O(m^{-4})\) mass. This proves (2), including endpoints. The cutoff \(w\asymp\log m/m\) is needed here to discard the exponentially weighted deep roots down to a power of \(m\); an \(O(1/m)\) angular resolution has not been shown.

## 4. Scalar-centered experiment

Set \(\widetilde T=(I-B/(1+\alpha_N))Q,\ T_c=(1+\alpha_N)\widetilde T\). All seminorms, constants, and positive-width bound on the logarithm/inverse are uniform for these rescaled profiles at large \(N\); \(\alpha_N=O((R/N)^2)=O(\epsilon)\). Write \(s_j^c=\tilde s_j-\log(1+\alpha_N)\). Positive centered depths are no larger than their uncentered scaled counterparts; negative depths have magnitude at most \(\alpha_N\ll1/m\). The total \(\Phi\)-budget of negative roots is bounded by \(C N^2 (m\alpha_N)^2=O(m R^2)\), since \(N^2\alpha_N^2/R^2=O((R/N)^2)\) and \(m=O(\log N)\). This proves (1) for absolute centered depths, including small thresholds by the deterministic bounded total absolute mass. To transfer (2) subtract the unweighted angle law times \(N^2\log(1+\alpha_N)/R^2=\int b+O(\epsilon)\) as in b74c239b. The ordinary angle Fourier coefficients up to \(H=c_1 m\) are bounded by \(C k(R/N)^2+Ce^{Ck}/N^2\) by true contraction telescoping and native short trace input TRACE2218. This corridor is valid after reducing \(c_1\), since \(m=O(\log N)\). Their sum there is \(o(1/H)\) (\(R=o(N^{2/3})\)). The positive Fejér/Jackson argument of 02d7d669 gives ordinary uniform arc discrepancy \(O(1/m)\), more than needed. Subtracting these fixed-normalization measures proves (2) for the signed centered data. No assertion extends the resulting marked open-pair resonances to the undamped closed spectral statistics.

**Direct inputs.** Exact quantitative source 02d7d669 for true weighted quantum-to-classical transfer, one-date frozen kernels, log-semigroup comparison, and near-return measure; b74c239b for exact Gram and reciprocal-angle normalization; TRACE2218/2484 via these same genuine fixed-map inputs. The exponential mgf is a new multiple-date estimate, and recovering the spectral angles uses the actual inverse-adjoint trace, not second moments of an operator surrogate.
