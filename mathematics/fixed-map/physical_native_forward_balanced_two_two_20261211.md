# A positive balanced two-step coefficient of the physical forward renewal log

**BGS-TRACE-488 (scoped).**

11 December 2026. **Literal matrix, all odd dimensions, fixed bidegree only.**

Let \(U_N=e^{i\tau N A_N}M_N\), \(\tau=10^{-80}\), \(K_{ab}=U_N^a\circ
\overline{U_N^b}\), \(P_N=K_{11}\), \(J_N=\mathbf1\mathbf1^*/N\), \(Q_N=I-J_N\).
Use the *forward*, untransposed series \(T_N=\sum_{a,b\ge1}z^a w^b K_{ab}\).
On \(Q_N\mathbb C^N\), define the finite coefficient
\[
 c_N=[z^2w^2]\operatorname{Tr}\log(I+Q_N T_N Q_N).
\]
Then, along *all odd* \(N\to\infty\), \(c_N\to c(\tau)\), and
\[
 \left|c(\tau)-{1019\over160000000}(2\pi\tau)^3\right|
 \le12\cdot10^{32}\tau^4,\qquad
 {3\over2000}\tau^3<c(\tau)<{17\over10000}\tau^3.                    \tag{1}
\]
It is a fixed-clock signed coefficient of this particular compression, not the
full determinant, a first-arrival probability, a CUE assertion, or a gap
estimate uniform in time or dimension. For the uncompressed forward logarithm
the same limit is \(1/2+c(\tau)\). In contrast its first **compressed**
coefficient has negative quartic leading term, which is **already** established
in [one-step coordinate return (TRACE-108)](coordinate_return_quartic.md).
The [companion compact-bidisk note](physical_native_forward_position_distortion_20261211.md)
does not by itself imply either unnormalized low-order trace limit.

## 1. Two actual quantum traces, with their aliases

Both \(P_N,K_{22}\) are bistochastic, so exact coefficient extraction gives
\[
 c_N=(\operatorname{Tr}K_{22}-1)
                     -\tfrac12(\operatorname{Tr}P_N^2-1).            \tag{2}
\]
Write \(k_{a,\eta}(y,s)\) for the classical fixed-power position density with
coupling \(\eta\), using outgoing coordinate \(y\) and initial coordinate \(s\).
We prove that the two unnormalized traces tend respectively to
\[
 H_2(\tau)=\int k_{2,\tau}(x,x)\,dx,\qquad
 H_{11}(\tau)=\iint k_{1,\tau}(x,y)k_{1,\tau}(y,x)\,dx\,dy.          \tag{3}
\]
The two-step physical kernel is not the square of the one-step position kernel.

We use the finite-image expansion of the
[physical all-fixed-powers source, §§2–4,7–8](../spectral_research/proofs/research_round7_2026_10_21/r7_return_all_fixed_powers_phase_separation.md);
consult [its original qualified audit](../../record/spectral_research/sources/research_round7_2026_10_21/r7_audit_all_fixed_powers.md).
With \(S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\), let
\(A=(S^a)_{11}, B=(S^a)_{12}\). Write \(e(u)=\exp(2\pi i u)\).
Each entry of \(U_N^a\), at \((q,s)=(i/N,j/N)\), is
\[
 {\xi_{a,N}\over\sqrt{BN}}\sum_{m=0}^{B-1}b_m(q,s)e(N[\Theta_m+D_m](q,s))
      +O_a(N^{-1}),\quad
 \Theta_m=-{Aq^2-2q(s+m)+A(s+m)^2\over2B},\quad |\xi_{a,N}|=1 .
\]
The actual matrix and approximation are both \(O_a(N^{-1/2})\) entrywise.
Thus replacing them in either trace costs \(O(N^{-1/2})\), by the product
bound and the respectively \(N,N^2\) entries. The \(D_m\) are analytic,
separately \(B\)-periodic in both endpoints; \(\sum_m b_m^2/B=k_{a,\tau}\).
Neither a diagonal restriction nor a two-edge cycle is an operator-norm
estimate: we check that the corresponding phases do not become aliases.

Let \(g\) be the actual ordinary Weyl symbol, equation (2.1) of the cited
source, including the half shift of \(r\) in its momentum term. Its harmonics
have \(\sum|\widehat g|<2,\ |k|+|l|\le9,\ |l|\le1\).
For \(a=1,2\), the corrected sheet action has the uniform real-endpoint expansion
\[
 D_m={\tau\over 2\pi}\sum_{h=0}^{a-1}
            (g\circ S^h)(q,\partial_q\Theta_m(q,s))+E_m,\qquad
       |E_m|\le 200000\,\tau^2.                                      \tag{4}
\]
Indeed each exact WKB stage solves \(\partial_u\Phi=H(q,\Phi_q)/(2\pi)\)
for \(H=g\circ S^h\). Its real Hamiltonian characteristic moves either
coordinate at speed at most 126 (support \(\ell^1\le63\), coefficient sum
\(<2\)). At all intermediate endpoints the momentum differs from
\(\Theta_{m,q}\) there by at most \(504\tau\): at most \(252\tau\) each
in momentum and in initial-position displacement, and \(A/B<1\).
Replacing that argument of \(H/(2\pi)\) costs at most \(126\cdot504\tau\)
at each time. Integrate over at most two intervals of length \(\tau\).
In particular each Fourier coefficient of a difference of up to four errors
is at most \(800000\tau^2\) on the appropriate covering torus.

For \(a=2\), \(A=17,B=24\). On \(q=s=x\) the bare outgoing momentum is
\(-2x/3+m/24\). Thus the first-stage restriction of a mode \((k,l)\)
has frequency \(k-2l/3\), and the \(g\circ S\) restriction has frequency
\(k/3\). The frequency \(19/3\) occurs only in the first stage, at
\((k,l)=(7,1)\); the corrected coefficient there is
\(\widehat g(7,1)=(-6-8i)/4000\). For \(m\ne n\), the first-order
coefficient of \(D_m-D_n\) at this frequency is
\[
 {\tau\over2\pi}\widehat g(7,1)
                  [e(m/24)-e(n/24)]
\]
of modulus at least \(\tau/(4800\pi)\), using
\(2\sin(\pi/24)\ge1/6\). It dominates the error in (4) at the pin. This
is a genuine nonconstant periodic correction, even when the **bare**
diagonal affine phase has integer slope.

For \(\operatorname{Tr}P_N^2\), a sheet phase is
\((\Theta_m+D_m-\Theta_n-D_n)(x,y)+
(\Theta_i+D_i-\Theta_j-D_j)(y,x)\), now for \(A=3,B=4\).
The unswapped correction at order one has endpoint Fourier frequencies
\((k-3l/4,l/4)\); swapped frequencies are \((l/4,k-3l/4)\).
The frequency \((25/4,1/4)\) occurs only in the unswapped part, only
from \((7,1)\). Its first-order coefficient for \(m\ne n\) has modulus
\(\tau|\widehat g(7,1)|\,|e(m/4)-e(n/4)|/(2\pi)\), at least
\(\tau/(800\pi)\), again larger than the error. If just \(i\ne j\),
exchange the coordinates. Consequently, unless both pairs are matched,
the whole phase is nonaffine (a nonconstant periodic term plus an affine
bare part cannot be affine).

For clarity, for a real analytic nonaffine phase on the covering domain a
normalized grid sum in one or two variables with smooth bounded amplitude
tends to zero. Cut away a boundary strip of width \(\delta\) at cost
\(O(\delta)+o(1)\). After Poisson summation each fixed alias subtracts an
integer linear phase; the new phase is nonconstant and its critical set
has measure zero, since some analytic partial derivative is not identically
zero. Cut away a neighborhood of that set and integrate by parts on its
complement. The large aliases are uniformly summable by integration by
parts where the gradient is \(\gg 1+|k|\), before letting \(\delta\)
tend to zero. This argument imposes no coprimality with 4 or 24. The fully
matched traces are ordinary Riemann sums, proving (3).

## 2. Analytic remainder for the genuine two-step return

For real \(\eta\) near zero work in the unreflected convention of the
fixed-power source: \(F_\eta=\Phi_{-\eta}^g S^{-1}\), \(X_g=(g_p,-g_q)/(2\pi)\).
Thus, by symplectic conjugacy,
\[
 G_\eta=F_\eta^2 S^2=\Phi_{-\eta}^g\circ\Phi_{-\eta}^{g\circ S}.
\]
Write \(v=(q,p)=S^{-2}z\) and \(d_\eta(v)=(G_\eta(v))_1-q\). The
density \(h_\eta(u)\) of the displacement \((F_\eta^2z)_1-z_1\bmod 1\),
for uniform phase-space volume, satisfies \(H_2(\eta)=h_\eta(0)\);
this follows either by conditioning on the initial position or by
integrating any test function of the displacement. In \(v\)-coordinates
that displacement is \(-16q-24p+d_\eta(q,p)\).

For estimates fix the complex coupling radius \(\rho=10^{-8}\).
Both Hamiltonians have frequency support \(|k|+|l|\le63\) and coefficient
sum \(<2\). In the complex tube \(\max(|\Im q|,|\Im p|)\le 1/1000\)
we have \(e^{2\pi63/1000}<3/2\), hence \(\|X\|_\infty<200\),
\(\|DX\|_\infty<10^5\) (row sums). On \(|\eta|\le\rho\),
Picard iteration starting in the half-width tube, along a complex-time
segment for each stage, stays in the wider tube: both stages together move
at most \(4\cdot10^{-6}\), and each Picard Lipschitz bound is \(<10^{-3}\).
In particular \(d_\eta\) is holomorphic with \(|d_\eta|\le4\cdot10^{-6}\)
on the half-width tube. By Cauchy's estimate with radius \(1/5000\),
\(|\partial_p d_\eta|,|\partial_q d_\eta|\le1/50\) on the quarter-width tube.

For real \(q\), \(|\Im u|\le10^{-3}\), the 24 branches in \(p\bmod1\)
are the continuations of \(p_0=(-16q-u-j)/24,\ j=0,\dots,23\).
The equation \(p=p_0+d_\eta(q,p)/24\) is a contraction on the complex
\(1/10000\)-disk about each \(p_0\); it stays in the quarter-width tube.
Therefore
\[
 h_\eta(u)=\int_0^1\sum_{j=0}^{23}{dq\over24-\partial_p d_\eta(q,p_j)}
\]
is jointly holomorphic in this strip and disk and has modulus \(<2\).
For real arguments the identity follows from the covering map and its
inverse Jacobians; permutations of branches make \(h_\eta\) periodic in
\(u\). Its Fourier series converges exponentially, uniformly on the coupling
disk for \(u=0\) (shift contours in a smaller \(u\)-strip). Hence coupling
Taylor coefficients may be extracted term by term. From \(|H_2|\le2\),
after the cubic term the remainder at \(\tau\) is at most
\(2(\tau/\rho)^4/(1-\tau/\rho)\le4\cdot10^{32}\tau^4\).

## 3. Exact signed coefficient, and control of the one-step product

Fourier inversion at \(u=0\) gives the sum, over \(n\in\mathbb Z\), of
\(\int e(n[(G_\eta(v))_1-17q-24p])\,dv\). Thus in the function
\[
 e^{-\eta X_{g\circ S}\cdot\nabla}e^{-\eta X_g\cdot\nabla}e(nq)
\]
we extract mode \((17n,24n)\). Each application of \(-X_h\cdot\nabla\)
to mode \(u\) contributes \(2\pi\det(u,v)\widehat h(v)\) at \(u+v\).
At order \(m\), take \(j\) increments from \(g\) and then \(m-j\) from
\(g\circ S\), divided by \(j!(m-j)!\). The zero mode \(n=0\)
contributes only the constant 1. The reality symmetry pairs the \(n,-n\)
terms. At order \(m\le3\), \(24|n|\le36m\), so finitely many modes
suffice.

For reproducibility, put \(R_0=4,\ R_{\pm1}=2,\ R_{\pm7}=-2,\
R_{\pm6}=R_{\pm8}=-1\), zero elsewhere. The exact symbol
\(4000\widehat g(k,l)=(-1)^{kl}(X+iY)\) has
\[
 \begin{array}{c|c|c}
 l&X&Y\\\hline
 0&2000\,\mathbf1_{|k|=7}+100R_k-400\,\mathbf1_{k=0}&
                       -5(R_{k-1}-R_{k+1})\\
 \pm1&-3R_k&-4lR_k .
 \end{array}
\]
The support of \(g\circ S\) is transformed by \((k,l)\mapsto(3k+2l,4k+3l)\)
with the same coefficients. Enumerating its *ordered* increments gives
no nonzero totals through degree two. In degree three only \(n=\pm1\)
contribute. The undivided integer totals for \(n=1\) are:

| native increments \(j\) | nonzero ordered paths | sum of Gaussian integer weights |
|---:|---:|---:|
|0|0|0|
|1|8|\(-342160-26880i\)|
|2|9|\(749760+63320i\)|
|3|0|0|

For both middle rows the denominator is \(2\cdot4000^3\). Adding the
conjugates gives \(1019/160000000\) for the coefficient of \((2\pi\eta)^3\).
The [exact replay](../../computations/verification/native_forward_two_two_replay_20261211.py)
checks both direct enumeration of words and independent aggregation of
convolutions by intermediate Fourier state, plus the literal analytic guards.
The previously established [negative quartic one-step coefficient](coordinate_return_quartic.md)
has the opposite sign; it is not being recounted as a new claim.

For a short independent bound on \(H_{11}\), repeat the complex estimates
for a single stage \(G^1_\eta=\Phi_{-\eta}^g\), writing
\(d^1_\eta(q,p)=(G^1_\eta)_1-q\). Given input position \(s\) and output
position \(y\), \(p=(s+m-3q)/4\), \(m=0,1,2,3\) with the inverse lift
\(q=y-d^1_\eta(q,(s+m-3q)/4)\). These inverse equations contract in
the \(1/10000\)-disk about \(y\) by the same derivative estimates. The
density is
\[
 k_{1,\eta}(y,s)=\tfrac14\sum_{m=0}^3
 \big[1+(\partial_q-\tfrac34\partial_p)d^1_\eta(q,p)\big]^{-1}.
\]
Its modulus is \(<2\) for real endpoints and \(|\eta|\le\rho\).
The linear coefficient vanishes: \(\partial_\eta d^1_\eta|_0=-g_p/(2\pi)\)
has momentum harmonics only \(\pm1\), both killed by summing \(m/4\).
The constant value at zero is one. Cauchy's bound now gives
\(\|k_{1,\tau}-1\|_\infty\le4\cdot10^{16}\tau^2\). Since both
marginals equal one,
\[
 |H_{11}(\tau)-1|
 =\left|\iint (k_1(x,y)-1)(k_1(y,x)-1)\,dx\,dy\right|
 \le16\cdot10^{32}\tau^4 .
\]
Combining (2)–(3) with the two remainder bounds proves (1); the strict
decimal enclosure only uses \(31/10<\pi<22/7\) and the literal \(\tau\).
The oscillation proof takes \(N\to\infty\) **after** fixing this nonzero
coupling; neither a usable starting dimension nor arbitrarily long-clock
signed cancellation is inferred.
