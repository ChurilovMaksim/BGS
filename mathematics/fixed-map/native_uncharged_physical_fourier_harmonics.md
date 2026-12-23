# Fixed-time spectral harmonics of the uncharged all-rank baseline

**BGS-TRACE-1026.**

This concerns only the specialization with the matched-suffix charges omitted, while retaining the inactive corner and the corrected natural singleton after the all-rank dictionary transfer. It is not the full dictionary remainder, actual natural transfer with B, or a full form-factor estimate. It is an identity applicable to the literal fixed map at tau=10^-80, because it holds for any finite unitary U; all-time averaging over U is never used in its native application.

## 1. Exact harmonic resummation, including repeated eigenlabels

Write U eigenvalues as \(\lambda_1,\ldots,\lambda_N\), \(\varsigma=xy\), and \(P=(1-\varsigma)(I-xU)^{-1}(I-yU^*)^{-1}\). Let \(L=\lceil 7m/100\rceil+O(1)\), \(k\le14\), \(M=m-kL>0\). The uncharged shell (before multiplying its clock weight) is
\[
 B_{k,M,N}=(k-1)![z^k x^M y^M]\int_0^1 e^z\prod_{a=1}^N \frac{1-t(z/N) P_a}{1+(1-t)(z/N)P_a}\,dt,
 \qquad
 P_a=\sum_{r\in\mathbb Z}\lambda_a^r x^{r_+}y^{r_-},\quad r_-=\max(-r,0).
\]
Here the correction \(e^z\) subtracts one unit from each singleton's normalized trace, in the cycle sense. The term 1 in the Borel expression is immaterial for \(k>0\). Everything is coefficientwise, with no analytic inverse Borel assertion.

For \(\ell\ge1,r\ge0\), define
\[
 D_{\ell,r}(\varsigma)=(1-\varsigma)^\ell\sum_{j\ge0}
       \binom{j+r+\ell-1}{\ell-1}\binom{j+\ell-1}{\ell-1}\varsigma^j
 =\sum_{h=0}^{\ell-1}\binom{r+\ell-1}{\ell-1-h}\binom{\ell+h-1}{h}
                     \left(\frac{\varsigma}{1-\varsigma}\right)^h .
 \tag{1}
\]
The first formula is the coefficient of \(\lambda_a^{\pm r} x^{(\pm r)_+}y^{(\pm r)_-}\) in \(P_a^\ell\), extracted before the radial powers. For the second, expand the first binomial by Vandermonde in \(\binom jh\) and use
\[
 \binom{j+\ell-1}{\ell-1}\binom jh
   =\binom{\ell+h-1}h\binom{j+\ell-1}{\ell+h-1}.
\]
Thus (1) is positive coefficientwise and exact, including \(r=0\). Abbreviate \(Z_\ell=D_{\ell,0}\). Let
\[
 G_0(a,\varsigma,t)=1+\sum_{\ell\ge1}(-1)^\ell(1-t)^{\ell-1}a^\ell Z_\ell(\varsigma),
 \qquad
 G_r(a,\varsigma,t)=\sum_{\ell\ge1}(-1)^\ell(1-t)^{\ell-1}a^\ell D_{\ell,r}(\varsigma)\quad(r>0).
\]
For a labeled vector \(\mathbf r=(r_1,\ldots,r_N)\in\mathbb Z^N\), let \(p=\#\{j:r_j\ne0\}\). Its \(\prod_j\lambda_j^{r_j}\) coefficient is zero unless \(\sum_jr_j=0\) and \(R=\sum_j(r_j)_+\le M\). In the latter case the coefficient is exactly
\[
 \mathfrak K_{k,M,N}(\mathbf r)
 =(k-1)![z^k\varsigma^{M-R}]\int_0^1 e^z G_0(z/N,\varsigma,t)^{N-p}
                \prod_{j:r_j\ne0}G_{|r_j|}(z/N,\varsigma,t)\,dt .
 \tag{2}
\]
Indeed each physical eigenlabel is an independent formal phase variable in the determinant product; the geometric expansion of the corresponding ratio gives exactly its own \(G_r\). Equal eigenvalues can be substituted after the formal calculation. This groups all sewn cycle counts and all repeated-eigenlabel patterns without a census.

There are no one-label nonzero harmonics. The entire two-distinct-eigenlabel harmonic portion, not the same as two sewn cycles, equals
\[
 \sum_{r=1}^M\mathfrak K_{k,M,N}(r,-r)\big(N^2|q_r|^2-N\big),
 \qquad q_r=N^{-1}\operatorname{Tr}U^r.
 \tag{3}
\]
The ordered pair of labels with positive and negative charge is counted once; its sum is \(N^2|q_r|^2-N\). At the terminal radius \(r=M\), \(\mathfrak K_{k,M,N}(r,-r)\) is a polynomial in \(r\) of degree \(k-2\). Its exact leading coefficient is \((-1)^k2^{k-2}N^{-k}\): at \(\varsigma=0\), the \(\ell\)-th term on either marked eigenlabel has leading \(r^{\ell-1}/(\ell-1)!\); spending any \(z\)-degree elsewhere strictly lowers degree in \(r\). Integrate \((1-t)^{k-2}\), then use \((k-1)!/(k-1)=(k-2)!\) and the binomial theorem. At \(r\asymp N\) all lower powers give \(O_k(N^{-3})\). For the latter uniform estimate note that coefficients of fixed positive \(z\)-degree in \(e^z G_0(z/N,0,t)^{N-2}\) are \(O_k(1/N)\) (and are bounded), by the exact linear cancellation plus the two missing factors. Thus unlike positive two-sewn-cycle contributions, physical pair harmonics at the terminal clock alternate signs with k.

At each fixed \(m,L\), \(k=1\) vanishes (singleton has no positive diagonal coefficient), and \(k=2\) is exactly \(|q_{m-2L}|^2\). No \(k\ge3\) can have a Laurent harmonic of positive charge mass exceeding \(m-3L\), by (2). In the canonical band \(m/N\in[5/4,7/4]\), across all \(m,L\) and any common bounded cutoff average the upper endpoint for \(k\ge3\) is \(1.3825N+O(1)\), and \(k=2\) reaches \(1.505N+O(1)\). Hence on the part strictly above the former endpoint every nonzero harmonic is exclusively the nonnegative \(k=2\) quadratic. For weights with positive mass there it is nonempty for large \(N\), with exact positive coefficients \(W_{2,r}/N^2\) on each ordered distinct-label harmonic \((\lambda_i/\lambda_j)^r\). This rules out universal all-k spectral cancellation, even after regrouping repeated eigenlabels, but is not a size lower bound at the actual eigenvalues.

## 2. Full physical zero harmonic, exactly signed in the canonical band

The coefficient of \(\prod_a\lambda_a^0\) equals the independent uniform-phase angular projection (not Haar CUE), and (2) becomes
\[
 B^0_{k,M,N}=(k-1)![z^k\varsigma^M]\int_0^1 e^z G_0(z/N,\varsigma,t)^N\,dt .
 \tag{4}
\]
This is the full constant harmonic; it includes nonzero individual cycle frequencies that cancel when several cycles share one physical label. It is not the same as setting each sewn-cycle Fourier index to zero.

To take the fixed-window limit, \(Z_\ell\) is rational with pole order at most \(\ell-1\) at \(\varsigma=1\) and leading coefficient \(C_\ell=\binom{2\ell-2}{\ell-1}\) by (1). \(Z_1=1\), so the linear term in \(N\log G_0\) is exactly \(-z\) and cancels. In degree \(\ell\ge2\) the leading pole of \([a^\ell]\log G_0\) is the corresponding coefficient of \(G_0-1\), namely \((-1)^\ell(1-t)^{\ell-1} C_\ell (1-\varsigma)^{1-\ell}\). Each product of at least two terms from \(G_0-1\) has pole order at most \(\ell-2\), with coefficients bounded uniformly in \(t\). If c surviving factors sum to k, write \(e=k-c-1\ge0\); their normalization is \(N^{c-k}\), and \([\varsigma^M](1-\varsigma)^{-(k-c)}=M^e/e!+O(M^{e-1})\) for \(e>0\), exactly 1 for \(e=0\). Every lost pole costs \(O(N^{-2})\) in the coefficient uniformly on this window, where \(M/N=(1-.07k)m/N+O(1/N)>0\). The factor \(\int_0^1(1-t)^{k-c}\,dt=1/(e+2)\). Finally
\[
 \sum_{\ell\ge2} C_\ell u^\ell=u((1-4u)^{-1/2}-1)=:J(u).
\]
Consequently the weighted all-k constant harmonic converges to \(\int f(s)\Psi(s)\,ds\) with
\[
 \Psi(s)=\sum_{k=2}^{14}\ \sum_{c=1}^{\lfloor k/2\rfloor}
 \frac{(-1)^k(k-1)! (1-.07k)^e}{c! e!(e+2)}[u^k]J(u)^c\,s^e,\qquad e=k-c-1.
 \tag{5}
\]
The sum and clock are original; averaging threshold offsets is unnecessary for (5). For \(f=s^2 w(s)\), \(w(s)=16(1-4|s-3/2|)^2_+\), exact arithmetic gives
\[
 \int f\Psi
 =-\frac{2828362355715157829954577647813323}{118082764800000000000000000000000}
 =-23.95237239325851\ldots .
 \tag{6}
\]
Equation (6) is the universal constant coefficient of a spectrum-dependent shell as a symmetric Laurent polynomial, not the shell at the native spectrum. For reproducible arithmetic use the closed moments
\[
 \int w(s)s^n\,ds
 =64\sum_{\substack{0\le j\le n\\j\ {\rm even}}}
 \frac{\binom nj(3/2)^{n-j}}{4^{j+1}(j+1)(j+2)(j+3)} .
 \tag{7}
\]
Using (7) gives the same rational as separate exact integration of each piece of the squared tent.

Independent finite exact verification: 126 cases \(N=2,3,4\), \(k=1,\ldots,6\), \(M=0,\ldots,6\) compared (4) with direct enumeration of all \(k\)-cycle \(\beta\), the cycles of \(\beta^{-1}(1\,\cdots\,k)\), and all physical eigenlabel assignments. On each label independently multiplied the elementary two-variable series \(P\) (and \(P-1\) for a singleton) and retained equal powers for zero phase frequency. Both methods agree in exact rational arithmetic. Example \(N=3,k=2\) coefficients are 0 at \(M=0\) and \(1/3\) at every tested \(M>0\); \(N=3,k=3\) gives \(-1/27,-2/9,-2/3,-10/9,-14/9,-2,-22/9\) at \(M=0,\ldots,6\).

## 3. Comparison with sewn-cycle quantities and the two-cycle Haar benchmark

The coefficient multiplying the normalized \(\ell\)-cycle trace in the logarithm is
\[
 a_\ell(t)=\frac{(-1)^\ell(1-t)^\ell-t^\ell}{\ell}.
\]
At cycle count c the Borel coefficient is its cth log power divided by \(c!\). Setting every individual cycle frequency to zero replaces all higher cycle traces by \(Z_\ell\), and the singleton by \(Z_1-1=0\). The weighted Riemann profile of this strictly selected sector is therefore
\[
 \Phi(s)=\sum_{k=2}^{14}\sum_{c=1}^{\lfloor k/2\rfloor}\frac{(k-1)!(1-.07k)^e}{c!e!}
       \sum_{\substack{\ell_i\ge2\\\ell_1+\cdots+\ell_c=k}}
       \left[\int_0^1\prod_i a_{\ell_i}(t)dt\right]\prod_i C_{\ell_i}\ s^e,\quad e=k-c-1 .
\]
Under \(t\mapsto1-t\), the product picks \((-1)^{k-c}\). If \(k-c\) is even, the number of even \(\ell_i\) is even, and the product has sign \((-1)^k\) on both half-intervals. Consequently only odd powers \(e=1,3,5,7,9,11\) appear. For those six powers respectively the exact coefficients are
\[
 -43/50,\quad -524957/750000,\quad -12923448079/25000000000,\quad
 -1921416149493/6250000000000,\quad -1083748274484989/30000000000000000,\quad
 -699389241889911/625000000000000000000 .
\]
Their canonical integral is \(-3611070839405221355120246931092383/39360921600000000000000000000000=-91.74253784253926\ldots\). Thus allowing nonzero individual cycles with zero total phase charge on coincident physical labels changes the limiting harmonic by an order-one amount. For exactly one sewn cycle the uncharged coefficient is identically zero at even k and at \(k=1\); for odd \(k\ge3\) it is
\[
 -\frac{2(k-1)!}{k(k+1)}N^{1-k}[\varsigma^M]Z_k(\varsigma)
\]
with exact canonical limit summed over k equal to \(-195359893817941587562211892356593/275251200000000000000000000000=-709.7512883429448\ldots\).

For exactly two sewn cycles, only even k appear. Set \(\ell+b=k\). The integrated two-cycle log factor is
\[
 I_{\ell,b}=\int_0^1a_\ell(t)a_b(t)\,dt
 =\frac{1}{\ell b}\left(\frac{1+(-1)^k}{k+1}
                   -(({-1})^\ell+({-1})^b)\frac{\ell!b!}{(k+1)!}\right)\ge0
\]
when k is even. The \(r,-r\) terms force \(|q_r|^2\), and (1) yields positive clock coefficients at each fixed \(M\), including the singleton-zero subtraction \(D_{1,0}-1=0\). In the interior \(0<r<M\), put \(J=M-r\ge1\). The exact radial coefficient from the two powers is
\[
 [\varsigma^J]D_{\ell,r}D_{b,r}
 =\sum_{h=0}^{\ell-1}\sum_{d=0}^{b-1}
      C_{\ell,h}(r)C_{b,d}(r)\,\mathbf1_{J\ge h+d\ge1}\binom{J-1}{h+d-1},
\quad C_{\ell,h}(r)=\binom{r+\ell-1}{\ell-1-h}\binom{\ell+h-1}h .
\]
At \(r=M\), only \(h=d=0\) remains; for even k the boundary leading coefficient, multiplying \(|q_M|^2\), is \(\beta_k(M/N)^{k-2}\), \(\beta_k=(2^{k+1}-2)/(k(k+1))\), since \(\sum_{\ell+b=k}a_\ell a_b/((\ell-1)!(b-1)!)=[u^k](e^{-(1-t)u}-e^{tu})^2\). This positive two-sewn-cycle coefficient is different from the signed physical pair coefficient in §1.

For a CUE reference, \(\mathbf E|q_r|^2=\min(r,N)/N^2\) for \(r>0\), while \(q_0=1\), so at \(M/N=u=(1-.07k)s+O(1/N)\) its continuum interior is \((k-1)!\sum_{\ell+b=k} I_{\ell,b}\) times the sum over \(h+d\ge1\) of
\[
 \frac{\binom{\ell+h-1}{h}\binom{b+d-1}{d}}
 {(\ell-1-h)!(b-1-d)!(h+d-1)!}
 \int_0^u v^{k-2-h-d}(u-v)^{h+d-1}\min(v,1)\,dv .
\]
The radial boundary adds \(\beta_k u^{k-2}\min(u,1)\), and the \(r=0\) component equals the c=2 part of \(\Phi\). These follow by polynomial binomial asymptotics directly inside the Riemann sums; fixed finite endpoint offsets cost \(o(1)\). Hence exact original-band reference at c=2, all k even, equals
\[
 \frac{27381743899773272054625050396072346760153988634671}
 {17466212353992450048000000000000000000000000000}
 =1567.69786973959\ldots .
\]
The contributions are 1092.91354692323 from \(r=0\), 28.8319888506052 from \(|r|=M\), and 445.952333965755 from the interior. All are positive; for k=2, \(.86s>1\) throughout, giving exactly \(\int f=361/60\). Replacing \(\min(v,1)\) by 1, corresponding to independent uniform eigenphases, gives c=2 constant projection \(78435923635618228172237748875348573797/26568622080000000000000000000000000=2952.20141260778\ldots\). Thus actual cancellations with c at least 3 are indispensable even before considering the native off-constant spectrum. No estimate for any actual-map signed c at least 3 total is claimed.

For exact arithmetic split the beta integral if u>1:
\[
 \int_0^u v^A (u-v)^B\min(v,1)\,dv =
 \frac{(A+1)!B!}{(A+B+2)!}u^{A+B+2}
 -\mathbf 1_{u>1}\sum_{j=0}^B(-1)^j\binom Bj u^{B-j}
       \left(\frac{u^{A+j+2}-1}{A+j+2}
            -\frac{u^{A+j+1}-1}{A+j+1}\right).
\]
Then each clock contribution times f is polynomial on the subintervals cut by \(3/2\) and \(1/(1-.07k)\); integrate with rational arithmetic. No external source is needed for the uncharged algebra; if publishing the reference, use the standard exact Haar-unitary trace second moment already cited in the project's CUE reference.


## 4. All-k physical two-label continuum filter

This section groups **all sewn cycle counts** and every collision of repeated spectral labels, then selects precisely the physical harmonics having two distinct labels with nonzero charges. It is not the sewn c=2 portion of §3. Let \(\alpha_k=1-7k/100\), \(v=r/N>0\), \(u=M/N\), and \(J_{\mathrm{clock}}=M-r\). Define the nonnegative integer \(d\) wherever it is a summation index below, distinct from \(J_{\mathrm{clock}}\). Put
\[
 b_{a,h}=\frac{\binom{a+h-1}{h}}{(a-1-h)!},\qquad
 \Theta_k(v)=(-1)^k2^{k-2}v^{k-2}.
\]
Using \(J(X)=X((1-4X)^{-1/2}-1)\) as in §2, define, for \(0\le v\le u\),
\[
 \begin{split}
 \mathcal I_k(u,v)={}&(-1)^k(k-1)!
 \sum_{\substack{a,b\ge1,\ L'=k-a-b\ge0\\c\ge0}}
 \frac{[X^{L'}]J(X)^c}{c!(k-c-1)}
 \sum_{\substack{0\le h<a,\ 0\le d<b\\H=h+d+L'-c\ge1}}
 \frac{b_{a,h}\,b_{b,d}}{(H-1)!}
           v^{a+b-2-h-d}(u-v)^{H-1}.
 \end{split}
 \tag{8}
\]
As usual \([X^0]J(X)^0=1\); terms with zero extracted coefficient are omitted. Each term in \((-1)^k\mathcal I_k\) is nonnegative. Then uniformly on the fixed clock range, including small \(r\),
\[
 \mathfrak K_{k,M,N}(r,-r)=
 \begin{cases}
 0,&r>M,\\
 N^{-2}\Theta_k(v)+O_k(N^{-3}),&r=M,\\
 N^{-3}\mathcal I_k(u,v)+O_k(N^{-4}),&1\le r<M.
 \end{cases}
 \tag{9}
\]
Proof: use in (2) \(a,b\) powers of \(z/N\) on the two charged labels. For \(\ell\ge2\) a term of degree \(\ell\) in \(\log G_0\) is polynomial in \(w=\varsigma/(1-\varsigma)\) of highest degree \(\ell-1\), with coefficient \((-1)^\ell(1-t)^{\ell-1}\binom{2\ell-2}{\ell-1}\) as in §2. The completed neutral-label exponential is
\[
 e^zG_0(z/N,\varsigma,t)^{N-2}
  =\exp\left(2z/N+
       \sum_{\ell\ge2}(N-2)(z/N)^\ell [a^\ell]\log G_0(a,\varsigma,t)\right).
\]
Choose c neutral groups of total degree \(L'\), using their highest \(w\)-powers. Their leading coefficient after normalization is \(N^{c-L'}(-1)^{L'}(1-t)^{L'-c}[X^{L'}]J(X)^c/c!\). On the two charged factors use (1) at \(h,d\). Their coefficients are \(b_{a,h}r^{a-1-h}+O_k((1+r)^{a-2-h})\) and its \(b,d\) analogue; when the degree is zero they are exact. Combine those choices into \(w^H\), whose \([\varsigma^{J_{\mathrm{clock}}}]\) coefficient for \(J_{\mathrm{clock}}\ge1\) is \(\binom{J_{\mathrm{clock}}-1}{H-1}\) for \(H\ge1\), and zero for \(H=0\). Replace the binomial by \(J_{\mathrm{clock}}^{H-1}/(H-1)!\) with an error lower by one power of \(N\) uniformly, with no error when \(H=1\). These leading powers give \(N^{-3}\) and the displayed expression. Lower \(w\)-powers, lower \(r\)-degrees, the \(2z/N\) terms, and replacing \(N-2\) by \(N\) are uniformly one order smaller. This argument uses a finite expansion of degree \(k\) and remains valid at \(J_{\mathrm{clock}}=1\) as well as a macroscopic distance from the endpoint. The exact terminal leading coefficient was obtained in §1: only \(h=d=L'=0\) survives at order \(N^{-2}\).

Use the same bounded clock averaging as in the repository's exact cutoff smoothing lemma, so that \(W_{k,r}=\alpha_k^{-1}f(r/(N\alpha_k))+O(N^{-1})\) uniformly. Only the terminal piece needs this smoothing for the pointwise-in-r coefficient. The clock-summed kernel is
\[
 \mathcal K(v)=\sum_{k=2}^{14}\left[
    \alpha_k^{-1} f(v/\alpha_k)\Theta_k(v)
   + \int_{\{s\ge v/\alpha_k\}} f(s)\,\mathcal I_k(\alpha_k s,v)\,ds\right] .
 \tag{10}
\]
Indeed use (9) separately at \(M=r\) (bounded number of clock preimages per allowed shift) and at \(M>r\). For the latter, replace \(M/N\) by \(\alpha_k m/N\) in a uniformly bounded polynomial, then take the Riemann sum. The cutoff changes its lower endpoint by only \(O(1)\) clocks, uniformly over r. Therefore the exact physical-pair portion of the canonical smoothed shell is
\[
 \sum_{1\le r\le 1.505N+O(1)}\big(|q_r|^2-1/N\big)
              \left(\mathcal K(r/N)+O(N^{-1})\right).
 \tag{11}
\]
No summation of high k beyond 14 is used.

For the literal map fixed nonzero clock traces tend to zero, so its empirical phase laws \(\mu_N\) converge weakly to uniform. This alone gives \(N^{-1}\sum_{r\le 2N}|q_r|^2=o(1)\): bound the sum by the positive Fejer weighted sum at length at least \(4N\); after division by \(N\) it is bounded by a constant times \((\mu_N\otimes\mu_N)\{|\theta-\phi|_{\mathbb T}\le\delta\}\) plus \(O(N^{-2}\delta^{-2})\). For fixed \(\delta>0\) the measure converges to the uniform value, and then \(\delta\downarrow0\). Thus the error in (11) is \(o(1)\) for the actual fixed map, without microscopic uniform integrability. This evaluates the filter, not its native spectral sum.

Equivalently extend \(\mathcal K_e(v)=\mathcal K(|v|)\), and let \(\widehat{\mathcal K}_e(\xi)=\int\mathcal K_e(v)e^{-2\pi i v\xi}\,dv\). The extension is continuous compactly supported, piecewise polynomial with distributional second derivative a finite signed measure, so its Fourier transform is \(O((1+|\xi|)^{-2})\). Poisson summation in (11), followed by trimming the nonnearest periodic images using this bound, gives the two-point spectral expression
\[
 \frac{1}{2N}\sum_{a\ne b}\widehat{\mathcal K}_e\!\left(\frac{N}{2\pi}
                    [\arg\lambda_a-\arg\lambda_b]_{[-\pi,\pi]}\right)
   -\frac{\mathcal K(0)}{2}(1-1/N)+o(1).
 \tag{12}
\]
The Poisson trimming error itself is \(O(N^{-1})\); the filter replacement error is \(o(1)\) as proved above. Repeated eigenphases on distinct labels remain in the sum.

## 5. Exact sign and quantitative cancellation

For the canonical \(f(s)=16s^2(1-4|s-3/2|)^2_+\), the possible breakpoints of (10) are \(0,\frac54\alpha_k,\frac32\alpha_k,\frac74\alpha_k\) with \(2\le k\le14\). The function is continuous at the breakpoints, degree at most 16 on each interval, and zero for \(v\ge1.505\). In fact the maximal observed degree in the exact piece calculation is 15. The exact sign starts negative and alternates across precisely nine simple roots, one in each rational decimal bracket in the following table:
\[
 \begin{array}{c|c|c}
 v_{\rm lo}&v_{\rm hi}&\hbox{endpoint signs}\\ \hline
 .11928789&.11928790&-,+\\
 .31936998&.31937000&+,-\\
 .49676715&.49676717&-,+\\
 .65582302&.65582304&+,-\\
 .79360591&.79360593&-,+\\
 .92500114&.92500116&+,-\\
 1.04971967&1.04971969&-,+\\
 1.16878477&1.16878479&+,-\\
 1.28110758&1.28110760&-,+
 \end{array}
\]
The terminal region between the last root and 1.505 is positive. In particular for \(1.3825<v<1.505\) only the k=2 part exists, so positivity there can be read directly from (10). The high physical-pair contribution to the Haar benchmark has mean zero identically for \(r\ge N\), because the factor in (11) is centered at \(1/N\); this does not assert that the corresponding native high contribution vanishes.

To verify signs with rational arithmetic, collect each \(\mathcal I_k(u,v)\) as \(\sum_{A,B}c_{k,A,B} v^A (u-v)^B\) from (8). For each interval between consecutive breakpoints, select lower clock endpoint 5/4, 3/2, or \(v/\alpha_k\) as appropriate on each half of the squared tent, and expand
\[
 \int_L^U s^n v^A(\alpha_k s-v)^B\,ds
 =\sum_{j=0}^B\frac{(-1)^{B-j}\binom Bj\alpha_k^j}{n+j+1}
           v^{A+B-j}\big(U^{n+j+1}-L^{n+j+1}\big).
\]
The two halves of \(f\) are \(16s^2(4s-5)^2\) and \(16s^2(7-4s)^2\). The terminal term in (10) is assigned on the same half. For any resulting polynomial \(p(v)=\sum_{j=0}^n p_jv^j\) on \([A,B]\), set \(d_i=(B-A)^i\sum_{j\ge i}p_j\binom ji A^{j-i}\), and use the exact Bernstein coefficients \(\sum_{i\le j}d_i\binom ji/\binom ni\) for \(j=0,\ldots,n\). Their variation count is 0 for each noncrossing piece and 1 on each crossing piece, by direct rational application of these formulas. For each crossing piece the rational endpoints in the table give opposite signs. The Bernstein variation bound follows immediately from the ordinary Descartes rule after substituting \(v=(A+Bt)/(1+t)\) and multiplying by \((1+t)^n\); hence opposite signs with count 1 guarantee one simple root. All nonterminal piece endpoints are nonzero. The same Bernstein bounds on the narrow brackets certify \(2224<\int_0^{1.505}|\mathcal K|<2225\); the rooted signed-piece integral lies in \(2224.451002654054\ldots\) to \(2224.451002654110\ldots\). No floating sign decisions enter these tests.

For comparison, the exact sum over k of the separate \(L^1\) norms is \(50522474918642124643788148459855293863/236165529600000000000000000000000=213928.23501470947\ldots\), since each k component of (10) has one sign. Thus grouping across all k reduces the integrated absolute kernel by a factor around 96, but does not collapse it to zero. Other exact results from the same rational polynomial integrals are
\[
 \begin{array}{c|r}
 \int_0^{1.505}\mathcal K(v)\,dv &-206.8276019237985\ldots\\
 \int_1^{1.505}\mathcal K(v)\,dv &+2.3497500143664003\ldots\\
 \int_0^1 \mathcal K(v)(v-1)\,dv & +243.077672447189\ldots .
 \end{array}
\]
The last entry is the total physical-pair contribution under CUE, after all sewn cycle counts, from the exact second moment and centering in (11). It is distinct from the total two-sewn-cycle CUE reference, \(1567.69786973959\ldots\). The three exact fractions respectively are
\[
 -\frac{48845550144231853008217907879026391}{236165529600000000000000000000000},\quad
 \frac{3361493935038670694782960307251986877}{1430575131178404443616471884160000000},\quad
 \frac{4328233280624674217737170185818718214776120922507965377242324529}{17805968096740870156450012930011955200000000000000000000000000}.
\]
The independent uniform-phase reference for the nonzero physical-pair harmonic portion is exactly zero for each \(N\), by centering, as expected.

A signed near-contact observation follows directly for the kernel in (12): \(\widehat{\mathcal K}_e(0)=2\int\mathcal K<-413.65\), and for \(|\xi|\le 0.1/(2\pi)\), \(1-\cos t\le t^2/2\) and the proven \(L^1\) bound give \(|\widehat{\mathcal K}_e(\xi)-\widehat{\mathcal K}_e(0)|\le .01(1.505)^2(2225)<50.40\). Thus \(\widehat{\mathcal K}_e(\xi)<-363\) throughout this microscopic gap radius. This is a true sign for the isolated signed gap kernel at small angles. The subtracted constant in (12), gaps outside that band, all physical harmonics supported on at least three labels, and nonbaseline tails are not bounded by it.

Further independent finite exact verification: 378 labeled pair cases \(N=2,3,4,\ k=1,\ldots,6,\ 1\le r\le M\le6\), comparing (2) against direct enumeration of pre-Borel sewings and eigenlabel assignments. On the first two labels the elementary series were multiplied in two variables, keeping per-label Fourier differences \(+r,-r\); on every other label the zero difference was used. Exact rational agreement in all cases. These replays are independent of the continuum expansion and do not test physical native microscopic limits.


## 6. Full uncharged Haar-CUE reference, no cycle or spectral-label truncation

For a fixed \(N\), averaging the entire uncharged baseline over Haar \(U(N)\) has an exact rank-one Toeplitz evaluation. This benchmark uses the same clocks, cutoff rule and \(f\) as the actual map; only its spectrum is drawn from Haar CUE. It is not the CUE benchmark \(8/3\) for the complete original observable.

Let \(c_-\) and \(c_+\) be the formal roots equal to 1 at \(z=0\) of
\[
 c^2-[1+\varsigma+a(1-\varsigma)]c+\varsigma=0,
 \qquad a=-tz/N,\quad a=(1-t)z/N,
\]
respectively. Multiplying by the two resolvent denominators verifies
\[
 \det(I+aP)=c(a)^N\prod_{j=1}^N
 \frac{(1-x\lambda_j/c(a))(1-y\lambda_j^{-1}/c(a))}
      {(1-x\lambda_j)(1-y\lambda_j^{-1})}.
\]
Weyl integration (expanding the two Vandermonde determinants and integrating each variable separately) evaluates the product-ratio expectation as the Toeplitz determinant of
\[
 \phi(\lambda)=\frac{(1-b\lambda)(1-c\lambda^{-1})}
                    {(1-d\lambda)(1-e\lambda^{-1})},
 \quad b=x/c_-,\quad c=y/c_-,\quad d=x/c_+,\quad e=y/c_+,
\]
with scalar \(e^z(c_-/c_+)^N\) outside. The letter \(c\) in \(\phi\) is a scalar rational symbol parameter distinct from \(c_-,c_+\). Write \(\phi=\phi_+\phi_-\) for its analytic and antianalytic factors. With row and column indices \(0,\ldots,N-1\), ordinary coefficient convolution gives
\[
 T_N(\phi)=T_N(\phi_+)T_N(\phi_-)
          +\frac{(d-b)(e-c)}{1-de}(d^i e^j)_{i,j=0}^{N-1}.
\]
The only missing indices in the finite triangular product have negative intermediate index; summing their geometric coefficients proves the rank-one term. The triangular matrices have diagonal one, and their inverses send the correction column and row to \((b^i)\) and \((c^j)\) respectively; this follows by multiplying their one-variable generating functions. The determinant lemma gives the exact closed result
\[
 \mathbf E_{\rm CUE}\big[e^z R_P\big]
  =e^z(c_-/c_+)^N
   \left[1+\frac{\varsigma(c_+^{-1}-c_-^{-1})^2}
                   {(1-\varsigma/c_+^2)(1-\varsigma/c_-^2)}
                  \left(1-(\varsigma/c_-^2)^N\right)\right].
 \tag{13}
\]
Here \(R_P=\det(I-tzP/N)/\det(I+(1-t)zP/N)\). The coefficient identity follows formally, for instance working first on \(|x|,|y|<1\) near \(z=0\). A separate exact rational finite check of the rank-one formula covered 108 Toeplitz determinants: 12 rational members of \((b,c,d,e)\) with moduli below one, sizes 1 through 9, direct Fourier coefficient convolution and ordinary exact Gaussian elimination vs the closed rank-one expression. This does not rely on finite approximations to \(U(N)\).

For fixed \(k,m,L\), extract coefficient \((k-1)![z^k\varsigma^M]\int_0^1\) of (13). A rigorous finite-pole calculation converts this into the fixed-window limit. Set \(h=1-\varsigma\), \(\delta=c(a)-1\). Then \(\delta=a(1+\delta)/(1+\delta/h)\), and induction shows each degree-\(j\) coefficient of \(c(a)-1\), \(\log c(a)\), and \(c(a)^{-1}-1\) is polynomial in \(h^{-1}\) of degree at most \(j-1\). The coefficients of \((1-\varsigma/c(a)^2)^{-1}\) at degree \(j\) have pole order at most \(j+1\), by geometric expansion starting at \(h^{-1}\). The rational correction
\[
 A_N=\frac{\varsigma(c_+^{-1}-c_-^{-1})^2}
              {(1-\varsigma/c_+^2)(1-\varsigma/c_-^2)}
\]
starts at degree 2 in \(z\); since each of the two differences has zero constant term, its degree-\(j\) coefficient has pole order at most \(j\), with normalization \(N^{-j}\). Finite fixed-degree expansion of \(e^z(c_-/c_+)^N(1+A_N)\) and \(e^z(c_-c_+)^{-N}A_N\) thus gives sums of terms \(N^{-p}h^{-j}\), with \(p\ge j\), and possible powers with \(j\le0\) giving polynomial terms. No signed Tauberian inference is needed.

Within the finite coefficient expansion, the leading terms \(p=j\) are read off by substituting \(h=w/N\) and keeping the limit formal in \(z\). Under \(a=s/N\), \(N(c-1)\) tends coefficientwise to
\[
 d(s,w)=\frac{\sqrt{w^2+4ws}-w}{2}
       =\sum_{n\ge1}(-1)^{n-1}\frac{1}{n}\binom{2n-2}{n-1}s^n w^{1-n}.
\]
Write \(d_-=d(-tz,w)\), \(d_+=d((1-t)z,w)\), and
\[
 A=\frac{(d_--d_+)^2}{(w+2d_-)(w+2d_+)},\qquad
 E_0=e^{z+d_--d_+}(1+A),\qquad E_1=e^{z-d_--d_+}A .
\]
Then the first term of (13) has leading finite-pole coefficients from \(E_0\); the subtracted term is a literal factor \(\varsigma^N\) multiplied by a finite-pole series with leading coefficients from \(E_1\). At \(k>0\), \([z^k]E_0\) has no \(w^0\) term because the linear-in-\(z\) part of \(z+d_--d_+\) is zero. In \(E_1\) every term contains at least \(w^{-2}\), so there is no delta or jump at the shifted endpoint \(M=N\). Polynomial terms with \(j\le0\) in the exact finite series do not affect the unshifted \(M\asymp N\); in the shifted term their coefficients are at most \(O(N^{-2})\) because \(A_N\) starts in degree 2 and its polynomial parts retain \(N^{-j'}\) for the actual \(z\)-degree \(j'\ge2\).

More explicitly,
\[
 [\varsigma^\ell]\,N^{-j}(1-\varsigma)^{-j}
     =\frac{1}{N}\frac{(\ell/N)^{j-1}}{(j-1)!}+O_k(N^{-2}),\quad j\ge1,
\]
for integer \(\ell\ge0\), \(\ell\le2N\); for \(j=1\) it is exact. The coefficient is zero for \(\ell<0\), and \(p>j\) gives \(O_k(N^{-2})\) even at the boundary. All remainders are uniform in \(t\), and then in any bounded cutoff displacement. Therefore replace every \(w^{-j}\) in \((k-1)![z^k]\int E_0\,dt\) by \(u^{j-1}/(j-1)!\), where \(u=M/N\), and every \(w^{-j}\) in \((k-1)![z^k]\int E_1\,dt\) by \({\bf1}_{u\ge1}(u-1)^{j-1}/(j-1)!\), subtracting this latter profile. The exact coefficient is \(1/N\) times the resulting profile, plus \(O_k(N^{-2})\), before weighting in the original \(m\)-clock. A final Riemann sum uses \(u=\alpha_k s+O(N^{-1})\), so the canonical result is the integral against original \(f(s)\). This reasoning is finite algebra, not a transfer based only on Abel values.

For \(f(s)=16s^2(1-4|s-3/2|)^2_+\), the exact full CUE reference is
\[
 \boxed{\frac{64861411769194524838823063230623660333556329277047171736073}
 {19043816146246919953422473721937920000000000000000000000000}
 =3.4059041145478166\ldots .}
\]
Unshifted and shifted integrals respectively are \(10.74457965016952\ldots\) and \(7.338675535621704\ldots\). The shift occurs only at \(k\le6\). The \(k=2\) term is exactly \(361/60\), agreeing with the direct \(|q_M|^2\) second moment throughout the window. The split in §3 gives CUE c=1 plus c=2 about \(857.94658139665\), with the c at least 3 total about \(-854.54067728210\). The physically constant and two-distinct-label harmonics together have CUE total about \(219.12530005393\); hence physical harmonics of at least three labels compensate by about \(-215.71939593938\). These large cancellations are around the exact CUE comparison only. They neither bound the actual fixed map nor dispose of nonbaseline charges or the full canonical remainder.

Arithmetic reproducibility: expand the displayed Catalan series formally through order 14, integrate the degree-at-most-14 polynomial in \(t\) by exact Lagrange integration on \(0,1/14,\ldots,1\), replace \(w^{-j}\) monomial by the clock polynomials just proved, multiply by \(f\), and split integration at \(5/4,3/2,7/4\) and \(s=1/\alpha_k\). Exact Laurent/Catalan extraction by the independent root implementation matches each k-term and the displayed rational.

## 7. Transfer of the low-cycle bounds to the literal sewn contribution

The timed all-rank charge-removal theorem established independently in [the fixed-band proof](native_all_rank_timed_cycle_removal.md) applies through three cycles. Thus the exact one-cycle limit and the nonnegative two-cycle filter of §3 transfer, up to o(1), to the actual sewn dictionary-avoidance correction for the original map after exact bounded cutoff averaging. In particular the unweighted zero-frequency quadratic part alone tends to 1092.913546923230…, while the signed one-cycle limit is −709.7512883429449…. Their sum gives

\\[
 \\liminf_N (\\mathcal S_{c=1}^{\\rm full}+\\mathcal S_{c=2}^{\\rm full})>383.1622.
\\]

The signs are those of the dictionary-avoidance correction (−1)^k, not the true Boolean marked union whose sign is the opposite. Neither this bound nor the full CUE comparator is a bound for the full marked union or the physical variance, since higher-cycle and complementary contributions are not controlled. The two-cycle CUE expectation is independently obtained by summing the nonnegative fixed finite filter against E|q_r|²=min(|r|,N)/N² for r≠0, with q_0=1; the terminal harmonic r=M has a separate atom and the r=0 term is counted once. The exact rational replay verifies the universal one-plus-two-cycle bound, the CUE low-cycle reference, and the full CUE value using separate arithmetic.
