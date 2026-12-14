# Sharp sorted Weyl-column law of the literal kick (BGS-TRACE-728)

Scoped analytic proof with independent audit, 14 December 2026. Use the actual
\(U_N=K_NM_N\), \(K_N=\exp(iN\tau A_N)\), \(\tau=10^{-80}\), zero
boundary, and odd \(N\) from
[the original definitions](../../record/remaining_breakthrough_task_20261021.md).
No change in kick, spectral unfolding, time ordering, or measurement
average is involved. The theorem concerns the Fourier geometry of a
single kick residual, **not** the unmarked multi-step band.

For the centered residue square choose \(|k|,|\ell|\le(N-1)/2\);
write \(\mathsf W_N(k,\ell)=(-1)^{k\ell}T_N(\ell,k)\), and let
\(K_N=\sum_{k,\ell} \kappa_N(k,\ell)\mathsf W_N(k,\ell)\). Normalized
Hilbert--Schmidt norm is denoted by \(\|\,\cdot\,\|_2\).
Set \(p_N(k)=\sum_\ell|\kappa_N(k,\ell)|^2\); it is a probability
mass on the \(N\) residues. For \(Z=N\tau\), write \(S_s\) for the sum of the \(s\) largest
values of this law. With absolute constants for the specified symbol,
\[
 \boxed{\quad S_s\asymp \frac{s}{s+Z}\log(2+Z/s)
       \quad(1\le s\le N),\qquad
       \sum_k p_N(k)^2\asymp (1+Z)^{-1}.\quad}                     \tag{Q1}
\]
In particular \(\max p_N\asymp\log(2+Z)/(1+Z)\).
For a fixed mass fraction \(0<\lambda<1\), the minimum number of
columns capturing it is \(\Theta_\lambda(1+Z)\).
The same estimates hold, as statements about one kick only, uniformly
for \(0<t\le10^{-30}\) with \(Z=Nt\) if \(\tau\) is replaced by \(t\)
throughout \(K_N\). At the literal fixed time this gives
\(\sum_{k,\ell}|\kappa_N(k,\ell)|\ge c\sqrt{1+N\tau}\).
An approximation using the \(s\) best columns has normalized squared
HS error exactly \(1-S_s\).
In the discrete two-position Fourier
expansion of \(U_N(x,y)/M_N(x,y)\) the same probability bins are the
residues \(a+3b\) of its coefficient pairs \((a,b)\). The growth lower
bound therefore excludes any uniformly bounded unweighted Fourier-Wiener
replacement of the actual one-step ratio, even at \(o(1)\) normalized HS
error. It does not bound the signed sum of the Heisenberg-band pairs.

## Q1a. Fourier calculus and an HS alias estimate

Use \(\operatorname{Op}_N(a)=\sum_v\widehat a(v)\mathsf W_N(v)\)
with integer frequencies, not just centered representatives. Multiplying
the actual \(T_N\) definition gives
\[
 \mathsf W_N(v)\mathsf W_N(w)
       =e^{\pi i(\ell k'-k\ell')/N}\mathsf W_N(v+w),
       \qquad v=(k,\ell),\ w=(k',\ell').
\]
Here the midpoint-parity signs cancel the difference between the
modular half and the real half in the product. The Weyl matrices on
the centered residue square are an orthonormal basis for normalized
HS, and every other Weyl matrix is a scalar of modulus one times
the representative in its residue class. Thus
\[
       \|\operatorname{Op}_N(r)\|_2
       \le \|r\|_{L^2}+C N^{-2}\|r\|_{H^2}.                         \tag{Q2}
\]
Indeed use the triangle inequality for the centered coefficients and
the aliases separately. For any centered \(v\) and nonzero
\(u\in\mathbb Z^2\), \(\langle v+Nu\rangle\ge cN\langle u\rangle\).
Cauchy--Schwarz in each alias fibre bounds its squared tail by
\(C N^{-4}\sum_{u\ne0}\langle v+Nu\rangle^4
|\widehat r(v+Nu)|^2\), since \(\sum_{u\ne0}\langle u\rangle^{-4}<\infty\).
Sum the disjoint fibres. No uniform operator norm estimate of the
aliases is required.

The ordinary Weyl symbol of \(A_N\) is
\[
 g=\cos(7\theta)+r(q)/10+r(q)\sin\theta/100
          +r(q+1/2)\cos(2\pi p-\alpha_0)/100-1/10,
 \quad \theta=2\pi q,\quad r(q)=(1-\cos(7\theta))(1+\cos\theta).
\]
The shifted \(r\) in the \(p\)-dependent term is essential.
Let \(L_g a=(g_p a_q-g_q a_p)/(2\pi)\), and \(\Phi_t\) be the
torus flow of \((g_p,-g_q)/(2\pi)\). Direct comparison of
\(-2N\sin(\pi(\ell k'-k\ell')/N)\) with
\(-2\pi(\ell k'-k\ell')\) gives
\[
 iN[\operatorname{Op}_N(g),\operatorname{Op}_N(a)]
        -\operatorname{Op}_N(L_ga)=\operatorname{Op}_N(\mathcal R_N[a]),
 \quad
 \|\mathcal R_N[a]\|_{H^s}\le C_{g,s}N^{-2}\|a\|_{H^{s+3}}
      \quad(s=0,2).                                                \tag{Q3}
\]
For clarity, \(|\sin u-u|\le |u|^3/6\) for real \(u\). Fourier
convolution, the fixed finite support of \(g\), and the elementary
weighted \(\ell^2\) triangle inequality prove (Q3) without
restricting the frequencies of \(a\) to one discrete cell.
This identity is on the integer Fourier expansions before choosing
representatives.

## Q1b. Duhamel for growing modes and a trace identity

Put \(X=\mathsf W_N(0,1)\), \(a_j=e(jp)\) and \(a_{j,t}=a_j\circ\Phi_t\).
The flow is smooth on \([0,10^{-30}]\), so
\(\|a_{j,t}\|_{H^s}\le C_s(1+|j|)^s\) for integer \(s\le5\).
Differentiate the usual Duhamel interpolation of
\(e^{itNA_N}\operatorname{Op}_N(a_j)e^{-itNA_N}\) with
\(\operatorname{Op}_N(a_{j,t})\), using \(\partial_t a_{j,t}=L_ga_{j,t}\).
Unitary conjugation preserves HS. Equations (Q2)--(Q3) give uniformly
for \(0<t\le10^{-30}\), \(|j|\le N/2\), writing \(K_{N,t}=e^{itNA_N}\),
\[
 \|K_{N,t}X^jK_{N,t}^*-\operatorname{Op}_N(a_{j,t})\|_2
      \le Ct(N^{-2}(1+|j|)^3+N^{-4}(1+|j|)^5)
      \le Ct N^{-2}(1+|j|)^3.                                  \tag{Q4}
\]
There are no terms requiring Ehrenfest-time Egorov: the classical flow is integrated to one short time, and \(j\) indexes the measured Fourier mode.

Because \(\operatorname{Ad}_{X^{-j}}\mathsf W_N(k,\ell)
=e_N(-jk)\mathsf W_N(k,\ell)\), exact trace cyclicity gives
\(\widehat p_{N,t}(j)=\operatorname{tr}_N(K_{N,t}X^jK_{N,t}^*X^{-j})\)
for \(\widehat p_{N,t}(j)=\sum_k p_{N,t}(k)e_N(-jk)\).
For \(\operatorname{Op}_N(a_{j,t})X^{-j}\) the normalized trace
has main coefficient \(\widehat a_{j,t}(0,j)\). The other contributing
frequencies are \((0,j)+Nu,\ u\ne0\), and Cauchy--Schwarz bounds the
alias sum by \(C N^{-5}(1+|j|)^5\) for \(|j|\le N/2\).
Let \(G_t(q,p)=p(\widetilde\Phi_t(q,p))-p\) be the real periodic
coordinate displacement of the lift of the flow, and let \(\mu_t\) be
the pushforward of normalized torus Lebesgue by \(-G_t\bmod1\).
Thus the main coefficient is \(\widehat\mu_t(j)=\int e(jG_t)\), and
\[
        |\widehat p_{N,t}(j)-\widehat\mu_t(j)|
               \le C[t N^{-2}(1+|j|)^3+N^{-5}(1+|j|)^5]
                     \qquad(|j|\le N/2).                           \tag{Q5}
\]
Trace Cauchy--Schwarz with \(\|X^{-j}\|_2=1\) uses only HS in (Q4).

## Q1c. Literal nondegeneracy and sublevel concentration

The leading \(q\) harmonic of \(g\) is \((9/10)\cos(7\theta)\).
Put \(g_0=g-(9/10)\cos(7\theta)\). For \(n=2,3\) the elementary
trigonometric product formulas and the triangle inequality give
\[
 \frac{\|\partial_q^n g_0\|_\infty}{(14\pi)^n}\le
 \frac{\frac1{10}+\frac1{20}(6^n+8^n)+
       \frac1{100}(1+2^n/2+(6^n+8^n)/2+(5^n+9^n)/4)+
       \frac1{100}(1+7^n+(6^n+8^n)/2)}{7^n}.
\]
The two rational upper bounds are \(197/1400\) and \(9881/68600\),
respectively, both \(<1/5\). The term involving \(p\) is bounded
using the shifted \(r\), whose Fourier magnitudes do not change.

An explicit flow remainder bound suffices:
\[
                   \|G_t+t g_q/(2\pi)\|_{C^2}\le10^{20}t^2.      \tag{Q6}
\]
Here use the maximum of partial derivatives of order at most two.
The finite Fourier support has \(|k|\le9,|\ell|\le1\) and coefficient
\(\ell^1<2\), hence the flow vector \(b=(g_p,-g_q)/(2\pi)\)
has each derivative through order three \(<10^8\).
For \(s\le10^{-12}\), the variational equations
\(D\dot\Phi=(Db)(\Phi)D\Phi\) and
\(D^2\dot\Phi=(Db)(\Phi)D^2\Phi+
(D^2b)(\Phi)[D\Phi,D\Phi]\)
give first derivatives bounded by 2 and second derivatives bounded
by 1, using row sums bounded by \(2\cdot10^8\) in the first
equation and at most \(16\cdot10^8\) for the inhomogeneous part of
the second. If \(w=b\cdot\nabla b_p\), then each partial derivative
of \(w\) through order two is at most \(8\cdot10^{16}\).
By the chain rule, each partial of \(w\circ\Phi_s\) through order
two is bounded by \(20\cdot8\cdot10^{16}\).
Twice integrating along the flow gives (Q6) with ample margin.
Only \(s\le t\le10^{-30}\) is actually used.

We show that \(F_t=G_t/t\) is Morse, uniformly for
\(0<t\le10^{-30}\), and also at \(t=0\) where \(F_0=-g_q/(2\pi)\).
Let \(\varphi=2\pi p-\alpha_0\), \(R=(1+\cos7\theta)(1-\cos\theta)\).
In \(g_{\theta\theta}\), the two second derivatives of the
\(-(\cos6\theta+\cos8\theta)/20\) terms combine to
\(5\cos7\theta\cos\theta-1.4\sin7\theta\sin\theta\).
The remaining terms besides \(-44.1\cos7\theta\) have absolute
sum at most \(3.295-1.4\): these are the \(\cos\theta/10\)
term and the two \(1/100\) terms bounded in the preceding formula
for \(n=2\). Thus
\(\lvert g_{\theta\theta}\rvert\ge39.1|\cos7\theta|-3.295\).
A critical point of \(F_t\) has \(|\cos7\theta|<.09\) by (Q6),
since \(39.1\cdot.09-3.295>.2\).

On these bands one has \(|R'|>.01\).
By symmetry take \(0\le\theta\le\pi\).
The first band lies in \(.21<\theta<.238\) by
\(\arcsin(.09)<.091\); then the two summands in
\(R'=-7\sin7\theta(1-\cos\theta)+(1+\cos7\theta)\sin\theta\)
have opposite signs and the ratio of their magnitudes, first to
second, is \(7\tan(7\theta/2)\tan(\theta/2)<.93\).
Indeed the first tangent is \(\le\sqrt{109/91}<1.1\)
and the second is \(\le.119/(1-.119^2/2)\); the second summand
is \(>.18\) from \(.91(.21-.21^3/6)>.18\).
On all later bands \(\theta>.65\); the first magnitude is above
\(7\cdot.99(.65^2/2-.65^4/24)>1.38\), the second below \(1.09\).

At a critical point the \(p\) derivative and (Q6) imply
\(|\sin\varphi|<2\cdot10^{-7}\), since
\(|\partial_p(-g_\theta)|=(2\pi)|R'\sin\varphi|/100\).
Now \(\|R''\|_\infty\le100\), so the mixed derivative of \(F_t\)
has modulus \(<10^{-5}\), whereas
\[
 |\partial_{pp}F_t|>1/300,\qquad |\partial_{qq}F_t|>7000.
\]
For the former bound use \(\cos\varphi\) of modulus \(>.99\)
and \(2\pi>6\); for the latter use
\(|\sin7\theta|>.99\), the \(1/5\) bound at \(n=3\), and
\(\partial_{qq}(-g_\theta)=-(2\pi)^2g_{\theta\theta\theta}\).
The common rescaled error \(10^{20}t\le10^{-10}\) is included in
these bounds. Thus the Hessian is nonsingular at all critical points.

The smooth extension \(F_t=\int_0^1 b_p\circ\Phi_{ut}\,du\)
and compactness give uniformly controlled parameter Morse charts
near the critical set and noncritical charts elsewhere. One explicit
argument is to solve for the critical point by the implicit function
theorem, centered at each critical point and an interval in \(t\).
After centering write its quadratic remainder as \(z^TA(t,z)z\)
where \(A\) is the integral of the Hessian with weight \(1-s\).
After a fixed rotation making the first diagonal entry \(a\ne0\),
complete the square and use the smooth coordinates
\(\sqrt{|a|}(z_1+(b/a)z_2)\), \(\sqrt{|c-b^2/a|}\,z_2\)
for \(A=\left(\begin{smallmatrix}a&b\\b&c\end{smallmatrix}\right)\).
The Jacobian is invertible at the center; shrink and take a finite
cover of the compact parameterized critical set. The noncritical
complement is covered by charts with one derivative bounded below.
An elliptic chart of the form \(\pm(u^2+v^2)\) has a sublevel
strip of width \(2\delta\) of area \(O(\delta)\). A saddle chart
reduces to a product of two coordinates on a bounded rectangle;
integrating the bound \(\min(C,2\delta/|u|)\) in one coordinate
gives \(O(\delta\log(2+1/\delta))\), uniform in the level.
For mod-one \(G_t\) only a bounded number of real levels enter,
since the lift displacement has bounded range. This proves uniformly
\[
  \sup_y\mu_t(B(y,\epsilon))
     \le C \min\{1,(\epsilon/t)\log(2+t/\epsilon)\}.                 \tag{Q7}
\]

## Q1d. Fixed-time WKB at modes proportional to dimension

Only (Q5) is needed for lower bounds. To obtain the matching upper law
we bound \(\widehat p_{N,t}(j)\) for \(0\le j\le cN\) with one
sufficiently small \(c>0\). The exact Fourier product formula above,
for the finite symbol \(g\), gives the symbol equation
\[
 \partial_t a=iN\sum_v \widehat g(v)e(v\cdot x)
      \big[a(x+d_v/N)-a(x-d_v/N)\big],\qquad d_v=(\ell,-k)/2
\]
for the adjoint evolution of the quantized symbol. The equation is used
through its residual: applying \(\operatorname{Op}_N\) to its
right side is exactly \(iN[A_N,\operatorname{Op}_N(a)]\).

Put \(\sigma=j/N\). For \(j>0\) use the approximate symbol
\(a=e^{ijS}A\), initially \(S=2\pi p\), \(A=1\). With
\(\xi\) in the real two-dimensional cotangent variable put
\[
 H_\sigma(x,\xi)=\sigma^{-1}\sum_v\widehat g(v)e(v\cdot x)
       \left(e^{i\sigma d_v\cdot\xi}-e^{-i\sigma d_v\cdot\xi}\right).
\]
This is smooth at \(\sigma=0\) by sine expansion and real by pairing
\(v,-v\). Its value at zero is \(b(x)\cdot\xi\) for the actual
vector field \(b=(g_p,-g_q)/(2\pi)\). Take
\[
  S_t=H_\sigma(x,\nabla S),\qquad
  A_t=(\partial_\xi H_\sigma)(x,\nabla S)\cdot\nabla A+
        \tfrac12\big[(\partial_{\xi\xi}^2 H_\sigma)(x,\nabla S):D_x^2 S\big]A.
\]
For a uniform interval \(0\le t\le10^{-30}\), \(0\le\sigma\le c\),
these are smooth solutions. Indeed use the Hamiltonian characteristics
of \(-H_\sigma\) starting from the constant slope \((0,2\pi)\).
At \(\sigma=0\) the projection of the characteristic graph is the
ordinary flow backwards and is a diffeomorphism throughout that
compact time interval. The characteristic ODE and its derivative
depend smoothly on \(\sigma\), uniformly on this compact initial
torus graph, so for small fixed \(c\) the projection stays a local
diffeomorphism. Its degree is one by the characteristic homotopy,
hence it is a diffeomorphism. Integrating the characteristic
action gives \(S-2\pi p\) periodic smooth: translating the initial
point by an integer vector changes the initial \(S\) by the
corresponding integer multiple of \(2\pi\), while the characteristic
integrand is unchanged. The amplitude equation is smooth transport
with a smooth scalar term and the same characteristic velocity.
All derivatives of fixed order needed below are bounded uniformly.
The scaled periodic phase \((S-2\pi p)/t\) extends smoothly at \(t=0\)
by integration of \(\partial_t S\); at \(\sigma=0\) it is
\(2\pi G_t/t\). The latter compact family is Morse by Q1c. Thus,
after reducing \(c\), the entire family is uniformly Morse:
its critical set and the chart construction of Q1c apply continuously
under this compact \(C^2\)-small perturbation.

Here is the residual estimate. Write \(h=N^{-1}\) and
\(\theta_v=d_v\cdot\nabla S\). Taylor expansion at either sign,
in \(C^2\) after removing \(e^{ijS(x)}\), gives
\[
 e^{ij(S(x\pm h d_v)-S(x))}A(x\pm h d_v)
  =e^{\pm i\sigma\theta_v}
      (A\pm h D_{d_v}A+i\sigma h D_{d_v}^2S\,A/2)+O_{C^2}(h^2).
\]
All modes \(v\) are in a fixed finite set. The \(h^0,h^1\) difference
terms divided by \(h\) are exactly the phase and transport terms
displayed above. The residual is \(e^{ijS}O_{C^2}(N^{-1})\);
its \(L^2\) norm is \(O(N^{-1})\) and its \(H^2\) norm is
\(O(N^{-1}(1+j)^2)\). By (Q2) the quantized normalized HS residual
is \(O(N^{-1})\), so unitary Duhamel gives HS error \(O(t/N)\).

For the resulting trace tested against \(X^{-j}\), its coefficient
at \((0,j)+Nn\), \(n\ne0\), is an integral with phase
\(N[\sigma(S-2\pi p)-2\pi n\cdot x]\).
Decrease \(c\) so its divided phase has gradient of norm
\(\ge\pi|n|\): use the uniform smooth bound for \(S-2\pi p\).
The differentiated upper-order jets are uniform, and the integrand
and the integration-by-parts coefficients are periodic on the
torus. Repeated integration by parts gives
\(C_M N^{-M}|n|^{-M}\) for any fixed \(M\), hence the alias sum
is \(O(N^{-3})\). The principal coefficient is
\(\int e^{ij(S-2\pi p)}A\,dx\). Uniform Morse coordinates and
noncritical charts give the bound \(C/(1+jt)\): on quadratic
charts apply twice the elementary one-dimensional
\((1+jt)^{-1/2}\) nondegenerate oscillatory estimate, differentiating
the first partially integrated amplitude at most once in the
remaining coordinate; off the critical set integrate by parts.
The \(j=0\) mode is one, and negative \(j\) are by conjugacy.
This proves
\[
   |\widehat p_{N,t}(j)|\le C(1+t|j|)^{-1}
                  \quad (|j|\le cN),                               \tag{Q8}
\]
absorbing \(t/N+N^{-3}\) in that bound.

## Q1e. A saddle and the sorted-column law

At \(t=0\) a saddle of \(F_0=-g_\theta\) occurs for \(\varphi=0\)
and some \(0<\theta<\pi/7\) with \(g_{\theta\theta}=0\):
the values of \(g_{\theta\theta}\) at the endpoints have opposite
signs by the leading harmonic bounds. On the first band above,
\(\sin7\theta>.99\) and \(R'>.01\). Therefore
\(F_{0,\theta\theta}=-g_{\theta\theta\theta}<0\),
\(F_{0,\varphi\varphi}=R'/100>0\), and
\(F_{0,\theta\varphi}=0\). The smooth compact family through
\(10^{-30}\) retains a saddle: the implicit function theorem
continues the critical point locally in \(t\), and compactness plus
nondegeneracy continues through any endpoint, preserving signature.
Equivalently the condition of possessing a saddle is both open and
closed in the parameter interval. On its uniformly controlled saddle
charts the Jacobian of the coordinate change is bounded on both
sides and the chart contains a square of uniform size in product
coordinates. Integrating \(|uv|\le\delta\) in such a square proves
\[
 \mu_t(B(y_t,\epsilon))\ge c(\epsilon/t)\log(t/\epsilon)
\]
for \(y_t=-G_t(x_*)\bmod1\), where \(x_*\) is the saddle, and \(\epsilon/t\) sufficiently small.

For the upper bound put \(J=\lfloor cN\rfloor\) as in (Q8),
reducing \(c<1/2\), and
\(F_J(x)=|\sum_{j=0}^{J-1}e(jx)/J|^2\).
Finitely many small \(N\) can be absorbed in constants.
Its Fourier coefficients are \(J^{-1}(1-|j|/J)_+\), nonnegative
and summing to one. Since \(F_J(0)=1\) and \(F_J\ge0\), on
the sample lattice \(p_{N,t}(k)\le (F_J*p_{N,t})(k/N)\).
If \(s\ge Z\) use \(S_s\le1\); otherwise, in this majorant
the frequencies \(|j|\le N/s\) contribute pointwise at most
\[
  \frac{C}{J}\left(1+\int_0^{N/s}(1+tu)^{-1}\,du\right)
       \le \frac C Z\log(2+Z/s).
\]
The remaining high part has discrete squared norm at most
\(CN(Jt)^{-2}\sum_{j>N/s}j^{-2}\le Cs/Z^2\), by exact
discrete Parseval since \(2J<N\). Its sum over any \(s\) sites
is therefore \(O(s/Z)\). This proves the upper \(S_s\) bound.
Likewise
\(\sum p(k)^2\le\int(F_J*p)\,dp
 \le C J^{-1}\sum_{|j|<J}(1+t|j|)^{-2}\le C/(1+Z)\).

For a baseline lower estimate use
\[
  \|[X,K_{N,t}]\|_2^2=\sum_k4\sin^2(\pi k/N)p_{N,t}(k)
       \le (Z\|[X,A_N]\|_2)^2\le Ct^2.
\]
The first inequality is Duhamel for the one-step exponential;
the last uses the fixed finite Fourier support of \(g\) and the
exact Weyl product. Thus \(\sum k^2p_{N,t}(k)\le CZ^2\)
for centered residues. For every fixed \(0<\lambda<1\),
\(O_\lambda(1+Z)\) columns capture mass \(\lambda\).
By ordering this gives
\(S_s\ge c\min(1,s/(1+Z))\), and by Cauchy--Schwarz it gives
the reverse squared-mass bound in (Q1).

For the logarithmic gain it suffices to treat the case
\(Z/H\) sufficiently large, where \(H=\max(s,\sqrt Z)\):
otherwise either \(Z\) or \(Z/s\) is bounded and the baseline
suffices. Now choose \(J=\lfloor N/H\rfloor\); then \(N/(2H)\le J\le
N/H\). The error in (Q5) on \(1\le |j|<J\) is
\[
 O(tJ^3/N^2+(J/N)^5)=O(Z/H^3+H^{-5})=O(H/Z),
\]
since \(H\ge\sqrt Z\); the zero modes agree. As
\(F_J\ge4/\pi^2\) in the circle ball of radius \(1/(2J)\), use
the saddle bound at \(y_t\) and the Fejér coefficients summing to
one to obtain
\((F_J*p_{N,t})(y_t)\ge c(H/Z)\log(Z/H)\)
when \(Z/H\) is sufficiently large, since the transfer error
is smaller by the logarithm.
The weights \(w_k=F_J(y_t-k/N)\) are in \([0,1]\) and
sum to \(L=N/J\ge H\ge s\) by discrete Fourier summation.
Ordering the \(p_k\) decreasingly gives
\(\sum_k w_k p_k\le S_s+p_s(L-s)\le (L/s)S_s\):
the missing weights among the first \(s\) cost at least \(p_s\)
each, and every remaining entry is at most \(p_s\).
Hence \(S_s\ge c(s/Z)\log(Z/H)\).
For \(s\ge\sqrt Z\) this is the desired bound; otherwise
\(\log(Z/H)=\frac12\log Z\ge c\log(2+Z/s)\).
Together these establish (Q1). In particular
\(x\log(2+1/x)\to0\) as \(x\to0\), so the upper sorted mass
shows a required \(\gg_\lambda 1+Z\) number of columns to
capture any fixed fraction \(\lambda\).

## Q1f. Exact ratio and the unweighted Wiener consequence

Finally \(M_N(x,y)\ne0\) and the two-position Fourier expansion is
exact:
\[
 U_N(x,y)=M_N(x,y)\sum_{a,b\bmod N}d_{a,b}e_N(ax+by).
\]
Writing each Fourier mode as \(T_N(0,a)M_N T_N(0,b)\) and using
\(\operatorname{Ad}_{M_N}T_N(0,b)=T_N(4b,3b)\) shows that the
corresponding residual Weyl label is \((k,\ell)=(a+3b,4b)\)
up to a unimodular scalar. This is a bijection for odd \(N\);
the covariance can also be checked by one exact ratio of the
bare entries. Hence the ratio coefficient magnitudes equal the
residual coefficient magnitudes after that relabeling. The squared coefficient norm is one and
\(\sum|\kappa|^4\le\sum p(k)^2\le C/(1+Z)\).
By Hölder,
\[
  1=\sum|\kappa|^2
       \le(\sum|\kappa|)^{2/3}(\sum|\kappa|^4)^{1/3},
\]
giving the claimed \(\ell^1\) lower bound. Orthogonal projection
onto any \(s\) columns has squared norm at most \(S_s\); it is
optimal in normalized HS and realizes this bound for the best columns.
For a general approximant with coefficients \(\tilde\kappa\), Hölder
and interpolation give
\[
 |\langle\kappa,\tilde\kappa\rangle|
 \le \|\kappa\|_4\|\tilde\kappa\|_{4/3}
 \le C(1+Z)^{-1/4}\|\tilde\kappa\|_1^{1/2}
                         \|\tilde\kappa\|_2^{1/2}.
\]
Thus any \(o(1)\) normalized HS approximation still needs
\(\|\tilde\kappa\|_1\ge c\sqrt{1+Z}\), not merely an unbounded
\(\ell^1\) norm.
