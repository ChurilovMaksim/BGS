# Terminally twisted paired returns and complete common-prefix removal

**BGS-TRACE-988 (scoped, native).** Everything applied below to \(U_N\) uses the original zero-boundary \(41\)-power family at the fixed pin. The result controls a signed marked sector and gives removal of every paired contact from a translated-edge covariance, without bounding the compressed covariance or the full form-factor limit.

## 1. Native setup and main estimate

Let \(N=41^n\), \(U=U_N\) at \(\tau=10^{-80}\), \(B=U^5\), and
\[
 V=B\otimes B\otimes\bar B\otimes\bar B .
\]
Use the exact kick eigenbasis in a sufficiently narrow fixed regular energy band. Let \(Q\) be the orthogonal coordinate projection onto either pairing of its two positive with its two conjugate labels, counted once, and \(P=I-Q\). At a short transition in \(Q\times Q\) mark a displacement at most \(K\) of the first positive kick index, in either pairing channel. Its genuine matrix-entry mask is denoted by \(S=QSQ\). Let \(D_w=P+wQ\). The established native fixed-five estimates used here are
\[
 \|S\|\le C(K+1)/N,\qquad
 \|S\|_{\rm HS}^2\le C(K+1)/N,\qquad
 \|S\|_1\le \sigma\sqrt{N(K+1)} ,
\]
where \(\sigma\le C[(K/N)^{1/4}+(\log(2K)/\sqrt K)^{2/3}]\) for \(K\to\infty\), \(K=o(N)\). In particular the nuclear-norm bound includes the single-positive-near switched channels, not just unchanged pairings. These are inputs from the native short-five and anisotropic pairing proofs, not estimates of long excursions.

For an arbitrary terminal matrix \(G\), a designated clock \(h\) in a fixed positive Heisenberg band, and \(1\le R\le h\), set
\[
 Z_G=N^{-4}\sum_{r=1}^R[w^r]\operatorname{Tr}\left\{
       G\big[(VD_w)^h-((V-S)D_w)^h\big]\right\},
 \qquad
 \Lambda=R(K+1)/N .
\]
This is the signed once-counted contribution of histories in the \(h\) ordinary blocks with at least one mark and at most \(R\) actual visits to \(Q\) in those blocks; the terminal edge \(G\) is not itself marked. Then, uniformly in the designated clock and terminal matrix,
\[
 |Z_G|\le C\|G\|N^{-2}\left[
    \sigma\sqrt{\Lambda}
   +\frac{\{\Lambda\log(2R)+\sigma\sqrt{\Lambda}\}e^{C\Lambda}}{N}
 \right].                                                     \tag{1}
\]
In particular the marked contribution is \(o(N^{-2})\) when
\(\sigma\sqrt\Lambda\to0\) and \(\Lambda\log(2R)e^{C\Lambda}/N\to0\).
For example these hold for \(K\asymp(\log N)^2\) and \(R\le cN/\log N\) with a sufficiently small fixed \(c\). Formula (1) is a per-clock-pair estimate, not the raw sum over an \(O(N)\)-clock band.

## 2. Untwisted Hardy estimate for a unitary with fixed \(Q\)-supported subtraction

Write a unitary \(X\) in \(Q\oplus P\) blocks as \((A,B_1;C_1,D)\), and let
\[
  F(z)=zA+z^2B_1(I-zD)^{-1}C_1 .
\]
This is the first-return series, with \(F(0)=0\), \(\|F(z)\|\le |z|\) in the disk, and unitary boundary values a.e. Indeed if \(y=zC_1x+zDy\), then \((F(z)x,y)=zX(x,y)\); norm equality gives the bound in the disk and unitarity at each nonsingular boundary point. Subtracting fixed \(QSQ\) changes just \(F\) to \(F-zS\).

For the difference of the two untwisted powers with right visit weight \(D_w\), exact root counting (or the Schur/logarithm identity) gives \(h/N^4\) times the coefficient \([z^h]\) of
\[
 \sum_{r=1}^R \frac1r\operatorname{Tr}\{F^r-(F-zS)^r\}.
\]
There are \(r\) possible \(Q\)-roots among \(h\) roots, counted with multiplicity even for periodic words. This identity is formal and therefore also holds if \(S\) is not an entry mask of \(X\).

The linear term is \(z\operatorname{Tr}(S\sum_{j=0}^{R-1}F^j)\) and has Hardy \(H^2\) norm at most \(\sqrt R\|S\|_1\). Indeed for each singular component \(s|v\rangle\langle u|\) its trace is \(s\langle u,F^jv\rangle\); \(F^jv\) are pairwise orthogonal in vector \(H^2\), because the analytic inner \(F\) has all nonzero operator Fourier moments equal to zero.

For \(\ell\ge2\) marked factors the exact cyclic expansion is
\[
 \frac{(-1)^{\ell+1} z^\ell}{\ell}
  \sum_{\substack{s_1,\ldots,s_\ell\ge0\\\sum s_\nu\le R-\ell}}
    \operatorname{Tr}(S F^{s_1}\cdots S F^{s_\ell}).
\]
The factor \(1/\ell\) follows by choosing a distinguished marked position and rotating it to the front; together with the original \(1/r\), this counts every ordered gap tuple once with the displayed factor. Fix \(s_2,\ldots,s_\ell\) and sum over \(s_1\): this gives the Dirichlet polynomial \(\mathcal D_M(F)=\sum_{j=0}^M F^j\) for the corresponding \(M\ge0\). On the boundary \(F\) is unitary, so polar splitting of \(\mathcal D_M(F)\), Hilbert--Schmidt Cauchy--Schwarz on the adjacent two \(S\)'s, and trace duality give
\[
 \left|\operatorname{Tr}\{S\mathcal D_M(F) S F^{s_2}\cdots S F^{s_\ell}\}\right|
 \le \frac{\|S\|^{\ell-2}}{2}
   \operatorname{Tr}\{(S^*S+SS^*)\,|\mathcal D_M(F)|\}.
\]
For a continuous circle function \(g\), \(\int g(F)=I_Q\int g\) with normalized angular measure, first by the vanishing nonzero moments and then by uniform trigonometric approximation. Thus the integrated absolute value is bounded by \(C\|S\|^{\ell-2}\|S\|_{\rm HS}^2\log(2R)\), using the scalar Dirichlet \(L^1\) bound. There are \(\binom{R-1}{\ell-1}\) remaining gap tuples. Summing \(\ell\ge2\) gives the full nonlinear \(H^1\) bound
\[
               C R\log(2R)\|S\|_{\rm HS}^2 e^{R\|S\|}.             \tag{2}
\]
A single Taylor coefficient is bounded by its Hardy norm. This proves the untwisted version of (1) without the root correction, for every unitary \(X\) with the same \(Q,S\).

## 3. Terminal insertion and exposed-root correction

First take \(H=H^*\) and \(X_\eta=e^{i\eta H}V\). Apply section 2 uniformly for real \(\eta\) to
\[
 f(\eta)=N^{-4}\sum_{r=1}^R[w^r]\operatorname{Tr}\left\{
    (X_\eta D_w)^h-[(X_\eta-S)D_w]^h\right\}.
\]
The fixed \(S\) need not be an entry mask of \(X_\eta\); the algebra and norm bounds from section 2 are unchanged. The finite exponential polynomial \(f\) has real frequencies of magnitude at most \(h\|H\|\), so Bernstein's inequality gives \(|f'(0)|/h\le C\|H\|\sup_{\mathbb R}|f|\). For completeness this follows by approximating the eigenvalues of \(H\) by rationals of common denominator, using the ordinary trigonometric polynomial Bernstein bound after rescaling, and passing to the limit. The uniform real-axis bound holds for every approximant because it uses only unitarity of \(X_\eta\).

Cyclic differentiation gives \(f'(0)/(ih)=Z_H\) minus an exposed-root term:
\[
 N^{-4}\sum_{r=1}^R[w^r]\operatorname{Tr}
       [H S D_w\{(V-S)D_w\}^{h-1}].
\]
The minus sign comes from differentiating the perturbed \(V\), not the fixed subtraction \(S\). Cyclic \(h/r\) root counting by itself would be invalid for a general terminal edge. In the block notation of section 2 for \(V\), the right visit weight gives
\[
 Q(I-z(V-S)D_w)^{-1}H Q
   =[I-w(F-zS)]^{-1}E_H(z),\qquad
 E_H(z)=QHQ+zB_1(I-zD)^{-1}PHQ .
\]
For every \(v\in Q\), \(\|E_Hv\|_{H^2}\le\|Hv\|\). Indeed the constant coefficient and positive-frequency terms are orthogonal, and
\(\sum_{j\ge0}\|B_1D^jy\|^2\le\|y\|^2\) by unitary leakage and telescoping. Since \(SD_w=wS\), the root term is \(N^{-4}[z^{h-1}]\) of
\(\sum_{j=0}^{R-1}\operatorname{Tr}(S(F-zS)^j E_H)\).

Expand this last sum by \(q\) further marked factors; keep the first exposed \(S\) fixed. Fix all gaps but the first to sum that gap to a Dirichlet factor. For a singular component \(s|v\rangle\langle u|\) of the root \(S\), the resulting trace has scalar form
\[
 s\langle \mathcal D_M(F)^*u,\,
     S F^{s_1}\cdots S F^{s_q} E_H v\rangle .
\]
On the boundary \(\|\mathcal D_M(F)^*u\|_{L^2}=\sqrt{M+1}\) by orthogonality of the adjoint powers. The other vector has \(L^2\) norm at most \(\|S\|^q\|H\|\). Cauchy--Schwarz in the angular variable, the \(\binom{R-1}{q}\) gap tuples, and the singular values of the exposed \(S\) give the \(H^1\) bound \(C\sqrt R\,\|S\|_1\|H\|e^{R\|S\|}\). Its normalized coefficient costs at most \(C\|H\|N^{-3}\sigma\sqrt\Lambda e^{C\Lambda}\). Combining it with (2) and Bernstein proves (1) for Hermitian \(G\); the real and imaginary Hermitian components give general \(G\). For \(\Lambda\ge1\) the extra root term is dominated by the nonlinear bracket using bounded \(\sigma\); for \(\Lambda\le1\) it is negligible.

## 4. Separate untwisted broad compression lemma

Let \(X\) be any contraction, \(Q\) any orthogonal projection of rank \(q_0\), \(P=I-Q\), \(D=PXP\). For a fixed compactly supported clock shape \(\psi\) on a positive scale window with \(t\psi(t)\) Lipschitz and its a.e. derivative of bounded variation,
\[
 \left|\frac1N\sum_{h\ge1}\psi(h/N)N^{-4}
       [\operatorname{Tr}X^h-\operatorname{Tr}D^h]\right|
       \le C_\psi q_0/N^4 .                                    \tag{3}
\]
Indeed the Schur complement gives
\[
 g(z)=\log\det(I-F(z))
      =\sum_{h\ge1}\frac{z^h}{h}[\operatorname{Tr}D^h-\operatorname{Tr}X^h].
\]
Use the log equal to zero at zero. The colligation norm inequality for a contraction still gives \(\|F(z)\|\le|z|\); every eigenvalue of \(I-F(z)\) is in the open right half-plane. The principal logarithm therefore satisfies \(|\Im g(z)|\le \pi q_0/2\). Its positive Fourier coefficients recover the Taylor coefficients of \(g\) with factor \(2i\). For \(a_h=h\psi(h/N)\), the discrete kernel \(\sum a_h e^{-ih\theta}\) has \(L^1=O_\psi(N)\): its sup is \(O_\psi(N^2)\), and summable second differences are \(O_\psi(1)\), giving the bound \(C_\psi |1-e^{-i\theta}|^{-2}\) off zero. Apply this kernel on radius \(\varrho<1\) and let \(\varrho\uparrow1\) in the finite selected sum. This proves (3), including sequential compressions since the first compression remains contractive.

For the literal low-band \(Q\), phase volume and the fixed kick spectral trace give \(q_0=O(\epsilon N^2)\) when the energy band has fixed height of order \(\epsilon\) above the bottom. Thus (3) removes the entire paired-visit sector in the **normalized broad untwisted** fourth average at cost \(O_\psi(\epsilon N^{-2})\), leaving the pure \(Q\)-free block. It neither bounds that block nor gives (3) for arbitrary clock-dependent terminal matrices. For the two-copy canonical band with normalization \(N^{-2}\) and no prefactor \(1/N\), the same argument gives cost \(O_\psi(q_0/N)\), hence deletion of rank \(o(N)\) there changes the band by \(o(1)\).

## 5. Mixed physical clocks and anchored covariance

In original time units put \(q_{\rm sh}=(N+1)/2\), \(e_m=|\operatorname{tr}_N U^m|^2\), \(a_m=e_m-e_{m+q_{\rm sh}}\). For two retained positive clocks \(m,m'\asymp N\), let \(h=\min(\lfloor m/5\rfloor,\lfloor m'/5\rfloor)\), \(s=m-5h\), \(s'=m'-5h\). If \(P_i\) is \(U^{q_{\rm sh}}\otimes\overline{U^{q_{\rm sh}}}\) on the \(i\)-th replica pair only, then exactly
\[
 a_m a_{m'}=N^{-4}\operatorname{Tr}(V^hG_{m,m'}),\quad
 G_{m,m'}=(U^s\otimes U^{s'}\otimes\bar U^s\otimes\bar U^{s'})
                        (I-P_1)(I-P_2),\qquad \|G_{m,m'}\|\le4 .
\]
Thus (1) controls the specified marked part uniformly without estimating unilateral or \(q_{\rm sh}\)-shifted powers. For Schwartz anchors of width \(L_{\rm edge}=N/R_{\rm edge}\ge1\) near a fixed positive Heisenberg clock \(b\), use \(S_b(u)=\sum_j\Psi((j-u)/L_{\rm edge})a_{b+j}\), \(|u|\le L_{\rm edge}\). Truncation to a small fixed macroscopic neighborhood of \(b\) has \(\ell^1\) tail \(O_M(L_{\rm edge}R_{\rm edge}^{-M})\), using \(|a_m|\le1\); the product tail is \(O_M(L_{\rm edge}^2 R_{\rm edge}^{-M})\). For polynomial \(R_{\rm edge}=N^\beta\), \(0<\beta\le1\), this is arbitrarily small. The marked contribution to the anchored mixed product, and to any bounded average of such products, is \(o(L_{\rm edge}^2/N^2)=o(R_{\rm edge}^{-2})\) under the vanishing conditions of (1), by uniformity and the two \(\ell^1\) sums. This sector is selected in the common-prefix fourfold expansion, not as the product of two independently filtered arms. The unmarked complement and the full local covariance remain open.

## Finite exact replay and limitations

The [exact replay](../../computations/verification/replay_native_twisted_paired_returns.py) uses Gaussian integers after clearing a fixed rational mock unitary's powers of 5. It checks derivative signs and terminal orientation, exposed-root Schur coefficients, cyclic marked coefficient counts, the exit energy identity, broad determinant coefficients for both unitary and sequentially compressed transfer, and mixed original-clock algebra. Normal Python and Python -OO produced byte-identical output: 15 derivative coefficients, 15 exposed coefficients (13 nonzero), 20 cyclic mark coefficients (14 nonzero), 30 exit energy checks, 10 broad coefficients, and 3 mixed-clock identities. This finite fixture verifies algebra in a small exact model, not Hardy asymptotics, native trace values, or any of the excluded sectors.

## Weighted terminal extension and complete removal in the common prefix

The following proof extends the separate untwisted comparison above. The terminal may vary between clock pairs; it is held fixed only within each reflected lag and residue class. The unguarded estimate at the end supersedes the guarded application, which is included to show the lag argument directly.

## A general discrete weighted rank bound

Let \(X\) be a contraction, \(Q\) an orthogonal projection of rank \(q_0\), \(P=I-Q\), \(D=PXP\) on \(P\), \(G\) any fixed terminal. For a finite weight sequence \(w_h\), \(1\le h\le C N\), set \(W(e^{i\theta})=\sum_h w_h e^{ih\theta}\). Then
\[
 \left|\sum_h w_h\{\operatorname{Tr}(G X^h)-\operatorname{Tr}_{P}(PGP D^h)\}\right|
 \le C' q_0\|G\| [N\|W\|_{L^1}+\sum_h|w_h|].
\]
Normalized angular measure is used. Complex \(w_h\) are permitted. For \(H=H^*\), perturb \(X_s=e^{isH}X\), \(D_s=P X_s P\), and set
\(f(s)=\sum_h (w_h/h)(\operatorname{Tr}X_s^h-\operatorname{Tr}_P D_s^h)\).
For real \(s\) both matrices remain contractions. The log Schur difference has positive Taylor coefficients \((\operatorname{Tr}_P D_s^h-\operatorname{Tr}X_s^h)/h\) and imaginary part uniformly bounded by \(\pi q_0/2\) by the positive-real Schur return argument. A coefficient test with \(W\) bounds \(\sup_{s\in\mathbb R}|f(s)|\le C q_0\|W\|_{L^1}\); at radius \(\varrho<1\) use the same test and let \(\varrho\uparrow1\). This is valid for complex weights because the positive Fourier coefficients of the imaginary part are the analytic coefficients divided by \(2i\). The exponential bandwidth is at most \(CN\|H\|\); Bernstein gives \(|f'(0)|\le C' N\|H\|q_0\|W\|_{L^1}\). Exactly,
\[
 f'(0)/i=\sum_h w_h[\operatorname{Tr}(H X^h)-\operatorname{Tr}_P(PHP D^h)
          -\operatorname{Tr}_P(PHQ X P D^{h-1})].
\]
The minus sign in the exposed correction is necessary. Its trace is at most \(q_0\|H\|\) because \(PHQXP\) has rank at most \(q_0\) and contractions on either side. Hermitian decomposition proves the bound for arbitrary \(G\). In the broad normalized notation \(f=(1/N)\sum\chi(h/N)\Delta_h\), \(\chi=\psi/t\), this is exactly \(f'(0)/(iN)\) with output weight \((1/N)\psi(h/N)\); no lost \(N\) factor.

For raw weights \(w_h=\psi((h-b)/L)\) with \(b\asymp N,1\le L\le N\) and the proper positive-clock guard, \(\sum|w_h|=O(L)\), \(\|W\|_1=O(1)\). Hence the bound is \(O(Nq_0\|G\|)\), not \(O(Lq_0\|G\|)\). This is \(O(q_0)\) under \(1/N\) normalization or \(O(Nq_0/L)\) under the natural narrow \(1/L\) normalization. It costs no extra factor under a scalar modulation \(w_h e^{ih\theta_0}\), even \(\theta_0\) depending arbitrarily on \(N\), by translating the Fourier kernel. Thus a clock-dependent terminal \(G_h=\sum_j e^{ih\theta_j}G_j\) with \(\sum_j\|G_j\|\) uniformly bounded, or an operator-norm Fourier–Stieltjes integral with finite uniform variation, enjoys the same bounds; it need not vary slowly. A separate exact class \(G_h=G Y^h\) needs no spectral variation bound when unitary \(Y\) commutes with both \(X\) and \(Q\): apply the fixed-terminal estimate to \(YX\). It is not permissible to use this for native unilateral powers that need not commute with the pairing projector.

## Guarded exact edge covariance

For original clocks let \(b_1=\lfloor5N/4\rfloor\), \(q=(N+1)/2\), \(a_m=e_m-e_{m+q}\), \(e_m=|\operatorname{tr}_N U^m|^2\). Choose a fixed \(C^\infty\) function \(\eta(m/N)\) identically one in a fixed neighborhood of \(b_1/N\), compactly supported in a positive Heisenberg band. Guarded translated shape is
\(S_\eta(u)=\sum_j \Psi((j-u)/L)\eta((b_1+j)/N)a_{b_1+j}\), \(1\le L\le N\), \(|u|\le L\). Its real square is an exact double sum. For \(m=b_1+j,m'=m+d\), set \(h=\min(\lfloor m/5\rfloor,\lfloor m'/5\rfloor)\), \(s=m-5h,s'=m'-5h\), \(X=\mathcal V=(U^5)^{\otimes2}\otimes\overline{(U^5)}^{\otimes2}\). Then \(a_m a_{m'}=N^{-4}\operatorname{Tr}(G_{m,m'}X^h)\), with \(G_{m,m'}=(U^s\otimes U^{s'}\otimes\bar U^s\otimes\bar U^{s'})(I-P_1)(I-P_2)\), \(P_i\) the \(q\)-shift on replica pair \(i\). It has norm at most 4. For fixed lag \(d\) and \(m\bmod5\), \(s,s'\) are fixed even for \(d<0\), \(j\) is affine in \(h\) with slope 5, and therefore \(G_{m,m'}\) is fixed. It may have an \(O(N)\) unilateral power; the fixed-terminal bound is uniform.

The weight along that lag and residue is
\[
 w(h)=\Psi((j(h)-u)/L)\Psi((j(h)+d-u)/L)
       \eta((b_1+j(h))/N)\eta((b_1+j(h)+d)/N).
\]
Treat it as a smooth function of real \(h\). For every \(A>1\) and derivative order \(r=0,1,2\),
\[
 |w^{(r)}(h)|\le C_A L^{-r}(1+|d|/L)^{-A}(1+|(j(h)-u)/L|)^{-2}.
\]
Indeed \(1+|d|/L\le(1+|x|)(1+|x+d/L|)\) for \(x=(j(h)-u)/L\), the two factors are Schwartz, and derivatives of \(\eta\) cost \(O(N^{-1})\le O(L^{-1})\). Thus \(\sum_h|w(h)|\le C_A L(1+|d|/L)^{-A}\); two finite differences and integration of \(w''\) give \(\sum_h|\Delta^2 w(h)|\le C_A L^{-1}(1+|d|/L)^{-A}\). Summation by parts makes the Fourier sup at angle \(\theta\) at most \(C_A(1+|d|/L)^{-A}\min(L,L^{-1}|\theta|^{-2})\), so its \(L^1\) norm is \(O_A((1+|d|/L)^{-A})\). No derivative of the long terminal enters.

For each lag and residue replace \(\operatorname{Tr}(GX^h)\) with \(\operatorname{Tr}_P(PGP D^h)\), which means all \(h\) ordinary common-prefix transitions stay in \(P\); diagonal labels at the terminal endpoints are compressed, but the internal \(U\) powers inside the terminal have no path restriction. Summing the traced difference over all lag and residue classes costs \(O(Nq_0L)\), since \(\sum_d(1+|d|/L)^{-A}=O(L)\). Reinstating \(N^{-4}\) and averaging \(L^{-1}\int_{-L}^Ldu\) therefore costs
\[
             O_\Psi(q_0 L/N^3).
\]
For the actual low paired band \(q_0=O(\epsilon N^2)\), this is \(O_\Psi(\epsilon L/N)=o(L/\log N)\). Unrestricted signed visits to that region in the actual common prefix are therefore negligible at the requested edge target, without a slowly varying terminal assumption or a narrow normalized \(O(q_0)\) claim. The \(Q\)-free remainder itself has not been bounded.

For the literal unguarded covariance, simply removing the guard in the original terms costs at most \(C_A L^2(L/N)^A\) uniformly in \(u\): the \(\ell^1\) tail of each shape is \(O_A(L(L/N)^A)\) and \(|a_m|\le1\). For any fixed \(L\le N^{1-\delta}\), choose \(A\) large enough for \(o(L/\log N)\). For arbitrary \(L\) keep this explicit error or retain the guard; a fixed guard need not be harmless at \(L\asymp N\).


## Unguarded endpoint and all translated clocks, all \(1\le L\le N\)

The guard is in fact unnecessary. This extension also avoids the artificial logarithm that would result from truncating \(h\) sharply.

Write \(\epsilon=\operatorname{sgn}^+(m)\) (choose positive at zero), \(n=|m|\), and analogously \(\epsilon',n'\). Since \(e_{-k}=e_k\), the original two factors are \(e_n-e_{n+\epsilon q}\), \(e_{n'}-e_{n'+\epsilon' q}\), allowing negative terminal exponents. Group now by the *reflected* lag \(d=n'-n\), \(n\bmod 5\), and the four sign choices. As before \(h=\min(\lfloor n/5\rfloor,\lfloor n'/5\rfloor)\), the two residues after subtracting \(5h\) are fixed, and the terminal is fixed, with shift powers now \(\epsilon q,\epsilon' q\) and norm at most 4. For fixed lag/residue, \(n(h)\), \(n'(h)\) are affine of slope 5, and both are \(\ge5h\). For \(h\ge1\) neither clock is zero, so all signs are allowed; at \(h=0\) they are counted with the above disjoint rule.

Set \(B_0=b_1+u\), \(x=(\epsilon n(h)-B_0)/L\), \(y=(\epsilon'n'(h)-B_0)/L\). The weight is \(\Psi(x)\Psi(y)\), and
\[
 y-\epsilon\epsilon' x
       =[\epsilon'd+(\epsilon\epsilon'-1)B_0]/L.
\]
Write the right hand side as \(\epsilon'(d-d_0)/L\); \(d_0\) may be a real number depending on signs and \(u\). For any \(A>1\), Schwartz estimates give the same real-line derivatives as before with \((1+|d-d_0|/L)^{-A}(1+|x|)^{-2}\) in place of the previous envelope. This follows from \(1+|y-\epsilon\epsilon' x|\le(1+|x|)(1+|y|)\). The sum of that lag envelope over integer \(d\) is \(O_A(L)\) uniformly in \(d_0\) and \(u\).

Use a smooth dyadic partition of unity over \(h>0\), restricted to positive integer \(h\), with \(h\asymp T=2^k\), \(k\ge0\), and derivatives bounded by \(C_r T^{-r}\). One may take a bump supported in \([1/2,2]\) and its dyadic translates, whose translates with \(T<1\) vanish at each \(h\ge1\). On a shell the clock weight has \(\ell^1\) norm \(O(B\min(T,L))\) and second-difference \(\ell^1\) norm \(O(B/\min(T,L))\), where \(B=(1+|d-d_0|/L)^{-A}\). If \(T\le L\) use the length \(O(T)\) shell and its derivatives; if \(T\ge L\), use the width \(L\) Schwartz shape and \(T^{-1}\le L^{-1}\). The Fourier kernel \(L^1\) norm is therefore \(O(B)\) uniformly. When \(T\) is a sufficiently large multiple of \(N\), both \(n,n'\ge5h\) and \(B_0=O(N)\) imply \(|x|,|y|\gtrsim T/L\gtrsim T/N\); by keeping extra decay, all those bounds gain any required fixed power \((N/T)^A\). The discrete weighted rank lemma uses bandwidth \(O(T\|G\|)\) on that shell, so its cost is \(O(q_0 T B)\) times this extra decay on large shells. Summing dyadically costs \(O(q_0 N B)\). The \(h=0\) difference \(\operatorname{Tr}G-\operatorname{Tr}_P PGP=\operatorname{Tr}_Q QGQ\) is at most \(q_0\|G\|\), with at most one \(h=0\) clock pair per reflected lag, residue and signs. Its summed raw cost is \(O(q_0 L)\).

Summing reflected lags and finitely many remaining labels, and normalizing and integrating, now gives the exact **unguarded** bound
\[
 \left|M_{\rm av}-M_{\rm av}^{\,\mathrm{common\ prefix}\ P}\right|
       \le C_\Psi q_0 L/N^3,\qquad 1\le L\le N .
\]
The compressed term is defined by this same double sum, not as the square of a separately compressed single-arm observable; no positivity is asserted for it. All normalized series are absolutely convergent at fixed dimension by the original Schwartz weights and contractivity. This removes every occurrence of \(Q\) in the ordinary common-prefix transitions at \(O(\epsilon L/N)\) for the actual low paired band, which is \(o(L/\log N)\) without a guard, a polynomial assumption on \(L\), or a fixed lag. The pure compressed mixed covariance remains open.
