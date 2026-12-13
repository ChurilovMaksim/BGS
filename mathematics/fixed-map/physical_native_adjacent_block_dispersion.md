# Arbitrarily oriented full-sheet tubes by a block Hilbert–Schmidt estimate

**BGS-TRACE-691.**
Use the actual fixed map, odd N,
zero character and the notation \(z_m,B_m,u_v,b_{m,v},d_{m,v},I_N\)
of [adjacent tubes](physical_native_adjacent_tube_removal.md).
There is **no** branch resolution of either argument in the estimate
below. Write \(e(t)=\exp(2\pi i t)\), \(e_N(s)=e(s/N)\),
\(\sigma(x,y)=x_1y_2-x_2y_1\) and \(G=(\mathbb Z/N)^2\).

## H1. Statement

Let H be any real two-by-two matrix with \(|\det H|=N\), minimum
singular value \(R\to\infty\), hence maximum \(N/R\). Define for
a Schwartz function \(\psi\)
\[
 \Psi_H(v)=\sum_{a\in\mathbb Z^2}\psi(H^{-1}(v+Na)).
\]
An optional fixed modular character times this mask is allowed. Uniformly
for all such H, fixed over the band, and for **arbitrary** maps
\(\pi_m:G\to G\) with fibres of size at most D,
\[
 \boxed{\quad\sum_{m\in I_N}\sum_{u\in G}|d_{m,u}|
           \left|\sum_v d_{m,v}\Psi_H(v-\pi_m(u))\right|
                   \le C_\psi\sqrt{D/\log R}.\quad}                    \tag{H1}
\]
A bounded domain indicator with boundary-layer area \(O(\epsilon)\)
gives \(O(\sqrt D\,(\log R)^{-1/10})\).
In particular for bounded D one can delete such tubes at absolute
\(o(1)\) cost in the true adjacent signed band, without assuming
bounded band energy. For example width \(R=(\log N)^2\) and length
\(N/(\log N)^2\) are allowed, in any orientation. No null-Hessian
condition, sheet-dependent mask or additional phase compensation is
needed. We do not obtain (H1) for bounded R, or evaluate the residual.

The underlying estimate concerns a translated one-step operator,
\[
 X_\xi=W_\xi U W_{-\xi},\qquad
 F_m(\xi)=\tau_N(X_\xi^* B_{m+1})
              =\sum_v d_{m,v} e_N(\sigma(\xi,v)).
\]
The two ordinary alias signs cancel in \(X_\xi\). If E is the modular
image of the integer points of \(a+A[-1,1]^2\), for arbitrary real a
and real A with the same singular values as H, then
\[
                 \sum_{m\in I_N,\ \xi\in E}|F_m(\xi)|^2
                         \le C N/\log R.                              \tag{H2}
\]
It is the same bound simultaneously for all centers, not a sum over
all possible centers.

## H2. Matrix Gram reduction

Use \(\langle Y,Z\rangle=\tau_N(Y^*Z)\). The full synthesis operator
\(c\mapsto\sum_{\xi\in G}c_\xi X_\xi\) has norm at most
\(N\sup_v|u_v|\le C\) by Weyl orthogonality and the one-step
[TRACE-671 bound](physical_native_adjacent_coherent_phase_gate.md).
Choose a real smooth cutoff \(\chi\) compactly supported in
\([-2,2]^2\), equal to one on \([-1,1]^2\), and set
\(h_\xi=\chi(A^{-1}(\xi-a))\) on integer lifts. On its support
\(|\xi-a|\le C N/R\), so the lifts are distinct modulo N for R
large. There are \(O(N)\) such points by enlarging the scaled support
by \(O(1/R)\) to include lattice cells. Each first difference of h
is \(O(1/R)\).

For \(1\le j\le c_0\log R\) we prove the **operator** estimate
\[
 G_j(\xi,\eta)=h_\xi h_\eta\,\tau_N(X_\xi^* U^j X_\eta),\qquad
              \|G_j\|\le C(5^{-j/2}+R^{-1/8}).                       \tag{H3}
\]
The matrices act between ordinary counting \(\ell^2\) spaces. The
constant \(c_0>0\) can be taken sufficiently small, independently
of R,N,A,a. For j zero the synthesis estimate above suffices;
negative j follow by adjoints. Thus on any interval of
\(\lfloor c_0\log R\rfloor\) consecutive times the vectors
\(h_\xi U^{-(m+1)}X_\xi\) have uniformly bounded Gram norm, by block
row sums. Against the unit vector I, Bessel and subdivision give
(H2) first with \(U^{m+1}\) in place of \(B_{m+1}\). The scalar
subtraction costs bounded total square, since
\(|\tau_N(X_\xi)|=|z_1|\le C/N\), \(|z_{m+1}|\le1\), and there
are \(O(N^2)\) entries. This proves the claimed reduction.

## H3. A short physical word with only one changed forward edge

Write \(U=KM\) with K the literal kick and M the fixed bare
quantization, \(L=\left(\begin{smallmatrix}3&-4\\-2&3\end{smallmatrix}\right)\),
\(S=L^{-1}\), \(T=S^t\), and \(K_d=W_d K W_{-d}\). In this section,
use integer Weyls with their **ordinary** midpoint throughout.
For \(\rho=\xi-\eta\), cyclic permutation of the trace and
\(U W_\rho U^{-1}=K W_{T\rho}K^{-1}\) give exactly
\[
 \begin{split}
 \tau_N(X_\xi^*U^j X_\eta)
 &= e_N(\sigma(\eta,\xi)/2)
       \tau_N(U^{j-1}W_\eta K W_{T\rho} K^{-1}W_{-\xi}K M)\\
 &=e(N b(x,y))\,\tau_N(U^{j-1}
         W_{(T-I)\rho} K_{\xi-T\rho} K_\xi^{-1} K M),                 \tag{H4}\\
 b(x,y)&=\tfrac12\big[\sigma(y,x)-\sigma(y,T(x-y))
                                  +\sigma(y+T(x-y),x)\big],
 \qquad x=\xi/N,\quad y=\eta/N .
 \end{split}
\]
Indeed \(W_aW_d=e_N(-\sigma(a,d)/2)W_{a+d}\). There is no inverse
metaplectic edge in the final word. Subtracting a common lattice
multiple of N from the chosen lifts, assume \(a/N=w\in[0,1]^2\).
Then \(x,y=w+O(1/R)\). The point of the last presentation is that
the two additional kicks use the same analytic symbol g translated
by real vectors: \(K_d\) has symbol \(g(z+Jd/N)\) with
\(J(q,p)=(p,-q)\), by the Weyl product law.

We spell out the uniform short-period input used for (H4). Let F be
the physical classical map, \(\mathcal S(Q,q)\) its generating
function. With p ranging over \({\rm Fix}(F^j)\) the trace on the
left of (H4) can be written
\[
  N^{-1}\sum_p a_p(x,y)e(N f_p(x,y)),                               \tag{H5}
\]
where the displayed parameter functions are smooth on the indicated
real neighborhood, evaluated only at integer \(\xi,\eta\).
For a constant \(C_0>1\) the following bounds suffice:
\[
 \begin{split}
 |a_p|&\le C5^{-j/2},\qquad
 |\nabla a_p|+\|f_p''\|\le C_0^j,\quad f_p\text{ real},\\
 \partial_x f_p(w,w)&=D_w(z_p)+\partial_x b(w,w),\qquad
 \partial_y f_p(w,w)=-\partial_x f_p(w,w),                           \tag{H6}\\
 D_w(z)&=(I-L)z+r_w(z),\qquad
            \sup_{z\in[0,1]^2}\|D r_w(z)\|<10^{-3}.
 \end{split}
\]
Here \(z_p\in[0,1)^2\) lifts p at the start of the changed edge.
All constants are uniform in w. These statements, in particular
the meaning of the phase gradient with fixed lifts, are justified next.

### Exact edge and uniform bounds

Use [the exact analytic amplitude proof](../spectral_research/proofs/research_continuation_2026_10_20/exact_amplitude.md)
(EA), [odd comb and Abel sectors](../spectral_research/proofs/research_continuation_2026_10_20/odd_trace_and_algebraic_rigidity.md)
(OT) and [Gaussian contour proof](../spectral_research/proofs/research_continuation_2026_10_20/gaussian_cocycle_and_modulus.md)
(GC). Put \(h=(2\pi N)^{-1}\) and \(t_*=\tau/(2\pi)\).
Before the leftmost Weyl in the second line of (H4), use EA with
the following piecewise constant symbol on three consecutive
intervals of length \(t_*\):
\[
    g(z),\qquad -g(z+Jx),\qquad g(z+J(x-T(x-y))) .
\]
This gives a single exact Fourier integral kernel with phase
\(F_0+\widetilde G\), \(F_0(Q,q)=-(3Q^2-2Qq+3q^2)/8\), and
amplitude \(\widetilde B_h\), with EA's same metaplectic prefactor.
The bounds are uniform: on the spatial strip .002 and for parameter
imaginary parts \(<10^{-6}\),
\[
   \|\widetilde G\|_\infty+\|\widetilde B_h-1\|_\infty<10^{-60}.
\]
For explicit verification, the symbol translates change Fourier
moduli by at most \(e^{2\pi\,9\cdot15\cdot10^{-6}}<1.01\).
Double EA (3)'s flow bounds on the .01 strip and integrate over
\(3t_*\); the same inversion of the position characteristic on
.004 gives \(\|\widetilde G\|_{.003}\le30 t_*\).
EA (7)–(13) then bound the transformed generator from width
\(r+\Delta\) to r by \(10^7/\Delta\) for \(r+\Delta\le.0025\):
use Cauchy on the reserved .0005 phase margin, the real horizontal
shifts, and the same two removable differences there.
The ordered Dyson terms to width .002 are bounded by
\((3e\,10^7 t_*/.0005)^k\) in degree k, including all switching
times because only the simplex volume was used. This proves the
display and holomorphic dependence on the two parameters; for real
parameters EA's uniqueness at fixed h proves exactness by interval
concatenation. Smaller-strip Cauchy estimates give the needed fixed
spatial and parameter derivatives.

Set \(d=(T-I)(x-y)\). The leftmost Weyl changes that edge to
\[
 \mathcal S_{x,y}(Q,q)
   =(F_0+\widetilde G)(Q+d_p,q;x,y)+d_q(Q+d_p/2),
 \qquad B_{x,y}=\widetilde B_h(Q+d_p,q;x,y).                         \tag{H7}
\]
At \(x=y\) this is exactly the original edge because the last two
flows and propagators cancel. For real parameters, the Hessian
differs from the bare one only by the tiny analytic term, uniformly
on a fixed strip. Integer insertions on the plane commute with
the comb lattice. For (H5) choose one OT representative of each
winding class by following the **unchanged** lifted j-orbit from
\(z_p\); these are all classes by strict concavity and the ordinary
periodic dictionary. Keep those same integer representatives for
the changed edge. OT §§7–8 apply literally: the three kicks and
the extra Weyl have an absolutely summable translated-metaplectic
word expansion at fixed N and j, still with bare linear matrix
\(L^j\), and the quadratic Hessian in each Abel word is unchanged.
The lattice sign, metaplectic scalar and OT winding boundary term
therefore have no new parameter-dependent factor beyond (H7) and b.
The continuation to noninteger parameters in (H5) is **only** of
the fixed lifted sector integrals, not a claim about a comb operator
at such parameters.

For each winding, the action is GC (1.5) with (H7) at the first
edge. Its Hessian is uniformly strictly negative: the bare negative
Hessian has diagonal dominance margin one, unchanged up to tiny
errors even for \(j=1,2\). Hence there is a unique critical point
on the real space, and the inverse Hessian has bounded maximum-row
norm. First parameter derivatives of all critical positions are
uniformly bounded, by differentiating the critical equation: only
the first edge is forced and its mixed derivatives are bounded.
The phase \(f_p\) is the lifted critical value plus b. Its parameter
Hessian is bounded by the same reasoning, since even at large real
positions the second derivatives of \(F_0(Q+d_p,q)+d_q(Q+d_p/2)\)
in all variables are constant.

Center all edges at these positions and use GC §§1–4. The linear
terms telescope with OT's winding correction. The single changed
edge retains the same coercivity and has bounded normalized trace
norm, since the extra affine terms disappear and the strip bounds
above are uniform. Every ordinary edge has normalized operator
norm at most \(1+10^{-4}\) for large N by GC (4.7).
The normalized trace-class kernels also have bounded derivatives in
these parameters, including the movement of the critical positions:
in the centered phases the derivative still vanishes to second
order in the transverse variables, and division by h then costs at
most a quadratic factor in the scaled variables. The same applies
after the fixed scaled derivatives in GC (4.2), by the strip bounds
and the chain rule. Their polynomial factors are integrable by GC's
Gaussian core and saturated tail estimate. Thus differentiating
the product costs at most \(C_0^j\). Including the external
\(\lambda^{-j/2}\), its trace is bounded in modulus by
\(C\lambda^{-j/2}(1+10^{-4})^{j-1}\le C5^{-j/2}\).
This gives the first line of (H6) with constant winding signs
absorbed in \(a_p\).

Finally the derivative of the critical value differentiates only
the modified edge, positions fixed. At \(x=y=w\), with the first
lifted output \((Q,P)=Fz_p\), differentiation of (H7) gives
\[
 D_w(z_p)=(T-I)^t (Q,P)
         +(\partial_x\widetilde G)(Q,q;w,w).
\]
Since \((T-I)^t L=I-L\), the derivative bound on \(r_w\) in (H6)
follows from the preceding strip bounds by Cauchy and
\(\|DF-L\|<10^{-70}\). The y gradient is opposite by constancy
on the diagonal. This establishes all of (H5)–(H6).

## H4. Orthogonality of the short-period sectors

Two sectors p and q will be called close if their x gradients in
(H6) have distance at most \(R^{-1/3}\) modulo \(\mathbb Z^2\) in
the maximum norm. Each p has only boundedly many close sectors.
In fact \(D_w\) on the unit square is uniformly bi-Lipschitz by
(H6) and invertibility of \(I-L\), and only a bounded number of
integer translates can enter the test. Distinct j-periodic points
are separated by at least \(c L_0^{-j}\) for some \(L_0>1\), by
expansivity and the Lipschitz bound for F: some one of the first j
iterates must be separated at expansivity scale. Choose \(c_0\) so
small that each inverse image of a tested translate has diameter
less than this separation. There are \(<\lambda^j\) sectors in all.

Let \(G_{j,p}\) be the matrix from one summand in (H5), including
both cutoffs h. Entrywise size gives \(\|G_{j,p}\|\le C 5^{-j/2}\)
by the support count. For nonclose p,q one has
\[
  \|G_{j,p}^*G_{j,q}\|+\|G_{j,p}G_{j,q}^*\|
                  \le C_1^j R^{-2/3}.                               \tag{H8}
\]
Indeed sum over the common index, say \(\xi\), in a matrix entry of
the first product. Remove the linear phase with frequency
\(\partial_x(f_q-f_p)(w,w)\) from this sum, **retaining** it as the
oscillatory factor. The remaining amplitude, with normalizations
\(N^{-2}\) omitted, has first lattice differences \(O(C_1^j/R)\):
this holds for both cutoffs, for the two amplitudes by (H6), and for
the residual phase by (H6) and \(x,y=w+O(1/R)\), even though the
two remaining column indices need not coincide. In a coordinate
where the frequency has distance \(>R^{-1/3}\) to the integers,
one discrete summation by parts therefore bounds the entry by
\(C_1^j N^{-1}R^{-2/3}\). There are \(O(N)\) active indices,
including the supports enlarged by one step. The operator bound
follows by row and column sums. The other product uses the opposite
y gradients, proving (H8).

For clarity no factor growing like the number of sectors is paid for
close neighbors. Stack the operators \(G_{j,p}\) vertically into B.
The block row sums of \(BB^*\) are at most
\(C5^{-j}+\lambda^j C_1^jR^{-2/3}\) by (H8) and the bounded close
degree. This bounds \(\|B\|^2\). In the squared norm of
\(\sum_p G_{j,p}v\), the close cross terms are bounded by
\(C\sum_p\|G_{j,p}v\|^2\), and all other terms by
\(\lambda^{2j} C_1^jR^{-2/3}\|v\|^2\).
After further decreasing \(c_0>0\) these inequalities imply (H3).
This completes the proof of (H2).

## H5. Transfer to actual signed apertures

With the ordinary normalized finite Fourier transform on G, Poisson
summation gives
\[
  \widehat\Psi_H(k)=N^{-1}
       \sum_{a\in\mathbb Z^2}\widehat\psi(H^t(k/N+a)).
\]
An optional fixed modular character merely translates k. Partition the
argument of \(\widehat\psi\) into unit squares indexed by l. For each
l the corresponding lifted frequencies lie in a translate of
\(NH^{-t}[-1,1]^2\), whose singular values are again R and \(N/R\).
There is at most one alias per k per such square for large R.
After the fixed quarter turn from the symplectic character this is
an allowed E in (H2). By four integrations by parts,
\(|\widehat\psi|\le C_\psi(1+|l|)^{-4}\) on that square, with
\(C_\psi\le C\|\psi\|_{C^4}\) for fixed compact support. Thus (H2)
and the triangle inequality give
\[
 \left(\sum_{m,k}|\widehat\Psi_H(k)|^2
          \left|\sum_v d_{m,v}e_N(k\cdot v)\right|^2\right)^{1/2}
                         \le C_\psi/\sqrt{N\log R}.
\]
By Parseval the squared sum of the aperture contractions over m
and all centers is at most \(C_\psi^2 N/\log R\).
Together with \(\sum_{m,u}|d_{m,u}|^2\le C/N\), the bounded-fibre
Cauchy argument gives (H1). For hard masks, cells in the transformed
lattice have area \(1/N\) and diameter \(O(1/R)\), so a boundary
layer of thickness \(\epsilon\) contains \(O(N(\epsilon+R^{-1}))\)
points. Row and column degrees and Schur as in A5 give total absolute
error \(O(\sqrt D(\epsilon+R^{-1}))\), while smoothing costs
\(O(\epsilon^{-4})\) in the displayed bound. Use
\(\epsilon=(\log R)^{-1/10}\). This finishes the full-sheet estimate.
