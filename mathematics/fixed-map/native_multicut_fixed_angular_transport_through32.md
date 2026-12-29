# Three finite angular transport certificates on the original 41-power tower

**Claim ID (candidate):** BGS-TRACE-997. **Scope:** finite literal
zero-character map at n=30,31,32. No limiting conclusion is drawn.
The fixed coupling is tau=10^-80. The Wasserstein metric is on the
circle in turns, using normalized empirical eigenangle measures.

## Statement and inherited input

Set \(N=41^n\), \(T=5N/41\), \(s=N\tau\), \(\kappa=s^2T\), and
\(\sigma_*=66037/160000\). Write the actual map as \(U=e^{isA}M\).
The bounds for \(T W_1(\nu_U,\nu_M)\) at the three levels are
\(1.345\,10^{-9},3.53\,10^{-7},9.65\,10^{-5}\), respectively.
Use the exact two dynamical skew conjugations, retained low correction
and midpoint bridge of [TRACE-813](physical_native_41_n33_full_M_orbit_local_trace.md).
Use the level-uniform nearest-mode collision estimates of
[TRACE-980](native_finite_scalar_erasure_flux_through29.md) and the
same coarse estimates as in [TRACE-982](native_finite_angular_transport.md).
In particular only the one-seam static comparison below is new here;
the predecessor's level-33 nearest-mode census is not imported.

Take the exact square \(L=10^{22}\) for \(n=30\) and \(L=10^{24}\)
otherwise. All three satisfy \(4\cdot41^{\lfloor n/2\rfloor}L<T\) and
\(T<10^{51}\). The collision cap is \(2\cdot41^{\min(v,\lfloor n/2\rfloor)}\)
at valuation depth \(v\); the divided-norm alignment retains two unit
roots. Keeping the nearest term using the displayed cutoff gives
\(H=9/8+128(n-1)\), \(G=9/8+32(n-1)\). With \(a=1.151\), their
coefficient \(a^2[\sqrt{2H}+\sqrt{2G}(1+6L/T)]\) is below 180.
Thus no estimate specialized to level 33 enters the coefficient.

Write \(b=150s\), \(h=s\sqrt{\sigma_*T/(8L)}\),
\(d_2=2bh+bs\), \(c=s+d_2\), and \(h_2=180s^2T/(2.8L)\).
Retain the complete low correction: \(B=(isA)_{\le L}+Y_{\le L}\).
The two inherited exact skew conjugations incur normalized one-step
nuclear error at most \(E_{\rm dyn}/T\), with
\[
 E_{\rm dyn}=T\{2b^3+2bh^2+4b^2h+h_2(2c+d_2)+cd_2\}.
\]
The Hermitian Stark modes of \(-iTB\) are bounded individually in
normalized Hilbert--Schmidt norm by
\(\gamma=\sqrt{\sigma_*\kappa}+180\kappa/\sqrt L\). This keeps the low
\(Y\) term, rather than estimating the comparison by discarding it.

## One seam and all static cuts

For the choice of seam on the \(T\)-angle grid, a block of signed mode
\(r\) crosses \(|r|\) seams; the boundary rank at a seam is supported
in two intervals of width \(L\). Average the nuclear opening cost
by Cauchy--Schwarz, using the mean boundary rank \(2L/T\) and mean
square Hilbert--Schmidt error at most \(L\|B\|_2^2/T\).
Fix one seam with opening cost at most \(\sqrt2 L\|B\|_2/T\).
It will not be reselected. The resulting bare phase lift is
\(D=2\pi R\) for integer ordered lifts \(R\), with exact common
edge phase \(\mu\) such that \(M=\mu e^{iD/T}\). Midpoint sampling
conjugates once by a half-step bare phase; exact right-generator
interpolation along \(e^{u(TB'+iD)}e^{-iuD}\) costs at most an
additional \((\pi/2)L\|B\|_2/T\) in one step. Thus the safe bridge charge is
\(E_{\rm bridge}=42L\gamma\sqrt{2L+1}/T\) in the common error numerator.

At the same fixed seam write \(D+F+G\) when the current width is \(S\)
and the next width is \(C<S\). Here \(F\) retains \(|r|\le C\).
On open nonzero modes \(K_r=-G_r/(2\pi r)\), otherwise zero; \(K\)
is skew and \([D,K]=-G\). Exact differentiation and a second integral give
\[
 e^{-K}(D+F+G)e^K=D+F+
  \int_0^1 e^{-tK}([F,K]+t[G,K])e^{tK}\,dt .
\]
Indeed \(\int_0^1 e^{-tK}G e^{tK}dt
=G+\int_0^1(1-t)e^{-tK}[G,K]e^{tK}dt\). This also fixes the
coefficient \(t\) without relying on a formal commutator expansion.
The full remainder costs \(\|K\|_2(2\|F\|_2+\|G\|_2)\) in normalized
nuclear norm. Use orthogonality of opened modes to bound the factors by
\(\gamma\sqrt{2C+1},\gamma\sqrt{2(S-C)}\) and
\(\gamma/(\sqrt{2}\pi\sqrt C)\), respectively, with last factor
\(\gamma/\pi\) when \(C=0\). Iterate \(C=\lceil S/16\rceil\) for \(S>1\),
then \(C=0\). Duhamel passes each complete remainder to the exponential
at cost divided by \(T\); every surviving low part is the restriction
of the original opened matrix. No new commutator term is silently retained
or dropped. The final zero mode is unchanged by the seam and has
nuclear norm at most \(\gamma\).

The unitary trace-norm angular comparison (TRACE-813) costs at most
one quarter of the incurred normalized one-step nuclear difference
in turns. The final Hermitian zero mode uses ordered real eigenvalues,
followed by circular contraction, costing at most
\(\gamma/(2\pi T)\). In total,
\[
 T W_1\le
 \frac{E_{\rm dyn}+E_{\rm bridge}+\sum E_{\rm static}}4+
 \frac{\gamma}{2\pi}.
\]
Directed rational evaluation (upward roots, lower \(\pi>157/50\))
gives the stated strict certificate. The exact bare cycle spectrum
from [TRACE-807](physical_native_41_cayley_spectral_barriers.md) gives
a common bare phase at every \(kT\), hence the exact consequence
\(\left|N^{-1}\operatorname{Tr}U^{kT}\right|\ge
1-2\pi kT W_1\), with no assumption on matching eigenvectors.
The scalar bounds do not imply any asymptotic recurrence:
already the static scale \(\kappa\) grows along the fixed-strength tower.


## Sharpened finite estimates

The same one-seam construction admits sharpened directed bounds $TW_1<1.342828675\cdot10^{-9},3.52572374\cdot10^{-7},9.62706720\cdot10^{-5}$ at the three literal levels. The refinement uses the inverse-square tail estimate for the static conjugation and a quadratic bound only at exact bare Pell clocks; the previous bounds remain valid. See the [complete refinement and its reproducible directed arithmetic](native_finite_transport_refinement_through32.md).
