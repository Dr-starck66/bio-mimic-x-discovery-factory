// Synthetic benchmark, NOT biological validation. Node.js, no dependencies.
// Predefined scenarios; independent train/test simulation; fixed shrinkage rule.
// Four contexts, eight independent noisy contrast measurements per context.
function run(){
 let seed=20261206;
 function u(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed+0.5)/4294967296}
 function z(){return Math.sqrt(-2*Math.log(u()))*Math.cos(2*Math.PI*u())}
 const scenarios={homogeneous:[10,10,10,10],heterogeneous:[-15,-5,15,25],one_failure:[-10,15,15,15],null:[0,0,0,0]};
 const mean=a=>a.reduce((s,x)=>s+x,0)/a.length;
 const out={};
 for(const [name,truth] of Object.entries(scenarios)){
  const scores=Object.fromEntries(['pooled','interaction','adaptive'].map(k=>[k,{sse:0,miss:0,negative:0,false_alarm:0,nonnegative:0,n:0}]));
  for(let r=0;r<1000;r++){
   const train=truth.map(t=>Array.from({length:8},()=>t+20*z()));
   const m=train.map(mean),g=mean(m);
   const v=mean(train.map((a,i)=>a.reduce((s,x)=>s+(x-m[i])**2,0)/7))/8;
   const between=m.reduce((s,x)=>s+(x-g)**2,0)/3;
   const weight=between>0?Math.max(0,1-v/between):0;
   const pred={pooled:m.map(()=>g),interaction:m,adaptive:m.map(x=>g+weight*(x-g))};
   // Independently generated held-out measurements; true effects known in simulation.
   const test=truth.map(t=>mean(Array.from({length:8},()=>t+20*z())));
   for(const [k,p] of Object.entries(pred)) for(let i=0;i<4;i++){
    const s=scores[k];s.sse+=(p[i]-test[i])**2;s.n++;
    if(truth[i]<0){s.negative++;if(p[i]>=0)s.miss++}
    else{s.nonnegative++;if(p[i]<0)s.false_alarm++}
   }
  }
  out[name]=Object.fromEntries(Object.entries(scores).map(([k,s])=>[k,{rmse:+Math.sqrt(s.sse/s.n).toFixed(3),miss_rate:s.negative?+(s.miss/s.negative).toFixed(3):null,false_alarm_rate:s.nonnegative?+(s.false_alarm/s.nonnegative).toFixed(3):null,n:s.n}]));
 }
 if(Object.values(out).some(a=>Object.values(a).some(s=>!Number.isFinite(s.rmse)||s.n!==4000)))throw Error('invalid results');
 return out;
}
console.log(JSON.stringify(run(),null,2));