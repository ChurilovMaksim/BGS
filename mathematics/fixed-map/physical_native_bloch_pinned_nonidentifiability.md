# What near-grid Bloch equidistribution cannot determine at the pinned point

**BGS-TRACE-504 (scoped).**

The [native positive-energy theorem](physical_native_bloch_near_grid_energy.md) is a result about averages over compatible boundary twists. It cannot by itself determine the pinned physical trace \(|\operatorname{Tr}U_N^m|^2\). The following two comparison constructions make that limitation quantitative. **Neither comparator is the specified native kicked map, a counterexample for that map, or a proposed replacement dynamics.** In particular neither is asserted to satisfy the native lift-resolved transfer estimates.

## Even exact low Fourier information leaves the full permitted pinned range

Write \(\mathcal D_m=\mathbb Z^2/(T^m-I)\mathbb Z^2\) and let \(\Theta_m\) be its compact dual. Fix any \(0<\eta<\tfrac12\log\lambda\), odd \(N\ge3\), \(m\ge N\) large, and let \(B\) consist of all classes with representative \(r(Nw)\le e^{\eta m}\), including zero. Set \(K=N^2\). There is an \(h\in\mathcal D_m\) for which \(l h\notin B\) for every \(1\le l<K\). Indeed multiplication by \(l\) on this abelian group of rank at most two has at most \(l^2\) elements in any preimage. This follows either from its two Smith factors or by tensoring the finite lattice quotient with reduction modulo \(l\). The total number of forbidden \(h\)'s is at most \(|B|\sum_{l<K}l^2=O(N^6(1+e^{\eta m}/N)^2)\), strictly smaller than \(|\mathcal D_m|=\lambda^m+\lambda^{-m}-2\) for all sufficiently large \(m\ge N\).

The following nonnegative functions on the actual finite compatible grid have mean exactly one and exactly zero nonconstant Fourier coefficients on \(B\):
\[
 F_{\rm peak}(\theta)=K^{-1}\left|\sum_{j=0}^{K-1}e(j h\cdot\theta)\right|^2,
 \qquad F_{\rm null}(\theta)=1-\cos(2\pi h\cdot\theta).
\]
The order of \(h\) is at least \(K\) and \(B\) is symmetric. Fourier orthogonality verifies the claims immediately. Both are bounded by \(N^2\). At zero twist their values are, respectively, \(N^2\) and 0; a convex mixture yields any prescribed pinned value in \([0,N^2]\) with precisely the same stated data. Even the elementary requirement that the numbers are individual squared traces of unitaries is no restriction: for odd \(N\), eigenvalues 1 and \((N-1)/2\) conjugate pairs with angle \(\arccos((\sqrt F-1)/(N-1))\) give trace \(\sqrt F\). This first construction makes no consistency claim between different clocks.

## Time-consistent analytic comparators on a whole growing band

There is a complementary obstruction when one asks for a *single* unitary matrix cocycle on an entire finite Heisenberg band, with its correct iteration/power law. Fix \(1\le m/N\le b<\infty\) and any unitary \(U_N^{\rm pin}\); in particular its spectrum need not satisfy any repulsion condition. Let the base map be \(R=T^T\) on the real two-torus. The finite union of compatible grids for these clocks decomposes into its finite primitive periodic orbits. Set the one-turn holonomy on every orbit other than the pinned orbit to
\[
             V=\mathrm{diag}\{e(j/(N+1)):1\le j\le N\}.
\]
This is realized simultaneously by assigning the one-step matrix to be \(I\) except at one selected point of each orbit, where it is \(V\). At the pinned orbit set its one-step matrix to the prescribed \(U_N^{\rm pin}\). These assignments are the restrictions of a real analytic unitary-valued function on the torus: on this finite set \(E\) interpolate any Hermitian logarithms \(H_x\) of the assigned matrices using real trigonometric polynomials \(p_x(x)=1,\ p_x(y)=0\) for \(y\ne x\) in \(E\), and use \(\exp(i\sum_x p_x H_x)\). For example take \(p_x(z)=\prod_{y\ne x}b_y(z)/b_y(x)\), \(b_y(z)=2-\cos 2\pi(z_1-y_1)-\cos 2\pi(z_2-y_2)\); denominators are positive. No uniform degree, analytic norm, or derivative bound in \(N\) is imposed.

For \(\theta\in\Theta_m\) in a nonpinned orbit of primitive period \(d\mid m\), the actual iterated return of this cocycle has energy \(|\operatorname{Tr}V^{m/d}|^2\), independently of the starting point in the orbit. Nontrivial \((N+1)\)-th roots sum to \(-1\) at every power not divisible by \(N+1\); at the other powers the trace is \(N\). Thus this energy differs from one only at the pinned point and at points with \(d\le m/(N+1)\le b\). There are at most \(1+\sum_{d\le b}|\Theta_d|=O_b(1)\) such points at each clock. Every energy is in \([0,N^2]\). For its corresponding normalized grid energy measure \(\mu'\), the magnitude of the discrepancy in each Fourier coefficient from uniform counting measure is therefore at most
\(C_b N^2/|\Theta_m|\). Summing over the same short representatives as before gives
\[
       \sum_{r(Nw)\le e^{\eta m}}
         |\widehat{\mu'}(w)-\widehat\nu(w)|
           \le C_b N^2(1+e^{\eta m}/N)^2\lambda^{-m}
           = O_b(e^{-(\log\lambda-2\eta)m}).
\]
At \(\eta=4/5\), this error is even smaller asymptotically than the \(O(e^{-m/20})\) spectral consequence used for near-grid averaging. Yet the pinned record across *every* clock in the band is exactly \(|\operatorname{Tr}(U_N^{\rm pin})^m|^2\), for the same arbitrary prescribed spectrum. The comparators demonstrate loss of information in going from the microscopic native result to averaged Bloch data. To infer a pinned spectral law one has to exploit more of the actual map than positivity, low Fourier information and these bare consistency constraints.

[Finite interface replay](../../computations/verification/replay_native_bloch_nonidentifiability.py): Fourier hiding, peaked/null means and periodic-orbit root-power consistency in finite models. It is not a numerical study of the physical spectrum.
