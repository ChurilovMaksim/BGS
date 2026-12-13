# A physical two-generator adjoint gap with sharp logarithmic crossover

**BGS-TRACE-682.** For the literal physical family and one fixed
arithmetic prescription for a Weyl label, the two adjoint actions
have a uniform joint gap on traceless matrices; no operator-norm
hypothesis on those matrices is used. On the seven-power tower
the prescription sits on the same deterministic split orbit as
[TRACE-678](physical_native_sparse_split_orbit_echo.md).
The weak-kick / finite-size crossover is sharp up to absolute
constants, including zero kick. A broader finite-band criterion
is given in the [generic companion](physical_native_generic_two_generator_gap.md).

Let \(\mathcal Q=\operatorname{Ad}_{U_N}\), \(\mathcal Z=\operatorname{Ad}_{T_v}\).
The gap is
\[
  \inf_{\operatorname{tr}_N P=0,\ \|P\|_2=1,\ |\alpha|=|\beta|=1}
       \big(\|\mathcal QP-\alpha P\|_2^2+
               \|\mathcal ZP-\beta P\|_2^2\big).                    \tag{G1}
\]
Its effective lower bound for the literal symbol is \(10^{-20}\tau^2\)
for odd \(N\ge10^8\) coprime to 151, \(0<|\tau|\le10^{-25}\).
As \(a=|\tau|+N^{-1}\to0\), it has sharp order \(\log^{-2}(1/a)\)
for this detector, both with arbitrary phases and with both phases fixed
to one. In particular the lazy channel \((I+\mathcal Q+\mathcal Z)/3\)
contracts normalized Hilbert--Schmidt norm uniformly at fixed nonzero
coupling on trace zero. This statement concerns the lazy average with
identity, not the directed two-term average.

For \(P=U_N^m\) put \(p_0=|\operatorname{tr}_N P|^2\). The effective
bound applies to the normalized traceless part of P with \(\alpha=1\),
giving for every integer \(m\)
\[
 \left|\operatorname{tr}_N(T_v P T_v^*P^*)-p_0\right|
   \le (1-\delta)(1-p_0), \qquad
 \delta=10^{-20}\tau^2/2.                                          \tag{G2}
\]
Indeed minimize the second residual over the unit phase; its squared
minimum on an HS-unit input is \(2-2|\langle X,\mathcal ZX\rangle|\).
The same bound for all traceless members of the physical commutant
gives a spectral gap at least \(\delta\) from both ±1 for the symmetric
part of the bistochastic single-displacement transition matrix
in any physical eigenbasis. The existence of a scalar recurrence for
the bare map is compatible with the sharp adjoint gap at \(\tau=0\).
No bound on the scalar trace, spacing, or local spectral law is inferred.

## Effective proof at the literal symbol

Let N be odd, \(N\ge10^8,\ (N,151)=1\). Take the zero-character
operator \(U=KM\) with the actual ordinary midpoint symbol g and bare
matrix M of [FM-001 §1](fixed_model_symmetry_theorem.md),
\(K=\exp(i\tau N\operatorname{Op}_N g)\). This proof works for every
real \(0<|\tau|\le10^{-25}\), in particular the literal \(10^{-80}\).
Use normalized Hilbert–Schmidt norm and
\(\langle X,Y\rangle=\operatorname{tr}_N(X^*Y)\). Write
\(e(x)=\exp(2\pi i x)\), \(q=151,\ w=(156,187),\ v=q^{-1}w\bmod N\),
\(Z=T_v,\ \mathcal Z=\operatorname{Ad}_Z,\ \mathcal Q=\operatorname{Ad}_U\).

## E1. Effective statement and conventions

For every traceless matrix P of normalized Hilbert–Schmidt norm one,
and all unit phases \(\alpha,\beta\),
\[
 \max(\|\mathcal QP-\alpha P\|_2,\|\mathcal ZP-\beta P\|_2)
                      >10^{-10}|\tau|.                              \tag{E1}
\]
Thus the squared two-generator gap in (G1) is at least
\(10^{-20}\tau^2\), and (G2) holds with
\(\delta=10^{-20}\tau^2/2\). This is a lower bound, not an optimality
claim. No limiting eigenvector argument or classical mixing is required.

Use ordinary Weyls \(W_k f(x)=e(k_q(x+k_p/2)/N)f(x+k_p)\)
and modular \(T_{a,b}=(-1)^{ab}W_{b,a}\). With
\([l,k]=l_p k_q-l_q k_p\),
\(W_lW_k=e([l,k]/(2N))W_{l+k}\).
On the centered square of N² labels they are an orthonormal basis;
keep integer lifts, with the exact Weyl signs if reducing.
The bare covariance is \(M T_x M^*=T_{Sx}\),
\(S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\);
for ordinary Weyls the action is by \(S^t\) since parity is preserved.
The actual symbol has 32 nonconstant frequencies \(\mathcal S\),
\(|l|_1\le9,\ |l_p|\le1,\ \sum|g_l|<2\).
Indeed the q-only labels have absolute frequency 1,2,5,6,7,8,9,
and the two sidebands have q-frequencies \(0,\pm1,\pm6,\pm7,\pm8\).
In particular
\(g_{e_1}=1/20-i/200,\ g_{e_2}=e^{-i\alpha_0}/200,
g_{e_1+e_2}=-e^{-i\alpha_0}/400\) in the physical angular convention.

## E2. Stable finite filters

Write \(L(k)=156k_q-187k_p\), choose \(tN=-1\bmod q\), and put
\[
  \mathcal Z W_k=\chi(k)W_k,\qquad
  \chi(k)=e(tL(k)/q)e(L(k)/(qN)).
\]
The 32 residues \(L(l)\bmod151\) are distinct and nonzero: include
zero as a label and use \(L(l)=5l_q-36l_p\bmod151\). A difference
has magnitude at most 162 for this latter formula. Value zero forces
equal labels by reduction modulo 5; values ±151 would require
\(|\Delta l_p|=2\), impossible modulo 5.

Define
\(d=S(100,116)=(764,548)\), \(\kappa(k)=764k_q-548k_p\),
\(\mathcal D=\operatorname{Ad}_{T_d}\).
For \(u=e_1,e_2,e_1+e_2\) put
\[
    \lambda=e(-\kappa(u)/N),\qquad
    \rho_l=\chi(l)e(\kappa(l-u)/N).
\]
For either \(\xi_l=\chi(l)\) or \(\xi_l=\rho_l\),
the 33 columns \(1,(\xi_l^h)_h\) on \(0\le h\le150\) have minimum
singular value at least \(1/2\), using normalized output \(\ell^2\)
and ordinary coefficient \(\ell^2\). Indeed the comparison columns
\(1,(e(htL(l)/q))_h\) are orthonormal, and the Frobenius norm
of the perturbation is at most
\[
 \sqrt{32}\,2\pi\,150(187\cdot9/151+764\cdot11)/N<0.46 .
\]
This holds also for Hilbert-space-valued coefficients by tensoring.
In particular, if a sequence has a representation
\(C+\sum_l \xi_l^h C_l\) of norm at most B at each h, each coefficient
has norm at most \(2B\). Also
\[
       |\rho_u-\lambda|=|\chi(u)-\lambda|
       \ge 4/151-2\pi(187\cdot2/151+764\cdot2)/N>0.02 .             \tag{E2}
\]

## E3. Absorbing the fixed-frequency remainder

Assume the maximum in (E1) is \(\varepsilon\le10^{-10}|\tau|\).
A word of length m in the two adjoint actions and inverses acts on P
by its corresponding product of phases up to error \(m\varepsilon\),
by telescoping. As \(Z^q=T_w=W_{187,156}\), put
\[
 V=U Z^q U^*=K W_aK^*,\qquad a=(873,1216)=S^t(187,156),\qquad
 V_h=\chi(a)^{-h}Z^h V Z^{-h}.
\]
The word \(V_h V_0^*\) has adjoint phase one and length at most
\(2h+2(q+2)\le606\) for \(0\le h\le150\). Thus
\(\|[P,V_h V_0^*]\|_2\le606\varepsilon\).

The generator of \(\operatorname{Ad}_K\) in time \(\tau\) is
\(\sum_l g_l D_l\) with
\[
                 D_l W_k=d_l(k)W_{k+l},\quad
                 d_l(k)=-2N\sin(\pi[l,k]/N).                     \tag{E3}
\]
For any given lifted expansion \(\sum b_k W_k\) use the cost
\(\sum(1+|k|_1)|b_k|\), submultiplicative and unchanged by adjoints
and by \(\mathcal Z\). Starting at a, the j-th shift has input
length \(\le2089+9(j-1)\le2100j\), so the sum of absolute multipliers
is below \(2\cdot2\pi\cdot9\cdot2100j<3\cdot10^5j\).
Consequently the j-th exponential term has cost at most
\(2100(j+1)(3\cdot10^5|\tau|)^j\).
The linear coefficient costs \(<10^{10}\), the tail after it
\(<10^{18}\tau^2\). Subtract \(V_0\) before multiplying by \(V_0^*\):
\[
 V_hV_0^*=I+\tau\sum_l g_l(\chi(l)^h-1)d_l(a)e(-[l,a]/(2N))W_l+R_h,
 \qquad \operatorname{cost}(R_h)\le10^{24}\tau^2 .                \tag{E4}
\]
Indeed \(\operatorname{cost}(V_0^*)<2200\); the tail constant is
bounded by \(2\cdot10^{18}\cdot2200+
2\cdot10^{10}(10^{10}+10^{18}|\tau|)\).

Set \(b=\max_i\|[P,W_{e_i}]\|_2\).
A Weyl label k is a scalar times a word of length \(|k|_1\) in these
generators and inverses, so the remainder commutator costs at most
\(10^{24}\tau^2 b\). Take commutators in (E4) and apply E2's first
filter, including the constant column. For \(i=1,2\),
\(|g_{e_i}d_{e_i}(a)|\ge4\cdot873/200>17\) by the elementary sine bound.
It follows that
\[
        17|\tau|b\le2(606\varepsilon+10^{24}\tau^2 b),
   \qquad b\le80\varepsilon/|\tau|<10^{-8}.                         \tag{E5}
\]
The factor b multiplying the remainder is essential.

Write \(R=M P M^*\) and let \(r_k\) be its centered Weyl coefficients.
Then \(r_0=0,\ \sum|r_k|^2=1\). In the centered Weyl expansion of P,
each coordinate's second moment divided by N² is at most \(b^2/16\)
by \(|e(x)-1|\ge4|x|\) on \([-1/2,1/2]\).
The bare action \(S^t\) has norm below 7 and reducing to centered
representatives can only shorten lengths. Hence
\[
           \sum_k |r_k|^2 |k|^2/N^2\le (49/8)b^2.                 \tag{E6}
\]

## E4. Twisted common outputs, with the exact sign

The identity \(S^{-1}w=95w-151(100,116)\) gives \(v+d=95 S v\bmod N\).
Therefore, with \(0\le h\le151\),
\[
 \mathcal Z^{-h}\mathcal D^{-h}R
     =\operatorname{Ad}_M\,\mathcal Z^{-95h}P
     =\beta^{-95h} R+O_2(95h\varepsilon).
\]
Here and below \(O_2(B)\) means norm at most B.
For \(\mathcal K_h=\mathcal Z^h\operatorname{Ad}_K\mathcal Z^{-h}
=\exp(\tau D_h)\), \(D_h=\sum_l g_l\chi(l)^h D_l\), we have
\[
  \mathcal K_h\mathcal D^{-h}R
     =\alpha\beta^{-94h}P+O_2((96h+1)\varepsilon).                 \tag{E7}
\]
The minus sign in the input twist uses \(v+d\), not \(v-d\).
Dropping this twist using (E5) would lose a factor \(1/|\tau|\).
The phase in (E7) will disappear only in quadratic expectations.

## E5. Finite angular observables and two commutators

For \(u=e_1,e_2,e_1+e_2\) take, respectively,
\[
 b_u(\theta)=-(\sin2\theta+\cos2\theta)/2,\quad
          (\sin2\theta-\cos2\theta)/2,\quad \cos2\theta/2.
\]
Extend homogeneously with value zero at zero. Put
\(B_u(x)=b_u(x)\eta(|x|/N)\), where \(\eta(t)=1\) for \(t\le1/8\),
zero for \(t\ge1/4\), and \(1-10s^3+15s^4-6s^5\), \(s=8t-1\),
in between. This is \(C^2\), with \(0\le\eta\le1\),
\(|\eta'|\le15,\ |\eta''|\le960\).
Set \(A_u W_k=B_u(k) W_{k-u}\) on centered labels, so \(\|A_u\|\le1\).
In any word with this factor and at most two shifts \(D_l\),
a nonzero term stays within \(|k|\le N/4+20\) at every intermediate
label: start at the multiplier's support and follow all shifts either
way. Thus no wrap or ordinary-half seam sign enters the following
commutator formulas. This argument concerns only the differentiated
observable, not a series truncation of the full kick.

The homogeneous angular functions satisfy
\(|\nabla b_u|\le2/r,\ \|D^2 b_u\|\le20/r^2\) for \(r=|x|>0\).
The product rule, using \(r/N\le1/4\) on the cutoff derivatives,
gives \(|\nabla B_u|\le6/r,\ \|D^2 B_u\|\le100/r^2\).
Also \(|d_l|\le\min(2N,60r),\ |\nabla d_l|\le60,
\|D^2d_l\|\le1600/N\). Write \(B=B_u\).
The first commutator is a single shift \(l-u\) of multiplier
\[
 C_l(k)=d_l(k)(B(k+l)-B(k))+(d_l(k)-d_l(k-u))B(k).
\]
It has modulus \(\le6000\): for \(|k|\le40\) use the two original
products, otherwise integrate first derivatives on the segments.
For \(r\ge40\), \(|x+tl|\ge3r/4\), so
\[
 |\nabla C_l(x)|\le 1.1\cdot10^5(1/r+1/N)
\]
by the product rule: the \(1/r\) coefficient is at most
\(60\cdot6\cdot9(4/3)+60\cdot100\cdot9(4/3)^2+120\cdot6\),
and the \(1/N\) coefficient at most 3200.
The commutator with \(D_{l'}\) then has multiplier
\[
 d_{l'}(k)(C_l(k+l')-C_l(k))+
 (d_{l'}(k)-d_{l'}(k+l-u))C_l(k).
\]
For \(|k|\ge80\) the C difference is at most
\(2\cdot10^6(1/|k|+1/N)\); use both bounds on the prefactor to get
a total below \(2\cdot10^8\). For smaller k the two undifferenced
products give \(2\cdot6000\cdot60\cdot91<2\cdot10^8\).
As \((\sum|g_l|)^2<4\),
\[
                 \|[[A_u,D_h],D_h]\|\le10^9.                    \tag{E8}
\]

## E6. Eliminate the twist without a zero-order loss

Fix u. For \(F_h=\langle\mathcal K_h\mathcal D^{-h}R,
A_u\mathcal K_h\mathcal D^{-h}R\rangle\), (E7) implies
\[
        |F_h-\langle P,A_uP\rangle|\le30000\varepsilon .
\]
As \(D_h\) is skew-adjoint, the second derivative of the conjugated
observable is bounded by (E8). Since \(\mathcal D W_k=e(\kappa(k)/N)W_k\),
conjugation by \(\mathcal D^h\) multiplies the shift \(-u\) by
\(\lambda^h\) and the shift \(l-u\) by \(e(h\kappa(l-u)/N)\).
Therefore the first-order Taylor formula is
\[
 F_h=\lambda^h\langle R,A_uR\rangle+
     \tau\sum_l g_l\rho_l^h c_l + E_h,\qquad
 c_l=\langle R,[A_u,D_l]R\rangle,\qquad |E_h|\le 10^9\tau^2/2 .
\]
Take \(F_{h+1}-\lambda F_h\) for \(0\le h\le150\); the zeroth order
term cancels exactly. Apply E2's second filter to the coefficients of
\[
        \tau\sum_l g_l(\rho_l-\lambda)\rho_l^h c_l
                   -(1-\lambda)\langle P,A_uP\rangle ,
\]
whose absolute value is at most \(60000\varepsilon+10^9\tau^2\).
Since \(|g_u|\ge1/400\), (E2) gives
\[
          |c_u|\le4\cdot10^4(60000\varepsilon/|\tau|+10^9|\tau|)
                  <1/4.                                          \tag{E9}
\]

## E7. Coercivity on every nonzero frequency

For \(k=(x,y)\in\mathbb Z^2\setminus\{0\}\) put
\[
 H(k)=\sum_{u=(a,c)} (ay-cx)(b_u(k+u)-b_u(k)),\qquad
                H(k)\le-2/5 .                                    \tag{E10}
\]
Here u runs through the three tests. To prove the inequality, write
\(s_u=a\sin\theta-c\cos\theta\). The first derivative terms sum to
\(-\sum s_u^2 b'_u=-1\), since
\[
 \sin^2\theta(-\cos2\theta+\sin2\theta)
 +\cos^2\theta(\cos2\theta+\sin2\theta)
 -(\sin\theta-\cos\theta)^2\sin2\theta=1 .
\]
For \(r=|k|\ge100\) the second derivative bound gives
\(|H+1|\le10(2+2\sqrt2)r/(r-\sqrt2)^2<0.51\).
For \(0<r<100\) the following is a complete integer certificate for
the 31,396 points. Take \(n_i(x,y)\) to be the i-th entry of
\((y^2-x^2-2xy,y^2-x^2+2xy,x^2-y^2)\),
\(d(x,y)=\max(1,2(x^2+y^2))\). For each x,y from −99 to 99 with
\(0<x^2+y^2<10000\), start \(p=0,\ t=1\); for each u in order put
\[
 A=(ay-cx)[n_i(k+u)d(k)-n_i(k)d(k+u)],\quad B=d(k)d(k+u),
 \qquad(p,t)\gets(pB+tA,tB).
\]
The maximum of \(5p+2t\) is zero, attained only at \((1,1)\);
the accompanying replay checks the equivalent exact rational comparison.

For \(l=u\), the commutator is diagonal with entry
\(d_u(k)(B_u(k+u)-B_u(k))\) since \(d_u(k-u)=d_u(k)\).
When \(0<|k|<N/10\) the cutoffs are one and the three entries sum to
at most \(-4\pi/5+540 |k|^2/N^2\). Indeed
\(|d_u(k)-2\pi(ay-cx)|\le30|k|^3/N^2\) by the cubic sine remainder,
and \(|b_u(k+u)-b_u(k)|\le6/|k|\) by the first derivative for
\(|k|>3\), or the sup bound otherwise. The remaining nonzero entries
sum in modulus to at most 18000, on mass at most \(100(49/8)b^2\)
by (E6). Since the coefficient at zero vanishes, the three diagonal
expectations sum to at most
\[
                  -4\pi/5+1.2\cdot10^7 b^2<-2.5 .
\]
This contradicts (E9) and proves (E1). The argument is for the prescribed
additional detector and the literal map; it is not a trace-decay estimate.

## Sharp logarithmic crossover

Use the same zero-character family and \(w,q,v,Z,U=KM\), and the notation and finite filters of
the effective proof above, §§E1–E4.
Only the fixed two interventions are involved. Let
\[
  g_N(\tau)=\inf_{P,\alpha,\beta}\big(
  \|\mathcal QP-\alpha P\|_2^2+\|\mathcal ZP-\beta P\|_2^2\big)
\]
where P is traceless of normalized HS norm one and both phases are
unit. For odd \(N\) coprime to 151, real \(\tau\), write
\(a=|\tau|+1/N\). Then, **uniformly as \(a\to0\)**, including \(\tau=0\),
\[
                g_N(\tau)\asymp(\log(1/a))^{-2}.                    \tag{C1}
\]
The same order holds with both phases fixed to one. The constants
here are existential. This is a joint weak-coupling and large-size
theorem, not an effective estimate at any particular nonzero fixed
coupling. E1 separately gives an effective bound at the literal coupling.

## C1. Upper bound

Let \(T=S^{\mathsf T}\), \(\lambda_*=3+2\sqrt2\),
\(m=\lfloor\frac12\log_{\lambda_*}(1/a)\rfloor\), and
\(k_j=T^j(151e_1)\), \(0\le j\le m\). These labels are nonzero and
distinct, and \(|k_j|\le C\lambda_*^m\le C\sqrt N\), so they represent
distinct orthonormal ordinary Weyls without wrapping for small a.
Take
\[
 P=\sqrt{2/(m+1)}\sum_{j=0}^{m-1}
            \sin(\pi(j+1)/(m+1)) W_{k_j}.
\]
It is traceless and has norm one. The sine recurrence with zero endpoint
values gives
\(\|\operatorname{Ad}_M P-P\|_2^2=2-2\cos(\pi/(m+1))\).
The root-of-unity factor of \(\chi(k_j)\) in E2 is one; hence
\(\|\mathcal ZP-P\|_2\le C\lambda_*^m/N\).
For \(R=\operatorname{Ad}_M P\) the exact kick generator
\(D=\sum_l g_lD_l\) of (E3) satisfies
\(\|DR\|_2\le C\lambda_*^m\), since each fixed shift is a signed
permutation times a multiplier bounded by \(C|k|\).
By unitarity \(\|\operatorname{Ad}_K R-R\|_2\le|\tau|\|DR\|_2\).
Both extra errors are \(O(\sqrt a)\), proving the upper bound at
\(\alpha=\beta=1\).

## C2. One-step transport and the first-exit maximum

Suppose the lower bound fails. Pass to a sequence with \(a\to0\) on
which both residual norms are \(\le\varepsilon=o(1/\log(1/a))\).
Use \(t=|\tau|\) below, independently of E2's modular integer t.
On the centered Weyl basis write \(\mu(k)=|p_k|^2\) for the probability
law of P and \(\nu(k)=|r_k|^2\) for that of R. They vanish at k=0;
\(\nu=T_*\mu\) with T taken modulo N. For any bounded diagonal
symbol f on the labels, with associated diagonal multiplier \(M_f\),
\[
 |{\mathbb E}_\mu(f(Tk)-f(k))|
       \le 2\varepsilon\|f\|_\infty+t\|[M_f,D]\| .                  \tag{C2}
\]
Indeed \(\mathcal QP=e^{\tau D}R\) is within \(\varepsilon\) of
\(\alpha P\); integrate the conjugated observable for one kick.
For \(T^{-1}\) use (C2) with \(f\circ T^{-1}\).
In particular for \(f(k)=G(k/N)\) with G Lipschitz on the torus the
commutator is at most \(C\operatorname{Lip}(G)\), since in each shift
its multiplier is \(d_l(k)(f(k+l)-f(k))\) up to the exact seam sign,
and \(|d_l|\le2N\). The inverse estimate changes only the constant.

A useful elementary device applies to a finite positive measure and
map J when the one-step error for bounded Lipschitz tests G is
\(\le C((\varepsilon+t)\|G\|_\infty+t\operatorname{Lip}(G))\).
For a fixed nonnegative Lipschitz f define
\(f_m=\max_{0\le i\le m} f\circ J^i\).
If \(\operatorname{Lip}(J^i)\le C\Lambda^i,\ \Lambda>1\), then
\[
  \int f_m \le (m+1)\int f + C_f(m(\varepsilon+t)+t\Lambda^m).
                                                                    \tag{C3}
\]
Use \(f_{j+1}\le f+ f_j\circ J\), \(\|f_j\|_\infty\le\|f\|_\infty\)
and \(\operatorname{Lip}(f_j)\le C\Lambda^j\operatorname{Lip}(f)\).
In particular the residual is paid only once per step, not once per
step per monitored time.

## C3. Rigid rational grid and macroscopic confinement

Let \(X=k/N\bmod1\), \(L_y(X)=y_1X_q-y_2X_p\).
For \(j=0,1,2\), conjugating \(Z^q=T_w\) by \(U^j\) gives
\(T_{S^j w}+O_{\rm op}(t)\). Indeed the fixed labels satisfy the
operator-norm kick error \(O(t)\) uniformly in N: apply (E3) to that
single label and integrate in time using the isometric conjugations.
The two approximate eigenrelations therefore imply
\[
   \|e(L_{S^j w}(X))-\beta^q\|_{L^2(\mu)}
                  \le C(\varepsilon+t) .                           \tag{C4}
\]
Here the adjoint word has length \(q+2j\) and phase \(\beta^q\);
operator-norm errors act boundedly on normalized HS space.
Since \(S^2w=6Sw-w\), multiplying the three characters gives
\(|\beta^{4q}-1|\le C(\varepsilon+t)\).
Thus \(4L_w(X),4L_{Sw}(X)\) are within \(O(\varepsilon+t)\)
of integers in mean distance. The matrix of these two forms before
the factor 4 has rows \((156,-187),(1216,-873)\) and determinant
\(4q^2\). Its inverse shows
\[
 {\mathbb E}_\mu \operatorname{dist}(X,\mathcal F)
                  \le C(\varepsilon+t),\qquad
 \mathcal F=(B^{-1}\mathbb Z/\mathbb Z)^2,\quad B=16q^2.            \tag{C5}
\]
Indeed round the two forms multiplied by 4 and apply the inverse;
the adjugate formula yields a point in the displayed grid.
The grid is invariant in both directions under T.

Fix a small \(r_0>0\) with
\(10(1+\|T\|+\|T^{-1}\|)r_0<1/B\).
If all \(T^i X,\ |i|\le m\), lie within \(r_0\) of \(\mathcal F\),
then the unique small displacements from their nearest grid points
obey the exact linear recursion \(y_{i+1}=T y_i\) on lifts. Indeed
the difference is in \(B^{-1}\mathbb Z^2\) and has norm \(<1/B\).
Projecting onto the two eigenlines at the endpoints gives
\(\operatorname{dist}(X,\mathcal F)\le C_0\lambda_*^{-m}\).
Use (C2)–(C3) in both directions, with
\(f=\operatorname{dist}(\cdot,\mathcal F)\),
\(\Lambda=\lambda_*\), and Markov's inequality. This proves
\[
 \mu\{\operatorname{dist}(X,\mathcal F)>C_0\lambda_*^{-m}\}
       \le C((m+1)(\varepsilon+t)+t\lambda_*^m).                   \tag{C6}
\]

Pass to a further sequence either with \(Nt\to0\) or with
\(Nt\ge c_*>0\). In the first case choose
\(m=\lceil\log_{\lambda_*}(C' N)\rceil\) with \(C'>B C_0\).
The right side tends to zero since \(\log(1/a)\sim\log N\).
But every nonzero label has distance at least \(1/(BN)\) from this
grid since \((N,B)=1\). This contradicts \(\mu(0)=0\).

In the second case \(t>0,\ \log(1/t)=\log(1/a)+O_{c_*}(1)\).
Fix A sufficiently large and write \(\delta=A t\).
Taking \(m=\lfloor\log_{\lambda_*}(1/\delta)\rfloor\) in (C6) gives
\[
 \mu\{\operatorname{dist}(X,\mathcal F)>C_1\delta\}
 +\nu\{\operatorname{dist}(X,\mathcal F)>C_1\delta\}
                     \le C/A+o_A(1).                              \tag{C7}
\]
Here \(\nu=T_*\mu\); enlarge \(C_1\) by a fixed factor.
In this proof \(o_A(1)\) tends to zero on the sequence for fixed A.
Constants C are independent of A unless indicated. We may assume
\(N\delta\ge A c_*\ge10\).

## C4. A localized commutator test

The following consequence of E2 and E4 works for arbitrary bounded
single-shift observables \(\mathcal A W_k=B(k)W_{k-u}\),
\(u=e_1\) or \(e_2\), with consistent Weyl signs.
Assume \(\|\mathcal A\|\le C\) and
\(\max_h\|[[\mathcal A,D_h],D_h]\|\le C/\delta^2\).
Then
\[
 \delta\,|\langle R,[\mathcal A,D_u]R\rangle|
                      \le C(A\varepsilon+1/A).                    \tag{C8}
\]
Indeed apply the exact twisted input (E7) and the difference
\(F_{h+1}-\lambda F_h\) of E6. The first-order coefficients of
\(\mathcal A\) and its commutator have the exact phases there because
their shifts are \(-u\) and \(l-u\). The filtered estimate is
\(t|\langle R,[\mathcal A,D_u]R\rangle|
\le C(\varepsilon+t^2/\delta^2)\); multiply by A. In particular
one does not first discard tails of R or divide a zeroth-order
filter error by t.

Use \(B(k)=e(-[u,k]/(2N))b(k)\) with b periodic modulo N.
This is consistent under all lift choices since the shift is left
multiplication by \(W_{-u}\) after a diagonal multiplier.
The diagonal entry is exactly
\[
 [\mathcal A,D_u](k)
      = iN(1-e(-[u,k]/N))\,\big(b(k+u)-b(k)\big).                   \tag{C9}
\]
The first and second commutator formulas of E5 can be used on all
integer lifts, with d and B taken there, since each factor is
consistent under the ordinary Weyl seam. We record two classes
with uniform bounds \(O(\delta^{-1}),O(\delta^{-2})\) for single
and double commutators.

* Macroscopic: \(b(k)=b_0((k/N-X_0)/\delta)\) in the torus chart at
  \(X_0\), extended by zero, for a fixed compact smooth bump.
  Derivatives of B of order j=1,2 are \(O((N\delta)^{-j})\).
  In E5 use \(|d_l|\le2N,\ |\nabla d_l|\le C,\ |D^2 d_l|\le C/N\).
  Then \(C_l=O(1/\delta)\), \(\nabla C_l=O(1/(N\delta^2))\), and
  the second commutator is \(O(1/\delta^2)\).
* Angular: \(b(k)=\chi_0(k/N)b_\delta(\arg k)\), taking zero at k=0,
  where \(\chi_0\) is a fixed smooth cutoff supported in the ball
  of radius \(2r_0\) about zero, one within \(r_0\), and
  \(\|b_\delta^{(j)}\|_\infty\le C_j\delta^{-j}\), \(j=0,1,2\).
  Extend by periodicity from the centered square. Nonzero terms do
  not wrap. At radius \(r=|k|\) the two derivative bounds on B
  are \(C/(r\delta), C/(r^2\delta^2)\) in the relevant chart.
  With \(|d_l|\le C r\), E5's product rule gives
  \(C_l=O(1/\delta),\ \nabla C_l=O(1/(r\delta^2))\) for \(r\ge40\)
  in this chart, and the second bound follows for \(r\ge80\).
  For smaller r bound the undifferenced products directly.
These estimates sum over the fixed shifts with bounded coefficients.
In particular \(\delta\) times (C9) is bounded everywhere.

## C5. No nonzero macroscopic center survives

Fix \(X_0\in\mathcal F\setminus\{0\}\); choose u among \(e_1,e_2\)
with \(e(-[u,X_0])\ne1\). Take the macroscopic bump of C4 equal to
\(b_0(y)=u\cdot y\) on \(|y|\le C_1+2\), supported in a slightly
larger fixed ball. On \(|X-X_0|\le C_1\delta\), (C9) multiplied by
\(\delta\) is exactly \(i(1-e(-[u,X]))\), since \(N\delta\ge10\).
This tends uniformly to the nonzero value at \(X_0\) for each fixed A.
It vanishes near the other centers for all sufficiently large N.
The exceptional mass from (C7) costs \(O(1/A)+o_A(1)\).
Therefore (C8) bounds the mass of this ball by
\(O_{X_0}(1/A)+o_A(1)\).
There are only finitely many centers. We conclude, enlarging the fixed
radius constant if necessary,
\[
   \nu\{|X|>C_2\delta\}+\mu\{|X|>C_2\delta\}
                         \le C/A+o_A(1).                           \tag{C10}
\]
The transfer to \(\mu\) uses \(T^{-1}\), which is torus Lipschitz.
Importantly, for points in the annulus where the fixed cutoff changes
we also retain the stronger bound \(O(\varepsilon+t)\) from (C5),
rather than just (C10).

## C6. Angular confinement

Take the cutoff \(\chi_0\) from C4 with \(0\le\chi_0\le1\).
Let \(\sigma\) be the angular measure of \(\mu\) weighted by
\(\chi_0(X)\), on the projective circle; k=0 has zero mass.
Its mass tends to one by (C10), sending A to infinity after the sequence.
Write J for the projective action of T.
For every Lipschitz angular G, in both time directions,
\[
 \left|\int(G\circ J^{\pm1}-G)d\sigma\right|
   \le C((\varepsilon+t)\|G\|_\infty+t\operatorname{Lip}(G)).        \tag{C11}
\]
To see this use (C2) for the diagonal
\(f(k)=\chi_0(k/N) G([k])\) (value zero at zero).
Its commutator is \(O(\|G\|_\infty+\operatorname{Lip}(G))\):
for \(r\ge20\) a fixed shift changes the angle by \(O(1/r)\)
and the cutoff by \(O(1/N)\), against \(|d_l|\le Cr\).
Use the sup bound near zero. The same holds for
\(f\circ T^{-1}\), whose support is still in a small ordinary chart.
In comparing \(f(T^{\pm1}k)\) with the angular test, changing the
cutoff costs \(O((\varepsilon+t)\|G\|_\infty)\) by (C5):
the two cutoffs agree on a fixed neighborhood of the grid because
T and its inverse permute the grid, fixing zero. Wherever the cutoff
at either end is nonzero there is no wrap of the corresponding
short lifted vector under that one linear step.

Use a fixed linear eigenbasis of T, writing a vector as \((u',s')\)
in these coordinates with expanding first axis. Set
\(p=u'^2/(u'^2+s'^2)\).
Then
\[
  p\circ J-p
   =(\lambda_*^4-1)p(1-p)/(1+(\lambda_*^4-1)p)
    \ge c\,p(1-p).
\]
Thus \(\int p(1-p)\,d\sigma=O(\varepsilon+t)\).
Take \(f=p(1-p)\) in (C3) for \(J,J^{-1}\) and
\(\Lambda=\lambda_*^2\); the projective Lipschitz bound follows
from the ratio of the two singular values, or the slope in
eigenbasis coordinates. Fix a positive threshold so small that its
sublevel consists of two narrow cones around the eigenlines, with
no one-step jump between them in either direction. On a segment
\(-m,\ldots,m\) staying in them the initial angle differs from an
eigenline by at most \(C\lambda_*^{-2m}\): follow the ratio \(s'/u'\)
backward in the expanding cone, or \(u'/s'\) forward in the contracting
cone. Choose \(m=\lfloor\log_{\lambda_*^2}(1/\delta)\rfloor\).
By (C3) and Markov the \(\sigma\)-mass farther than \(C\delta\)
from both eigenlines is \(O(1/A)+o_A(1)\). Hence, writing E for the
two projective eigenlines,
\[
    \nu\{\operatorname{dist}([k],E)>C_3\delta\}
                         \le C/A+o_A(1).                           \tag{C12}
\]
Indeed discard the fixed-cutoff exterior by (C10) and transport by T
in the chart; J has fixed Lipschitz constant.

## C7. A logarithmic escape observable removes the low modes

It is necessary to control angular increments on the lattice, not just
a continuous derivative. We prove
\[
       \mu\{0<|k|\le t^{-2}\}=o(1),\qquad
       \nu\{0<|k|\le c_4 t^{-2}\}=o(1)                             \tag{C13}
\]
for a fixed \(c_4>0\). Choose disjoint cones as in C6, shrinking
further so the expanding cone has \(|Tk|\ge2|k|\), the contracting
one \(|Tk|\le|k|/2\), with their respective images lying in slightly
larger disjoint cones. Choose a smooth angular sign s, equal to +1
on the expanding cone and its image, −1 on the contracting cone and
its image. For \(H=\log(1/t)\), use the diagonal function, zero at k=0,
\[
      f(k)=\chi_0(X)\,s([k])\min(\log |k|,3H).
\]
Its norm and its commutator with D are \(O(H)\) by the same
fixed-shift argument as (C11), since the extra log increment is
\(O(1/|k|)\) at large radius, including across the truncation.
Thus (C2) gives an \(o(1)\) expectation of \(f(Tk)-f(k)\).
Changing the output cutoff to the input cutoff costs
\(O(H(\varepsilon+t))=o(1)\) as in C6. In the remaining weighted
expectation, the complement of the two cones costs \(o(1)\)
as well: its \(\sigma\)-mass is \(O(\varepsilon+t)\) from the
fixed Lyapunov test. Inside the cones the sign is unchanged in
one step, so the signed truncated-log increment is nonnegative.
It is at least \(\log 2\) if \(0<|k|\le t^{-2}\), since
\(\log|Tk|\le2H+\log\|T\|<3H\) there and no wrap is possible
on the support of the input cutoff. The weighted low-frequency
mass tends to zero, proving the first assertion by (C10).
For the second, apply \(\nu=T_*\mu\) and use (C10) to disregard
wrap; take \(c_4=1/(2\|T^{-1}\|)\).

## C8. The final angular contradiction

Let \(u=e_1\). For each eigenline angle \(\theta_*\bmod\pi\),
choose a projectively periodic angular bump
\(b_\delta(\theta)=b_0((\theta-\theta_*)/\delta)\)
in its chart, summed over the two eigenlines with disjoint supports.
Here \(b_0\) is smooth compactly supported and equals its argument on
\([-C_3-2,C_3+2]\), with C3 from (C12) in the angular metric.
Use the angular observable of C4. Outside mass
\(O(1/A)+o_A(1)\), (C10), (C12), (C13) give
\[
   |k|/N\le C_2\delta,\qquad
   |\theta-\theta_*|\le C_3\delta,\qquad |k|\ge c_4 t^{-2}.
\]
Thus both radial cutoffs are one and the change of angle to \(k+u\)
has size \(O(1/|k|)=o_A(\delta)\); the linear part of the bump
applies at both points. Writing \(r=|k|\),
\[
 \delta (b(k+u)-b(k))=-\sin\theta/r+O(r^{-2}),\qquad
 iN(1-e(-[u,k]/N))=2\pi r\sin\theta+O(r^2/N).
\]
Consequently \(\delta\) times (C9) is
\(-2\pi\sin^2\theta+o_A(1)\) on that set. Both eigenlines have
nonzero sine, so its real part is uniformly negative there.
The exceptional set contributes only \(O(1/A)+o_A(1)\) by the
uniform commutator bound. This contradicts (C8) on taking first the
sequence limit and then A large. This proves (C1).

The argument uses only finite Weyl shifts, the two phase filters, the
bare hyperbolic matrix and a one-step bounded-observable estimate.
It does not infer a spectral law for U from this adjoint gap.
