# Hall–Littlewood projection of the uncharged shell and the grouped CUE reference

**BGS-TRACE-1048.**

Start from the all-rank uncharged specialization of TRACE-1026. This is an exact finite-unitary identity. Its Haar evaluation is only a comparison benchmark. It provides a sharp algebraic obstruction to obtaining cancellation of the true unmarked complement from the unitary degree identity, not a conclusion for the fixed-map form factor.

## 1. One-variable diagonal projection using the unitary determinant reciprocity

Let \(U\) be an arbitrary \(N\)-dimensional unitary with eigenvalues \(\lambda_a\), \(D(u)=\prod_a(1-u\lambda_a)\), and \(D^\dagger(u)=\prod_a(1-u\overline\lambda_a)\). Put \(s=xy\), and \(P_a=(1-s)/[(1-x\lambda_a)(1-y\overline\lambda_a)]\). The uncharged Borel kernel from TRACE-1026 is
\[
 e^z\int_0^1 \mathcal R(t,z;x,y)\,dt,\qquad
 \mathcal R=\prod_a \frac{1+a_-P_a}{1+a_+ P_a},\quad
 a_-=-tz/N,\quad a_+=(1-t)z/N.
\]
Write \(d_\pm=d(a_\pm,s)\) for the branch solving
\[
 d+\frac{s}{d}=1+s+a(1-s),\qquad d(0,s)=1
\]
(the first argument a is zero in the branch condition; equivalently \(d(a,0)=1+a\)). Let \(c=d_-/d_+\), \(T=c^{-1}\), \(v=s/d_+^2\). The variables \(v,T\) here are scalar radial auxiliaries, not the physical Weyl deck or the cycle marker. Directly multiplying each ratio denominator gives
\[
 \mathcal R=c^N\,\frac{D(x/d_-)D^\dagger(y/d_-)}
                         {D(x/d_+)D^\dagger(y/d_+)}.
\]
The diagonal Hall--Littlewood formula below can also be obtained directly by expanding the two determinant ratios in \(x/d_+\) and \(y/d_+\): the auxiliary parameters depend only on \(s=xy\), so the constant-term projection selects equal degrees. The following self-inversive argument explicitly locates why the degree does not reflect \(M\) to \(N-M\). Use the exact self-inversive identity \(D(u)=(-u)^N\det U\,D^\dagger(1/u)\) on the x determinant alone. Its factor cancels the entire external \(c^N\), so
\[
 \mathcal R=\frac{D^\dagger(d_-/x)D^\dagger(y/d_-)}
                  {D^\dagger(d_+/x)D^\dagger(y/d_+)}. \tag{A}
\]
In particular there is no remaining monomial \(x^{\pm N}\) to send a coefficient \(M\) to \(N-M\).

Set \(y=s/x\) and take the native \(x\) constant term in the intermediate annulus \(|s|<|x|<1\), initially at small \(|s|,|z|\) with contours chosen uniformly away from poles. For a bivariate Taylor series this is its diagonal series, so \([x^M y^M]\) becomes \([s^M]\) of this constant term. The outer contour has constant term one, since (A) tends to one as \(x\to\infty\). Between the native and outer contours the poles are \(x_a=d_+\overline\lambda_a\); the inner poles \(s\overline\lambda_a/d_+\) remain inside both. For pairwise distinct \(\lambda_a\) the simple-pole residue of \(\mathcal R\,dx/x\) at \(x_a\) is
\[
 -\frac{D^\dagger(c\lambda_a)\,D^\dagger((v/c)\lambda_a)}
         {\lambda_a(D^\dagger)'(\lambda_a)D^\dagger(v\lambda_a)}.
\]
Subtract these residues from the outer projection. Splitting the factor at label a yields
\[
 {\rm CT}_{x,\mathrm{mid}}\mathcal R
 = 1 +(c-1)c^{N-1}\sum_a
       \prod_{d\ne a}\frac{\lambda_a-T\lambda_d}{\lambda_a-\lambda_d}
       \prod_d\frac{1-Tv\lambda_a\overline\lambda_d}
                    {1-v\lambda_a\overline\lambda_d}. \tag{B}
\]

Define \(Q_M(\lambda;T)\) by the single-row Hall–Littlewood generating series (the definition suffices):
\[
 \sum_{M\ge0}Q_M(\lambda;T)u^M
       =\prod_a\frac{1-Tu\lambda_a}{1-u\lambda_a}
       =\frac{D(Tu)}{D(u)}.
\]
A direct partial fraction over \(u=\lambda_a^{-1}\) gives, for \(M\ge1\),
\[
 Q_M(\lambda;T)
  =(1-T)\sum_a\lambda_a^M
           \prod_{d\ne a}\frac{\lambda_a-T\lambda_d}{\lambda_a-\lambda_d}.
\]
The degree-zero sum of the same products is \((1-T^N)/(1-T)\), by the constant term of that partial fraction (the value at infinity of \(D(Tu)/D(u)\) is \(T^N\)). Insert these into (B), first expanding at independent radial v, then substituting \(v=s/d_+^2\). The new exact factorization is
\[
 \boxed{\quad {\rm CT}_{x,\mathrm{mid}}\mathcal R
      = c^N\sum_{M\ge0} v^M Q_M(\lambda;T)Q_M(\bar\lambda;T).\quad} \tag{C}
\]
There are no poles at repeated actual eigenvalues in (C): the initial proof on the dense set of simple spectra extends coefficientwise by polynomial continuity. The independent small s,z calculation justifies the formal series at every fixed order. The result is not an untruncated Borel inverse claim. For a cycle marker \(\nu\), first take \(\nu\) a positive integer and repeat the eigenvalue list \(\nu\) times in (C), keeping \(a_\pm=\{\ldots\}z/N\) and using correction \(e^{\nu z}\). This represents the exact power \((e^z\mathcal R)^\nu\). At fixed z-degree k both sides are polynomial in \(\nu\) of degree at most k by the logarithm/exponential formula, so the coefficientwise polynomial continuation retains all cycle counts if desired.

## 2. Where the finite-degree plateau actually enters

The ordinary hook generating identity, or its elementary symmetric recurrence, gives for \(M\ge1\)
\[
 Q_M(\lambda;T)
    =(1-T)\sum_{j=0}^{\min(M,N)-1}
          (-T)^j s_{(M-j,1^j)}(U). \tag{D}
\]
Indeed \(D(Tu)/D(u)=(\sum_j(-Tu)^j e_j)(\sum_a h_a u^a)\), and the elementary hook telescoping \(h_a e_j=s_{(a,1^j)}+s_{(a+1,1^{j-1})}\) reorganizes its coefficient. The last hook at \(M\ge N\) is \(\det U\cdot h_{M-N}(U)\), an exact occurrence of the degree N structure. But (D) for an actual unitary requires the full pairwise hook Gram, not just its dimension. For a Haar reference only, character orthogonality collapses that Gram:
\[
 {\mathbb E}_{\rm CUE} Q_M(\lambda;T)Q_M(\bar\lambda;T)
       =(1-T)^2\sum_{j<\min(M,N)}T^{2j}.
\]
Consequently the finite-N all-cycle uncharged *CUE* diagonal Borel kernel, before the final beta integral and k-dependent cutoff, is exactly
\[
 e^z c^N\left[1+(1-T)^2\frac{v\{1-(vT^2)^N\}}
                                  {(1-v)(1-vT^2)}\right]. \tag{E}
\]
The plateau factor is furnished by Haar hook orthogonality, not by the self-inversive identity alone. In the actual fine \(b=40\) grouped clocks \(m=br\), \(r\le7N/(4b)\), so a duration \(M=r-kL\) is below \(0.044N<N/2\): the upper truncation at N in (D) never occurs before original-residue differentiation. In fact low Newton sums of the grouped eigenvalues have independent full real differential for \(M<N/2\), at the \(N\)-th root eigenangle grid: their Jacobian consists of the \(2M\) nonconstant real Fourier rows multiplied by nonzero scalars. Fixing the determinant removes only the constant direction. This gives another precise reason a degree-N identity cannot on its own supply missing grouped short coefficients. Equalities in (C) and (E) can be checked formally on finite examples without any spectral averaging assumption on U.

For positive real s and small positive real z such that both \(d_\pm>\sqrt s\), \(T>1\) and the radial term is a nonnegative square. With \(r_1=\sqrt{s}/d_-\), \(r_0=\sqrt{s}/d_+\) (so \(0<r_0<r_1<1\)), Parseval gives
\[
 \sum_{M\ge0}v^M|Q_M(\lambda;T)|^2
       =\int_{\mathbb T}\left|D(r_1 e^{i\theta})/
                                   D(r_0 e^{i\theta})\right|^2\,d\theta.
\]
For \(r_0,r_1\) in that range the one-eigenvalue quotient has maximum \((1+r_1)/(1+r_0)\), at phase \(\pi\), by differentiating its squared modulus in the phase cosine. Multiplying by \(c^N\) gives the bound
\[
 c^N\le {\rm CT}\,\mathcal R \le
 \left(\frac{(1+\sqrt s)^2+a_-(1-s)}
             {(1+\sqrt s)^2+a_+(1-s)}\right)^N\le1.
\]
Thus this analytic positive-real projection is uniformly bounded. It does not bound its high Taylor coefficients at \(z=0\); the clock extraction uses signed coefficients of a family that need not be bounded on the reflected left half-plane. In particular positivity of (C) for real z is not positivity of the original time coefficient.

## 3. Quantitative obstruction after the exact physical residue reconstruction

Suppose all grouped charged terms are removed and use the exact derivative residue reconstruction of [TRACE-1037](native_fine_block_all_cycle_charge_removal.md). Each degree-k uncharged grouped term at grouped clock r has \(M=r-kL\). From (C), coefficient \([s^M]\) uses only indices \(h\le M\) in the \(v^h\) series. \(Q_h\) is homogeneous of degree h in the eigenvalues, so every grouped Laurent phase vector \({\bf r}\) has total sum zero and positive mass \(\|{\bf r}_+\|_1\le M\), including all repeated eigenlabel collisions. This also follows directly from the P Fourier expansion and requires no fixed-map assumption. The k=1 grouped all-rank baseline has no positive diagonal coefficient, so k≥2.

Passing to \(U^b\) multiplies the phase vector by b. The symmetric \(H_{j,1},H_{j,2}\) second derivatives from the residue transfer multiply that monomial by the exact Laurent factor
\[
 -N^{-2}\left(\sum_a r_a\lambda_a^j\right)
          \left(\sum_d r_d\lambda_d^{-j}\right)
\]
before the external factor 1/2; the \(\cos/\sin\) sum removes all same-sign frequency shifts. Hence its positive physical mass rises by at most j, not \(2j\). Across grouped physical support \(br/N\le7/4\), \(L=.07r+O(1)\), \(b=40\) fixed, \(1\le j<b\), every known reconstructed uncharged phase vector has positive mass at most
\[
       .86\cdot(7/4)N+O_b(1)=1.505N+O_b(1).
\]
The reconstructed grouped rotations are constant. The full physical target has pair harmonics at clock \(D=\lfloor1.6N\rfloor\) with exponents \(\pm D\) on two distinct phase labels and coefficients \(w(D/N)/N^2\), which cannot belong to this range. Fixing the determinant cannot identify these harmonics with smaller ones: on the determinant-one phase torus two exponent vectors differ by a multiple of the all-ones vector only; both vectors have total zero, so that multiple would be zero.

For a genuine quantitative separation beyond a formal nonzero Fourier coefficient, compare the following two ensembles of valid \(N\)-dimensional unitary diagonal spectra, with arbitrary fixed positive \(\epsilon<1/2\). One has independent uniform eigenangles; the other has independent angles with density \(1+2\epsilon\cos(D\theta)\) relative to Haar. Both have exact self-inversive determinant identities samplewise. For any phase monomial of positive mass strictly below D the expectations agree: each nonzero exponent then has magnitude below D, and all nonzero Fourier moments of the second density occur only at \(\pm D\). Therefore the expectations of the **entire known reconstructed uncharged shell** and rotation contributions agree, including all k/c and the odd/residue derivative terms. But for the actual unmarked physical statistic
\[
  \Delta {\mathbb E} V_N
      =(1-1/N)\epsilon^2 w(D/N)\longrightarrow \epsilon^2 w(1.6)>0.
\]
Only the D clock changes, by the product of two independent density Fourier coefficients. Consequently finite-unitary reciprocity and the stated exact additive shell-plus-rotation reconstruction cannot yield a uniform \(o(1)\) additive residual over unitary spectra. This comparison of expectations does not rule out every nonlinear inference from the joint vector of shell values.

This obstruction persists even imposing strong bin sparsity. Both densities are bounded by 2, so the probability that any \(O(N)\) mesh cell of width \(O(1/N)\) has more than \((\log N)^2\) eigenangles is at most \(O(N)(C/(\log N)^2)^{(\log N)^2}\), smaller than every inverse polynomial. An arbitrary arc of width \(1/N\) is contained in at most two such cells; adjust the constant in the cap. The fixed-order Laurent functionals and derivatives have polynomial sup bounds (expand finitely many determinant degrees or cycles and bounded-support clocks), so conditioning to the high-probability bin cap changes their expectations by \(o(1)\). The exact physical residue reweighting error itself is \(o(1)\) on this cap by positive Fejér and the \(O(1/N)\) weight shift. One can impose any fixed determinant by a common phase rotation, preserving these balanced phase functionals and the bin cap. These are comparison spectra, not the literal map: the conclusion is specifically that unitarity, rank degree, and coarse counting alone leave a leading actual spectral obstruction. A native estimate of the high unmarked trace energy or the actual hook Gram remains indispensable. No repository edits.

The same comparison gap can be made arbitrarily close to \(w(1.6)\), with almost surely simple phases: take each angle independently as \(2\pi(K+X_N)/D\), where \(K\) is uniform on the \(D\) residues and \(X_N\) uniform on \([-1/\log N,1/\log N]\). Its nonzero Fourier moments vanish unless the index is a multiple of \(D\), and its first such moment has modulus tending to one. Each arc of length \(O(1/N)\) meets only \(O(1)\) of the \(D\) tiny disjoint intervals, hence has mass \(O(1/N)\), so the same superpolynomial bin-count conditioning applies despite the larger density on a tiny interval. This optional comparison still does not preserve the actual native map.


## 4. Correct grouped CUE reference and exact residue derivative benchmark

If the original comparison \(U\) is Haar CUE, \(V=U^b\) is **not** Haar CUE at rank N. The correct untwisted grouped counterpart of (E) is
\[
 e^z c^N \prod_{a=0}^{b-1}
 \left[1+(1-T)^2
 \frac{v\{1-(vT^2)^{N_a}\}}{(1-v)(1-vT^2)}\right],\qquad
 N_a=\#\{0\le i<N:i\equiv a\bmod b\}. \tag{F}
\]
To see this directly, expand the two Vandermonde determinants in Haar eigenangle integration: the expectation of \(\prod_i F(\lambda_i^b)\) is the Toeplitz determinant with Fourier entries \(\widehat{F(\cdot^b)}(i-j)\). Entries vanish unless \(i=j\bmod b\), so the determinant is the product over residues of the rank-\(N_a\) determinants for F. This identifies the grouped spectrum law for symmetric tests with the union of independent block Haar laws. For the HL generating series over the union, the coefficient \(Q_M\) is the convolution of the block coefficients. Independent rotation of each block forces the two degrees in that block equal in the product of two \(Q_M\)'s; apply the rank-\(N_a\) hook orthogonality identity and then sum the radial variable. This gives (F). It locates the Haar reference plateau at effective group ranks \(N_a\approx N/b\), not at the grouped unitary dimension N. Nothing similar follows for the actual fixed map from degree N alone.

For the physical residue derivative comparator there is also a finite exact Toeplitz formula (without assuming the twisted grouped law stays block independent). Fix the scalar ratio
\[
  F(\zeta)=\frac{1+a_-P(\zeta)}{1+a_+P(\zeta)},\qquad
  P(\zeta)=(1-xy)[(1-x\zeta)(1-y\bar\zeta)]^{-1}
\]
on the circle, and let \(\mathcal D F(\zeta)\) be its angular derivative. Write \(T_N(\cdot)\) for the \(N\)-dimensional Toeplitz matrix in original angle \(\theta\), and set
\[
 A=T_N(F(e^{ib\theta})),\quad
 X_\pm=T_N(e^{\pm ij\theta}\mathcal D F(e^{ib\theta})),\quad
 Y=T_N(\mathcal D^2 F(e^{ib\theta})).
\]
Under \(\zeta=e^{ib\theta+i\epsilon h_j(\theta)}\), where \(h_j=\cos(j\theta)\) or \(\sin(j\theta)\), the two first derivatives of A are \((X_++X_-)/2\) and \((X_+-X_-)/(2i)\); the sum of second derivatives is Y. The matrices \(X_\pm\) are off-diagonal in the residue blocks for \(1\le j<b\), whereas A is block diagonal, so \(\operatorname{Tr}(A^{-1}X_\pm)=0\), also for \(j=b/2\). Jacobi's determinant differentiation and cyclicity therefore give the exact sum of the two second \(\epsilon\)-derivatives of the Haar multiplicative average:
\[
  \det A\left[\operatorname{Tr}(A^{-1}Y)
        -\operatorname{Tr}(A^{-1}X_+A^{-1}X_-)\right]. \tag{G}
\]
The root parameter \(s_{\rm twist}=N\epsilon\) contributes \(N^{-2}\), and coefficient extraction, the scalar correction \(e^z\), and the half-sum are then exactly those of the native residue identity. Formal inverses are valid because the Borel constant matrix is the identity. Formula (G) is a precise benchmark for residue derivative terms, not an actual-map replacement and not a sign assertion.
