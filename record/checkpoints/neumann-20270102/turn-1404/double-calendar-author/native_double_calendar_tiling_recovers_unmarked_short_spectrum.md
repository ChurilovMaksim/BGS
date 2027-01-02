# A double physical calendar tiling removes all aperture marks and recovers the unheated short spectral trace

Keep the notation and exact signed two-flag data of 1243d214. This result uses the native stable and unstable endpoints *as related by the very same map*, an identity not implied by mere localization bounds. Write $L_N=\log_\lambda N$, $\mathcal I_N=[L_N/2,2L_N]\cap\mathbb Z$, $0<h=1/N$, $G=G_{d,h}$, and $W=W_N$ of (1) there. For each fixed slip $d\ge1$ put
$$
 Z_{d,N}=\sum_{F^dX=X}\frac{A_X(N)}{\sqrt{|\det(I-DF_X^d)|}},
 \qquad A_X(N)=a_{d,X}(N)^{-1}.                                           \tag{1}
$$
This is the actual inverse-action semiclassical periodic-orbit sum, **without** an aperture, endpoint, auxiliary character, or multiplier mark. The exact unrestricted calibrated calendar identities are
$$
           \sum_{t\in\mathbb Z} W(t)=0,\qquad
           \sum_{t\in\mathbb Z} t W(t)= Z_{d,N}.                            \tag{2}
$$
In (2) extend only the *calibrated* expression to both signs of $t$ by the true closed-orbit cocycle; no extension of the physical asymptotic approximation to negative $t$ is made. Both series in (2) converge absolutely for each $N,d$. Each rooted orbit already has zero zeroth moment; the first identity on the stable shore in the second calculation requires the correct permutation of the rooted orbits.

At the unchanged fixed nonzero $\tau$, uniformly over the true Heisenberg-band clock, the original finite W6 quantities obey
$$
 \begin{split}
 \left|N\sum_{t\in\mathcal I_N}G(t)\right|&=O_d(N^{-.24}),&
 N\sum_{t\in\mathcal I_N}tG(t)&=Z_{d,N}+O_d(N^{-.23}),\\
 N^2\sum_{r,s\in\mathcal I_N} B_m(d;r,s)&=O_d(N^{-.48}),&
 N^2\sum_{r,s\in\mathcal I_N} rs\, B_m(d;r,s)&=
                   |\operatorname{Tr}U_N^d|^2+O_d(N^{-.23}).                \tag{3}
 \end{split}
$$
The final identity uses actual fixed-period, odd-level stationary phase separately from the calendar identities. Products concern the same orbit phase and same pin; no independent random phase or quantum smoothing is used. Even the original negative **unmarked half-threshold hinge** of 65ef97c7 (2) has a power-small total from the complete central block $\mathcal I_N^2$ of each fixed $d$ after its $m^2$ placements, despite the order-one individually opposite signed entries 1243d214 (4). The hinge claim below does not erase the complementary two-date indices or growing slips of the raw limit.

## 1. The two exact physical tilings

Orient the expanding eigenaxis consistently on the lifted torus (the positive cone is preserved); the stable orientation can likewise be kept fixed. Write the two true unstable outer displacements in the normalized chart at $Y$ as $-a_-(Y),a_+(Y)$, both $a_\pm>0$, and the stable ones as $-b_-(X),b_+(X)$. All such positive lengths are uniformly bounded above and separated from zero. The first condition in the original hard flag is a centered bare interval on that eigenaxis; its sharp next-step failure creates a shell with inner bare radius $\lambda^{-1}$ times its outer bare radius. These are precisely $-c_d U$ and $c_d V$ in bb7a85f5 §1, with $c_d=(1-\lambda^{-d})^{-1}$ **unchanged** across consecutive $t$. The physical endpoints are the normalized coordinates of the images of these bare points under the same structural conjugacy, with the compatible lifts. That conjugacy intertwines $L$ and $F$; in normalized true coordinates the axis maps exactly by $(u,s)\mapsto(R_1(Y)u,s/R_1(Y))$, from area invariance along each axis (bb7a85f5 §1, 11f97d1f §1). Therefore, at base $Y$ the two unstable inner radii are
$$
 a_\pm^{\rm in}(Y)=a_\pm(FY)/R_1(Y);
 \quad b_\pm^{\rm in}(X)=b_\pm(F^{-1}X)/R_1(F^{-1}X)                       \tag{4}
$$
on the stable side. For the latter, transport the previous *outer* stable point forward; for the former transport the current *inner* unstable point forward. Transporting both sides in the same temporal direction at their base is incorrect. Near chart transitions one can first move a fixed number of dates to the interior charts in bb7a85f5 (3) and then transport back; all endpoints are on compatible true lifted axes. Neither sign symmetry nor differentiability of $H$ is required.

For fixed initial $X$ put $Y=F^tX$, $v=N/R_t(X)$, $c=1-R_d(X)^{-1}>0$, and
$$
 D_X(t)=\int_{-v a_-(Y)}^{v a_+(Y)}
                \int_{I_s(X;c_d)}e(\epsilon cxb)\,db\,dx .
$$
Then the calibrated term of $W(t)$ for $X$ is *exactly*
$$
       \frac{A_X(N)}{\sqrt{R_d(X)}}\,[D_X(t)-D_X(t+1)].                   \tag{5}
$$
Indeed $v_{X,t+1}=v_{X,t}/R_1(Y)$, and (4) makes the next full unstable interval exactly the hole of the present shell after $x=va$. There is no $t$-dependent short phase. All bounds below are for bounded signs separated from zero and $c$ bounded away from zero. As $v\downarrow0$, $|D_X(t)|\le C v$. As $v\uparrow\infty$, first integrate in $x$; the two boundary phases give integrals of $e(\epsilon c A b)/b$ over each stable sign interval, where $|A|\asymp v$. One ordinary integration by parts on each such interval gives $|D_X(t)|\le C/v$. Since $v$ changes geometrically, (5), its first calendar moment, and $\sum_t D_X(t)$ are absolutely summable for each fixed $N,d$. The tails of $tD_X(t)$ vanish at either infinity. Telescoping and discrete summation by parts now give zero and $\sum_t D_X(t)$, respectively, with the scalar prefactor in (5).

For the latter sum it is essential to reindex at each fixed $t$ the complete rooted set by the **terminal** $Y=F^tX$. The quantities $A_X(N)$, $R_d(X)$, and hence $c$ are constant around a closed orbit: the one-dimensional periodic holonomy is conjugate under moving the cut, the $d$-step unstable product is cyclic. No multiplicity is divided out; periods properly dividing $d$ are included exactly as many times as they occur in $\mathrm{Fix}F^d$. At fixed $Y$ we have $X=F^{-t}Y$. In $D_X(t)$ change $x=v u$, $y=v b$. The Jacobian factors cancel and the phase is $e(\epsilon c u y)$. The unstable interval is now the *fixed full* $[-a_-(Y),a_+(Y)]$; the $y$ intervals are the two stable shells $v_{X,t} I_s(X;c_d)$. By (4) their inner endpoint is the next shell's outer:
$$
 v_{X,t} b_\pm^{\rm in}(X)=v_{F^{-1}X,t+1}b_\pm(F^{-1}X).
$$
They tile the entire real line apart from zero and immaterial endpoints. At both infinities the series by complete shells is absolutely convergent, as already proved; the following *integral after projection to $y$* need only converge as an improper Fourier integral. For $a,b>0$ the kernel
$$
 K(y)=\int_{-a}^{b}e(\epsilon c u y)\,du
 =\frac{e(\epsilon c b y)-e(-\epsilon c a y)}{2\pi i\epsilon c y}
$$
is bounded at zero and has convergent one-sided integrals at both infinities by Dirichlet, with tails $O(1/|y|)$. Its full integral is $1/c$ for either orientation: multiply by $e^{-\pi\delta y^2}$, integrate first in $y$, and take $\delta\downarrow0$ in $\int_{-a}^b\delta^{-1/2}e^{-\pi c^2 u^2/\delta}du$. The damping has the same limit as the convergent improper integral by one integration by parts using its bounded tail primitive. This proof neither integrates a nonabsolutely convergent two-dimensional oscillatory kernel by unrestricted Fubini nor assumes symmetric endpoints. Consequently each terminal root contributes exactly $A_Y(N)/[\sqrt{R_d(Y)}(1-R_d(Y)^{-1})]$ after the reindexing. For this area-preserving map $|\det(I-DF_Y^d)|=R_d(Y)(1-R_d(Y)^{-1})^2$. This proves both identities (2).

## 2. Truncation, the true spectral trace, and the original signed hinge

At $t$ immediately below the lower edge of $\mathcal I_N$, uniformly $v_{X,t}\gtrsim N^{.499}$; just above its upper edge $v_{X,t}\lesssim N^{-.999}$, by $|\log R_1-H|<10^{-5}$. On successive exterior dates geometric decay gives
$$
 \sum_{t\notin\mathcal I_N}(1+|t|)|W(t)|=O_d((1+\log N)N^{-.499}).
$$
The field estimate of 1243d214 (2) therefore gives the first line of (3) (the single logarithm is absorbed in the stated margin). In the second line retain bd53b09d (2), its common positive $b_{m,h}=1+O(N^{-1})$, and sum its scaled entrywise remainder. For weights $1,rs$ this costs at most $O_d((1+\log N)^6N^{-1+2(1-\beta)})+O_M(N^{2-M}(1+\log N)^4)$, negligible at the claimed rates. The field zeroth moment is squared; the first moment is bounded for fixed $d$. This proves the second line with $|Z_{d,N}|^2$.

For precision, identify this last sum with the **actual quantum fixed-date trace** only for fixed $d$. The odd-comb four-branch grid Poisson calculation in b2548fd4 §3 applied to symbol $1$ gives the determinant half-density and an $O_d(N^{-1})$ error. Its full critical Hessian has signature $-d$ at every orbit (6e123dff): each physical one-step Hessian in the consecutive positions is negative definite ($a_i,d_i>2$, $b_i<-3$ for the packet map), including the repeated coordinates at $d=1,2$. Hence the remaining principal Maslov and overall metaplectic scalar is the same at every root.

Here is an explicit calibration of its ordinary actions with the W6 inverse scalar of (1), including odd deck signs at every fixed $d$. For the bare $L=(\begin{smallmatrix}3&-4\\-2&3\end{smallmatrix})$, along a lifted edge $z=(q,p)$ to $Lz=(q',p')$ the primitive in $p\,dq$ is $S(Lz,z)=(q'p'-qp)/2=-(3q'^2-2q'q+3q^2)/8$. Translating the input by an integral $h$ changes this primitive modulo integers by $(Lh)_p q'-h_p q$: expand the quadratic, use symplectic invariance to cancel the mixed terms, and use $L\equiv I\bmod2$ for the integral half-parity remainder. The raw local branch has input $(q_j+r_j,p_j+i_j)$ and output $(q_{j+1},p_{j+1}+o_j)$ with $r_j,i_j,o_j$ integral (choose the unique residue $0\le r_j<4$ giving the actual momentum). Its stationary Poisson integer at the next shared vertex is $o_j-i_{j+1}$. On summing the comparison between each local edge and one globally propagated lift, all intermediate $(Lh)_p q'-h_p q$ terms cancel against these Poisson integers modulo one. More explicitly if the global momentum lift at vertex $j$ is $p_j+\ell_j$, its discrepancy at the incoming end of this edge is $\ell_j-i_j$; at the output it is $\ell_{j+1}-o_j$. Thus the sum of the global edge actions equals the sum of the local actions minus the Poisson pairing plus the remaining $w_p q_0$, where $w=(L^d-I)X$ is the final deck. The global unwrapped sum telescopes. Subtracting $w_p q_0$ gives precisely $(w_qw_p+\sigma(w,X))/2\bmod 1$, $\sigma(w,X)=w_q X_p-w_p X_q$. This is the odd W6 refinement c505c550 (2); no varying half sign may be left in the amplitude.

Continuation to the literal kick preserves this equality up to the single orientation convention: it is the closed action for the same packet map $\phi_{-a}^{\tau/(2\pi)}\circ L$ in both sources. On a continuous branch the variational endpoint terms cancel cyclically, including the final deck term (179051c3 §2). The ordinary Hamilton--Jacobi derivative is $+a/(2\pi)$ on each kick and agrees with the same $p\,dq$-action variation in the closed prequantum transport; the inverse endpoint field conjugates this entire action, not selected roots. The closed orbit and deck continue since hyperbolicity persists. This proves that $|Z_{d,N}|=|\mathrm{Tr}U_N^d|+O_d(N^{-1})$, where either overall orientation gives the same conclusion. Both sides are bounded at fixed $d$, proving (3). In particular $d=1$ reads the literal first form factor, including its nonzero known tower oscillations, from the original hard-flag data without an angular twist. The orbit sum itself is an exact output in (2); it is not asserted to equal the spectral trace exactly at finite $N$.

Finally use the true normalized profile $a_{N,d}$ of 65ef97c7 (1)–(2). It need not agree in phase, or exactly in amplitude, with $G$. On this central block its **pair product** agrees exponentially well with the same finite $B_m(d;r,s)$ by the original prescribed-flags comparison at $k=\lfloor m/2\rfloor$. For $|j|\le C\log N$ and $j\le L_N-d+1$ the original hinge $(r+s-d-j+1)_+$ is just $r+s-d-j+1$ throughout the block. With $P=N\sum G$, $Q=N\sum tG$ the main weighted total after $N^2$ scaling is
$$
 b_{m,h}\{2\Re(Q\overline P)+(1-d-j)|P|^2\}=O_d(N^{-.24}).
$$
Here $Q=O_d(1)$ from the exact first moment; the remainder is still negligible with the logarithmic weight. Since $m/N$ stays between fixed positive constants, the original $m^2$-placement subtotal has the same power bound. This includes both exact half thresholds $j=0,1$ at clocks of the appropriate parity. It is not the complete unmarked union over $d,r,s$ and does not settle the BGS normalization.

## 3. Uniform genuinely growing slips for the calendar mechanism

The calendar portion is not restricted to bounded $d$. Uniformly for $1\le d\le L_N/10$, (2) stays exact, with the following genuine tower estimates:
$$
 \begin{split}
 N\sum_{\mathcal I_N} G &=O(N^{-.19}),\qquad
 N\sum_{\mathcal I_N}tG=Z_{d,N}+O(N^{-.18}),\\
 N^2\sum_{\mathcal I_N^2}B_m &=O(N^{-.38}),\qquad
 N^2\sum_{\mathcal I_N^2}rs\,B_m=|Z_{d,N}|^2+O(N^{-.13}).                 \tag{6}
 \end{split}
$$
At $j=0,1$, even the **sum over every such $d$** of the absolute values of its signed fixed-$d$ central-block physical hinge subtotal after $m^2$ placements is $O(N^{-.12})$. We do *not* substitute the quantum trace for $Z_{d,N}$ in (6) by appealing to a fixed-period stationary phase theorem with uncontrolled constants.

Indeed the branch arguments (1)–(7) of 1243d214 have no exponential-in-$d$ loss per root in this range. The hard axes have $1\le c_d\le(1-\lambda^{-1})^{-1}$. All normalized boxes are bounded uniformly: through the $d$ iterates the starting unstable scale is smaller by $R_d^{-1}$ than the final one and stable lengths only contract; the middle bare input, output widths are exactly those in bb7a85f5 §1 with extra factors $\lambda^{-d}$, not $\lambda^{+d}$. The 11f97d1f (4) true face derivative uses $R_d^{-1}\le1/5$ and fixed-size bounds, so even the high-frequency constant is uniform. The original bd53b09d one-endpoint imaginary correction is $O((d+t+\log N)/N)$ times the positive one-endpoint prefactor. The one-step expansion and its inverse are uniform. The entire sum of root prefactors is bounded by
$$
 \#\mathrm{Fix}(L^d)\exp[-(H-10^{-5})d/2]\le
 \exp[(H+10^{-5})d/2]\le N^{.050001}.
$$
Thus the per-root $\ell^1$ error $O(N^{-.2425})$ (1243d214 §1, before the margin) and exterior tails with or without a factor $t$ are multiplied by at most $N^{.050001}$. Likewise $|Z_{d,N}|=O(N^{.050001})$. In the genuine bd53b09d factorization the fixed coefficient-range constant is uniform for all these schedules; $s\ge L_N/2\ge 2d$, hence $B_*=r+s$ as before, and the extra $\lambda^d e^{\omega d}$ in the scaled per-pair positive remainder is at most $N^{.100001}$. Even a pair of factors $t$ and summation over the full block leaves a power below $N^{-.89}$ for that error for sufficiently large $N$. The product-moment and hinge bounds follow as above; all the stated exponents leave margins for logarithms. Growing $d$ changes neither the true phase within a cyclic orbit nor the two endpoint tilings. The open exterior of the original hinge, especially dates much earlier than the Planck front paired with a complementary large overhang, and $d$ comparable to its critical symmetric $2t$, are not covered by this estimate.
