# Power saving for the signed midpoint modes of the bare-flight term

**BGS-TRACE-701.** This estimates the full folded
degree-zero term **with the literal nonzero physical insertion**. No
estimate for the higher Lie orders or the complete form factor is implied.

## P1. The midpoint identity

Keep the original \(T=L^{-t}=\left(\begin{smallmatrix}3&2\\4&3\end{smallmatrix}\right)\),
\(U=KM,\ \tau=10^{-80},\ \tau_N=\operatorname{Tr}/N\),
and \(A=U^*-\overline{\tau_N(U)}I=M^{-1}K^{-1}-\overline{z_1}I\).
Write \(J(x,y)=(y,-x)\), \(\sigma(v,w)=v\cdot Jw\).
Use the **raw** Weyls \(D_v=(-1)^{v_1v_2}W_v\) on
\(G=(\mathbb Z/N)^2\); their product uses
\(e_N(-\overline2\,\sigma(v,w))\), and \(MD_vM^*=D_{Tv}\).
The ordinary integer Weyls \(W_v\) are used for the analytic symbol.
Let N tend to infinity through numbers supported on any fixed finite
set of odd primes, including just \(7\). The clock set I is contained
in any interval of length \(C N\).

At \(k=m+1,\ h=\lfloor k/2\rfloor\), multiply each folded degree-zero
word of (Z2) by \(e_N(\ell\cdot T^h t)\), where t is the label after
the initial left multiplication and \(\ell\in G\). Write \(b=-J\ell\).
Then its total signed contribution, including division by \(N^2\), is
\[
 P_m(\ell)=\left|\tau_N(M^{k-h}D_b M^h A)\right|^2.                \tag{P1}
\]
Indeed \({\rm Ad}_{D_b}\) on \(W_v\) has eigenvalue
\(e_N(-\sigma(b,v))=e_N(\ell\cdot v)\).
Insert this adjoint after h bare flights in the full \(j=0\)
supertrace (R3). The map on X becomes
\(X\mapsto M^{k-h}D_bM^h AX M^{-h}D_b^*M^{-(k-h)}A^*\);
its trace is the product of the two matrix traces, conjugate by cyclicity.
This is before any geometric exclusions. The result is nonnegative
for each individual mode although the original word weights are complex.

There are constants \(C',\eta>0\), independent of the mode, such that
\[
             \sup_{\ell\in G}\sum_{m\in I}P_m(\ell)\le C'N^{-\eta}. \tag{P2}
\]
In particular singular clocks are included, even full scalar returns.
The mode is fixed over the sum; the proof does not give a sum of
independently optimized modes at every clock.

## P2. Two-sided coarse Weyl probes of the literal kick

For odd \(q\mid N\), let \(H=(N/q)(\mathbb Z/q)^2\subset G\).
For \(B=K\) or \(K^{-1}\), uniformly in \(0\ne v\in H,\ w\in H\),
\[
       |\tau_N(B^* D_v B D_{-w})|\le C(N/q)^{-\epsilon}             \tag{P3}
\]
for a fixed \(\epsilon>0\). Neither q nor N needs to be a prime power.
Use centered lifts v,w in the ordinary symbols; conversion costs a sign.
Let \(s=e^{iN\phi}a_N\) be the exact symbol from (L2)–(L3) at the
corresponding signed time, with uniform bounded derivatives of each
fixed order for the amplitudes. The exact symbol of \(W_v B W_{-w}\)
is
\[
 e(\sigma(v,w)/(2N))e((v-w)\cdot z)\,
                   s\big(z+J(v+w)/(2N)\big).
\]
In the alias formula (L4) for its pairing with B, for
\(\delta\in\{0,1\}^2\) and Poisson frequency \(l\in\mathbb Z^2\), put
\[
    y=z-J\delta/2,\qquad c=J(v+w+N\delta)/(2N)\pmod{\mathbb Z^2},
    \qquad f=v-w-N\delta-2Nl.
\]
Thus, up to constants of modulus one, the integral has phase
\[
                 N\big(\phi(y+c)-\phi(y)\big)+2\pi f\cdot y,        \tag{P4}
\]
and amplitude \(\overline{a_N(y)}a_N(y+c)\).
The dual lattice is \(2N\mathbb Z^2\), not \(N\mathbb Z^2\).

The two ordinary symbol coefficients at \((1,0),(0,1)\) have
moduli at least \(1/20\) and \(1/200\) respectively by TRACE-106 (5).
The action remainder in L2 therefore leaves **both** coefficients
nonzero. For \(c\ne0\) on the torus the real analytic family
\[
             \frac{\phi(y+c)-\phi(y)}{\operatorname{dist}(c,0)}
\]
has compact closure in each fixed smooth norm, with analytic limits:
at the origin include the directional derivatives in every real
unit direction, by the integral difference formula on a common strip.
Every member is nonconstant, by the same two frequencies (also at
directional limits). Along a fixed irrational line the maximum of
absolute directional derivatives of orders \(2,\ldots,D\) is thus
uniformly bounded below by a positive constant for some finite D.
Otherwise a limit at some point has all these derivatives zero for
all orders at least two, is affine along the entire line by analyticity,
and constant by boundedness and density. Compactness supplies finitely
many coordinate boxes with one designated order per box, allowing a
smooth partition in y uniformly for this family. For instance choose
a finite spatial cover for each limiting function and use the same
cover for its open neighborhood in the family, then take a finite
subcover of the family.

At \(c\ne0\), \(\operatorname{dist}(c,0)\ge1/(2q)\).
Van der Corput on these boxes as in L4, uniformly under the linear
term, gives \(O((N/q)^{-1/D})\) per bounded alias.
If \(c=0\), then \(f\equiv2v\bmod 2N\), so \(|f|\ge N/q\);
the nonlinear phase vanishes and ordinary integration by parts
suffices. For all sufficiently large \(|l|\) one coordinate
derivative of (P4) is \(\gtrsim N|l|\), uniformly in the labels.
Periodic integration by parts gives a summable
\(O_A((N|l|)^{-A})\) tail for each fixed \(A>2\), since all higher
derivatives of the phase are \(O_A(N)\). This proves (P3).

## P3. A commuting coarse projection and a frame bound

Write \(s_m=h-1\) and
\[
       X_m=M^{m-s_m}D_b M^{s_m},\qquad
       P_m(\ell)=|\tau_N(X_m K^{-1})
                    -\overline{z_1}\tau_N(M^{k-h}D_b M^h)|^2 .
\]
The scalar correction has total squared cost \(O(N^{-1})\) by
\(|z_1|=O(N^{-1})\). Use normalized Hilbert--Schmidt space.
For any \(q^2\mid N\), the subgroup H in P2 is isotropic for the
raw Weyl product, so all left and right multiplications by its
elements commute. For each m the unitary representation
\[
            \rho_m(v)Y=D_{T^m v}Y D_{-v},\qquad v\in H,
\]
has \(X_m\) as a joint eigenvector with character
\(\chi_m(v)=e_N(\sigma(b,T^{s_m}v))\). Indeed conjugating \(D_v\)
by \(X_m\) gives \(e_N(-\sigma(b,T^{s_m}v))D_{T^m v}\).
Let \(P^{[m]}=q^{-2}\sum_{v\in H}\overline{\chi_m(v)}\rho_m(v)\)
be the corresponding orthogonal projector. These projectors
commute **also at different clocks**. They depend on m only through
\(T^m,T^{s_m}\bmod q\), because the mode b is fixed.
Thus there are at most \(2\operatorname{ord}(T\bmod q)=O(q)\)
distinct ones, since adding twice the order increases \(s_m\)
by the order. The order bound follows from binomial lifting at
the fixed primes. If P is the projection onto the sum of their
ranges, then \(P\le\sum_{\rm distinct}P^{[m]}\) by commutation.
Applying (P3) with the two probes \(T^m v,v\), for \(B=K\) we get
\[
      \|P B\|_\tau^2\le C q\big(q^{-2}+(N/q)^{-\epsilon}\big).
                                                                    \tag{P5}
\]
Here \(\langle B,X_m\rangle=\tau_N(X_m K^{-1})\).

For completeness, for \(j,m\in I\),
\[
 |\langle X_j,X_m\rangle|
 \le N^{-1}\sqrt{\#\ker(T^{m-j}-I\bmod N)}
 \le C\gcd(m-j,N)/N.                                                \tag{P6}
\]
Indeed \({\rm Ad}_{X_j^* X_m}\) permutes the modular Weyls by
\(T^{m-j}\) with unit phases, and its ordinary trace is
\(|\operatorname{Tr}(X_j^* X_m)|^2\).
For \(p^e\Vert N\), put \(l_p=\operatorname{ord}(T\bmod p)\),
\(c_p=v_p(\det(T^{l_p}-I))\). For \(a=|m-j|>0\), the image
of \(T^a-I\) over \(\mathbb Z_p\) contains
\(p^{c_p+v_p(a)}\mathbb Z_p^2\). Indeed with \(R=T^{l_p}-I\),
\(T^{l_p a}-I=aR(I+\sum_{j=2}^a\binom{a-1}{j-1}R^{j-1}/j)\);
the factor in parentheses is identity mod p at odd p. Apply the
adjugate of R and use inclusion of this image into that of \(T^a-I\).
This gives (P6) by reduction and CRT, and also the first order
bound in P3 by taking a prime power multiple of \(l_p\).
For the diagonal use \(\gcd(0,N)=N\).

The row sums of (P6) are \(O_{\mathcal P,C}(\#\{d:d\mid N\})\)
by \(\gcd(a,N)=\sum_{d\mid a,\ d\mid N}\varphi(d)\) and counting
multiples in the interval. This is \(O((1+\log N)^{|\mathcal P|})\)
for the fixed prime set \(\mathcal P\). By the Gram operator bound,
\[
   \sum_{m\in I}|\langle B,X_m\rangle|^2
       \le C(1+\log N)^{|\mathcal P|}\|P B\|_\tau^2 .                 \tag{P7}
\]
Finally choose \(0<\alpha<\min(1/2,\epsilon/(1+\epsilon))\).
A divisor \(q\asymp N^\alpha\) with \(q^2\mid N\) exists:
\(\prod_{p^e\Vert N}p^{\lfloor e/2\rfloor}\gg_{\mathcal P}\sqrt N\),
and one can multiply its prime factors successively until the
threshold is crossed. Equations (P5)–(P7) give (P2) with any
\(\eta<\min(\alpha,\epsilon(1-\alpha)-\alpha)\).
