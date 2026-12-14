# Balanced Weyl defects of the ordered physical kick word (BGS-TRACE-739)

**14 December 2026. Scoped analytic proof.** Use the [anchored insertion](physical_native_rank_three_single_clump.md) and [balanced charges and clock norm](physical_native_terminal_charge_screen.md) at the literal coupling \(\tau=10^{-80}\). Each pattern has \(s\le r\) and three independent charge variables. The following defect is the Weyl factor of an exact ordered word. It is not the displacement of a nonlinear classical trajectory.

## D1. Extracting the modular factor without dropping any kick

In position coordinates, write
\[
 [W(x,y)f](t)=e_N\big(y(t+x/2)\big)f(t+x),
 \qquad S=\begin{pmatrix}3&4\\2&3\end{pmatrix},\qquad e_p=\binom01 .
\]
All halves use the modular inverse of two for odd \(N\). Thus \(D_k=W(0,k)\) inserts the charge \(k\) at one date. The product law is \(W(v)W(v')=e_N(\det(v,v')/2)W(v+v')\). In this chart \(M W(v) M^*=W(Sv)\): insert \(M_{ij}=N^{-1/2} e_N(-(3i^2-2ij+3j^2)/8)\) up to a global scalar into \(MW(x,y)=W(X,Y)M\). Matching the linear terms gives \(X=3x+4y,\ Y=2x+3y\), and the constants agree. This choice fixes the sign and ordering of both coordinates.

For a balanced assignment \(\eta\) (zero at singleton dates), put
\[
 z_i=S^{s-i}e_p\,\eta_i,\quad
 \Delta=\sum_{i=0}^s z_i,\quad
 q_i=\sum_{b<i}z_b,\quad
 \Omega=\tfrac12\sum_{i>b}\det(z_i,z_b),\quad K_h=M^h K M^{-h}.
\]
The term in \(B_\pi U^{-s}\) before its scalar averaging weight \(N^{-3}\) is
\[
 \begin{aligned}
 A_\eta&=D_{\eta_s} U D_{\eta_{s-1}}\cdots U D_{\eta_0} U^{-s}\\
 &=e_N(\Omega) W(\Delta)
 \left[\prod_{h=0}^{s-1} W(q_{s-h})^* K_h W(q_{s-h})\right]
 \left[\prod_{h=0}^{s-1} K_h\right]^*. \tag{D1}
 \end{aligned}
\]
Products are ordered with \(h=0\) at the left. Indeed pulling all bare flights to the right gives \(W(z_s)K_0 W(z_{s-1})K_1\cdots K_{s-1}W(z_0)\) times the inverse ordered kick product. Moving the Weyl factors to the front conjugates each kick by the product of factors to its right, using \(VW=W(W^*VW)\). The scalar phases of those suffixes cancel in conjugation; the global product retains \(\Omega\). In particular zero defect alone does not justify replacing the translated product by the untranslated one.

## D2. Rank over the integers

Use one root in each block. The independent variables of the balanced expansion have three columns
\[
 v_{ab}=S^{s-a}e_p-S^{s-b}e_p
\]
for the nonroot-to-root pairs \((a,b)\). Compute their ranks over \(\mathbb Q\) **before** reducing modulo \(N\). In a real eigenbasis for \(S\) let \(e_p=(u,v)\); neither coefficient vanishes, and the eigenvalues are \(\lambda=3+\sqrt8\) and \(\lambda^{-1}\). The ratio of stable to unstable components of \(v_{ab}\) is
\[
 \frac{v(\lambda^{-(s-a)}-\lambda^{-(s-b)})}
 {u(\lambda^{s-a}-\lambda^{s-b})}
 =-\frac vu\,\lambda^{-(2s-a-b)}.
\]
Thus two columns are collinear exactly when their two date sums agree. A block with three or more dates already gives two different sums. Otherwise there are three pairs. Their columns have rank one exactly when all three pair sums agree; reflection then sends the first active date to the last, so the common sum is \(s\). These are the mirror shapes. All other shapes have rank two with some nonzero integral minor \(d\) of magnitude at most \(C^s\).

Mirror patterns include the five-step pattern of [TRACE-737](physical_native_zero_lift_contact_order.md). The common zero-position lift there has quartic contact; the rank calculation is a separate modular statement, not a classification of stationary branches. For that pattern the three earlier-minus-later columns are \(41,7,1\) times \((116,82)^T\). The charges \((1,-5,-6,6,5,-1)\) are balanced and have exactly zero integer defect.

## D3. A uniform weighted estimate, including every mirror fibre

For any function \(F:(\mathbb Z/N)^2\to\mathbb C\), let \(B_F\) denote the open kernel in which the three independent star charges \(\xi\) receive weight \(F(\Delta(\xi))\), with the original normalization \(N^{-3}\). Equivalently \(B_F U^{-s}=N^{-3}\sum_\xi F(\Delta(\xi)) A_\eta\), with \(\eta\) the resulting balanced charges. We claim
\[
              \|B_F\|_\tau\le C^s N^{-2}\|F\|_{\ell^2}, \tag{D2}
\]
where \(\|B\|_\tau^2=N^{-1}\mathrm{Tr}(B^*B)\) and the right norm uses counting measure. The proof separates tied and distinct endpoints, not rank one and rank two.

**Tied endpoints.** Choose date \(s\) as root of their block. One column is \(v_0=(S^s-I)e_p\), nonzero over the integers with entries of magnitude at most \(C^s\). Write
\[
 k_b=N^{-2}\sum_D F(D)e_N(-b\cdot D),\qquad
 F(D)=\sum_b k_b e_N(b\cdot D),\qquad
 \sum_b |k_b|^2=N^{-2}\|F\|_2^2 .
\]
For the star edges \((i,r_i)\) with columns \(v_i\), the three charge sums impose
\(x_i-x_{r_i}=-b\cdot v_i\pmod N\).
Thus \(B_F=\sum_b k_b P_b\), with \(P_b\) an **actual** rank-three affine position kernel, not a bare propagation. At each fixed endpoint pair only \(b\) with \(b\cdot v_0=x_s-x_0\) can contribute. Fixing one component of \(b\) and solving in a component where \(v_0\) has nonzero integer entry \(d\) gives at most \(N\gcd(d,N)\le NC^s\) choices in total. This remains true if a coefficient happens to vanish modulo \(N\). Cauchy on each such fibre and then [TRACE-443](physical_native_identified_path_kernel.md) yield
\[
 \|B_F\|_\tau^2
 \le C^s N\sum_b |k_b|^2\|P_b\|_\tau^2
 \le C^s N\cdot N^{-3}\cdot N^{-2}\|F\|_2^2 .
\]
This proves (D2) even though at a mirror shape the three integral columns lie on a single primitive line. The image there has at most \(N\) elements, so the unrestricted zero-defect fibre contains at least \(N^2\) assignments. Counting those assignments individually would miss the gain.

**Distinct endpoints.** Each terminal now has its own internal root. The first two independent star charges are the terminal charges \(x,y\); the third is an interior leaf charge \(z\). For fixed \(z\) the corresponding character is a fixed linear modulation. Apply [the joint terminal estimate](physical_native_terminal_charge_screen.md), (T1), to the two remaining star edges, with rank two and two independent terminal tests. Its weight is \(G_z(x,y)=F(\Delta(x,y,z))\), optionally multiplied by any mask of modulus at most one. The resulting kernel has norm at most \(C^s N^{-2}\|G_z\|_2\). Average over \(z\) and apply Cauchy:
\[
 \|B_F\|_\tau\le C^s N^{-2}
 \left(N^{-1}\sum_z \|G_z\|_2^2\right)^{1/2}.
\]
By the integer rank calculation in §D2, distinct endpoints exclude the mirror case. Fix the input outside a nonzero two-column minor of determinant \(d\). Smith reduction of those two columns gives diagonal entries with product of absolute values \(|d|\); the unimodular changes remain invertible modulo \(N\). Each scalar congruence of coefficient \(b\ne0\) has at most \(\gcd(b,N)\le |b|\) solutions. Thus every fibre has size at most \(N|d|\le C^s N\). Consequently \(N^{-1}\sum_z\|G_z\|_2^2\le C^s\|F\|_2^2\). This argument does not assume that the two terminal columns alone are independent.

**Additional site tests.** In the tied case an extra charge character \(e_N(h\cdot\xi)\) translates each affine condition to \(x_i-x_{r_i}=-b\cdot v_i-h_i\), without changing the fibre count. A general extra multiplier therefore costs the sum of the absolute values of its normalized Fourier coefficients, not merely its supremum. A one-dimensional interval or its complement costs \(O(1+\log N)\): at a nonzero centered frequency \(k\) the geometric sum divided by \(N\) is \(O(1/|k|)\). Pulling this expansion back by any net charge, a linear function of \(\xi\), does not increase the coefficient sum. Products at the at most six active dates cost at most \(O((1+\log N)^6)\). No arbitrary bounded extra assignment mask is asserted for tied endpoints.

## D4. Consequence for the original Heisenberg amplitudes

Take any list of at most \(L\) modular defects per pattern, fixed independently of the long clock. Let \(T_{\rm list}\) sum the corresponding \(B_F U^{-s}\) over the anchored patterns with \(F\) the list indicator. Right multiplication by \(U^{-s}\) preserves the norm. Using (D2), the \(O((1+r)^5)\) shapes, [fixed-insertion sampling](physical_native_cyclic_short_return_removal.md), H1, and \(m=O(N)\), gives
\[
 \left\|m\tau_N(T_{\rm list}U^m)\right\|_w
 \le C^r(1+r)^5\sqrt{\frac{L}{N\log N}} . \tag{D3}
\]
Hence \(L=O(N^{1-\delta})\) for fixed \(0<\delta<1\) permits power-small weighted amplitude deletion for \(r=\lfloor c_\delta\log N\rfloor\) with \(c_\delta>0\) sufficiently small. This covers the **entire** zero-defect mirror contribution and any translated two-dimensional box of radius \(\lfloor N^{1/2-\epsilon}\rfloor\) for fixed \(0<\epsilon<1/2\). For mirror shapes one may also prescribe \(L\) scalar multiples of the primitive direction, since they produce at most \(L\) vector labels.

The same power saving survives the logarithmic multiplier cost when first imposing the centered high-pass site tests of TRACE-738. The combined error follows by the triangle inequality, not by treating interference as monotone under masking. Neither bound evaluates the surviving signed words, controls the unmarked variance or proves an additive replacement of squared energies.
