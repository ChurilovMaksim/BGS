# Resolved physical-frequency local actions at a single clock have full primitive pressure in every arc

Let $F=HLH^{-1}$ be the original fixed Anosov torus map. A real observable $f$ is fixed once, and $g=f\circ H$ on the linear model is Hölder with exponent $\alpha>0$ (every Hölder $f$ in the native coordinates qualifies). Put $e(v)=\exp(2\pi i v)$. The phases are $e(K S_m f(\gamma))$ on actual geometric orbits of **least period exactly $m$**, with real frequency $K$ which may grow with the clock. A useful genuinely native choice is $f=\phi=\log J^u F$: its distinct native fixed-point expanding multipliers exclude cohomology to a constant (FM006). Then $S_m\phi=\log\Lambda_\gamma$ is the actual long-orbit instability, independent of the metric used on the unstable line.

**Single-clock theorem.** If $f=c+h\circ F-h$ with continuous real $h$, the set of phases is the singleton $e(Kmc)$. Otherwise, for each fixed $K_0>0$ the set is a circle net of mesh
$$ O_{f,K_0}\!\left(\frac{\log(m(2+|K|))}{m}\right)                  \tag{1} $$
uniformly for $|K|\ge K_0$, $\log(2+|K|)=o(m)$. Distances can be measured in turns or chord length with bounded constants. This includes the **physical** scaling $K=N$, $N<m<2N$ over all odd dimensions. In particular the maximum chord distance from any chosen unit phase tends to 2, uniformly in that unit phase. This is a true fixed-clock high-harmonic result; qualitative equidistribution at each *fixed* Fourier frequency does not imply it.

**Full positive pressure, including the actual W6 libraries.** Assume throughout this paragraph and (2)–(3) that $f$ is not cohomologous to a real constant. Write $X_m=\operatorname{Fix}(L^m)$ and let $u$ be any real Hölder weight on the linear torus satisfying the following pressure bounds for some $p\in\mathbb R$, $\sigma>0$:
$$
 C^{-1}e^{pm}\le\sum_{x\in X_m}e^{S_m u(x)}\le Ce^{pm},\qquad
 \sum_{\substack{x\in X_m\\d(x)<m}}e^{S_m u(x)}\le C e^{(p-\sigma)m}.            \tag{2}
$$
In (2) and in positive weights $e^{S_m u}$ denotes the real exponential $\exp(S_m u)$, not the unit character $e(\cdot)$. Let an arc of any center have length $0<\delta\le1$ in turns. If $\delta m /\log(m(2+|K|))\to\infty$, then uniformly over its center the **rooted** mass of true primitive points whose phase lies in it satisfies
$$
 \sum_{\substack{x\in X_m,\ d(x)=m\\e(K S_m g(x))\in\mathrm{arc}}}
         \exp(S_m u(x))
 \ \ge\ c\exp\left[pm-C_{f,u,K_0}\,\delta^{-1}\log(m(2+|K|))\right].          \tag{3}
$$
In particular its exponential rate is the full $p$, even for moving arcs shrinking nearly as fast as (1). For a fixed arc at $K=N\asymp m$ the normalized probability loss is at worst polynomial in $m$, not exponential. The same exponential rate holds for geometric orbits counted once (divide rooted mass by $m$). Formula (2) holds for $u=0$ with $p=\log(3+2\sqrt2)$; hence this is also a full entropy count.

It holds for the actual half-density and inverse-stability positive potentials $u=-\phi\circ H/2$ and $u=-\phi\circ H$, respectively $p=P>0$ and $p=0$. These are the classical periodic pressure and primitive-repeat bounds of TRACE625/632/802/1962: for half-density the total proper mass is $O(1)$, and for inverse stability an elementary bound is $C\lambda^{m/2}5^{-m}$ using the native expansion, $\lambda=3+2\sqrt2$. On $N<m<2N$ the true primitive W6 rooted moduli are comparable above and below by constants to $\Lambda_\gamma^{-1/2}$, so (3) also holds for their true positive weights and squared positive weights, with polynomial orbit/root normalizations accounted for. Thus every resolved arc of $e(N\log\Lambda_\gamma)$ contains both full positive W6 pressure and full topological entropy. The same support theorem applies to any fixed real native stationary action correction whose actual homoclinic difference is nonconstant, such as the correction used in TRACE1247. No assertion identifies a phase of $N\log|\beta_\gamma|$ with $N\log\Lambda_\gamma$: a bounded error after multiplying by $N$ cannot be discarded. This is neither a lower bound for a signed oscillatory trace nor convergence of the normalized one-body law to Haar.

## 1. A homoclinic character which can tune an increment

Write $\rho=\lambda^{-1}$. On the linear torus, for a homoclinic point $y$ with $\|L^j y\|\le C_y\rho^{|j|}$ define
$$ C(x,y)=\sum_{i\in\mathbb Z}[g(L^i(x+y))-g(L^i x)]. $$
Its circle-variable base $x$ here ranges over the entire two-torus, and $C$ is *real*. The series converges absolutely and uniformly by Hölder continuity and has Haar mean zero by translation invariance term by term. It is Hölder of exponent $\alpha/2$ in $x$: bound each difference at base distance $s$ by $C_y\min(s^\alpha\lambda^{\alpha|i|},\lambda^{-\alpha|i|})$ and split the two geometric sums at $|i|=(\log(1/s))/(2\log\lambda)$.

If $g$ is not cohomologous to a real constant, one such $y$ gives $C(0,y)\ne0$. Indeed some periodic $x$ of least period $d$ has $S_dg(x)\ne d g(0)$. Otherwise the real dense-orbit construction applies to $g-g(0)$: for a return displacement $\epsilon$, the exact $m$-periodic shadow obtained by correcting the lift by $(L^m-I)^{-1}$ times that displacement is within $C\epsilon(\rho^i+\rho^{m-i})$ at date $i$. Thus the *real* sum on the segment is $O(\epsilon^\alpha)$ uniformly in length, since its periodic comparison is exactly zero. Integrating along a dense orbit extends to a continuous real transfer.

For that periodic $x$ set $w=(L^d-I)\tilde x\in\mathbb Z^2$ and let $y_0=-w_s=w_u\pmod{\mathbb Z^2}$ using stable/unstable projections. It is homoclinic. Its infinite train $\sum_{r\in\mathbb Z}L^{rd}y_0$ equals $x$: use the stable lift on $r\ge0$, summing to $(L_s^d-I)^{-1}w_s$, and the unstable lift on $r<0$, summing to $(L_u^d-I)^{-1}w_u$. For $y^{(k)}=\sum_{j=0}^{k-1} L^{-jd}y_0$ one has
$$ C(0,y^{(k)})=k(S_dg(x)-d g(0))+O_{x,g,d}(1). $$
In the segment $0\le i<kd$ the omitted periodic-train tails have size $O(\rho^i+\rho^{kd-i})$; outside it the distance to zero decays geometrically from the nearest endpoint. The Hölder errors are summable uniformly in $k$. Take one large fixed $k$ so the right side is nonzero and put $y=y^{(k)}$. By continuity, zero mean and connectedness, the range of $C(\cdot,y)$ contains a neighborhood $[-b,b]$ of zero with $b>0$. This argument does not assume a generic frequency, a Diophantine slope or random phase marks.

Periodize this one $y$ as $y_m=\sum_{j\in\mathbb Z}L^{jm}y\in X_m$. For every $v\in X_m$,
$$ S_m g(v+y_m)-S_mg(v)=C(v,y)+O(\rho^{\alpha m/2}) .                \tag{4} $$
Use centered representatives $|i|\le m/2$: the difference between $L^i y_m$ and $L^iy$ is $O(\rho^{m-|i|})$, and the omitted tails of $C$ are geometric. The constants are uniform in $v,m$. Also $\|L^i y_m\|\le C\rho^{\operatorname{dist}(i,m\mathbb Z)}$.

## 2. Simultaneous implantation on a true periodic torus with a free long block

Choose an integer $J\ge \max(2,1/(K_0 b))$ and a point $w$ with $C(w,y)=1/(KJ)$. It exists for both signs of $K$. Write $a=\lceil A\log(m(2+|K|))\rceil$, where $A$ is a sufficiently large constant depending only on the fixed observables and map. Use dates $t_j=4aj$ for $1\le j\le J$, and reserve a planted block of length $\ell=8a(J+1)<m/2$ (bounds below also specify its size). The remaining $n=m-\ell$ dates are *free*. For each input $v\in X_n$ construct an actual exact $m$-periodic background $z(v)$.

Take uniformly bounded fundamental-domain lifts of the orbit of $w$ and the $n$-periodic orbit of $v$ (periodic lifts at repeated sites). A lifted orbit $x_i$ has bounded integer windings $d_i=Lx_i-x_{i+1}$. Specify an $m$-periodic sequence of bounded integer windings: on $|i-t_j|\le a$ copy the corresponding centered segment from $w$, on the free segment $\ell\le i<m$ copy the full winding cycle of $v$ starting at its date zero, and set all unassigned windings zero. The blocks do not overlap. Every such bounded sequence gives a true linear torus orbit by the unique bounded lifted solution
$$ x_i=\sum_{r\ge0} L_u^{-r-1}(d_{i+r})_u
                -\sum_{r\ge1} L_s^{r-1}(d_{i-r})_s. $$
For a periodic winding sequence this solution is periodic, and its projections obey $L(x_i\bmod1)=x_{i+1}\bmod1$. Its zeroth point defines $z(v)$. In particular $\operatorname{dist}(L^{t_j}z(v),w)\le C\rho^a$ by the geometric tails; in the free segment the date $\ell+i$ shadows $L^iv$ with error $C(\rho^i+\rho^{n-1-i})$. These estimates are uniform even as $w$, $v$, and the number of blocks vary.

Form $J+1$ branches
$$ z_0(v)=z(v),\qquad z_j(v)=z(v)+\sum_{k=1}^j L^{-t_k} y_m. $$
They are all in $X_m$. At date $t_j$, the preceding shifts have size at most $C\sum_{h\ge1}\rho^{4ah}\le C\rho^{4a}$: the planted dates are within half a cycle. Equation (4) applied after translating the starting date to $t_j$ and the Hölder estimate on $C$ give
$$ S_m g(z_j(v))-S_mg(z_{j-1}(v))=1/(KJ)+O(\rho^{\alpha a/2}+\rho^{\alpha m/2}). $$
Multiplying by $|K|$ and summing no more than $J\le m$ increments gives error $O(m^{-2})$ in turns if $A$ is large. Thus for **each** free input, the $J+1$ true periodic output phases are within $O(m^{-2})$ of a rotated regular $J$-gon, with starting phase free to depend on the input. No attempt to control the common rotation is required.

## 3. Multiplicity, primitive deletion and quantitative weights

In the free segment every branch $z_j(v)$ still shadows $L^i v$ with error $C(\rho^i+\rho^{n-1-i})$: the sum of homoclinic tails from the planted dates is bounded by geometric series from the two ends of the free segment, using the date spacing. Consequently
$$ |S_m u(z_j(v))-S_n u(v)|\le \ell\|u\|_\infty+C_u,               \tag{5} $$
uniformly in all choices. For each fixed $j$, the map $v\mapsto z_j(v)$ has multiplicity bounded independently of $m,n,J$. Indeed if two free inputs have the same output, then their periodic difference stays arbitrarily close to zero in the whole free interior $R\le i<n-R$ for a fixed sufficiently large $R$, by shadowing. Choose shortest lifts there; they have exactly zero winding at every consecutive interior pair, since their sizes are less than $1/(2+2\|L\|)$. Outside these interior pairs there are at most $2R+2$ dates; choosing fundamental-box lifts there puts their windings in one fixed finite alphabet. A periodic sequence of these difference windings determines a unique lifted periodic solution by the Green series above. Therefore there are at most $C_R$ possible differences and preimages. Enlarge constants for $n\le2R+2$ if necessary.

From (2),(5), all inputs for which *at least one* of the $J+1$ branches is imprimitive have total $u$-mass at most $C(J+1)\exp(\ell\|u\|_\infty+(p-\sigma)m)$. Total free-input mass is at least $C^{-1}e^{p(m-\ell)}$. If $\ell=o(m)$, or if $\ell\le\epsilon m$ for a sufficiently small fixed $\epsilon$ depending on (2), the bad proportion tends to zero exponentially. For every remaining input, **all** branches are genuine. For (1) use $u=0$ and $J$ of order $m/a$ with $\ell\le\epsilon m$. Here $\#X_m=|\det(L^m-I)|\asymp\lambda^m$ and the number of proper points is at most $\sum_{d\le m/2}|\det(L^d-I)|\le C\lambda^{m/2}$; (2) holds. One good input and the preceding rotated net prove (1).

For (3) choose $J=\lceil 4/\delta+1/(K_0 b)\rceil$, giving $\ell=O_{f,K_0}(a/\delta)=o(m)$. The mesh and accumulated error ensure at least one branch of each good input hits the specified arc, including for any endpoint convention (use an inner subarc). Sum its mass using (5), dividing by at most $C_R(J+1)$ for the possible preimages and branch choices. The resulting lower bound is $c\exp[p(m-\ell)-\ell\|u\|_\infty]/(J+1)$, which implies (3) after enlarging its constant. For the native positive W6 laws, the normalized root/orbit translation introduces no exponential loss. No signed coefficient has been replaced by its modulus to assert a negative- or positive-interference theorem; only the separate positive masses in (3) are measured.
