# Actual midpoint characters are single physical insertions

**BGS-TRACE-709.**
Use (R1), (B4), (C6) of the centered clock theorem and (C6) of
the midpoint-mask theorem. This section treats **the full physical
flight at every date**, not degree zero or a change of coupling. All
ordered pairs are included before geometric deletions. The twist
below is chosen exactly by one geometric character; there is no
average over twists.

## J1. The marked physical identity

Let \(N\) be odd, \(k=m+1,\ m\in[5N/4,7N/4]\cap\mathbb Z\), and
\(h=\lfloor k/2\rfloor\) (or any integer \(1\le h<k\)). Keep
\(U=KM,\ K=\exp(iN\tau\,{\rm Op}_N(g)),\ \tau=10^{-80}\),
\(A=U^*-\overline{z_1}I,\ z_j=\tau_N(U^j),\ \tau_N={\rm Tr}/N\),
and \(\alpha_X\) as in R1 using the **same centered integer lift**
\(A^\#=\sum_{n\in\mathcal D_N}a_n E_n\) at every character.
Write \(e(a)=\exp(2\pi i a),\ J(x,y)=(y,-x),\ T=L^{-t}\),
\(L=\left(\begin{smallmatrix}3&-4\\-2&3\end{smallmatrix}\right)\),
\(\lambda=3+2\sqrt2\). For any \(\ell\in\mathbb Z^2\) put
\(d=J\ell,\ b=-d,\ r_*=\min(h,k-h)\). There is an explicit unitary
\(B_{N,\ell}\), independent of k and h, such that
\[
 \begin{split}
 P_{m,h}(\ell)&=N^{-2}\sum_{X,Y\in G_k}
   e(\ell\cdot J L^h(Y-X))\overline{\alpha_X}\alpha_Y\\
   &=|\tau_N(B_{N,\ell} U^k A)|^2+O(|\ell|\lambda^{-r_*}),\\
 \|B_{N,\ell}-D_b\|_{\rm op}&\le C|\tau||\ell|,\qquad
 B_{N,L\ell}=U B_{N,\ell} U^{-1},\qquad B_{N,0}=I.                 \tag{J1}
 \end{split}
\]
Here \(D_v=(-1)^{v_1v_2}W_v\) uses the raw modular Weyls. The
absolute difference of square roots in J1 satisfies the same error.
In particular the identity applies directly to the **signed**
geometric Fourier coefficient, which is nonnegative before deletions.
The right trace is
\(\tau_N(B_{N,\ell}U^m)-\overline{z_1}\tau_N(B_{N,\ell}U^{m+1})\).
The constants in J1 are uniform in the integer mode and in N. The
classical approximation below will only require each mode fixed.

## J2. The lifted return profile and its exact gauges

Put \(P_s,P_u\) for the stable and unstable real spectral projections
of T. The decaying two-sided sequence
\[
 \theta_t^\infty=
 \begin{cases}
  T^t P_u d,&t<0,\\
  -T^t P_s d,&t\ge0
 \end{cases}
 \quad\text{satisfies}\quad
 \theta_t^\infty=T\theta_{t-1}^\infty-d{\bf1}_{t=0},\qquad
 |\theta_t^\infty|\le C|\ell|\lambda^{-|t|}.                       \tag{J2}
\]
Let \(\theta_i=\sum_{j\in\mathbb Z}\theta^\infty_{i-h+jk}\).
This is a periodic **real lift** with
\(\theta_i=T\theta_{i-1}-d{\bf1}_{i=h}\) for \(1\le i\le k\).
Consequently
\[
 (T^k-I)\theta_0=T^{k-h}d,\qquad
 ((L^k)^t-I)\theta_0=-(L^h)^t J\ell .
\]
Thus \(\theta_0\) is compatible and
\(\chi_{\theta_0}(Y-X)=e(\ell\cdot J L^h(Y-X))\) in (B4),
with the sign for **conjugated X, unconjugated Y**. The square root
of \(P_{m,h}\) is the absolute normalized fibre trace in B4 with
insertion \(A^\#\). This exact Fourier identity does not allow one
to replace that insertion by the centered adjoint of a new map.

Use the periodic comb gauge for each indicated lift, with
\(W_n^\theta=e((J\theta)\cdot n/N)W_n\), as in (C6) of the
centered clock theorem. The bare inter-fibre unitary from
\(\theta_{i-1}\) to \(\theta_i\) takes \(W_n^{\theta_{i-1}}\)
to \(W_{Tn}^{\theta_i}\) by plane covariance. Since \(JT=LJ\),
\(T^t L=I\) and \(J\theta_i=LJ\theta_{i-1}+\ell{\bf1}_{i=h}\),
its adjoint action on the untwisted \(W_n\) is
\[
            W_n\longmapsto
            e((\ell\cdot Tn){\bf1}_{i=h}/N)\,W_{Tn}.
\]
Indeed \({\rm Ad}_{D_b}W_v=e((Jb)\cdot v/N)W_v\) and \(Jb=\ell\).
Therefore the bare matrix is a scalar times \(D_b^{{\bf1}_{i=h}}M\):
the ratio commutes with the full Weyl basis. This argument determines
the actual inter-fibre map up to a common scalar, **not** a different
phase for each insertion. Those scalars multiply into one unit scalar
which cancels in the modulus after applying B4. The gauges at dates
zero and k agree, since their real lifts are identical.

Define the translated kick on the untwisted fibre by
\[
   \kappa(\theta)=\exp\{iN\tau\,{\rm Op}_N(g(\cdot+J\theta/N))\}.
\]
Thus the full i-th step, up to its scalar, is \(X_i U\) with
\(X_i=\kappa(\theta_i)D_b^{{\bf1}_{i=h}}K^{-1}\).
It is the **output** fibre that sets the kick. At the initial fibre
\(A^\#\) becomes \(A_{\theta_0}=\sum a_n e((J\theta_0)\cdot n/N)W_n\).
By centered representatives and Weyl Parseval,
\[
 \|A_{\theta_0}\|_\tau=\|A\|_\tau\le1,\qquad
 \|A_{\theta_0}-A\|_\tau\le C|\theta_0|
                 \le C|\ell|\lambda^{-r_*},
 \quad \|D\|_\tau^2=\tau_N(D^*D).
\]
No factor equal to the number of modes is needed.

## J3. The clock-independent product

Define the ordered product, larger t on the left,
\[
 X_t^\infty=\kappa(\theta_t^\infty)D_b^{{\bf1}_{t=0}}K^{-1},\qquad
 B_{N,\ell}=\prod_{t\in\mathbb Z}^{\leftarrow}
              U^{-t} X_t^\infty U^t.                               \tag{J3}
\]
Duhamel and the finite Fourier sum give
\(\|\kappa(\theta)-\kappa(\theta')\|_{\rm op}
 \le C|\tau||\theta-\theta'|\).
Moreover \(\kappa(\theta+v)=D_v\kappa(\theta)D_{-v}\) for integer v.
Thus \(X_0^\infty=D_b\kappa(\theta_0^\infty-b)K^{-1}\);
all other factors differ from identity in norm by
\(O(|\tau||\ell|\lambda^{-|t|})\). This proves norm convergence,
unitarity and the bound in J1. The exact product of the k steps is,
up to the scalar,
\[
 U^{k-h}\left(\prod_{t=1-h}^{k-h}{}^{\leftarrow}
             U^{-t} X_{h+t}U^t\right) U^h.
\]
The norm difference between the parenthesis and J3 is
\(O(|\tau||\ell|\lambda^{-r_*})\), since the profile omitted from
the product and the periodization error each sum to at most
\(C|\ell|\lambda^{-r_*}\). Replace the initial insertion by A with
the preceding normalized Hilbert--Schmidt error, then cycle using
\(UA=AU\). Cauchy--Schwarz gives J1 even for the square roots.

For \(\ell'=L\ell\) one has \(d'=Td\) and
\(\theta_t^{\infty\prime}=\theta_{t+1}^\infty+d{\bf1}_{t=-1}\).
The corresponding factors satisfy
\(X_{-1}^{\infty\prime}=D_d X_0^\infty\),
\(X_0^{\infty\prime}=X_1^\infty\,{\rm Ad}_U D_{-d}\),
and \(X_t^{\infty\prime}=X_{t+1}^\infty\) otherwise. Indeed
\(M D_v M^{-1}=D_{Tv}\) exactly, including the raw signs.
The two extra factors cancel in the ordered product. Reindexing
proves the exact covariance in J1, not just covariance modulo phase.
