// Synthetic repeat only. Node.js, no dependencies.
function benchmark(){
let seed=20261207;function u(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return(seed+.5)/4294967296}function z(){return Math.sqrt(-2*Math.log(u()))*Math.cos(2*Math.PI*u())}
const scenarios={homogeneous:[10,10,10,10],heterogeneous:[-15,-5,15,25],one_failure:[-10,15,15,15],null:[0,0,0,0]}; const mean=a=>a.reduce((s,x)=>s+x,0)/a.length;const results={};
for(const [name,truth] of Object.entries(scenarios)){
const stats=Object.fromEntries(["classic","adaptive","guard"].map(k=>[k,{n:0,negative:0,miss:0,uncertain_negative:0,nonnegative:0,alarm:0,uncertain:0,positive:0}]));
for(let r=0;r<1000;r++){
const train=truth.map(t=>Array.from({length:8},()=>t+20*z())),m=train.map(mean),g=mean(m),v=mean(train.map((a,i)=>a.reduce((s,x)=>s+(x-m[i])**2,0)/7))/8,b=m.reduce((s,x)=>s+(x-g)**2,0)/3,w=b>0?Math.max(0,1-v/b):0,a=m.map(x=>g+w*(x-g));
for(let i=0;i<4;i++){const se=Math.sqrt(train[i].reduce((s,x)=>s+(x-m[i])**2,0)/56);const klass=m[i]<0?"negative":"positive",ad=a[i]<0?"negative":"positive";const guard=m[i]+2.365*se<0?"negative":m[i]-2.365*se>0&&a[i]>0?"positive":"uncertain";for(const [k,d] of Object.entries({classic:klass,adaptive:ad,guard})){const s=stats[k];s.n++;if(d==="uncertain")s.uncertain++;if(d==="positive")s.positive++;if(truth[i]<0){s.negative++;if(d==="positive")s.miss++;if(d==="uncertain")s.uncertain_negative++;}else{s.nonnegative++;if(d==="negative")s.alarm++;}}}}
results[name]=Object.fromEntries(Object.entries(stats).map(([k,s])=>[k,{false_reassurance:s.negative? s.miss/s.negative:null,uncertain_negative:s.negative?s.uncertain_negative/s.negative:null,negative_alarm:s.nonnegative?s.alarm/s.nonnegative:null,abstention:s.uncertain/s.n,n:s.n}]));
}return results;
}
console.log(JSON.stringify(benchmark(),null,2));
