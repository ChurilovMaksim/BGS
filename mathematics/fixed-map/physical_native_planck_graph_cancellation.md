# Direct Planck-scale graph cancellation on the actual geometric complement

**BGS-TRACE-717.** Direct signed deletion of actual geometric Planck tubes.

Keep the original fixed kick and zero character, notation (K1)–(K13),
(L3)–(L5), and the actual once-counted family of (R1). Write
\(x_X=HL^hX,\ k=m+1,\ h=\lfloor k/2\rfloor,\ m\in I_N\).
For a Schwartz function \(\psi\) on the plane put
\[
  \psi_N(z)=\sum_{d\in\mathbb Z^2}\psi(\sqrt N(z+d)),\qquad
  R_m[A]=N^{-2}\sum_{(X,Y)\in\mathcal C_k}
                 \overline{\alpha_X}\alpha_Y A(x_X,x_Y).
\]
Here \(\mathcal C_k\) is the true complementary set of primitive roots
on different bare orbits, after the translated family has been removed.
For any fixed \(C_0<\infty\),
\[
 \boxed{
 \sum_{m\in I_N}\sup_{\substack{|t|\le C_0\log N,\ t\in\mathbb Z\\
                                z\in\mathbb T^2}}
       |R_m[\psi_N(x-F^t y-z)]|
              \le C_{\psi,C_0}/\log N .}                            \tag{G1}
\]
The graph lag and its shift may change with the clock. In particular
for a smooth bump \(0\le\psi\le1\) equal to one on a ball and supported
in a fixed larger ball, the signed contribution of the mask
\(1-\psi_N(x-F^{t_m}y-z_m)\), summed with the canonical weights,
is \(V_N-8\gamma+O_{\psi,C_0}(1/\log N)\) by (K7) at the constant
test. Thus the whole scalar discrepancy survives deletion of a direct
smooth Planck tube, without a compensating displaced mask. For
\(o(\log N)\) such tubes the estimate holds for their **linear sum**
at \(o(1)\) cost; no hard union is asserted. This tests pairs of
physical geometric midpoints, not the finite Weyl-label pairs in
TRACE-691. It does not evaluate the scalar energy itself.

## 1. Packet estimate with the full initial insertion

Let \(f_v(Y)=e(v\cdot HY)\), \(v\in\mathbb Z^2\). Partition v into
packets \(P_w=\{v:v/\sqrt N\in w+[0,1)^2\}\), \(w\in\mathbb Z^2\).
Use the following estimates for \(|w|_\infty\le N^{1/8}\);
\(C\langle w\rangle^p\) denotes a fixed polynomial cost which can
increase from line to line. Write \(\|\cdot\|_{2,\rm int}\) for the
coefficient norm from (J10). We will show
\[
 \begin{split}
 \left\|\mathbf C_N\left(\sum_{v\in P_w}d'_v f_v\right)\right\|_{2,\rm int}
       &\le C\langle w\rangle^p\|d'\|_2,\\
 \sum_{v\in P_w}|c_N(f_v)|^2&\le C\langle w\rangle^p,\\
 \sum_{m\in I_N}\sum_{v\in P_w}|p_{m,f_v}|^2
       &\le C\langle w\rangle^p N/\log N.                           \tag{G2}
 \end{split}
\]

Here is the normalized HS version of the packet step (X11), useful
because the centered insertion need not have bounded operator norm on
every fibre. Take \(D^\#=\sum_n d_n E_n\) on the initial centered
square including zero, \(\|d\|_2\le1\), and any compatible \(\eta\).
For a smooth family \(a(\xi,\cdot)\) in \(\mathcal A(G_k)\) on the
unit packet enlarged by one, set \(\xi_v=v/\sqrt N\). Then
\[
 \left\|\left(
 \frac1N\sum_{n,X}d_n\chi_\eta(X)\beta_X^{n,v}
                      a(\xi_v,L^hX)\right)_{v\in P_w}\right\|_2
  \le C\max_{|\nu|\le2}\sup_\xi
                  \|\partial^\nu_\xi a(\xi,\cdot)\|_{\mathcal A(G_k)} .
                                                                    \tag{G3}
\]
Indeed expand the mask in characters. Each character uses a single
compatible background by (K11), independent of v. The v-vector of
normalized traces there has norm at most one by HS duality: the
intermediate Weyls are orthonormal since the packet labels are distinct
modulo N and the two intervening flights are unitary maps between
fibres; the initial matrix has normalized HS norm at most one.
The sum over characters of the suprema of their coefficients is
bounded by the right side, by inserting a fixed translated smooth
cutoff and integrating the mixed first derivative in both coordinates,
as in (X11). This proves (G3) without summing \(|d_n|\).
In this proof (X5)–(X12) refer to
[the displaced saddle](physical_native_raw_displaced_saddle.md).

Use (K8) with \(|v|_1\le 10N^{5/8}\). The mixed exponential error is
unchanged: (K9)–(K10) and the two graph estimates use only compact
real displacements. In place of the first estimate in (K8) use
(X8) for the single-pulse removed-carrier ratio \(D_v\) there.
In particular its continuation
\(D(\xi,\cdot)=C_{s,k}(\xi/\sqrt{2\pi},\cdot)\) in (X6), with
\(s=(2\pi N)^{-1/2}\), and its reciprocal have all fixed derivatives
bounded by \(C\langle w\rangle^p\) in \(\mathcal A(G_k)\) on the
enlarged packet. The real parameter lies in the permitted interval
since \(|v|_1/N=O(N^{-3/8})\). Thus in the character sum of (K3)
for \(f_v\) one may replace \(f_v(L^hX)\beta_X^n\) by
\(\beta_X^{n,v}D(\xi_v,L^hX)^{-1}\) with exponentially small total
normalized error even in packet \(\ell^2\). Indeed the small mixed
error alone may be paid separately by (K11), \(\sum|d_n|\le N\)
and polynomially many v. By (G3) the resulting vector has norm
\(O(\langle w\rangle^p)\). The (K3) error is exponential too, by (L4).
Test against arbitrary \(d'\) as in (G2). Initial-slot HS duality
as in (K12) now gives the first estimate in (G2) on every compatible
fibre, in fact in normalized HS norm. This extends to all fibres by
the mesh argument in the proof of (L7): the single-mode truncation at
bare radius \(N^{60}\) has tail \(O(N^{-6}(1+|v|_1)^{3/2})\), the
finite profile of radius \(65\lceil\log_\lambda N\rceil\) has error
\(O(N^{-5}(1+|v|_1)^{3/2})\), and the Lipschitz bound is polynomial
also for this range. These mesh comparison errors remain \(o(1)\)
after paying \(\|d'\|_1\le C\sqrt N\|d'\|_2\). Integrate the squared
norm as in (J10). The second assertion follows by testing the
integer zero coefficient.

## 2. Removing the phase on a packet at the averaged-clock scale

We prove the third line of (G2). Use \(\eta=0,D^\#=A^\#\) in the
preceding computation. In (G3) with \(a=D^{-1}\), replace the
multiplier by
\[
     a_j(HY,\xi)=\exp(-i\pi D_{HY,j}(\xi)),\qquad Y=L^hX ,
\]
where \(D_{z,j}\) denotes the **slope quadratic** of (X9), not the
ratio \(D_v\). By (X8)–(X9) and (G3) this costs
\(C\langle w\rangle^p(s+2^{-j}+.22^{k-1})\) in packet norm.
Choose \(j=\lfloor c\log N\rfloor\) with c sufficiently small below.
Expand
\[
        a_j(y,\xi)=\sum_l a_{j,l}(\xi)e(l\cdot y).
\]
Through two derivatives in \(\xi\), the coefficients are bounded by
\(C e^{Cj}\langle w\rangle^p(1+|l|_1)^{-12}\), exactly as in
(X12) by the smooth finite slopes and reality on real points.
By (L4) and (G3), discarding \(|l|_1>N^{1/4}\) costs
\(O(e^{Cj}\langle w\rangle^p N^{-1})\).

For each remaining l replace
\(\beta_X^{n,v} e(l\cdot HY)\) by \(\beta_X^{n,v+l}\). Their
difference, old minus new, is \(\beta_X^{n,v}\) times
\[
 e(l\cdot HY)
 \left[1-D(\xi_v+l/\sqrt N,Y)D(\xi_v,Y)^{-1}\right]
\]
up to a multiplier of exponentially small Wiener norm, by (K8)
applied at both frequencies. The latter error again costs exponentially
little by (K11) on individual n,v. The displayed multiplier and its
first two \(\xi\)-derivatives cost at most
\(C\langle w\rangle^p(1+|l|_1)^{3/2}|l|_1/\sqrt N\) by (L4),
(X8) and the line segment argument of (X5)'s packet proof. Summing
by (G3) costs \(O(e^{Cj}\langle w\rangle^p/\sqrt N)\), not this
bound times the size of the packet or the number of n. The resulting
trace after summing n is exactly
\[
   q_{m,u}=\tau_N(W_u U^m)-\overline{z_1}\tau_N(W_u U^{m+1}),
             \qquad u=v+l,
\]
by cycling the zero-fibre expression and \(UA=AU\). In particular
no time-dependent conjugation of the target remains.

Let \(P_w^+\) denote the packet enlarged by one in scaled coordinates.
For \(v\in P_w\), the resulting linear operation on q may be written
\[
                \sum_{u\in P_w^+}a_{j,u-v}(\xi_v)q_{m,u}              \tag{G4}
\]
up to another \(O(e^{Cj}\langle w\rangle^p N^{-1})\) in packet norm.
Indeed restore the removed harmonics with \(u\in P_w^+\) by their
summable decay and the \(\ell^2\) norm bound 2 for q on this enlarged
packet by Weyl orthogonality. Take c small so all preceding errors
together cost \(O(\langle w\rangle^p N^{-\epsilon})\) for some
fixed \(\epsilon>0\).

The operator norm in (G4) is \(O(\langle w\rangle^p)\) **independent
of j**. Multiply \(a_j(y,\xi)\) by a smooth cutoff equal to one on
the packet, and expand on a fixed-size periodic square in
\(\xi-w\). The sum of the sup-in-y norms of these coefficients is
\(O(\langle w\rangle^p)\) by four derivatives in \(\xi\) only:
the slopes are uniformly bounded and separated, and the undifferentiated
phase has modulus one. For each coefficient, convolution by its
spatial Fourier coefficients with argument \(u-v\) has \(\ell^2\)
norm bounded by its supremum by Parseval. The remaining modulation in v
has modulus one. Restricting the two index sets does not increase
the norm.

Finally
\[
                 \sum_{m\in I_N}\sum_{u\in P_w^+}|q_{m,u}|^2
                                        \ll N/\log N .              \tag{G5}
\]
For either uncentered clock vector, take a smooth frequency cutoff
equal to one on \(P_w^+\) with fixed-size enlarged support and form
its trigonometric sum in the observation center. This sum is the trace
against the packet (T4) of
[the pointwise parametrix](physical_native_raw_pointwise_quantum_parametrix.md),
since its prefactor \(1/N\) is exactly the trace normalization.
By (X10) translate the packet to zero frequency, leaving a fixed Weyl
on one side of the rank-one integral, with a uniform absolute weight
bound independent of w. Apply (T8) with that fixed translated target,
and Minkowski in the clock average, exactly as in X6. This gives
\(O(1/\log N)\) for the average square at each center, also on the
interval shifted by one. Integrating centers gives (G5) by Parseval.
Now (G4) and its errors prove (G2).

## 3. Merged short windows before the mode sum

For \(v\in P_w,\ |t|\le C_0\log N\) use the two bare marks
\(f=f_v,\ g=f_v\circ L^t\). Both have modulus one; by (L3) they have
identical p and c coefficients, and identical integer HS norms.
We claim, per clock,
\[
 R_m[\overline{e(v\cdot x)}\,e(v\cdot F^t y)]
   = |p_{m,f_v}|^2-
      \frac{2H_k(1-|z_1|^2)}{N^2}|c_N(f_v)|^2
      +O\left(\frac{\log N}{N^2}\langle w\rangle^p\right).          \tag{G6}
\]
This is **not** obtained by using the weighted Wiener norm of each mark
in the error in (K2).

Here are details. In the crossed proof J11–J12 and K2, take
\(R=1000(D_0+2)\lceil\log N\rceil\) there with a sufficiently large
fixed integer \(D_0\) depending on \(C_0\). By (L4) and the bare
shift, both \(\mathcal A_{1/10}\) norms are bounded by \(C N^A\) for
some fixed \(A=A(C_0)\). Truncate the two bare Fourier expansions at
\(N^{D_0}\); the tail cost in unweighted norm is \(O(N^{A-D_0/10})\).
Take \(D_0>100(A+10)\), so (K4)'s \(CN^9\) cap, the unmarked rotational
Gram bound per absolute character, and the unrestricted character
bound of (K3) absorb the two tails even before normalization. Products
of truncated profiles may likewise be restored in the integer norm
by this tail bound. At polynomial modes the compressed long-operator
errors of K2 are \(O(N^{-200(D_0+2)})\) before the polynomial factor
\(O(N^{4D_0+4})\); after summing both Fourier series they still cost
\(O(N^{-10})\) per lag. This includes the shifted short row J20.
All profile tails in the short segment are removed only **after**
folding, or directly in the integer space at zero offset, as in J12.
The insertion/seam and imprimitive errors are exponentially small
times polynomial factors. For \(j\ge3R+1\) up to \(h-2R\) this gives
the stated scalar \(\overline{c_N(f)}c_N(g)\) and zero-offset removal
to the indicated accuracy.

For \(1\le j\le3R\), retain the **mixed** scalar in J12 before
taking any absolute value over modes. Its exact full-window formula
up to the preceding small tail errors is
\[
      \tau_{\rm int}\big((\mathbf C_N g)\,
                       \mathscr U^j((\mathbf C_N f)^*)\big).          \tag{G7}
\]
Indeed for a pair of modes, in the interval from \(h-R\) through
\(h+j+R\) the left product, with its scalar, is
\(\mathcal U^R \mathbf C_{g,[-R,R]}\mathcal U^{R+j+1}\)
and the right product is
\(\mathcal U^{R+j}\mathbf C_{f,[-R,R]}\mathcal U^{R+1}\).
Here each C notation denotes the appropriate single-mode J3 product
cut at radius R times its seam scalar. Act on the identity by the two
products with the right one adjointed and take integer trace. Invariance
under \(\mathscr U\) gives (G7) after restoring truncations and summing
the two mode lists. No projection is placed inside the windows.
By (G2) and (L3) this is \(O(\langle w\rangle^p)\), as opposed to a
bound by two large absolute Fourier sums. The short-row scalar is
unchanged. Thus these merged lags, including their zero-offset terms,
cost at most \(O(\log N\langle w\rangle^p)\) before normalization.
The middle \(O(\log N)\) rotation terms and lag zero cost \(O(\log N)\)
directly by Cauchy, since both exact endpoint marks have modulus one.
Transposes are handled by exchanging the marks and conjugating.
The R7–R8 exclusions use unchanged moduli. Together with (K3) and
signed imprimitive removal as in J12 this proves (G6).

## 4. Direct cancellation

The Fourier coefficients of \(\psi_N\) are
\(N^{-1}\widehat\psi(v/\sqrt N)\). For frequencies outside the packet
range \(|w|_\infty\le N^{1/8}\), their absolute sum against any fixed
polynomial in \(N,|v|_1\) is negligible by Schwartz decay. Such a
polynomial bound for \(R_m\) follows directly from (L4), the unweighted
version of composition by \(L^t\), and the all-mode caps (K3)–(K4)
and rotation/imprimitive estimates. For the other packets use (G6)
with the sign of v chosen to match the Fourier expansion; z contributes
only a unit scalar. In one packet, after summing over m and multiplying
by \(1/N\), the first term costs \(O(\langle w\rangle^p/\log N)\)
by (G2), the second \(O(\langle w\rangle^p/N)\) by (G2) and
\(H_k=O(N)\), and the error \(O(\langle w\rangle^p\log N/N)\)
because each packet has \(O(N)\) labels. Sum against the rapidly
decreasing packet suprema. All three bounds are independent of
the chosen lags and centers, **before** the clock sum, since the
exact p and c terms in (G6) do not depend on either. This proves (G1).
