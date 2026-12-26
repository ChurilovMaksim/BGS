# Relative positive translated root law for arbitrary marked interior products with endpoint logarithmic gaps

**Registry:** BGS-TRACE-1504.

## Relative translated-root law for a growing arbitrary interior positive pattern {#bgs-1504-relative-translated-relative-translated-root-law-for-a-growing-arbitrary-interior-positive-pattern}

Use the actual native map $F$ and its full translated root covering $\Xi_m(x)=F^m(x)-x=v$, $m\asymp N$, with exact inverse determinant weights. This positive conditional law concerns any prescribed positive product along the interior of a translated-closing segment; its dates do not need mutual separation. It upgrades the single-mark translated density theorem to a relative statement uniform in an arbitrarily small product mass. No phase equidistribution or signed four-distinct estimate is assumed.

#### 1. Statement {#bgs-1504-relative-translated-statement}

Let $\{a_i\}$ be any at most $m$ distinct dates in $[J,m-J]$ (integer dates), and let $h_i>0$ be $C^1$ nonnegative-real-valued functions on the physical torus with $$\max_i\|\nabla\log h_i\|_\infty\le L,\qquad
            L\le N^{D}$$ for a fixed $D$. Positivity is strict, and overall constants multiplying the $h_i$ are unrestricted. Multiple factors at a date can be combined if the resulting log-gradient bound is polynomial. Define $$H(x)=\prod_i h_i(F^{a_i}x),\quad
 I_H=\int_{\mathbb T^2}H(x)\,dx>0,\quad
 D_{m,H}(v)=\sum_{\Xi_m(x)=v}
        \frac{H(x)}{|\det(DF^m(x)-I)|}.$$ For every fixed $A>0$, there is a fixed $C_{A,D}$ such that $J\ge C_{A,D}\log N$ implies $$\sup_{v\in\mathbb T^2}
                   \left|\frac{D_{m,H}(v)}{I_H}-1\right|
                                      \le C_{A,D}N^{-A}.      \tag{1}$$ This holds uniformly over all the positive patterns and all clocks in a fixed positive proportional corridor. In particular it holds on the full actual physical displacement grid. The reference mass is the **joint** physical area law $I_H$, not the product of individual means unless there is a further internal mixing separation. There is no lower bound assumed on $I_H$.

#### 2. Relative regularity on the full translated covering {#bgs-1504-relative-translated-relative-regularity-on-the-full-translated-covering}

The translated-root covering has no caustics, and its true branch derivative estimates give $$\sum_{j=0}^{m-1}|\partial_v F^j x(v)|\le C,\qquad
 \left|\partial_v\log|\det(DF^m(x(v))-I)|\right|\le C$$ on every local branch for unit $v$-variation, uniformly in $m,v$. These are the cyclic Green inverse and actual cyclic unstable slope estimates of the uniform positive translated-root density theorem. In particular the first estimate is the summed derivative bound, not a forward Lipschitz estimate through $m$ dates.

Therefore on each branch $$|\partial_v\log H(x(v))|
           \le L\sum_i|\partial_v F^{a_i}x(v)|\le CL .$$ All branch weights are positive and smoothly varying. Summing their derivative bounds locally, even though labels may permute globally around the covering, yields the pointwise global bound $$|\nabla_v D_{m,H}(v)|
                               \le C(1+L)D_{m,H}(v).          \tag{2}$$ The exact covering change of variables gives $\int D_{m,H}(v)\,dv=I_H$. Let $v_*$ maximize this positive continuous function. On a ball of radius $c/(1+L)$ about $v_*$, (2) gives $D_{m,H}\ge c'D_{m,H}(v_*)$ by integrating its log-gradient. The ball has area comparable to $(1+L)^{-2}$. Consequently $$\|D_{m,H}\|_\infty\le C(1+L)^2 I_H,\qquad
 \operatorname{Lip}(D_{m,H})\le C(1+L)^3 I_H .                 \tag{3}$$ These relative bounds are independent of the number of dates, the product magnitude, and any small individual mark mass. It is not necessary to spend an exponentially large inverse $I_H$ in the subsequent uniform density estimate.

#### 3. Two endpoint windows against one whole interior pattern {#bgs-1504-relative-translated-two-endpoint-windows-against-one-whole-interior-pattern}

For any nonzero $\ell\in\mathbb Z^2$, the exact Fourier coefficient is $$\widehat D_{m,H}(\ell)=
     \int_{\mathbb T^2} H(x)e(\ell\cdot x)e(-\ell\cdot F^m x)\,dx ,
                                                               \tag{4}$$ with $e(t)=e^{2\pi it}$; this is just the exact pushforward change of variables. Fix a polynomial frequency cutoff $|\ell|\le K=N^{D_1}$ and a requested relative Fourier error $N^{-B}$, where $D_1,B$ are fixed positive constants to be chosen.

Use stationary two-sided Markov coding of the true area-preserving map for its pressure-zero real potential, with the established relative word-gap mixing estimate. A centered coding block of radius $R$ controls the physical point to $O(e^{-cR})$. Take $R=C_{B,D,D_1}\log N$ sufficiently large. Use endpoint windows over the dates $[-R,R]$ and $[m-R,m+R]$. For the interior **one** word take the entire interval $[\min_i a_i-R,\max_i a_i+R]$, containing every marked interior date and all intermediate unmarked ones. If the product is empty take $H=1$ and omit the middle word. These three words have two intervening free gaps at least $J-2R-1$. Their lengths may be arbitrarily large, since the relative positive word-gap estimate is uniform in the word lengths.

On each admissible interior word $P$, choose a representative positive product value $H_P$ at any physical coding point in it. Uniform pointwise log-variation is at most $$\left|\log H-\log H_P\right|
           \le C m L e^{-cR}\le N^{-B'}$$ for as large a fixed $B'$ as desired after choosing $R$, since every marked date is $R$ from the respective ends of the padded word. Thus this approximation is relative even if $H_P$ and $I_H$ are very small. No independence of interior marks is needed; all their correlations are inside the same word. Likewise the two endpoint Fourier functions are approximated by representatives on their windows with uniform absolute errors $O(K e^{-cR})\le N^{-B'}$, and their sup norms are at most one.

The joint stationary mass of any given triple of these words equals the product of the three stationary word masses times $1+O(e^{-c'(J-2R-1)})$, by the normalized-transfer relative block estimate. In particular this estimate spends no inverse middle-word probability. Summing against the positive middle values $H_P$ and the bounded complex endpoint representatives therefore gives a relative product factorization; its error is $O(N^{-B'}+e^{-c'(J-2R-1)}) I_H$. The sum of middle representative masses differs from $I_H$ only relatively by $O(N^{-B'})$. The two exact endpoint area means are both zero because $\ell\ne0$; their representative means have absolute errors at most $N^{-B'}$. The independent-product term and the relative errors in (4) are thus bounded by $C N^{-B} I_H$ for suitable $R$ and $J$. This proves $$|\widehat D_{m,H}(\ell)|\le C N^{-B}I_H
                  \quad(0<|\ell|\le K) .                      \tag{5}$$ All constants are uniform in the mark dates, their entire internal pattern, the clocks, their product mass, and these retained frequencies. Stationary two-sided endpoint windows are legitimate even where they extend outside $[0,m]$, since $F$ is invertible and the area law is invariant.

#### 4. Uniform relative translated law {#bgs-1504-relative-translated-uniform-relative-translated-law}

Use the product Jackson polynomial approximation of degree $O(K)$ for the Lipschitz function $D_{m,H}$, or equivalently choose its coordinate frequency cutoff as $K$ up to a fixed factor. Its multiplier coefficients have magnitude at most one and the uniform approximation error is at most $C K^{-1}\operatorname{Lip}(D_{m,H})$. By (3) and (5), and because the constant coefficient is exactly $I_H$, it follows that $$\sup_v |D_{m,H}(v)-I_H|
      \le C\big((1+L)^3/K+K^2N^{-B}\big)I_H .$$ Choose $D_1>A+3D+3$, then $B>A+2D_1+3$, and the previous choices of logarithmic word versus endpoint gap constants. This proves (1).

In particular, for a normalized positive translated-root fibre measure (whose normalization is the earlier $D_{m,1}(v)=1+O(e^{-cm})$), the expectation of $H$ is $I_H(1+O(N^{-A}))$. Strict positive smooth soft ball or rectangle masks with polynomial log-gradient are permitted. If the internal mark dates are themselves separated by sufficiently large logarithmic gaps, the same relative stationary word estimate gives $I_H=\prod_i\int h_i\,(1+O(N^{-A}))$, as a further optional statement. Without that separation the joint area law in (1) is exact as the reference mass.

This is conditional positive geometry on translated closing fibres, not a bound for their complex half-density orbit sums. It can supply relative interior-pattern probabilities for seam-preserving orbit relinkings or translated-root exclusion estimates. The signed fourth-distinct-root residual and the corresponding unmonitored quantum excursion are still open; a positive conditional law alone does not control their signed phases.
