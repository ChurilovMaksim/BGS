# The exact nonlinear W6 calendar is a boundary difference, erasing slips almost to half the Lyapunov time

Use the literal unchanged map and odd levels of 1243d214, 226ed1d8 and 0c3b4d90. This is not a substitution of the bilinear calibrated template into an uncontrolled early tail. We first show directly that the **original finite-$h$ single-endpoint hard-field**, including its nonlinear phase, density and imaginary W6 insertion, is a calendar difference. This lets one sum before estimating the actual high-frequency oscillatory integral. Write $L=L_N=\log_\lambda N$, $h=N^{-1}$. In the macroscopic box $R=\lfloor bN\rfloor$ of 65ef97c7 (2) we obtain uniformly in physical band clocks
$$
 \sum_{1\le d\le .49L}\left|m^2 \sum_{.503 L\le r,s\le R}
   (r+s-d-j+1)_+\,a_{N,d}(r)\overline{a_{N,d}(s)}\right|
       =O(N^{-.001})\qquad (|j|\le .5L).                                   \tag{1}
$$
In particular this is a native signed erasure for the original exact-half offsets $j=0,1$, in a growing central-to-late overhang region at *all* slips through $.49L$. It coexists with the separate physical lower-cutoff wedge in 0c3b4d90 and does not cover the full half or the growing symmetric slip $d\approx 2L$.

## 1. The physical primitive, not just its flat model

Let $X\in \operatorname{Fix}F^d$, $Y=F^tX$, $r_*=R_d(X)$, $v=N/R_t(X)$ and $1\le d\le L$, $0\le t\le K\log N$, with a fixed $K$. Use actual stable signs $I_s(X;c_d)$ and actual unstable signed outer radii $a_\pm(Y)$ from 226ed1d8 (4). In the normalized chart at the **initial** anchor introduce the positive-switch input, output and crossing
$$
 p_X(x,b)=(x/(Nr_*),b),\qquad q_X(x,b)=(x/N,b/r_*),\qquad
 z_X(x,b)=(x/N,b).
$$
Coordinates here label actual lifted points; their bounded boxes include the entire interval to either axis. They result by moving the middle chart in 11f97d1f (1) back by $\lfloor t/2\rfloor$ and putting $x=v a$. Let $a_X$ be the true product density, $\epsilon$ the physical common sign, $v_h$ the actual imaginary ground log correction, and $D_d v_h(p)$ the exact two-sided defect bd53b09d (4). Define
$$
 \begin{split}
 M_X(x,b)&=\sqrt{a_X(x/(Nr_*),b)a_X(x/N,b)},\\
 \Phi_X(x,b)&=\int_0^x\int_{b/r_*}^b a_X(u/N,y)\,dy\,du,\\
 {\cal P}_{X,N}(t)&=\int_{-v a_-(Y)}^{v a_+(Y)}\int_{I_s(X;c_d)}
 M_X(x,b)e(\epsilon\Phi_X(x,b))
    \exp(iD_d v_h(p_X(x,b)))\,db\,dx .
 \end{split}                                                               \tag{2}
$$
The only $t$ in the integrand is the choice of its **limits**. Indeed $v\phi(a,b)=\Phi_X(va,b)$ is the actual ribbon flux 11f97d1f (1)–(2) with the $N$ tensor power already included. The true exchange half-Jacobian gives exactly $M_X$, not a flattened density. The Bd53 two-sided defect is invariant under the simultaneous time slide (4); after pulling the crossing back to $X$, its actual value is the one in (2). The prequantum constant is the same inverse $A_X(N)$ for every date. Summation over lifts at that root was already carried out on the full lifted plane in the definition of $G_{d,h}$. Therefore, using the true unstable inner/next-outer relation and $dx=v\,da$, we have **exactly**
$$
 N G_{d,h}(t)=
    \sum_{F^dX=X}\frac{A_X(N)}{\sqrt{r_*}}\,
       [\,{\cal P}_{X,N}(t)-{\cal P}_{X,N}(t+1)\,].                         \tag{3}
$$
There is no comparison error in (3) for the actual area-based single-endpoint field of bd53b09d. It is not an exact identity for the differently tilted profile $a_{N,d}(t)$ of 65ef97c7: their actual **pair products** are compared below through the shared $B_m$. At the endpoint of a finite valid calendar extend the definitions by one date. All boxes at $t\ge0$ have bounded initial sizes: in the bare labels the required normalized outer displacement before the iteration is $O(\lambda^{-t})$ and the stable interval has fixed size. The $d$ intervening steps start with the first axis reduced by $r_*^{-1}$ and remain bounded throughout. This is exactly the bounded-lift geometry in the single-rectangle proof, not a global regularity claim on exponentially long lifted axes at negative overhang.

A second exact reindexing explains the connection to the spectral moment. In $\sum_{X,t}A_X{\cal P}_{X,N}(t)/\sqrt{r_*}$ at fixed $t$ put $Y=F^tX$, $x=v u$, $y=v b$. The Jacobian is one; pull the three actual points forward $t$ steps. The new input is $(u/r_*,y/N)$, the new output $(u,y/(Nr_*))$, the crossing $(u,y/N)$. On these boxes entire orbit segments are bounded: along each normalized axis one end contracts and the other expands only to its bounded final length. Area invariance gives $a_X(vw/N,z/v)=a_Y(w,z/N)$ there. Thus the new amplitude is $\sqrt{a_Y(u/r_*,y/N)a_Y(u,y/N)}$, and the phase is $\int_0^u\int_{y/r_*}^{y}a_Y(w,z/N)\,dz\,dw$; the exact pulled-forward $D_dv_h$ and holonomy are unchanged. The unstable interval is now the same full $[-a_-(Y),a_+(Y)]$ for all $t$, and the stable intervals $v I_s(F^{-t}Y;c_d)$ are precisely adjacent true shells. For a finite contiguous set of $t$ their signed sum is, *in the actual nonlinear integrand*, just the integral over the resulting two contiguous stable intervals. Combined with first-moment summation by parts this is an exact finite two-boundary representation. It gives no license to extend physical estimates blindly to unbounded negative dates.

## 2. Bound the boundary once, without an entrywise low-frequency comparison

Uniformly at the dates used below,
$$
 |{\cal P}_{X,N}(t)|\le C \min\bigl\{v,\
 v[(1+v)^{-1-.99}+N^{-.99}+(d+t+\log N)/N]\bigr\}.                      \tag{4}
$$
For the second bound remove only the imaginary W6 insertion at relative cost $O((d+t+\log N)/N)$. This bd53b09d §3 bound holds throughout the **full** unstable interval, including the filled hole: the incoming/outgoing leaf offsets up to the moving middle are no larger than their bounded outer face values, so the two actual semi-infinite tails each cost $O(N^{-1}\log N)$ by summing the minimum of the $O(N^{-1})$ sup bound and its geometric Hölder tail; the finite slip word costs $O(d/N)$. Equivalently take a fixed centered initial chart: both unstable and stable sides have bounded leaf length there, including the points on the axis itself; the uniform $O(h)$ sup and fixed (or polynomially growing) Hölder bound, with two contracting tails, give the same estimate. No indicator of an inner-face failure is required for this bound. The true ribbon on this larger domain has the same 11f97d1f §2 proof as on a component of the hard shell. The first change of variable $\phi(a,b)/b$ has positive derivative uniformly at *every* $a$, including 0, since $b$ belongs to a physical sign interval separated from zero. The only two boundaries in $a$ are now its signed **outer** endpoints $-a_-,a_+$, both bounded away from zero. On each, the exact period-$d$ identity gives the same nonzero $\partial_b\phi$ and its bounded $.99$-Hölder norm. Thus integrate the constant part exactly and apply the one-edge Hölder oscillation bound to the two faces, retaining $N^{-.99}$ for the transformed amplitude remainder. Multiplying by $v$ gives (4); bounded positive density and unit phases give the alternative $Cv$. Constants are uniform for these $d$ by the same uniform normalized boxes and $r_*^{-1}\le1/5$.

Choose $t_0=\lceil .503 L\rceil$, $t_1=\lfloor K\log N\rfloor$, with $K$ fixed sufficiently large. At $t_0$ all roots obey $N^{.49699}\ll v\le N^{.49701}$ by $|\log R_1-\log\lambda|<10^{-5}$; the bounded rounding changes only an absolute factor, not the margins. At $t_1+1$ they have $v\ll N^{-2}$ after increasing $K$. Formula (4) then gives
$$
 |{\cal P}_{X,N}(t_0)|+|{\cal P}_{X,N}(t_1+1)|=O(N^{-.4920}),
$$
since $.99\cdot .49699>.4920$, $.99-.49701>.4920$, and $1-.49701>.4920$. The exact calendar difference (3) controls the entire genuine nonlinear field sum on $I=[t_0,t_1]\cap\mathbb Z$. The true sum of root prefactors is $\le C\exp[(H+10^{-5})d/2]\le C N^{.245002}$ for $d\le.49 L$. Hence
$$
 |P|:=\left|N\sum_{I}G_{d,h}\right|=O(N^{-.246998}).
$$
For the first moment $Q=N\sum_I tG_{d,h}(t)$ it is enough to use $|Q|\le C(1+\log N)N^{.245002}$. Indeed summing the actual one-shell versions of (4) at all dates costs only $O(1)$ per root: for $v\le1$ use the trivial $v$, and for $v>1$ sum the geometric $v^{-.99}$ plus $v(N^{-.99}+(d+t+\log N)/N)$ with maximum $O(N^{.49701})$. This does not claim uniform recovery of the ordinary trace at these larger slips. The product $|P Q|$ is $O((1+\log N)N^{-.001996})$.

## 3. The actual unmarked hinge after all rotations

The large positive-time tail $r$ or $s>t_1$ of the true unmarked formula can be removed at arbitrary fixed polynomial accuracy, even after the slips, hinges, and $m^2$ placements, by 907d3fe2 (6) exactly as in 0c3b4d90 §2. For $r,s\in I$, events use two legal near-half lengths since $s-d\ge .013 L$. Even at $j=.5L$ the true hinge is linear throughout, $r+s-d-j+1>0$. Use the actual product matching to 65ef97c7 (1) at $k=\lfloor m/2\rfloor$. In bd53b09d (2), $Q_*=d$, $E=r+s-d$, $B_*\le r+s+2d$. Thus the $N^2$-rescaled per-entry error before weighting is bounded by
$$
 C(1+\log N)^2\,\lambda^{-[1-2(1-\beta)](r+s)}
      \lambda^{d[1+4(1-\beta)]}e^{\omega d}+O_M(N^{2-M})
   =O(N^{-.51})
$$
for large $N$, uniformly here ($\beta>1-10^{-7}$, $\omega<10^{-5}$). Costs for logarithmically many dates, slips and linear weights remain negligible. The main term after $N^2$ is the actual real common factor $b_{m,h}$ times $2\Re(Q\overline P)+(1-d-j)|P|^2$. The bounded $m^2/N^2$ multiplies it to convert to the original placements. Summing absolute values only **after** the true cancellation at each $d$, the remaining powers of $\log N$ fit the margin from $.001996$ to $.001$. This proves (1).

The reason for the enlarged range is an exact nonlinear primitive, not a better guess about random short phases. More generally the boundary cost at $v\asymp N^u$ is controlled by exponents $\min(.99u,.99-u,1-u)$, maximized at $u=.99/1.99$ before the fixed multiplier and rounding margins. Nothing here proves that the true short branches have incoherent phases at other slips or that an early/negative lifted boundary may be deleted.
