# A protected nonfunctional gas: isolated null and double contacts

Registered scope: **BGS-TRACE-875**.

This argument concerns an explicit separated subset of the original physical two-lag exact-half overlap. Use macroscopic port length \(k\asymp d\), a lag \(\ell\), \(h=\gcd(k,\ell)\) and \(q=k/h\), in the guarded large-\(h\), logarithmically growing-\(q\) range of [TRACE-872](physical_native_functional_contour_large_h.md). Start from an exact strict functional skeleton in the two-lag comparison. At selected isolated bottom dates replace its ordinary assignment by either a null (matches neither candidate) or a double (matches both). There are \(n\ge1\) nulls and \(m\ge1\) doubles. On remaining dates the functional matching is strict. The old functional color of a new contact is determined by its pure ordinary separation collars, not by optimizing an absolute bound after seeing labels. The expanded physical collars and their \(\pm\ell\) translates (including the \(\pm2\ell\) mirror incidences and all mask dependencies) are disjoint between selected motifs and disjoint from all nonordinary external contour/cap/fibre dependencies. There are pure ordinary \(R=C\log d\) paired paths for the required exterior sides. Isolated motifs, not consecutive null runs or overlapping guards, are asserted here.

## Exact gates and veto contractions

In old color 0 at a null date \(t\), put \(z=x_t\), \(p=y_t\) free, \(u=x_{t+\ell}\), \(v=x_{t-\ell}\). Its exact gates are \(p\ne z,u\). Its predecessor ordinary tested edge enforces \(z\ne v\); retain this as a hard internal veto. In particular neither summed label \(p,z\) ever enters outer inclusion--exclusion. The physical left/right neighbors are \(x,y\). The raw nil kernel is exactly
\[
  \sum_{z\ne v,\ p\ne z,u}A_{xz}A_{zy}\overline{B_{xp}B_{py}}
  =[(A^2)_{xy}-A_{xv}A_{vy}]\overline{[(B^2)_{xy}-B_{xu}B_{uy}]}
     -\sum_{z\ne u,v} M_{xz}M_{zy}.
\]
It is bounded in max by \(C/d\) by fixed-power flatness, even when the fixed values \(u,v\) happen to coincide. This is the ordinary bridge normalization, no extra free \(d\). In old color 1 reindex the local bottom assignment around \(t+\ell\) and use relative shift \(-\ell\); the retained predecessor tested veto is then at the corresponding original \(t+\ell\) date. Guard translations are as stipulated.

A double at \(s\) forces the single equality \(x_s=x_{s+\ell}\), with the ordinary old-color value for \(y_s\); it consumes one tested-edge rank. With old monochrome guards these modifications make both shores nonfunctional. On the other shore at least one null and one double are witnessed under the inverse two-lag test; additional defects there are allowed. The null may remove the original old-color match, whereas each double adds its opposite-color match. Thus the sum of the two match counts is \(k-n+m\); the two exact half budgets imply \(m\ge n\) (for odd \(k\) the constraint is stronger). The separate quota conditions are imposed exactly; only their magnitude bound is enlarged to \(m\ge n\). In particular a homogeneous skeleton cannot contribute: at least \(k/2\) added opposite matches would be required, and the separated packing has \(n+m=O(k/R)\).

At a null with two clean exterior paired collars (only integrated exterior slots count for dirt), coherently sum the external variables and obtain
\[
 d^{-2}\sum_{z\ne v,\ p\ne z,u}
           (B^*\operatorname{diag}(w)A)_{p,z}
           (A\operatorname{diag}(\widetilde w)B^*)_{z,p},
\]
where the weights are the scaled \(M^R\) rows/columns. The \(p\ne z\) veto leaves only off-diagonal factors. Each has normalized HS norm \(O(e_R)\), with \(e_R=|\sigma|+1/N+\rho^R\), since the equal-angle unitary stationary part is scalar identity, the angular normalized HS change is linear, the small-mark perturbation of \(M\) is \(O(1/N)\), and the entry power sandwich controls the remainder. Thus the bridge is \(O(d^{-1}e_R^2)\). With one clean side, keep its off-diagonal matrix and contract it against the two opposite fixed top/bottom columns and the exact fixed veto diagonal masks. The resulting bridge bound is \(O(d^{-1}u_{\rm op})\), \(u_{\rm op}\ll\operatorname{polylog}(d)(|\sigma|+1/N)+\rho^R\); the column contractions do not lose a root factor. If both sides are dirty use the raw \(C/d\) kernel. Since the exterior slot ranges in any one nil lie on opposite sides within a single physical short guard, a tested edge cannot dirty both; two independent witnesses are required. The fixed primary values \(u,v\) do not count for exterior dirt and are held in all these contractions.

## Joint rank and quota entropy

Let \(\xi=CR/d\). Every forced double equality sits on ordinary retained knots, its endpoints are disjoint from other forced double endpoints and cannot witness any dirt in the enlarged guards. Choose an inclusion-minimal set \(F\) of outer tested edges witnessing dirt. A full tested cycle cannot occur in the union of \(F\) with the forced doubles: deleting a nonforced edge of a full cycle leaves its endpoints attached to their neighbors, except a forced endpoint is irrelevant to dirt in the first place. This would otherwise contradict minimality. (Any such hypothetical cycle contains nonforced edges because the forced edges are disjoint and the tested order grows.) Consequently the rank is \(m+|F|\). From conditional optional cycle completions one extracts \(d^{-m}\xi^{|F|}\) up to fixed powers per witness/forced condition. Choose private dirt incidences for witnesses to avoid a growing entropy factor from their ordering. No witness is shared across translated protected components or with the ambient functional caps; selected equality endpoints stay knots, so the exact rank loss survives the coherent local sums. Thus the local null activity multiplier is
\[
    a(\sigma)\le C\bigl(e_R^2+\xi u_{\rm op}+\xi^2\bigr)
\]
on an ordinary \(C/d\) bridge, and each separated double contributes \(C/d\) in the equality count.

The original global paired-path ledger counts a constant per knot, not per untouched link. Insertions of the \(n+m\) isolated modifications add only that many local cap/forced-rank cut points, and the packing makes this \(O(k/R)\); selected witness splits charge their constants into the rank. Gaussian damping is retained on clean collars and remaining ordinary powers (each dirty knot discards only bounded length). For unordered placements set \(A_\sigma=Ck a(\sigma)\) and \(D=Ck/d=O(1)\). Exact quotas and distinct placements give, on the absolute collapsed bound,
\[
  \sum_{m\ge n\ge1}\frac{A_\sigma^n D^m}{n!m!}
    \le e^D\sum_{n\ge1}\frac{(A_\sigma D)^n}{(n!)^2}
    \le C A_\sigma e^{C\sqrt{A_\sigma}}.
\]
There is no growing logarithm on the leading \(d\sigma^2\) term of \(A_\sigma\): the clean null term uses normalized HS with a uniform linear angle constant; the larger \(u_{\rm op}\) occurs only with \(\xi\). Thus \(A_\sigma\le C d\sigma^2+(\log d)^C(|\sigma|+d^{-1})\).

The nonconstant functional skeleton supplies its nonempty contour gas \(e^{G(\sigma)}-1\). On a fixed small angular window one may take \(G\le C_0d\sigma^4+(\log d)^C(|\sigma|+d^{-1}+\sigma^2)\) with \(C_0\) fixed, not a growing logarithm on the quartic term: for that part use the uniform entrywise column-angle bound in the width-one caps (the \(\sum_j j\rho^j\) return bound) rather than the polylogarithmic operator perturbation. Choose the fixed angular window small enough to absorb \(C_0d\sigma^4\) into the ordinary Gaussian. Complete the square for the linear terms from the Bessel exponent and the contour envelope, so the paired expression is bounded by \(C A_\sigma G e^{-c' d\sigma^2}\). The actual integrable physical kernel then gives \(O(d^{-1}\operatorname{polylog}d)\) at each fixed \(k,\ell\): the largest remaining angular term \(d|\sigma|^3\) integrates as \(O(d^{-1})\), and \(d^2\sigma^6\) as \(O(d^{-3/2})\). The constant residues cost smaller terms. On far angles the ordinary gap applies to the clean sides and rails; dense-bad skeletons already have exponential smallness from the raw skip/switch count. In either case the raw nil/double gas is at most \(e^{C\sqrt d}\) by the same exact quota pairing, dominated by that exponential saving.

This is after the physical-clock average, with exact gates determining the chart and no signed overcount through alternative skeletons. The usual common origins and roots permit summing qualified \(h\ge d^\epsilon\) lags as in TRACE-872. The result is not a bound for unprotected or interacting defects, and it does not determine the full nonfunctional residual.
