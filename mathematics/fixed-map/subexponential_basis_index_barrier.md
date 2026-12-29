# Subexponential polynomial block determinant is not a sufficient raw input-only condition

**Companion to BGS-TRACE-1899.** Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Counterexample to an input-only subexponential determinant condition.** This is an explicit comparison root array on the literal bare toral period groups, not a phase modification claimed to realize the native kicked map. It satisfies all the pointwise modulus, counting energy and full-character sup caps used in the raw network estimate, including the primitive version with additive absolute constant, yet violates a putative all-clock deletion based on *only* subexponential nonzero basis determinants.

Keep \(L,H,G_m,D_m\) as in the actual dated network theorem. For \(N\to\infty\) along the literal odd tower, define
\[
 d=d_N=\left\lfloor\frac{2\log N}{H}\right\rfloor,\qquad
 B_N=L^d-I,\qquad K=D_d.
\]
For all large N, \(d\ge1\), \(K\asymp N^2\), \(K\le N^2\). In particular \(0<|\det B_N|=K=\exp(o(N))\). Take the two-slot one-row matrix of commuting blocks \((B_N,-B_N)\); both one-block bases are nondegenerate. For every \(m\) in the fixed compact positive macroscopic band divisible by d, \(\ker(B_N:G_m\to G_m)=G_d\) by periodicity. Set \(Q=G_m/G_d\).

On every finite abelian group Q one can choose a unit-modulus function z with unnormalized Fourier transform of constant modulus \(\sqrt{|Q|}\). To construct it, decompose Q into cyclic groups. On \(\mathbb Z/q\mathbb Z\) put
\[
 z(j)=e^{\pi i j(j+\epsilon_q)/q},\quad
 \epsilon_q=0\ (q\ \mathrm{even}),\quad \epsilon_q=1\ (q\ \mathrm{odd}).
\]
It is well-defined modulo q since \(q+\epsilon_q\) is even. For each nonzero shift t the periodic autocorrelation vanishes:
\[
 \sum_{j\bmod q}z(j+t)\overline{z(j)}
      =z(t)\sum_{j\bmod q}e^{2\pi itj/q}=0,
\]
while the zero shift gives q. Character orthogonality therefore gives the stated Fourier modulus, and products over cyclic factors give the construction on Q (the trivial factor poses no issue).

For m divisible by d define the comparison array
\[
 f_m(x)=D_m^{-1/2}z(x+G_d),\qquad x\in G_m.
\]
For other m use the same flat chirp construction directly on \(G_m\). These arrays have exact unit counting quadratic energy, uniform modulus \(D_m^{-1/2}\le C e^{-Hm/2}\), hence the native upper modulus bound, and
\[
 \sup_{\chi\in\widehat G_m}|\widehat f_m(\chi)|
       =\begin{cases}\sqrt K\le N,& d\mid m,\\1,&d\nmid m.\end{cases}
\]
Indeed if \(d\mid m\), characters nontrivial on \(G_d\) give zero; for a character pulled back from Q, the transform has modulus \(K\sqrt{|Q|}/\sqrt{D_m}=\sqrt K\). This is an exact normalized finite Fourier calculation, not a mean estimate.

Choose opposite signs on the two slots, zero affine offset, and on the equal-clock tuples \(m_1=m_2=m\) with \(d\mid m\) consider
\[
 S_m=\sum_{\substack{x,y\in G_m\\B_N(x-y)=0}}f_m(x)\overline{f_m(y)}
     =\sum_{q\in Q}\left|\sum_{x\in q}f_m(x)\right|^2=K.
\]
Every summand in a coset is positive since the comparison phases are identical on that coset. Even retaining **only** these equal-clock terms in the normalized absolute sum over all independent clocks gives
\[
 N^{-2}\sum_{\substack{a_0N\le m\le b_0N\\d\mid m}}|S_m|
      \asymp \frac{K}{Nd}\asymp\frac{N}{\log N}\longrightarrow\infty.
\]
The signed physical zero-time-sum condition is automatic here by the opposite signs. The index factor is actual, not a determinant-overestimate artifact: each basis map on this carrier has dual image index exactly K. This example also saturates the squared-basis estimate of the dated theorem at each indicated equal clock.

For genuine least-period roots, set f_m to zero on all imprimitive labels. Their number \(I_m\) is at most \(\sum_{\ell\mid m,\ell<m}D_\ell\le\sum_{1\le\ell\le m/2}e^{H\ell}=O(e^{Hm/2})\), so the removed absolute mass is O(1), the primitive cap increases by at most O(1), and the quadratic energy and pointwise upper bound cannot increase. On a selected equal-clock pair, at most \(2 I_m K\) ordered same-coset pairs have an imprimitive member. Thus the remaining primitive score is between \(K(1-2I_m/D_m)\) and K, with relative error tending to zero exponentially. The same divergence holds. If desired one may also exclude **all same primitive geometric-orbit pairs**: for each x at most m values of y are such reroots, so at most \(mD_m\) terms each of modulus \(D_m^{-1}\) are removed. Their total is at most m, which is \(o(K)\) in this band. Thus even that stronger comparison score diverges at the stated normalization.

This separates a true obstruction in the *available input caps* from the actual physical model. No conclusion that the literal native amplitudes realize these chirps or violate the BGS limit is made. It shows why the general block theorem must retain the weighted actual image-index cost, or obtain new physical information beyond these caps, when allowing basis determinants as large as \(\exp(o(N))\).
