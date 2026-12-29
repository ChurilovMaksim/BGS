# A fixed-coupling full-band dichotomy through 10^51 at bounded prime index, with opposed 51-digit witnesses

Use $\tau=10^{-80}$, the exact original odd prime-level $U_p=e^{ip\tau A_p}M_p$, the original full canonical test $\mathcal V_p=p^{-2}\sum_m w(m/p)|\operatorname{Tr}U_p^m|^2$, $w(t)=16(1-4|t-3/2|)_+^2$, and the arithmetic index $d=(p-(2/p))/r$ with $r=\operatorname{ord}_pS$. For **all** primes $1000\le p\le10^{51}$ of index $d\le1000$,
$$ d=1\quad\Longrightarrow\quad\mathcal V_p<1.10,
\qquad 2\le d\le1000\quad\Longrightarrow\quad\mathcal V_p>3.40. \tag{1}$$
In particular there are two explicit nearby $p>8\cdot10^{50}$ with opposite full physical values:
$$ \begin{split}
 p_-&=800061244000735388772679122871834904391541001774173,
      &\quad\mathcal V_{p_-}<1.10,\\
 p_+&=800927466709788760113042371813207864761352539062503,
      &\quad\mathcal V_{p_+}>15.99 .
 \end{split} \tag{2}$$
Their independent arithmetic certificates appear below. This extends the direct original-band dichotomy of the earlier prime theorem in a different regime, of bounded index rather than high-density at $10^{45}$. It also supplies a more precise sufficient quantity for the maximal branch, not merely an inference from its one-spacing void. The earlier real-time chronological theorem already supplies other bounded local witnesses at comparable or larger dimensions; this assertion is specifically the original post-Heisenberg positive scalar. It does not cover every prime of index larger than $1000$, imply infinitely many primes of small index, settle the infinite fixed-coupling limit, or certify every real number between the two displayed values.

## An explicit quadratic-short, linear-long transport cost

In the maximal inert case $d=1$, the normalized operator $M_p$ has a rotated $(p+1)$-grid missing just one site (up to an irrelevant global phase). Let an arbitrary target be matched to these sites with unfolded displacements $D_j=p\delta_j$ (signed shortest turns $\delta_j$), and put
$$H=p^{-1}\sum_j\min(|D_j|^2,|D_j|).$$
We will use
$$ \sqrt{\mathcal V_p(\mathrm{target})}\le
       \sqrt{8/p+16/p^2}+\sqrt{45400H}.                 \tag{3}$$
The truncated quadratic cost, rather than total RMS (which overcharges rare long moves) or mean transport (which overcharges ordinary short moves), is essential to these explicit constants.

For arbitrary complex site weights $a_j$ at addresses $y_j$ in turns, on each of the $p$ unit unfolded bins put $b_k=\sum_{y_j\in k}|a_j|$. A direct positive Fourier large-sieve bound is
$$ p^{-2}\sum_m w(m/p)\left|\sum_j a_j e^{2\pi i m y_j}\right|^2
       \le 88 p^{-1}\sum_k b_k^2 .                      \tag{4}$$
Indeed $w(m/p)\le22(1-|m-m_0|/p)_+$ with $m_0$ the nearest integer to $3p/2$, for $p\ge1000$. Extend to every integer. The unmodulated positive Fejér kernel is $p^{-1}|\sum_{j=0}^{p-1}e^{2\pi ijx}|^2\le p\min(1,(2p\|x\|)^{-2})$. For bin differences $0,\pm1$ use one; for cyclic separation $h\ge2$ use $[2(h-1)]^{-2}$. The row sum of this discrete envelope is at most $3+\pi^2/12<4$. Triangle for the modulated phase and discrete Young prove (4).

Split $H=H_s+H_l$ at $|D_j|=1$. During the linear transport of short labels, each unit bin contains at most four intermediate sites: the source points lie on the distinct $(p+1)$-grid in an enlarged interval of unfolded length three. Differentiate their complex Fourier vector along the path, apply Minkowski and (4) with weights $D_j$, and use $2\pi |m|/p\le7\pi/2$. This gives a difference of weighted amplitudes bounded by $(7\pi/2)\sqrt{88\cdot4 H_s}$. For the long labels the original bin cap is two, so their source vector in (4) has $p^{-1}\sum b_k^2\le2H_l$. At an arrived bin containing $q$ long labels, their total travel $D$ is at least $q$. If $q\le8$ then $q^2\le8D$. If $q\ge9$, at most $(1+q/4)(p+1)/p+1\le q/2$ source grid points lie within unfolded distance $q/8$ of that bin, so $q^2\le16D$. Thus their two endpoint amplitudes together cost at most $\sqrt{88}(\sqrt2+4)\sqrt{H_l}$. Cauchy--Schwarz between the short and long terms gives a squared combined constant $88\cdot4(7\pi/2)^2+88(\sqrt2+4)^2<45400$. The bare band costs at most $8/p+16/p^2$ since no multiple of $p+1$ occurs. This proves (3), without assumptions on the target point density.

## Literal chronological-energy certificates

Put $\alpha=p^{3/2}\tau\le0.0003163$. Use the actual chronological estimate for every interval $j\le r$ from `log_free_chronological_return_20261130.md` and the common-overlap proof in the harmonic prime-tower theorem:
$$ \|U_p^j-M_p^j\|_2^2\le A^2j/r+26AZ(j/r)^{3/2}+(11/2)Z^2(j/r)^2
 \le B j/r,\qquad B=A^2+26AZ+(11/2)Z^2<3.65\cdot10^{-7}.\tag{5}$$
At these primes all $32$ raw labels (unit norms modulo $p$) have exact orbit length $r$. Their individual first-order partial sums on any $j\le r$ are sums of orthogonal Weyls, so $A\le(6/5)\sqrt{r/p}\,\alpha<1.21\alpha$, since $r\le p+1$. The previously checked actual fourth-moment/chronological constant is at most $152\alpha^2 K(p)\sqrt{d(p)}$ with $K(p)=1+1/p$ and divisor count $d(p)=2$ (not the arithmetic index $d$); hence $Z\le216\alpha^2$. Substitution gives (5). The real-time and modulus conditions are satisfied; there is no assumption of conditional phase independence.

For the maximal inert case $r=p+1$, let $x$ be the shortest angular distance in turns in the *single* squared eigenbasis-overlap coupling. For every even $2\le J\le p+1$ the normalized Fejér inequality and (5) imply
$$ \mathbb E\min(1,Jx)^2\le\frac43\sum_{j=1}^{J-1}
       \frac{J-j}{J^2}\|U_p^j-M_p^j\|_2^2
    \le\frac29 B J/p,$$
since $\sum_{j=1}^{J-1}j(J-j)=J(J^2-1)/6$. At $J=p+1$ this bounds the capped squared microscopic distance. At $1\le y\le p/2$ take the least even $J\ge p/y$; then $J\le p+1$, $J\le2p/y$ and $Jx\ge1$ on $px\ge y$, whence $\Pr(px\ge y)\le4B/(9y)$. The exact layer-cake identity for $D=px$ is $\min(D^2,D)=\min(1,D)^2+(D-1)_+$. Thus
$$ \mathbb E\min((px)^2,px)\le B\{(2/9)(p+1)/p+
                         (4/9)\log(p/2)\}<53B .            \tag{6}$$
Birkhoff provides one permutation with $H$ no larger. Now $8/p+16/p^2<0.09^2$ and $(0.09+\sqrt{45400\cdot53\cdot3.65\cdot10^{-7}})^2<1.10$. This proves the upper branch.

In the other branch $\|U_p^r-\omega I\|_2\le\sqrt B<0.000605$. Consequently every multiple $m=kr$ obeys $|\operatorname{tr}_p U_p^{kr}|\ge1-k^2B/2$. For even $d$ use the central $k=3d/2\le1500$, of weight at least $16(1-6/p)^2$; this alone gives more than $5.4$. For odd $d\ge5$ use both integers $(3d\pm1)/2\le1500$, of weight sum at least $32(1-2/d-7/p)^2$. Even the $d=5$ weight lower bound and worst $k=1500$ give more than $3.8$. For $d=3$ these two $k$ are $4,5$, so the bound is larger than $32(1/3-7/1000)^2(1-25B/2)^2>3.40$. These nonnegative terms lower-bound the *whole actual* scalar. For $d=2$, $k=3$ gives $16(1-6/p)^2(1-9B/2)^2>15.99$ for $p\ge10^7$.

## Exact opposed examples

For $p_-$ let $q=45833214\cdot3^{90}+1$ and $p_-=2q-1$. At both $n=q,p_-$, base $a=2$ satisfies $a^{n-1}=1\pmod n$, $\gcd(a^{(n-1)/3}-1,n)=1$, $3^{90}\mid n-1$ and $3^{180}>n$. Thus the order of $a$ modulo any prime divisor of $n$ contains $3^{90}$, forcing that divisor to exceed $\sqrt n$: both are primes. Since $p_-=5\pmod8$, $(3+2\sqrt2)^q=-1$ by inert norm. The element is not $-1$, so its exact order is $2q$ and $d=1$.

For $p_+$ let $q=3693626\cdot5^{63}+1$ and $p_+=2q+1$. Base $5$ similarly certifies $q$, with the single known factor $5^{63}>\sqrt q$ of $q-1$. Base $2$ gives $2^{p_+-1}=1\pmod{p_+}$ and $\gcd(2^2-1,p_+)=1$, while the already proven prime $q$ divides $p_+-1$ and exceeds $\sqrt{p_+}$. This certifies $p_+$. Since $p_+=7\pmod8$ is split, the exact order of $3+2\sqrt2=(1+\sqrt2)^2$ divides $(p_+-1)/2=q$ and is not one. Its order is $q$, proving $d=2$. All certificates use only integer arithmetic. The observed full-band dichotomy cannot be extrapolated beyond its fixed finite range.
