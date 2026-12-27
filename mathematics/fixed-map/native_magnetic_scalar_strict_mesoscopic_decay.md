# The coherent magnetic factor: strict literal decay and a uniform nonperturbative mesoscopic band

**Registry:** BGS-TRACE-1610.


**Object.** Use the exact coherent factor \(Z_{N,m}(\beta)=\operatorname{Tr} S_{N,\beta}^m\) and its per-deck proportionality from the accompanying coherent magnetic deck note. Here \(N=41^n\), \(\beta=Nt\), \(S_{N,\beta}=e^{i\beta H_N}P_T\),
\(P_Te_k=e_{Tk}\), \(H_Ne_k=\sum_wg_w c(w,k)e_{k+w}\), \(R=T^t\), and \(c(w,k)=\exp(-\pi i[w,k]/N)\) in the ordinary midpoint convention. The trace is taken on
\(\ell^2_\omega\) with \(\omega(k)=\exp((|s(k)|-|u(k)|)/20)\). Let \(H_\infty e_k=\sum_wg_w e_{k+w}\), and \(S_{\infty,\beta}=e^{i\beta H_\infty}P_T\). As ordinary scalar Fourier sections the latter acts by \(f(x)\mapsto e^{i\beta g(x)}f(Rx)\).

**Theorem A (genuine literal, non-uniform).** For every \(N=41^n\) and every nonzero real algebraic \(\beta\), the spectral radius of \(S_{N,\beta}\) on this fixed nuclear realization is strictly less than one. In particular at the *literal* \(t=10^{-80}\), separately at every \(N\), \(|Z_{N,m}(Nt)|\le C_{N,t}\rho_{N,t}^{m}\) with \(\rho_{N,t}<1\) for all clocks. The exceptional set of real strengths for which strictness can fail at a fixed \(N\) is contained in the discrete zero set of an explicit nonzero analytic function. There is no quantitative tower-uniform literal estimate or Heisenberg-time conclusion in this assertion.

**Theorem B (uniform, nonperturbative mesoscopic).** For every compact \(K\subset\mathbb R\setminus\{0\}\) there exist \(N_0(K),C_K<\infty\), \(\rho_K<1\) such that uniformly for all tower dimensions \(N\ge N_0(K)\), all \(\beta\in K\) and \(m\ge1\),
\[
 |Z_{N,m}(\beta)|\le C_K\rho_K^{m-1}. \tag{1}
\]
Accordingly, after including the quadratic weak-kick theorem of the companion, for each fixed \(B>0\) the entire window \(|\beta|\le B\) has
\[
 |Z_{N,m}(\beta)|\le C_B\exp[-c_B m\min(\beta^2,1)],\qquad N\ge N_0(B).
 \tag{2}
\]
These estimates quantify one *actual* coherent channel on the compatible physical grid. They are **not upper estimates for the full positive moment** \(a_r\), and they do not prove a pinned spectral statistic. In (1),(2) the physical coupling scales as \(t=\beta/N\), not the growing-\(\beta=N10^{-80}\) limit.

### 1. Detecting any peripheral resonance in the ordinary unitary realization

For finite \(N\) as well as \(N=\infty\), \(S\) is compact/trace class on \(\ell^2_\omega\), but unitary on ordinary \(\ell^2\) at real \(\beta\). Indeed \(H_N\) there is self-adjoint by \(g_{-w}=\overline{g_w}\) and \(c(-w,k+w)=\overline{c(w,k)}\); \(P_T\) permutes the ordinary integer lattice unitarily. The two realizations agree on all Fourier-matrix coefficients of every finite power between finite trigonometric polynomials: finite-support input can be propagated by the convergent exponential series in both spaces, and lies in all fixed exponential weights after each finite step. For each such \(p,f\) the ordinary scalar pairing with \(p\) reads finitely many Fourier entries and is a continuous functional on the weighted space.

For \(|z|<1\), the ordinary coefficient series \(\sum_m z^m\langle p,S^m f\rangle_{\ell^2}\) is analytic. It coincides near zero with the weighted resolvent pairing \(\langle p,(I-zS)^{-1}f\rangle\), hence with its meromorphic continuation. Every nonzero principal Laurent operator can be detected by finite-support tests on both sides, by their density and separation in the weighted space. Consequently there are no weighted eigenvalues of modulus \(>1\). If \(|\lambda|=1\) is a weighted eigenvalue, its pole is simple: on \(z=r/\lambda\) each such scalar pairing is \(O_{p,f}((1-r)^{-1})\), ruling out higher-order poles. The weighted limit of \((1-r)(I-rS/\lambda)^{-1}\) is its nonzero Riesz projector. On ordinary \(\ell^2\), the same Abel expression converges strongly to the orthogonal projection onto the ordinary \(\lambda\)-eigenspace, by the spectral theorem. Some finite \(p,f\) detect the former and hence the latter. We have proved that a peripheral pole forces a genuine nonzero **ordinary** eigenvector; no identification of the two Hilbert spaces as boundedly similar is involved.

### 2. A finite magnetic eigenfunction forces an actual continuous fibre conjugacy

For fixed finite \(N\), let \(\phi\in\ell^2(\mathbb Z^2)\setminus\{0\}\) be the preceding normalized eigenvector. The Fourier matrix section \(F(x)=\sum_k\phi_k e(k\cdot x)W_k\) is in ordinary \(L^2\) by Parseval. The one-body Weyl gauge and the deck law give, a.e.,
\[
 B(x)F(Rx)=\lambda F(x)M,\qquad
 F(x+h/N)=W_{Jh}F(x)W_{Jh}^* . \tag{3}
\]
In particular \(G=F^*F\in L^1\) satisfies \(G(Rx)=M^*G(x)M\). Its Fourier coefficient norms are constant along each \(R^t\)-orbit. Each nonzero integer frequency grows without bound in at least one time direction, and the Riemann--Lebesgue lemma forces its coefficient to vanish. Thus \(G\) is constant; the deck condition forces this constant to commute with every finite Weyl, hence to be a scalar \(cI\), with \(c>0\) since \(F\ne0\). Rescale so \(F\) is unitary almost everywhere.

For a fixed small real stable displacement \(h\) iterate (3). The telescoping difference of the two length-\(j\) unitary \(B\)-products based at \(x+h,x\) is at most \(\operatorname{Lip}(B)\sum_{i<j}|R^i h|\le C_{N,\beta}|h|\). The remaining endpoint difference \(F(R^jx+R^jh)-F(R^jx)\) tends to zero in \(L^2(dx)\) by Haar preservation and ordinary translation continuity. Passing to an a.e.-convergent subsequence for this fixed \(h\) proves
\(\|F(\cdot+h)-F\|_{L^\infty}\le C_{N,\beta}|h|\). In the unstable direction use negative iterates and the Lipschitz inverse step. Decomposing any small \(h\) into the two real eigendirections gives the same estimate, independent of \(h\) locally. Convolution with smooth approximate identities converges in essential sup norm, so \(F\) has a continuous, indeed Lipschitz, unitary representative. Equations (3) then hold everywhere. At every \(R\)-fixed point \(x\) the actual matrix \(B(x)\) is unitarily similar to \(\lambda M\). In particular all their traces coincide at that strength.

### 3. Two exact fixed-fibre traces exclude every nonzero algebraic strength

Use the fixed points \(x_0=(0,0)\), \(x_1=(1/2,0)\) and define
\[
 f_N(z)=\operatorname{Tr}(e^{iz A(x_0)}M)-\operatorname{Tr}(e^{iz A(x_1)}M).
\]
Choose the native algebraic metaplectic phase, immaterial to its zeros. At these points the Hermitian matrices \(A(x_i)\), their eigenvalues, and their spectral projectors have algebraic entries/values, as do the entries of \(M\). Therefore \(f_N\) is a finite linear combination of \(e^{iz a}\) with algebraic coefficients and real algebraic frequencies \(a\); group equal frequencies first. By [Lindemann--Weierstrass in the distinct algebraic exponents form](https://arxiv.org/abs/2306.14352), a zero at *any* nonzero real algebraic \(z\) forces all grouped coefficients zero. It suffices to show \(f_N'(0)\ne0\).

Here is the complete first-jet computation, retaining ordinary-half signs. In the actual coordinate convention
\((W_{k,c})_{j,j+c}=\exp(2\pi i k(j+c/2)/N)\),
\(M_{xy}=N^{-1/2} e_N(-\overline8(3x^2-2xy+3y^2))\), \(e_N(q)=e(q/N)\), where the overline is modular inverse. The quadratic Gauss sum \(\operatorname{Tr}M\ne0\): the squared modulus of its unnormalized sum is \(N\) by squaring and summing the nontrivial characters in the difference of the two indices (the quadratic coefficient is \(-\overline2\), a unit). Completing the square in the same one-variable sum gives
\[
 \frac{\operatorname{Tr}(W_{k,c}M)}{\operatorname{Tr}M}
 =(-1)^{kc}e_N(\overline2 k^2-\overline4 c^2)
 =(-1)^{k(c+1)} i^{c^2}e_N(k^2/2-c^2/4). \tag{4}
\]
In detail the exponent of the summand before completing the square is
\(-\overline2 j^2+(k-\overline2 c)j+\overline2 kc-3\overline8 c^2\), apart from the exterior sign \((-1)^{kc}\). The second version follows from \(N\equiv1\bmod4\). Thus
\[
 d_N=f_N'(0)/(i\operatorname{Tr}M)
  =2\sum_{k\ \text{odd},\,c}g_{k,c}(-1)^{k(c+1)}i^{c^2} e_N(k^2/2-c^2/4).
\]
With the registered 32 native coefficients (TRACE-540, integer score replay), the sum with the last exponential replaced by one is \(-2\): \(\sum_{k\ {\rm odd}}g_{k,0}=1\) and \(\sum_{k\ {\rm odd},\,c=\pm1}g_{k,c}=0\). Therefore \(|d_N+2|\le2(1.17)(2\pi)(81/2+1/4)/N<600/N\), proving \(d_N\ne0\) for \(N\ge41^2\). At \(N=41\) put \(X=e(1/164)\). Multiplying \(d_{41}\) by 2000, summing the literal integer score, and reducing modulo \(\Phi_{164}\) gives
\[
 2000d_{41}=24X^{56}+24X^{42}+3600X^{16}-400X^2\ne0 ;
\]
its degree \(56\) is strictly less than \(\varphi(164)=80\). This finishes the first-jet certificate for the entire tower. By §2 any peripheral pole would force \(f_N(\beta)=0\), which is impossible at nonzero real algebraic \(\beta\). Even over all real strengths these zeros are discrete since \(f_N\) is nonidentically zero. Compactness and the trace-class power-sum bound \(|\operatorname{Tr}S^m|\le \|S\|_1 \operatorname{spr}(S)^{m-1}\) now give Theorem A.

### 4. Classical nonlattice property without a Livšic input

On the ordinary side, a peripheral classical eigenfunction \(F\) has scalar modulus one after normalization (the absolute value is \(R\)-invariant). The stable/unstable translation argument in §2, here with the scalar Lipschitz unitary \(e^{i\beta g(x)}\), gives a Lipschitz representative. The identity \(\lambda F(x)=e^{i\beta g(x)}F(Rx)\) implies for its circle winding vector \(k\in\mathbb Z^2\) that \(k=R^tk\); the exponential of a genuine real function has zero winding. Hyperbolicity forces \(k=0\). The circle function therefore has a continuous **real periodic** lift \(F=e^{ih}\). Writing \(\lambda=e^{ia}\), the continuous difference \(\beta g+h\circ R-h-a\) is in \(2\pi\mathbb Z\) and hence constant. Evaluation at the same two \(R\)-fixed points is impossible for \(\beta\ne0\), since summing the native coefficients gives \(g(0,0)=9/10\) and \(g(1/2,0)=-11/10\). The winding step matters: comparing phases only modulo \(2\pi\) would not exclude all \(\beta\). Section 1 and compactness now give \(\operatorname{spr}(S_{\infty,\beta})<1\) for **every** nonzero real \(\beta\).

### 5. Uniform magnetic-to-classical comparison in trace norm

Let \(D\) multiply the integer coefficient at \(k\) by \(1+|k|_\infty\). On \(\ell^2_\omega\) the finite shifts are bounded and
\[
 \|(H_N-H_\infty)D^{-1}\|\le C/N,\quad
 \|[D,H_\infty]\|\le C,\quad \|DP_T\|_1<\infty .
\]
The first bound uses \(|c(w,k)-1|\le \pi |[w,k]|/N\), the second uses \(\big||k+w|_\infty-|k|_\infty\big|\le |w|_\infty\). For the third, \(P_T\) is a weighted permutation whose \(k\)-th singular multiplier is \(e^{-((\lambda-1)|u(k)|+(1-\lambda^{-1})|s(k)|)/20}\); multiplying it by \(1+|Tk|_\infty\) is still summable. The bounded commutator identity (first on finite sequences, then by closure) implies
\[
 \|D e^{isH_\infty}P_T\|_1\le e^{C|s|}\big(\|DP_T\|_1+C|s|\|P_T\|_1\big).
\]
Duhamel for \(e^{i\beta H_N}-e^{i\beta H_\infty}\) placed before \(P_T\) therefore gives
\(\|S_{N,\beta}-S_{\infty,\beta}\|_1\le C_B/N\) uniformly on every bounded real band \(|\beta|\le B\). The possibly large constants here are not uniform as \(B\to\infty\).

Now \(\beta\mapsto S_{\infty,\beta}\) is norm continuous and the spectral radius is upper semicontinuous. Section 4 gives \(\sup_{\beta\in K}\operatorname{spr}(S_{\infty,\beta})<1\). The trace-norm convergence and compactness of \(K\) imply that \(\sup_{\beta\in K}\operatorname{spr}(S_{N,\beta})\le\rho_K<1\) for all sufficiently large \(N\): otherwise pass to a convergent subsequence of bad strengths. Trace norms are uniformly bounded on the band. The trace-class power-sum inequality proves (1). Near zero the companion's analytic eigenvalue expansion has vanishing linear term and fixed strictly positive quadratic variance \(1650797/4000000\), with a uniform cubic remainder and exponentially smaller remaining trace. This gives (2) by applying (1) on the rest of the compact band. In particular, if \(\beta\to0\), \(m\beta^2\to\infty\), then the same expansion proves the sharper \(\log|Z_{N,m}(\beta)|/(m\beta^2)\to-1650797/8000000\): the \(O(.975^m)\) trace error is exponentially smaller than the leading eigenvalue power, uniformly over \(N\). No limiting statement here exchanges that mesoscopic regime with fixed nonzero \(t\) and \(m\asymp N\).
