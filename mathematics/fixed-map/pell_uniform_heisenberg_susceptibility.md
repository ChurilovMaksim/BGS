# A uniform Heisenberg susceptibility and the native first-order selection rule

Claim: **BGS-TRACE-380**.

**10 December 2026.** This strengthens the [full-window response](pell_signed_full_band_edge_response.md) for the *same* unit charges, actual quantizer and original strict mask. In the previous notation let $\tau$ now vary, and write $\Delta_N(\tau)$ for that physical marked-minus-unmarked normalized energy. With $\Gamma=2KI_w$ one has on all odd Pell periods $r\to\infty$, $N=u_r$:
\[
 \Delta_N(\tau_N)=\tau_N L_N
       +(N\tau_N/r)^2\,[\Gamma+o(1)]
 \quad \text{whenever }0< N^2|\tau_N|\longrightarrow0.                \tag{1}
\]
There is **no lower bound at all** on $|\tau_N|$ in this assertion. The explicit $L_N$ below is the true derivative of the finite strict-window statistic at zero, not a fitted coefficient. It satisfies $|L_N|\le C r/N^3$. Consequently the uncorrected second term is the leading asymptotic whenever $r^3N^{-5}=o(|\tau_N|)$, for **every odd period**, not just prime periods. The even part $[\Delta_N(\tau_N)+\Delta_N(-\tau_N)]/2$ has the displayed quadratic limit after scaling for all nonzero shrinking couplings in (1). None of these limits fixes a nonzero $\tau$.

At the original $\tau=10^{-80}$ the **unsubtracted** full-mask contrast obeys $\Delta_N>34(N\tau/r)^2$ for every odd $47\le r\le105$, extending the preceding finite proof. This includes periods with large proper-divisor returns: the absolute short-return count alone does not give this extension.

## Exact finite linear response

Write $G(w)=\operatorname{Op}_N[g(\cdot+w/N)]$, and use the exact finite displacements $d_l$ including the factor $(1-\lambda^{-m})^{-1}$ from the [physical centered word](marked_energy_finite_all_time.md). Put $H(w)=-N^2[(G(w)+G(-w))/2-G(0)]$ and $h_m=\sum_{l=0}^{m-1}H(d_l)$. All these Hermitian matrices retain the same 32 nonconstant raw Weyl labels. Then, with the original strict $N<m<2N$ throughout,
\[
 L_N=\frac{2}{N^3}\sum_m f(m/N)
      \Im\!\left[\overline{\operatorname{Tr}M^m}\,
                       \operatorname{Tr}(h_m M^m)\right].               \tag{2}
\]
At $\tau=0$ the two centered and central products equal $M^m$ up to the already separated common phase. Their *amplitude derivative difference* is $-i\,\operatorname{Tr}(h_m M^m)/N$: differentiate the finite product once in $\tau$, take the average of the two translations, and cycle each $M^l$ conjugation through $M^m$. As $\mu=1+O(\tau^2)$, its first derivative at zero vanishes. These facts prove (2), including its sign. For $r\mid m$, $\operatorname{Tr}(h_m M^m)=0$ exactly.

## No artificial linear-times-exponential error when the coupling is arbitrarily tiny

For the resonant times in (1), the previous replacement of the full endpoint by an infinite edge at cost $O(|\tau|\lambda^{-m/2})$ should **not** be divided by $\tau^2$. Instead split the **exact** finite centered word in two, retaining every actual displacement. Put $k_l=l$ for the early half (including the middle index at odd $m$), $k_l=l-m$ for the remaining late half. Factoring out the physical $U$'s and cycling the trace puts their relative kicks into the order “late, early”, conjugated by $U^{k_l}$, exactly as for the compatible infinite edge. Call the resulting symmetric average $A_m$. Then $\eta_mY_m=\operatorname{Tr}(U^m A_m)$ exactly. With $\widetilde H_m=\sum_l M^{k_l}H(d_l)M^{-k_l}$, the proof of (3) in [the contact calculation](pell_centered_mark_contact.md) gives
\[
 A_m=I-i(\tau/N)\widetilde H_m+O_{\rm op}(\tau^2),\qquad
 \operatorname{tr}\widetilde H_m=0,\qquad
 \|\widetilde H_m-H\|+\|h_m-h\|_{\mathcal W}=O(\lambda^{-\lfloor m/2\rfloor}). \tag{3}
\]
Here $H$ and $h$ denote the corresponding two infinite bare Hessians. For uniformity of the first estimate, $\sum_l\|d_l\|_\infty<1$ and $\sum_l(1+|k_l|)\|d_l\|_\infty^2=O(1)$: the two geometric arms have exponents $l$ and $m-1-l$, and $|k_l|$ is at most $1+\min(l,m-1-l)$. The last assertion follows directly from
\[
 \|H(w)-H(v)\|_{\mathcal W}\le (2050/2)(\|w\|_\infty+\|v\|_\infty)\|w-v\|_\infty .
\]
Compare near each side with its pure geometric arm, and add the omitted pure tails; the sum of displacement errors is less than $4\lambda^{-\lfloor m/2\rfloor}$. This also gives the concrete $10000\lambda^{-\lfloor m/2\rfloor}$ bound for $\|h_m-h\|_{\mathcal W}$, as well as $\|h_m\|_{\mathcal W}<278$ for $m\ge u_{23}$. The equality $\operatorname{tr}\widetilde H_m=0$ follows from the unchanged nonconstant support of each unconjugated matrix, with $N>18$.

Apply the resonant exponential expansion of the preceding note with this $\widetilde H_m$ in place of $H$, keeping its *zero* bare trace. The leading coefficient is $r\operatorname{tr}(\widetilde H_m G^\#)=K+O(N^{-2}+r\lambda^{-\lfloor m/2\rfloor})$ by (3). All other errors after division by $m\tau^2/r$ are $O(r/m+r^2N|\tau|+mN|\tau|)$ by the preceding calculation. In particular no error now contains $1/|\tau|$. The resonant intensity, summed against the original mask, contributes $(N\tau/r)^2[\Gamma+o(1)]$ throughout (1).

## The far-clock quadratic residual after exact linear extraction

Use the modular Weyl coefficient norm. After factoring $M^m$ to the right, the centered word at translation parameter $s$ is a product $P_m(s)$ of exponentials with generators $ix\,G_l(s)$, where $G_l(s)=M^l G(s d_l)M^{-l}$ and $x=N\tau$. In its second derivative in $s$, terms using two first derivatives of generators have total norm at most $e^{2m|x|}48^2\tau^2(\sum\|d_l\|_\infty)^2$. In terms with one second derivative remove all exponential factors, leaving $ix\sum G_l''(s)$. The additional error is at most $e^{2m|x|}\,2m|x|(2050|\tau|/N)\sum\|d_l\|_\infty^2$: telescope the exponential slots, whose total generator-norm length is at most $2m|x|$, including both parts of the differentiated exponential. Integrating the centered second-difference kernel gives
\[
 \left\|\frac{P_m(1)+P_m(-1)}2-P_m(0)
    +\frac{i\tau}{N}\sum_l M^lH(d_l)M^{-l}\right\|_{\mathcal W}
 \le e^{2m|x|}(576+1025m)\tau^2 .                                    \tag{4}
\]
In particular this is $O(m\tau^2)$, not $O(|\tau|/N)$, in the range of (1). This prevents the full collection of off-resonant clocks from producing a hidden quadratic contribution.

For $d=\gcd(m,r)<r$, let $V_d=u_d$. In fact $|\operatorname{Tr}(W(v)M^m)|\le V_d$ for all raw Weyl labels. Indeed $C^m-I$ and $C^d-I$ have identical kernels and images mod $N$, because each of $C^m,C^d$ is a positive power of the other modulo $N$. The [Pell scalar-return identity](uniform_orbit_overlap.md) gives $C^d-I=2u_d P^d$ for odd $d$, where $P$ is integral unimodular. Further $u_d\mid u_r$: the real part of $(u_d+v_d\sqrt2)^{r/d}$ is divisible by $u_d$ since $r/d$ is odd. It follows that the common kernel is $(N/u_d)(\mathbb Z/N)^2$ and has size $u_d^2$. The claimed trace bound follows by tracing Weyl conjugation.

For clarity, let $q=\operatorname{Tr}M^m$, $p=\operatorname{Tr}U^m$, $z=-i(\tau/N)\operatorname{Tr}(h_mM^m)$ and $\delta=\eta_mY_m/\mu-p$. At literal odd $23\le r\le105$ the preceding bounds imply $|p|\le21V_d$, $|p-q|\le42mN|\tau|V_d$, $|z|\le278|\tau|V_d/N$, $|\delta-z|\le 50000m\tau^2 V_d$. For the last estimate use (4), $e^{2m|x|}<21$, $1-\mu<106\tau^2$, $\mu^{-1}<1.01$. The same constants are valid eventually along (1) with $1-\mu\le60000\tau^2$: the extra term is then absorbed by $m\to\infty$. Now
\[
 \left| |p+\delta|^2-|p|^2-2\Re(\overline qz)\right|
 \le 2|p|\,|\delta-z|+2|p-q|\,|z|+|\delta|^2
 \le 3000000\,m\tau^2 u_d^2 .
\]
For the last term use $(a+b)^2\le2a^2+2b^2$ with the two bounds for $z$ and $\delta-z$; $m\tau^2<10^{-8}$ suffices here. Put $S_r=\sum_{d\mid r,\ d<r}u_d^2/d$. Each $d$-divisible subsequence has $f$-mass at most $N/d+20$. Thus the full off-return quadratic residual after subtracting (2) costs at most $7000000\tau^2 S_r$; after scaling, $7000000r^2 S_r/N^2=o(1)$ since $S_r=O(\lambda^{r/3})$. This proves (1).

## Why high-return multiplicities do not enter the first derivative

In the superoperator trace for $|\operatorname{Tr}(W(v)M^m)|^2$, tracing Weyl conjugation inserts the character of the symplectic pairing with $v$ on the finite subgroup $\ker(C^m-I)$. Unless this character is trivial the sum is zero; equivalently both coordinates of $v$ must be divisible by $u_d$. For every odd $d\ge5$ one has $u_d\ge41$, while $h_m$ and $h$ have **only nonzero native labels with $|v_1|\le9,|v_2|\le1$**. Thus their two inserted traces vanish identically at every such $m$. For $d=3$ only the two labels $(\pm7,0)$ can remain. In particular the first response sees no $u_d^2$ weight at large proper divisors, even though the quadratic residual bound does. This use of the actual symbol cannot be inferred by treating eigenangles as a generic clustered point set.

Replacing $h_m$ in (2) by $h$, the resulting $g_m=\Im(\overline{\operatorname{Tr}M^m}\operatorname{Tr}(hM^m))$ is exactly $r$-periodic and odd under $m\mapsto -m$, since $h$ is Hermitian and $M^r$ is scalar. Its sum over a period is zero. Each residue of the $r$-clock has total $f$-weight within 40 of $N/r$ on the strict original window. With $S'_r=1+\mathbf1_{3\mid r}49/3$, there are at most $r/d$ residues per surviving $d$, hence $\sum_{k=0}^{r-1}|g_k|\le278r S'_r$. The actual replacement error has the same restricted support and costs at most $10000\lambda^{-\lfloor N/2\rfloor}(N+20r)S'_r$ before multiplying by $2/N^3$. Therefore $|L_N|\le23000 r S'_r/N^3$. This proves the claimed all-odd threshold. The open lower boundary of the original mask was retained; no pointwise cancellation of the $d=1$ first variation is assumed.

Finally at the literal coupling, before using the strict positive resonant lower of the preceding note, the cost of *all* off-resonant clocks relative to $(N\tau/r)^2$ is at most
\[
 23000 r^3 S'_r/(N^5|\tau|)+7000000r^2 S_r/N^2.
\]
At odd $49\le r\le105$ this is less than one; at $r=47$ it is less than nine while the strictly positive resonant coefficient is greater than 200 including the mask endpoints. This proves $\Delta_N>34(N\tau/r)^2$ throughout the stated contiguous range. The [exact rational replay](../../computations/verification/replay_pell_signed_full_band_edge_response.py) checks these guards, the sign of (2) against literal finite-word derivatives, and the residual cyclic cancellation on actual small matrices. The [Lean 4.33.1 certificate](../../formalization/Bgs/PellMarkedResponse.lean) checks the exact raw 32-mode coefficient, the two surviving modulus-seven modes, all-modulus native support exclusion (including every Pell index at least five), the three named exact Pell dimensions and all 30 finite off-clock integer budgets. Its coefficient, finite guards and modulus-seven checks use no axioms; the general support exclusion uses only the standard propext and Quot.sound. It does **not** formalize the dynamical/trace proofs, the limit, or the mask quadrature.
