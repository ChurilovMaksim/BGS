# A true near-full entropy compatible code with calibrated scalar energy and a growing relative moment ladder

Keep the original physical native $U_N=e^{iN10^{-80}A_N}M_N$, $N=41^n$, $B=L^{-T}$ with expanding eigenvalue $\lambda=3+2\sqrt2$, $H=\log\lambda$, and actual ordered Bloch returns $V_{\xi,m}$. There is no randomization of the physical map. Sources used directly are the adaptive actual local Fejér trace-energy theorem e97f243a, the near-critical holonomy HS channel theorem d77a9a9c, the exact chronological single-winding code 1d143f1f, and the sharp actual shifted-box moment theorem 6b1d2c85. The latter is the **unweighted sharp rectangle** theorem, not an extrapolation from the separate exponentially tapered source f6ebb98c.

Fix $0<a<b<\infty$ and $aN\le m\le bN$. Let $K=1+10^{-62}$ and
\[
 R=\lfloor N^K\log(2N)\rfloor,\quad
 g=\left\lceil2\log_\lambda R+(D_0+5)\log_\lambda\log(2N)+C_0\right\rceil,\quad
 G=\left\lceil2\log_\lambda R+(2D_0+10)\log_\lambda(2N)+C_1\right\rceil .
\]
Here $D_0>0$ is any fixed desired logarithmic channel accuracy and $C_0,C_1$ sufficiently large fixed coding guards as in 1d143f1f. Use $s=1+\lfloor(m-G)/g\rfloor$, the dates $t_i=(i-1)g$, and $j_0=\lfloor(t_1+t_s)/2\rfloor$. For independent uniform integer labels $k_i\in Q_R=[-R,R]^2\cap\mathbb Z^2$ form the **single actual compatible twist**
\[
 L_b=B^{-j_0}\sum_i B^{t_i}k_i,\qquad
 \xi=B^{\lfloor m/2\rfloor}u_m(L_b),\quad u_m(l)=-(B^m-I)^{-1}l\bmod 1.
\]
Write $\mathcal C_{N,m}$ for the resulting true subset of compatible twists. The coding proof of 1d143f1f gives injection of every tuple, including the unique all-zero tuple, and cardinality
\[
  |\mathcal C_{N,m}|=(2R+1)^{2s},\qquad
  \log|\mathcal C_{N,m}|=Hm-O_{a,b,D_0}\big(m\log\log N/\log N+\log N\big).     \tag{1}
\]
Uniform tuple counting therefore means genuine uniform counting on **distinct** actual twists. The radius is slowly inflated relative to the critical winding scale; it adds no entropy loss to this asymptotic count.

On this *same* near-full entropy code, with $y_\xi=\operatorname{tr}_N V_{\xi,m}$ and $M_r=\mathbb E_{\xi\in\mathcal C}|y_\xi|^{2r}$, the following hold uniformly at every actual clock in the stated corridor:
\[
 \mathbb E_{\xi\in\mathcal C}|\operatorname{Tr}V_{\xi,m}|^2
       =1+O\!\left(N^{-10^{-65}}+\frac{\log(2+\log(2N))}{\sqrt{\log(2N)}}\right)
       =1+o(1),                                                            \tag{2}
\]
\[
 \frac{M_{r+1}}{M_r}\le e^{-c e^{-D r}\log N},\qquad
 \mathbb P_r\{|y_\xi|\ge e^{-c e^{-D r}\log N}\}
                   \le e^{-c e^{-D r}\log N}\quad (1\le r\le c_*\log\log N).   \tag{3}
\]
Here $r$ may be real, $c,D,c_*>0$ are fixed constants of the actual sharp local theorem, and $\mathbb P_r$ is the **genuine normalized power tilt on this same code** with density $|y_\xi|^{2r}/M_r$. In particular, with some fixed $c_1,\sigma>0$,
\[
 \Pr_{\mathcal C}\{|\operatorname{Tr}V_{\xi,m}|\ge N^{1-\sigma}\}
       \le C N^{-2-c_1},\qquad
 \mathbb E_{\mathcal C}|\operatorname{Tr}V_{\xi,m}|^{2p}
       \le C_p N^{2p-2-\min(c_1,(2p-2)\sigma)}\quad(p>1\ {\rm fixed}).        \tag{4}
\]
An important distinction from the channel estimate of 1d143f1f is that the leading scalar second moment in (2) is calibrated **at the critical chronological spacing**. Multiplying that source's logarithmic $2\to2$ channel error by $N^2$ would not prove it. We instead use exact conditional actual twist shifts and positive sharp local scalar energy.

For completeness the actual $2\to2$ return channel estimate from that source also persists on this same code:
\[
 \left\|\mathbb E_{\xi\in\mathcal C}\operatorname{Ad}(T_\xi^*V_{\xi,m}T_\xi)-\Pi\right\|_{2\to2}
       \le \rho_N^s+C_{D_0}(\log N)^{-D_0}+O_{D_0}(N^{-D_0}),\qquad
       \rho_N=\|\Phi_R-\Pi\|_{2\to2}\longrightarrow0.                       \tag{5}
\]
Unlike (2)–(4), (5) uses the geometric chronological holonomy factorization and its conditional mean recursion. No second-moment unitary tensor design is asserted.

## Proof of the exact conditional second moment

We first derive a uniform sharp-square scalar refinement of the actual Fejér theorem, for every **compatible** background and arbitrary date. Fix $\eta\in X_m=\operatorname{Fix} B^m$, an arbitrary signed integer $t$, and a uniform $k\in Q_R$. The actual scalar of $V_{\eta+B^t u_m(k),m}$ is unchanged by cyclically rerooting the ordered physical return by $\lfloor m/2\rfloor-t$ steps, including all signs. This makes its actual compatible base $\eta'+v_m(k)$, where $\eta'=B^{\lfloor m/2\rfloor-t}\eta$ and
\[
 v_m(k)=-B^{\lfloor m/2\rfloor}(B^m-I)^{-1}k .
\]
On real lifts this is a balanced invertible real matrix with singular sizes comparable to $\lambda^{-m/2}$ uniformly for odd as well as even $m$ (the integer-half imbalance is bounded by $\sqrt\lambda$). Its determinant has absolute value $1/D_m$, $D_m=|\det(B^m-I)|=|X_m|$. The actual region
$\Omega=\eta'+v_m([-R,R]^2)$ is a parallelogram of fixed eccentricity and characteristic side length $h_*\asymp R\lambda^{-m/2}$ in a tiny translated flat-torus chart. It contains exactly the compatible points corresponding to $k\in Q_R$: translating by $\eta'$ preserves the group, the balanced map inverse sends every compatible point in the region to an integer, and the entire small region embeds without identifications. Thus its normalized group counting mass is $(2R+1)^2/D_m$, equal to its flat area times $1+O(R^{-1})$.

The original e97f243a positive kernel $\mathcal F_q=E_q\otimes E_q$, $q=\lfloor\lambda^{m/2}/(100N^K)\rfloor$, has exact normalized counting mass one, and uniformly on every torus translate
\[
  \mathcal F_q*\mu=1+O(N^{-10^{-65}}),\qquad
  \mu=D_m^{-1}\sum_{\xi\in X_m}|\operatorname{Tr}V_{\xi,m}|^2\delta_\xi .
\]
Its positive central lobe gives $\mu$-mass $O(q^{-2})$ on every coordinate square of side $1/q$. The square consequence of e97f243a (6), and positivity, therefore give on every axis-aligned square of side $u$ with $qu\ge1$:
\[
 \left|\mu(S)/u^2-1\right|
       \le C\big[N^{-10^{-65}}+\log(2+qu)/(qu)\big].
\]
Tile the small chart around the fixed-eccentricity parallelogram $\Omega$ by squares of side $u=\sqrt{h_*/q}$. The inscribed and covering square unions differ in area by $O(h_*u+u^2)$; positivity sandwiches $\mu(\Omega)$ between their masses. Since $q h_*\asymp\log(2N)$, the resulting relative error, including the exact normalized group mass versus area, is
\[
 O\left(N^{-10^{-65}}+\log(2+\log(2N))/\sqrt{\log(2N)}+R^{-1}\right).
\]
These estimates include atoms on boundaries by covering and interior square choices. A region crossing a chart seam is treated by its small real lift and periodic continuation. All constants are uniform in the compatible center, signed date, and corridor clock. Hence the conditional mean of the **actual** ordinary squared scalar for every such $\eta+B^t u_m(k)$ equals the right side of (2). There is no arbitrary unitary exterior approximation or terminal gauge rephasing in this argument.

## Lift to every independent pulse coordinate, then retain the whole physical code

The actual $u_m$ is additive and $B$-equivariant on integer windings. Thus the compatible code equals the true twist
\[
 \xi=\sum_i B^{\lfloor m/2\rfloor-j_0+t_i} u_m(k_i).
\]
After fixing all indices except any chosen coordinate $k_i$, its actual field is exactly
$\eta+B^{t}u_m(k_i)$ for a fixed compatible background $\eta$ and fixed integer date $t$. Applying the preceding uniform conditional mean (2) and then averaging proves (2) on the entire actual code. The same conditioning applies directly to the **sharp boundary-preserving** 6b1d2c85 (1),(2) on the full integer $Q_R$ (one coordinate at a time). Its assumptions require only a fixed compatible background and the complete unweighted rectangle; there is no condition on how many other pulse coordinates were revealed. In particular with $M_{r|{\rm others}}$ the previous moment in that fresh coordinate, its positive relative inequality is
\[
 M_{r+1|{\rm others}}\le a_N(r) M_{r|{\rm others}},\qquad
 a_N(r)=e^{-c e^{-D r}\log N}.
\]
Average this inequality to obtain (3) with the actual unconditional $M_r$. Its tilted-tail comparison is equivalently a linear bound on the unnormalized high-event $|y|^{2r}$ mass by $a_N(r)$ times the previous moment. Average that bound before dividing by the true unconditional $M_r$, which is positive by (2). The unweighted high-event version for $r=1$ likewise averages with its actual $M_1$; (2) then gives the first of (4), and splitting $|y|\ge N^{-\sigma}$ and its complement gives the second. There is no accumulated pathwise error, large-order denominator loss, or product of conditional probability gains in this reasoning.

Finally, 1d143f1f's geometric composition, injection, and conditional mean-vector recursion use the radius R only through its explicit $g,G$ guards and the traceless first-adjoint pulse mean norm bound $\rho\le1/8$. d77a9a9c (1) at the present inflation $R/N^K=\log(2N)+o(1)$ gives $\rho_N\to0$, hence supplies that bound for large N. The finite end guard and exact quadratic scalar seam estimates are unchanged, yielding (1),(5) at this slowly inflated radius. Notice that (2)–(4) did not require transfer of scalar moments via this approximate channel and are valid on the exact same physical return subset.

**Principal boundary.** The code has almost full limiting exponential entropy, not necessarily a positive fraction of the full compatible group. Zero twist is precisely the one all-zero code word and has weight $|\mathcal C|^{-1}$, exponentially small. The results describe the actual prescribed compatible subset and arbitrary fresh-coordinate conditioning, neither independent physical gates nor the individual original mark-free return at $\xi=0$. They give no strict full-pinned $V_N$ value, no fixed-order Haar scalar limiting law, and no Sine-2 conclusion.
