if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from pathlib import Path
import hashlib, json, numpy as np
R=np.random.default_rng(413127)
p=Path(__file__).with_name('reciprocal_operator_sensor_uniform_transport_and_collision_regularization.md')
sha='02232903b1248c56861d8a6190a083427b76a8aa535bc6154ad11a813ff9f471';assert hashlib.sha256(p.read_bytes()).hexdigest()==sha

def kernel(t,H,L):
    z=2*np.pi*t/L;r=np.exp(-2*np.pi*H/L);D=(1-r)**2+4*r*np.sin(z/2)**2
    K=(1-r*r)/L/D;D1=4*np.pi*r*np.sin(z)/L;D2=8*np.pi*np.pi*r*np.cos(z)/(L*L)
    return K,-K*D1/D,K*(2*(D1/D)**2-D2/D)
def constants(H,us):
    rowcols=[.25+np.e*np.pi*(1+(1+abs(u)/H)**2)/2 for u in us]
    return sum(rowcols),(12+(len(us)-1)/2)*sum(rowcols)
def value_derivs(x,H,c,us,v=None):
    L=len(x);RR=[];dr=[];d2r=[];maxrow=0.;maxcol=0.;dmax1=0.;dmax2=0.
    dv=None if v is None else v[:,None]-v[None,:]
    for u in us:
        K,K1,K2=kernel(x[:,None]+u-x[None,:],H,L);r=1/(1+c*np.sum(K,axis=1));w=r[:,None]**2*c*K
        row=w.sum(axis=1).max();col=w.sum(axis=0).max();gamma=1/(np.pi*(1+(1+abs(u)/H)**2))
        assert row<=.25+1e-11 and col<=np.e/(2*gamma)+1e-9
        dmax1=max(dmax1,float(np.max(abs(K1)/K)*H));dmax2=max(dmax2,float(np.max(abs(K2)/K)*H*H))
        assert dmax1<=1+1e-9 and dmax2<=4+1e-8
        maxrow=max(maxrow,float(row));maxcol=max(maxcol,float(col));RR.append(r)
        if v is not None:
            h=c*np.sum(K1*dv,axis=1);g=c*np.sum(K2*dv*dv,axis=1)
            dr.append(-r*r*h);d2r.append(2*r*r*r*h*h-r*r*g)
    RR=np.array(RR);value=np.mean(np.prod(RR,axis=0))
    if v is None:return value
    dr=np.array(dr);d2r=np.array(d2r)
    first=0.;second=0.
    for i in range(len(us)):
        keep=[j for j in range(len(us)) if j!=i]
        f=np.prod(RR[keep],axis=0);first+=np.mean(dr[i]*f);second+=np.mean(d2r[i]*f)
        for j in range(i+1,len(us)):
            keep2=[k for k in range(len(us)) if k!=i and k!=j]
            second+=2*np.mean(dr[i]*dr[j]*np.prod(RR[keep2],axis=0))
    return value,first,second,maxrow,maxcol,dmax1,dmax2

grad=hess=taylor=collision=rankone=fullrank=0;worst_grad=worst_hess=0.;maxrow=maxcol=0.
for N in (3,5,11,31,81):
    for case in range(10):
        x=R.uniform(0,N,size=N)
        if case%3==0:x[:N//2]=x[0]
        if case%3==1:x=x[0]+R.uniform(-1e-3,1e-3,size=N)
        if case%3==2 and case%2:x[:]=x[0]
        for ratio in (.001,.02,.2,1.):
            H=N*ratio;c=10**float(R.uniform(-2,2));us=[.1*H,-.2*H,.7*H,.7*H];C1,C2=constants(H,us);v=R.normal(size=N)
            val,d1,d2,row,col,k1,k2=value_derivs(x,H,c,us,v)
            maxrow=max(maxrow,row);maxcol=max(maxcol,col)
            assert abs(d1)<=C1*np.sum(abs(v))/(N*H)+1e-10 and abs(d2)<=C2*np.sum(v*v)/(N*H*H)+1e-10
            step=H*2e-5/max(1,np.max(abs(v)));lo=value_derivs(x-step*v,H,c,us);hi=value_derivs(x+step*v,H,c,us)
            e1=abs((hi-lo)/(2*step)-d1)*H;e2=abs((hi+lo-2*val)/step**2-d2)*H*H
            assert e1<1e-6 and e2<1e-4;worst_grad=max(worst_grad,e1);worst_hess=max(worst_hess,e2);grad+=1;hess+=1
            delt=.04*H*v;act=value_derivs(x+delt,H,c,us)
            assert abs(act-val)<=C1*np.sum(abs(delt))/(N*H)+1e-10
            assert abs(act-val-.04*H*d1)<=C2*np.dot(delt,delt)/(2*N*H*H)+1e-10;taylor+=1
            j=0;k=1;sep=(x[j]-x[k]+N/2)%N-N/2;vv=np.zeros(N);vv[j]=1;vv[k]=-1
            dd=value_derivs(x,H,c,us,vv)[1];assert abs(dd)<=C2*abs(sep)/(N*H*H)+1e-9;collision+=1

# Actual rank-one phases and full-rank trace-norm perturb, including exact repeats.
for N in (3,5,8,13):
    for case in range(15):
        th=R.uniform(-np.pi,np.pi,size=N)
        if case%2:th[:2]=th[0]
        U=np.diag(np.exp(1j*th));v=R.normal(size=N)+1j*R.normal(size=N);v/=np.linalg.norm(v)
        for a in (.12,.8,2.):
            s=np.sqrt(1+(a*N)**2);r=(s-1)/(s+1);H=-N*np.log(r)/(2*np.pi);c=a*N/s
            if H>N:continue
            us=[0.,.04,-.05];C1,C2=constants(H,us);x=lambda A:N*np.angle(np.linalg.eigvals(A))/(2*np.pi)
            val=value_derivs(x(U),H,c,us);ph=float(R.uniform(-np.pi,np.pi));V=(np.eye(N)+(np.exp(1j*ph)-1)*np.outer(v,v.conj()))@U
            value=value_derivs(x(V),H,c,us);assert abs(value-val)<=C1*abs(ph)/(2*np.pi*H)+1e-10;rankone+=1
            Q=np.linalg.qr(R.normal(size=(N,N))+1j*R.normal(size=(N,N)))[0];ang=R.uniform(-.3,.3,size=N);V=(Q*np.exp(1j*ang))@Q.conj().T@U
            vv=value_derivs(x(V),H,c,us);trn=np.linalg.svd(V-U,compute_uv=False).sum();assert abs(vv-val)<=C1*trn/(4*H)+1e-10;fullrank+=1
# Without reciprocals, clustered source column sums grow linearly in N.
adverse=[]
for N in (10,100,1000):
    K=kernel(np.array([0.]),1,N)[0][0];raw=N*K;capped=N*K/(1+N*K)**2
    assert raw>N/np.pi-1e-7 and capped<=.25;adverse.append([N,float(raw),float(capped)])
out=dict(proof_sha256=sha,gradient_controls=grad,hessian_controls=hess,taylor_transport_controls=taylor,collision_controls=collision,rank_one_phase_controls=rankone,full_rank_trace_norm_controls=fullrank,max_scaled_gradient_replay_error=worst_grad,max_scaled_hessian_replay_error=worst_hess,max_actual_row_weight=maxrow,max_actual_column_weight=maxcol,uncapped_cluster_adverse=adverse,scope='finite arbitrary point and unitary controls; no native asymptotic or full Dyson drift claim')
print(json.dumps(out,sort_keys=True));Path(__file__).with_suffix('.json').write_text(json.dumps(out,sort_keys=True)+'\n')
