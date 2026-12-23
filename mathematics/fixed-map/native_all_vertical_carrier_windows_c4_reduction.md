# All transverse shifts in the seven fixed carrier windows of eight vertical rails

**BGS-TRACE-1031.**

Use the original ordinary-half Weyl quantization, \(K=e^{iN\tau A_N}\), \(U=KM\), \(\tau=10^{-80}\). Let \(q_i\) be the eight zeros of \(a(q)=(1+\cos(14\pi q))(1-\cos(2\pi q))/100\). Write \(V(q)=g(q,p)-a(q)\cos(2\pi p-\alpha_0)\), \(S_i=\tau V(q_i)\), \(\beta_i=\tau V_q(q_i)/(2\pi)\), and let \(I_N\) be the union of the seven distinct q-frequency windows \(|k-N\beta_i|\le C\sqrt N\) for any fixed \(C>0\). **The transverse frequency \(\ell\) is arbitrary** in the centered N-grid.

In the selected linear four-cycle formula (9), the portion of the exact Weyl insertion with q-frequency in \(I_N\) can be replaced, at \(o(1)\) error, by the explicit principal packets below. This includes all off-rail stationary branches **within these q-frequency windows** and the exact matrix WKB error. Nothing is asserted for q-frequencies outside \(I_N\), or for the signed Heisenberg contribution of the principal packets themselves.

## 1. Exact mixed symbol and phases

Let \(q=x/N,\ p=y/N\), \(e_p(q)=N^{-1/2}e^{2\pi iNpq}\), and \(\mathcal K_N(q,p)=\sqrt N e^{-2\pi iNpq}(Ke_p)(q)\). The ordinary midpoint Weyl \(W_{\ell,k}\) acts by \(W_{\ell,k}f(q)=e^{2\pi i k(q+\ell/(2N))}f(q+\ell/N)\), using integer lifts. With the discrete two-dimensional Fourier coefficient \(u_{\ell,k}\) of \(\mathcal K_N\), the exact trace identity is
\[
 \kappa_{\ell,k}=e^{-\pi i k\ell/N}u_{\ell,k},\qquad
 |\kappa_{\ell,k}|^2\kappa_{\ell,k}W_{\ell,k}
   =|u_{\ell,k}|^2u_{\ell,k}\; e^{2\pi i kq}T_\ell,\qquad
 T_\ell f(q)=f(q+\ell/N).                                      \tag{1}
\]
Indeed \(K(q,q+\ell/N)=N^{-1}\sum_p e^{-2\pi i\ell p}\mathcal K_N(q,p)\) by exact Fourier inversion, and the conjugate ordinary midpoint phase in the Weyl scalar product is \(e^{-2\pi ik(q+\ell/(2N))}\). The extra phase cancels exactly when the cubic coefficient is multiplied back by the Weyl. This is a mixed position/input-momentum symbol, not the midpoint center generating function; the weighted matrix representatives still have their stated ordinary-gauge meaning.

Use the actual mixed WKB \(\mathcal K_N=e^{iNS}B_0+E\) as in the q0 principal packet theorem: the real grid RMS norm of E is \(O_\tau(N^{-1})\), and \(\|S/\tau-g\|_{C^4}<10^{-60}\) (the same strip integral plus four Cauchy derivatives). Discrete two-dimensional Parseval gives a coefficient \(\ell^2\) error \(O_\tau(N^{-1})\), uniformly with no restriction on \(\ell\). On the centered frequency grid the noncentral aliases of the smooth WKB term are \(O_{\tau,A}(N^{-A})\) per coefficient by nonstationarity: a noncentral alias has a coordinate of absolute normalized frequency \(\ge1/2\), while \(|\nabla S|/(2\pi)<.001\). Consequently one may use the ordinary Fourier integrals, retaining the exact \(\ell^2\) error just stated.

## 2. Uniform q decomposition and the reduced off-rail folds

Use angular variables \(\theta=2\pi q,\ \varphi=2\pi p-\alpha_0\); the q slope target is \(k/(N\tau)\) for \(S/\tau\) in the angular coordinate. The eight rail slopes divided by \(\tau\) lie in \([-.210,.183]\), and the only repeated one is zero at 0 and 1/2. This follows from the dimensionless slope \(-\sin\theta/5+(\cos\theta+\cos2\theta)/50\) at the seven odd multiples of \(\pi/7\) and its exact zero at \(q=0\). The six nonzero intervals and all their reflections are disjoint, as in the exact rational slope script. For sufficiently large N all target slopes are in \([-.212,.185]\).

The bound \(|g_\theta+7\sin7\theta|\le1.96\) makes q-stationarity possible only on the disjoint fixed intervals \(|\theta-j\pi/7|<\arcsin(1/3)/7\), \(0\le j<14\). At the two walls of each interval the target-subtracted q derivatives have opposite signs, since \(7/3>1.96+.212\). Inside each interval \(|g_{\theta\theta}|>31\), since \(|g_{\theta\theta}+49\cos7\theta|<15\) and \(|\cos7\theta|\ge\sqrt{8/9}\). All inequalities persist for \(S/\tau\). Thus each interval has one smooth analytic q-critical branch for all p and k in any window, with a uniform interior margin. Use smooth fixed q cutoffs equal to one on their critical locations, and ordinary uniform stationary phase in q. Nonstationary q pieces have arbitrary inverse-power bounds uniformly before the p-Fourier integral.

Matching true-rail branches are uniformly \(O(N^{-1/2})\) from their own vertical because \(S_q(q_i,p)=2\pi\beta_i\) exactly and the q curvature is bounded below. Every other branch stays at least \(10^{-6}\) in q away from all verticals: on each unmatched vertical strip the exact slopes differ by a fixed lower margin, and the q derivative changes by at most \(\sup|g_{\theta\theta}|\,2\pi\cdot2\cdot10^{-6}<.001\) there in normalized slope units. The other matching rails, if present, already have their unique q roots inside their strips. Consequently the remaining branches obey \(a(q)>3\cdot10^{-23}\), by the two sine chord bounds already used in the q0 theorem.

On an off-rail branch of the unperturbed \(g\) at fixed q slope, put \(H=g_{\theta\theta}=V''+a''\cos\varphi\) and \(R=a'^2/(aH)\), with angular derivatives. On that q branch the reduced angular p-phase \(\psi\) obeys
\[
  \theta_\varphi=a'\sin\varphi/H,\qquad
  \psi_\varphi=-a\sin\varphi,\qquad
  \psi_{\varphi\varphi}=-a(\cos\varphi+R\sin^2\varphi).           \tag{2}
\]
The product defining \(a\) gives \(|a'|/\sqrt a\le(14+2)/10=1.6\), hence \(|R|\le2.56/31<.083\). Differentiating R along the branch, use \(|a'|\le.16,\ |a''|\le1.14,\ |V'''|+|a'''|\le450\), so \(|H_\varphi|\le450(.16/31)+1.14<3.47\) and
\[
 |R_\varphi|
 \le\frac{2(2.56)(1.14)+(2.56)^2+(2.56)(3.47)}{31^2}<.023 .
\]
When \(|\cos\varphi|\ge .1\), the sign of \(\psi_{\varphi\varphi}\) is the corresponding opposite sign of \(\cos\varphi\). When \(|\cos\varphi|\le .1\), differentiation of (2) gives \(|\psi_{\varphi\varphi\varphi}|>.94a\), with the sign of \(\sin\varphi\). For the latter bound, use \(|\sin\varphi|\ge\sqrt{.99}\), subtract \(.023+.0166\) from the derivative of the parenthesis, and subtract at most \(.083(.1+.083)\) from differentiating a. Thus each branch has exactly two simple p-folds, both uniform, with \(\psi''\) bounded away from zero outside two fixed neighborhoods. For the actual \(S/\tau\) these inequalities hold with slightly weakened margins. To see the quantitative stability, compare its q root with that for g at the same target: displacement is at most \(\|S/\tau-g\|_{C^1}/30\), then differentiate the root relation twice. The formulas use only derivatives through order 3 and denominators \(|H|>30\); using C^4 bounds (all coordinate angular derivatives of g of order at most 4 are less than \(4\cdot9^4\)) gives absolute changes in reduced derivatives through order 3 at most \(10^{12}\|S/\tau-g\|_{C^4}\). This is far smaller than the fixed lower a margin on those branches. Reintroducing \(\tau\) changes fixed constants only. All claims hold with moving k and fold parameters.

## 3. Uniform fold sixth-moment sum, including transition

After q stationary phase each off-rail main term has the form \(N^{-1/2}\int a_*(p,k)e^{iN\psi(p,k)-2\pi i\ell p}\,dp\), with uniform smooth amplitude. The q stationary-phase remainder \(O_\tau(N^{-3/2})\) is uniform as a function of p, taken *before* inserting the transverse Fourier carrier. Parseval therefore bounds its \(\ell^2\) norm over the transverse labels by \(O(N^{-3/2})\) for each k, hence \(O(N^{-5/4})\) over all \(I_N\).

Near a fold \(p_c=p_c(k)\) set \(\lambda=2\pi\ell/N\), \(d=|\lambda-\psi'(p_c,k)|\). On its fixed local chart \(|\psi''|\asymp_\tau |p-p_c|\) and \(|\psi'(p)-\psi'(p_c)|\asymp_\tau (p-p_c)^2\). For \(d\le N^{-2/3}\), the third-derivative estimate bounds the integral by \(C_\tau N^{-1/3}\). For \(d>N^{-2/3}\), split at a sufficiently small fixed multiple of \(\sqrt d\). On the inner part \(|\psi'-\lambda|\ge d/2\), monotone separately on either side of \(p_c\), so one derivative gives \(O((Nd)^{-1})\). On the two outer parts \(|\psi''|\gtrsim\sqrt d\), giving \(O(N^{-1/2}d^{-1/4})\). Cutoff total variations stay bounded; if \(\sqrt d\) exceeds the chart size use the inner nonstationary bound on all of it. The inner bound is no larger than the outer bound when \(d\ge N^{-2/3}\). Off the fold charts the second-derivative estimate gives \(O(N^{-1/2})\).

Define \(h=|\ell-N\psi'(p_c,k)/(2\pi)|\). There are \(O(N^{1/3})\) labels with \(h\lesssim N^{1/3}\), and those contribute \(O(N^{-5/3})\) to the sixth moment. On the other labels the sixth-power bound is \(O(N^{-3/2}h^{-3/2})\), whose sum is also \(O(N^{-5/3})\). The regular charts contribute only \(O(N\cdot N^{-3})=O(N^{-2})\). The offset need not be an integer. A finite partition and the finite-power triangle inequality preserve the bound. Therefore if \(s_{\ell,k}\) denotes the total off-rail main contribution,
\[
 \sum_{k\in I_N}\sum_{\ell}|s_{\ell,k}|^6
   \ll_\tau \sqrt N\,N^{-3}N^{-5/3}=O_\tau(N^{-25/6}).            \tag{3}
\]
The pure off-rail cubic term has normalized HS, and hence nuclear, norm \(O_\tau(N^{-25/12})=o(N^{-2})\).

## 4. Principal packet and coherent coincidences

For a matching rail \(i\), \(s=(k-N\beta_i)/\sqrt N\) lies in a fixed bounded interval. Q stationary phase and the uniform expansion of its critical value give the leading term
\[
 r_i^0(\ell,k)=N^{-1/2}e^{iNS_i-2\pi ikq_i}F_{i,\ell}(s),
\quad
 F_{i,\ell}(s)=\int_0^1 e^{-2\pi i\ell p+i\pi\,\mathrm{sgn}(H_i)/4}
 \sqrt{2\pi/|H_i(p)|}\exp\left(-i(2\pi s)^2/(2H_i(p))\right)dp, \tag{4}
\]
where the actual \(H_i=S_{qq}(q_i,p)\) is the signed nonzero sinusoidal curvature of the q0 theorem, valid for each vertical; \(B_0(q_i,p)=1\) exactly. The next term \(r_i^1\) has prefactor \(N^{-1}\) and the same q carrier with a smooth p,s profile. Both profiles' \(\ell\)-Fourier coefficients, including all fixed derivatives in s, have arbitrarily fast decay in \(|\ell|\): perform q stationary phase before Fourier-in-p, with the phase already expanded in the bounded s variable. The q expansion remainder has coefficient \(\ell^2\) norm \(O(N^{-5/4})\) over all windows by the same p-Parseval count as above. Combined with the exact grid WKB error this costs \(O(N^{-1})\) in coefficient \(\ell^2\).

Let \(r^0=\sum_i r_i^0\) within each common slope window, adding coincident slopes *before* taking the cubic. Define the principal matrix
\[
  D_{\rm prin}=\sum_\ell D_\ell(q)T_\ell,\qquad
  D_\ell(q)=\sum_{k\in I_N}|r^0(\ell,k)|^2 r^0(\ell,k)e^{2\pi ikq},
  \qquad A_{\rm prin}=D_{\rm prin}K^*.                          \tag{5}
\]
Only q=0 and q=1/2 share a slope, both zero. Write \(x=e^{iN\tau(.9)} F_{0,\ell}(s)\), \(y=e^{-iN\tau(1.1)}F_{1/2,\ell}(s)\) in that window. Its leading coefficient is \(N^{-1/2}(x+(-1)^k y)\). Therefore its cubic has **only** the two spatial carriers 0 and 1/2, with respective profiles
\[
  |x|^2x+2|y|^2x+y^2\bar x,\qquad
  |y|^2y+2|x|^2y+x^2\bar y.                                    \tag{6}
\]
All bounds are uniform in the rapid relative N-dependent phase. Averaging the even and odd fourth powers gives
\[
 \tfrac12(|x+y|^4+|x-y|^4)
     =(|x|^2+|y|^2)^2+4(\Re(x\bar y))^2.
\]
Thus exact coincidence of the two slopes does not algebraically remove the leading packet. Also the \(\ell\) and \(-\ell\) profiles do not appear with opposite sign: shifting p to the cosine origin in \(H_i\) writes \(F_{i,\ell}(s)=e^{-i\ell(\alpha_0-\tau V_q(q_i)/2)}\widetilde F_{i,\ell}(s)\), where \(\widetilde F_{i,-\ell}=\widetilde F_{i,\ell}\) because the integrand in (4), after the shift and before Fourier transform, is even in p. In the zero-slope group both rails have the same shift of p origin. After extracting it, the two transverse shifts have equal profile coefficients, not cancelling ones. This is an exact statement about principal symbols, not spectral signs.

## 5. Mixed cubic terms and the timed linear consequence

The exact coefficient equals \(r^0+r^1+s+e\), where \(s\) is (3), and e has \(\ell^2=O(N^{-1})\). All coefficients have pointwise size \(O(N^{-1/2})\) from the q stationary analysis and the exact \(\ell^2\) residual. Thus inserting or removing e in the cubic costs \(O(N^{-2})\) in Fourier \(\ell^2\) by the cubic Lipschitz bound, and therefore no more in normalized nuclear norm by exact Weyl orthogonality. The terms linear in \(r^1\) with two \(r^0\) inputs are order \(N^{-2}\) packets with rapidly decaying transverse profiles; terms with two factors \(r^1\) have smaller \(\ell^2\) norm. The pure s cubic was handled in (3).

For the terms involving both \(r^0\) and \(s\), first fix any \(0<\epsilon<1/2\) and restrict \(|\ell|\le N^\epsilon\). This normalized transverse slope tends to zero, so the off-rail critical branches are standard two-dimensional Morse branches there, away from their p-fold endpoints. In (2), a small physical p slope forces \(|\sin\varphi|\ll1\) since all these branches have \(a\ge c_\tau>0\), and then \(\psi''\ne0\). At the limiting slope pair \((\beta_i,0)\), each off-rail stationary point analytically continues to \((k/N,\ell/N)\). Its leading coefficient is
\[
 N^{-1}e^{iN c_j-2\pi i(kq_j+\ell p_j)}G_j(s,\ell/\sqrt N)
       +O_\tau(N^{-3/2}),
\]
with smooth uniformly bounded derivatives on compact \((s,\ell/\sqrt N)\), by Taylor expansion of its stationary critical value through quadratic order in the two slopes. If there are multiple branches use their finite sum. Thus the cubic terms \(2|r^0|^2s+(r^0)^2\bar s\) are finite sums of \(N^{-2}\) q-Fourier packets at fixed real carriers \(q_i-q_{i'}+q_j\) or \(q_i+q_{i'}-q_j\), with profiles and first s derivatives decaying rapidly uniformly in \(\ell\). The subleading stationary errors and the terms with two s factors have \(\ell^2=o(N^{-2})\), using \(|s|\ll N^{-1}\) on this low-shift range and rapid decay of every \(r^0\) or \(r^1\) factor. On \(|\ell|>N^\epsilon\), all mixed terms with a rail input have arbitrarily small \(\ell^2\) norm by rapid rail Fourier decay and the uniform \(O(N^{-1/2})\) pointwise bounds.

Each such \(N^{-2}\) packet has normalized nuclear norm \(O(N^{-2}\log N)\) after summing the transverse shifts: for each \(\ell\) apply discrete Abel summation in k, including the hard window endpoints, to bound the absolute q-multiplier by \(C_m N^{-2}(1+|\ell|)^{-m}\min(\sqrt N,\mathrm{dist}(q,\xi)^{-1})\); its sampled average is at most \(C_m N^{-2}(1+|\ell|)^{-m}\log N\). Right multiplication by \(T_\ell\) or \(K^*\) preserves nuclear norm. Summing over shifts and the finite list of carriers proves
\[
 \|A_{\mathrm{exact\ on}\ I_N}-A_{\rm prin}\|_{1,N}
        \ll_\tau N^{-2}\log(2+N).                               \tag{7}
\]
With the mixed/monochrome exponent-vector count in the q0 theorem, the selected four-cycle coefficient is bounded by
\(\displaystyle O_\tau(N^2(\log N)^{-3/2}\|A\|_{1,N})\).
Hence (7) costs \(O_\tau((\log N)^{-1/2})\) in that coefficient. This proves the claimed all-transverse-shifts reduction within the given windows. Neither the rest of the q-frequency square nor the principal packet's long-clock correlations are evaluated.
