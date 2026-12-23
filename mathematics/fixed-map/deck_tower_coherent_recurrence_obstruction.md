# Coherent tower-transport obstruction with the complete deck bounds retained

**BGS-TRACE-1072.**

This is a deterministic **nonnative diagnostic**, not a comparison replacing the literal physical generator \(g\) and not a counterexample to its BGS problem. It shows that the whole one-step deck estimates, their induced relative tower block equidistribution, a fixed small smooth Anosov deformation, narrow physical label tails, the short scalar prefix, and simple all-power spectrum, absence of root-of-unity pair ratios, and phase velocities do not force coherent Pell return decay.

Keep the same \(N=41^n\), bare \(M_N\), \(\tau=10^{-80}\), and native \(A_N\) for the *small inner term*. Let
\[
 b(q,p)=\cos(2\pi q)+\cos(2\pi p),\quad B_N=\mathrm{Op}_N(b),\quad
 W_N=e^{iN\tau B_N},\quad \eta_N=N^{-5},
\]
\[
 \widetilde U_N=W_N(e^{iN\eta_N A_N}M_N)W_N^*,
 \qquad
 \widetilde K_N=\widetilde U_N M_N^* .
 \tag{1}
\]
The honest limiting classical deformation is the fixed smooth map \(\Phi_b^\tau S\Phi_b^{-\tau}\) (with the same Hamiltonian unit conventions as the project); it is conjugate to the cat, still area-preserving Anosov. It is not the literal native map for \(g\). The extra \(N^{-5}\) kick only removes exact spectral coincidences. This choice intentionally preserves the hidden coherent return mechanism of the coboundary.

## 1. Complete deck for the comparator

First take the exact coboundary kick
\[
 K_N^{(0)}=W_N M_NW_N^*M_N^*
         =e^{iN\tau B_N}e^{-iN\tau \operatorname{Op}_N(b\circ S)}.
\]
The sign of \(S\) may be reversed under the alternate convention, with the same argument. The mixed graph action \(\Phi\) is real analytic, periodic, and
\[
 \Phi/\tau=G+O_{\mathrm{analytic}}(\tau),\qquad G=b-b\circ S.
 \tag{2}
\]
More explicitly, on the complex product strip .002 the error in \(\Phi-\tau G\) is bounded by \(10^{12}\tau^2\). This modest bound follows from the same two-stage small-time mixed graph as in the actual two-kick certificate: both real analytic Hamiltonians and their first two derivatives are bounded by \(10^4\) on .01, their fixed flows remain within \(O(10^4|\tau|)\) of the initial chart, the output q map has derivative \(I+O(10^5|\tau|)\) and can be inverted inside .002, and \(\partial_t\Phi=h(q,p+\partial_q\Phi/(2\pi))\) differs from its stage symbol by \(O(10^{10}|\tau|)\). The second stage starts with the first stage's phase and transport amplitude, so it is not an independent semiclassical approximation. The column WKB yields a smooth amplitude and \(O_\tau(N^{-1})\) normalized mixed-grid \(L^2\) error by the fixed-time unitary Duhamel residual estimate.

Here is a direct uniform finite-type margin. The support of \(G\) is the eight labels
\(\pm(1,0),\pm(0,1),\pm(3,4),\pm(2,3)\), each coefficient of modulus \(1/2\). On the direction \(w=(1,3)\) their integer dot products are the distinct nonzeros \(\pm1,\pm3,\pm11,\pm15\). (For inverse \(S\) the last two are \(\pm9,\pm7\), also distinct.) For a centered shift \(h\ne0\), put \(u=\|h\|_\infty\) and \(G_h(z)=(G(z+h)-G(z))/u\). At least one of its two fundamental Fourier coefficients has modulus at least 2, by \(2|\sin(\pi u)|\ge4u\) for \(0<u\le1/2\). At any z, the eight values \((2\pi i)^{-r}\partial_w^r G_h(z)\) for \(r=2,\ldots,9\) recover the eight Fourier amplitudes times their phases via a Vandermonde: multiply each amplitude by \(n^2\), then invert degrees 0 through 7. A row is the coefficient vector of a Lagrange polynomial whose absolute sum is at most \(16^7\), since every node has modulus at most 15 and the integer denominators are nonzero. Thus at every point some such normalized derivative is \(\ge 2/16^7\) in absolute value. Cauchy applied to (2) also bounds the derivatives through order 9 of the shift quotient error uniformly \(<10^{-20}\), including \(u\downarrow0\) using one extra derivative. For example direction \(w\) may use .0003 complex radius and the remaining extra coordinate derivative .001, both inside .002, yielding a bound \(\ll 10^{55}\tau<10^{-24}\). Hence the margin persists for \(\Phi/\tau\). Compact real charts and one-dimensional van der Corput give order at least \(1/9\), independent of shift and any added affine term, since all derivative orders used are \(\ge2\).

For completeness the exact mixed symbol of \(T_a K_N^{(0)}T_b^*\) is its symbol shifted by \(h=(a_x/N,-b_p/N)\), times a unit scalar and the linear character with frequency \((a_p-b_p,a_x-b_x)\). Thus \(\operatorname{tr}_N((K_N^{(0)})^*T_aK_N^{(0)}T_b^*)\) is a mixed-symbol overlap with phase \(N[\Phi(z+h)-\Phi(z)+2\pi\ell\cdot z]\), \(\ell=((a_p-b_p)/N,(a_x-b_x)/N)_{\rm cen}\). The mixed-grid Parseval error is \(O_\tau(N^{-1})\). By finite Poisson summation the noncentered aliases are uniformly nonstationary and summable, since the action gradients are tiny and \(\ell\) is centered. For the centered integral, if \(|\ell|\lesssim u\) use the finite type above at parameter \(Nu\). If \(|\ell|\) is larger than a fixed multiple of \(u\), the affine gradient dominates the \(O(\tau u)\) action difference and one integrates by parts at parameter \(N|\ell|\). The case \(u=0\) is a pure affine coefficient. Finally \(N(u+|\ell|)\) dominates both centered label norms, by the torus triangle inequality. Hence all deck entries obey \(C_\tau(1+\|a\|_{\rm cen}+\|b\|_{\rm cen})^{-1/9}\), in particular the project \(1/21\) bound.

The strict constant gap \(\sup_{(a,b)\ne(0,0)}|\operatorname{tr}( (K_N^{(0)})^*T_aK_N^{(0)}T_b^*)|<q_\tau<1\) for large N follows as with the native complete deck: handle large labels by decay, and bounded labels by ordinary smooth fixed-time Egorov. If a resulting classical overlap of characters has modulus one, it must be constant phase pointwise. Homotopy of the kick to identity forces the two label frequencies to coincide. For a common nonzero frequency this would make its projection of the classical displacement constant. In mixed coordinates that projection is a nonzero directional derivative of \(\Phi\); periodicity would make that derivative zero. The two fundamental Fourier coefficients of \(\Phi\) from (2) forbid it. Thus each nonzero bounded-label limiting overlap is strictly below one, giving the uniform constant after a finite cutoff.

The actual relative kick in (1) is \(W_Ne^{iN\eta_N A_N}(M_NW_N^*M_N^*)\), and differs from \(K_N^{(0)}\) in operator norm by \(O(N\eta_N)=O(N^{-4})\). This preserves the whole-deck \(1/21\) bound and uniform gap, by trace Cauchy. The character coefficient bound and coefficient maximum follow by the same exact deck identities as for the native kick. Moreover all three exponentials have fixed finite Weyl supports in their generators. Expanding the product in Taylor series and collecting total degree gives an exponentially small normalized HS tail outside \(\|v\|_\infty\le C\tau N\) for a fixed sufficiently large \(C\): total degree r can shift a lifted label by at most \(9r\), and the multinomial estimate is bounded by \((4N\tau+2N\eta_N)^r/r!\). This retains the narrow Weyl symbol input for oldform scattering as well as the full-deck bound.

Consequently the exact character-block formulas of the actual tower note apply to (1): the fixed residual average is \(d^{-2}+O_\tau(N^{-1/21})\); individual block error is \(O_\tau(d^2 N^{-1/21})\) and relative for \(d^4 N^{-1/21}\to0\); the true diagonal aggregate is again \(d^{-2}+O_\tau(N^{-1/21})\).

## 2. Coherent Pell return despite all these one-step estimates

Let \(T=5N/41\), \(\gamma_N I=M_N^T\). The zero-character bare scalar return and telescoping give for every fixed \(k\)
\[
 \|\widetilde U_N^{kT}-\gamma_N^k I\|_{\rm op}
 \le kT\,\|e^{iN\eta_N A_N}-I\|_{\rm op}
 \le C_k N^2\eta_N=O_k(N^{-3}).
 \tag{3}
\]
In particular at all those times every tower projector \(P_\alpha\) of any available rank has retained normalized block norm tending to one uniformly in its character. At one step it had the tiny block retention described above. The exact limiting mechanism is \( (W_N M_N W_N^*)^m=W_N M_N^m W_N^*\), and is coherent, not a Markov reinjection.

The normalized traces of (1) differ from the bare traces by \(O(mN\eta_N)\) for \(|m|\le CN\), and ordinary traces in the short prefix by \(O(mN^2\eta_N)\). Hence they satisfy the same coarse short-trace, arc and Abel-energy caps as the bare example. At \(k=12\) the positive physical weight gives \(V_N(\widetilde U_N)\ge w(60/41)-o(1)=19600/1681-o(1)>11-o(1)\), so in particular neither the rare-return decay nor \(8/3\) follows from the listed inputs. The entire finite-band form-factor difference to the bare reference is \(O(N^3\eta_N)\) by the same telescoping bound.

By FM-008 at nonzero algebraic \(N\eta_N\), the comparator has simple spectrum at every nonzero power, and ratios of distinct eigenvalues are transcendental. Along its inner parameter path \(\eta_N+s/N^2\) the algebraic-pin parametric transversality theorem applies as well: pairwise level velocities are distinct at zero. Thus exact absence of aliases, and exact nonstationarity of individual gaps, do not invalidate (3). The comparator has **not** preserved the literal fixed \(g\), its exact conserved bare kick relation with that generator, or any of its full homogeneous word phases. Those extra physical data must do real work in an actual long-time proof.

Targeted prior search found the stochastic coboundary results and pinned isospectral branches but not this exact one-step/full-deck/Pell-return obstruction; no priority claim is made. It is a nonnative diagnostic of those inputs, not an actual-map limit theorem or assumption that the native kick is a coboundary.


Only the stated complete-deck bounds and pair-ratio simplicity are preserved; no preservation of the literal sharp Weyl coefficient moments or of full projective phase independence is asserted. The previously established native non-C¹-conjugacy and native generator obstructions exclude this coboundary comparator. Direction choices here use the physical q,p convention S or S inverse.
