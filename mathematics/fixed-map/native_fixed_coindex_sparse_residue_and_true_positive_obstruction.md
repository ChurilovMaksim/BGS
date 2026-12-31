# Fixed coindex: exponentially small carry-density residue in every affine sector, with a genuine positive obstruction inside it

**Status.** Actual unchanged odd-dimensional W6 root amplitudes at $N<m<2N$, $\tau=10^{-80}$. Companion to `native_doubly_logarithmic_mixed_order_signed_readout.md` (source version `90c5efb9739d057c97357bbfc3477a1b68a032b245abf018e430a33d3ac140d7`), using only its four previously proved native inputs. Scope: complete fixed-coindex localization and a matching order-of-magnitude limitation of that positive/signed split, **not** decay of the remaining signed subtotal. This also supplies a sharper estimate than (4a) there.

Let $m=kh$, $g>0$ the actual Hellinger upper exponent, $G\ge g$ a lower exponent (increase $G$ or reduce $g$ if necessary), $\ell=\log(2N)$, $p_k=160e\exp(-gk)$. Take any fixed $k$ so large that $gk>1$, $p_k<1/2$ and $H/k<c_1$, where $H=\log(3+2\sqrt2)$ and $c_1$ is the per-displacement primitive/same-geometric excision exponent. For every $u\in G_m$, simultaneously, the sum of the **absolute values after rooting** of all nonzero directions in $u+G_h$ **outside**
\[
        (1000\ell)^{-1}<s(v)/m<p_k                                    \tag{1}
\]
is $O(e^{-c_k m})$, for all-root as well as distinct-primitive coefficients. The upper, $s(v)/m\ge p_k$ part has this property even with the absolute values taken **before** the root sum. There are at most
\[
 \exp\{m[H_2(p_k)+p_k\log 80]+O(\log m)\}                              \tag{2}
\]
exceptional affine cosets in which (1) can be nonempty; $H_2(p)=-p\log p-(1-p)\log(1-p)$. For all other cosets the conclusion is a complete total-variation estimate, not conditioned on any density. At fixed sufficiently large $k$ the logarithmic exceptional-family rate is $O(k e^{-gk})$ as $k$ increases, as opposed to the $H(1-1/k)$ rate of all the cosets. This does not bound the **sum** of errors over all of those exponentially many good cosets.

**Proof.** Each specified $h$-digit block has multiplicity at most nine throughout an affine coset, regardless of $u$. If desired one can replace nine by four: given the coset, the endpoint difference $u_h-u_0$ of any individual centered orbit block has a fixed residue modulo $\mathbb Z^2$ since $(L^h-I)(v-u)=0$ on the torus. Each coordinate of the real difference lies in $(-1,1)$, admitting at most two real representatives of that residue. At a fixed block origin $o$ one uses $L^o u$ instead of $u$. The prescribed word fixes $u_h=L^h u_0+n$ for a fixed integer $n$, hence each of the at most four endpoint-difference pairs determines the starting point by real invertibility. The case $u\in G_h$ has only one representative, zero.

In the tilted estimate use the exact split $g=(g-1/k)+1/k$, rather than halves. For any $p>0$, $gk>1$, for $v$ with $s(v)\ge p m$ pay $\exp(-pm/k)$ upfront. Generalized Hölder over the $k$ disjoint $h$-blocks bounds the rest by $4(1+80e^{1-gk})^h$. Thus the full positive mass here is at most
\[
 4C\exp\{Cm/N^2-[p-80e^{1-gk}]m/k\}.                               \tag{3}
\]
For $p=p_k$ this is $O(\exp[-p_k m/(2k)])$. The lower sector is the whole signed low-carry theorem of Dec 4, and the per-direction primitive-excision price sums over the single coset of size $|G_h|<e^{Hm/k}$. Finally every coset meeting (1) has a representative in the entire $m$-digit alphabet of support at most $p_km$. Each word specifies its point; the standard binomial entropy bound gives (2). The cosets form a partition so a tie of possible representatives is harmless.

**Positive obstruction in exactly the interior of (1).** Fix $k$ as above. More generally let $k=k_N\to\infty$ with $G k_N\le(1-\eta)\log\ell$ for some fixed $0<\eta<1$, $k_N\mid m$, in the same band. Set $x_k=e^{-Gk}$, $b_k=x_k/(1+x_k)$. In the *zero* subgroup $G_h$, the positive distinct-primitive mass for the more precise actual strip
\[
       b_k/2\le s(v)/m\le 2 b_k                                      \tag{4}
\]
is at least $c(1+x_k)^h(1-2\exp[-b_k h/12])-O(\exp[-(c_1-H/k)m])$. In particular it is $\exp(c_k m)$ at every fixed sufficiently large $k$; in that growing-coindex range it is at least $\exp[c\,m/(k\ell^{1-\eta})]$. The strip (4) lies **strictly** inside (1) for all sufficiently large $N$ in either regime.

Indeed take every native binary base winding of length $h$ in $0,(1,-1)$ from TRACE1862, repeated $k$ times. For support cardinality $j$ its true positive overlap is at least $c e^{-Gkj}$, and there are ${h\choose j}$ distinct such directions. The positive binomial weight normalized by $(1+x_k)^h$ is the binomial mass with parameter $b_k$. The indicated binomial window around its mean has probability at least $1-2e^{-b_k h/12}$ (e.g. the elementary binomial Chernoff inequality); here $b_k h\to\infty$. The lower endpoint excludes $j=0$. Excision costs at most $|G_h|O(e^{-c_1m})$ even if one uses only the full-root positive lower bound. Finally, $b_k/2\ge e^{-Gk}/4$ eventually exceeds $1/(1000\ell)$, whereas $2b_k<2e^{-Gk}\le2e^{-gk}<p_k$. The displayed lower growth uses $\log(1+x)\ge x/2$. This gives an *actual* obstruction, not a fictional family of arbitrary unsigned words: the upper Hellinger mechanism cannot finish the unresolved strip at fixed coindex or even coindices below a fixed small multiple of $\log\log N$. There is **no claim that its signed mass is large**. Any proof at bounded coindex must cancel those root phases or avoid paying their summed positive mass. The centered high-density part of (3) at fixed coindex does not assert any uniform gap for the broad folded operator of TRACE1972/2041.
