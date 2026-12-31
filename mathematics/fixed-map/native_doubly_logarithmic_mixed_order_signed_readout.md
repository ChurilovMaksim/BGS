# Signed mixed-order winding cancellation at doubly logarithmic coindex, and the obstruction at fixed coindex

**Status.** Proposed analytic result on the actual unheated fixed pin, not a proof of BGS, TRACE-005, or the whole canonical deficit. Every root sum below uses the physical modular midpoint operator with zero boundary characteristic, literal $\tau=10^{-80}$, and odd $N$. No plane-symbol convention, phase model, or auxiliary random orbit is substituted. Logs are natural. Work on $N<m<2N$ (in particular the full canonical window). Constants may depend on the fixed map and on no changing parameter.

## Native inputs and notation

Write $L=S^{-1}$, $G_m=\ker(L^m-I:\mathbb T^2\to\mathbb T^2)$, $\lambda=3+2\sqrt2$, and $H=\log\lambda$. Let $\beta(x)=\beta_{N,m}(x)$ be the physical W6 rooted amplitude including all repeats, $C_m(v)=\sum_x\beta(x+v)\overline{\beta(x)}$, and $W_m(v)=\sum_x|\beta(x+v)\beta(x)|$. For half-open centered lifts $u_j$ of $L^jv$, let $n_j=u_{j+1}-Lu_j$ and $s(v)=\#\{j:n_j\ne0\}$. A digit is zero or one of at most $K=80$ letters. Winding-word and physical signs are not altered. Four previously proved inputs suffice:

1. `mathematics/fixed-map/physical_logarithmic_blank_winding_suppression_2026-12-04.md`, theorem and §7: with $\ell=\log(2N)$, $s_0=m/(1000\ell)$, the **signed-after-root-sum** estimate is $\sum_{0<s(v)\le s_0}|C_m(v)|\le C e^{-c_0m}$. The diagonal is $C_m(0)=1+O(e^{-c_0m})$. Nonzero periodic words have $s\ge1$.
2. `mathematics/fixed-map/physical_arithmetic_radical_suppression_20261204.md`, (2) and §2: $W_m(v)\le C e^{Cm/N^2-gs(v)}$ for some fixed $g=g_\tau>0$. For elements of additive order at most $R$, any specified block of $t=2J$ consecutive digits is injective, $J$ the least integer with $5^J>3R^2$. Indeed equality of the two digit blocks gives homogeneous real evolution of the centered difference. At the middle date its sup norm is at most $(1+\sqrt2)\lambda^{-J}<1/R^2$, impossible for a nonzero difference of two points of denominators at most $R$.
3. For each fixed nonzero $v$, removing improper roots or same-geometric-cycle pairs from $C_m(v)$ changes it by $O(e^{-c_1m})$ in absolute value, and costs as little in $W_m(v)$: at most $O(m\lambda^{m/2})$ excluded pairs and true product modulus $\ll e^{-(H-0.001)m}$. See the end of §7 of the logarithmic-blank source. This does not allow discarding roots depending freely on $x$.
4. `mathematics/fixed-map/native_critical_sparse_carry_signed_entropy.md` (TRACE-1862), and `physical_uniform_signed_winding_entropy_20261204.md` §3: every cyclic binary word of any length $h$ in the two real digits $0$ and $(1,-1)$ is realized injectively on $G_h$. The all-period or distinct-primitive physical positive overlap obeys $W_m(v)\ge c e^{-G s(v)}$ on our band (in the distinct-primitive form one may alternatively subtract $O(e^{-c_1m})$ per displacement). $G>0$ is fixed. These lower bounds are NOT signed estimates.

## A. Mixed additive orders of size exponential in $m/\log\log N$

There exist fixed $a,c,C>0$ such that at every sufficiently large odd $N$, uniformly in the above band,
\[
 \sum_{\substack{v\in G_m\\2\le\mathrm{ord}(v)\le\exp(a m/\log\ell)}} |C_m(v)|
 \le C\exp(-c m/\ell).                                      \tag{1}
\]
The same bound holds for the actual rooted distinct-primitive correlation $C_m^{\rm dp}(v)$. Thus arbitrary unit-bounded complex multipliers of the **displacement after the full root sum** are allowed, independently at every clock. No analogous absolute-before-root bound is claimed; part C gives a counterexample in this very range.

**Proof.** $q=\lfloor m/t\rfloor$ disjoint $t$-blocks have carry counts $s_i(v)$ with $\sum_i s_i\le s(v)$. Split at $s_0$. The entire low part costs $Ce^{-c_0m}$, with no counting loss. In the high part use half the actual Hellinger exponent before any summation. Generalized Hölder over the finite set of directions and injectivity in **each** block give
\[
 \begin{aligned}
 \sum_{v\in\mathcal D_R:s(v)>s_0}W_m(v)
 &\le C e^{Cm/N^2-gs_0/2}
      \prod_{i=1}^{q}\Big(\sum_{v\in\mathcal D_R}
                              e^{-gq s_i(v)/2}\Big)^{1/q}\\
 &\le C\exp\{Cm/N^2-gm/(2000\ell)+80t e^{-gq/2}\}.       \tag{2}
 \end{aligned}
\]
Here $\mathcal D_R=\{v:2\le\operatorname{ord}(v)\le R\}$; inclusion of the zero word in the binomial upper bound causes no problem. For $R=\exp(a m/\log\ell)$, $t\le 2+(2\log3+4\log R)/\log5$. Choose $a>0$ sufficiently small that $q\ge(6/g)\log\ell$ eventually. Then $80t e^{-gq/2}\le80m/\ell^3=o(m/\ell)$; this proves (1). For primitive excision $|\mathcal D_R|\le\sum_{r\le R}r^2\le R^3=\exp(o(m))$, so the exponentially small per-direction costs still sum exponentially small. More generally (2) holds if each specified block has multiplicity at most $B$, with a single multiplicative $B$ (not $B^q$). This follows by placing $B$ in each block sum before raising it to $1/q$. This extension holds separately on any set of lists and their actual union if it satisfies the same local list-size bound.

**Uniform translated aperture (stronger than the centered assertion).** Let $u\in G_m$ be arbitrary and use $\widetilde{\mathcal D}_R=\{w\in G_m:\operatorname{ord}(w)\le R\}$, now including zero. The same proof gives
\[
 \sup_{u\in G_m}\sum_{v\in(u+\widetilde{\mathcal D}_R)\setminus\{0\}} |C_m(v)|\le C e^{-cm/\ell}.                    \tag{2a}
\]
Indeed two selected directions differ by a difference of two points of order $\le R$ irrespective of $u$. Its denominator is at most $R^2$, which is the **only** arithmetic fact used in the block-injectivity proof. The actual unshifted $s(v)$ is used everywhere; multiplying $C_m(v-u)$ instead would be incorrect. The possible zero direction is always deleted before the signed small-support estimate. The cardinal price for primitive/same-geometric excision is unchanged. The union of $M$ arbitrary such translates still costs at most $CM e^{-cm/\ell}$ after excluding zero, even with arbitrary bounded displacement masks. In particular every coset $u+A$ of **every** subgroup of exponent $\le R$ has total variation at most $Ce^{-cm/\ell}$ away from zero. This statement does not require $A$, $u$, or the masks to be fixed in advance.

## B. Sharper proper-period cut and bounded-coindex residue

Let $m=kh$, $k,h\ge1$. On $G_h\subset G_m$ the same digit block of length $h$ is repeated $k$ times. Put $j=s_h(v)$, so $s(v)=kj$. By injectivity and the finite alphabet, at most ${h\choose j}80^j$ directions realize each $j$. For any $0<p\le1$ with $e\,80e^{-gk}/p\le1/2$,
\[
 \sum_{v\in G_h:s_h(v)\ge p h}W_m(v)
 \le C e^{Cm/N^2} 2^{1-\lceil p h\rceil}.                    \tag{3}
\]
Indeed ${h\choose j}\le(e h/j)^j$ for $j\ge1$. Summing a geometric series proves (3). Set $p_k=160 e\,e^{-gk}$ when this is $<1$; for each **fixed** sufficiently large $k$, the entire unresolved signed subgroup energy, up to $O(e^{-c_km})$, is now confined to
\[
    1/(1000\ell)<s_h(v)/h<p_k.                                 \tag{4}
\]
The upper endpoint is exponentially small in the coindex and valid at fixed coindex, not a conclusion that this strip is empty there. The lower part uses the signed estimate, the upper part the true absolute estimate. For $k\ge K_0\log\ell$ with sufficiently large fixed $K_0$, the whole nonzero $G_h$ has signed $\ell^1$ error $Ce^{-c m/\ell}$. One way to get this full exponent uniformly, including $k$ close to $m$, is (1): $\operatorname{ord}(v)\le |G_h|=\lambda^h+\lambda^{-h}-2<e^{Hh}$, so choose $K_0>H/a$. This argument works for all eligible $h\mid m$ simultaneously and controls their once-counted union, since every selected direction is in the same $\mathcal D_R$.

**All translates at a fixed coindex.** For every $u\in G_m$, every prescribed $h$-digit block has list multiplicity at most 9 in $u+G_h$: relative to a fixed member with that block, the two real centered differences $z_0,z_h$ lie in $(-1,1)^2$, satisfy $z_h=L^h z_0$, and $z_h-z_0\in\mathbb Z^2$ since the torus difference belongs to $G_h$. Hence $(L^h-I)z_0$ is one of the nine points of $\{-1,0,1\}^2$ and uniquely determines $z_0$. Here and below start at the actual block origin; $L^j G_h=G_h$. Thus, even when the digits of each individual point are **not** $h$-periodic, applying the high-support tilt to $k$ disjoint $h$-blocks gives for $0<p\le1$
\[
 \sum_{v\in u+G_h : s(v)\ge pm} W_m(v)
 \le 9C\exp\{Cm/N^2-gpm/2+80(m/k)e^{-gk/2}\}.              \tag{4a}
\]
In particular for every fixed sufficiently large $k$, up to an $O(e^{-c_km})$ signed-after-root total-variation error, **any** coset has all its nonzero correlation confined to $1/(1000\ell)<s(v)/m<p'_k$, $p'_k=320 e^{-gk/2}/(gk)$. The exact repeated group has the sharper (4); (4a) includes arbitrary translates. For distinct-primitive excision require also $H/k<c_1$, automatically true for all sufficiently large fixed $k$.

For **any** subgroup $A\subset G_m$ of exponent $\le R$ and any character $\xi_0$, finite orthogonality for the physical Bloch trace $T_m(\xi)=\sum_x\beta(x)\overline{\xi(x)}$ gives
\[
 \mathbb E_{\xi\in\xi_0A^\perp}|T_m(\xi)|^2
  =\sum_{v\in A} C_m(v)\overline{\xi_0(v)}
  =1+O(e^{-c m/\ell}).                                           \tag{5}
\]
Normalization is uniform probability on the coset, with no $|A|$ factor. In particular (5) solves the true TRACE-1972 proper-period annihilator readout for all $k\ge K_0\log\ell$. This is a statement on actual conditional second moments; it does not identify a single characteristic or assert statistical independence for arbitrary higher observables.

## C. Positive lower obstruction on the same cylinders

Fix $K'>H/a$ and take $k=\lceil K'\log\ell\rceil$, $h$ any integer in the canonical window $5N/(4k)<h<7N/(4k)$, and $m=kh$. Such clocks exist at all sufficiently large $N$. The full $G_h$ lies in the range of (1). The binary subsystem and native lower overlap give
\[
 \sum_{v\in G_h\setminus\{0\}} W_m(v)
 \ge c\big[(1+e^{-G k})^h-1\big].                               \tag{6}
\]
For $k$ as above this is $\ge \exp(c' N/[\ell^{GK'}\log\ell])$ for all large $N$, by $h\asymp N/k$ and $\log(1+x)\ge x/2$ for $0\le x\le1$ (absorbing $e^{-G}$). It exceeds any power of $N$. Removing improper/same-geometric roots costs $O(|G_h|e^{-c_1 m})=o(1)$ in this range. Meanwhile the signed-after-root absolute mass of this same set tends to zero as (1). These are actual directions and native positive products, not a positive proxy or a comparator. Indeed $|G_h|\asymp \exp(Hh)$ greatly exceeds $\exp(Bm/\log N)$ for every fixed $B$. Even at every sufficiently large fixed $k$ with $H/k<c_1$, (6) is exponential in $m$ and the same excision applies; (4), not control of its interior, is asserted there.

## D. What this does and does not resolve at the physical pin

In the original (non-triangular) W6 sum, $N^{-2}\sum_m w(m/N)\sum_{v\notin\mathcal D_R\cup\{0\}} C_m^{\rm dp}(v)$ differs from the *full* distinct-primitive interference by $O(N^{-1}e^{-cN/\log(2N)})$ on the canonical band (bounded weights). Thus a nonvanishing signed deficit cannot come from the deleted nonzero directions; in particular this is a cancellation theorem on the actual pin, not a substitution of (5) for that pin. The native $-4/3$ target is still open; a growing-order aperture and the exact matched triangular $8/3$ do not evaluate the dense unmatched remainder. The exceptional $v=0$ is omitted in both distinct-primitive expressions since a root paired with itself is not distinct. No all-root saturation of a geometric pair triggered by one rooting is implied.

**Priority.** The Dec 4 blanket signed estimate already handles any $\exp(o(m/\log N))$ directions; TRACE-1861 and its predecessor treat positive Hellinger mass at the $\exp(c m/\log N)$ mixed-order cutoff; TRACE-1862 treats the entire signed low-support family; TRACE-1870 treats (possibly exponentially many) displacements covered by few long blank runs, not every direction of the mixed-order group. The raw Dec 30 two/three-force and dilute-force absolute improvements and their author's signed-priority correction are not being reasserted. New here is the once-counted mixed-order enlargement (1) on every translate (2a), its real subgroup readout (5), fixed-coindex localization (4), and the native signed/unsigned separation (6) within those new arithmetic groups. Finite tests are checks of constituent logic, not the physical asymptotic proof.
