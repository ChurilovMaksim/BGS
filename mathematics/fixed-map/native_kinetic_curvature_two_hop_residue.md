# Actual Hamiltonian resolvent curvature and two-hop residue identities

**BGS-TRACE-1055.**

Native \(U=U_N\), \(A=A_N=A^*\), \(U_s=e^{isA/N}U\), \(U\psi_a=\lambda_a\psi_a\), \(\lambda_a=e^{i\theta_a}\). Set \(w_{ab}=|\langle\psi_a,A\psi_b\rangle|^2\), \(s_a=\sum_b w_{ab}\), \(z_{a,r}=\sum_b w_{ab}\lambda_b^r\) and \(p_A(r)=N^{-1}\sum_a|z_{a,r}|^2\). The ellipticity/two-hop note shows that \(p_A\) bounds the unweighted positive Abel energy; we derive exact forms using differentiated unitarity and the actual parameter path. No new quantitative microscopic estimate follows.

## 1. Resolvent curvature equals the full two-hop Hardy observable

For \(x\) in the unit disk, put \(D_s(x)=(I-xU_s)^{-1}\), \(d_a(s,x)=\langle\psi_a,D_s(x)\psi_a\rangle\), with the basis fixed at \(s=0\). Denote
\[
 R_a(x)=\sum_b w_{ab}\frac{1+x\lambda_b}{1-x\lambda_b}.
\]
Twice differentiating the inverse at zero gives exactly
\[
 d_a''(0,x)=-\,\frac{x\lambda_a}{N^2(1-x\lambda_a)^2}\,R_a(x).
 \tag{1}
\]
Indeed \(U'_0=iAU/N,\ U''_0=-A^2U/N^2\), and the two terms in \(D_s''=D_sxU_s''D_s+2D_sxU_s'D_sxU_s'D_s\) combine to \(1+2x\lambda_b/(1-x\lambda_b)\) after diagonalizing the internal resolvent. For \(0<\rho<1\), ordinary Parseval gives
\[
  \sum_{r\in\mathbb Z}\rho^{2|r|}p_A(r)
      =\frac{1}{2N}\sum_a\Big[s_a^2+
             \int |R_a(\rho e^{i\theta})|^2\,d\theta/(2\pi)\Big].  \tag{2}
\]
Thus the full two-hop micro observable is precisely a squared norm of demodulated second resolvent curvature, not the curvature of an eigenphase or a trace-log alone.

There is also a finite clock expression. Define
\[
 Z_{a,m}=\lambda_a^{-m}\langle\psi_a,(\partial_s^2U_s^m)|_{s=0}\psi_a\rangle,\qquad
 t_{a,r}=\lambda_a^{-r}z_{a,r},\qquad Z_{a,0}=0.
\]
Expanding \(\prod_{j=0}^{m-1}e^{is\,\operatorname{Ad}(U)^jA/N}U^m\) in its order yields
\[
 -N^2 Z_{a,m}=m s_a+2\sum_{1\le r<m}(m-r)t_{a,r},
 \quad t_{a,r}=-\frac{N^2}{2}(Z_{a,r+1}-2Z_{a,r}+Z_{a,r-1}),\quad r\ge1. \tag{3}
\]
The real part of \(-N^2Z_{a,m}\) is \(\sum_b w_{ab}|\sum_{j=0}^{m-1}e^{ij(\theta_b-\theta_a)}|^2\), the actual one-hop Fejér kinetic. This real quantity is positive but its size does not estimate the squared, signed time second differences. The one-hop observable is anchored at \(\theta_a\); \(p_A(r)\) resolves relative differences \(\theta_b-\theta_c\) in the same row.

## 2. Scalar Schur complement and an exact budget; quantitative mismatch

Let \(P=|\psi_a\rangle\langle\psi_a|\), \(Q=I-P\), and
\[
 \Phi_a(s,x)=\frac{1-d_a(s,x)^{-1}}{x}
 =\langle\psi_a,U_s\psi_a\rangle+
 x\langle\psi_a,U_s Q(I-xQ U_s Q)^{-1}Q U_s\psi_a\rangle .
\]
This is the scalar unitary first-return function, continued at \(x=0\). To see it is inner for each real s, put \(v=(I-xQ U_s Q)^{-1}Q U_s\psi_a\) and apply \(U_s\) to \(\psi_a+xv\). Its two output components are \(\Phi_a\psi_a,v\); unitarity gives
\[
 1-|\Phi_a(s,x)|^2=(1-|x|^2)\|v\|^2 .
\]
Finite dimensionality implies rationality and boundary modulus one except at finitely many possible singular points; the identity was justified inside the disk first. Hence
\[
 \|\Phi_a(s,\cdot)-\Phi_a(s,0)\|_{H^2}^2
  =1-|\langle\psi_a,e^{isA/N}\psi_a\rangle|^2
  \le (s/N)^2(s_a-|A_{aa}|^2).                                  \tag{4}
\]
The last step is \(1-\cos u\le u^2/2\) applied to the difference of two independent spectral samples of A in state \(\psi_a\).

After removing the scalar first-order phase of the port, (1) and the first resolvent derivative give
\[
 \left.\partial_s^2\big(e^{-isA_{aa}/N}\Phi_a(s,x)\big)\right|_0
 =-\frac{\lambda_a}{N^2}\sum_{b\ne a}w_{ab}
                \frac{1+x\lambda_b}{1-x\lambda_b}.                 \tag{5}
\]
In fact \((d_a^{-1})''=(x\lambda_a/N^2)(R_a(x)-2x\lambda_a |A_{aa}|^2/(1-x\lambda_a))\); the subtracted part leaves the diagonal \(A_{aa}^2\) scalar, canceled by removing the phase. The offdiagonal Hardy energy is now also exact. Any use of (5) for the full energy must separately retain the \(w_{aa}\lambda_a^r\) row term, not assume exact absence of diagonal kinetic weight.

The Schur budget (4) is only order \(s^2/N^2\); the squared curvature term one would like to compare it to starts at \(s^4/N^4\) on each fixed interior radius. This mismatch is not fixed by formal coefficient differentiation of the boundary identity. For example, each nonconstant coefficient of \(\Phi(s,\cdot)\), at degree \(1\le m\le CN\), is a finite exponential sum in s of bandwidth at most \((m+1)\|A\|/N\). Choose a fixed Schwartz reproducer for this bandwidth; using the exact real s budget and the \(L^1\) norm of the differentiated reproducer weighted by \(|s|\) gives an upper bound \(O(N^{-2})\) for the sum of squared coefficient second derivatives. Multiplying back by \(N^4\) in (5) yields only \(O(N^2)\) for the row energy on the first \(CN\) clocks, worse than its trivial \(O(N)\) bound. A perturbation approximation of these first-return coefficients on \(s\) of order \(N\), if available, would be one route to reaching \(O(1)\). Physical log-scale transport does not establish such an approximation, and direct differentiation of the short-parameter budget does not yield it.

The exact shifted bare generator \(A_-=U^* A U=M^*AM\) cannot be used as an independent spectral averaging parameter at the opposite end: \(e^{isA/N}Ue^{itA_-/N}=e^{i(s+t)A/N}U\). This exact identity uses only the actual conservation in the pin and is not an assumption about near phases.

## 3. Exact residue derivatives for the two-hop observable

Fix b and \(1\le j<b\). Define the two Hermitian commuting twists \(H_{j,\nu}\) in the original eigenbasis by \(h_{j,1}(\theta)=\cos j\theta\), \(h_{j,2}(\theta)=\sin j\theta\). Under \(V_{s,\nu}=e^{isH_{j,\nu}/N}U^b\) keep the original A and W weights; set
\[
 p^{b,j,\nu}_{A,s}(r)=\frac1N\sum_a
  \left|\sum_c w_{ac}\exp(ir[b\theta_c+s h_{j,\nu}(\theta_c)/N])\right|^2 .
\]
For \(r\ne0\) the exact identity is
\[
 \frac{N^2}{2r^2}\sum_{\nu=1}^2
       \big(\partial_s^2p^{b,j,\nu}_{A,s}(r)\big)_{s=0}
 =\frac{p_A(br+j)+p_A(br-j)}2-p_A(br).                           \tag{6}
\]
Upon squaring, differentiation weights each pair \(c,d\) by \(-r^2|e^{ij\theta_c}-e^{ij\theta_d}|^2/N^2\) after summing \(\nu\). This proves the formula directly. Summing \(j\) reconstructs the physical weighted full-band two-hop energy with the same neighboring-clock interpolation as for the unweighted residue formula, adding \(O_b(1/\log N)\) by the existing positive two-hop energy \(O(N/\log N)\) and Lipschitz weight error \(O_b(N^{-1})\). It does not improve the actual row moment rate: the derivative weight vanishes on identical phases and remains small for the nearby phases that dominate the unsigned microscopic question. No microscopic lower gap estimate follows from the exact folded nonalias result at b=42.

These identities reduce the problem to genuine long-clock differentiated row propagation or signed second differences at the correct scale. They are exact at finite N, but neither an \(O(1)\) native \(A_2\) bound nor a quantitative native rare-clock exclusion is obtained.
