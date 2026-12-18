# Exact symbolic tensor–Wiener marks of actual shrinking-seam orbit coordinates

**BGS-TRACE-841.**
This extends the [schedule-uniform fixed-register gap](physical_native_fixed_tau_schedule_uniform_register.md) to a smooth physical mark on every orbit in a stated fixed proper background. The mark can be localized at width \(N^{-2}\), without using a quantum rank-one opening or approximating the actual critical coordinate by its bare value. The estimate is for smooth weighted visits, not for the hard occurrence indicator.

Use an independently checked fixed proper folded language (for example the centered five-digit or radius-three register), with period-m letters \(a_i=(d_i,j_i)\) in a fixed finite alphabet \(\mathcal A\), actual folded critical coordinates \(q_i,p_i\), exact root coefficient \(\beta_{N,m}\), and \(5N/4\le m\le7N/4\). Denote its complete hard geometric sector by \(\mathcal T_m\). Previous time-dependent edge-subset proof applies to **arbitrary complex weights of modulus ≤1 at every date**, with constants uniform for that fixed background. Its combination with the exact wide-plateau bridge gives, for arbitrary bounded single-letter functions \(b_i\),
\[
 \left|\sum_{x\in\mathcal T_m}\beta_{N,m}(x)\prod_i b_i(a_i(x))\right|
            \le C e^{-cN}\prod_i\|b_i\|_\infty.                   \tag{M1}
\]
Indeed a product of letter factors is an exact chronological weighted register trace, and the original folded-wide-plateau comparison is termwise uniform in these bounded weights. This is the relevant signed bound, not a bound on the absolute root mass.

## 1. A localized projective product norm on letter words

Extend the recurrence to all arrays of \(m\) letters in \(\mathcal A^m\), without imposing the j-recursion when proving norm bounds. For a base date i and fixed \(\sigma=1/2\), define \(\|f\|_{\sigma,i}\) as the infimum over elementary-tensor expansions
\[
 f(\mathbf a)=\sum_\alpha c_\alpha\prod_{k\in I_\alpha}
                                         f_{\alpha,k}(a_k)
\]
of \(\sum_\alpha |c_\alpha|\,e^{\sigma\max_{k\in I_\alpha}\operatorname{dist}_m(k,i)}
                    \prod_{k\in I_\alpha}\|f_{\alpha,k}\|_\infty\).
The empty maximum gives weight one. Write \(\mathcal A_0\) for the unweighted norm. These are finite-dimensional Banach algebra norms: product supports unite and the maximum weight is submultiplicative, each local factor multiplies as an ordinary supremum norm, and point evaluation has norm ≤1. Changing the center from i to j costs at most \(e^{\sigma\operatorname{dist}_m(i,j)}\) by the triangle inequality. For the functional on the left of (M1), taking the infimum yields
\[
       \left|\sum_{x\in\mathcal T_m}\beta_{N,m}(x) f(\mathbf a(x))\right|
                     \le C e^{-cN}\|f\|_{\mathcal A_0}.             \tag{M2}
\]
There is no hidden cardinality loss when the expansion is taken: the complete product-trace bound is applied to each term before using its projective coefficient norm.

Let \(P_{K,i}\) fix all letters at cyclic distance \(>K\) from i to any fixed reference values. It is a multiplicative evaluation map. For all \(f\),
\[
        \|f-P_{K,i}f\|_{\mathcal A_0}
                       \le 2e^{-\sigma K}\|f\|_{\sigma,i}.         \tag{M3}
\]
An expansion summand supported inside the window cancels exactly; for each other elementary tensor both its original and evaluated term cost no more than its unweighted product norm. The estimate follows since its original weight is at least \(e^{\sigma K}\). This does not require that the frozen evaluation word itself be an allowed register history. Conjugation/real-valuedness is preserved.

## 2. Actual nonlinear folded coordinates in the localized algebra

Use \(r=3-2\sqrt2\), \(\mathcal A_{\rm Jac}=6-\mathcal R-\mathcal R^{-1}\), and its positive exact cyclic Green coefficients \(g^{(m)}_\ell=(4\sqrt2)^{-1}\sum_{\nu\in\mathbb Z}r^{|\ell+\nu m|}\). They give
\[
 \sum_{\ell\bmod m}g_\ell^{(m)} e^{\sigma\operatorname{dist}_m(0,\ell)}
      \le (4\sqrt2)^{-1}\sum_{u\in\mathbb Z}(r e^\sigma)^{|u|}
      <.32 .
\]
Thus convolution by \(g^{(m)}\) is bounded by .32 for the vector-of-functions norm \(\sup_i\|f_i\|_{\sigma,i}\), uniformly in m. Let \(q_i^{\rm lin}=\sum_\ell g_\ell^{(m)}d_{i-\ell}\). Its exponential has a **single** chronological product of unit-modulus site phases, so \(\|\exp(itq_i^{\rm lin})\|_{\mathcal A_0}\le1\). In the localized norm an annular telescope gives
\[
              \|\exp(itq_i^{\rm lin})\|_{\sigma,i}\le 1+C|t|.     \tag{M4}
\]
Indeed grow the product one ring around i at a time; the difference is a sum of products of unit factors and one local \(\exp(itg_\ell^{(m)}d)-1\) of supremum ≤\(|t|g_\ell^{(m)}\max|d|\). Its support is in that ring, and the weighted Green sum proves (M4). This is linear in frequency despite the weighted norm.

For the **true** nonlinear correction write the generating function \(F=F_0+G\). The exact integer deck law for \(F\) and \(F_0\) implies \(G(Q+a,q+b)=G(Q,q)\) for \((a,c)=L(b,d)\). Choosing \((b,d)=(0,-1),(4,3)\) makes \(G\) separately 4-periodic in Q and q. Its exact analytic strip bound is \(O(\tau)\) (the working phase bound has width .003; shrink it if needed). Thus the exact recurrence is
\[
 q=q^{\rm lin}+g^{(m)}*e(q,\mathbf j),\qquad
 e_i=4\{G_Q(q_i,q_{i-1}+j_i)+G_q(q_{i+1},q_i+j_{i+1})\}.
                                                                    \tag{M5}
\]
Differentiation sign is the one from the folded stationary equation; the constant \(-k_iq_i\) gave the linear d part. Each derivative of G has a uniform absolutely convergent two-variable Fourier series with wavenumbers \(\frac{\pi}{2}(k,l)\). One may use
\[
              |\widehat G(k,l)|\le C|\tau| e^{-10^{-3}(|k|+|l|)}
\]
with a fixed conservative constant, e.g. 10, by the stated strip and periodicity. The first derivative terms add one polynomial factor. The \(j_i\)-phases are local bounded factors; no j-recurrence is needed for them in the extended code algebra.

Write \(q=q^{\rm lin}+u\). In the Banach vector norm \(\sup_i\|u_i\|_{\sigma,i}\), the map \(u\mapsto g^{(m)}*e(q^{\rm lin}+u,\mathbf j)\) is a strict contraction on the radius-\(10^{-35}\) ball, uniformly in m. Here are details of the constants and dependence: each Fourier input \(e^{i\omega(q_j^{\rm lin}+u_j)}\) has norm at a neighboring center i at most \(e^\sigma(1+C|\omega|)\exp(|\omega|\|u_j\|_{\sigma,j})\). For a difference in \(u\), multiply by \(|\omega|\|\Delta u_j\|_{\sigma,j}\) using the exponential difference integral and the same norm envelope. The other Fourier slot costs another linear factor by (M4); the \(j\) terms add only \(e^\sigma\). On the cited ball any new exponential frequency loss is far below \(10^{-4}(|k|+|l|)\). Summing over the two-dimensional Fourier index, the two polynomial factors, one derivative factor, and (for contraction) one extra frequency factor are bounded by \(10^{35}|\tau|\) with ample slack: for example the shells contribute at most a fixed constant times \(\sum_{n\ge0}(1+n)^5 e^{-.0005n}\), bounded by \(C\,5!/(.0005)^6\); the elementary fixed constants from (M4), the two slots, and .32 Green convolution keep this \(<10^{35}\). At \(|\tau|=10^{-80}\) the result maps the ball into itself and has Lipschitz constant \(\ll1\). This proves a **uniform** small localized tensor bound for \(u_i\) on the full finite-code product. The construction is real on real codes and its evaluations coincide with the unique exact folded stationary solutions on legal codes by the persistent scalar contraction. No perturbation series truncated in \(\tau\), or in \(N\tau\), is used.

The true physical p at the q date i, in its corresponding folded lift, is
\[
          p_i=-F_q(q_{i+1},q_i+j_{i+1})
              =\frac{3(q_i+j_{i+1})-q_{i+1}}4
                  -G_q(q_{i+1},q_i+j_{i+1}).
\]
Its linear term \(p_i^{\rm lin}\) is a linear combination of the linear q's and one local image digit, so its exponential again has a single unit-product representation. The correction \(p_i-p_i^{\rm lin}\) has a uniform localized norm by the same bounds used in (M5). Neighboring \(q_{i\pm1}\)'s obviously have the same property at center i at the fixed \(e^\sigma\) cost. Periodic p tests may be evaluated at these folded real p representatives, since their mod-one values are the original physical momenta.

## 3. Exact polynomial Fourier-mark norm, uniform in period

Let \(X_i=(q_i,p_i,q_{i-1},q_{i+1})\) or any chosen subset of those coordinates. Write \(X_i=X_i^{\rm lin}+U_i\) with the just-proved uniform localized norm of each nonlinear correction. For \(t\in\mathbb R^d\), set \(u=t\cdot U_i\) and choose
\[
 K=\min\!\left(\lfloor m/2\rfloor,\,
                  \left\lceil\sigma^{-1}\log(2+|t|)\right\rceil\right).
\]
If the entire cyclic code lies in that window, its evaluation tail is exactly zero. Otherwise (M3) gives \(\|u-P_{K,i}u\|_{\mathcal A_0}\le C |t|e^{-\sigma K}\le C\). The real finite-window function \(e^{iP_{K,i}u}\) has an elementary tensor expansion in exact letter-indicator products by enumerating that window; each coefficient has absolute value one, so its norm is at most \(|\mathcal A|^{2K+1}\). The real tail exponential has norm at most \(\exp(\|u-P_{K,i}u\|_{\mathcal A_0})\le C'\). Finally \(e^{it\cdot X_i^{\rm lin}}\) is a unit-product phase. Combining these commuting scalar functions proves the exact, period-independent polynomial inequality
\[
       \left\|e^{it\cdot X_i}\right\|_{\mathcal A_0}
                 \le C'' (2+|t|)^{\,2\log|\mathcal A|/\sigma}.     \tag{M6}
\]
The exponent may be rounded up. In particular the dangerous direct estimate \(\exp(C|t|\tau)\) is not used for frequencies \(t\sim N^2\); it is avoided by the exact local-freeze/tail factorization, with only polynomial enumeration of the local window.

Combining (M2) and (M6) gives the actual signed Fourier coordinate estimate
\[
 \left| \sum_{x\in\mathcal T_m}\beta_{N,m}(x)
                    e^{it\cdot X_i(x)}\right|
       \le C (2+|t|)^{B}e^{-cN}.
\]
It addresses the geometric critical coordinate, not a quantum position eigenvalue, a Gaussian smearing, or a bare substitute for the actual q. It is uniform for the whole fixed background class at every band clock. The same product algebra yields the analogous estimate for a fixed number of actual coordinate marks at arbitrary dates, multiplying their individual polynomial costs. Cyclically averaged or summed rooted marks just cost the corresponding polynomial number of dates.

## 4. Broad smooth \(N^{-2}\) marks and boundary of claim

Fix \(F_0\in C_c^\infty(\mathbb R)\), nonnegative and equal to one near zero, and put \(\delta_N=N^{-2}\). Fourier inversion for \(F_0(q_i/\delta_N)\), using its Schwartz Fourier transform, spends only \(O(\delta_N^{-B})\) in the polynomial bound (M6). One can multiply by any fixed smooth periodic p cutoff and fixed smooth q cutoffs at the immediately neighboring dates, using discrete p Fourier series and ordinary q Fourier inversion. Their entire tensor frequency integral has the same \(O(\delta_N^{-B})\) bound. Therefore each such exact smooth *physical* mark has exponentially small signed geometric subtotal on the entire fixed background, including all near-seam visits that the prescribed smooth test weights, not just a reference code. This includes marks with \(\operatorname{supp}F_0\subset(-1,1)\), supported within the shrinking seam. Summing over all m dates as a visit-count weight retains exponential decay; it is not the unweighted indicator of at least one visit.

For a concrete high-pressure example without p/neighbor restrictions, use the radius-three opposite-cut background of the alternating guard result and \(F_0=1\) on \([-1/2,1/2]\). The anchored alternating guard witnesses with one central q=0-type date actually have \(|q_i|\ll\delta_N\), so this single smooth mark's absolute mass has exponent \(>.87872\). For the centered five-digit background choose the fixed p cutoff covering \((-.061,-.025)\) and neighbor cutoffs on the two nonprotected sides of the isolated reference crossing. Its anchored true-code family is entirely inside the unit plateaus for sufficiently long guard, giving signed cancellation of the **broad** smooth isolated hit mark with absolute-pressure exponent \(>.7078\). The entire estimate is for each fixed background; it does not compare a shrinking-width torus opening to a rank-one lattice hole.

A hard boundary at \(|q|=\delta_N\), or an unweighted union over dates for **all** such continuum marks, does not follow: bounded Schwartz transforms are precisely what the signed bound used, and a small signed soft mark need not bound a sharp subset. Controlling the weighted transition residual or summing the nonlocal hard occurrence event still needs a new argument.
