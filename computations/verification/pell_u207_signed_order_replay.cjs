const run = (r=207,K=10)=>{
  const check=(b,m)=>{if(!b)throw Error(m)};
  function isqrt(n){
    if(n<2n)return n;
    let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));
    for(;;){const y=(x+n/x)/2n;if(y>=x)return x;x=y}
  }
  function ceilSqrt(n){const a=isqrt(n);return a*a===n?a:a+1n}
  const R=k=>k===0?4:[1].includes(Math.abs(k))?2:
      Math.abs(k)===7?-2:[6,8].includes(Math.abs(k))?-1:0;
  const support=[];
  for(let l=-1;l<=1;l++)for(let k=-9;k<=9;k++){
    const a=l===0?(Math.abs(k)===7?2000:0)+100*R(k)-(k===0?400:0):-3*R(k);
    const b=l===0?-5*(R(k-1)-R(k+1)):-4*l*R(k);
    if(a||b)support.push([BigInt(l),BigInt(k),BigInt(a),BigInt(b)]);
  }
  check(support.length===32,"support");
  const mass=support.reduce((s,[l,k,a,b])=>s+ceilSqrt((a*a+b*b)*10n**12n),0n);
  check(mass*1000n<1151n*4000n*10n**6n,"mass");
  let N=1n,v=0n;
  for(let j=0;j<r;j++)[N,v]=[N+2n*v,N+v];
  check(N*N-2n*v*v===-1n&&N%2n===1n,"odd Pell norm");
  check(N===8580979595478143954656616202175343242743343779428011232600606964941898988567007n,"dimension");
  const mod=x=>((x%=N)<0n?x+N:x);
  const step=([l,k])=>[mod(3n*l+4n*k),mod(2n*l+3n*k)];
  const A=support.map(([l,k])=>[[mod(l),mod(k)]]);
  for(const a of A){
    for(let j=1;j<=r;j++)a.push(step(a[j-1]));
    check(a[r][0]===a[0][0]&&a[r][1]===a[0][1],"orbit recurrence");
  }
  let variance=0n;
  const outputByLabel=new Map();
  for(let p=0;p<support.length;p++){
    const [, ,a,b]=support[p];
    for(let i=0;i<r;i++){
      const [l,k]=A[p][i], key=l*N+k;
      const [x,y]=outputByLabel.get(key)??[0n,0n];
      outputByLabel.set(key,[x+a,y+b]);
    }
  }
  for(const [a,b] of outputByLabel.values())variance+=a*a+b*b;
  check(variance===BigInt(r)*6603188n,"variance");
  const Q=10n**12n, pi=3141592653589793n;
  const signScale=10n**25n;
  function atanBounds(q,m){
    let lo=0n,hi=0n;
    for(let j=0;j<m;j++){
      const k=BigInt(2*j+1), f=signScale/(k*q**k);
      if(j%2){lo-=f+1n;hi-=f}else{lo+=f;hi+=f+1n}
    }
    const k=BigInt(2*m+1);
    check(k*q**k>signScale,"atan tail");
    return [lo-1n,hi+1n];
  }
  const [alo,ahi]=atanBounds(5n,20),[blo,bhi]=atanBounds(239n,8);
  const plo=16n*alo-4n*bhi,phi=16n*ahi-4n*blo;
  check(plo>(pi-1n)*10n**10n&&phi<(pi+1n)*10n**10n,"pi grid");
  check(phi*7n<22n*signScale&&phi*phi<10n*signScale**2n,"pi crude bounds");
  let fac19=1n;
  for(let k=2n;k<=19n;k++)fac19*=k;
  check(Q*8n**19n<5n**19n*fac19,"sine tail");
  const phaseCache=new Map();
  function comm(det){
    let D=mod(det);
    if(2n*D>N)D-=N;
    if(D===0n)return 0n;
    const absD=D<0n?-D:D;
    let m=phaseCache.get(absD);
    if(m===undefined){
      const x=pi*absD*Q/(10n**15n*N);
      let s=x, pow=x, scale=1n, fac=1n;
      for(let j=1;j<=8;j++){
        pow*=x*x;scale*=Q*Q;fac*=BigInt((2*j)*(2*j+1));
        const term=pow/(scale*fac);
        s+=j%2?-term:term;
      }
      m=2n*s;
      phaseCache.set(absD,m);
    }
    return (D<0n)!==((D&1n)===1n)?-m:m;
  }
  function split(a,b){return [a,Math.floor((a+b)/2),b]}
  const root=split(0,r);
  const nodes=[root,split(0,root[1]),split(root[1],r)];
  const masks=new Map();
  const h=(r-1)/2;
  for(let d=-h;d<=h;d++){
    if(Math.abs(d)<=h-K)continue;
    const entries=nodes.map(([a,m,b])=>
      Array.from({length:m-a},(_,j)=>a+j).filter(i=>{
        const j=(i+d+r)%r;return j>=m&&j<b;
      }));
    if(entries.some(a=>a.length))masks.set(d,entries);
  }
  const orbits=new Map();
  let templates=0, occurrences=0;
  for(const [d,entries] of masks){
    for(let p=0;p<support.length;p++)for(let q=0;q<support.length;q++){
      const [l,k,a,b]=support[p], [,,c,e]=support[q];
      const [ll,kk]=A[q][(d+r)%r];
      const f=comm(l*kk-k*ll);
      if(!f)continue;
      const [X,Y]=[mod(l+ll),mod(k+kk)];
      check(X!==0n||Y!==0n,"zero output with nonzero phase");
      let x=X,y=Y, minX=x,minY=y, shift=0;
      for(let j=1;j<r;j++){
        [x,y]=step([x,y]);
        if(x<minX||(x===minX&&y<minY)){minX=x;minY=y;shift=j}
        check(x!==X||y!==Y,"proper output period");
      }
      const key=minX*N+minY;
      const m=orbits.get(key)??[];
      if(!m.length)orbits.set(key,m);
      m.push([shift,entries,-f*(a*e+b*c),f*(a*c-b*e)]);
      templates++;
      occurrences+=entries.reduce((s,w)=>s+w.length,0);
    }
  }
  const sums=nodes.map(()=>0n);
  const nonzero=nodes.map(()=>0);
  for(const orbit of orbits.values()){
    for(let g=0;g<nodes.length;g++){
      const X=Array(r).fill(0n),Y=Array(r).fill(0n);
      for(const [shift,entries,a,b] of orbit)for(const i of entries[g]){
        let k=i-shift;if(k<0)k+=r;
        X[k]+=a;Y[k]+=b;
      }
      for(let k=0;k<r;k++){
        sums[g]+=X[k]*X[k]+Y[k]*Y[k];
        if(X[k]||Y[k])nonzero[g]++;
      }
    }
  }
  const Dcoef=4000n**2n*Q;
  const upperMagnitudes=support.map(([l,k,a,b])=>ceilSqrt((a*a+b*b)*10n**12n));
  let tail=0n;
  for(let d=1;d<=h-K;d++)for(let p=0;p<support.length;p++){
    const [l,k]=support[p];
    for(let q=0;q<support.length;q++){
      const [L,H]=A[q][d];
      let D=mod(l*H-k*L);
      if(2n*D>N)D=N-D;
      tail+=upperMagnitudes[p]*upperMagnitudes[q]*D;
    }
  }
  const Rr=BigInt(r);
  const tailNum=44n*Rr*tail, tailDen=7n*N*Dcoef;
  const roundNum=24n*Rr*(Rr-1n)*1151n**2n;
  const roundDen=2n*Q*10n**6n;
  const normNum=sums.map(ceilSqrt).reduce((s,a)=>s+a,0n);
  const totDen=Dcoef*tailDen*roundDen;
  const totNum=normNum*tailDen*roundDen+tailNum*Dcoef*roundDen+roundNum*Dcoef*tailDen;
  const ten80=10n**80n;
  check(totNum*N*N*100000n<5366n*totDen*2n*ten80**2n,"delta < .05366");
  check(totNum*N*N*10n**12n < 53658198031n*totDen*2n*ten80**2n,"delta < .053658198031");
  const slopeNum=79312n, slopeDen=100000n;
  check(N*N*variance*slopeDen**2n<slopeNum**2n*(4000n*ten80)**2n,"x < .79312");
  const den=100000n, dNum=5366n, arcNum=5370n;
  check(4n*dNum**2n*den**2n<arcNum**2n*(4n*den**2n-dNum**2n),"arc < .05370");
  const y=slopeNum+arcNum;
  const cosNum=720n*den**6n-360n*y*y*den**4n+30n*y**4n*den**2n-y**6n;
  check(cosNum*10000n>6623n*720n*den**6n,"trace > .6623");
  check(6n*(88n*Rr)**2n*10000n<36n*49n*N*N,"sinc > .9999 for L <= 4");
  check(6623n*9999n>6620n*10000n,"deficit > .331");
  const intDen=9n*60n*5n**6n;
  const intMonomial=k=>3n**k*(intDen/(9n*k*5n**k));
  for(const [L,varNum] of [[1n,238n],[4n,601n]]){
    let lower=0n;
    for(const [p,w] of [[0n,9n],[2n,-30n],[4n,25n]]){
      lower+=2n*w*(L*intMonomial(p+1n)-intMonomial(p+2n));
    }
    check(625n*(L*intDen-lower)===varNum*intDen,"CUE integral");
  }
  check(601n*25n<123n**2n,"CUE length-four deficit");
  return {r,K,N:String(N),variance:String(variance),mass:String(mass),
      tail:String(tail),
      tailMajorant:Number(tailNum*10n**12n/tailDen+1n)/1e12,
      errMajorant:Number(roundNum)/Number(roundDen),
      deltaMajorant:Number(totNum*N*N*10n**12n/(totDen*2n*ten80**2n)+1n)/1e12,
      sizes:[orbits.size,templates,occurrences],nonzero,
      sums:sums.map(String),
      numerators:sums.map(s=>String(ceilSqrt(s))),
      norms:sums.map(s=>Number(ceilSqrt(s))/Number(4000n**2n*Q))};
};
console.log(run(207, 10));
