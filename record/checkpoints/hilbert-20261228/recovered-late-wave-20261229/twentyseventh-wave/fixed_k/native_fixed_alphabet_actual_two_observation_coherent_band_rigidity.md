# Actual fixed-alphabet two-observation rigidity for coherent finite Fourier bands, all odd alphabets and affine phases

**Theorem.** On one native phase torus use the exact $A_0^s=T_{v_0}^s$, $A_1^s=K_1T_w^sK_1^{-1}$ and ordinary physical mixed symbol at $\tau=10^{-80}$ of TRACE1917 §1. For odd $K\ge3$, any two $K$th-root phases $\lambda_0,\lambda_1$, and centered complex trigonometric $f$ of physical Fourier support $|k|_\infty\le R$, put
\[
 d(f)=\max_{i=0,1;\ 0\le m<K}\|f\circ A_i^{m/K}-\lambda_i^m f\|_2.
\]
We have the **actual**, not linearized, estimates
\[
 \begin{array}{ll}
 d(f)\ge \tau\,10^{-6}\|f\|_2,& K\ne7,\quad 1\le R\le10^{38};\\
 d(f)\ge \tau\,10^{-9}R^{-2}\|f\|_2,& K=7,\quad 1\le R\le10^{12}.
 \end{array}                                                        \tag{1}
\]
They hold unchanged under any fixed translation conjugacy of $A_1$ because translations commute with $A_0$, preserve the band, centering and the norm. These bounds cover arbitrary coherent superpositions in the band, not just individual characters, without assuming the input already belongs to a bare phase subspace. They imply the same bounds divided by $K$ for the maximum of the two single-generator displacements, by unitary telescoping. For the finite subgroup affine projections $\Pi_i=K^{-1}\sum_{m=0}^{K-1}\overline{\lambda_i}^m(\cdot)\circ A_i^{m/K}$, the quadratic energy $\langle f,[I-(\Pi_0+\Pi_1)/2]f\rangle$ is at least $d(f)^2/8$, since every displacement for one finite subgroup is at most $2\|(I-\Pi_i)f\|_2$.

The $K=7$ case has an exact centered *all-frequency* two-generator no-gap theorem in the companion caustic note; the lower bound above cannot be upgraded to a positive constant for arbitrarily large $R$ there. For $K\ne7$, the independent-of-$R$ bound here is only in the stated enormous but **fixed** band at this fixed coupling. In particular it does not extend to an unbounded semiclassical bandwidth. This is a one-point, not a diagonal-pair or full quantum, gap theorem.

## 1. What the bare grid separates

Write $P=(3,-2)=S^{-1}(1,0)$ and $w=(-4,3)=S^{-1}(0,1)$, $p=P\cdot z$, $q=w\cdot z$. As $\det(P,w)=1$, these are global torus coordinates. The two bare translations $T_{v_0}^{1/K},T_w^{1/K}$ act on a physical Fourier character $e_k$ by the scalar phases $e(\det(v_0,k)/K)$ and $e(\det(w,k)/K)$, where $e(x)=e^{2\pi i x}$. Their joint eigenspace for any specified roots consists of a **single** Fourier residue coset modulo $K\mathbb Z^2$, because $\det(v_0,w)=4$ is invertible modulo odd $K$. Write $P_A,P_B$ for their commuting $\lambda_0,\lambda_1$ affine projections on $L^2$. If $g=P_AP_Bg$, then its gradient has the same two characters; multiplication by a field having Fourier labels in $(aP+bw)+K\mathbb Z^2$ moves its output into the corresponding translated residue. Distinct shifts modulo $K$ are mutually orthogonal *even with arbitrary coherent input coefficients within that coset*. The output is in $P_A^\perp$ whenever $3a-4b\not\equiv0\bmod K$, since this is the first physical coordinate of $aP+bw$.

Let $\mathcal B=\pm J\nabla h_1/(2\pi)$ be the actual signed first kick field. With $s=\lfloor K/2\rfloor/K$ we have $|e(s)-1|\ge1$. Define $W_s=\mathcal B(\cdot+sJw)-\mathcal B$. Only the native harmonics $a=\pm1$ survive this difference: $e_{aP+bw}(sJw)=e(-as)$; the remaining native possible value $a=0$ gives zero. The actual coefficients on $a=1$ are
\[
 c_{(1,b)}=\frac{e^{-i\alpha_0}}{200} R_b,\quad
 R_0=1,\quad R_{\pm1}=-\tfrac12,\quad R_{\pm7}=\tfrac12,\quad
 R_{\pm6}=R_{\pm8}=-\tfrac14,                                    \tag{2}
\]
and all others vanish. These are the Fourier coefficients of $r(q+1/2)=(1+\cos(14\pi q))(1-\cos(2\pi q))$, from the ordinary physical symbol. The negative $(a,b)$ coefficients are complex conjugates. Put $u=(JP)\cdot\nabla g,\ v=(Jw)\cdot\nabla g$; pointwise
\[
 |u|^2+|v|^2\ge |\nabla g|^2/49,                                 \tag{3}
\]
also for complex gradients: the two-row matrix has determinant one and Frobenius norm $\sqrt{38}<7$, so its inverse has norm less than seven.

For each residue $r\bmod K$ define
\[
 A_r(q)=\sum_{b\equiv r}R_b e(bq),\qquad C_r(q)=\sum_{b\equiv r}bR_b e(bq).
\]
The output block with shift $(1,r)$ of $W_s\cdot\nabla g$ has pointwise modulus
$|e(s)-1|\,|A_ru+C_rv|/200$: the omitted factors are unit phases, including $e(p)$, the actual fixed sign and $i$ from the vector field. The orthogonal negative block $(-1,-r)$ has modulus $|e(s)-1|\,|\overline{A_r}u+\overline{C_r}v|/200$. This last expression is **not** generally the conjugate of the first because $g$ can be complex. The identities $A_{-r}=\overline{A_r},\,C_{-r}=-\overline{C_r}$ follow from $R_{-b}=R_b$.

## 2. Four residue blocks remove coherent cancellation except for the seven-caustic degeneration

For $K\ne7$ choose $r=7\bmod9$ if $K=9$ and $r=1\bmod K$ otherwise. Both $3-4r$ and $3+4r$ are nonzero modulo $K$. The four blocks $(1,r),(1,-r),(-1,r),(-1,-r)$ are distinct and in $P_A^\perp$. Adding the squares of their four norms, factoring out $|e(s)-1|^2/200^2$, gives exactly
\[
  4\int\big(|A_r|^2|u|^2+|C_r|^2|v|^2\big).
                                                                    \tag{4}
\]
Indeed the four rows are $(A_r,\pm C_r)$ and $(\bar A_r,\pm\bar C_r)$, up to unit phases. This orthogonality identity is the key additional control over individual character elimination.

We prove $|A_r|,|C_r|\ge1/16$ uniformly on the circle. For all odd $K\ge11$ the classes $\pm1$ in the support (2) are singleton $\pm1$; for $K=9$ the classes $\pm7$ are singleton $\pm7$. For $K=5$ the positive residue has $b=1,6$; the triangle inequalities give $|A_1|\ge1/2-1/4=1/4$ and $|C_1|\ge6/4-1/2=1$. At $K=3$ the class has $b=-8,1,7$. Denote $\theta=2\pi q$, $t=e^{3i\theta}$. Then
\[
 4e^{8i\theta}A_1=F(t)=2t^5-2t^3-1,\qquad
 2e^{8i\theta}C_1=4-t^3+7t^5.
\]
The second expression has modulus at least $7-5=2$. For the first use $F^\#(t)=-t^5-2t^2+2$, the degree-five reciprocal. The polynomial identity
\[
 (-6t^3+4t^2-8t-5)F(t)+(-12t^3+8t^2-4t+6)F^\#(t)=17
\]
gives $|F(t)|\ge17/53$ on the unit circle: $|F^\#|=|F|$ there, and 53 is the sum of the two multiplier coefficient $\ell^1$ norms. Thus $|A_1|\ge17/212>1/16$. By (3)–(4)
\[
 \|P_A^\perp(W_s\cdot\nabla g)\|_2\ \ge\ {1\over 20000}\|\nabla g\|_2,
                          \qquad K\ne7.                             \tag{5}
\]

At $K=7$ use the four different allowed blocks $(1,0),(-1,0),(1,1),(-1,-1)$. Now $A_0=1+\cos(7\theta)$, $C_0=7i\sin(7\theta)$, $A_1=-e^{i\theta}A_0/2$ and $C_1=-e^{i\theta}(A_0+C_0)/2$ exactly. The sum of the squared rows and their conjugate rows, after removal of the common scalar squared, is at least
\[
 \int A_0^2(2|u|^2+|u+v|^2/2)
     \ \ge\ {1\over4}\int A_0^2(|u|^2+|v|^2).
\]
Here $A_0$ is real and $C_0$ pure imaginary, so the discarded squared $C_0v$ terms are nonnegative even for complex $u,v$. These fields genuinely vanish at the seven $q=(2j+1)/14$.

For a band-$R$ component $b(p,q)$ of $\nabla g$, the $q$-frequencies obey $|b_{\rm freq}|\le5R$ since the native label of $k$ is $Sk$, whose second coordinate is $2k_1+3k_2$. At each fixed $p$, Fourier Cauchy--Schwarz gives $\|b(p,\cdot)\|_\infty^2\le(10R+1)\|b(p,\cdot)\|_{L^2_q}^2$. Choose $\eta=1/[28(10R+1)]$. The union of the seven $\eta$-tubes has $q$-length $14\eta$ and therefore contains at most half the squared mass. Outside, with $x$ distance to the nearest caustic, $A_0=2\sin^2(7\pi x)\ge392 x^2\ge392\eta^2$. Thus $\|A_0 b\|_2\ge392\eta^2\|b\|_2/\sqrt2\ge\|b\|_2/(1000R^2)$ for $R\ge1$. Consequently the analogue of (5) at $K=7$ is bounded below by
\[
                 \|P_A^\perp(W_s\cdot\nabla g)\|_2
                         \ \ge\ {1\over 10^7 R^2}\|\nabla g\|_2.    \tag{6}
\]
This loss reflects the exact caustic obstruction, not spurious separation of coincident Fourier stripes. Equations (5) and (6) are direct first-variation inequalities and are not, on their own, the actual result.

## 3. From first variation to the true finite-order maps at literal coupling

Let $U_t f=f\circ A_1^t$, $T_t f=f\circ T_w^t$, and $M=10^{16}$. The one-shore uniform flow bounds of TRACE1917 §1 imply the following elementary estimates, valid for every $0\le t\le1$:
\[
 \|(U_t-T_t)b\|_2\le10M\tau\|\nabla b\|_2,\qquad
 \|(U_t-T_t)b-\tau W_t\cdot(\nabla b)\circ T_w^t\|_2
       \le 300 M^2\tau^2(\|\nabla b\|_2+\|D^2 b\|_2).             \tag{7}
\]
The dot in the second formula is pointwise $W_t(z)\cdot(\nabla b)(z+tJw)$. Indeed write the actual lift $A_1^t z=z+tJw+\Delta$. One has $|\Delta|\le2M\tau$ by the displacement bound for $K_1$ and its inverse. Expanding $K_1(K_1^{-1}z+tJw)-K_1(K_1^{-1}z)$ yields $\|\Delta-\tau W_t\|_\infty\le 50 M^2\tau^2$ using two individual remainder bounds $20M^2\tau^2$ and $2M\|K_1^{-1}-\mathrm{id}\|_\infty$ in the leading difference multiplied by $\tau$. The variational bound for the conjugated map gives $\|D\Delta\|_\infty\le e^{2M\tau}-1<1/2$, by writing the product of two near-identity derivative matrices. All interpolants $z\mapsto z+tJw+v\Delta(z)$ ($0\le v\le1$) are thus global degree-one diffeomorphisms, with Jacobian bounded below by $1/4$ and pullback $L^2$ norm at most two. The integral first derivative and second-order Taylor formulas, using the Frobenius norm of the Hessian, imply (7) with the stated generous constants.

Set $L=10R$, so $\|\nabla b\|_2\le L\|b\|_2$ and $\|D^2 b\|_2\le L\|\nabla b\|_2$ throughout the physical band by Fourier orthogonality. Put $f_A=P_Af$, $g=P_B f_A$, and $b=f_A-g$. Each is in the band and centered, and $\|f-f_A\|\le d$ by finite affine averaging. For every grid time $m/K$, $\|U_{m/K} f_A-\lambda_1^m f_A\|\le3d$. Averaging the corresponding bare $T_{m/K}$ comparison and using (7) therefore gives
\[
 \|b\|\le 3d+10M\tau(\|\nabla g\|+L\|b\|),\qquad
 \|b\|\le 6d+20M\tau\|\nabla g\|,                                \tag{8}
\]
where $10M\tau L\le1/2$ in both designated ranges. Write $c=1/20000$ in (5) or $c=1/(10^7R^2)$ in (6). Since $(\nabla g)\circ T_w^s=\lambda_1^{\lfloor K/2\rfloor}\nabla g$, these estimates apply directly to the leading term of (7). Also $P_A^\perp T_s f_A=0$ and $\|P_A^\perp U_s f_A\|\le3d$. Thus
\[
 \begin{split}
 \tau c\|\nabla g\|
  &\le 3d+10M\tau L\|b\|+300M^2\tau^2(1+L)\|\nabla g\|\\
  &\le 4d+600M^2\tau^2(1+L)\|\nabla g\|.                         \tag{9}
 \end{split}
\]
For the last step use (8) and $60M\tau L\le1$. For $K\ne7$, $R\le10^{38}$, one has $600M^2\tau(1+10R)\le1/40000$. For $K=7$, $R\le10^{12}$, $600M^2\tau(1+10R)\le1/(2\cdot10^7R^2)$. In both cases the last term in (9) is absorbed, giving $\|\nabla g\|\le8d/(\tau c)$. The mean-zero Fourier Poincaré inequality gives $\|g\|\le\|\nabla g\|/(2\pi)$. Consequently $\|f\|\le7d+(1+20M\tau)\|\nabla g\|\le 7d+16d/(\tau c)$, which implies (1). All norms in (8)–(9) are Haar $L^2$. No expansion of a carrier uniform over uncontrolled frequencies was used.

## 4. Fixed-band quantum meaning only

On the true one-copy adjoint tape with mean-zero finite Weyl labels $|k|_\infty\le R$ and $h=N/K$, (1) also gives the corresponding asymptotic fixed-band displacement lower bound in normalized HS norm, for each fixed allowed $K,R$ (in particular the displayed constants in the $\liminf$), any affine phases, and odd multiples $N\to\infty$ of $K$. For this fixed finite-dimensional input space, large $N$ quantization is isometric by exact Weyl orthogonality, and the fixed-test Egorov comparison for each of the finitely many exact observation powers transfers their displacement quadratic forms in norm, by testing a finite basis and polarization (opposite pullback orientations invert both the subgroup elements and their phases). Thus the finite-band form lower bound carries over in the limit. No inverse-Egorov estimate for an arbitrary high-Weyl component or growing $R$ is implicit. This is not a two-generator all-frequency gap for other $K$, a stable spectator estimate, a three-generator pinning theorem, or anything about unmarked trace asymptotics.

**Dependencies and verification boundary.** TRACE1917 §1 for true circle conjugation, normalized first transformed symbol and elementary flow derivative bounds, and its fixed-product one-shore Egorov comparison for the limited semiclassical corollary; ordinary literal mixed symbol as in the maintained displacement-caustic paper; prior fixed-$K$ single-character displacement and exact discrete-grid barrier. The new mechanism is orthogonality of four full residue blocks for the coherent bare-grid subspace, a nonzero exact reciprocal-polynomial identity at three, separate doubly vanishing seven-grid weight, and the perturbative recovery of all band inputs with first and second derivative norm estimates. Finite and Lean checks cover the polynomial, residue, determinant and literal margin arithmetic, not the full infinite-dimensional dynamical problem.
