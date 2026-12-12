# A uniform singular gap for the literal nonlinear Weyl transition

Registry: **BGS-TRACE-659**. Independently checked internally; no external refereeing.

12 December 2026. Scoped project proof. Notation as in **raw_synchronized_analytic** (R) and OT §§2,5,10 cited there. The transition uses the actual one-step physical operator at the original zero character and fixed nonzero coupling. The fourth-moment corollary uses auxiliary independent full Weyl marks; it is **not** an asymptotic for the unmarked trace.

## G1. Statements

Put \(G_N=(\mathbb Z/N)^2\) for odd N, taking the centered representatives. On matrices use normalized Hilbert–Schmidt norm, \({\rm tr}={\rm Tr}/N\), and the orthonormal physical Weyls \(W_k\) of R. Thus \(W_k W_l=e([k,l]/(2N)) W_{k+l}\), where \([k,l]=k_p l_q-k_q l_p=k^t J l\), \(J(k_q,k_p)=(-k_p,k_q)\) and \(e(u)=e^{2\pi i u}\); reduction modulo N can cost unit scalars. Write
\[
  {\cal P}_{r,s}=\big|{\rm tr}(W_r^* U_N W_s U_N^*)\big|^2 .
\]
It is bistochastic, isolated at \(r=s=0\). There are \(c>0,N_0<\infty\) **independent of N** such that
\[
 \boxed{\quad \|{\cal P}f\|_2\le(1-c)\|f\|_2\quad
    (N\ge N_0,\ f(0)=0,\ \textstyle\sum_r f(r)=0).\quad}                 \tag{G1}
\]
This is a one-step **singular** gap. No primality, clock or time averaging, variable boundary or N-dependent coupling is required. It vanishes in the bare model: the bare cat gives an exact permutation. The proof needs the tiny but fixed nonzero nonlinearity; no useful numerical size of c or onset is claimed.

In particular the mass of all closed squared-modulus chord histories is \(2+O(N^2(1-c)^m)\) at any clock \(m\ge1\). Equivalently for iid uniform \(n_0,\ldots,n_{m-1}\in G_N\),
\[
 \mathbb E\left|{\rm Tr}\prod_{j=m-1}^0 U_N W_{n_j}\right|^4
       = {\rm Tr}({\cal P}^m)=2+O(N^2(1-c)^m).                              \tag{G2}
\]
The second moment is exactly 1. The average second tensor conjugation channel of this word differs from the Haar channel in Hilbert–Schmidt induced operator norm by at most \((1-c)^{m-1}\). Thus in particular (G2) has exponentially small error in the true Heisenberg band. Products of unequal one-step matrices with the same gap work too. These are transition and marked laws, not claims of a deterministic Floquet spacing limit.

Indeed on two matrix factors a full common Weyl twirl is orthogonal projection onto \(\operatorname{span}\{W_s\otimes W_s^*\}\) by character orthogonality. The compression of \({\rm Ad}(U_N)^{\otimes2}\) in this orthonormal basis is exactly \({\cal P}\). The two exceptional directions are \(I\otimes I\) and the swap, since \(\sum_s W_s\otimes W_s^*=N\,{\rm Swap}\) by matrix-unit completeness. These are precisely the two invariants for simultaneous unitary conjugation: commuting with all diagonal phases and permutations gives scalars on the repeated tensors and a common linear combination of identity and interchange on all distinct ordered pairs, and a two-coordinate rotation identifies the first scalar with the sum of the latter coefficients. The Haar integral is the orthogonal projection onto this space. Take the average product of the channels and trace it, cycling the projection for the trace, to get (G2). One-copy twirling leaves only the identity.

## G2. The defect and virtual echoes

The metaplectic right factor permutes the chord basis up to phases. It suffices to prove (G1) for \(P_{r,s}=|Q_{r,s}|^2\), \(Q={\rm Ad}(K)\), \(K=\exp(i\tau N {\rm Op}(g))\), where \({\rm Op}(e(k\cdot z))=W_k\), \(\tau=10^{-80}\), and
\[
 g(q,p)=\cos(14\pi q)+r(q)/10+r(q)\sin(2\pi q)/100-1/10
       +r(q+1/2)\cos(2\pi p-\alpha_0)/100,
 \qquad r(q)=(1-\cos(14\pi q))(1+\cos(2\pi q)).
\]
The half-period in the last term is required. The finite Fourier support has \(|k|_1\le10,\ \sum|g_k|<2\). Write \(|\cdot|\) for sup length of a shortest representative unless otherwise indicated. Throughout, constants may depend on the fixed kick, not N.

On chord functions write \(D_f=\operatorname{diag} f\), \(D_n^0={\rm Ad}(W_n)=\operatorname{diag}_s e([n,s]/N)\), \(A_n=Q D_n^0 Q^*\). For real f, put \(\widetilde f=P^t f\). With unnormalized Hilbert–Schmidt norm on operators on chord functions,
\[
 E=\|D_f Q-QD_{\widetilde f}\|_{\rm HS}^2
     =\sum_{r,s}P_{r,s}|f(r)-\widetilde f(s)|^2
     =\|f\|_2^2-\|P^t f\|_2^2,\qquad
 \|[D_f,A_n]\|_{\rm HS}^2\le4E.                                 \tag{G3}
\]
The last bound follows by putting \(Z=D_fQ-QD_{\widetilde f}\), and writing the commutator as \(ZD_n^0Q^*-QD_n^0 Z^*\). The value f(0) is irrelevant in E and in this commutator. We may set it equal to \(f(e_1)\) throughout the estimates. Real and imaginary parts suffice for complex f.

A sharpened form will be useful. For shells \(B_j=\{r:2^j\le |r|<2^{j+1}\}\), let \(\Pi_j\) be the corresponding projections. For **any** choices \(n_j\),
\[
       \sum_j\|[D_f,A_{n_j}]\Pi_j\|_{\rm HS}^2\le C E.             \tag{G4}
\]
To prove it, \(\sum_j\|Z^*\Pi_j\|_{\rm HS}^2\le E\). In \(D_{n_j}^0 Q^*\Pi_j\) the range lies in shells \(j-1,j,j+1\) up to operator-norm error \(C e^{-c_1 2^j}\). Indeed the kick generator has nonzero shifts k of size \(\le10\) and coefficients bounded by \(C\tau |g_k|\,|s|\) at frequency s, \(C=100\) sufficing by the Weyl sine identity. Any path of length \(l<2^j/20\) stays within the indicated shells. In the other terms \(|s|\le50l\) throughout by the triangle inequality; a fixed path of shifts is a weighted permutation, hence summing operator norms using \(l!\ge(l/e)^l\) gives a tail \(\le\sum_{l\ge2^j/20}(10^5\tau)^l\). The same holds in reverse. Bounded shell overlap now gives (G4) by projecting Z on its right onto the indicated shells and using the square-summable errors.

Put \(K_c=\exp(i\tau N {\rm Op}(g(\cdot+c)))\). The key exact column identity is
\[
      A_n W_r=e([n,r]/N) Y_{a,b} W_r,\qquad
 Y_{a,b}=K_0 K_a^{-1}K_{a+b}K_b^{-1},\qquad
         a=-Jn/N,\ b=-Jr/N .                                     \tag{G5}
\]
Indeed \(K W_n K^{-1}=K_0 K_a^{-1}W_n\); conjugate \(W_r\) and translate the remaining factors. This replaces squared matrix coefficients of a highly oscillatory kick by a four-step difference with two independent displacement parameters.

## G3. Uniform real-phase expansion for the echo

Here and below \(\Delta_{a,b}g=g-g(\cdot+a)+g(\cdot+a+b)-g(\cdot+b)\). There are smooth real S and smooth complex \(B_0,B_1\) of \((z,a,b)\in(\mathbb T^2)^3\), independent of N, such that
\[
 \begin{split}
  Y_{a,b}&={\rm Op}\!\left(e^{iN S(z,a,b)}(B_0(z,a,b)+N^{-1}B_1(z,a,b))\right)
                   +O_{2,{\rm av}}(N^{-2}),\\
  S&=\tau\Delta_{a,b}g+R,\quad
  S(z,0,b)=S(z,a,0)=0,\qquad
  \|R\|_{C^4}\le10^{40}\tau^2,\quad
  \|B_0-1\|_\infty\le10^{40}\tau^2.                             \tag{G6}
 \end{split}
\]
Norms \(C^k\) take the maximum of coordinate partials. The error refers to normalized matrix Hilbert–Schmidt norm. In particular \(|R|\le4\cdot10^{40}\tau^2 |a||b|\) and likewise for two z derivatives, by the exact vanishings. To keep the derivation independent of long-time semiclassical expansions, we give details.

Act successively on the left for four intervals of length \(\tau\) with generators \(iN\sigma {\rm Op}(g(\cdot+c))\), \((\sigma,c)=(-1,b),(1,a+b),(-1,a),(1,0)\). In Weyl symbols the evolution is exactly
\[
  \partial_t u(z)=iN\sigma\sum_k g_k e(k\cdot(z+c))u(z+w_k/N),
                   \qquad w_k=-Jk/2 ,
\]
in the sense that applying Op intertwines this equation with matrix evolution. This is just the Weyl law, including all aliases. Substituting \(u=e^{iN S} B\) gives the eikonal equation
\[
    \partial_t S=h_c(z,\nabla S),\qquad
    h_c(z,p)=\sigma g(z+c+Jp/(4\pi)),\quad S_{\rm init}=0 ,
\]
where \(p\cdot w_k=k\cdot Jp/2\). All four intervals use the previous final value. There is a real smooth solution: solve \(\dot z=-\partial_p h_c,\ \dot p=\partial_z h_c,\ \dot u_0=h_c-p\cdot \partial_p h_c\) with initial \((z_0,0,0)\), invert the initial-point map at time t and take \(S=u_0\). Direct differentiation gives \(d_{z_0}u_0=p\cdot d_{z_0}z\) (initially zero, and the derivatives in t coincide); thus this indeed solves the equation.

For explicit margins, start with \(|\Im z_0|,|\Im a|,|\Im b|<.002\) and restrict to \(|z-z_0|,|p|<.001\). On this domain the displaced argument of g has imaginary part \(<.008\), so g and its first two derivatives have bounds \(4\cdot70^k,\ k=0,1,2\), by the Fourier support. The velocity components are \(<10^3\), hence displacements \(<10^4\tau\). Cauchy on \(|\Im z_0|<.0015\) bounds the Jacobian norm of \(z-z_0\) by \(10^9\tau\). The torus lift is inverted by contraction on balls of radius \(2\cdot10^4\tau\) over \(|\Im z|<.001\), with analytic dependence also on a,b. On this smaller common strip, integrating the Hamiltonian along the path, replacing its z by the terminal z and p by 0, incurs \(\le10^{11}\tau^2\). Hence Cauchy of orders \(\le4\) on radius .0005 gives the stated \(C^4\) bound for R. When \(a=0\) or \(b=0\), the consecutive Hamiltonian flows undo each other in inverse pairs, including the action variable. This proves the vanishings independently of any asymptotic matrix identity.

For the amplitude expand
\[
 e^{iN(S(z+w_k/N)-S(z))}
   =e^{i w_k\cdot\nabla S}
       \left(1+\tfrac{i}{2N}D^2 S[w_k,w_k]+O(N^{-2})\right)
\]
and continue through order \(N^{-2}\) with \(O(N^{-3})\) remainder in every fixed derivative on the real torus. Taylor-expand the shifted amplitude as well. The order-one transport is
\[
 {\cal L}B=i\sigma\sum_k g_k e(k\cdot(z+c))e^{i w_k\cdot\nabla S}
       \left(w_k\cdot\nabla B+\tfrac i2 D^2 S[w_k,w_k]B\right).
\]
It has real smooth transport field by pairing k and \(-k\). Solve \(\partial_t B_0={\cal L}B_0\) starting at 1, and \(\partial_t B_1={\cal L}B_1+{\cal L}_1 B_0\) starting at 0, where \({\cal L}_1\) is precisely the coefficient of \(N^{-1}\) from this Taylor expansion after multiplication by \(iN\sigma\). The equations have smooth solutions with all fixed derivatives uniformly bounded by integration on the smooth characteristics. At every intermediate time \(\|D^2 S\|_\infty\le10^{12}\tau\) by the same action bounds and Cauchy; the zeroth-order transport coefficient is \(<10^{15}\tau\), giving the bound on \(B_0-1\).

The residual is \(e^{iN S}\) times \(O(N^{-2})\) with bounded fixed-order scaled derivatives. Indeed after removing the exponential all its fixed derivatives are \(O(N^{-2})\). For any periodic b', grouping Fourier coefficients by residue and using Cauchy–Schwarz with weights gives
\[
 \|{\rm Op}(b')\|_{2,{\rm av}}^2
       \le C \sum_{k\in\mathbb Z^2}(1+|k|/N)^4|\widehat b'(k)|^2 .
\]
Thus the matrix residual is \(O(N^{-2})\) by Parseval with two scaled derivatives. Duhamel with the exact unitary left evolution proves (G6). Also \(\|\nabla S\|_\infty<.001\); for every \(|d|\le N/3\), the coefficient of \(W_d\) in its main term is the ordinary dth Fourier integral up to \(O_A(N^{-A})\) for every fixed A, by nonstationary integration by parts on each nonzero alias. The same is true after multiplying the main symbol by any fixed smooth cutoff of z. We will use the weaker uniform \(O(N^{-2})\) coefficient error.

## G4. Microscopic gradients at no logarithmic loss

Write \(e_1=(1,0),e_2=(0,1)\), \(D=\{e_1,e_2,e_1+e_2\}\). Each \(|g_k|\ge1/400\) on D by the symbol above (the sine term only adds imaginary part to the real q coefficient). On \(B_j\) choose \(a=(v,v)\) with \(v=N^{-1}\max(1,\lfloor N/(8\cdot2^j)\rfloor)\), a permitted displacement in (G5). Thus \(0<v\le1/8,\ 1/16\le Nv |b|\le1\). For \(r\in B_j\), call \(k\in D\) usable if \(\|k\cdot b\|_{\mathbb R/\mathbb Z}\ge |b|/4\). A usable k gives
\[
          |(A_{n_j})_{r\pm k,r}|\ge 10^{-4}\tau                  \tag{G7}
\]
for all sufficiently large N. In fact the linear term in \(e^{iN S}\) coming from \(\tau\Delta_{a,b}g\) has kth coefficient of modulus at least \(N\tau(1/400)\,4v\cdot |b|\). The same holds for \(-k\). Here \(|1-e(u)|\ge4\|u\|_{\mathbb R/\mathbb Z}\). Taylor gives total coefficient error \(\le10^{42}\tau^2+O(1/N)\) by (G6), since \(N|\Delta_{a,b}g|\le10^5\) by the Fourier bounds. Passing from \(Y_{a,b}\) to the column in (G5) costs only unit phases. This proves (G7).

Consequently with \(f(0)=f(e_1)\),
\[
        \sum_{r\in G_N}\sum_{k=e_1,e_2}|f(r+k)-f(r)|^2
                                 \le C E.                        \tag{G8}
\]
Indeed (G4) and (G7) control all usable edges. For \(|r|\ge10\), if one coordinate direction is not usable, the other has projection of modulus \(|b|\), and the sum direction has distance at least \(3|b|/4\) by the circle triangle inequality. Take the sum direction then the negative of the other coordinate direction to make the desired step. The second edge is still usable after the shift since its projection decreases by at most \(1/N\) and the norm increases by at most \(1/N\). This detour has bounded multiplicity. For the fixed small box \(0<|r|\le12\), connect every vertex to \((1,1)\) by the following rule: while the maximum exceeds 1, if the smaller absolute coordinate is below half the larger, increase it to the larger (using either sign at zero). Then reduce the larger by one while keeping the other fixed, and reduce the second by one. Both last steps are usable since after the first reduction the fixed coordinate for the next is at least half the unreduced one. Iterate and at size 1 connect to \((1,1)\) by axial steps holding the other coordinate nonzero. All these paths stay in the fixed box. This also pays edges to zero by the chosen extension. This proves (G8).

## G5. Why a spatial cutoff is now legitimate

Let \(\chi\) be any fixed smooth function of the symbol variable z. To implement **ordinary** multiplication of the echo symbol, reduce the column at r to the function of d given by its coefficient at \(W_{r+d}\), after undoing the unit scalar from multiplication \(W_dW_r\), and undo also \(e([n,r]/N)\) in (G5). Call this array \(c_{n,r}(d)\); for \(A_n\) it consists exactly of the ordinary centered Weyl coefficients of \(Y_{a,b}\). Use the cyclic convolution
\[
            c^\chi_{n,r}(d)=\sum_{k\in\mathbb Z^2}\widehat\chi(k)
                                          c_{n,r}(d-k)
\]
with d reduced in \(G_N\); no actual quantization of \(\chi\) is required. Then
\[
 \sum_{r,d}|f(r+d)-f(r)|^2 |c^\chi_{n,r}(d)|^2
                           \le C_\chi E \qquad\text{for every }n. \tag{G9}
\]
In fact for each k split the f difference at \(r+d-k\). The first contribution has \(\ell^2\) norm at most \(2\sqrt E\) by (G3). The second has squared norm \(\sum_s|f(s+k)-f(s)|^2\), since for fixed \(s=r+d-k\) the squares \(|c_{n,r}(d-k)|^2\) sum to 1 over r by unitarity. This is \(\le C |k|_1^2 E\) by (G8) and telescoping. Sum the norms by the rapidly decreasing Fourier coefficients. In particular the cutoff cost is independent of n and N.

For \(|d|\le N/8\), (G6) and its nonstationary alias bound imply
\[
    c^\chi_{n,r}(d)
       =\int_{\mathbb T^2}\chi(z)(B_0+N^{-1}B_1)(z,a,b)
                \exp(iN S(z,a,b))\, e(-d\cdot z)\,dz +O_\chi(N^{-2}).
                                                               \tag{G10}
\]
Indeed on the convolution terms \(|k|\le N/8\) no seam is involved and the unsmoothed d-k coefficients are as stated after (G6). The tail in k is smaller than any fixed inverse power by the bounded coefficient norms. This explains the use of **ordinary** cutoff after the gauge change: no claim that operator multiplication preserves the cutoff formula is needed.

## G6. A quantitative mixed Hessian witness for every chord

For each \(b\ne0\) there is z with
\[
       |\det(D^2 g(z+b)-D^2 g(z))|\ge 10^{-8}|b|^2 .             \tag{G11}
\]
Here is a finite check. In the polynomial \(g(z+b)-g(z)\), the coefficients at \((k,1)\) are \(c_k=g_{(k,1)}(e(k b_q+b_p)-1)\), with
\(k=0,\pm1,\pm6,\pm7,\pm8\) and respective moduli of the original g coefficients \(1/200,1/400,1/800,1/400,1/800\). There is no higher p harmonic. The \((l,2)\) coefficient of the Hessian determinant is
\[
      (2\pi)^4 \sum_{j<k,\ j+k=l} (k-j)^2 c_j c_k ,
\]
by expanding the two-by-two determinant. Let \(w_j=\|j b_q+b_p\|_{\mathbb R/\mathbb Z}\), \(u=10^{-3}|b|\). If at least two of \(w_6,w_7,w_8\) are at least u, take their sum-frequency \(l=13,14\) or 15. Only that nontrivial pair contributes. Its modulus is at least \((2\pi)^4(4u/800)^2>10^{-8}|b|^2\).

Otherwise two are \(<u\); they cannot be adjacent, since this would force \(|b_q|<2u,\ |b_p|<17u\). Thus \(w_6,w_8<u\). Then \(\|2b_q\|_{\mathbb R/\mathbb Z}<2u,\ |b_p|<7u,\ |b_q|=|b|\), hence \(w_7\ge |b|-u,\ w_1\ge|b|-7u\). At \(l=8\) the pair \(1,7\) now dominates \(0,8\): before \((2\pi)^4\) its modulus is at least \(36\cdot16(|b|-u)(|b|-7u)/400^2\), versus at most \(64(2\pi)^2 7u^2/(200\cdot800)\). This proves (G11), including seam directions.

Write \(b=\rho v,\ \rho=|b|,\ |v|=1,\ 0<\rho\le1/2\), using any centered lift. Put
\[
          \psi(z,a;b)=\frac{S(z,a,b)}{\tau\rho}.
\]
As a function of \((\rho,v)\) this extends smoothly through \(\rho=0\) by \(S(z,a,0)=0\). In particular all derivatives needed below are uniformly bounded. At \(a=0\), \(\psi=0\) and
\[
 D_zD_a\psi(z,0;b)
    = \rho^{-1}\big(D^2g(z+b)-D^2g(z)\big)+O(2\cdot10^{40}\tau).
\]
This uses a b derivative of R from (G6). The first matrix has entries bounded by \(10^7\) by the Fourier support. Thus (G11) gives a point where the mixed matrix has absolute determinant \(>10^{-9}\), uniformly also in the limiting directions by compactness.

Choose finitely many parameter patches covering the compact set \(0\le\rho\le1/2,\ |v|=1\), and for each an ordinary nonzero smooth cutoff \(\chi\) in a small convex coordinate ball in z and a smooth nonnegative cutoff \(w\le1\) in a small convex ball about \(a=0\), positive there. The mixed matrix on the product of these supports is as close as needed to one fixed invertible matrix, with uniform bounds per patch, by shrinking the balls and parameter neighborhoods. In particular for all z,z' in the support ball,
\[
 |\nabla_a(\psi(z,a;b)-\psi(z',a;b))|\ge c_2 |z-z'|,              \tag{G12}
\]
and the map \(a\mapsto\nabla_z\psi(z,a;b)\) there is one-to-one with bounded inverse derivative. Its image on a smaller a-ball where w is bounded below contains a fixed ball about 0, since \(\nabla_z\psi(z,0;b)=0\); this follows also by the contraction mapping theorem about the fixed matrix. The same finite family and positive constants suffice for all N and r.

## G7. The macroscopic jump bound after localization

There are \(c_3,c_4>0\) and a fixed \(R_0\) such that for every \(R_0\le |r|\le N/2\), with one of the finitely many \(\chi\) selected by its patch,
\[
 \boxed{\displaystyle
     \frac1{N^2}\sum_{n\in G_N}|c^\chi_{n,r}(d)|^2
           \ge c_3 |r|^{-2}\qquad (|d|\le c_4 |r|).}            \tag{G13}
\]
This is a comparison for the **virtual echoes**, not a pointwise bound on the original unistochastic matrix.

Put \(L=N\tau\rho=\tau |r|\). Denote the integral in (G10) by \(I(a)\), at the given r,d. First average \(|I|^2\) against w. With \(L\to\infty\), uniformly in the compact parameters and in \(\eta=2\pi d/L\) near zero,
\[
 \begin{split}
 L^2\!\int w(a)|I(a)|^2\,da
  &=(2\pi)^2\!\int |\chi(z)|^2
     \frac{w(a_*)|B_0(z,a_*,b)|^2}
          {|\det D_a\nabla_z\psi(z,a_*;b)|}\,dz+o(1),\\
 &\hspace{25mm}\nabla_z\psi(z,a_*;b)=\eta.                     \tag{G14}
 \end{split}
\]
Indeed square and take \(z'=z-u/L\) in the second copy. The phases become \(L(\psi(z,a;b)-\psi(z-u/L,a;b))-\eta\cdot u\). By (G12), integrating first in a gives a uniform \(C_M(1+|u|)^{-M}\) bound for every M using the gradient integration-by-parts operator. All positive a derivatives of the phase difference before multiplication by L are \(O_M(|u|/L)\) on the two supports by the mean-value theorem. For u bounded replace the first phase by \(\nabla_z\psi(z,a;b)\cdot u\) and the smooth amplitudes by the corresponding product at z, with error \(o(1)\) uniformly. The tail bound permits passage to the limit. Change variables \(a\mapsto \nabla_z\psi(z,a;b)\) and use ordinary Fourier inversion in u to obtain (G14). By (G6) and the patch properties, the displayed main term has a positive uniform lower bound for \(|\eta|\) small enough.

Replacing the a integral by the grid of \(a=-Jn/N\) costs \(O_M(N^{-M})\) before the \(L^2\) multiplication. To see this, in the squared integral apply Poisson summation on the a torus (equivalently, sum the Fourier coefficients at multiples of N). The additional phase for nonzero alias l is \(-2\pi N l\cdot a\), whereas the original gradient is \(N\) times a difference of two \(\nabla_a S\)'s of size \(<.001\) by (G6) and the g bounds. Nonstationary integration by parts on this compact support gives \(O_M((N|l|)^{-M})\) per alias; sum with \(M>2\). Since \(0\le w\le1\), dropping w on the grid preserves the lower bound. Finally the \(O_\chi(N^{-2})\) error in (G10) is \(o(L^{-1})\) in the grid's normalized \(\ell^2\) norm, since \(L\le N\). With \(c_4\) sufficiently small (in particular \(c_4\le1/8\)), take \(R_0\) sufficiently large to guarantee the positive lower bound. This proves (G13).

## G8. Uniform Poincaré inequality and conclusion

Average (G9) over n and sum over the finite patches. By (G13),
\[
   \sum_{|r|\ge R_0}|r|^{-2}
       \sum_{|d|\le c_4|r|}|f(r+d)-f(r)|^2\le C E.             \tag{G15}
\]
We spell out the final elementary comparison to avoid a logarithmic loss. Use integer square shells \(S_j=\{2^j\le|r|<2^{j+1}\}\) for \(j\ge j_0\), with \(2^{j_0}\ge R_0\) fixed sufficiently large. Merge the last possibly incomplete shell with the preceding shell. For large N these shells have sizes comparable to \(4^j\) and each consecutive union \(S_j\cup S_{j+1}\) lies in a square ring \(R\le|r|<U\) with \(R=2^j,\ 2R\le U\le8R\); take U to be the actual outer endpoint, so the union equals that ring. Single shells have the same properties.

For every such ring T,
\[
 \sum_{r\in T}|f(r)-\langle f\rangle_T|^2
 \le C\sum_{r\in T}|r|^{-2}
                 \sum_{|d|\le c_4 |r|}|f(r+d)-f(r)|^2 .        \tag{G16}
\]
Indeed tile the ring by a bounded number of rectangular lattice cells with side lengths between \(c'R\) and \(3c'R\) for fixed \(c'\ll c_4\). Cut each coordinate line into the central band \([-R+1,R-1]\) and the two outer bands, subdividing each almost evenly into integer intervals of those lengths; omit the central square. All cells have size \(\asymp R^2\) and their edge-adjacency graph is connected with bounded diameter. Within a cell and between any adjacent cells **all** pairs are charged on the right. The usual variance identity controls within-cell differences by their squared-pair sums divided by twice the cell size. Jensen bounds \(R^2\) times each squared adjacent-cell mean difference by the corresponding pair sum times \(C/R^2\). Telescoping over the bounded graph proves (G16). No wrap edges are necessary.

Writing \(\mu_j=\langle f\rangle_{S_j}\), sum (G16) over single shells and consecutive unions. Bounded overlap and (G15) control all within-shell variances and
\(\sum_{j<J}4^j|\mu_j-\mu_{j+1}|^2\le C E\) for outermost index J. But \(2^j|\mu_j-\mu_J|\le\sum_{l=j}^{J-1}2^{j-l}(2^l|\mu_l-\mu_{l+1}|)\); the geometric kernel has bounded \(\ell^1\) norm. Hence \(\sum_j4^j|\mu_j-\mu_J|^2\le C E\). The finite inner box is attached to the first shell with (G8) along finitely many paths, at fixed cost. Consequently
\[
        \sum_{r\ne0}|f(r)-\langle f\rangle_{G_N\setminus\{0\}}|^2
              \le\sum_{r\ne0}|f(r)-\mu_J|^2\le C E .
\]
By (G3) this proves the singular gap for \(P^t\) off constants and zero. The same gap holds for P there by adjunction, and hence (G1) holds. In particular no estimate on the phases of the unsquared transition entries at logarithmic or Heisenberg clocks was assumed.

**Generality.** The argument uses a finite real kick, small nonzero fixed coupling, nonzero Fourier coefficients on a unimodular pair and its sum (after a fixed lattice change), and a nonsingular point of \(D^2g(z+b)-D^2 g(z)\) for each nonzero b as well as of its directional derivative in every limiting direction. For any such finite trigonometric polynomial compactness gives the quantitative witness; taking the fixed nonzero coupling sufficiently small gives the same proof with constants depending on it and the symbol. A lattice change can equivalently be made by relabeling the finite Weyls by a fixed determinant-one integer matrix, using the corresponding phases, or by applying the argument in the changed integral coordinates from the start. The metaplectic permutation on the right may be arbitrary (including the identity). This does not assert a gap uniform as the coupling tends to zero.

## G9. No residual finite-size exceptions except N=7

For the literal map (G1) in fact holds with a possibly smaller uniform constant **for every odd \(N\ge3,\ N\ne7\)**. This finite extension uses the Lindemann–Weierstrass evaluation lemma OT §11, already admitted there. For a fixed N consider \(Q(z)={\rm Ad}(\exp(i z N A_N))\), using inverse for the right factor and evaluating at real \(z=\tau\). Every entry in the Weyl basis is an exponential polynomial with algebraic coefficients and algebraic frequencies, by the spectral projectors of \(A_N\). Hence nonvanishing at zero **or of a derivative there** implies nonvanishing at every nonzero algebraic coupling.

In particular every diagonal survives. For \(k=e_1,e_2\), the aliased kick coefficient has modulus at least \(1/400\) for every odd \(N\ge3\) except 7. Indeed on the modular basis the unshifted \(r(q)\) in OT (2.3) has coefficients \(r_0=1,\ r_{\pm1}=1/2,\ r_{\pm7}=-1/2,\ r_{\pm6}=r_{\pm8}=-1/4\). Its sums at residues 0,1 are respectively \((1/2,-1/4)\) at 3, \((1,1/4)\) at 5 and 9, and \((1,1/2)\) for odd \(N\ge11\). The \(e_2\) modulus is the first divided by 200. At \(e_1\) the real part is the second divided by 10, plus \(1/2\) for each of \(\pm7\) reducing to 1; the sine term is imaginary. Conversion to the physical basis preserves moduli. Thus if the coordinate transverse to k in r is nonzero, the derivative at zero of \(Q_{r+k,r}\) has modulus \(2N|\widehat g_{k,{\rm alias}}||\sin(\pi[k,r]/N)|>0\). Every such edge survives. They connect all nonzero vertices: move either coordinate while the other is nonzero, through \((1,1)\). Thus equality in (G3) forces f constant there. This proves a positive gap in each fixed allowed dimension; take the minimum over the finitely many dimensions below \(N_0\). At \(N=7\), \(r\) aliases to zero, the remaining kick is scalar, and P for the full map is a permutation. This is the only exception in odd dimensions \(\ge3\).

A direct quantitative check at physical sizes avoids transcendence. For \(N\tau\le10^{-7}\), on a column r the first commutator has norm at most \(130\tau |r|\), since \(2\pi\sum_k |g_k||k|_1<130\). The full generator norm is at most \(4N\tau\); the exponential-series tail after the linear term on this column is \(\le520 N\tau^2|r|\), using \(\sum_{l\ge2}x^{l-1}/l!\le x\) for \(x\le1\). For an axial edge with transverse coordinate at least \(|r|/4\), the linear term has modulus at least \(\tau |r|/400\). Thus
\[
     |Q_{r+k,r}|\ge \tau |r|/500,\qquad |Q_{r,r}|\ge1/2 .
\]
The same holds with negative axial steps. The corresponding column variance in (G3) is half the sum over ordered pairs of its probabilities times the squared f difference, so it charges each such axial difference with at least \(\tau^2 |r|^2/10^6\).

For clarity these weighted axial edges alone give \(E\ge c_5\tau^2\|f-\mathrm{mean}\|_2^2\) in this finite-size regime with an absolute positive constant, without a factor \(N^{-2}\). For each ring of (G16) use the following overlapping-box comparison. On a single slab \(A\le |r|<B\) with \(B\le2A,\ B-A\asymp A\), use the four corner rectangles with both absolute coordinates in \([A,B)\), one per sign pair. All their horizontal and vertical edges are charged. Opposite corners in each half-plane are joined by the intervening strip, whose long-axis edges are charged throughout. Explicitly, first compare every point of a vertical strip \(A\le|x|<B,\ |y|<B\) to its vertical column mean with total squared cost \(\le C A^2\) times its vertical edge sum by telescoping. Compare each column mean to the mean on the same column in the positive-y corner by Jensen, at that same total cost since the corner has \(\asymp A\) rows. Within the corner use the rectangular Poincaré bound \(C A^2\) by two successive axial telescopings. Thus the vertical strip has variance bounded by \(C A^2\) times its charged edge sum; likewise for the horizontal strips. They overlap in corner boxes of area \(\asymp A^2\), so their means differ with that same variance cost by Jensen. A bounded number of such slabs with overlaps of area \(\asymp R^2\) covers any ring in (G16): for example take radial width \(\lfloor R/2\rfloor\) and step \(\lfloor R/4\rfloor\), aligning the last slab to the outer endpoint. Therefore (G16) follows with right side \(C\sum |r|^2\) times the respective squared charged axial differences, restricted to the ring. The same shell-mean argument finishes it. A fixed inner box uses the axial paths in (G8); for bounded N use the same paths directly. The finite-size assertion here is not a claim of a lower bound uniform in \(\tau\) for arbitrary \(N\tau\).

## G10. A three-mode model and stability

The nondegeneracy assumptions following G8 are explicit in a minimal-looking example. Let g have only the three real nonzero harmonics in directions \(e_1,e_2,e_1+e_2\), with both signs and arbitrary phases (and possibly a constant). For every \(b\ne0\), at least two of \(\|b_q\|,\|b_p\|,\|b_q+b_p\|\) on the circle are \(\ge|b|/2\). The corresponding positive sum frequencies in the determinant calculation are \((1,1),(2,1),(1,2)\), each with only one contributing nonparallel unordered pair. One therefore gets the bound in (G11) with a positive constant depending on the three amplitudes, including every limiting direction. These conditions persist under sufficiently small \(C^3\) perturbations among real **finite trigonometric polynomials**: by the mean-value theorem the normalized Hessian difference changes by at most \(C\|\widetilde g-g\|_{C^3}\), and the three coefficients remain nonzero. The small fixed coupling threshold can depend on the perturbed polynomial. Consequently (G1) for all sufficiently large dimensions and (G2) apply on this relatively open set. No crossing to the zero-kick limit in the uniform gap is allowed.

## G11. Moving comb characters and closed words

The large-N result (G1) is uniform also for a single physical step between R's comb fibres of characters \(\theta\to L^{-T}\theta\), with the integer Weyls of the respective fibres as input and output bases. Indeed the metaplectic step still gives a permutation up to phases. The remaining proof is confined to the **output** fibre: translation by an integer Weyl still acts by the same characters, the unreduced Weyl law is identical, and reduction of an alias only changes the unimodular scalar in the operator. For (G6) the physical symbol \(g\) is fixed before reduction, so neither the real-phase ODE nor any leading integral depends on \(\theta\). Only the \(\ell^2\) residue bound and the nonstationary alias sum use the reduced phases, both by absolute estimates. The gauge in G5, the Dyson bounds and the twirls likewise tolerate them. This argument asserts uniformity for **sufficiently large** odd N; no appeal to the algebraic part G9 for arbitrary characters is intended.

Thus the products of evolving transition matrices contract on the nonzero mean-zero sector by \((1-c)^m\), and the two-copy marked channel is within \((1-c)^{m-1}\) in induced Hilbert–Schmidt norm of the canonical Haar average between the endpoint spaces. The latter takes the same coefficients in the identity and interchange directions to their endpoint counterparts and annihilates the orthogonal complement. For a closed return \(\theta_m=\theta_0\), (G2) holds with \({\rm Tr}({\cal P}_{m-1}\cdots{\cal P}_0)\) on the right. For distinct endpoint spaces there is no intrinsic trace of the word. If a fixed unitary identification back to the initial space is specified, its two-copy conjugation carries the two invariant vectors back, and the fourth moment is \(2+O(N^2(1-c)^{m-1})\): the remainder has rank at most \(N^2\) by the initial twirl. No arbitrary identification is needed for the original zero-character assertion.
