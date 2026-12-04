# Indexed-neutral coefficients of the Heisenberg-time packet expansion

**Scope.** This note treats one deterministic selection from the proper, pure rank-one-wing, joint-zero part of the signed two-path expansion for the [fixed kicked cat map](physical_kick_trace_decay.md). It neither proves pair correlation for the physical unitary nor changes the open [signed Heisenberg comparison](../open_questions.md). Spectral labels mean eigenvector indices, not distinct eigenvalue values; repeated eigenvalues do not change the selection. No randomness is used.

## 1. Definition and finite scalar identity

Let \(N\) be odd, \(L=1+\lceil\log N/8\rceil\), \(\beta=N/L\), \(m\) be time, and \(u=m/N\). The rank-one wing is \(J=\mathbf1\mathbf1^{\mathsf T}/N\), in the normalization of [intensity mixing](position_chain_mixing.md). The selected coefficient \(S_m\) is obtained from the proper maximal-packet expansion as follows. Keep the joint-zero, geometrically pre-vetoed configurations. Sum the common-order two-step seam chains into the subsequent packets, retain only the \(J\) wing at each surviving packet, and omit the separately grouped full rotations and all-seam cycles. On each resulting relative cycle, expand its trace in the indexed eigenvalues \(\zeta_j\) of \(U_N\). Keep precisely those terms for which the total signed exponent is zero at each eigenvalue index. This is an exact algebraic projection; in particular, different relative cycles can exchange exponents at the same index.

Here is an equivalent scalar definition requiring no path implementation. All \(z\)-coefficients in the following identity are taken before integrating in \(Y\):
\[
\begin{gathered}
a=z^L,\qquad V=\frac{1+z}{1-z},\qquad k=1-v,\qquad t=\frac{Ya}{N},\\
D_N(z,Y,v)=e^{Ya}\left(1-\frac{t}{\sqrt{1+2kVt+(kt)^2}}\right)^N,\\
\frac{S_m}{m^2}
 =\int_0^1\int_0^\infty \frac{e^{-Y}}Y\,[z^m]\bigl(D_N(z,Y,v)-1\bigr)\,dY\,dv .
\tag{1}
\end{gathered}
\]
The radical is the formal branch equal to \(1\) at \(t=0\). The coefficient for \(m\ge1\) is a polynomial in \(Y\) of degree at most \(\lfloor m/L\rfloor\), with no constant term.

For clarity, the following verifies the factors in (1). After the seam sum, each \(J\) packet takes \(L\) baseline steps on both clocks and an outgoing contact has at least one of its two free gaps equal to \(1\). If its relative cycle is a singleton, equality of both gaps to \(1\) is forbidden by maximality. With \(z=xy\), the charge generator at indexed eigenvalue \(\zeta\) is
\[
g=\frac{1-z}{(1-x\zeta)(1-y\zeta^{-1})}.
\]
It is \(g-1\) rather than \(g\) at a singleton. For \(p\) surviving packets the two-root factor is \(m^2/p\), the wing factor is \(N^{-p}\), and the combined sign is \((-1)^p\). Fix the \(x\) cyclic order. The sum over the \(y\) cyclic orders, on a class weight of the relative permutation, equals the sum over all relative permutations with the beta-integrated cycle factor \(f_r(v)=(1-v)^r-(-v)^r\). To see this, the determinant of \((1-v)I+v\sigma\) on the permutation representation is \(\prod_{\gamma}f_{|\gamma|}(v)\). On integrating \(v\), its coefficient on \(\wedge^j\) of the standard representation is \(1/(p\binom{p-1}{j})\). The full-cycle character identity gives the same weights: precisely the hook characters are nonzero on full cycles, with values \((-1)^j\), so averaging the product of two full cycles gives \((p-1)!/\binom{p-1}{j}\) against each hook character. This proves the claimed finite class-weight identity.

The labeled cycle index, including the singleton veto, is therefore
\[
e^{-NT}\prod_{j=1}^N \frac{1+vTg_j}{1-kTg_j}.
\]
Taking each indexed phase's constant Fourier coefficient leaves, per label, \(1+T(1-2kVT+(kT)^2)^{-1/2}\). This follows by extracting the constant Laurent coefficient of \(g/(1-kTg)\). Substituting \(T=-Ya/N\) gives \(D_N\). The \(p!\) from the labeled cycle index and the factor \(1/p\) in the two-root count yield \((p-1)!\), which is precisely the \(Y\)-moment in (1).

### A uniform tail bound used below

For a fixed source order \(p\), the selected charge-balanced terms all have sign \((-1)^p\). Thus the absolute source-order variation is bounded by enlarging the relative count to all permutations with positive cycle weight \(1\), retaining the singleton veto. Its positive generating function is \(e^{-NT}(1+T(1-2VT+T^2)^{-1/2})^N\). Use \(z=e^{-x/L}\), \(T=t_0/L\) with \(4t_0<x\). With \(\kappa=p/\beta\), the upper exponential rate, divided by \(\beta\), after the normalization and the time delay, is at most
\[
 ux+t_0\big[(1-4t_0/x)^{-1/2}-1\big]
 +\max_{0\le\kappa\le u}\kappa\big[\log(\kappa/t_0)-1-x\big].
\tag{2}
\]
This follows directly by positive coefficient extraction and Stirling; the value at \(\kappa=0\) is interpreted continuously. Polynomial factors do not affect the rate. For \(u\le.8\), \((x,t_0)=(.7,.15)\) gives a rate below \(.81\); for \(u\le2\), \((x,t_0)=(7/6,.23)\) gives a rate below \(2.61\). The last maximum is zero in both cases by convexity and the respective endpoint inequalities. For the coefficient-first tail \(Y\ge b\beta\), the relative moment tail at source order \(p\) is the \(\Gamma(p,1)\) upper tail. At \(b=3,u\le.8\), Chernoff tilt \(2/3\) bounds it by \(\exp[(-2+.8\log3)\beta]\); at \(b=8,u\le2\), tilt \(3/4\) gives \(\exp[(-6+2\log4)\beta]\). Both beat (2). This bounds the actual finite-coefficient tails, not a purported integral of a positive-real generating function beyond its Taylor radius.

## 2. A subcritical coefficient law

Let
\[
f(u)=\frac{\sqrt{1+4u^2}-1}{2u}.
\]
For \(u\) in any compact subinterval of \(0<u\le3/4\), \(S_m/m=f(u)+o(1)\) uniformly. A stronger range is obtained in §3. Here is the underlying coefficient inversion.

For each remaining \(Y=\beta A\), set \(z=e^{-w/L}\), \(w=x+iy\), and use a Cauchy circle of radius \(e^{-x/L}\) with
\[
x=.28A+.4875A^2 \ (A\le.4),\qquad
x=.19+\log(.2+2A)\ (.4\le A\le3).
\]
Put \(B=Ae^{-w}\), \(R=1+4kB/w\). The companion replay certifies \(\Re R>0\) and
\[
\tfrac34 x/A-1+\Re[e^{-w}(1-R^{-1/2})]<-1/2000
\]
for \(1/200\le A\le3,\, |y|\le8,\,0\le k\le1\). Small \(A\) is covered by replacing \(R\) with \(R_*=1+4kA/w\): \(|R-R_*|\le4A\), \(\Re R_*\ge1\), and \(\Re R_*^{-1/2}\ge\sqrt{.28/4.28}\); also
\(\lvert(1-e^{-w})(1-R_*^{-1/2})\rvert\le2A\).
For \(8\le |y|\le\pi L\) use \(|1-z|\ge 2\sqrt{|z|}|y|/(\pi L)\) and \(Ae^{-x}<.414\); the exact finite radicand differs from \(1\) by less than .33 for large \(N\). The bounded-angle finite radicand differs from \(R\) by \(O(A/L^2)\), uniformly down to \(A=0\). On each circle the positive-real-part radicand extends to the disk by the harmonic minimum principle. In particular these are valid Cauchy contours. Their exponential weight including \(e^{-Y}\) is at most \(e^{-cY}\).

Differentiate before bounding. With \(R_L=1+2kVt+(kt)^2\) and \(\gamma=1-t/\sqrt{R_L}\),
\[
\frac{D_N'}{D_N}
=Ya'\left(1-\frac{R_L^{-1/2}}{\gamma}\right)
+\frac{Ya R_L' R_L^{-3/2}}{2\gamma}.
\]
The leading derivative cancels. Its magnitude is at most \(C(Y^2/N)(|V'|+L(1+|V|))\). Because \(1-|z|\asymp Y/N\), angular integrals of these two terms have sizes \(O(N/Y)\) and \(O(L(1+\log(N/Y)))\). This gives an integrable bound \(C(1+Y)e^{-cY}\) for \(e^{-Y}|m[z^m]D_N|/Y\).

At fixed \(Y\), write \(z=e^{-s/N}\). The limiting line is \(\Re s=.28Y\); the differentiated integrand tends to \(-\partial_s e^{-Yq}\), \(q=(s/(s+4kY))^{1/2}\). The outer time arc \(|\Im s|>T\) costs \(O_Y(T^{-1}+L\log N/N)\) by the same derivative estimate. Move each limiting line to a fixed \(\Re s=s_0>0\). There \(\Re q\ge\sqrt{s_0/(s_0+4kY)}\), \(|q|\le1\), and \(|q'|\le2kY/|s|^2\); absolute joint integrability justifies Fubini. Thus the inverse in question is that of \(-F'(s)\), with
\[
F(s)=\int_0^1\int_0^\infty(e^{-Yq}-e^{-Y})\,\frac{dY}{Y}\,dk
    =\int_0^\infty e^{-su}\frac{f(u)}u\,du.
\]
For real \(s>0\) the last equality follows from \(x=Y(1+4kY/s)^{-1/2}\), whose inverse is \(Y=x\exp(\operatorname{arsinh}(2kx/s))\); the logarithmic lower-end divergences cancel. Then integrate \(k\) and use holomorphy on the right half-plane. The derivative gives the claimed coefficient. Uniformity follows by the same dominated bounds along every sequence with \(m/N\) convergent in the compact set.

## 3. Transition to actual conjugate saddles

For \(z=e^{-W/L}\) define the exact phase
\[
\Phi_{u,L}(A,W,k)=uW-A+B+
 L\log\left(1-\frac{B}{L\sqrt{1+2k(B/L)\coth(W/(2L))+(kB/L)^2}}\right),
\quad B=Ae^{-W}.
\tag{3}
\]
The branches continue from the real positive contour. The limiting phase is \(uW-A+B(1-R^{-1/2})\) with \(R=1+4kB/W\). At \(k=1\) put \(h=R^{-1/2}\). Its stationary equations reduce to
\[
E=1-\tfrac12(h+h^3),\quad W=\log E,\quad
A=\tfrac14(h^{-2}-1)WE,\quad
u=A+\frac{(1-h^2)^2}{8h},\quad
\Phi_\infty^*=WA .
\tag{4}
\]
The indicated upper branch has \(\Im W>0\). The companion onset replay isolates its zero real action at
\(u_*\in(.7946759155,.7946759157)\); the action derivative in \(u\) is \(W\).

Keep \(A\le.4\) real with the same radius as §2. The normalized low-\(A\) replay in \(y/A\) gives \(G/A<-.005\) for the limiting real-part bound at \(u=.794675916\) on \(0\le y/A\le8\); the other angles follow from \(|R-1|\le1/2\) for \(y\ge8A\) up to a bounded angle and the elementary far estimate above. Thus §2's derivative argument, applied only to \(Y\le.4\beta\), still produces \(f(u)+o(1)\).

On \(.4\le a\le3\), use the piecewise interpolation in the companion exterior replay, deforming \(A=a\) to \(a+i\eta(a)\) in the upper half-angle interval and to the conjugate in the lower. The shifted and original real parts of \(R\) are both positive on the whole exterior; positivity persists between them by affinity in the imaginary shift. Finite \(L\) and the all-angle bounds preserve the relevant branches. On \(.64\le a\le.8\) the prescribed slope is exactly \(W=a+\text{constant}+iy\) and the height \(\Im A\) is constant. The local companion replay certifies the stationary root, negative-definite real Hessian in \((a,y)\), and \(\Re\partial_k\Phi>0\) at the terminal \(k\)-edge (indeed on the stated local \(k\) interval). Recenter the intercept and height through the true finite-\(L\) saddle with the cutoff and \(10^{-7}\) margins of the replay. The exterior bound \(< -10^{-4}\), off the local box, includes both \(y\)-sweeps and the subtracted-one phase \(ux-a\).

The exact two-form on this part is
\[
\frac{m}{2\pi iL}e^{\beta(uW-A)}(D_N-1)\frac{dA\wedge dW}A .
\]
It is holomorphic where the homotopy is performed, hence closed; the \(A\)-endpoint sweeps vanish and the \(y\)-sweeps have the certified negative exponent. On the local upper contour \(dA\wedge dW=i\,da\,dy\). The upper saddle has two Gaussian coordinates and one one-sided \(k=1\) endpoint; the lower contributes its conjugate. For \(u\) in a sufficiently small fixed neighborhood of \(u_*\), put
\[
C_L(u)=\frac{u}{A_L^*\,(\partial_k\Phi_{u,L})^*\,\sqrt{\det(-H_L)}} .
\]
The Hessian \(H_L\) is in \((a,y)\), and the square root is the Gaussian branch. The result is the actual mixed asymptotic
\[
\frac{S_m}{m}
 =f(u)+\frac{2}{\beta}\Re[C_L(u)e^{\beta\Phi_{u,L}^*}]
 +o(1)+o\big(\beta^{-1}e^{\beta\Re\Phi_{u,L}^*}\big).
\tag{5}
\]
The remainders are absolute on the displayed scales, including at a phase zero. For any compact subinterval of \(0<u<u_*\), use the contour recentered only at the limiting \(u_*\) maximum: \((u-u_*)\Re W\) lowers the whole high-\(A\) part uniformly, giving \(S_m/m\to f(u)\).

The limiting height zero is not the finite competition point. In a neighborhood of the saddle,
\[
\Phi_{u,L}=\Phi_{u,\infty}-\frac{B^2h^2}{2L}+O(L^{-2}),
\quad
u_{*,L}=u_*-\frac{.03105893\ldots}L+O(L^{-2}).
\]
The last coefficient follows from \(-\Re(B_*^2 h_*^2)/2=.01931456\ldots\) and \(d\,\Re\Phi^*/du=\Re W^*\). The saddle competes with the order-one background at
\(\beta\Re\Phi_{u,L}^*=\log\beta\), in an actual time window of width \(O(L)\) in \(m\). At \(m=\operatorname{round}(u_*N)\) its signed positive and negative limsup rates on the \(N/L^2\) scale are both \(.01931456\ldots\): fixed-\(L\) odd-dimensional plateaus sample the nonzero phase increment \(2\Im\Phi_{u_*,L}^*/L+o(1/L)\). This is a subsequence conclusion, not a sign at every dimension. All phases in (5) remain finite-\(L\).
