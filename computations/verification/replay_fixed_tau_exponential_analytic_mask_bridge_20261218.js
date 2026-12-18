// Rational boundary guards for the analytic mask bridge; no quantum or contour numerical run.
const F=(a,b=1)=>[BigInt(a),BigInt(b)], lt=(x,y)=>x[0]*y[1]<y[0]*x[1],
  mul=(x,y)=>F(x[0]*y[0],x[1]*y[1]), div=(x,y)=>F(x[0]*y[1],x[1]*y[0]),
  add=(x,y)=>F(x[0]*y[1]+y[0]*x[1],x[1]*y[1]),
  sub=(x,y)=>F(x[0]*y[1]-y[0]*x[1],x[1]*y[1]);
const must=(b,s)=>{if(!b)throw Error(s);};
const A=F(6,100),delta=F(3,1000), t=div(delta,F(2)), a=F(1,100000), kappa=F(100);
const outer=add(A,delta), inner=sub(A,delta);
must(lt(mul(F(2),outer),F(1,7)),'disjoint outer strips');
must(lt(mul(F(8),F(64,1000)),F(11,14)),'unique digit on local nine-date window');
const lambdaLo=F(58,10),lam4=mul(mul(lambdaLo,lambdaLo),mul(lambdaLo,lambdaLo));
const maxPrinciple=add(F(3,56),div(F(128,1000),lam4));
must(lt(add(maxPrinciple,F(1,1000000)),inner),'fixed four-step weak/strong guard');
const near=div(mul(t,t),mul(F(8),kappa)),far=mul(F(12,100),mul(a,t));
const perN=F(1,10000000000n);
must(lt(mul(F(2),perN),mul(F(6),near))&&lt(mul(F(2),perN),mul(F(6),far)),'contour gap absorbs polynomial');
const wordPressure=F(1,10000000000000n), band=F(7,4);
must(lt(add(mul(band,wordPressure),F(1,100000000000n)),perN),'word pressure leaves stated signed remainder');
const result={pass:true,checks:"disjoint masks, unique digit, local max principle, both contour exponents, positive pressure budget"};
if(typeof text==='function')text(result);else console.log(JSON.stringify(result));
