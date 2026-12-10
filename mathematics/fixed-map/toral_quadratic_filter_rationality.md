# Quadratic geometric filters of hyperbolic toral automorphisms: rational variance and the exact cat coefficient

**BGS-TRACE-402 (scoped).**

This is a classical theorem, valid for all hyperbolic toral automorphisms and a specified class of observables. It also closes the **bare** cosine variance in [the fixed-coupling covariance calculation](physical_edge_entire_covariance.md) in \(\mathbb Q(\sqrt2)\pi^4\). The bare value is not identical to the nonlinear physical value at \(\tau=10^{-80}\); the latter has the independently proved outward interval in that note. Nothing below classifies the eigenvalues of the Floquet unitary.

## 1. Rationality, with a sharp universal denominator

Let \(A\in GL_d(\mathbb Z)\) be hyperbolic, acting on Fourier labels (\(A^{\mathsf T}\) acts on the torus). Let \(K\subset\mathbb C\) be a conjugation-stable subfield. Fix a finite set of nonzero labels \(S_0\subset\mathbb Z^d\), and any finite number of two-sided filtered trigonometric polynomials with a **common real** discount \(0<\rho<1\):
\[
 L_{r,\rho}(x)=\sum_{n\in S_0}
 \left(\sum_{j\ge0}a_{r,n}\rho^j e_{A^j n}(x)
      +\sum_{j<0} b_{r,n}\rho^{-j}e_{A^j n}(x)\right),\quad
 a_{r,n},b_{r,n}\in K,\quad e_v(x)=e^{2\pi i v\cdot x}.
\]
Zero coefficients permit a one-sided filter. Let \(f_\rho,g_\rho\) be real polynomials of total degree at most two in these fields, with coefficients in \(K\), centered by their respective Haar means. Then the absolutely summable Green–Kubo covariance satisfies
\[
  \sum_{j\in\mathbb Z}\int f_\rho(x)\,g_\rho((A^{\mathsf T})^j x)\,dx
   = \frac{p(\rho)}{(1-\rho^2)^3},\qquad p\in (K\cap\mathbb R)[\rho].      \tag{1}
\]
The polynomial depends on \(A,S_0\) and on the chosen filters. No simple spectrum, diagonalizability, two-dimensional norm form, Pisot condition or irreducibility hypothesis is needed. The bound on the denominator is sharp in its pole order at \(+1\).

**Separation of long frequency pairs.** Write \(P_s,P_u\) for the real stable/unstable spectral projections of \(A\). Every nonzero integer vector has *both* projections nonzero: otherwise either \(A^j n\to0\) or \(A^{-j}n\to0\) through nonzero integer vectors, impossible because \(A,A^{-1}\) preserve the lattice. The contraction of \(A^j\) on the stable subspace and of \(A^{-j}\) on the unstable subspace holds in operator norm as \(j\to+\infty\), including Jordan blocks.

Choose one native representative for each orbit in \(S_0\), forming \(\mathcal R\). Write \(n=A^{e_n}n_0\) with \(n_0\in\mathcal R\), \(e_n\in\mathbb Z\); the exponent is unique since there are no nonzero periodic integer labels. The \(e_n\)'s form a fixed finite set. Upon taking a product of two filter modes and removing the common shift, the target orbit is \([n+A^d m]\). Negative separations reduce to nonnegative ones by swapping the two modes (and their assigned filters). In native representatives write
\[
 [n+A^d m]=[n_0+A^D m_0],\qquad D=d+e_m-e_n.
\]
Even though \(d\ge0\), the finitely many possible negative \(D\)'s must remain in the low part.

For all sufficiently large \(D,D'\), an equality of target orbits forces equality of the ordered triples \((n_0,m_0,D)=(n'_0,m'_0,D')\). In fact \(P_s(n_0+A^D m_0)\to P_s n_0\) uniformly over the finite representatives. Thus all these stable projections eventually lie in a fixed annulus \(c\le\|\cdot\|\le C\). If two labels are related by \(A^j\) with \(j\ge0\), then \(c\le C\|A^j|_{E_s}\|\); if \(j<0\), reverse the equality. Hence \(|j|\) is bounded independently of \(D,D'\). The finite family of possible vectors \(v=n_0-A^j n'_0\) has all its **nonzero** stable projections bounded away from zero. But when orbit equality holds,
\[
   P_s v= P_s\!\left(A^{j+D'}m'_0-A^D m_0\right)\longrightarrow0
\]
uniformly as \(D,D'\to\infty\). Thus \(v=0\). Native orbit uniqueness forces \(n_0=n'_0\), \(j=0\), and in turn \(m_0=m'_0,\ D=D'\).

No sufficiently large triple can belong to any of the finitely many remaining short nonzero target orbits or to any native linear orbit either. For a fixed nonzero short representative \(w\), the same stable-annulus argument bounds \(j\) for an equality \(n_0+A^D m_0=A^j w\): for large negative \(j\) reverse the equality and use \(P_sw\ne0\). The norm of \(P_u(n_0+A^D m_0)\) tends uniformly to infinity by inverse unstable contraction and \(P_u m_0\ne0\). This contradicts membership in the finite set of bounded shifts of \(w\). Zero targets are discarded, and the same unstable expansion excludes high zero targets. Taking a still larger joint threshold \(D_0\) guarantees the separation of the entire high range from the low range: the intermediate large-but-below-\(D_0\) triples are already distinguished by the preceding large–large argument.

**Summation.** Work in the Wiener algebra. For a centered real symbol the orbit coefficient on a nonzero orbit is the sum of its Fourier coefficients there. Grouping the absolutely convergent correlation double sum over pairs in the same dual orbit identifies its Green–Kubo covariance with the real inner product of the two orbit-coefficient vectors [as in (2) of the physical note](physical_edge_entire_covariance.md).

For one product, denote the two sequences of coefficients at exponents \(j\) and \(j+d\) by their native half-arm weights \(a,b\) and \(a',b'\), respectively, *including* the native complex Fourier coefficients. Split the common clock into \(j\ge0,\ j<-d,\ -d\le j<0\). For \(d\ge0\) its summed coefficient is
\[
 \rho^d\left[\frac{aa'+\rho^2bb'}{1-\rho^2}+d\,ba'\right].                \tag{2}
\]
The ordered negative-separation part has the swapped formula; it is included only for \(d>0\). The linear part has finitely many orbit coefficients with denominator \(1-\rho\). Consequently all short buckets have denominator dividing \(1-\rho^2\), with polynomial numerators. On a high ordered pair of native representative orbits the exact coefficient is
\[
              \rho^D\left[\frac{P(\rho)}{1-\rho^2}+D Q(\rho)\right],        \tag{3}
\]
where \(P,Q\) are Laurent polynomials in \(K[\rho,\rho^{-1}]\) **independent of \(D\)**. Indeed the only native shifts are \(d=D+e_n-e_m\), with \(e_n-e_m\) in a fixed finite set. For all high \(D\) every such shifted \(d\) is strictly positive, and each combination assigned to the chosen pair is allowed.

Set \(z=\rho^2\). On summing the products of (3) and the conjugate of its counterpart, the geometric \(D^0,D^1,D^2\) tails have poles of order at most \(1,2,3\) in \(1-z\). At the same time the corresponding outside factors have poles of order at most \(2,1,0\). Thus the total pole order is **at most three**, not five. The low contribution has pole order at most two. This initially yields a Laurent numerator; there is no pole at zero because the original finite-filter Wiener norms and hence the orbit covariances are uniformly bounded as \(\rho\downarrow0\). Therefore the reduced numerator contains no negative powers. Taking real parts preserves coefficients in \(K\cap\mathbb R\), proving (1).

**Sharpness.** For any nonzero native \(n\), let
\(L_\rho=\sum_{j\ge0}\rho^j\cos(2\pi A^j n\cdot x)\) and \(f_\rho=g_\rho=L_\rho^2-\int L_\rho^2\). All nonzero Fourier coefficients of \(f_\rho\) are nonnegative. On every sufficiently large, mutually distinct \([n+A^d n]\), the two orientations of the \(+n,+n\) contribution alone supply \(\rho^d/[2(1-\rho^2)]\). The variance therefore bounds below \(\rho^{2D_0}/[4(1-\rho^2)^3]\). This certifies the optimal pole order at \(+1\) even for a single one-sided, real, single-cosine seed.

Character-based methods and separation of higher correlations on compact algebraic systems are established; see for context [Schmidt–Ward, *Mixing automorphisms of compact groups and a theorem of Schlickewei*](https://ueaeprints.uea.ac.uk/id/eprint/18597/1/mixingsch.pdf). The elementary argument above is for the exact covariance and its denominator in the stated filter class, not a new mixing-of-all-orders theorem. No priority claim or result for unrestricted continuous observables, nonhyperbolic actions, or higher-degree polynomials is made.

## 2. A checked cutoff in the actual native arithmetic

Now specialize to \(A=C=S^{\mathsf T}\) and the ordinary midpoint support and filter in [the physical covariance calculation](physical_edge_entire_covariance.md). Choose as representative the predecessor native point in each of the two length-two overlap pairs; the other 28 native modes are singleton orbits. There are 30 choices, and \(e_n\in\{0,1\}\). For every native representative, both projections \(|\sqrt2k\pm l|\) are between \(2/5\) and 14. For \(D\ge4\), the stable projection of \(n_0+C^D m_0\) is between \(.37\) and 15 in magnitude, using \(\lambda>5\). For two such targets an orbit relation by \(C^j\) implies \(\lambda^{|j|}<15/.37<5^3\), hence \(|j|\le2\). If \(D,D'\ge8\), set \(v=n_0-C^j n'_0\). Its expanding component has absolute value \(<14(1+6^2)=518\), but its contracting component has absolute value at most \(518\cdot5^{-8}<1/518\). Their product is the integer \(2v_1^2-v_2^2\), nonzero for \(v\ne0\). Hence \(v=0\), giving identical representative triples. A nonzero target with \(-1\le D'<8\) has invariant norm at most \(196(1+6^7)(1+6)\), since \(\lambda<6\). A target with \(D\ge15\) has absolute invariant norm at least \((2/5)^2 5^D-196\cdot5^{-D}-324\), strictly larger. **Thus one may take \(D_0=15\)**; native linear targets have norm at most 162 and do not interfere.

For the bare physical \(\rho=\lambda^{-1}=3-2\sqrt2\), use (3)–(4) of the physical note. With units \(1/256000000\) for the \(\pi^2\)-stripped orbit coefficients, put \(g_n=4000c_n\), \(W=32W_0(n,m)\), \(G=32D_n A_m\). The high native pair contributes
\[
 2g_n g_m\,\rho^{e_n-e_m}
       \big[(W-(e_n-e_m)G)-DG\big]\rho^D .
\]
Thus for each of the 900 ordered native-orbit pairs the bucket is \(\rho^D(P+DQ)\) in Gaussian quadratic-field coordinates. The full squared tail is
\[
 \sum_{\rm pairs}\big[|P|^2 S_0+2\operatorname{Re}(P\overline Q) S_1
                                  +|Q|^2S_2\big],\qquad S_j=\sum_{D\ge D_0}D^j z^D
\]
with \(z=17-12\sqrt2\). In particular \((1-z)^{-1}=1/2+3\sqrt2/8\), and if \(f=(1-z)^{-1}\), \(K_0=D_0\),
\[
 (S_0,S_1,S_2)=z^{K_0}
      \big(f,\ K_0f+zf^2,\ K_0^2 f+2K_0 z f^2+z(1+z)f^3\big).
\]
The finite part handles the original \(d=0\) factor only once and groups all effective \(D<15\) by genuine dual orbit, **including** negative \(D\). It has 12,214 nonzero-target buckets. Exact rational arithmetic in \(\mathbb Q(\sqrt2)\), adding the entire geometric tail rather than estimating it, yields
\[
 \boxed{\displaystyle
 \frac{\Sigma_{11}(0)}{\pi^4}
   =\frac{4474105615829004203}{4096000000000000}
       -\frac{373437185255489917}{512000000000000}\sqrt2.}                  \tag{4}
\]
The replay repeats the calculation with the later cutover \(D_0=18\) (14,914 finite buckets) and checks **identical fractions**, then checks the result against the independent finite-separation enclosure:
\[
  5925.073461687611362040684819823855317046870028977
  <\Sigma_{11}(0)<
  5925.073461687611362040684819823855317046870028978 .
\]
Together with the two exact entries in the other notes this gives a closed leading covariance matrix. The **actual** \(\Sigma_{11}(10^{-80})\) is within \(1.3\cdot10^{-20}\) of (4) times \(\pi^4\), via the separate holomorphic pressure estimate; it is not asserted algebraic after dividing by \(\pi^4\).
