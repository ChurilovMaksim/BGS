# The auxiliary Sine₂ law does not transfer to the pinned spectrum: two actual comparisons

**BGS-TRACE-534 (scoped).**

The [polynomial-clock auxiliary theorem](physical_native_bloch_auxiliary_sine2_polynomial_clocks.md) concerns \(t_N=N^{-3}\), compatible boundary twists for a clock \(m_N\ge N^{20}\), and a uniform spectral origin. The next comparisons use the same native finite matrices, not synthetic ensembles. They illustrate two different reasons the distinctions matter. Neither comparison is an answer to the fixed \(t=10^{-80}\), pinned Heisenberg-time BGS problem.

## Same shrinking kick, but pinned **one-step** spectrum

For every odd prime \(p\ge5\) take \(t_p=p^{-3}\). For any two points in the unwrapped pinned spectrum of \(U_p(t_p)\) with coordinates in units of mean spacing, their separation in absolute value is either at most \(117/(200p)\) or at least \(p/(p+1)-117/(200p)\). In particular no pair can have separation in \([.4,.6]\). Thus along every increasing odd prime sequence this pinned one-step point process, even with an independent uniform origin, **cannot** converge to Sine₂.

Indeed \(T^{q_p}=I\bmod p\) for \(q_p=p-(2/p)\le p+1\) by the [bare character computation](physical_native_bloch_adjacent_moment_contrast.md). Also \(T\equiv I\bmod2\); since \(p\) is odd, \(T^{q_p}\equiv I\bmod2p\), so the native ordinary Weyl conjugation by \(M_p^{q_p}\) fixes every Weyl carrier including its sign. It is scalar as the Weyl basis spans the matrix algebra. Hence every bare one-step eigenangle lies on one common translate of the \(q_p\)-th root grid. The native Fourier norm gives \(\|U_p(t_p)-M_p\|\le(117/100)p^{-2}\). Each eigenvalue of the true unitary lies this close in chord distance to some bare eigenvalue, by the resolvent bound for the normal \(M_p\) (no eigenvalue matching theorem is necessary). A circular distance \(d\le1/2\) in turns has chord \(2\sin(\pi d)\ge4d\); a difference of two true unfolded eigenpositions therefore differs from an integer multiple of \(p/q_p\) by at most \(117/(200p)\), including all periodic translates and multiplicities. This proves the claimed alternatives.

Take the two open intervals \((-1/40,1/40)\) and \((19/40,21/40)\). Simultaneous hits require a separation in \((.45,.55)\) and have zero probability for these true spectra at every origin. For Sine₂ the expected product of the two counts is strictly positive by the two-point density \(1-[\sin(\pi(x-y))/(\pi(x-y))]^2\), hence simultaneous hits have positive probability. Simultaneous hits on two open intervals are an open event in the vague topology, excluding convergence by Portmanteau. This compares the one-step map with the much later compatible ensemble; it says nothing about the particular pinned power \(U_p(t_p)^{p^{20}}\).

## Same shrinking kick **and the very same return clock**, on selected recurrences

There exists a sequence of positive integer clocks
\[
                    N^{20}\le m_N\le N^{3N+20}
\]
for which the compatible return ensemble has the Sine₂ law, including its density-one conclusion for individual compatible monodromies, yet the pinned return at those very clocks has conditional local law converging to the **empty point process** under a uniform spectral origin.

To see this take \(Q=N^{20},\ K=N^3\), and let \(v\) be the vector in \(\mathbb T^N\) of eigenangles in turns for \(U_N(t_N)^Q\). Among \(0,v,2v,\ldots,K^N v\) two vectors lie in the same one of the \(K^N\) half-open coordinate boxes of side \(1/K\). Their difference gives \(1\le\ell\le K^N\) with every coordinate of \(\ell v\) at circular distance less than \(1/K\) from zero. At \(m_N=Q\ell\), the true pinned return \(U_N(t_N)^{m_N}\) has all its eigenangles in this short arc. For each fixed \(L>0\), after a uniform origin, the probability of any unfolded point in \([-L,L]\) is at most \(2L/N+2/K\), tending to zero. This proves local convergence to the empty process, even though its finite-\(N\) intensity remains one through rare large clusters. Meanwhile (1) in the auxiliary theorem holds for **all** \(m_N\ge N^{20}\), hence for this very sequence. Nothing in the selection claims recurrence at the specific lower endpoint \(m_N=N^{20}\) or within a fixed Heisenberg band.

The elementary recurrence is available even for the literal fixed kick and for strides starting at any prescribed long clock. In particular with \(Q=N^{20},K=N^3\) at the literal kick, at some clock in the same interval one has \(|\operatorname{Tr}U_N^{m_N}|^2\ge N^2\cos^2(2\pi/K)\), whereas the [true compatible near-grid average](physical_native_bloch_near_grid_energy.md) at that clock still tends to one in its allowed windows. We do **not** substitute a Sine₂ law for the literal compatible ensemble there. For a fixed coupling covered by the [generic fixed-dimension Haar theorem](physical_native_bloch_generic_projective_haar.md), the non-effective onset of the compatible Sine₂ diagonalization can instead be included in the initial stride, yielding the same contrasting limiting point processes at still-unevaluated times.

[Finite scope and rational recurrence controls](../../computations/verification/replay_native_auxiliary_scope_comparison.py). The near-scalar recurrence is classical simultaneous approximation; its use here is the direct comparison with the *same* compatible-return clocks.
