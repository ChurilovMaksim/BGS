# Native exclusion of exact commutant concentration in a polynomially small centered Weyl ball

**Claim:** `BGS-TRACE-1099`.
Literal \(U_N=e^{iN\tau A_N}M_N\), \(\tau=10^{-80}\), zero characteristic at \(N=41^n\). Let \(T_N=\operatorname{Ad}(U_N)\) be unitary on normalized HS operators, \(\Pi_U\) its eigenvalue \(1\) projection, and \(P_R\) the orthogonal projection onto all centered nonzero Weyl labels \(0<|v|_\infty\le R\) (ordinary magnitude, not conductor). There are fixed \(c_*,C,\beta>0\), depending on the literal classical dynamics, such that for \(1\le R\le N^{c_*}\),
\[
 \|P_R\Pi_U\|^2
   \le C\frac{1+\log(1+R)}{\log N}+C N^{-\beta}.
\tag{1}
\]
In particular this is \(o(1)\) for \(R=N^{o(1)}\); choosing \(0<\delta<c_*\) sufficiently small bounds it by \(1/2\) for \(R=N^\delta\), all sufficiently large \(N\). Thus every exact native commutant operator \(Y_N\) of normalized HS norm \(1\) with mass \(1-o(1)\) in \(|v|\le N^\delta\) is asymptotically scalar in normalized HS, uniformly among all powers and over the full commutant without any eigenvalue simplicity. This is stronger than fixed-symbol estimates and distinct from low-conductor claims, since most labels in this ball have maximal conductor. It does not cover merely \(|v|=o(N)\).

## 1. Uniform centered-band mixing at short lags
Standard exponential correlation decay for centered smooth observables of a mixing Anosov diffeomorphism and its smooth volume gives fixed \(C,s,\nu>0\),
\[
 |\langle b,a\circ F^r\rangle_{L^2}|
        \le Ce^{-\nu r}\|a\|_{C^s}\|b\|_{C^s},
 \qquad r\ge1.
\tag{2}
\]
The actual area-preserving analytic map is topologically conjugate to the hyperbolic mixing cat and its area is the SRB measure, so the hypotheses hold for either fixed Egorov orientation. The classical exponential correlation estimate is the Bressaud--Liverani mixing theorem for smooth mixing Anosov diffeomorphisms (*Anosov diffeomorphisms and coupling*, EXT-BRESSAUD-LIVERANI-2002-MIXING). Closely related coarse-grained estimates appear in Fannjiang--Nonnenmacher--Wołowski, *Relaxation time of quantized toral maps*, Ann. Henri Poincaré 7 (2006), 161–198 (arXiv:math-ph/0406055), §4.1. Bernstein directly from Cauchy--Schwarz on the \(O((1+R)^2)\) Fourier modes gives \(\|a\|_{C^s}\le C_s(1+R)^{s+1}\|a\|_{L^2}\) (take \(s\) integer). Thus the block mixing bound for both functions centered and bandlimited is \(C(1+R)^{2s+2}e^{-\nu r}\).

Quantitative Egorov here can be proved without using an external growing-symbol theorem. In the zero-characteristic Weyl convention complex global Weyls indexed by the integer lattice have exact product \(D_kD_l=e^{\pm i\pi\sigma(k,l)/N}D_{k+l}\), with conjugation by \(M_N\) exact for \(S\). The commutator term of the fixed finite Fourier \(g\) involves \(2N\sin(\pi\sigma/N)\); comparison to the classical Hamiltonian generator in the matched time convention leaves coefficient error bounded by \(C N^{-2}|\sigma|^3\) for all integer indices. Hence uniformly in the smooth symbol \(a\), in operator norm (also normalized HS),
\[
 \|\,iN[\operatorname{Op}_N(g),\operatorname{Op}_N(a)]
                      -\operatorname{Op}_N(\mathcal L_g a)\|
   \le C_g N^{-2}\sum_{l\in\mathbb Z^2}
                   |\widehat a(l)|\,|l|^3
   \le C_g' N^{-2}\|a\|_{H^5}.
\]
The last step is Cauchy--Schwarz, since \(\sum_l (1+|l|)^{-4}<\infty\) in dimension two. Differentiate the conjugated interpolation between \(\operatorname{Op}_N(a)\) and its classical kick transport and integrate over the fixed time, with exact unitary conjugations bounding the error; fixed time smooth pullback is bounded on \(H^5\). Compose with the exact linear Egorov and telescope. Chain rule on the compact torus and area preservation give \(\|a\circ F^r\|_{H^5}\le C e^{Cr}\|a\|_{H^5}\). Thus
\[
 \|T_N^r\operatorname{Op}_N(a)-\operatorname{Op}_N(a\circ F^r)\|_{2,N}
   \le C N^{-2} e^{Cr}\|a\|_{H^5}.
\tag{3}
\]
No quantization modulus collision causes an error here, since the absolute Fourier product expansion already includes all aliases.

For the projected classical term, let \(R<N/4\). Exact Weyl trace orthogonality leaves only the Fourier coefficient of \(a\circ F^r\) at \(v\) and its aliases \(v+N\ell\), \(\ell\ne0\), each with modulus-one phase. For each such centered \(v\), \(\sum_{\ell\ne0}|v+N\ell|^{-4}\le C N^{-4}\). Cauchy--Schwarz over \(\ell\), then summing squares over distinct label residue classes \(v\bmod N\), proves that the aliasing vector has \(\ell^2\) norm at most \(C N^{-2}\|a\circ F^r\|_{H^2}\). The original band quantization has exact \(\|\operatorname{Op}_N(a)\|_{2,N}=\|a\|_2\). Combining (2), (3) and \(\|a\|_{H^5}\le C(1+R)^5\|a\|_2\) gives the **full centered block** estimate
\[
 \|P_R T_N^r P_R\|
    \le \min(1,C(1+R)^{2s+2}e^{-\nu r}
                    +C N^{-2}e^{Cr}(1+R)^5).
\tag{4}
\]
For negative \(r\) use the adjoint, no sign change or extra dimension factor.

## 2. Finite-time averaging and conclusion
Choose \(H=\lfloor c\log N\rfloor\) and \(c_*>0\) so small that \(Cc+5c_*<1\). Uniformly over \(r<H\), \(R\le N^{c_*}\), the second term of (4) is \(O(N^{-1})\). For any unit \(X\) in \(P_R\), let \(B_H=H^{-1}\sum_{t=0}^{H-1}T_N^t\). Since \(\Pi_U B_H=\Pi_U\),
\[
 \|\Pi_U X\|_2^2\le\|B_H X\|_2^2
 \le H^{-1}+\frac2H\sum_{r=1}^{H-1}\|P_R T_N^r P_R\|.
\]
Set \(r_0=\lceil\nu^{-1}\log(C'(1+R)^{2s+2})\rceil\). For \(r<r_0\) use 1; for \(r\ge r_0\) sum the geometric tail of the first term of (4). The result is \(C(1+\log(1+R))/H+O(N^{-1})\) even if \(r_0>H\) (then it is merely not sharp). Taking the supremum and adjoint gives (1). For a trace-zero normalized member \(Y\) of the native commutant, \(\|P_{N^\delta}Y\|_2^2\le 1/2\). For a general commutant member, apply this to its trace-zero residual; its nonzero Weyl mass is \(1-|\mathrm{tr}_N Y|^2\), so at least half that mass must lie outside \(N^\delta\). This proves the claimed uniform exact obstruction.

The same \(B_H\) argument with phases \(e^{-it\theta}\) and Fejér dominance gives (up to an absolute constant) the right-hand side of (1) for \(\|P_R E_{T_N}(I)P_R\|\), uniformly for all arcs \(I\) of radius \(1/H\) around any angle. This concerns the *centered Weyl block* of the conjugation spectrum, not unmarked level spacings of \(U_N\).

## 3. Scope and prior literature
The growing low-magnitude cutoff is controlled by deterministic native angular transfer and classical mixing over a logarithmic corridor; the physical fixed map is not perturbed or noise averaged. Closely related coarse-grained Fourier sandwich and logarithmic semiclassical estimates are already present in Fannjiang--Nonnenmacher--Wołowski (2006). The purpose here is their native full-commutant spectral-projection consequence, with an explicit scale budget and exact fixed Hamiltonian remainder, not any broad novelty claim about quantum relaxation. This neither closes the full \(o(N)\) chord problem nor implies a pinned native \(q_{jT}\) bound or a BGS asymptotic. It should not be confused with the bare-cat \(O(\epsilon)\) high-digit arithmetic result or the same-classical-map counterexample that lacks quantitative symbol Egorov.
