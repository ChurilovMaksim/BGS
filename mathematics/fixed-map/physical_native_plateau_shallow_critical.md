# A fixed outer shell sufficient for testing a plateau deficit

**BGS-TRACE-723.** A sufficient literal spectral target on the outer critical shell.

## S1. Only a microscopic critical shell is required

Let U be any unitary of dimension \(N\ge128\), including the **literal**
fixed-strength zero-character map. Write its eigenvalues \(e(x_j/N)\),
with turns \(e(t)=\exp(2\pi i t)\), and let \(\alpha\) run over the roots
of \(p'(\xi)\), \(p(\xi)=\det(\xi I-U)\), with multiplicity.
The shallow roots in this note are precisely those with
\(N(1-|\alpha|)<64\), including boundary roots. Define
\[
 C_b=\#\{\text{shallow }\alpha:\ \alpha/|\alpha|=e(y/N),
                              \ b\le y<b+1\},\qquad
 \chi_N=N^{-1}\sum_{b=0}^{N-1} C_b^2 .
\]
Let \(X(u)\) count all eigenpoints in the cyclic interval \([u,u+1)\),
and \(D_N=\mathbb E_u(X-1)^2\) for uniform u on the circle of length N.
Then
\[
 V_N=\sum_m16(1-4|m/N-3/2|)_+^2|\operatorname{Tr}U^m/N|^2
       \le18\pi^2D_N,\qquad
 D_N\le\frac1{200}+204\chi_N.                                    \tag{S1}
\]
In particular a subsequence with \(\chi_N\le1/21000\) forces
\(V_N\le927/350<8/3\), using \(\pi^2<10\).
This gives a sufficient quantitative target; **no such bound is
established for the physical sequence**. A macroscopic annulus
or weak critical Haar theorem does not supply this shell count.

The first inequality follows by Parseval:
\(D_N=2\sum_{m\ge1}\operatorname{sinc}^2(m/N)
|\operatorname{Tr}U^m/N|^2\), with normalized sinc. On the band,
put \(x=|t-3/2|\le1/4\). Then
\((1-4x)t\le(1-4x)(3/2+x)\le(3/2)\cos(\pi x)\)
by \(\cos(\pi x)\ge1-2x\), proving the claim.

## S2. Exact phase interpolation

Set \(Z(z)=\operatorname{Tr}(I-zU)^{-1}/N\), \(B=1-1/Z\).
Inside the disk \(\Re Z>1/2\); on the circle off its poles
\(\Re Z=1/2\), so B has unit modulus there and extends across
the poles with value 1. Its zeros in the disk are 0 and the
conjugates of the interior critical roots, counted additively:
\[
 Z(z)-1=\frac zN\sum_j\frac{\lambda_j}{1-z\lambda_j}
             =-\frac zN\,\overline{p'(\bar z)/p(\bar z)} ,
 \qquad \lambda_j=e(x_j/N).
\]
Divide B by the factors \((z-b)/(1-\bar b z)\) for these zeros b;
the remaining function is a unimodular constant by the maximum
principle in both directions. The positive phase speed in the
unfolded orientation is consequently
\[
 d(u)=-\frac1{2\pi}\frac{d}{du}\arg B(e(-u/N))
    =\frac1N\left(1+\sum_{|\alpha|<1}
                \frac{1-|\alpha|^2}{|1-\alpha e(-u/N)|^2}\right).
                                                                    \tag{S2}
\]
At a distinct point \(x_j\) of multiplicity m one has
\(d(x_j)=1/m\), since near its reciprocal eigenvalue
\(B(z)=1-(N/m)(1-z\lambda_j)+O((1-z\lambda_j)^2)\).
The points where B equals 1 are exactly these distinct nodes;
therefore d integrates to one on every consecutive distinct gap.
The boundary critical roots are exactly the multiplicity extras
\(m-1\) there: any other boundary point has \(\Re Z=1/2\), not 1.

Let g consist of the initial \(1/N\) and all non-shallow terms of d.
Let \(\sigma\) be the positive measure \((d-g)\,du\) plus the boundary
critical atoms of unit mass, so its total mass is \(\sum C_b\).
For a deep summand proportional to \(H^{-1}\), the denominator
\(H=1+r^2-2r\cos(2\pi(u-y)/N)\) satisfies
\(H''/H\le8\pi^2/[N^2(1-r)^2]\le8\pi^2/64^2\).
Consequently \(g''\ge-(8\pi^2/64^2)g\). On any interval of
length at most one with nodes at both ends, let \(M=\sup g\).
Linear interpolation and the second derivative lower bound give
\(M\le1+(\pi^2/64^2)M\), since the maximum quadratic interpolation
barrier is the curvature bound times the interval length squared
divided by eight. Thus
\[
                g\le1+\eta,\qquad
        \eta=\pi^2/(64^2-\pi^2)<1/400.                             \tag{S3}
\]

## S3. From short gaps to critical cell counts

With all cyclic gaps \(\delta_j\) including repeated zeros,
\[
 P:=\mathbb E(X-1)_+=\Pr(X=0)
       =N^{-1}\sum_j(\delta_j-1)_+
       =N^{-1}\sum_j(1-\delta_j)_+.
\]
Use \(\mathbb E X=1\) and the empty-window lengths in the gaps.
For each short positive gap of length \(\delta\), (S2)–(S3) give
\(1-\delta\le\eta\delta+\int_{\rm gap}(d-g)\,du\);
the zero gaps are charged to the boundary atoms. Hence
\(P\le\eta+N^{-1}\sum C_b\le\eta+\chi_N\).

Put \(S(u)=\sigma([u,u+1))\).
For \(X\ge3\), integrate d between the first and last distinct nodes
in that interval, adding all multiplicity extras (including endpoints).
This counts \(X-1\), also when there is just one distinct node.
By (S3), \(X-1\le1+\eta+S(u)\); thus
\(S(u)\ge(1-\eta)(X-2)\).
The integer-valued count yields
\[
 D_N=2P+\mathbb E[(X-1)_+(X-2)_+]
 \le2\eta+2\chi_N+\frac{2}{(1-\eta)^2}\mathbb E S^2.                \tag{S4}
\]

For each shallow interior root at y let \(l=N(1-r)\in(0,64)\),
\(r=|\alpha|\ge1/2\).
At unfolded distance t from y the summand in (S2) is at most
\(2l/(l^2+8t^2)\), by \(\sin(\pi t/N)\ge2t/N\) for \(t\le N/2\).
Its integral over the full circle is one.
For \(i=\lfloor u\rfloor\) and bin b of cyclic distance j from i,
the mass contributed to \(S(u)\) by a single such root or boundary atom
is bounded by \(K_j\), where
\[
 K_j=1\quad(j\le2),\qquad
 K_j=\min\{1/(\sqrt8(j-2)),\,16/(j-2)^2\}\quad(j\ge3).
\]
Indeed all distances from the unit interval to that bin are at least
\(j-2\). The cyclic kernel has absolute sum at most
\[
  5+\frac1{\sqrt2}\sum_{h=1}^{64}h^{-1}
           +32\sum_{h>64}h^{-2}
   \le 5.5+(1+\log64)/\sqrt2<10 .
\]
So \(S(u)\le(K*C)_i\), giving
\(\mathbb E S^2\le100\chi_N\) by the discrete triangle inequality
in \(\ell^2\). Inserting in (S4) gives (S1) because
\(2+200(400/399)^2<204\).
