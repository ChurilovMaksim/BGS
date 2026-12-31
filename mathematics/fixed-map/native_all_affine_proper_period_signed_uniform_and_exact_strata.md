# All affine proper-period tests of coindex at least three, and union over exact proper strata on the literal tower

**Actual unheated readout.** Use the genuine fixed map $N=41^n$, $N<m<2N$ in the canonical positive band. Let $G_m=\ker(L^m-I)$ on the structural torus and $C_m(v)=\sum_x\beta_m(x+v)\overline{\beta_m(x)}$. For every divisor $k\mid m$, $k\ge3$, $h=m/k$, and **every** $u\in G_m$, the signed coset test satisfies uniformly
\[
 \boxed{\left|\sum_{v\in u+G_h,\ v\ne0} C_m(v)\right|
     \le C\exp\!\left[-c m/(\log^3(2N)\log\log(3N))\right].}        \tag{1}
\]
The same bound holds after keeping only distinct primitive endpoint orbits. This is a signed sum **over the whole coset**; no assertion of a bound on the sum of absolute values over individual displacements at small $k$ is made. For a fixed $k\ge3$ the $\log\log$ loss can be omitted. This settles neither the distinguished untwisted full form factor nor the coindex-two test. Inputs: full three-leg broad norm `f91f8c4b8faa75759c7640c552f89431ac6c9282e1785e9481148da73318bd63`, older large-coindex translated total variation `90c5efb9739d057c97357bbfc3477a1b68a032b245abf018e430a33d3ac140d7`, exact original W6/Bloch fold TRACE1972 and pressure/primitive excision as in TRACE1974. The uniform small-coindex affine step is proved below rather than assumed from the centered norm.

## Exact bounded integer reference carries in every translated Fourier readout

Represent $a=J^{-1}u$ on the ordinary torus and take the centered lifts $a_t=\operatorname{center}(T^t a)$ for $0\le t\le m$, so $a_m=a_0$. The reference integers
\[
         b_t=T a_t-a_{t+1},\quad \|b_t\|_\infty\le4,\qquad
         w_u=\sum_{t<m}T^{m-1-t}b_t=(T^m-I)a_0
\]
have bounded **each-step** size irrespective of the arithmetic order or support of the translate. Altering the original lift changes the total winding by $(T^m-I)\mathbb Z^2\subset P_k(T^h)\mathbb Z^2$. The group $\Theta^-_{k,h}=\ker P_k((T^{\mathsf T})^h)$ is the exact annihilator. Multiplying its actual intensity by the unit-modulus phase $e(-w_u\cdot\xi)$ selects the translated congruence $w-w_u\in P_k(T^h)\mathbb Z^2$ in the original integer winding (complex conjugate all these character conventions together if needed). In particular the left side with zero included is $\mathbb E_{\xi\in\Theta^-_{k,h}} |\operatorname{Tr}U_{N,m,\xi}|^2 e(-w_u\cdot\xi)$, not a phase-averaged surrogate for $u=0$.

Use the actual Taylor-cut ordinary Weyl steps as in TRACE1972. At each cut transition use its same physical coefficient and the true innovation $n_t\equiv d_{t+1}-Td_t\pmod N$ (unique in its bounded Fourier support). For the *test only*, replace the integer innovations by $\bar n_t=n_t-b_t$. Their total winding is exactly the required $w-w_u$; no generator or phase multiplier inside a coefficient is changed. Put $A=T^h$, $a=0,\ldots,k-1$ now denoting block number, $j=0,\ldots,h-1$ its date, and use indices $ah+j$ for arrays. The equivalence (2)–(3) of TRACE1972 for $\bar n$ gives a cyclic sequence of integral differences $r_{a,j}$ with
\[
 r_{a,j+1}=T r_{a,j}+\bar n_{a+1,j}-\bar n_{a,j},\qquad r_{a,h}=r_{a+1,0}.
\]
Whenever the winding is selected, the periodic real solution (hence these integers) lies inside the **same** $G$: the old two adapted forcing bounds $32s_N$, $s_N=\lceil64\tau N\rceil$, increase by only an absolute constant from the difference of two $b$'s, while $4096\tau N$ has a fixed positive linear slack over $32s_N/(1-\lambda^{-1})$. Statement only for all sufficiently large $N$. Conversely, if the indicated solution is integral, $\sum_a r_{a,j}$ follows the unforced $T$ map and returns at $h$, so it vanishes. Rebuilding $K_{a+1}=K_a+r_{a,0}$ cyclically and evolving with $\bar n$ gives $K_{a,h}-K_{a+1,0}$ the same integer $q$ at every block. This is exactly the selected winding equivalence, with no factor $k$ in the adapted aperture radius.

Define actual integer centers by $z_{a,j}=d_{a+1,j}-d_{a,j}-r_{a,j}\pmod N$. They now follow the *affine* law
\[
 z_{a,j+1}=T z_{a,j}+(b_{a+1,j}-b_{a,j}),\qquad z_{a,h}=z_{a+1,0}.
\]
A single initial $z\in(\mathbb Z/N)^2$ prescribes all other centers by this law. Keep the starts which close after $m$ steps (we need not predelete starts whose projection trace automatically vanishes). The ordinary projectors keep $d_{a+1,j}-d_{a,j}\in z_{a,j}+G$. For the reverse implication, each small lift $r_{a,j}$ of a retained path obeys its displayed *exact* unwrapped recurrence: the difference of the two integer sides lies in $N\mathbb Z^2$ and has norm smaller than the shortest nonzero $N$ lattice vector just as in TRACE1972, with only the fixed added $b$ correction. Its cyclic solution is unique by real hyperbolicity. Thus *whole cut paths are counted once*, across at most $N^2$ possible starts, regardless of overlapping snapshot apertures.

Writing $a_{a,j}=a_{ah+j}$ and $\Delta a_{a,j}=a_{a+1,j}-a_{a,j}$ with cyclic blocks, the centers $z_{a,j}+\Delta a_{a,j}$ on $\mathbb R^2/N\mathbb Z^2$ follow the **exact** $T$ recurrence, since $b_{a+1,j}-b_{a,j}=T\Delta a_{a,j}-\Delta a_{a,j+1}$. On passing to physical coordinates the difference from $Jz_{a,j}/N$ is at most $1/N$ in sup norm. Use these exact real tracks in (3)–(7) of the three-leg broad proof. The actual retained Weyl tuples now lie within $4096\sqrt2\tau+1/N$ of the exact comparison track, still strictly within the fixed ordinary/nonlinear support margins there. The second adjacent spectator-center constraint has the same harmless slack. No integer quantum translate by a fractional center is used; only the real argument of a smooth symbol is moved. Thus every genuine sharply folded all-traceless operator at these affine centers has norm $\le C e^{-ch/\log^3(2N)}$, uniformly in the translate. The mixed flags vanish from the cyclic trace. The actual all-zero Weyl trajectory has zero physical winding and therefore is admitted if and only if $-w_u\in P_k(T^h)\mathbb Z^2$, which is precisely $u\in G_h$. Exact once-counting gives the scalar $1_{u\in G_h}$, not one at each admissible center. The true cut preserves that trajectory exactly.

## Uniform rate, full primitive removal and divisor inversion

Besides the pressure replacement $H_{2,N,m}=1+O(e^{-cm})$ at $v=0$, the preceding argument has explicit bound
\[
 C N^{2k+2} e^{-c h/\log^3(2N)}
       +(N^{2k+2}+N^2)m\varepsilon_N(1+\varepsilon_N)^m,
       \quad \varepsilon_N=2^{-\lceil64\tau N\rceil}.
\]
To check the uniformity despite the scoped fixed-$k$ phrasing of TRACE1972: its exact integer fold above uses no constant depending on $k$; the tensor step difference is at most $k\varepsilon_N(1+\varepsilon_N)^{k-1}$, the $h$ steps cost exactly $m\varepsilon_N(1+\varepsilon_N)^m$, the trace dimension is $N^{2k}$ and there are at most $N^2$ centers. The uncut character-average error is $N^2m\varepsilon_N(1+\varepsilon_N)^m$. The three-leg norm uses only two active coherent factors and one spectator; all other constraints enter via the original squared loss, so its constants do not depend on $k$. For $3\le k<K_0\log\log(3N)$ this gives (1) uniformly after absorption of the factors $N^{2k+2}$. Removing improper endpoints and same-geometric pairs at all $v\ne0$ in **each affine coset** costs $O(m)|G_h|\max_{d\mid m,d\le m/2}|G_d| e^{-(H-\kappa)m}$: each fixed displacement and each improper endpoint period allow at most $|G_d|$ roots; a fixed nonzero rotation lag has affine fiber empty or of cardinality $|G_{\gcd(j,m)}|$. With $h\le m/3$, $H=\log\lambda$ and $\kappa<H/6$, this is uniformly exponentially small. The larger $k\ge K_0\log\log(3N)$ follow directly with stronger $Ce^{-cm/\log(2N)}$ and even total variation from §A of the translated mixed-order theorem: $\exp(G_h)\le|G_h|\le e^{Hh}$, inside its translated aperture for sufficiently large fixed $K_0$. No unproved affine small-support extrapolation is needed.

Two consequences. First, the genuine nonnegative compatible-twist intensity with mean $1+O(e^{-c m/\log^3 N\log\log(3N)})$ has *every nontrivial Fourier coefficient* on that annihilator bounded by (1). Here this means small maximum coefficient, **not** close pointwise, total variation close to Haar, or a proof at the distinguished pin. Second, for the zero translate take the exact structural **dynamical** period $d\mid m$ of $v$ (distinct from its additive order). Divisor Möbius inversion of the signed nonzero $G_h$ totals shows that for **any bounded test** of this exact period supported on $d\le m/3$,
\[
   \left|\sum_{v\in G_m,\ v\ne0} f(\operatorname{per}(v)) C_m(v)\right|
        \le C e^{-c m/[\log^3(2N)\log\log(3N)]}.
\]
Indeed sums over all smaller divisors used in each inversion are still coindex $\ge3$, and the $\le m^2$ combinatorial cost is harmless. The same holds for distinct primitive endpoints. At odd $m$ this deletes *all* non-full-period nonzero displacements at once. At even $m$ only the exact half-period $m/2$ and full period $m$ are left to contribute outside the diagonal. The full-period sector is large also at odd $m$; no conditional cancellation there has been converted into a claimed solution of the original BGS problem.
