# The ordinary single-copy relative echo has a non-Haar phase law

**BGS-TRACE-521 (scoped).**

**Different endpoint convention.** In this note take the actual unwrapped
unitary $E_\ell(a)$ from equation (2) of the [open mixed Dirichlet arc](physical_native_mixed_dirichlet_arc_echo.md),
with the **numerical** coordinate endpoints $x,y\in\{0,\ldots,N-1\}$.
The unitary phase is fixed by that printed formula, not by an arbitrary
projective choice. Let $|\tau|\le10^{-80}$ be fixed, odd $N\to\infty$,
$\ell(N)\to\infty$. The ordinary $N$-dimensional relative unitary
\[
        R_N=U_N^{-\ell} E_\ell(1)
\]
has limiting empirical eigenvalue law $\sigma_\tau$ equal to the law of
\[
      \eta(X)=b(X)e(-\omega\{q_X\}),\qquad X\sim\mathrm{Haar}(\mathbb T^2),
                                                                    \tag{1}
\]
where $\{q\}\in[0,1)$, $\omega=3-2\sqrt2$ and $b$ is the continuous
boundary phase of the [smooth filter calculus](physical_native_smooth_dirichlet_boundary_calculus.md).
Moreover for each integer $a$, $U^{-\ell}E_\ell(a)-R_N^a\to0$ in
normalized tracial HS norm. This is a genuine relative evolution with
prescribed translated kicks and endpoints. It is not the spectral law
of $U_N$, and a change of arbitrary overall phase of each $E_\ell(a)$
without fixing a convention would change the single-copy law.

Indeed the arc's fixed-character end-product bound in operator norm
identifies $U^{-\ell}E_\ell(a)=B_{a,N}D(-a\omega)+O_a(\omega^\ell)$.
The finite-$r$ symbol of $B_{a,N}$ and its uniform tail were proved in
§2 of the smooth calculus. Approximate the bounded numerical-coordinate
jump $e(-a\omega\{q\})$ by bounded trigonometric polynomials in $L^2$
as there. The ordinary normalized trace of every fixed word then tends
to the product-symbol integral, giving (1) and the stated powers. No
Heisenberg-time propagation of a smooth symbol is used. At the doubled
level this numerical-endpoint convention gives the different angle
$\eta(X)\overline{\eta(Y)}$, hence its $a$th moment is the nonnegative
$|\int z^a d\sigma_\tau|^2$. The centered convention uses instead
the centered-difference kernel and can have either sign.

Already the **linear** response of $\sigma_\tau$ is non-Haar. For
$a\ne0$ and $s_a(\tau)=\int z^a d\sigma_\tau$,
\[
 \begin{split}
 L_a^{\rm num}&=\sum_{j\ge1,\, a=-k u_j}
 8\pi a\omega^j k c_{k,0}\, e(k\omega^j/2)\operatorname{sinc}(\pi k\omega^j),\\
 |s_a(\tau)/\tau-L_a^{\rm num}|&\le2\cdot10^5 |a|\sqrt{|\tau|}
                                  +5\cdot10^5 a^2|\tau| .           \tag{2}
 \end{split}
\]
For (2) simply integrate the conditional momentum coefficient (6) of the
[lacunary calculation](physical_native_dirichlet_boundary_lacunary_response.md)
against $e(-a\omega q)\,dq$ on $[0,1]$; the oriented half-interval phase
$e((n-a\omega)/2)$ must not be dropped. In particular at the literal kick
$N^{-1}\operatorname{Tr}R_N\to s_1$, where
$s_1/10^{-80}=-8\pi\omega(1/20+i/200)e(-\omega/2)\operatorname{sinc}(\pi\omega)$
to modulus error $<2.1\cdot10^{-35}$; in particular this is nonzero.
The limit is Haar at zero coupling. Since for $j\ge3$ only $k=-1$
contributes at $a=u_j$, $L^{\rm num}_{u_j}\to-8\pi c_{-1,0}/(\lambda-\omega)\ne0$.
Exactly the finite-union lacunary $L^4/L^2$ inequality and Fejér proof
in the preceding calculation show that the coefficientwise linear
variation of $\sigma_\tau$ is not a finite measure. Quantitatively
\[
        \|\sigma_\tau-\mathrm{Haar}\|_{\rm TV}
         \ge c|\tau|\sqrt{\log(1/|\tau|)}
\]
for sufficiently small $|\tau|$: Fejér order $H=\lfloor|\tau|^{-1/12}\rfloor$
has uniform error $O(\sqrt{|\tau|}H^2+|\tau|H^3)=o(1)$ after division
by $\tau$. No claim of singularity of an individual $\sigma_\tau$ or
of non-Haar eigenphases for the original Floquet operator follows.
