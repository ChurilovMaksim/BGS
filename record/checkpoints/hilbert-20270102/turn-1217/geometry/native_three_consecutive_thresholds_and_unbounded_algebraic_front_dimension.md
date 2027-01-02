# Three consecutive thresholds on one cold clock escape every bounded-degree algebraic surface; the dimension is unbounded at separated thresholds

At \(N=41^n\) and a single arbitrary original band clock \(5N/4\le m\le7N/4\), put \(a_m(q)=\Re U(m,(m+q)/2;10^{-80})/m^2\) for the actual unmarked, once-counted flight union on distinct primitive pair geometries, no optional radical exclusion, \(q\equiv m\bmod2\). Write \(\epsilon=m\bmod2\). For any fixed \(H,D\ge1\) and all sufficiently large \(N\), the three consecutive native threshold durations \(\lceil m/2\rceil,\lceil m/2\rceil+1,\lceil m/2\rceil+2\) satisfy
\[
 P\bigl(a_m(\epsilon),a_m(\epsilon+2),a_m(\epsilon+4)\bigr)\ne0
 \quad (0\ne P\in K[X_1,X_2,X_3],\ \deg P\le H,\ [K:\mathbb Q]\le D).          \tag{1}
\]
This holds for every clock, with unbounded heights of dimension-dependent coefficients, even for complex number fields. In fact (1) holds at **any three distinct fixed same-parity normal offsets** (including negative ones) and any compatible clocks, which may all be the same. For every fixed \(p,H,D\) one may instead take \(p\) physical thresholds on that same clock:
\[
      q_i=\epsilon+i\Delta_H,\quad 0\le i<p,\qquad
          \Delta_H\in 2\mathbb N,\quad \lambda^{\Delta_H/2}>H+1,\quad
          \lambda=3+2\sqrt2 .                                                   \tag{2}
\]
The entire \(p\)-vector avoids ALL nonzero polynomials of total degree at most \(H\) over all fields of degree at most \(D\), eventually uniformly in \(m\). No growth of \(p,H,D\) at an unstated rate is asserted; in (1) the exact same three thresholds work for **every** fixed degree bound, with only the required start of the tower changing. One must not call any finite vector algebraically independent, well-conditioned, or bounded away from a real algebraic surface. The result gives no value for the unheated full pair limit.

The starting results are 64e5945c4246f9a002dd18bf80756991ffc7ddf6ab26bbb3e34cfac47612fb29 (two selected *different-parity clocks*, infinitely many two-dimensional asymptotic slopes, coprime conductor and radial Galois argument), 3995c311 (true bare arithmetic field at the critical parities), 5cb7581a/65ef97c7 (unmarked proportional threshold front), and d60e32ec (field and rare-direction construction for any finite threshold vector). The new mechanism is the algebraic nondegeneracy of **higher-dimensional** native seam directions. Infinitely many slopes in a plane do not exclude an algebraic surface for even three consecutive values. We prove that nondegeneracy using the full pole structure of the original microscopic sine annulus; no probabilistic independence of adjacent threshold values is assumed.

## 1. Double poles of the genuine bilateral annular convolution

Fix one \(t_0\in(0,1)\). Use \(H_0(z)=\int_{z/\lambda}^{z}\sin u/u\,du,\ h(v)=H_0(\lambda^{t_0-v})\), and \(C_j=(h*h)(j)\). For \(v\ge0\), integrating the entire sine series gives the absolutely convergent expansion
\[
   h(v)=\sum_{\alpha\ge0} A_\alpha \rho_\alpha^v,\quad
   \rho_\alpha=\lambda^{-(2\alpha+1)},\quad
   A_\alpha=\frac{(-1)^\alpha(1-\lambda^{-(2\alpha+1)})
                       \lambda^{(2\alpha+1)t_0}}{(2\alpha+1)(2\alpha+1)!}\ne0.
\]
For \(v<0\), \(|h(v)|\le C\lambda^v\) by integrating by parts on the high-argument annulus. Hence the bilateral series \(B(z)=\sum_{v\in\mathbb Z}h(v)z^v\), initially for \(\lambda^{-1}<|z|<\lambda\), extends meromorphically to the entire exterior \(|z|>\lambda^{-1}\):
\[
       B(z)=\sum_{v<0}h(v)z^v+\sum_{\alpha\ge0}\frac{A_\alpha}{1-\rho_\alpha z}.
\]
The negative part converges locally uniformly there, and the positive meromorphic sum does also away from its displayed simple poles because the \(A_\alpha\) are factorially summable and the denominators are eventually bounded below on compact sets. There is no cut or branch value in this continuation. The \(j\)-th Laurent coefficient of \(B^2\) on the initial annulus is precisely \(C_j\). Write the principal part of its pole at \(1/\rho_\alpha\) as \(A_\alpha^2/(1-\rho_\alpha z)^2+B_\alpha/(1-\rho_\alpha z)\), with \(B_\alpha\) constant. For every finite \(A\), any \(\rho_A^{-1}<R<\rho_{A+1}^{-1}\), and any fixed \(q\), subtracting these first \(A+1\) principal parts and bounding the remaining Laurent coefficient on \(|z|=R\) gives
\[
 C_{j+q}=\sum_{\alpha=0}^A
           \rho_\alpha^{j+q}\{(j+q+1)A_\alpha^2+B_\alpha\}
                +O_{A,R,q}(R^{-j}) \qquad (j\to+\infty).                     \tag{3}
\]
No singularity inside the inner hole is crossed when moving the coefficient contour. In particular every order in the expansion matters here, not only the leading affine-in-\(j\) term from 64e5945c.

## 2. A homogeneous identity would survive in an entire positive-coefficient limit

Let \(q_1,\ldots,q_p\) be the tested offsets. Define the entire function \(F(x)=\sum_{\alpha\ge0}A_\alpha^2x^\alpha\) and its dilates \(F_i(x)=\lambda^{-q_i}F(\lambda^{-2q_i}x)\). Define \(G_i\) only *formally* by its coefficients \(\lambda^{-(2\alpha+1)q_i}\{(q_i+1)A_\alpha^2+B_\alpha\}\); no convergence of this latter series is needed. Setting \(x_j=\lambda^{-2j}\), formula (3) means to every fixed degree \(b\) that
\[
   \lambda^j C_{j+q_i}=
          [\,jF_i(x)+G_i(x)\,]_{\le b}\big|_{x=x_j}
                     + O_{b,q_i}(\lambda^{-(2b+1)j}),
\]
by taking \(A=b,\ R=\lambda^{2b+2}\). The symbol \([\,]_{\le b}\) truncates only the powers of \(x\), not their affine polynomial dependence on \(j\).

Suppose a nonzero homogeneous polynomial \(P\) of degree \(h\) vanished on the vectors \((C_{j+q_i})_i\) at all sufficiently large integer \(j\). In the formal series \(P(yF_1+G_1,\ldots,yF_p+G_p)\), the coefficient \(Q_b(y)\) of \(x^b\) is a polynomial in \(y\) of degree at most \(h\). Every \(Q_b\) must vanish identically: induct on \(b\), use the preceding finite-order expansions in the hypothetical identity, divide by \(x_j^b\), and let \(j\to\infty\). Terms of order \(>b\) from a truncated product and the analytic remainder are \(o(x_j^b)\), even multiplied by any fixed power of \(j\). Thus \(Q_b(j)\to0\), which for a polynomial forces \(Q_b=0\). The coefficient of \(y^h\) in the full formal series is \(P(F_1,\ldots,F_p)\). It follows that
\[
                         P(F_1(x),\ldots,F_p(x))=0
\]
as an identity of entire functions. This inference uses the asymptotic scale \(x_j\) with all its double-pole orders; evaluating an arbitrary analytic function at finitely many integer points would not suffice.

For positive \(x\to\infty\),
\[
             \log F_i(x)=2\lambda^{t_0-q_i/2} x^{1/4}+O_{q_i}(\log x).           \tag{4}
\]
Indeed with \(s=\lambda^{t_0}x^{1/4}\) the series for \(F\) is \(x^{-1/2}\) times the sum over odd \(k\ge1\) of \((1-\lambda^{-k})^2s^{2k}/(k^2(k!)^2)\). The upper bound follows from \(\sum_{k\ge0}s^{2k}/(k!)^2\le e^{2s}\). For the lower bound choose an odd integer \(k=s+O(1)\); the elementary factorial estimate \(\log(k!)=k\log k-k+O(\log(2k))\) puts that single positive term at \(\exp(2s-O(\log(2s)))\) before the displayed power factor. Applying the fixed dilation yields (4).

Write \(d_i=\lambda^{-q_i/2}\). Whenever the values \(\sum_i\alpha_i d_i\) for nonnegative integer multiindices \(|\alpha|=h\) are pairwise distinct, (4) makes the largest-growth nonzero monomial of \(P(F_1,\ldots,F_p)\) dominate all its competitors exponentially in \(x^{1/4}\); this holds for arbitrary complex coefficients. The entire identity is impossible. The following two elementary criteria give exactly our thresholds.

* For **three distinct same-parity offsets**, divide all \(d_i\) by their common positive factor \(\lambda^{-q_1/2}\), obtaining three distinct positive \(z_i=\lambda^{-(q_i-q_1)/2}\) of field norm one in \(\mathbb Q(\sqrt2)\). If two same-degree sums coincide, their differences \(b_i\in\mathbb Z\) satisfy \(\sum b_i=\sum b_iz_i=0\). The real quadratic conjugation also gives \(\sum b_i/z_i=0\). The \(3\times3\) matrix with rows \(1,z_i,z_i^{-1}\) and columns indexed by \(i\) is nonsingular: multiplying each column by \(z_i\) gives columns \((z_i,z_i^2,1)^\top\), a nonzero Vandermonde after cyclic row reordering. Hence all \(b_i=0\), for arbitrary \(h\). This is affine, not linear, independence; three elements of a quadratic number field cannot be rationally linearly independent.
* For **arbitrary fixed \(p\)** and \(h\le H\), let \(r_0=\lambda^{-\Delta_H/2}\). At the first position of a differing digit, its contribution has size at least that \(d_i\). All later differing digits combined have size at most \(H d_i r_0/(1-r_0)<d_i\) by (2). Thus bounded-degree sums are distinct; a gap \(\Delta_H\) not depending on \(p\) works. There is no tacit hypothesis of rational independence for arbitrary \(p\).

It follows that for each \(h\le H\) the vectors of all degree-\(h\) monomials at \(c_j(t_0)=(C_{j+q_i}(t_0))_i\), \(j\) arbitrarily large, span the full \(\binom{p+h-1}{h}\)-dimensional space: otherwise a nonzero homogeneous polynomial would annihilate every such vector. Hence one can choose that many different finite positive \(j\)'s with nonsingular homogeneous evaluation matrix. This is an existence argument with a fixed set of indices for fixed parameters; there is no need to estimate the inverse matrix uniformly as \(h,p\) grow.

## 3. From bare angular directions to actual jointly algebraic high-dimensional exclusion

By the same native finite-residue/irrational-rotation proof as 3995c311 §1, the vector of arithmetic bare clocks \(Z^*_{n',(q_i)}\) converges in law on every fixed residue progression of \(n'\) to the joint field \(\sum_j K(w+j)c_j(t)\) with an independent uniform \(t\) and compatible single Haar residue \(w\). This extension to finitely many \(q_i\) uses the uniform two-sided exponential kernel for their maximum, so its empirical tail proof differs only by a fixed constant; see also d60e32ec §1. For a finite list of indices \(j\) selected above, there are neighborhoods of each \(K_*c_j(t_0)\), with a single \(K_*=41^{2(s+1)}\) sufficiently large and fixed, having positive limiting mass; they may be chosen so that all the normalized homogeneous block determinants stay bounded away from zero. Indeed impose mod-5 zero and exact order \(s\) at this \(j\); all others with \(0<|j-j'|<41^s\) have weights \(O((1+|j-j'|)^2)\). With conditional positive probability all larger-distance weights are at most \(e^{\gamma|j-j'|/2}\) by the same summable union bound. The total competing vector is then \(O_j(1)\) independent of \(s\), for all the finitely many coordinates. Restrict \(t\) to a sufficiently small open neighborhood of \(t_0\). All these choices precede \(n\to\infty\).

The coprime-conductor argument for the original bare action in 64e5945c §1 uses only the root label and the original clock \(m\), not the common-flight cutoff. At every \(m\) above, the \(41\)-primary exponent of \(G_m\) divides \(N\), so phases use one finite cyclotomic field \(E\) of conductor prime to 41 and the squared pair modulus is rational. The Frobenius powers \(\sigma^{n'-n}\) with \(n'\equiv n\bmod T_D\), \(T_D=\mathrm{lcm}(1,\ldots,D)\), extend to \(KE\) fixing \(K\). For \(N\le M=41^{n'}\le N^{C_*}\) the bare formula on the **unchanged** physical clock(s) is uniformly
\[
        M^2 a_m^0[M;q_i]=-4 Z^*_{n',q_i}/\pi^2+O_{C_*,A,Q_*}(N^{-A})
\]
for every fixed \(A\). This is the second-frequency proof of 64e5945c §2 applied to 5cb7581a (2) at the finitely many fixed \(q_i\), not just \(q=0,1\): the half-window/three-flag overload, same-offset correction and detached two-window phasing for \(l=(m+q_i)/2\) on either side are exactly the whole proportional-strip inputs of 5cb7581a. The Gaussian/square bounds cost fixed polynomials in \(M,m\); a nonzero \(M\)-radical point cannot blank for \((m+q_i)/2\) dates since its midpoint is exponentially close to zero versus \(1/M\). The sign, unmarked mass, two separately rerooted clocks and closed odd deck are not altered. The polynomial \(M\) permits arbitrary inverse-power precision after enlarging the fixed logarithmic cutoff as there. This is a bare arithmetic construction on the actual finite label sets, not identification with a project at a different nonlinear dimension.

In descending degree \(h\), choose the necessary \(\binom{p+h-1}{h}\) conjugation exponents \(n'\) in the above neighborhoods, separated successively by at least \(n\), all \(n'\le C_*(p,H,D)n\). Their positive lower frequencies on each of finitely many progressions permit this: choose each multiplicative upper endpoint large enough that by then more successes exist than there are previous integers, keeping a gap \(n\). Uniform bare errors preserve the homogeneous determinants and bounded entries at normalized scale \(M^2 a_m^0\). The resulting square table of all \(\binom{p+H}{H}\) monomials at the actual conjugate *unscaled* points is nonsingular. Precisely, the leading radial term in its determinant assigns highest degree to the earliest conjugate and sums, within each equal-degree group, to the product of those nonsingular determinants. Every permutation assigning different degrees across groups pays an extra factor at most \(41^{-2n}\), since \(n'\)'s are \(n\)-separated. This argument and its normalization are the radial mechanism of 64e5945c; the higher-dimensional directional spanning required in it is what §§1–2 here establish.

Finally a purported algebraic-coefficient polynomial relation at the literal coupling, even with a field and coefficients depending on the observations, gives the same relation at zero in the fixed-label exponential-polynomial realization by Lindemann–Weierstrass. It then vanishes at all those bare Frobenius conjugates because the extensions fix \(K\). The nonsingular table forces the zero polynomial. This proves (1)–(2) for the unmodified physical scores. It also excludes bounded-degree polynomial relations expressing, for example, the middle of the three readings as an algebraic function of its two immediate neighbors in this precise bounded-complexity sense. It does not settle their limiting sizes or make such a conclusion for algebraic correspondences of unbounded degree.
