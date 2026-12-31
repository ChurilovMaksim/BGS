# Exact cyclic neutral Weyl quotient and local quadratic weighted action

**Scope.** Exact finite arithmetic of the literal matrix kick and metaplectic covariance, including resonant clocks. Gives a local weighted action and a flat Gaussian sign formula, not a cancellation estimate for the actual weighted W6 residual. The full relative transfer is the same exact adjoint unitary; one must not infer decay by discarding its coefficients.

Work on the odd modular torus G=(Z/N)^2 in periodic Weyl convention `Wtilde_x=(-1)^{x1 x2}W_x` for ordinary W, so Wtilde_x Wtilde_y=e_N(−bar2 det(x,y)) Wtilde_{x+y}, bar2=2^-1 modN, and exact bare covariance M Wtilde_x M*=Wtilde_{T x}. Here T is the properly oriented symplectic clock with trace6, determinant1; T²−6T+I=0; in the T=[[3,2],[4,3]] label orientation choose v=e1, d=det(v,Tv)=4 (unit modulo every odd N). The other consistent orientation just changes d and overall symplectic orientation. This is the periodic phase of the actual model, with the conversion sign included in the exact kick Fourier coefficients. No real-half ambiguity is used over composite N.

## 1. Neutral polynomial and affine boundary

For scalar pulse record k_t∈Z/N routed as k_t T^t v, its sum in G is zero iff polynomial k(X)=Σ k_t X^t divisible by q(X)=1−6X+X²: divide by the monic q, remainder a+bX vanishes at T on v iff a=b=0 since (v,Tv) invertible. Write k_t=u_t−6u_{t−1}+u_{t−2} with u padded zero outside its quotient degree range. Telescoping using T²−6T+I gives prefix

    S_t=Σ_{j<t} k_j T^j v = u_{t−1} T^{t−1}v−u_{t−2}T^t v.

Hence total ordered pair area

    A(k)=Σ_t det(S_t,k_t T^t v)
        =d Σ_t u_{t−1} k_t
        =d[2 Σ_t u_t u_{t−1}−6 Σ_t u_t²].

The exact central product phase is e_N(−bar2 A(k)). A single nonzero u_t=k thus gives the nontrivial local quadratic phase (with chosen orientation). For prescribed endpoint R=r0 v+r1 Tv put k=q u+r0+r1 X. Adding the first two prefix pulses and expanding the area gives

    A(k)/d=2Σ u_tu_{t−1}−6Σ u_t²+2r1 u0+r0r1.

Indeed two linear cross terms each equal d r1 u0, by prefix telescoping and neutral total zero. Thus paired histories with the same endpoint cancel the constant, with exact affine boundary retained.

For arbitrary two-component kick pulse n_t=a_t v+b_t Tv, use

    Wtilde_{T^t n_t}=e_N(bar2 d a_t b_t)
                   Wtilde_{a_t T^t v} Wtilde_{b_t T^{t+1}v}.

Adjacent collinear-clock factors merge without phase. For open history c_0=a0, c_t=a_t+b_{t−1} through t=m−1, c_m=b_{m−1}; multiply the internal phase e_N(bar2 d Σ a_tb_t) and the just-derived scalar quotient area. All exact actual kick coefficients, including ordinary-to-periodic sign, must be retained. No assumption of independence of a,b or Bessel factorization for the full symbol.

## 2. Flat Gaussian magnitude

For quotient length k≥1 let H_k have diagonal −6 and immediate offdiagonal 1. Then u^T H_k u above. The (k−1)-square minor rows 1..k−1, columns 2..k has determinant 1, so integer Smith invariants all but possibly last equal one. For A=−dH_k and any modular linear term ℓ,

    G(ℓ)=N^-k Σ_u e_N(bar2 u^T A u+ℓ·u),
    |G(ℓ)|²=N^-k Σ_{h∈ker A} e_N(ℓ·h).

Proof square and substitute u+h; character sum over u forces Ah=0, then quadratic h term zero. Thus |G| is zero unless ℓ annihilates kernel, and otherwise sqrt(gcd(det H_k,N)/N^k)≤N^{−(k−1)/2}. For N=41^n, det H_k=(-1)^k U_k(3) (recurrence), and (T^{k+1})21=4 U_k(3) in the chosen orientation. T mod41 order5, T^5−I=41B with B21=116 nonzero mod41. Binomial lifting gives v41(det H_k)=0 if 5∤k+1, else 1+v41(k+1). This sharper arithmetic value is only for the open tridiagonal matrix, not an assertion of nonresonance for cyclic endpoints. A general weighted sum is bounded by the flat bound times the ℓ¹ norm of its Fourier coefficients in u, which may be huge for the actual kick. Uniform Gauss magnitude cannot be multiplied by arbitrary absolute coefficient masses as though they were independent.

## 3. Exact cyclic trace formula, including metaplectic resonance

Take the actual literal U=K M (or the corresponding cyclically equivalent convention). Write exact finite kick expansion K=Σ_{a,b} f(a,b) Wtilde_{a v+b Tv}, and F(a,b)=f(a,b)e_N(bar2 d ab), the ordered two-axis coefficient. In Tr U^m, move trailing collinear factor Wtilde_{b_{m−1}T^m v} through M^m using exact covariance, then around the trace to the first clock. Thus c_t=a_t+b_{t−1} with CYCLIC b index. Let u periodic of length m, c_t=u_t−6u_{t−1}+u_{t−2}. Define R_t=u_{t−1}T^{t−1}v−u_{t−2}T^tv. Then prefix S_t=R_t−R0 and total Z=(T^m−I)R0. The ordered area is dΣ u_{t−1}c_t−det(R0,T^m R0). Bare metaplectic trace conjugation cancels this last term exactly:

    Tr(Wtilde_Z M^m)=e_N(−bar2 det(R0,T^m R0)) Tr M^m.

One can derive this by Wtilde_w M^m Wtilde_w*=e_N(bar2 det(w,T^m w)) Wtilde_(I−T^m)w M^m with w=−R0 and trace invariance. Conversely bare trace vanishes unless Z∈im(T^m−I): conjugation by every fixed a imposes character annihilator of ker(T^m−I), equal to that image by perfect symplectic pairing. Precisely these endpoints admit a cyclic u solution, each with k_m=|ker(T^m−I)| preimages by the two-step recurrence and invertible cyclic state coordinates. Further |Tr M^m|²=k_m since Ad(M^m) is exact Weyl permutation under periodic covariance. Therefore all clocks, including arbitrarily resonant m, have exact formula

    Tr U^m = (Tr M^m/k_m) Σ_{u,b∈(Z/N)^m}
               [∏_t F(c_t−b_{t−1}, b_t)] e_N(−bar2 d Σ u_{t−1}c_t).

The cyclic Hessian acts as H w with w_t=u_{t−1}, H=shift+shift^-1−6I (including m=1,2 double neighbor multiplicities). Its kernel size is k_m by the same recurrence. No inverse of T^m−I or restriction to nonresonant clocks.

## 4. Exact Fourier elimination: local weighted quadratic path action

Let k_ord(x,y)=Σ_{a,b} F(a,b)e_N(−xa−yb), the unnormalized two-dimensional discrete Fourier transform of ordered kick coefficients. Insert Fourier inversion in each F(c_t−b_{t−1},b_t). Summation in b gives y_t=x_{t+1}, exactly N^m factors, hence the b-summed weight equals N^-m Σ_x ∏ k_ord(x_t,x_{t+1}) e_N(x^T c). With w_t=u_{t−1}, c=H w, complete the square:

    x^T H w−bar2 d w^T H w
      =−bar2 d(w−d^-1 x)^T H(w−d^-1 x)+bar2 d^-1 x^T Hx.

The sum over w is an exact flat cyclic Gaussian with magnitude N^{m/2}sqrt(k_m), by the same square calculation using ker H; no nonzero linear term after translation. Its modulus cancels bare trace normalization. Thus for an exact unit scalar ζ_{N,m},

    Tr U^m = ζ_{N,m} N^-m/2 Σ_{x∈(Z/N)^m}
              ∏_t k_ord(x_t,x_{t+1}) e_N(bar2 d^-1 x^T Hx).

This is a finite **local weighted quadratic action for all clocks**, with cyclic exact metaplectic resonance handled, no continuum stationary phase approximation. It is related to a physical-basis trace kernel, not itself a contraction. In squared traces the quadratic phase difference is bilinear in center and relative variable. Its stationarity alone is not a bound for the actual weighted remainder.

## 5. Full relative quotient and exact no-gain boundary

An independent vector-valued derivation avoids choosing (v,Tv). For arbitrary periodic c_t∈G let δv_t=c_t−T^-1 c_{t−1}, z_t=T^t v_t, b_t=T^t c_t, b=b_-1 and B=b_{m−1}=T^m b. Then δz_t=b_t−b_{t−1}; new total V'=V+B−b. Define positive-oriented half-area Φ=bar2 Σ_{t<s} det(z_t,z_s) (Weyl uses negative Φ). Direct prefix expansion gives

    ΔΦ=bar2 Σ_t [det(c_t+T^-1 c_{t−1},v_t)
                 +det(T^-1 c_{t−1},c_t)] +bar2 g,
    g=−det(b,V)+det(V,B)−det(b,B).

Exact conjugation
Wtilde_-b Wtilde_V M^m Wtilde_b =
e_N(−bar2 g) Wtilde_(V+B−b) M^m
cancels the endpoint change with the phase ΔΦ. This applies even when bare traces vanish. The map c↦δv has kernel size k_m and image exactly the kernel of total map v↦Σ T^t v_t modulo im(T^m−I), by solving the recurrence and matching cardinalities. Bare squared trace magnitude k_m cancels the quotient fiber multiplicity in |Tr U^m|².

The resulting relative local autocorrelation over the actual v_t coefficients exactly equals an entry of Ad(K), not a new random independent Gaussian. For example from the exact product K Wtilde_c K*, outgoing d with second kick label w=v+c−d, its phase is bar2[det(v,c+d)+det(c,d)], consistent with minus local area in the chosen paired orientation. A character multiplier for support restriction indexed by fixed a of T^m adds det(a_t,v_t), a_t=T^-t a; translating c,d by a_t then telescopes the additional phase on the cyclic clock because T a_t=a_{t−1}. The support character average therefore gives back the full literal Ad(U) loop. Thus local reduction of all unconstrained relative histories is exactly a UNITARY transfer; no gain from generic unitarity, rank or flat center integration alone. The coupled four-copy/swap constraint or the actual weighted action must be used.

A related parity current identity (exact finite aperture) is: let D project r=0 relative coordinate, J the lifted unstable sign on the remaining aperture, J²=P−D, SJ=−JS. For K commuting tape swap S, cyclicity gives

    Tr(S K^h)=Tr(D K^h)+(1/2) Tr(S[K^h,J]J).

The resolvent version inserts z(I−zK)^−1[K,J](I−zK)^−1J. Literal finite Weyl kick generator commutator with this J is supported at boundary crossing strips; controlling its coherent signed current at long horizons, not discarding its absolute mass, remains necessary.

## 6. Evidence and limits

Ward-worker finite controls: 600 random affine, 700 cyclic recurrence and 160 Gaussian composite/kernel cases PASS (including wrap degeneracies m=1,2). Action-worker 875 cyclic path phases, 6250 local Ad(K) autocorrelation, 2331 bare trace support/fiber and 3 fully exhaustive N=3 double sums (m=1,2,3), maximum error 1.5e−13. Independent reconciliation analytic PASS of full vector cyclic quotient, exact boundary compensation and no-gain reconstruction of Ad(U). No actual weighted W6 term has been bounded by a flat sum. The exact action is sensitive to literal Fourier kick coefficients and is NOT supplied by mesoscopic operator rounding or approximate structural PVM. This is useful structural input for exact interference estimates, not a solution of Half/J₂/Sine₂.

## 7. Exact braid switch between two same-sign histories

For two same-sign histories η_t,η'_t (routed integer Weyl pulses), let δ_t=η_t−η'_t and center c_t=(η_t+η'_t)/2 in rational lifts. Swap the entire physical kick pulse labels between the histories at times I, whenever Σ_{t∈I}δ_t=0 as INTEGER vectors (stronger than modular). Each endpoint and every total winding/twist phase then remains exactly the same; per-date combined coefficient product of the two same-sign histories is unchanged identically. Other tapes untouched. This preserves any ORIGINAL signed W6 selection depending only on those total displacements, but not necessarily a restriction on intermediate monitored positions.

Write A(δ)=Σ_{i<j}det(δ_i,δ_j). The sum of areas of the two same-sign histories is 2A(c)+(1/2)A(δ). Switching reverses δ on I and leaves δ on complement J; only cross area C=Σ_{i∈I,j∉I} sgn(j−i)det(δ_i,δ_j) reverses. Thus combined area changes by −C, and the two-history phase ratio is e_N(bar2 C) in modular convention. This derives without requiring half-integer centers to be legal labels.

A true nontrivial interlaced neutral example on six neighboring clocks (v=e1,T=[[3,2],[4,3]]): I={0,2,4} has δ=(k v,−34k T²v,k T⁴v), J={1,3,5} has δ=(l Tv,−34l T³v,l T⁵v), since tr T²=34. Both sums are zero as exact integer vectors. The cross C=−264 k l by direct determinant multiplication (independently checked exact), hence a two-element switch orbit contributes factor 1+e_N(−132 k l), nondegenerate mod41. For consecutive disjoint neutral segments the cross is zero; interlacing supplies genuinely different sign. This is a true coefficient-preserving W6 path involution within suitable original endpoint constraints, not supplied by an approximate holonomy library. It does NOT prove that enough such exact neutral subset switches populate the actual weighted histories to yield any asymptotic signed bound. Generic independent pulses may seldom exhibit this six-point pattern. The needed global orbit or weighted population estimate is open.

## 8. Literal neutral dipoles and the importance of vacuum resummation

The specified native g has ordinary Fourier seeds v=(1,1), w=−S^-1 v=(1,−1) in the orientation S=[[3,4],[2,3]], with equal coefficient a=−e^-iα/400=(3+4i)/2000 from the mandatory shifted r term. For U^m=∏_t(M^t E M^-t) M^m, selected single v and next-clock w pulses give exact opposite routed displacements, no area. For r disjoint chosen pairs of clocks the selected literal Taylor order 2r histories therefore have identical coefficient (−β² a²)^r, β=Nτ, with combinatorial multiplicity binom(floor(m/2),r), including dense choices. This is not a lower bound on the full trace; other orders are essential.

One exact resummation of this selected family: on one such adjacent pair allow all Taylor insertions of ±v on the first, ±w on the second, and select neutral coefficient. Routed line generators commute; their sum is (a+bar a)(W(v)+W(−v))=(3/1000)(W(v)+W(−v)). The ordinary Weyl W(v) has W(v)^N=−I (N odd, v1v2 odd), with eigenvalues e((j+1/2)/N); its normalized trace powers give the exact modular identity coefficient

    C_N = (1/N)Σ_{j=0}^{N−1} exp(i t_N cos(2π(j+1/2)/N))
        = Σ_{k∈Z} (−1)^k i^{kN} J_{kN}(t_N),
    t_N=(3/500)β.

Literal integer net-zero (no alias) instead gives J0 alone. For the fixed tiny τ, t_N=(3τ/500)N; contour coefficient bound e^{t_N sinh(1)−|k|N} exponentially controls all nonzero aliases, and standard elementary one-dimensional stationary phase (nondegenerate cosine extrema) gives J0(t_N)=O_τ(N^-1/2). Thus the fully resummed selected neutral block factor is small, including the vacuum. But requiring nonempty insertion in each such block replaces the factor by C_N−1→−1: extensive nonempty branches survive with sign, and only joint cancellation with the vacuum can kill them. The same observation for a fixed collinear block with a nonconstant real trigonometric line generator follows by finite-type one-dimensional stationary phase. It does not bound the full multidirectional W6 or justify deleting the vacuum.

The native worker also supplied exact phase-silent dense q-divisible multidirectional control: v0=(1,0) and v1=(1,1), with actual respective coefficients c_v=e^-iα/200 and a above; det(v0,Sv0)=2 and det(v1,Sv1)=−2. Two disjoint neutral q-triples with quotient values v0,v1 in either order (realize −6z by six literal middle pulses −z) have opposite area phase and identical product coefficient. Repeating six-clock superblocks gives exponentially many phase-silent selected Taylor histories. Again no lower bound for full resummed sum is claimed. This rules out simple geometric phase equidistribution for all q-neutral calendars; the actual amplitude resummation is essential. Ordinary deck sign correction independently checked.
