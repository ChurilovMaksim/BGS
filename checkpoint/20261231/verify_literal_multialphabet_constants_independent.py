import mpmath as m
m.mp.dps=160
lam=3+2*m.sqrt(2);H=m.log(lam);P=m.mpf(10)**90;tau=m.mpf(10)**-80;alpha=m.mpf(1)/4;delta=m.mpf(1)/10000
j=int(m.ceil(m.log(100*P)/H));sum_bound=2*(2*j+1)+2*(100*P*lam**(-(j+1)))**alpha/(1-lam**(-alpha));S=3*m.mpf(10)**10*tau*sum_bound;q_geom=1/(P*m.sin(m.pi*delta))+m.expm1(6*m.mpf(10)**13*tau);M=(m.mpf(441)/10)*(m.pi/m.sqrt(2))*tau-m.mpf(10)**-129;q1=2*m.mpf(10)**-66
assert j<122 and sum_bound<1000 and S<3*m.mpf(10)**13*tau and q_geom<m.mpf(10)**-66 and q1*q1<M/8 and M>9*m.mpf(10)**-79
for k,v in [('lambda',lam),('cutoff',j),('sum_bound',sum_bound),('single_pulse_bound',S),('tilted_mean_bound',q_geom),('peak_lower',M),('q1_squared_over_peak',q1*q1/M)]:print(k,m.nstr(v,18))
