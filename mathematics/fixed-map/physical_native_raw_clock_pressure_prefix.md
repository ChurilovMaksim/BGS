# An all-start raw clock bound and a sharp obstruction at the exact pinned pressure prefix

**BGS-TRACE-632**. Independently reviewed analytic source.

12 December 2026. **Independent working proof.** Actual zero-twist odd-dimensional physical operator \(U_N\), \(\tau=10^{-80}\). No angular, coupling, fibre or origin average. The upper bound below is for the original quantum traces themselves. The two comparison spectra are auxiliary unitaries matching specified exact data of that very operator at the **same dimension**, not other quantizations of the kick. They show a limitation of arguments using only those data. They are not counterexamples to a pinned limit.

## 1. Statement

Write \(p_j=\operatorname{Tr}U_N^j\), \(t_j=p_j/N\), \(t_{-j}=\overline{t_j}\), \(P=P_F(-\phi/2)\) for the true half pressure of global assignment I, and
\[
 q=\left\lfloor\frac{\log N}{P}\right\rfloor.
\]
Use radians for angles. On all sufficiently large odd dimensions \(q\ge2\). For every integer start \(M\) and length \(H\ge1\),
\[
 \frac1{H N^2}\sum_{m=M}^{M+H-1}|p_m|^2
       \le \frac1q+O(q^{-3}+q/H).
 \tag{C1}
\]
Thus for nonnegative continuous compact weights \(u\) on a fixed positive Heisenberg band,
\[
 \limsup_N\frac{\log N}{N^3}\sum_m u(m/N)|p_m|^2
       \le P\int u(t)\,dt .
 \tag{C2}
\]
For \(H\asymp N\) the upper in C1 is sharp even through the term of order \(q^{-2}\) with respect to the following data:

* the dimension, determinant, and **every exact complex trace** \(p_1,\ldots,p_{q-1}\) and their negative clocks;
* unitarity, with the same eigenbasis as \(U_N\), and operator distance \(O(1/\log N)\) from it.

In fact there are simple comparison spectra \(V_N^+,V_N^-\) preserving all those data. Uniformly for \(|M|\le N^3\), on \(H\asymp N\),
\[
 \frac1{H N^2}\sum_{m=M}^{M+H-1}|\operatorname{Tr}(V_N^+)^m|^2
        =\frac1q+O(q^{-3}),\qquad
 \sum_{m=M}^{M+H-1}|\operatorname{Tr}(V_N^-)^m|^2=O(N^2).
 \tag{C3}
\]
The high comparison attains equality in the leading limit C2 for all such weights. If desired both spectra can additionally have no roots of unity among distinct eigenvalue ratios, no integer multiplicative relation except those forced by the determinant, and no new zero power traces at **any** later integer clock. Thus even a clock-exchange proof retaining the whole consecutive \(q\)-clock Gram and these qualitative exclusions cannot improve the leading C1 constant without another input. This does **not** preclude a proof using longer clocks or the physical quantization itself.

The order \(O(N^3/\log N)\) on a macroscopic interval follows already from the project's earlier translated Fejér argument (e.g. physical_maximal_match_connected_second_coefficients_2026-12-04.md). The point here is the pressure-scale coefficient, error at the rounded log length, and near-extremizers with the **literal** prefix and determinant, rather than a new order of growth.

## 2. Actual prefix and its Gram matrix

The needed physical estimate is
\[
 |p_j|\le e^{Pj}(1+Cj/N^2+C\vartheta^j),\quad 1\le j<q,\quad 0<\vartheta<1 .
 \tag{C4}
\]
Indeed the exact odd-sector trace, gaussian_cocycle_and_modulus (5.4),(5.10)–(5.11),(8.7),(9.5) give root moduli bounded by \(e^{-S_j\phi/2} e^{Cj/N^2}(1+C\vartheta_0^j)\), including roots of period dividing j. The transverse ratio costs at most \(.209(.174)^{j-1}/(1-.0002)^j\). The real periodic partition sum is \(e^{Pj}(1+O(\vartheta_1^j))\) by weighted_periodic_equidistribution §§2–5 applied to \(-\phi/2-P\) as in I §1. This last assertion is classical and independent of the quantum clock band; the per-edge Gaussian bound also holds at these logarithmic clocks. Combining the estimates proves C4; it does not follow from the macroscopic \(O(1/N)\) alone.

Set \(r=e^{-P}\). The pressure bounds in I give \(P>.88\). With \(u=q-j\),
\[
 |t_{q-u}|\le r^u(1+o(1))\quad(u\text{ fixed}),\qquad
 |t_{q-u}|\le C r^u\quad(1\le u<q).
\]
Here \(e^{Pq}\le N\) and the first upper is asymptotic, not an asserted lower bound. Let
\[
 G=(t_{i-j})_{0\le i,j<q}=I+E .
\]
Then \(\max_i\sum_j|E_{ij}|<.72\), \(\sum_{i,j}|E_{ij}|<2.5\) for all sufficiently large N. For the first bound each row costs at most \(\sum_{j=1}^{q-1}|t_j|+\sum_{j\le q/2}|t_j|\le r/(1-r)+o(1)\), and for the second count both triangular parts to get \(2\sum_{u=1}^{q-1}u|t_{q-u}|\le2r/(1-r)^2+o(1)\).

Call a Toeplitz Gram with diagonal 1 admissible if its off-diagonal row sums are \(<.8\) and their sum \(<3\). In particular scaling the off-diagonal entries just obtained by factors of modulus at most 1.1 (preserving Hermitian Toeplitz symmetry) gives an admissible Gram. Every admissible Gram has spectrum in \([.2,1.8]\), by the row-sum bound.

## 3. Clock kernel at the pressure cutoff

For an admissible Gram \(\mathsf G=I+\mathsf E\), put \(a(\theta)=(1,e^{i\theta},\ldots,e^{i(q-1)\theta})^T\), \(v=\mathsf G^{-1/2}a\), \(K(\theta)=v^*v\). Uniformly in \(\theta\),
\[
 K=q+O(1).
 \tag{C5}
\]
Indeed \(\mathsf G^{-1}=I-\mathsf E+\mathsf E\mathsf G^{-1}\mathsf E\), \(|a^*\mathsf E a|\le3\), and \(\|\mathsf E a\|_2^2\le .8\cdot3\). Thus \(|K-q|\le15\). Also \(v/\sqrt K\) has derivative \(O(q)\) by \(\|a'\|=O(q^{3/2})\) and \(K\gtrsim q\).

If \(\mu\) is any probability measure with \(\int aa^*d\mu=\mathsf G\), then \(\int vv^*d\mu=I\) and \(\int Kd\mu=q\). Put
\[
 g(\theta,\psi)=\frac{|v(\theta)^*v(\psi)|^2}{K(\theta)K(\psi)} .
\]
For shortest angular distance \(d\), \(0\le1-g\le Cq^2d^2\). Also
\[
 \int\!\!\int g\,d\mu\,d\mu
 \le\int K^{-1}\,d\mu
 =\frac1q+\int\frac{(K-q)^2}{q^2 K}\,d\mu
 =\frac1q+O(q^{-3}).
 \tag{C6}
\]
The inequality follows by replacing \(1/(K_\theta K_\psi)\) by \((K_\theta^{-2}+K_\psi^{-2})/2\) and integrating the numerator using the frame identity. The cancellation of the first-order deviation in C6 is essential for the error.

For the uniformly averaged \(H\)-clock kernel one has pointwise
\[
 \left|H^{-1}\sum_{m=M}^{M+H-1}e^{im(\theta-\psi)}\right|
   \le \min(1,\pi/(Hd))\le g(\theta,\psi)+C q/H.
 \tag{C7}
\]
For \(H\lesssim q\) enlarge C. Otherwise when \(d\le 2\pi/H\) the error is \(O(q^2/H^2)\); for \(2\pi/H<d<c/q\) the first bound is at most \(1/2\) while \(g\ge1/2\), choosing c sufficiently small. For \(d\ge c/q\) the first bound is \(O(q/H)\). For example, C1 holds with explicit errors \(405/q^3+11q/H\) whenever the Gram is admissible. Indeed \(K\ge q/1.8\) and \(|K-q|\le15\) give the first error. The derivative of the unit vector is bounded by \(\|v'\|/\|v\|\) using orthogonal projection in the real Hilbert metric, so it is at most \(\sqrt3 q\). Thus \(1-g\le3q^2d^2\); the small-d error is bounded by \(\min(1,12\pi^2 q^2/H^2)\le 2\pi\sqrt3 q/H\), and \(c=1/3\) suffices in the other two cases. Integrating C7 against the true empirical \(\mu\otimes\mu\) proves C1. Approximation by fixed step functions on the compact band gives C2.

## 4. Two elementary construction lemmas

**Quadrature.** Any admissible Gram \(\mathsf G=(s_{i-j})\) with \(s_0=1\) admits an exact representing probability on q distinct angles, weights \(w_j=1/q+O(q^{-2})\), mutual distances \(\gtrsim1/q\). To see this give polynomials of degree \(<q\) the inner product specified by \(\langle z^i,z^j\rangle=s_{i-j}\) (linear in the first entry). Multiplication by z on the subspace of degree \(<q-1\) is isometric onto its image by Toeplitz symmetry. Extend it to a unitary by matching the one-dimensional complements. The constant 1 is cyclic since its first q iterates are the monomials. Its spectral measure therefore has q distinct atoms, all weights positive, and the prescribed moments. In the corresponding square frame the columns \(\sqrt{w_j}v(\theta_j)\) are orthonormal. C5 gives \(w_j=1/K(\theta_j)\), and orthogonality and the \(O(q)\) derivative of \(v/\sqrt K\) give the asserted separation.

**Small exact correction at fixed determinant.** For n phases \(\theta_d\) let
\[
 b(\theta)=(1,(\cos j\theta,\sin j\theta)_{1\le j<q}),\quad
 h(\theta)=(\theta,(\sin(j\theta)/j,-\cos(j\theta)/j)_{1\le j<q}).
\]
Write \(B=n^{-1}\sum_d b(\theta_d)b(\theta_d)^T\). If its minimum eigenvalue is bounded below by a fixed positive number and a desired change \(\Delta\) of the average of h has \(q^{5/2}\|\Delta\|=o(1)\), there are real perturbed angles
\[
 \theta'_d=\theta_d+\alpha\cdot b(\theta_d),\qquad
 \|\alpha\|\le C\|\Delta\|,
\]
achieving the change exactly. In particular \(\Delta_0=0\) preserves the lifted sum of angles. In fact the map of \(\alpha\) to the change has derivative B at zero and derivative difference at most \(q^{5/2}\|\alpha\|\) using \(h'=b,\ \|b\|=\sqrt q,\ \|b'\|\le q^{3/2}\). Solving with the fixed inverse \(B^{-1}\) is a contraction in the ball of radius \(2\|B^{-1}\|\|\Delta\|\). The deformation is an increasing degree-one circle diffeomorphism with derivative \(1+o(1)\), so a separation of order \(1/n\) is preserved. The change in h at positive frequencies is just the suitably signed real and imaginary moment change divided by j.

## 5. High-energy spectra with exactly the true short traces

Reserve \(n=\lceil q^6\rceil\) points. Apply the quadrature lemma to \(s_j=p_j/(N-n)\) for \(1\le j<q\), admissible by §2. Choose integer multiplicities \(n_a\) with \(|n_a-(N-n)w_a|\le1\) and sum \(N-n\) by rounding down and distributing the remainder. Split each repeated angle into distinct points within \(N^{-5}\), avoiding overlaps by separation. The resulting moments miss the prescribed unnormalized \(p_j\) by at most \(q+O(qN^{-4})\). Use as reserve a rotated regular n-gon; choose its rotation to make the combined determinant exactly \(\det U_N\). Its moments through \(q-1\) are zero and its B is diagonal with entries 1 and \(1/2\). The required average h change has norm \(O(q/n)\) by \(\sum j^{-2}<\infty\), and first coordinate zero. The correction lemma supplies all moments exactly while retaining the determinant and separation of the n reserve angles.

A reserve collision with a clustered angle can be avoided by an arbitrarily small further exact correction on the same constraint level. Indeed its real derivative has columns \(b(\theta_d)\); deleting any one column still leaves full rank \(2q-1\) since a nonzero trigonometric polynomial of degree \(q-1\) has at most \(2q-2\) distinct zeros. The deleted angle is a free local coordinate by the implicit function theorem. Thus each forbidden collision has empty interior on a common small neighborhood of the regular level, and the finite union may be avoided.

For \(|M|\le N^3, H\asymp N\), replacing the normalized trace at any m by \(\sum_a (n_a/N)e^{im\theta_a}\) costs \(O(n/N+|m|N^{-5})\). For fixed starts of order N this is already enough. For uniformity over **all** starts one cannot use that pointwise splitting estimate at arbitrary m: distant starts can resolve the split phases. Accordingly the high comparison in C3 is for \(|M|=O(N)\) (or \(|M|\le N^3\)), while C1 and the low comparison are uniform over all starts. On those high-comparison bands the distinct-center cross terms in the time average cost \(O(q/H)\) by the geometric series and separation. The diagonal is
\[
 \sum_a(n_a/N)^2=\frac1q+O(q^{-3}+n/N),
\]
since \(\sum w_a=1\) and \(w_a=1/q+O(q^{-2})\). This proves the high side and C2 sharpness. One can choose arbitrarily finer initial splitting for any larger prescribed finite start horizon, but not one uniform splitting for the entire infinite sequence.

## 6. A low-energy spectrum with the identical data

Fix \(\varepsilon=1/25\). Convolve a positive atomic q-node quadrature with a smooth even probability bump supported in angular radius \(.1/q\), then mix in \(\varepsilon\) Haar. To obtain exactly \(t_j\) use the quadrature for the moments
\[
 s_j=t_j/[(1-\varepsilon)\widehat\psi_q(j)],\qquad 1\le j<q,
\]
where \(\widehat\psi_q(j)=\int\cos(jt)\,\psi_q(dt)\ge\cos(.1)>.99\). The Gram is admissible by §2. The resulting probability has a smooth density f relative to Haar, with \(\varepsilon\le f\le C,\ \|f'\|_\infty\le Cq\): the scaled bump has sup norm \(O(q)\), derivative \(O(q^2)\), weights are \(O(1/q)\), and only boundedly many bumps overlap by separation.

Let \(T\) be the quantile lift of this probability with \(T(t+1)=T(t)+2\pi\). It has \(0<c\le T'\le C,\ |T''|\le Cq\). Use N nodes \(T((d+\xi)/N)\), \(0\le d<N\), choosing \(\xi\in[0,1]\) so their determinant is \(\det U_N\). Their continuous lifted sum increases by exactly \(2\pi\) from \(\xi=0\) to 1. Periodic trapezoidal integration of \(e^{ijT(t)}\) gives normalized moment errors \(O(q^2/N^2)\) for \(1\le j<2q\), uniformly in \(\xi\), relative to the constructed density. Indeed the second derivative is \(O(q^2)\) and one may use the mesh intervals centered on the shifted nodes. The matrix B differs from the continuous trig Gram by \(O(q^3/N^2)\) in norm, hence is bounded below by \(\varepsilon/2-o(1)\). The desired h error is \(O(q^2/N^2)\) with first coordinate zero. The correction lemma supplies exact moments and determinant while preserving separation \(\gtrsim1/N\).

For any N-node spectrum with that separation, a translated positive triangular clock window of length \(O(H)\) majorizes the H consecutive nonnegative squared traces up to an absolute factor. Its Fejér kernel has absolute value \(\le C H/(1+H^2d^2)\). Summing this bound in the second point for each fixed first one costs \(O(H+N)\) by separation. Thus the raw energy is \(O(N(H+N))\) for every start, as required.

## 7. Additional qualitative data and operator closeness

If desired perturb each resulting simple spectrum arbitrarily slightly within the regular level of the same low traces and determinant. On this level any specified \(2q-1\) distinct angles give an invertible derivative matrix by the trigonometric zero count above. A nonconstant integer vector cannot have its angle combination identically fixed on a nonempty open subset of this level: its vector would lie in the derivative row span there, so all its entries are values of a common trigonometric polynomial of degree \(<q\) at the angles. Fix \(2q-1\) angles as interpolation anchors and vary one more freely while maintaining the constraints by \(2q-1\) other pivot angles; \(N>4q\) suffices. The polynomial is fixed by the anchors and must be constant by variation of this last angle, a contradiction. Likewise a power trace at \(|j|\ge q\) cannot be identically zero on an open set: differentiating gives the values of \(e^{ij\theta}\) in the complexified low-degree row span, impossible under the same argument. Avoiding countably many closed sets with empty interior in a local chart gives all asserted exclusions. Perturbations smaller than \(N^{-6}\) suffice and preserve the estimates.

Finally, any spectrum with these exact low traces has arc discrepancy \(O(1/q)\) from Haar. For a direct proof use the Fejér kernel of order \(K=\lfloor q/3\rfloor\) and its normalized square (the Jackson kernel). Nonconstant coefficients through \(2K\) have absolute sum \(O(N^{-1/3})\) by C4. The Fejér lower bound \(\gtrsim K\) on distances \(\le\pi/K\) gives mass \(O(1/K)\) on all intervals of this length. The normalized square is \(O(K(1+K d)^{-4})\); convolving an arc and summing the errors in endpoint layers of width \(1/K\) costs \(O(1/K)\), using that interval mass bound. The smoothed arc has the desired Fourier control. Matching sorted angles to the same regular clock therefore changes each angle by \(O(1/q)\). Put the two comparison spectra, in this sorted order, in an orthonormal eigenbasis of the actual U in its sorted order. Both operator differences are \(O(1/q)\), without imposing any false identity of the physical matrices at later clocks.

The obstruction uses only the exact short scalar traces, not short **matrix** data determining U. It does not evaluate the original Heisenberg energy at order \(N^2\), nor the pinned pair law.
