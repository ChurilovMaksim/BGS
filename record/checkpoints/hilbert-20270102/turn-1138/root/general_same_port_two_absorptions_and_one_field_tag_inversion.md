# Two physical absorption levels on one fixed port recover the arbitrary cold law: complex Gamma inversion of the escaped tag

Use the original closed deterministic unitary, one common uniform origin, and one genuine Haar unit vector \(v\). The same vector is used at two **fixed distinct attenuation levels** \(0\le r<s<1\). These are actual nonunitary spectra, not independent mark samples. The joint law of their strictly interior local resonance point measures determines the arbitrary cold unmarked limiting law, with integer multiplicities, and the escaped real Hilbert tag jointly off vacuum. In fact one full point measure and one selected interior zero of the other suffice for pathwise reconstruction of the marked analytic field. The latter's law alone then suffices for the joint unmarked/tag law; no second independent row is needed. This complements the independent-two-row triple-return mechanism of the current spectral companion, and TRACE2036's earlier one-port CUE recognition. No actual equality of the original BGS resonance law to CUE is established here.

## 1. Exact physical attenuation spectra and finite inverse

For \(N\ge2\) let \(P(z)=\det(zI-U)\), \(p=P(0)\), and let \(Q(z)\) be the monic polynomial of \(P_{v^\perp}U|_{v^\perp}\), of degree \(N-1\). Use \(Q^*(z)=z^{N-1}\overline{Q(1/\bar z)}\). The exact rank-one cofactor identities of TRACE2036 give \(P=zQ+pQ^*\) and \(W=-zQ/(pQ^*)\) after cancellations. For the actual attenuation matrix
\[
 A_a=U[I-(1-a)vv^*],\qquad 0\le a\le1,
\]
its characteristic polynomial \(P_a\) is affine in \(a\), since the determinant is affine in the changed column of the block matrix in a basis starting with \(v\). At \(a=0\) the matrix has zero first column and lower-right block equal to the compression, so \(P_0=zQ\); at \(a=1\) it is \(P\). Thus
\[
 P_a=zQ+apQ^*,\qquad P_a=(a-W)pQ^*.
\tag{1}
\]
The rightmost equality is rational before cancellation; \(Q^*\) has no roots strictly inside the disk because all compression eigenvalues lie in the closed disk. Consequently the nonzero interior eigenvalues of \(A_a\) are the exact interior zeros of \(W-a\) with analytic order; zero at the disk center when \(a=0\) is outside the local chart. Dark factors on the boundary do not interfere. For any one \(a>0\), the entire finite spectrum (with multiplicities, including boundary eigenvalues) already determines the original polynomial by \(p=P_a(0)/a\) and reversal in degree \(N\):
\[
           P=\frac{P_a+pP_a^*}{1+a}.
\tag{2}
\]
Indeed \(pP_a^*=pQ^*+azQ\). Formula (2) also holds when \(v\) is a deterministic noncyclic vector or \(U\) is scalar. Conversely a one-level full compression at \(a=0\) in general loses its determinant phase. The following microscopic inverse does not use (2), whose full coefficient information need not survive a local limit.

## 2. At every fixed attenuation there is almost surely no invisible exponential factor

Use the shared cold tagged compactification (Neumann d67a6082, 63e45eb4 and the centered exponential series in the passive-replica companion). In radian-unfolded upper half-plane coordinates the genuine Haar field is
\[
 H(z)=ic+2i\sum_{x\in S}m_x[(z-x)^{-1}+b_x]
       +2i\sum_{x\in S}(G_x-m_x)/(z-x),
 \quad b_x=x/(1+x^2), \quad G_x\mid(X,c)\sim\Gamma(m_x,1)
\tag{3}
\]
independently, \(X=\sum m_x\delta_x\) stationary with \(\sum m_x/(1+x^2)<\infty\) almost surely. We use exactly the inherited common-origin compactification, not a random independent imaginary offset. The centered series has summable conditional variance at a nonreal point, and differentiated tails converge absolutely on compact sets disjoint from the support; hence the field has genuine simple meromorphic poles with nonzero residues \(2iG_x\), even at multiple sites. Its real part is positive off vacuum in the upper half-plane. Write \(W=(H-1)/(H+1)\), and \(B_a=(W-a)/(1-aW)=(H-h_a)/(H+h_a)\) with \(h_a=(1+a)/(1-a)>0\). Thus \(B_a\) is a meromorphic inner function, unimodular and analytic across the real line. Its zeros are precisely the observed local spectrum at attenuation \(a\), by (1) and compact-open convergence of the actual cold field. The same field is used at both levels, so joint limit follows directly by Hurwitz since neither analytic function is identically zero (on vacuum \(H=ic\) is purely imaginary).

The usual meromorphic-inner factorization is \(B_a=\omega e^{i\alpha z}B\) with \(|\omega|=1,\alpha\ge0\), and the normalized Blaschke product \(B\) determined by the interior zeros; see A. Poltoratski, *Toeplitz Order*, §2.1, pp.4–5, https://people.math.wisc.edu/~poltoratski/ToeplitzOrder.pdf. We need to exclude \(\alpha>0\) at the **shifted** level, not just at complete compression \(a=0\).

On any nonempty \(X\), condition on \((X,c)\) and on all marks except one at a measurably chosen site \(q\). At \(z=iy\), \(y\ge1\), the real part of \(H\) depends affinely on the remaining \(G_q\) with coefficient \(2y/(q^2+y^2)>0\). The density of every integer-shape \(\Gamma(m,1)\) is bounded by one (convolution with exponential probability densities). If \(|B_a(iy)|\le \delta<1/2\), the triangle inequality gives
\[
        |H(iy)-h_a|\le 2h_a\delta/(1-\delta)\le4h_a\delta.
\tag{4}
\]
The conditional probability of (4), for \(y\ge\max(1,|q|)\), is therefore at most \(8h_a y\delta\). It is summable for integer \(y\) with \(\delta=e^{-\epsilon y}\), for each rational \(\epsilon>0\). Conditional Borel–Cantelli, followed by averaging, gives \(|B_a(iy)|>e^{-\epsilon y}\) eventually along these integers almost surely for each such \(\epsilon\). A positive singular exponential \(\alpha\) would force \(|B_a(iy)|\le e^{-\alpha y}\) for all \(y>0\), since the Blaschke product is contractive. This is impossible. The argument works simultaneously at any finite or countable fixed collection of levels. It does not cover adversarial levels chosen after inspecting the whole field or arbitrary deterministic marks without the density condition. In particular every \(B_a\) is nonconstant off vacuum (a pole of \(H\) and nearby nonpole give different values), and hence has an interior zero: a nonconstant zero-free factor would have to be the excluded exponential. On vacuum all levels have empty zero sets.

## 3. One full zero set and one fiducial zero, not two independent mark rows

From the full zero set at \(r\), form its normalized Blaschke product \(L_r\). When the list is empty declare vacuum, as justified above; its unknown tag is unobservable. Otherwise \(B_r=\omega L_r\) for an unknown unit scalar. Take any one measurable zero \(\lambda\) at attenuation \(s\) (use a countable compact exhaustion and lexicographic selection). There \(W(\lambda)=s\), so
\[
        \omega L_r(\lambda)=\frac{s-r}{1-rs}\ne0.
\tag{5}
\]
Hence \(\omega\) is determined exactly. Both zero sets are genuine spectra on the same origin and the same vector; using independent vectors in (5) would be invalid. Invert the Möbius map to \(W\) and then to \(H\). Normalized products can use a fixed countable list of standard nonreal normalization points and the first one not a zero, with locally normal convergence. Thus this is a measurable observation-to-field map. The support \(S\) is the set of real poles of \(H\) (equivalently \(W=1\)), and every residue \(G_x\) is read exactly by the limiting analytic residue. On a simple configuration this reconstructs the full unmarked process already. At a multiple site one Gamma draw is not a pathwise integer multiplicity observation.

## 4. A single recovered field law identifies the *joint* integer weights and original tag

This step also applies to any genuinely marked field (3) whose law is known, independently of how it was observed. It removes the need to recover a second independent field to undo its own Hilbert tag fluctuation. Define \(J=\Im H(i)\); (3) gives exactly
\[
             J=c-2\sum_x b_x(G_x-m_x).
\tag{6}
\]
The series converges conditionally in \(L^2\) and almost surely in increasing \(|x|\) since \(\sum_x m_x b_x^2<\infty\). For any real \(u\) define the nonzero, modulus-at-most-one canonical product
\[
 K_u(m)=\prod_x \left(\frac{e^{2iu b_x}}{1+2iu b_x}\right)^{m_x}.
\tag{7}
\]
Indeed the principal logarithms of \(1+2iu b_x\) are well defined (positive real part), the linear terms cancel in their log difference, and the remaining absolutely summable log series is \(O_u(\sum m_x b_x^2)\). For finitely many distinct measurably \(S\)-enumerated sites \(x_j\) and real \(0<z_j<1\) use the actual bounded complex test
\[
 e^{iuJ}\exp[-\textstyle\sum_j (1+2iu b_{x_j})(z_j^{-1}-1)G_{x_j}].
\tag{8}
\]
Its modulus is at most one. Conditional on the original tagged data its expectation is exactly
\[
         e^{iuc}K_u(m)\prod_j z_j^{m_{x_j}} .
\tag{9}
\]
To see it first truncate the centered series, keeping the listed sites, and use the genuine complex Gamma Laplace transform \(\mathbb E e^{-wG}=(1+w)^{-m}\) for \(\Re w\ge0\). The factor \(1+w\) at a listed site is \((1+2iu b_x)/z_j\); at every other site it is \(1+2iu b_x\). Pass to the limit by dominated convergence and the absolute log-series argument. Formula (9) is not a product of annealed tag and mark marginals.

Since \(S,J,G\) are read from \(H\), conditioning (8) on \(S\) gives the finite-dimensional probability generating functions of the **complex finite measure**
\[
 d\nu_{S,u}(m)=K_u(m)\,\mathbb E[e^{iuc}\mathbf1_{dm}(m)\mid S].
\tag{10}
\]
Complex measure uniqueness follows exactly as for ordinary joint PGFs: the absolutely convergent multivariate series on the unit polydisk determines its coefficients by analytic uniqueness on the real open cube, or iterated one-variable uniqueness. Countably many finite cylinder choices and rational \(z_j\) identify the complex measure on the sequence of all weights; finite \(S\) is covered as well. In particular at \(u=0\) this also recovers the conditional integer law. All quantities are measurable under a countable enumeration of the locally finite support. Because \(K_u\) never vanishes on the almost-sure summability set, one can recover \(\mathbb E[e^{iuc}\mathbf1_{dm}(m)\mid S]\) by division on \(\{|K_u|\ge1/L\}\), then \(L\to\infty\). No inverse boundedness, conditional moment bound on \(c\), or prior sign assumption is needed. Rational \(u\) suffice by continuity of Fourier transforms of finite measures. Their uniqueness recovers the entire conditional joint law of \((m,c)\), hence the original augmented unmarked law off vacuum. On vacuum the raw resonances are empty at both levels although a separately supplied \(H\) would reveal its constant; the resonance inverse does not claim that tag.

## 5. Scope for universality

For every genuine deterministic common-origin cold sequence on which the stated tagged compactification applies, convergence of its jointly rooted same-port two-attenuation **interior laws** to the corresponding reference cold experiment identifies every unmarked sublimit by the preceding proof. In particular matching the true CUE experiments at two prescribed distinct attenuation levels gives weak Sine₂ for the original unheated spectrum, allowing multiplicities and local mean-density loss a priori. One full zero list plus the one fiducial point is sufficient *at the limit*: convergence of a prelimit selection itself should not be assumed without a continuity and tightness check on that selection. No convergence premise for the native BGS map is proved; no bound on its canonical signed Half or J₂, or its squared-count uniform integrability, follows from the inversion alone. The singular factor argument is a fresh direct density mechanism and the complex Gamma transform recovers arbitrary joint tag distributions; they are not a relabeling of the finite paraorthogonal identity or independent-port transpose of the companion's theorem.
