# Two-clock comparator: exact canonical scalar with non-Haar raw hook kink

**Adverse theorem, not native.** The three separate aggregate estimates in 8bf513d6 are genuinely stronger than the original scalar test: construct deterministic unitary spectra satisfying the canonical CUE value exactly in the limit, but with a different moving hook kink amplitude. This disproves necessity of separate raw-hook reference matching even for the first canonical Pair test; it does not challenge literal BGS. In addition these spectra are not weak Sine2. Thus the intended native conclusion must preserve actual signed inter-channel balance.

Use w(t)=256(1/4−|t−3/2|)_+², J=−256. Choose λ∈I=[1816/10000,1817/10000], put b=1−λ. For all λ in I, direct enumeration of nonzero weight lattice multiples gives

    V(λ)=λ²Σ_j w(jλ)+b²Σ_j w(jb)
      =256 [λ²((7λ−5/4)²+(8λ−5/4)²+(7/4−9λ)²)
               +b²(2λ−1/4)²].                                      (1)

At the two rational endpoints V(1816/10000)<8/3<V(1817/10000), by exact rational arithmetic (finite script). Continuity supplies at least one λ∈interior I with V(λ)=8/3 (approximately .1816629648, uniqueness not needed).

For odd N take M=round(λN), L=N−M; the deterministic direct sum U_N is M-point unit clock and L-point unit clock. Thus D_U(z)=(1−z^M)(1−z^L). For any m∈[5N/4,7N/4], Tr U_N^m=M 1_{M|m}+L 1_{L|m}. In this band the two clocks cannot contribute to the same m for sufficiently large N: their only potentially admitted multiples are j∈{7,8,9} and 2, respectively, and I avoids jλ=2(1−λ) for these integers. Hence

    N^−2 Σ_m w(m/N)|Tr U_N^m|² → V(λ)=8/3.                           (2)

The fixed common-origin unfolded law is not Sine2: each configuration contains the M-clock lattice of spacing N/M→1/λ. In any fixed closed interval of length >3/λ, every origin has two of these points with exactly that approximate spacing, even when the L-clock adds other points. Along a weak subsequence the existence of a pair in a slightly larger closed interval of separation 1/λ passes by closed-set Portmanteau (positive separation; local finite configurations); Sine2 has zero probability of such a pair by its continuous two-point factorial density. Equivalently weak tightness follows trivially from uniform count bounds on bounded intervals, and each subsequential limit contains the lattice pair. Thus this is a genuine non-Sine deterministic comparator passing the canonical scalar only.

## 1. Its sparse raw hook vectors

For p≤2N, each representation p=rM+sL with nonnegative r,s is unique for sufficiently large N. Indeed r≤11,s≤2; equality of two distinct integer combinations would force λ_N=M/N to be one of the finite rationals Δs/(Δs−Δr), with |Δr|≤11,|Δs|≤2. The interval I excludes all such numbers (rational check); both differences zero is the only remaining possibility. Since 1/D=Σ_{r,s≥0} z^{rM+sL}, the coefficient h_p equals1 on these represented p and0 otherwise, in this range. The four determinant monomials c_0=c_N=1,c_M=c_L=−1 give exact quotient hook profile A_{p,a}:

    p absent: 0;
    p=rM, r≥1: 1_{0≤a<M};
    p=sL, s≥1: 1_{0≤a<L};
    p=rM+sL, r,s≥1: 1_{0≤a<M} − 1_{L≤a<N}.

The prescribed true hook support a≤p−1 is automatic whenever these vectors are nonzero. No approximation in these step functions.

## 2. Distinct exact moving-kink limit

For odd N the canonical raw kernel kink term of 8bf513d6 is supported at m_1=(3N+1)/2,m_2=(3N+3)/2. Its contribution divided by N² is

    K_N= (J/(2N³)) Σ_{i=1,2} Σ_{a+b'≤N−3}
         (N−a)(N−b') A_{p,a} A_{p,b'},      p=m_i−N+a+b'.

Here b' is a marker index, not the length fraction b=1−λ. By the finite sparse clock representation there are only finitely many admissible p in the relevant interval. For each p=rM+sL with limiting t=rλ+s b∈(1/2,3/2), the sum fixes a+b'=p+N−m_i, and converges after N^−3 scaling to

    I_{r,s}= ∫_{u+v=t−1/2, 0≤u,v≤1}
               (1−u)(1−v) f_{r,s}(u) f_{r,s}(v) du,                 (3)

where f is the exact scaled step profile above. Dominated Riemann sums apply on finitely many intervals, all endpoints vary by O(1/N). No possible limiting t=1/2 or3/2 in I among the bounded combinations, verified by simple inequalities or exact finite check. Each of the two kink rows has the same limit, so K_N→J Σ I_{r,s}.

Put h=t−1/2 and Q_h(u)=(1−h)u+(h/2)u²−u³/3, a primitive of (1−u)(1−h+u). Exactly FOUR pairs contribute nonzero integrals:
* (0,1), h=b−1/2: integral Q_h(h)−Q_h(0), since h<b.
* (3,0), h=3λ−1/2: same over [0,h], since 0<h<λ.
* (4,0), h=4λ−1/2: Q_h(λ)−Q_h(h−λ), since λ<h<2λ.
* (3,1), h=1/2+2λ: −2[Q_h(h−b)−Q_h(0)], since only low-high and high-low intervals admitted; h−b=3λ−1/2.

All other single-M clocks have h≤0 or h≥2λ; L-clock multiples beyond first exceed 3/2. For both positive r,s, s≥2 gives t≥2b>3/2; s=1 and r=1,2 have h between 2λ and b and neither same-low nor opposite intervals overlap; r≥4 gives t≥1+3λ>3/2. No hidden boundary term.

The sum of these four integrals is strictly >7/24, independently of exact λ choice in I. Indeed each of the three positive integrals is at least interval length times 1−h, as u(h−u)≥0. For the first this is >.21, the second >.04, the third >.10 by the rational interval I and length 2λ−h=1/2−2λ. The negative absolute integral is at most 2(h−b)λ<.02, since over u∈[0,h−b], (1−u)(1−h+u)≤1−h+u≤λ. Hence ΣI>.33>7/24. Numerically the sum is about .35861 and K_N→−91.80419. The exact inequality suffices:

    lim K_N = −256 ΣI < −256·7/24 = −224/3   (Haar kink mean).        (4)

Together (2) and (4) prove that even exact limiting canonical scalar agreement cannot require separate raw bulk/kink/seam Haar agreement. We need a signed relation between these channels on the actual native spectrum, not three necessary universality criteria. This comparator is also not a counterexample to any literal BGS claim.
