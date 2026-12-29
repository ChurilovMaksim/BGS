"""Exploratory full 3-jet continuant; final source and independent check required."""
import probe_native_finite_jet_rank as k
z=k.z;p=41
def vadd(x,y):return [z.qadd(a,b) for a,b in zip(x,y)]
def vsub(x,y):return [z.qsub(a,b) for a,b in zip(x,y)]
def vopp(x):return [z.qsub(0,a) for a in x]
def quo(A,B,s,n):
    out=[]
    for j in range(n):
        v=A[j+s]
        for i in range(1,j+1):v=z.qsub(v,z.qmul(out[j-i],B[s+i]))
        out.append(z.qmul(v,z.qinv(B[s])))
    return out
def d2(data,x,power):
    W=[];dx=0
    for j in range(len(data)):
        n=j+power
        W.append((data[j]*n*(n-1)*pow(x,n-2,p)-dx)*21%p)
        dx=data[j]*n*pow(x,n-1,p)
    return W
def run():
    z.PREC=38;prec=38;D,U,E,V,R=z.local_data()
    D2=[d2(D[21],(j+21)%41,2) for j in range(41)]
    E2=[d2(E[0],j,4) for j in range(1,41)]
    roots=[];drifts=[];curves=[]
    for d,lam in enumerate(R[:21]):
        if d<20:s,delta,X=z.pair_factor(lam,D,E,R)
        else:
            s=0;g0,_=z.g0_g1(lam,R);x=[lam]+[0]*(prec-1)
            for i in range(1,prec):
                c,_,_=z.chi_jet(x,D,U,E,V,i+1,False);x[i]=-c[i]*pow(g0,-1,41)%41
            X=[x]
        for x in X:
            P,A,B=z.chi_jet(x,D,U,E,V,prec);lm=next(i for i,e in enumerate(A) if e)
            assert lm==s and not any(P)
            out=quo(vopp(B),A,s,prec-s)
            roots.append(x[:prec-s]);drifts.append(out)
            # actual curvature via evaluating characteristic at lambda=x+u*x'.
            n=24;zero=[0]*n
            one=[1]+[0]*(n-1)
            prev=(zero,zero,zero);a=(one,zero,zero)
            def prod(f,g):
                zz=[]; 
                for j in range(3):
                    cc=[0]*n
                    for i in range(j+1):cc=vadd(cc,z.convquad(f[i],g[j-i],n))
                    zz.append(cc)
                return zz
            for j in range(41):
                h=(vsub(x[:n],D[j][:n]),vsub(out[:n],U[j][:n]),vopp(D2[j][:n]))
                y=prod(a,h)
                if j:
                    back=prod(prev,(E[j-1],V[j-1],E2[j-1]))
                    y=[vsub(u,v) for u,v in zip(y,back)]
                prev,a=a,y
            assert not any(a[0]) and not any(a[1]),(d,s)
            # Divide P2 in eta^(-s) times formal series.
            H=vopp(a[2]);cur=[]
            for j in range(n):
                y=H[j]
                for i in range(1,j+1):y=z.qsub(y,z.qmul(cur[j-i],A[s+i]))
                cur.append(z.qmul(y,z.qinv(A[s])))
            result=[0]*(7-s)+cur
            for j in range(8,18):result[j]=z.qadd(result[j],z.qmul(21,out[j-8]))
            curves.append(result[:18])
    W=[k.tags(row) for row in curves];piv=k.rank(W);print('curve',piv,[(t//2-7,t%2) for t in piv], 'pass',sum(t//2!=7 for t in piv))
    for k0,arr in [('base',roots),('first',drifts),('curve',curves)]:
        print(k0,' '.join(','.join(str(t) for t in row) for row in arr))
if __name__=='__main__':run()
