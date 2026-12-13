# Summable rotations for the physical adjacent insertion

**BGS-TRACE-692.**
Use [the cyclic insertion frame](physical_native_cyclic_insertion_frame.md)
(B1)–(B10) and the [adjacent one-step sheets](physical_native_adjacent_tube_removal.md)
(A3), at the literal kick and zero boundary character. Write \(k=m+1\)
for \(m\in I_N=[5N/4,7N/4]\cap\mathbb Z\); B7 and B8 hold without
change at this k, since \(5N/4\le k\le 2N\) for N large.
All maps and all phases are those of the physical operator. Use
\(\tau_N=\operatorname{Tr}/N\), \(z_j=\tau_N(U^j)\) and
\[
 A=\Pi U^*=U^*-\overline{z_1}I,\qquad
 a_v=\tau_N(W_v^* A)=\overline{u_{-v}}\quad(v\in\mathcal D_N),
 \qquad
 \alpha_X=\sum_{v\in\mathcal D_N}a_v\beta_{k,X}^v .
\]
Extend a by zero on the rest of \(\mathbb Z^2\), so \(\|a\|_2\le1\).
The ordinary midpoint convention is used for integer Weyls.
Then \(N^{-1}\sum_X\alpha_X=z_m-\overline{z_1}z_{m+1}\) exactly.

## D1. A physical improvement of the general logarithmic bound

Uniformly at these clocks,
\[
 \boxed{\quad\sum_{j=0}^{k-1}
 \left|\sum_{X\in G_k^{\rm prim}}\alpha_{L^jX}\overline{\alpha_X}\right|
                         \le C .\quad}                               \tag{D1}
\]
It also holds over all labels. In particular with arbitrary bounded
lag weights, the entire same-orbit subtotal costs \(O(1/N)\) at
signed band scale. The mean is over **all** ordered pairs of roots
on the same primitive orbit, not just identical roots. The proof
below gains the full logarithm over (B2) for this particular A.

By (B7), before restricting the labels the inner sum is
\[
     \langle a,Q^{k-j}a\rangle+\langle a,Q^{-j}a\rangle
                                      +O(N^2e^{-9.2k}).              \tag{D2}
\]
The inner product is conjugate-linear on the left. The transpose in
(B1) is consistent with the coefficients \(a_v\) above. By (B8)
the sum of absolute values over powers from \(6\lceil\log N\rceil\)
to \(2N\) costs \(O(N^{-11})\). Thus it is enough to sum the
first \(O(\log N)\) powers. We prove for \(1\le l\le6\lceil\log N\rceil\)
\[
                 |\langle a,Q^l a\rangle|
                      \le C(2^{-l/2}+N^{-\epsilon})                 \tag{D3}
\]
for some fixed \(\epsilon>0\). No estimate of the signed plateau
enters the argument.

## D2. The exact double endpoint dynamics of the cover

Use the full integer lift \(\mathcal V\), including the integer zero
label, which it fixes. On sequences indexed by \(v\in\mathbb Z^2\)
write \(p=v/N\), \(x\in\mathbb T^2\) for its dual variable, and
\[
 (\operatorname{Op}_N(b)c)_v=\sum_{d\in\mathbb Z^2} b_d(p)c_{v-d},
 \qquad b(p,x)=\sum_d b_d(p)e(d\cdot x),\quad e(t)=e^{2\pi i t}.
\]
Put \(J(p_1,p_2)=(p_2,-p_1)\), so \(\sigma(d,v)=d\cdot Jv\).
Left and right multiplication by \(E_d\) in the integer Weyl
algebra are exactly the operators with symbols
\(e(d\cdot(x-Jp/2))\) and \(e(d\cdot(x+Jp/2))\), since \(d\cdot Jd=0\).
Thus for g the ordinary-half physical symbol,
\[
 \mathcal V=e^{iN\tau\operatorname{Op}_N(H)}\mathcal T,\qquad
 H=g(z_-)-g(z_+),\quad z_\pm=x\pm Jp/2,\qquad
                 \mathcal T e_v=e_{Tv},\quad T=L^{-t}.
\]
The operator in the kick exponent before multiplication by \(iN\tau\)
is self-adjoint by the original Weyl product, not by an assumption
about arbitrary left symbols.

For any smooth b with bounded derivatives,
\[
 \|\mathcal V^{-r}\operatorname{Op}_N(b)\mathcal V^r
                 -\operatorname{Op}_N(b\circ\Phi^r)\|
          \le C^{r+1} N^{-1}\|b\|_{C^6},\qquad r\ge0,                \tag{D4}
\]
where \(\Phi\) acts on both lifted endpoints by the **same**
physical map F. Simultaneous integer translation of the two endpoints
does not matter: x is modulo one, but their difference \(Jp\)
remains a real vector, not a torus residue.

Here is an elementary verification. Conjugation by \(\mathcal T\)
pulls symbols back by \((p,x)\mapsto(Tp,Lx)\), sending the two
endpoints to \(Lz_\pm\) since \(JT=LJ\). For the kick use
\[
 iN[\operatorname{Op}_N(b),\operatorname{Op}_N(H)]
 =\operatorname{Op}_N\big((\partial_x H\cdot\partial_p b
                         -\partial_p H\cdot\partial_x b)/(2\pi)\big)
                   +O_{\rm op}(N^{-1}\|b\|_{C^6}).
\]
Indeed the product coefficients are sums of
\(b_d(p)H_s(p-d/N)\) and \(H_s(p)b_d(p-s/N)\) at shift \(d+s\).
Taylor-expand through order one; the remainder is bounded by the
sum of the sup norms of its coefficients using unitarity of shifts.
Here s has fixed finite support, and
\(\sum_d(|d|^2\|b_d\|_\infty+\|\partial_p^2 b_d\|_\infty)
\le C\|b\|_{C^6}\) by integration by parts in x.
The classical equations are \(\dot p=\partial_xH/(2\pi)\),
\(\dot x=-\partial_pH/(2\pi)\), whence
\(\dot z_\pm=-J\nabla g(z_\pm)/(2\pi)\).
This is the actual kick with its actual sign. Integrate the commutator
identity by Duhamel along the classical kick, using unitarity and
the bounded derivatives of that flow. Telescoping and the chain rule
give (D4); the lifted maps have derivatives of each fixed positive
order bounded uniformly on the whole space at one step.

## D3. The four-sheet geometry, including the direction of the adjoint

Use (A3) on a fixed neighborhood of the centered unit square
\(C_*=[-1/2,1/2]^2\). For each smooth term of the expansion of
\(u_{-v}\), conjugation gives a WKB vector
\[
             N^{-1}A_\nu(p)e(N\varphi_\nu(p)),\qquad
           \varphi_\nu(p)=-S_\nu(-p).
\]
The corresponding dual point in our left quantization is
\(x=-\nabla\varphi_\nu(p)=-\nabla S_\nu(-p)\). We check the graph
without dropping the Poisson or deck integers. Write
\(\mathcal S(Q,q)\) for the actual generating function and
\(s=(s_1,s_2)=-p\). The phase \(S_\nu(s)\) is the critical value in Q of
\[
   \mathcal S(Q,Q+s_2+b)-s_1(Q+s_2/2)-dQ
\]
for sheet integer b and Poisson integer d. With
\(P_i=-\mathcal S_q,\ P_o=\mathcal S_Q\) at that critical point,
\(P_o=P_i+s_1+d\). Consequently
\[
 x=(Q+s_2/2,P_i+s_1/2),\quad
 z_-=(Q+s_2,P_i),\quad z_+=(Q,P_i+s_1),\qquad
 F(z_-)=z_++c_\nu,\quad c_\nu=(0,d)-L(b,0).
\]
The last equality uses the exact lifted deck equation
\(F(z+(b,0))=Fz+L(b,0)\).
Because \(Jp=z_+-z_-\), the momentum after r actual steps satisfies
\[
       Jp=(F-I)z_--c_\nu,\qquad
       Jp_r=(F-I)(F^r z_-)-L^r c_\nu.                               \tag{D5}
\]
The integer in the second formula may be large: it is **not**
discarded by reducing the momentum modulo one.

The map \(F-I\) on the real plane is globally bi-Lipschitz with
bounded derivative, since it is an invertible linear map \(L-I\)
plus a perturbation with derivative \(<10^{-70}\). Surjectivity
follows by contracting with \((L-I)^{-1}\). Thus the first equation
parametrizes each lifted sheet with bounded area density in \(z_-\).
The lifted \(F^r\) is bijective and area preserving. By the second
equation the area in p on each sheet for which \(|p_r|\le a_0\)
is therefore at most \(C a_0^2\), **uniformly** in r and the center
\(L^r c_\nu\). This estimate uses no smoothness of symbolic conjugacy.

## D4. Quantitative early escape for this input

Take a fixed smooth real cutoff \(\rho\), nonnegative, one on the
Euclidean ball of radius 8 and zero outside that of radius 16.
Let \(\rho_r(p)=\rho(2^r p)\); its \(C^6\) norm is \(O(2^{6r})\).
For \(0\le r\le c_0\log N\) with \(c_0>0\) sufficiently small we claim
\[
          \|{\bf1}_{|v|/N\le8\cdot2^{-r}}\,\mathcal V^r a\|_2
                         \le C(2^{-r}+N^{-\epsilon_0}).             \tag{D6}
\]
Smooth the initial square cutoff at width \(N^{-1/20}\), using
a compactly supported multiplier with values in \([0,1]\), agreeing
off that boundary layer and with first derivatives \(O(N^{1/20})\).
There are \(O(N^{2-1/20})\) boundary samples. Since all the finitely
many amplitudes are bounded, this changes a in \(\ell^2\) by
\(O(N^{-1/40})\), including the (A3) error \(O(N^{-1})\) in that norm
and the omitted zero component \(O(N^{-1})\).

For each smoothed term \(f_v=N^{-1}A(p)e(N\varphi(p))\), with A
including this cutoff, (D4) gives
\[
 \begin{split}
 \langle \mathcal V^r f,\rho_r\mathcal V^r f\rangle
  &=\int |A(p)|^2
       (\rho_r\circ\Phi^r)(p,-\nabla\varphi(p))\,dp
                         +O(C_2^{r+1} N^{-1+1/20})\\
  &\le C 4^{-r}+O(C_2^{r+1} N^{-1+1/20}).
 \end{split}
\]
For explicit error control, extend the phase smoothly with bounded
derivatives beyond the amplitude support, leaving a fixed margin.
The symbol \(b=\rho_r\circ\Phi^r\) has \(C^6\) norm at most
\(C_2^{r+1}\). In the expectation replace \(A(p-d/N)\) by \(A(p)\)
at cost \(O(N^{-1+1/20}|d|)\), and
\(e(N[\varphi(p-d/N)-\varphi(p)])\) by \(e(-d\cdot\nabla\varphi(p))\)
at cost \(O(|d|^2/N)\). Sum against \(\|b_d\|_\infty\) as in D2.
The first derivative bound gives the same error for the Riemann sum.
The integral bound is (D5). Taking \(c_0\) small, then square roots,
summing the finite sheet norms and returning the initial error proves
(D6). No cancellation between sheets has been used.

## D5. From the early cap to the full summability

Put \(J_N=\lceil\log N\rceil\). For \(1\le l\le6J_N\) let
\(r=\min(\lfloor l/2\rfloor,\lfloor c_0\log N\rfloor)\), reducing
\(c_0\) so \(2^{c_0\log N}J_N=o(N)\). In the truncated transfer
\(\Psi\) of (B9), every retained path between the centered labels
has \(r(v_r)\le2J_N+N2^{-r}\) by (B10), where \(r(v)\) there is
\(|v_1|+|v_2|/\sqrt2\). Hence the projection in (D6) may be inserted
exactly after r steps of the truncated power between a and itself.
Both outer norms are bounded and
\(\|\Psi^j-Q^j\|\le C N^{-17}\) for \(0\le j\le2N\) on nonzero
integer labels. Using (D6), since \(\mathcal V^r a=Q^r a\), gives
(D3) with some possibly smaller positive exponent. There are only
\(O(\log N)\) short powers to sum. This proves (D1) on the full group.

For completeness \(|\alpha_X|\le C N 5^{-k/2}\) by
\(\|a\|_1\le N\) and the displaced modulus bound from (C11).
The number of imprimitive labels is \(O(k\lambda^{k/2})\); they are
stable under every rotation. Thus even the sum of absolute products
of their two rotated factors over all lags costs at most
\(C k^2 N^2\lambda^{k/2}5^{-k}\), exponentially small. This proves
(D1) on primitive labels. For **unrelated** pairs with one imprimitive
endpoint use instead the signed bound (W17): \(\alpha/\beta_k\)
has polynomial bare Wiener norm by the argument for (C10), so
Möbius inversion gives exponential smallness of the imprimitive
scalar sum, and hence of its unweighted pairing with the full sum.
More generally the same applies to joint bare Wiener masks of norm
\(e^{o(k)}\) by expanding the two characters and using (W17) and
the all-character cap. No such assertion is needed for arbitrary
unrelated-pair masks.

## D6. Adversarial source-dependent rotations

There is a useful stronger consequence. For each primitive X choose
at most h disjoint cyclic intervals of lags, arbitrarily depending on
the data, and an arbitrary coefficient of modulus at most one on
each interval. Also allow a common sequence of lag multipliers
\(|t_j|\le1\), independent of X. Let \(c_X(j)\) be the resulting
piecewise constant interval coefficients, zero outside them. Then
\[
 \sum_X|\alpha_X|\left|\sum_{j=0}^{k-1}
                 c_X(j)t_j\alpha_{L^j X}\right|
        \le C \sqrt{h k}\,[1+\log(k/h)], \qquad 1\le h\le k .        \tag{D7}
\]
Indeed any fixed interval of d lags has
\(\sum_X|\sum_{j\in I}t_j\alpha_{L^j X}|^2\le C d\)
by rotation invariance and (D1). Decompose the disjoint intervals
into dyadic intervals in the linear list of k dates, splitting a
wrapping interval at zero. At scale d each X uses
\(O(\min(h,k/d))\) blocks. The sum of squares over X and **all**
dyadic blocks at that scale is \(O(k)\). Cauchy over the selected
blocks and then over X, using \(\sum_X|\alpha_X|^2=O(1)\), costs
\(C\sqrt{k\min(h,k/d)}\) at that scale. Sum first the flat scales
through \(k/h\), then the geometric tail, proving (D7).
Thus even \(h=o(N)\) such intervals per source can be removed at
absolute \(o(1)\) cost after dividing by \(N^2\) and summing the
\(O(N)\) clocks. This is not a bound for unrestricted pair phases
within the intervals, nor for the remaining distinct-orbit contribution.
