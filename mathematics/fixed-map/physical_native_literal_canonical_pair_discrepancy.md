# The complete canonical signed pair test at two actual odd dimensions

**BGS-TRACE-631**. Independently reviewed analytic source.

12 December 2026. **Finite proposition.** Use the exact same fixed kick, parameters, matrices, \(N,R\) and estimates of raw_clock_literal_bands, and the canonical pair test as in pell_microscopic_window:
\[
 \phi(s)=e^{-1/(1-s^2)}{\bf1}_{|s|<1},\quad I=\int_{\mathbb R}\phi,\quad
 b_*=\frac{|\mathcal F^{-1}\phi|^2}{2I^2},\qquad
 w(x)=|\widehat b_*(x)|^2=\frac{F(x)^2}{4I^4},\quad F=\phi*\phi .
\]
Use the \(2\pi\) Fourier convention and set the endpoint values of \(\phi\) to zero. Then the actual pinned, CUE-subtracted statistic
\[
 \Delta_{2,N}(b_*)=N^{-2}\sum_{j=1}^{2N-1}
        w(j/N)\left(|\operatorname{Tr}U_N^j|^2-\min(j,N)\right)
\]
has the following **strict** intervals. The columns in the rightmost pair are in ordinary units (not divided by \(N\)).

| R | odd N | interval for \((R/N)\Delta_{2,N}\) | interval for \(\Delta_{2,N}\) |
|---|---|---|---|
|105|7769927470067109254612252866121474934193| \((.0609177824,.0609177898)\) | \((4.5078738,4.5078744)\cdot10^{36}\) |
|108|19327204043555040941574116445308350591185| \((.0603550517,.0603650978)\) | \((1.0800874,1.0802672)\cdot10^{37}\) |

These intervals require only the **original** fourth-moment majorant of raw_clock_literal_bands. Optionally, the independently grouped convolution estimate of raw_clock_literal_bands_independent_audit improves the right endpoints for the original defects to \(4.5078740\cdot10^{36}\), \(1.0801344\cdot10^{37}\), respectively. These are two finite dimensions only; neither an asymptotic counterexample nor a record largest dimension is asserted.

## 1. Weighted comparison on the entire band

The original block estimate and bare twisted Weyl bound apply to **all** \(1\le j\le2N\), not only \(j>N\). Use \(t=N\tau,\ \beta=Nt,\ L=593/500,\ D=8NRt^2+4Rt\), and \(G=10^{-15}\) as a common upper bound for the nonresonant normalized traces of \(V=e^{itQ}M\). For \(R\mid j\), put \(f(j/N)=|\operatorname{tr}V^j|^2\), with
\[
 f(x)=|\operatorname{tr} e^{i\beta xQ}|^2,\qquad
 v=\operatorname{tr}Q^2=\frac{1650797}{4000000R},\qquad c^2=\beta^2v .
\]
Here \(\mathrm{tr}=\mathrm{Tr}/N\). The weight is nonincreasing on \([0,2]\): use the layer-cake representation by centred intervals for the convolution of the two nonnegative even decreasing functions, since overlap length decreases with separation. Moreover \(w(2)=0\), \(w(0)\le(\|\phi\|_\infty/(2I))^2<1\), using \(\|\phi\|_\infty<1/2,\ I>1/4\). The latter follows independently by the quadrature below.

Both \(w,f\) take values in \([0,1]\); \(\sup|f'|\le2L\beta\), so the total variation of \(wf\) on \([0,2]\) is at most \(1+4L\beta\). The discrepancy of the grid of resonant clocks weighted by \(R/N\) on \((0,x]\) is at most \(R/N\). Integration by parts with \(w(2)=0\) gives the quadrature error. The omitted clock \(2N\) has zero weight; the clock 0 is **not** included. Comparing all squared normalized traces costs at most \(4RD\); off-resonance contributes at most \(2RG^2\). The entire CUE term after scaling by \(R/N\) is at most \(2R/N\). Hence
\[
 \left|(R/N)\Delta_{2,N}(b_*)-\int_0^2 w(x) f(x)\,dx\right|
 \le \mathcal E=4RD+2RG^2+(3+4\beta L)R/N<10^{-20}.
\]
Define \(J_q=\int_0^2 x^q w(x)\,dx\) for \(q=0,2,4,6\). The sphere lower bound \(f(x)\ge\cos^2(cx)\) for \(0\le x\le2,\ 2c<1\), and the all-real fourth-order upper cosine bound in the raw proof give
\[
 J_0-c^2J_2+\frac{c^4}3J_4-\frac{2c^6}{45}J_6-\mathcal E
 \le (R/N)\Delta_{2,N}(b_*)\le
 J_0-c^2J_2+\frac{\beta^4} {24}(2T_4+6v^2)J_4+\mathcal E ,
\]
where \(T_4\) is any upper bound on \(\operatorname{tr}Q^4\). For the main table take \(T_4=L^4(12R^2-6R)/(16R^4)\).

## 2. Directed rational quadrature for the canonical weight

For a compactly supported smooth \(g\) and integer \(n\), periodize \(n^{-1}\sum_{k\in\mathbb Z}g((k+x)/n)\). Its Fourier coefficients are \(\widehat g(nj)\); eight integrations by parts give absolute convergence, whence at \(x=0\)
\[
 \left|\int g-\frac1n\sum_{k\in\mathbb Z}g(k/n)\right|
 \le \frac{4\|g^{(8)}\|_1}{(6n)^8}
\]
by \(2\zeta(8)<4,\ 2\pi>6\).

For \(|s|<1,\ y=(1-s^2)^{-1}\), on the complex circle of radius \(1/(8y)\) about \(s\) one has \(1-z^2=y^{-1}(1+\omega)\) with \(|\omega|\le1/4+1/64<1/3\), hence \(\Re (1+\omega)^{-1}\ge3/4\). The local analytic continuation and Cauchy's estimate imply
\[
 |\phi^{(j)}(s)|\le j!(8y)^j e^{-3y/4}\le j!\,32^j,\qquad 0\le j\le8 ,
\]
since \((32j/(3e))^j\le32^j\) for \(1\le j\le8\). The zero extension is smooth by the same flatness. Consequently \(\|F^{(j)}\|_\infty\le2j!32^j\). Set \(B_8=8!32^8,\ e_n=4B_8/(6n)^8\).

Take integers \(a_k\) satisfying \(0\le \phi(k/n)-a_k/D_0\le2/D_0,\ D_0=2^{60}\), zero for \(|k|\ge n\). Let \(C_i=\sum_k a_k a_{i-k}\), and
\[
 I_n=\frac{\sum a_k}{nD_0},\quad F_i=\frac{C_i}{nD_0^2},\qquad
 S_{q,n}=\frac{\sum_i i^q C_i^2}{2n^{3+q}D_0^4}.
\]
First \(|I-I_n|\le 2e_n+4/D_0=:\epsilon_I\), from support length two. For every \(x=i/n\) the eighth derivative in \(s\) of \(\phi(s)\phi(x-s)\) is bounded by \(9B_8\) by Leibniz, again on support of length at most two. The product error at a node is at most \(4/D_0\), giving
\[
         |F(i/n)-F_i|\le18e_n+8/D_0=:\epsilon_F .
\]
On \([-2,2]\), derivatives of \(x^q\) of order \(j\) are bounded by \(64\cdot 3^j\) for \(q\le6\). The three-factor Leibniz rule bounds \(|(x^q F^2)^{(8)}|\) by \(45\cdot64\cdot4B_8\), since there are \(\binom{10}{2}=45\) ordered nonnegative triples of sum eight. This integrand is even, supported on \([-2,2]\). Also \(F,F_i\le2\). Therefore
\[
 \left|\int_0^2 x^qF(x)^2\,dx-S_{q,n}\right|
 \le 2\cdot45\cdot64\cdot4e_n+512\epsilon_F=:\epsilon_S .
\]
Here \(512=2\cdot64\cdot4\) allows for half the full four-unit interval, the power \(x^q\), and the square error \(4\epsilon_F\). The resulting \(J_q\) interval has endpoints \((S_{q,n}\mp\epsilon_S)/(4(I_n\pm\epsilon_I)^4)\), respectively.

For each nonzero sample, set \(u=(1-(k/n)^2)^{-1}\). If \(u\ge80\) use \(e^{-u}<2^{-80}\). Otherwise use \(B=2^{80}\) and
\[
       (1-u/B)^B\le e^{-u}\le(1+u/B)^{-B}.
\]
The replay rounds the initial rational bases down/up and performs 80 directed squarings at fixed denominator \(2^{160}\), then explicitly verifies the required sample enclosure. Since the sample array is nonnegative, integer polynomial squaring in a base exceeding \(2nD_0^2\) gives every convolution coefficient exactly without carries. The main calculation uses \(n=4096\) and independently repeats at doubled \(n\); every fine interval is strictly contained in the corresponding coarse interval. Decimal outputs are diagnostics only.

The standalone rational replay is linked in the claim ledger.

Replay output:

```text
moment intervals [(0, 0.060933458561210595, 0.060933458561809366), (2, 0.01094535774925984, 0.010945357749858602), (4, 0.005511311393696456, 0.005511311394295217), (6, 0.004248298758437405, 0.004248298759036166)]
R, normalized and original defects, raw fourth: 105 (0.06091778247007252, 0.06091778970124541, 4.5078738231408484e+36, 4.507874358242647e+36)
R, normalized and original defects, grouped: 105 (0.06091778247007252, 0.06091778434511295, 4.5078738231408484e+36, 4.5078739618925445e+36)
R, normalized and original defects, raw fourth: 108 (0.060355051789519866, 0.06036509774778244, 1.0800874083290576e+37, 1.0802671863708667e+37)
R, normalized and original defects, grouped: 108 (0.060355051789519866, 0.06035767675853967, 1.0800874083290576e+37, 1.080134383617811e+37)
```
