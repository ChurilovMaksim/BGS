# Uniform translated-chord contraction: eliminating fixed displacement sectors

Registry: **BGS-TRACE-662**. Independently checked internally; no external refereeing.

12 December 2026. Scoped project proof. G = **raw_uniform_chord_gap**, Y = **raw_chord_sector**. All conventions from G, in particular \(G_N=(\mathbb Z/N)^2\) with centered representatives, \(J(q,p)=(-p,q)\), \([k,l]=k^t Jl\). The nonlinear symbol g and fixed coupling \(\tau=10^{-80}\) are exactly those of G. We work at odd \(N\to\infty\). There is **no averaging** in the statements.

## Z1. A uniform one-step bound

Let \(Q={\rm Ad}(U_N)\) in the orthonormal Weyl basis, \(T=Q\otimes\overline Q\), and \(J_a\) the orthogonal projection onto the pairs with chord-index difference a. Then there exists \(c>0\) such that
\[
 \boxed{\displaystyle
       \| J_b T J_a\|\le1-c
    \qquad (a,b\in G_N,\ (a,b)\ne(0,0)).}                         \tag{Z1}
\]
For \(a=b=0\), the only exceptions are the two exact invariant lines of G, with the same bound on their orthogonal complement. Unlike G's squared matrix entries, the compressed matrices in (Z1) have genuine phases. In particular (Z1) is stronger than testing a fixed pair a,b as N grows. It applies when both are of microscopic length, e.g. unit translations.

The metaplectic right factor permutes input Weyls by a fixed integral linear automorphism up to phases. This merely permutes a and conjugates the compression by unitary identifications. Hence in §§Z2–Z6 write Q for \({\rm Ad}(K)\) with \(K=\exp(i\tau N {\rm Op}(g))\) alone and \(P_{r,s}=|Q_{r,s}|^2\).

## Z2. Near equality forces two phases and microscopic shifts

In the proof by contradiction choose a sequence \((a,b)\ne(0,0)\) with the norm tending to 1. The compressed matrix is
\[
       B_{r,s}=Q_{r,s}\overline{Q_{r-b,s-a}},\qquad
       |B_{r,s}|\le\tfrac12(P_{r,s}+P_{r-b,s-a}).
\]
For vectors use the norm with probability measure on \(G_N\). Choose right and left maximizing unit vectors v,w with \(\langle w,Bv\rangle\to1\). Both \(\langle|w|,P|v|\rangle\) and its shifted counterpart tend to 1 by the displayed inequality, contraction and Cauchy. By G1, \(|v|\) is within \(o(1)\) of both spans of constants and a singleton at 0 or at a, respectively. If \(a\ne0\) this implies \(\||v|-1\|_2=o(1)\): the two centered singleton vectors after normalization have inner product \(-1/(N^2-1)\). Then \(\||w|-1\|_2=o(1)\) as well since \(\langle|w|,P|v|\rangle\to1\). When \(b\ne0\), use the same argument starting with w. Thus replace both by phases \(v_s,w_r\) of modulus one at all entries with an \(o(1)\) error. In unnormalized Hilbert–Schmidt norm the resulting equality is
\[
         N^{-2}\sum_{r,s}|Q_{r,s}v_s-w_r Q_{r-b,s-a}|^2=o(1).
                                                                    \tag{Z2}
\]
This follows directly by expanding the square, since Q is unitary. In particular the \(\ell^1\) distance of P and its translate divided by \(N^2\) tends to zero by Cauchy.

The exact symplectic Fourier identity
\[
 N^{-2}\sum_{r,s} P_{r,s}\,e\big(([l,r]+[k,s])/N\big)
          = |{\rm tr}(W_l K W_k K^*)|^2 =P_{-l,k}              \tag{Z3}
\]
holds for all l,k: the left side is the normalized trace of \({\rm Ad}(W_l)Q{\rm Ad}(W_k)Q^*\). For \(k=e_1,e_2\) the entries \(P_{k,k}\) and \(P_{k+k',k}\), where \(k'\) is the other axis, are bounded below uniformly for large N. Indeed on fixed \(W_k\) the linear kick term has coefficient of modulus \(2\tau N |g_{k'}||\sin(\pi[k',k]/N)|\ge\tau/100\). Its diagonal is zero. The remainder has normalized Hilbert–Schmidt norm \(\le10^6\tau^2\) by the integral Taylor formula for a unitary group: the first generator \(iN[{\rm Op}(g),\cdot]\) on a unit axis has sum of coefficient moduli at most 130, the second application on each resulting shift costs at most \(130\cdot11\) by G9. It follows from (Z3) and translated \(\ell^1\) closeness first that \(e([k,a-b]/N)\to1\), then \(e([k',b]/N)\to1\) on both axes. Therefore
\[
                         |a|+|b|=o(N).                          \tag{Z4}
\]

## Z3. Localizing the two-kick symbol without destroying the phases

Let \(R_b\) be the ordinary permutation of labels by translation b, and \(D_v,D_w\) diagonal phase matrices. By (Z2), \(Q D_v-D_w R_b Q R_a^*\) has Hilbert–Schmidt norm \(o(N)\). Conjugating \(D_n^0={\rm Ad}(W_n)\) by these two unitaries gives
\[
        \big\|A_n-e([n,a]/N)D_w R_b A_n R_b^*D_w^*\big\|_{\rm HS}
                                =o(N),                         \tag{Z5}
\]
where \(A_n=Q D_n^0Q^*\) is G's virtual echo. Keep n fixed with \(-Jn=(1,1)\). For each fixed output shift k, the coefficient \((A_n)_{r+k,r}\) is a continuous function of \(r/N\) up to a uniform \(o(1)\) error away from the seams of the representatives. More precisely by G5–G6 it equals
\[
  e([n,r]/N)e([k,r]/(2N))
   \int e^{i N S(z,-Jn/N,-Jr/N)}
     B_0(z,-Jn/N,-Jr/N)e(-k\cdot z)\,dz+O(N^{-1}).
\]
Here S is G's four-kick phase; the limit is uniform in the centered \(r/N\) away from the seam by smoothness and \(S(z,0,\cdot)=0\). Thus (Z4) makes the difference of this entry and its translate by b negligible in normalized squared sum over r. Seams of width \(O(|b|+|k|+1)\) cost \(o(1)\) by unitarity.

At every usable edge k in the sense of G4 with \(|r|\ge dN\) for a fixed \(d>0\), the modulus of this entry is bounded below by a positive constant depending on d. Indeed G7's calculation applies with \(v=1/N\): the linear coefficient is \(\ge\tau |r|/(100N)\); the phase error is \(O(10^{42}\tau^2 |r|/N)+O(N^{-1})\). For this last bound note that the S remainder has the factor \(|a'||b'|\) in G6, where \(a'=-Jn/N,b'=-Jr/N\), and \(B_0-1\) is \(O(1/N)\) here since the inverse kick pairs at \(a'=0\) cancel exactly. For the latter point one may either use the transport equations in G3 (backward evolution reverses the order-one transport as well as the Hamiltonian flow), or apply (G6) at \(a'=0\) with the identity matrix and zero phase for every N: the ordinary Fourier coefficient of \(B_0-1\) at each fixed k is then zero on letting \(N\to\infty\), for every real \(b'\). Equation (Z5), the elementary two-step detours of G4, and then \(d\downarrow0\) imply
\[
           N^{-2}\sum_r |w_{r+k}-w_r|^2=o(1)
                  \qquad\text{for every fixed integer k}.      \tag{Z6}
\]
First obtain this for usable k outside \(dN\); the detours for coordinate edges stay outside \(dN/2\) for large N. The excluded small box costs \(O(d^2)\); telescope for general fixed k.

Let \(\chi\) be a smooth cutoff on the 2-torus and define
\[
        Q^\chi_{r,s}
             =\sum_l\widehat\chi(l)e([l,s]/(2N))Q_{r-l,s}.
\]
In this formula sum over all \(l\in\mathbb Z^2\) using centered s, reducing the row modulo N. Then (Z2) holds with the **same** phases and \(Q^\chi\) in place of Q. Indeed for one l the extra phase ratio after translation tends to 1 except in the \(o(N^2)\) columns where \(s-a\) wraps, by (Z4). Each such column of Q has norm one. Replacing \(w_{r-l}\) by \(w_r\) costs \(o(N)\) in Hilbert–Schmidt norm by (Z6) and the unit row norms of Q. Sum by Fourier absolute convergence, using a fixed finite cutoff and then sending it to infinity. This localization, derived from (Z5), is necessary before applying a single-branch argument to the oscillatory matrix entries.

## Z4. What rank one would require of a Legendre branch

Write \(x=-Jr/N,\ y=-Js/N\). The column \(Q W_s=K_0K_y^{-1}W_s\) has the **two-kick** version of G6, with amplitude \(B_0+N^{-1}B_1\) and real phase
\[
      S(z,y)=\tau(g(z)-g(z+y))+O_{C^4}(10^{40}\tau^2),
      \qquad S(z,0)=0 .                                        \tag{Z7}
\]
Here and for the rest of this proof S denotes this two-kick phase, not the four-kick one. G3 applies literally with only the two intervals \((-1,y),(1,0)\), including analyticity in z,y and the \(O(N^{-2})\) coefficient error. For \(|x|,|y|<1/20\),
\[
 Q^\chi_{r,s}
 = e([r,s]/(2N))\int \chi(z)(B_0+N^{-1}B_1)(z,y)
      \exp\{iN(S(z,y)-2\pi J(x-y)\cdot z)\}\,dz+O_\chi(N^{-2}).
                                                                   \tag{Z8}
\]
In fact \([r-l,s]+[l,s]=[r,s]\), so on \(|l|\le N/8\) the localized coefficients are the ordinary convolution from G10 without any wrap. The smooth Fourier tail costs any fixed inverse power. Take local coordinates in the cutoff support.

At a point of the critical relation
\[
              \nabla_z S(z,y)=2\pi J(x-y),\qquad
                       \det D^2_zS(z,y)\ne0                     \tag{Z9}
\]
choose \(\chi=1\) on a small neighborhood of this z and supported near it. For x,y in a sufficiently small open rectangle the local critical point \(z(x,y)\) is unique within the support, and on a smaller closed rectangle
\[
 Q^\chi_{r,s}=N^{-1} C(x,y)e^{iN\Phi(x,y)}+O(N^{-2}),\qquad
 \Phi(x,y)=\pi[x,y]+S(z(x,y),y)-2\pi J(x-y)\cdot z(x,y),          \tag{Z10}
\]
with C smooth and bounded away from zero. For clarity this is just the two-dimensional nondegenerate stationary integral. Outside a fixed neighborhood of the critical point integrate by parts in z. In that neighborhood write the phase difference as \(\tfrac12 v^t H(v)v\) with \(v=z-z(x,y)\) and H the integrated Hessian. Take the local coordinates \(w=R(v)v\) with \(H(v)=R(v)^t H(0)R(v)\), \(R(0)=I\); the local solution near the identity follows by restricting the derivative to \(H(0)^{-1}\) times symmetric matrices. The change is smooth and locally invertible. Against the smooth compactly supported resulting amplitude, the centered quadratic integral is \((2\pi/N)e^{i\pi\,{\rm sgn}(H(0))/4}|\det H(0)|^{-1/2}\) times its value at zero plus \(O(N^{-2})\): apply Fourier inversion, the Gaussian integral with a vanishing positive regulator, and \(|e^{iu}-1|\le|u|\) to the Fourier Gaussian factor of size \(O(|\xi|^2/N)\). Fixed derivatives are uniformly bounded on the smaller parameter rectangle. The leading amplitude is nonzero by G6.

Pass to a subsequence and set
\[
     d_N=(|a|_2^2+|b|_2^2)^{1/2},\qquad
       \alpha_N=-Ja/d_N\to\alpha,\qquad \beta_N=-Jb/d_N\to\beta,
       \quad |\alpha|_2^2+|\beta|_2^2=1 .
\]
Thus \(1\le d_N=o(N)\). On a still smaller rectangle define
\[
 \Psi_N(x,y)=\frac{N}{d_N}
       [\Phi(x,y)-\Phi(x-d_N\beta_N/N,y-d_N\alpha_N/N)].
\]
Then \(\Psi_N\to\Psi=(\beta\cdot\nabla_x+\alpha\cdot\nabla_y)\Phi\) in every fixed derivative. By (Z2) for the localized matrices and (Z10), \(e^{i d_N\Psi_N}\) differs from \(w_r\bar v_s\) by \(o(1)\) in normalized squared mean on the rectangle grid. Indeed there are \(\asymp N^4\) pairs, the amplitudes differ by \(o(1)\) after extracting \(1/N\), and C stays bounded below. Consequently, with
\[
   {\mathfrak D}H=H(x,y)-H(x',y)-H(x,y')+H(x',y'),
\]
we have \(e^{i d_N{\mathfrak D}\Psi_N}\to 1\) in mean square on the grid of quadruples. This follows by multiplying the four phases, using that all have modulus one and the separated factors cancel. The same holds in continuous mean square: Riemann sum error is \(O((1+d_N)/N)\) by the uniform first derivatives of \(\Psi_N\).

If \(d_N\) is bounded pass to a further subsequence with positive limit; continuity gives \({\mathfrak D}\Psi=0\), since it takes values in a discrete set and is zero at \(x=x'\). Otherwise take \(d_N\to\infty\). If some derivative of \({\mathfrak D}\Psi\) were nonzero, a fixed small smooth cutoff of positive integral could be placed where that derivative is bounded away from zero. Then integration by parts on that patch gives integral \(O(d_N^{-1})\) against the cutoff for \(e^{i d_N{\mathfrak D}\Psi_N}\), contradicting convergence to 1. Hence \({\mathfrak D}\Psi=0\) also in this case. Equivalently
\[
          \partial_{x_i}\partial_{y_j}\Psi=0                 \tag{Z11}
\]
on **every** such local branch. We used the same subsequential limit \(\alpha,\beta\); the localization argument applies to each fixed cutoff, without requiring a uniform critical Hessian bound over all possible branches.

## Z5. A conical limit forbids the separated phase

Write \(M(z)=\nabla_y S(z,0)\) and
\[
                 A(z)=I-\frac{J}{2\pi} DM(z)^t .
\]
It is real analytic and uniformly invertible:
\[
 \begin{split}
       M(z)&=-\tau\nabla g(z)+O_{C^2}(10^{40}\tau^2),\\
       A(z)&= I+\frac{\tau}{2\pi}J D^2g(z)+O_{C^1}(10^{40}\tau^2).
 \end{split}
\]
Take \(Y_0=(1,1)\). By the limiting-direction version of G11 there is \(z_0\) such that the Hessian of \(M(z)\cdot Y_0\) is invertible there: after division by \(-\tau\), the leading Hessian has determinant at least \(10^{-8}\) in absolute value, entries bounded by \(10^7\), and the error is at most \(2\cdot10^{40}\tau\). Take \(X_0=A(z_0)Y_0\); both its coordinates are between \(1/2\) and 2.

Put \(x=t X,\ y=t Y\) for a small positive real t independent of N. The phase equation (Z9), divided by t, extends smoothly to \(t=0\), where it says
\[
                        X=A(z)Y .                                \tag{Z12}
\]
Its derivative in z is invertible at \((z_0,X_0,Y_0)\); the same holds in (Z9) for all small \(t>0\) at the continued solution. Thus on fixed neighborhoods of \(X_0,Y_0\) the local critical solution \(z_t(X,Y)\) is smooth including \(t=0\); write \(z_*(X,Y)\) for its limit. In the derivative defining \(\Psi\), dependence through z drops out by stationarity. The derivative of \(\pi[x,y]\) is already separated. The remaining part tends at the scaled arguments to
\[
         f(z_*(X,Y)),\qquad
         f(z)=M(z)\cdot\alpha-2\pi J(\beta-\alpha)\cdot z .       \tag{Z13}
\]
This convergence holds through two derivatives in X,Y. Thus (Z11) at each fixed t, **then** \(t\downarrow0\), implies that \(f(z_*(X,Y))\) is additively separated on a small product neighborhood, say \(p(X)+q(Y)\). The functions p,q may be chosen smooth by freezing the other argument. There is no issue with the local lift of z: changing it adds only a constant to f.

For z,Y near \(z_0,Y_0\) we therefore have \(f(z)=p(A(z)Y)+q(Y)\). Differentiate in z **holding Y fixed**, then set \(Y=A(z)^{-1}X_0\). With \(u=\nabla p(X_0)\) this gives
\[
      \partial_j f(z)= u\cdot (\partial_j A(z)) A(z)^{-1}X_0,
                         \qquad j=1,2 .                        \tag{Z14}
\]
Both sides are real analytic global periodic functions of z, so the identities extend from this open set to the entire torus. The argument does not require continuation of p, q or the critical branches.

Now compare the Fourier coefficients of (Z14) at \(k=e_1,e_2\), taking \(j\) to be the corresponding coordinate. The constant vector involving \(\beta-\alpha\) has no such coefficients. At first order in \(\tau\), the left side is \(-\tau(2\pi i)^2(\alpha\cdot k)g_k\); the right side is
\(\tau(2\pi i)^3(u\cdot Jk)(k\cdot X_0)g_k/(2\pi)\).
The total error per coefficient is \(\le10^{45}\tau^2(|\alpha|_2+|u|_2)\), since \(\|A^{-1}-I\|\le10^7\tau\), the third derivatives of g are bounded by \(10^7\) and \(|X_0|_2\le3\). After division by \(\tau(2\pi)^2g_k\) the two leading expressions are respectively **real** and **pure imaginary**. As \(|g_k|\ge1/400\) and \(|k\cdot X_0|\ge1/2\), both components of \(\alpha\) and u are bounded by \(10^{48}\tau(|\alpha|_2+|u|_2)\). Hence \(\alpha=u=0\). Equation (Z14) then forces \(\beta=0\), contradicting the chosen normalization. This proves (Z1).

## Z6. Scope, extensions and a displacement-history law

The proof through Z5 applies also to G10's three-mode polynomial class and to the small finite-polynomial perturbations specified there, with the fixed nonzero coupling taken sufficiently small. More generally the same hypotheses as G8 in suitable integral coordinates suffice. All the lower bounds require a nonvanishing fixed coupling, not one uniform rate down to the linear map. As in G11 the argument for large N is unchanged on an arbitrary one-step moving character: the Weyl phases outside the representatives enter the Dyson, alias and gauge estimates only by modulus. Equation (Z3) is still exact in each kick fibre. No identification of different fibres is needed for its singular-value assertion.

For the literal word consider the two full chord loops for \(|{\rm Tr}\,U_N^m|^4\), **including** the zero chord. For each fixed cyclic displacement record \(a=(a_0,\ldots,a_{m-1})\in G_N^m\) let \(Z(a)\) denote its signed subtotal with \(u_j-v_j=a_j\) at every date. It is the trace of the product of \(J_{a_{j+1}} T J_{a_j}\) on the initial difference sector, using \(a_m=a_0\). The two invariant lines are fixed by T and annihilated by each \(J_{a_j}\) with \(a_j\ne0\). Thus
\[
                  |Z(a)-2\,{\bf1}_{a\equiv0}|
                     \le N^2(1-c)^m .                          \tag{Z15}
\]
Indeed every compression on the orthogonal complement costs \(1-c\), and each difference sector has dimension \(N^2\). By cyclic rotation of the second loop the estimate holds at any fixed alignment. For every prescribed family of at most \(\exp(o(m))\) displacement records the same formula sums with exponentially small error at \(m\asymp N\). This includes all records with \(o(m/\log N)\) arbitrary changes; count by \(N^2\sum_{j\le k}\binom mj N^{2j}\) and use \(m\asymp N\). It includes, with a constant depending on c, up to \(c' m/\log N\) changes for sufficiently small fixed \(c'>0\). The assertion does not pay for all \(N^{2m}\) possible records. In particular the full unweighted fourth moment remains open.
