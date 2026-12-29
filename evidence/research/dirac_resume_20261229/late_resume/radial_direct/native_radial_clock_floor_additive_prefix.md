# A native additive positive defect above the exact radial clock floor

This is a small unconditional quantitative complement of TRACE1847, TRACE1784 and TRACE2281, not the desired order-N excess or upper bound. Let \(N=41^n\) and \(p_m=\operatorname{Tr}U_N^m\) for the actual literal coupling. Set \(E_{N,a}=\sum_{m\ge1}e^{-am/N}|p_m|^2/m\), \(E_{\rm cl}(r)=-N\log(1-r^N)\), \(r=e^{-a/N}\), \(a>0\).

For every \(0<r_0\le r\) and integer \(K\ge1\),
\[
 E_{N,a}-E_{\rm cl}(r)
 \ \ge\ \sum_{m=1}^K r_0^m |p_m|^2/m-E_{\rm cl}(r_0).
\]
Proof: TRACE1847 equation (3) and its following Cauchy inequality give, pointwise for \(0<s<1\), \(\sum_{m\ge1}s^m|p_m|^2\ge N^2s^N/(1-s^N)\); the result remains valid with repeated levels by its support-dependent stronger bound. On \([r_0,r]\) integrate this inequality against \(ds/s\); on \([0,r_0]\) retain the first \(K\) terms of the nonnegative exact series. Summing proves the displayed assertion, without subtraction of any competing high-frequency sum.

Take \(r_0=e^{-3\log N/N}\), so \(r_0<r\) eventually and \(E_{\rm cl}(r_0)\le2N^{-2}\). For every sequence \(K=o(N/\log N)\) this gives
\[
 E_{N,a}\ge -N\log(1-e^{-a})+
 e^{-3K\log N/N}\sum_{m=1}^K |p_m|^2/m-2N^{-2}.
\]
In particular TRACE1784 §§2–3, as explicitly recorded in TRACE2281 §3 (native_rational_window_count_lattice_and_unit_void_lower_bound.md), establishes \(|p_1|>.99\) eventually for the unchanged native point. For every fixed \(a>0\),
\[
 \liminf_{N=41^n\to\infty}
 \bigl(E_{N,a}+N\log(1-e^{-a})\bigr)\ge .9801 .
\]
This is an absolute order-one excess. Dividing by N makes the guaranteed improvement vanish. The available additive static-exterior error \(O_a(N/\log N)\) greatly exceeds this constant, so a corresponding positive excess above the exact exterior floor is NOT inferred. The same estimate applies to a full sublogarithmic native harmonic prefix without claiming its normalized energy is nonvanishing. It does not evaluate the plateau or establish an order-one unit void.

## Why ordinary reciprocal recurrence does not amplify the result

For every N-point spectrum and integer \(J\ge5\), Dirichlet simultaneous approximation of the \(N-1\) relative eigenangles supplies an integer \(m\) with \(1\le m\le J^{N-1}\) and all relative phases within \(2\pi/J\) of zero. Therefore \(|p_m|\ge N\cos(2\pi/J)\), and a valid but typically tiny radial lower certificate is
\[
 E_{N,a}\ \ge\ \frac{N^2\cos^2(2\pi/J)}{J^{N-1}}
                 \exp\left(-aJ^{N-1}/N\right).
\]
This universal certificate tends to zero at fixed J, not to an order-N excess. Its recurrence time is an upper bound, not an assertion that the true earliest near-revival has exponential duration. Actual native exact monomial nonresonance is qualitative and gives no stronger first-revival bound. TRACE518 gives quantitative recurrence for fixed classical short-clock action angles on arithmetic dimension progressions, not on the lacunary 41 tower. TRACE1883 gives identical high-field primitive saturation observables for nonnative unitary completions with sharply different harmonic energies; the saturation controls even same-primitive blocks, not the reciprocal recurrence of all secular root angles at sub-Heisenberg clocks. No upgrade from this recurrence argument to the sought actual radial order-N upper bound or a nonvanishing normalized excess is warranted.

## What kind of recurrence would provide an order-N excess?

A genuine **sub-Heisenberg coherent trace** at a fixed fraction \(\beta<1\) would suffice. If there are actual clocks \(m_N/N\to\beta\in(0,1)\) with \(\liminf |p_{m_N}|/N\ge c>0\), use \(r_0=e^{-L/N}\) with a fixed \(L>a\) and keep just that clock in the first part of the proof. Then
\[
 \liminf\frac{E_{N,a}+N\log(1-e^{-a})}{N}
 \ge \frac{c^2}{\beta}e^{-\beta L}+\log(1-e^{-L})>0
\]
for sufficiently large fixed \(L\), since \(\beta<1\). This is a conditional order-N excess, not an actual native recurrence result. The exact bare return time \(5N/41\) cannot be transferred using perturbative telescoping at the true fixed \(\tau\): its accumulated error is \(O(\tau N^2)\), not \(o(1)\). TRACE1072 (deck_tower_coherent_recurrence_obstruction.md) provides a coherent return only for an explicitly nonnative coboundary comparison. TRACE571 (physical_native_recurrent_mesh_moment_obstructions.md) permits arbitrarily late genuine unitary returns, with exponential upper time bounds, not this needed \(m_N/N<1\). Protected fixed primitive contributions decay geometrically with clock and cannot separately force an order-N coherent sum in the presence of the other actual phases.
