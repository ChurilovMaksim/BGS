# Chronological near-critical holonomy pulses as single actual compatible windings

Use the original literal physical map \(U=U_N\), \(\tau=10^{-80}\), \(N=41^n\), with exact dual Bloch bundle \(E_\xi\), base \(B=L^{-T}\), \(\lambda=3+2\sqrt2\), \(H=\log\lambda\), actual one-step transports \(V_\xi\), and physical fractional Weyls \(T_b:E_\xi\to E_{\xi+b}\) in TRACE1253. Write \(S_k(\xi),U_k(\xi)\) for its genuine stable and unstable homoclinic transports with respective unwrapped lifts \(s(k)=P_s^B k,\ u(k)=-P_u^B k=s(k)-k\). Both have the same target fibre, since \(k\in\mathbb Z^2\). The loop \(W_k(\xi)=S_k(\xi)^*U_k(\xi)\) is a unitary on \(E_\xi\); \(W_k=W_k(0)\). Put \(Q=\operatorname{Ad} U\). All statements below are about these actual unitaries and actual compatible twists. Independent choices of the **index labels** will be clearly specified; the original time evolution is not randomized.

**Geometric factorization.** Let \(R\ge2\), \(k_i\in[-R,R]^2\cap\mathbb Z^2\), \(t_1<\cdots<t_s\) any signed integer dates with \(t_{i+1}-t_i\ge g\). Define the single winding
\[
             L=\sum_{i=1}^{s}B^{t_i} k_i,\qquad
             Y=\prod_{i=1}^{s} (Q^{t_i}W_{k_i}),
\]
with smaller dates on the LEFT in this matrix product. If \(g\ge 2\log_\lambda R+C_0\) and \(g\ge1\), one has uniformly in the tuples and in the unbounded absolute dates
\[
 \|W_L-Y\|\le CsR^2(1+g)\lambda^{-g}.                                     \tag{1}
\]
This need not be small at maximal pulse count unless an additional spacing margin is paid.

**Nonaccumulating conditional mixing.** Let the \(k_i\) be independent uniform choices from the full common ordinary square \(Q_R\), where \(R=\lfloor b_* N^{1+10^{-62}}\rfloor\) and \(b_*\) is the fixed inflation from d77a9a9c for which the genuine holonomy channel \(\Phi_R=\mathbb E_k\operatorname{Ad}W_k\) has traceless induced HS norm \(\rho\le1/8\). The actual single-winding loop distribution satisfies
\[
 \left\|\mathbb E_{k_1,\ldots,k_s}\operatorname{Ad}W_L-\Pi\right\|_{2\to2}
              \le \rho^s+CR^2(1+g)\lambda^{-g},\qquad \Pi(X)=\operatorname{tr}_N(X) I.       \tag{2}
\]
Thus unlike (1), the channel error need NOT be multiplied by the number of pulses. It uses a conditional mean in the exact chronological construction, not a fictional independence of the resulting homoclinic matrices.

**True compatible-return code of almost full exponential entropy.** Fix \(0<a<b<\infty\), \(aN\le m\le bN\), and any fixed \(D>0\). Use
\[
 g=\left\lceil2\log_\lambda R+(D+5)\log_\lambda\log(2N)+C_0\right\rceil,\quad
 G=\left\lceil 2\log_\lambda R+(2D+10)\log_\lambda(2N)+C_1\right\rceil,
\]
\(s=1+\lfloor(m-G)/g\rfloor\), and \(t_i=(i-1)g\). Balance by \(j_0=\lfloor(t_1+t_s)/2\rfloor\), writing \(L_b=B^{-j_0}L\). Associate to each tuple the actual compatible twist \(\theta=-(B^m-I)^{-1}L_b\bmod1\), and the actual middle twist \(\xi=B^{\lfloor m/2\rfloor}\theta\bmod1\), using its small real representative described below. All tuples give **distinct** actual twists. Their number \(M\) satisfies
\[
 \log M=H m-O_{a,b,D}\left({m\log\log N\over\log N}+\log N\right).
\]
In the common true fractional-Weyl chart at the middle twists, the uniform return channel of this actual compatible subset obeys
\[
 \left\|\frac1M\sum_{\xi\ {\rm in\ code}}
  \operatorname{Ad}(T_\xi^*V_{\xi,m}T_\xi)-\Pi\right\|_{2\to2}
   \le \rho^s+C_D(\log N)^{-D}+O_D(N^{-D}).                                  \tag{3}
\]
The bound is on the physical matrix channel, not on all scalar trace moments at the precision obtained. A larger spacing \(g=\lceil 2\log_\lambda R+(2D+10)\log_\lambda(2N)+C_0\rceil\) gives a positive fixed exponential entropy fraction and instead error \(O_D(N^{-D})\) in (3); in this version (1) is also \(O_D(N^{-D})\) at \(s=O(N/\log N)\). For sufficiently large fixed \(D\) the ordinary Choi reshuffle tariffs of d77a9a9c then give a full first-moment trace-coordinate Gram and diamond approximation on that actual sparse compatible subset. No second-moment unitary design or higher tensor gap at growing degree is asserted, and **none** of these estimates bounds the distinguished zero-twist trace by \(o(N)\).

## 1. Mixed base increment for the actual holonomies

In the unwrapped true fractional chart put \(a(y)=T_{-By}V_yT_y\) on \(E_0\). TRACE1253 (2) identifies it with a translated native kick and the fixed metaplectic. Its finite Fourier symbol coefficients have \(p\)-th derivatives in any real base directions measurable with absolute sum \(O_p(N^{-p})\), since their phases are linear in \(By/N\); the finite support is fixed. Exact unitary Duhamel for \(\exp(iN\tau A_y)\) gives, uniformly in *all* real lifts \(y\),
\[
 \|Da(y)\|\le C\tau,\qquad \|D^2a(y)\|\le C(\tau/N+\tau^2).                     \tag{4}
\]
The second bound is the sum of the direct differentiated generator term and the twice integrated product of two first derivative terms. The same holds for the fixed-chart inverse \(a_-(y)=T_{-B^{-1}y} V_y^{[-1]}T_y\) by the exact reverse formula (or \(a(B^{-1}y)^*\)). Constants include the fixed norm of \(B^{\pm1}\).

Let \(A^{[j]}(y)=T_{-B^j y}V_y^{[j]}T_y\) for signed integer times, i.e. the ordered product of the preceding fixed-chart matrices. The factors' intermediate fractional charts cancel exactly. For a finite stable comparison \(S_s^{[J]}(x)=V_{x+s}^{[J]*}T_{B^J s}V_x^{[J]}\), the exact Weyl product and symplectic covariance give
\[
 T_{-x}T_{-s} S_s^{[J]}(x)T_x=A^{[J]}(x+s)^* A^{[J]}(x).
\]
There is no lost scalar: the initial triple \(T_{-x}T_{-s}T_{x+s}\) and middle triple \(T_{-B^J(x+s)}T_{B^Js}T_{B^Jx}\) have opposite symplectic phases. The same identity holds for the unstable comparison with \(u\) and time \(-J\). Denote the limits of these relative maps by \(R_s(x)\) and \(R_u(x)\). The actual stable/unstable tail norm is at most \(C\tau |s|\lambda^{-J}\) or \(C\tau|u|\lambda^{-J}\) by TRACE1253 §2. For the actual loop the exact chart identity is
\[
 T_{-x}W_k(x)T_x=R_{s(k)}(x)^*
                  \big(T_{-x}T_{-s(k)}T_{u(k)}T_x\big)R_{u(k)}(x).              \tag{5}
\]
The middle matrix is a scalar times the genuine zero-fibre \(T_{-k}\), and its scalar changes from its value at \(x=0\) by at most \(C|k||x|/N\). This checks the ordinary physical half-shift phase for the whole loop, including unwrapped integer labels.

Suppose now that \(x\) is a small **real stable-line displacement** with \(|x|\le1/2\) in a fixed adapted norm. For the stable relative map, use the displayed finite-product identity and positive-time contraction of \(B^r x\) in (4), followed by the uniform tail. This gives
\[
 \|R_{s(k)}(x)-R_{s(k)}(0)\|\le C\tau |x|.
\]
For the unstable map use \(P_j(y)=A^{[-j]}(y)\), \(a_j(y)=a_-(B^{-j}y)\). In the relative product \(P_j(x+u)^*P_j(x)\) the next appended factor, on the right, is exactly
\[
 E_j(x)=P_j(x)^* G_j(x,u) P_j(x),\qquad
 G_j(x,u)=a_j(x+u)^* a_j(x).
\]
Here \(B^{-j}u\) contracts and \(B^{-j}x\) expands. For fixed real \(d\), the derivative in \(y\) of \(a_-(y+d)^*a_-(y)\) is bounded by \(C(\tau^2+\tau/N)|d|\): the derivative at \(d=0\) is zero by unitarity, and the difference is bounded by the second derivative in (4) and the product of two first derivatives, using the fundamental theorem of calculus along \(d\). Thus
\[
 \begin{split}
 \|G_j(x,u)-G_j(0,u)\|&\le C(\tau^2+\tau/N)|x||u|,\\
 \|P_j(x)-P_j(0)\|&\le C\tau\lambda^j |x|,\qquad
 \|G_j(0,u)-I\|\le C\tau\lambda^{-j}|u|.
 \end{split}
\]
In conjugating \(G_j(0,u)\), first subtract its identity component, so the last two estimates multiply, rather than producing a large pure-base error. Therefore \(\|E_j(x)-E_j(0)\|\le C(\tau^2+\tau/N)|x||u|\) for each date. Compare the finite products by telescoping over \(0\le j<J\), and then use the two exact unstable tails, each \(\le C\tau|u|\lambda^{-J}\). Taking \(J=\lceil\log_\lambda(1/|x|)\rceil\) yields
\[
 \|R_u(x)-R_u(0)\|\le
  C |x||u|(\tau+(\tau^2+\tau/N)(1+\log(1/|x|))).
\]
For \(x=0\) take the identity directly. Combining with (5), using \(0<\tau<1\) and \(|s(k)|+|u(k)|\le C|k|\), proves the uniform *stable-line* base modulus
\[
 \|T_{-x}W_k(x)T_x-W_k\|
 \le C(1+|k|)|x|(\tau+N^{-1})(1+\log(2/|x|)).                                 \tag{6}
\]
No differentiation of the nonlinear classical conjugacy, independent scalar gauge, or bound on the large absolute times of a boosted loop is required.

## 2. Exact descending chronology, and the conditional channel recursion

By exact covariance \(W_{B^t k}=Q^tW_k\), a simultaneous shift of all \(t_i\) simply conjugates both \(W_L\) and the proposed right side of (1). We may begin with \(t_1\ge g\). Put \(l_i=B^{t_i}k_i\), \(s_i=P_s^B l_i\), and \(\zeta_i=\sum_{j>i}s_j\) on the real stable line. Use the actual same-leaf composition of TRACE1253 §6/TRACE1522, which composes unstable transports in descending order of the \(t_i\) starting from zero. It gives \(U_L(0)=U_{l_1}(\zeta_1)\cdots U_{l_s}(\zeta_s)\), with physical intermediate fibres \(E_{\zeta_i}\), since the unstable real lift modulo integers equals \(s_i\). All these stable representatives are small. Transport back to \(E_0\) at each seam with \(T_{\zeta_i}\) and \(T_{\zeta_i+s_i}\). The normalized factor is exactly \(\widetilde U_i=\widetilde S_i\,\widetilde W_i\) where
\[
 \widetilde S_i=T_{-(\zeta_i+s_i)}S_{l_i}(\zeta_i)T_{\zeta_i},\qquad
 \widetilde W_i=T_{-\zeta_i}W_{l_i}(\zeta_i)T_{\zeta_i}.
\]
All these intermediate fractional translations cancel in the entire product. Stable displacements are collinear, so their composition has no symplectic scalar; the actual stable comparison satisfies \(\|\widetilde S_i-I\|\le C\tau |s_i|\). The final normalized \(S_L(0)\) differs from identity by \(C\tau|\sum_i s_i|\le C\tau R\lambda^{-t_1}\) and \(W_L\) is the product of the \(\widetilde U_i\) followed by this final adjoint on the left.

For each i let \(x_i=B^{-t_i}\zeta_i\) on the same real stable line. The gaps give
\[
 |x_i|\le CR\sum_{j>i}\lambda^{-(t_j-t_i)}
                \le CR\lambda^{-g},\qquad |s_i|\le CR\lambda^{-t_i}.
\]
Exact fibre covariance of the actual loop gives
\(\widetilde W_i=A^{[t_i]}(x_i)(T_{-x_i}W_{k_i}(x_i)T_{x_i}) A^{[t_i]}(x_i)^*\).
The long product \(A^{[t_i]}(x_i)\) differs from \(U^{t_i}\) by at most \(C\tau |x_i|\), not a length times this number: its one-step comparison errors are summed along the actual geometrically contracting displacements of the real stable line. Apply (6) and \(|x|\log(2/|x|)\) monotone on \(0<|x|\le1/2\). With the above lower bound on \(g\), this proves
\[
 \|\widetilde U_i-Q^{t_i}W_{k_i}\|
       \le C R^2(1+g)\lambda^{-g}=:\epsilon.                                   \tag{7}
\]
Crucially each \(\widetilde U_i\) depends on \(k_i\) and only the already chosen LATER indices \(k_j,j>i\). Neither its exact target-chart factor nor its error depends on unchosen earlier labels. Telescoping the complete products, then the small final stable correction, gives (1); undo the initial time shift by global covariance.

For (2), given the later labels the fresh choice \(k_i\) is independent uniform in \(Q_R\). By (7), the conditional mean of \(\operatorname{Ad}\widetilde U_i\) differs in induced HS operator norm by at most \(2\epsilon\) from \(Q^{t_i}\Phi_R Q^{-t_i}\), whose traceless restriction norm is \(\rho\). Start from any normalized HS traceless \(X\) and write its exact random successive conjugations as \(X_s=\operatorname{Ad}\widetilde U_s(X)\), \(X_{i}=\operatorname{Ad}\widetilde U_i(X_{i+1})\) for earlier i. Every realization has norm one. Conditional expectation, followed by averaging over the later indices, therefore gives
\[
  \|\mathbb E X_i\|_2\le\rho\,\|\mathbb E X_{i+1}\|_2+2\epsilon .
\]
This is a norm bound on the vector mean, not on the mean vector norm (which is one). Iterating bounds the exact product's mean channel by \(\rho^s+2\epsilon/(1-\rho)\) on the whole traceless HS space. The final normalized stable correction costs at most \(C\tau R\lambda^{-t_1}\le C\epsilon\), even though it depends on all the choices; the global covariance shift preserves the norm. This proves (2). The same argument would apply in a balanced tensor representation whose pulse channel were independently known to contract its invariant complement, with error multiplied by its number of unitary tensor legs. We have supplied only the one-adjoint gap actually available from d77a9a9c; no high-rank premise is asserted.

## 3. Injection, actual compatible returns and the critical spacing budget

For two distinct code tuples let \(d_i\) be their integer differences, \(\|d_i\|_\infty\le2R\), and \(i_0\) the largest date with \(d_{i_0}\ne0\). The quadratic irrational adapted eigencomponents of a nonzero integer vector have product bounded below by \(c>0\), by their exact quadratic norm integer (up to a fixed factor). Hence \(|(d_{i_0})_u|\ge c'/R\). All earlier contributions to the unstable component of the integer winding difference total at most \(CR\lambda^{t_{i_0}-g}/(1-\lambda^{-g})\), strictly smaller than its last contribution if \(C_0\) in the gap is large. Thus the integer tuple map is injective, including the zero tuple. Balancing all windings by \(B^{-j_0}\) preserves injectivity and gives \(|L_b|\le CR\lambda^{(t_s-t_1)/2+1}\), using two geometric endpoint sums, not a bound s times the largest term.

The shortest nonzero vector of the true winding period lattice \((B^m-I)\mathbb Z^2\) has magnitude at least \(c\lambda^{m/2}\) (again the quadratic irrational component-product lower bound as in TRACE1255 §4). The end guard \(m-(t_s-t_1)\ge G\) therefore makes every difference between two balanced windings strictly shorter than that shortest vector, so injection holds in the actual finite compatible twist group. The subsequent shift by \(B^{\lfloor m/2\rfloor}\) is a permutation of this group. Its small real representative has magnitude \(O(|L_b|\lambda^{-m/2})\) by the exact middle shift formula, valid for odd \(m\) up to an absolute factor \(\sqrt\lambda\); this tends to zero with the prescribed guard. No alternate winding alias is used.

For these growing balanced windings we need the sharper **operator** form of the exact finite/infinite comparison in TRACE1253 §2. Its stable/unstable tails and closeness of finite and infinite real seam lifts contribute \(C\tau |L_b|\lambda^{-m/2}\) (integer half clocks cost fixed constants). The two restored target-fibre fractional Weyl identifications have identical net shift \(u_m-s\), and their scalar ratio has error \(C|L_b|^2\lambda^{-m}/N\), by the explicit Weyl-product calculation just before (6) there. Thus retaining this sharper second term instead of enlarging it gives
\[
 \|W_{L_b,m}-W_{L_b}\|
 \le C\big(\tau |L_b|\lambda^{-m/2}
                      +|L_b|^2\lambda^{-m}/N\big)=O_D(N^{-D})
\]
with the stated \(G\). This is an operator comparison in the common zero fibre, with all scalar phases retained. The exact finite midpoint identity TRACE1255 (7), with \(j=\lfloor m/2\rfloor\) and the remaining half length \(m-j\), gives
\[
           T_\xi^* V_{\xi,m}T_\xi=U^j W_{L_b,m}U^m U^{-j}.
\]
It follows from the same common physical middle fractional translation identity (4) of TRACE1253 for odd as well as even clocks. By exact covariance \(W_{L_b}=Q^{-j_0}W_L\); all other displayed matrices are the same fixed unitaries for every tuple. Thus the averaged actual return channel in these real charts is obtained from the averaged channel in (2) by fixed unitary conjugations and a uniform \(O_D(N^{-D})\) operator replacement. This proves the claimed return transfer, including when a pathwise factorization error \(s\epsilon\) is too large.

At critical spacing the error in (7) is \(O_D((\log N)^{-D-3})\). The actual number of equal-weight distinct twists is \(M=(2R+1)^{2s}\). With \(s=1+\lfloor(m-G)/g\rfloor\), \(gH=2\log R+O_D(\log\log N)\), \(G=O_D(\log N)\), this gives the stated near-full entropy estimate and (3). At the larger spacing both \(s\epsilon\) and \(\epsilon\) are \(O_D(N^{-D})\), and the entropy fraction is bounded below by a fixed positive number depending on D (not approaching one as N grows for that fixed margin). At either spacing the pointwise return is still a unitary of the original twisted physical dynamics. The full box length cap and all constants are fixed for the literal \(\tau\); no averaging over coupling, clock, or modified map is used.

At critical spacing the 2→2 error cannot be multiplied by N² to claim a scalar covariance of order one, and independence of the chosen integers cannot be used to replace the actual physical zero fibre by its own random draw. Zero is one distinct member of the code, arising from the zero tuple; none of the established channel or entropy bounds controls this individual member. The original signed canonical V_N remains unevaluated.
