# Companion candidate: one-sided all-distinct physical logarithm interference

This concerns the original **one-carrier logarithm** in the third-wave handoff, not the factorial interval-count product. It supplies a universal one-sided constraint, not the missing upper cancellation.

Write \(r=e^{-\theta/N}\), fixed \(\theta>0\), \(z_g(x)=r^{d_g}\alpha_g e^{id_gx}\), \(F=\sum_g z_g\) by increasing period, \(W=\sum_g |z_g|^2=\log N+O_\theta(1)\), and \(M_j=\int |F|^j dx/(2\pi)\), \(M_0=1\). These are the genuine geometric primitive ground amplitudes. Define \(D_{pq}\) as the integrated sum of \(z_{g_1}\cdots z_{g_p}\bar z_{g_{p+1}}\cdots\bar z_{g_{p+q}}\) over **all labels distinct**, in period cutoff order. They obey the common-carrier clock-sum resonance, but clocks themselves may coincide. For any fixed integer \(k\ge1\),
\[
 D_{kk}=\sum_{\ell=0}^k(-1)^\ell\ell!{k\choose\ell}^2
 W^\ell M_{2(k-\ell)}
  +O_k\!\left((1+\sqrt W+M_{2k}^{1/(2k)})^{2k-2}\right).       \tag{1}
\]
All estimates are uniform as \(N\to\infty\) at fixed \(\theta\).

In fact for \(S_2=\sum_g z_g^2,\ S_{21}=\sum_g z_g^2\bar z_g\), the fourth identity is exact:
\[
 D_{22}=M_4-4WM_2+2W^2-2\Re\int S_2\bar F^2+\int|S_2|^2
            +8\Re\int S_{21}\bar F-6\sum_g |z_g|^4.             \tag{2}
\]
Consequently \(D_{22}=M_4-4WM_2+2W^2+O(1+\sqrt{M_4})\), without an a priori upper bound on \(M_4\) or any independence hypothesis. In particular
\[
 D_{22}\ \ge\ -2W^2-O(W+1),\qquad
 M_4\ \ll\ 1+W^2+(D_{22})_+,\qquad
 (D_{22})_+\ll 1+W^2+M_4 .                                    \tag{3}
\]
Thus the open growing-transport target \(M_4=o((\log N/\log\log N)^3)\) is equivalent to *only* its completely label-distinct positive signed part satisfying the same bound; shared primitive labels need not be separately estimated. This is a genuine lower bound on the signed fully distinct sector, much stronger than the exponential absolute sum of individual orbit words. It is not the upper bound. The numerical coefficient 2 in the first lower bound is the exact minimum of its scalar Laguerre polynomial, not a claim that the actual dynamics attains it.

**Proof.** From TRACE-1208/1249 or the third-wave primitive-log handoff, \(d\sum_{d_g=d}|\alpha_g|^2=1+O(e^{-cd})\), \(\max_{d_g=d}|\alpha_g|\le q^d\), \(q=.415\). At every fixed \(r<1\) \(\sum |z_g|^2\) is finite. The signed linear sum converges uniformly by period, from the exact trace, uniform proper-repeat bound, and summable transverse singleton error. Thus the finite period-cutoff equality-partition Möbius formula passes termwise to its finite partition expansion. Its block of type \((a,b)\) is \(S_{ab}=\sum_g z_g^a\bar z_g^b\). \(S_{11}=W\), while every block of total size at least 3 is uniformly bounded in supremum norm by \(\sum_g|\alpha_g|^3=O(1)\). A same-sign quadratic block \(S_{20}\) has Fourier coefficients at frequencies \(2d\) bounded by \(C/d\) by positive square mass alone. It is therefore uniformly bounded in each finite \(L^p\): for \(p\ge2\) apply Hausdorff–Young to the coefficients in \(\ell^{p/(p-1)}\); \(p<2\) follows by normalized Hölder. Equivalently, for integer \(h\) bound the \(h\)-fold convolution coefficient of \(d^{-1}\) by \(C_h(1+\log m)^{h-1}/m\), then use Parseval. The same holds for \(S_{02}\).

A partition made only of singleton blocks and opposite-sign pairs contributes a choice of \(\ell\) disjoint such pairs, in \(\ell!{k\choose\ell}^2\) ways. Each paired block bears Möbius coefficient \(-1\); the complementary singleton product integrates to \(M_{2(k-\ell)}\). Every other partition has at least one bounded-field block of size at least 2. Apply Hölder with exponents \(2k/d_J\) to its blocks of size \(d_J\). Each remaining singleton costs at most \(M_{2k}^{1/(2k)}\); each opposite pair costs \(W\). The bounded fields absorb at least two degree units, giving the remainder in (1). Enumerating the 15 partitions of four signs yields (2). The bounded \(L^2\) of \(S_2\), bounded \(L^\infty\) of \(S_{21}\), and \(\sum|\alpha|^4=O(1)\) give its error. Writing \(y=\sqrt{M_4}\), \(M_2\le y\), the lower estimate is \(D_{22}\ge y^2-(4W+C)y+2W^2-C\); minimizing this quadratic proves the first assertion of (3). Young's inequality absorbs \(4Wy+Cy\) into half the leading \(y^2\) plus \(O(1+W^2)\), giving the other two assertions. In general (1) similarly gives \(M_{2k}\asymp\) up to additive \(O_k((1+W)^k)\) and constants to \((D_{kk})_+\), and
\[
 D_{kk}\ge (\min_{v\ge0}(-1)^k k!L_k(v))W^k-O_k((1+W)^{k-1}).
\]
Indeed the main polynomial is \(W^k\int (-1)^k k!L_k(|F|^2/W)\). If \(M_{2k}^{1/k}\le C_k(1+W)\), its error is \(O_k((1+W)^{k-1})\); otherwise the positive leading moment dominates all other terms by Hölder. The indicated polynomial minimum is negative for \(k\ge1\), e.g. its exponential-weight integral is zero and the polynomial is nonconstant.

More generally replace \((k,k)\) in the formula by \((p,q)\); there are \(\ell!{p\choose\ell}{q\choose\ell}\) pairings. If for every \(p+q>0\) the normalized signed \(D_{pq}/W^{(p+q)/2}\to0\), moment induction in total order gives convergence of all mixed moments of \(F/\sqrt W\) to the standard circular complex Gaussian; the converse in moments holds as well (first use the even diagonal cases to bound all remainders). Here \(D_{p0}=0\) after integrating the positive carrier frequencies. For the physical \(-\log\det(I-r e^{ix}U_N)\) the same normalized moments transfer: the proper-repeat error has coefficients \(O(1/m)\) and hence bounded norm in every finite \(L^p\) by precisely the same Hausdorff–Young argument, and the transverse error is uniformly bounded. This is an equivalence/one-sided bound, not an actual CLT proof. Angular Gaussianity does not follow from the diagonal \(D_{kk}\) alone.
