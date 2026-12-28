#!/usr/bin/env python3
"""Independent 100-decimal moment-Gram and complex reciprocal duality checks."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

def main():
    from random import Random
    import json
    import mpmath as mp
    mp.mp.dps=100
    rng=Random(20261228)
    TOL=mp.mpf('1e-55')

    def poly_value(c,z):
        s=mp.mpc(0)
        for a in reversed(c):s=s*z+a
        return s

    def monic(z,w,d):
        n=len(z)
        if d==0:return [mp.mpc(1)],[mp.mpc(1)]*n,mp.fsum(w)
        G=mp.matrix(d);rhs=mp.matrix(d,1)
        for a in range(d):
            rhs[a]=-mp.fsum(w[i]*z[i]**d*mp.conj(z[i]**a) for i in range(n))
            for b in range(d):G[a,b]=mp.fsum(w[i]*z[i]**b*mp.conj(z[i]**a) for i in range(n))
        c=list(mp.lu_solve(G,rhs))+[mp.mpc(1)]
        val=[poly_value(c,t) for t in z]
        h=mp.fsum(w[i]*abs(val[i])**2 for i in range(n))
        for a in range(d):
            sc=mp.fsum(w[i]*val[i]*mp.conj(z[i]**a) for i in range(n))
            assert abs(sc)<=TOL*max(1,mp.sqrt(h*mp.fsum(w)))
        return c,val,h

    def data(z,w):
        cs,vals,hs=[],[],[]
        for d in range(len(z)):
            c,v,h=monic(z,w,d);cs.append(c);vals.append(v);hs.append(h)
        P0=mp.fprod(-t for t in z)
        alpha=[-mp.conj(c[0]) for c in cs[1:]]+[-mp.conj(P0)]
        return cs,vals,hs,alpha

    def ggt_from_gram(z,w,vals,hs):
        n=len(z);G=mp.matrix(n)
        for j in range(n):
            for k in range(n):
                G[j,k]=mp.fsum(w[i]*z[i]*vals[k][i]*mp.conj(vals[j][i]) for i in range(n))/mp.sqrt(hs[j]*hs[k])
        return G

    def ggt_formula(alpha):
        n=len(alpha);G=mp.matrix(n);rho=[mp.sqrt(max(mp.mpf(0),1-abs(a)**2)) for a in alpha[:-1]]
        for j in range(n):
            for k in range(n):
                if j<=k:G[j,k]=-mp.conj(alpha[k])*(alpha[j-1] if j else -1)*mp.fprod(rho[j:k])
                elif j==k+1:G[j,k]=rho[k]
        return G

    def maxerr(A,B):return max(abs(A[i,j]-B[i,j]) for i in range(A.rows) for j in range(A.cols))

    def check_recurrence(cs,alpha,z):
        for j in range(len(cs)):
            c=cs[j];star=[mp.conj(x) for x in c[::-1]]
            nxt=[mp.mpc(0)]+c[:]
            for i,x in enumerate(star):nxt[i]-=mp.conj(alpha[j])*x
            if j+1<len(cs):assert max(abs(x-y) for x,y in zip(nxt,cs[j+1]))<TOL
            else:assert max(abs(poly_value(nxt,t)) for t in z)<TOL

    counts={'complex_all_k':0,'reciprocal_norm':0,'interpolation_values':0,'forward_reverse_gram':0,'weight_involution':0,'Szego_recurrence':0,'clustered_scenarios':0}
    maxima={k:mp.mpf(0) for k in ('alpha','norm','values','ggt','reverse','weight')}
    for n in (3,4,5,6,7,9):
        for shape in ('clock','nonregular','clustered'):
            ts=[2*mp.pi*j/n for j in range(n)]
            if shape!='clock':ts=[t+mp.mpf(rng.randrange(-40,41))/300/n for t in ts]
            if shape=='clustered':ts[1]=ts[0]+mp.mpf('1e-10');counts['clustered_scenarios']+=1
            z=[mp.exp(1j*t) for t in ts];P0=mp.fprod(-t for t in z);dp=[mp.fprod(z[i]-z[j] for j in range(n) if j!=i) for i in range(n)]
            for case in range(3):
                if case==0:w=[mp.mpf(1)/n]*n
                elif case==1:
                    w=[mp.mpf(rng.randrange(1,1001)) for _ in range(n)];tot=mp.fsum(w);w=[u/tot for u in w]
                else:
                    w=[mp.exp(mp.mpf(rng.randrange(-1200,1))/100) for _ in range(n)];tot=mp.fsum(w);w=[u/tot for u in w]
                v=[1/(w[i]*abs(dp[i])**2) for i in range(n)];V=mp.fsum(v);tw=[x/V for x in v]
                c,q,h,alpha=data(z,w);dc,dq,dh,da=data(z,v)
                check_recurrence(c,alpha,z);check_recurrence(dc,da,z);counts['Szego_recurrence']+=2*n
                for k in range(n-1):
                    j=n-k-1;err=abs(alpha[j-1]-mp.conj(P0)*mp.conj(da[k]));maxima['alpha']=max(maxima['alpha'],err);assert err<TOL
                    counts['complex_all_k']+=1
                    normerr=abs(h[j]*dh[k]-1);maxima['norm']=max(maxima['norm'],normerr);assert normerr<TOL;counts['reciprocal_norm']+=1
                    predicted=[mp.conj(dq[k][i])/(dh[k]*w[i]*mp.conj(dp[i])) for i in range(n)]
                    er=max(abs(x-y) for x,y in zip(q[j],predicted));scale=max(1,max(map(abs,q[j])))
                    maxima['values']=max(maxima['values'],er/scale);assert er<TOL*scale;counts['interpolation_values']+=1
                gram=ggt_from_gram(z,w,q,h);G=ggt_formula(alpha)
                err=maxerr(gram,G);maxima['ggt']=max(maxima['ggt'],err);assert err<TOL
                dual=ggt_from_gram(z,v,dq,dh);dualF=ggt_formula(da);err=maxerr(dual,dualF);maxima['ggt']=max(maxima['ggt'],err);assert err<TOL
                JG=mp.matrix(n)
                for i in range(n):
                    for j in range(n):JG[i,j]=gram[n-1-j,n-1-i]
                err=maxerr(JG,dual);maxima['reverse']=max(maxima['reverse'],err);assert err<TOL;counts['forward_reverse_gram']+=1
                weights_last=[w[i]*abs(q[n-1][i])**2/h[n-1] for i in range(n)]
                back=[1/(tw[i]*abs(dp[i])**2) for i in range(n)];s=mp.fsum(back);back=[x/s for x in back]
                err=max(max(abs(x-y) for x,y in zip(weights_last,tw)),max(abs(x-y) for x,y in zip(w,back)))
                maxima['weight']=max(maxima['weight'],err);assert err<TOL;counts['weight_involution']+=1
    print(json.dumps({'status':'PASS','decimal_precision':mp.mp.dps,'assertion_tolerance':str(TOL),'counts':counts,'max_relative_or_absolute_errors':{k:mp.nstr(v,8) for k,v in maxima.items()}},sort_keys=True,indent=2))


if __name__ == "__main__":
    main()
