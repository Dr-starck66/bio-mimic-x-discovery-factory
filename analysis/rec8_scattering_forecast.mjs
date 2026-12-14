import {inflateRawSync} from 'node:zlib';
import {createHash} from 'node:crypto';
const specs=[[20,'M'],[21,'I'],[22,'M'],[24,'G']];
const root='https://pmc-oa-opendata.s3.amazonaws.com/PMC12618256.1/43587_2025_997_MOESM';
function sheet(b){let xml;for(let i=0;i<b.length-46;i++){if(b.readUInt32LE(i)!==0x02014b50)continue;let n=b.readUInt16LE(i+28),x=b.readUInt16LE(i+30),c=b.readUInt16LE(i+32),p=b.readUInt32LE(i+42),s=b.readUInt32LE(i+20),k=b.subarray(i+46,i+46+n).toString();if(k==='xl/worksheets/sheet1.xml'){let start=p+30+b.readUInt16LE(p+26)+b.readUInt16LE(p+28);let v=b.subarray(start,start+s);xml=(b.readUInt16LE(i+10)===8?inflateRawSync(v):v).toString();break;}i+=45+n+x+c;}if(!xml)throw Error('missing sheet');return [...xml.matchAll(/<row\b[^>]*>([\s\S]*?)<\/row>/g)].map(m=>Object.fromEntries([...m[1].matchAll(/<c\b([^>]*?)(?:\/>|>([\s\S]*?)<\/c>)/g)].flatMap(c=>{let v=c[2]?.match(/<v>(.*?)<\/v>/)?.[1];return v===undefined||c[1].includes('t="s"')?[]:[[c[1].match(/\br="([A-Z]+)\d+"/)[1],+v]]})));}
const idx=k=>[...k].reduce((a,c)=>a*26+c.charCodeAt(0)-64,0);
const mean=x=>x.reduce((a,b)=>a+b,0)/x.length;
const median=x=>{let a=[...x].sort((a,b)=>a-b);return(a[Math.floor((a.length-1)/2)]+a[Math.floor(a.length/2)])/2};
const hash=x=>createHash('sha256').update(JSON.stringify(x)).digest('hex');
let data=[],manifest=[];
for(const [n,t] of specs){let r=await fetch(root+n+'_ESM.xlsx',{signal:AbortSignal.timeout(10000)});if(!r.ok)throw Error('HTTP '+r.status);let b=Buffer.from(await r.arrayBuffer());let blocks=[];for(let row of sheet(b)){if(row[t]===0)blocks.push([]);if(blocks.length&&Number.isFinite(row[t]))blocks.at(-1).push(row);}
let count=0;for(let [j,block] of blocks.entries()){const times=Array.from({length:21},(_,i)=>6*i),rows=times.map(v=>block.find(r=>r[t]===v));if(rows.some(r=>!r))continue;for(let k of Object.keys(rows[0]).filter(k=>idx(k)>idx(t))){let v=rows.map(r=>r[k]);if(!v.every(Number.isFinite))continue;data.push({n,id:n+':'+j+':'+k,v});count++;}}manifest.push({n,count,sha256:createHash('sha256').update(b).digest('hex')});}
const groups=new Map();for(let d of data){let k=hash(d.v.slice(0,16));if(!groups.has(k))groups.set(k,[]);groups.get(k).push(d);}
const samePrefixConflicting=[...groups.values()].filter(g=>new Set(g.map(d=>d.v[20])).size>1).length;
const single=[...groups.values()].filter(g=>new Set(g.map(d=>d.v[20])).size===1).map(g=>({...g[0],sources:[...new Set(g.map(d=>d.n))]}));
const last=d=>d.v[10], smooth=d=>median(d.v.slice(6,11)), trend=d=>Math.max(0,last(d)+5*(last(d)-d.v[5])/5), robust=d=>Math.max(0,smooth(d)+2*(median(d.v.slice(6,11))-median(d.v.slice(1,6))));
const models={persistence:last,median5:smooth,linear_extrapolation:trend,robust_trend:robust};
const metrics=(ds,p)=>({n:ds.length,mae:mean(ds.map(d=>Math.abs(p(d)-d.v[20]))),rmse:Math.sqrt(mean(ds.map(d=>(p(d)-d.v[20])**2)))});
const result={manifest,records:data.length,unique90:groups.size,conflicting90:samePrefixConflicting,uniqueEligible:single.length,task:'predict 120-minute scattering volume from 0–60 minute observations; fixed scores, no fitting; deduplication using 0–90 min prefix for audit only; results exploratory',pooled:Object.fromEntries(Object.entries(models).map(([k,p])=>[k,metrics(single,p)])),exclusiveWorkbook:{}};
for(const [n] of specs){let ds=single.filter(d=>d.sources.length===1&&d.sources[0]===n);if(ds.length)result.exclusiveWorkbook[n]=Object.fromEntries(Object.entries(models).map(([k,p])=>[k,metrics(ds,p)]));}
if(!single.length||Object.values(result.pooled).some(m=>!Number.isFinite(m.mae)))throw Error('invalid benchmark');console.log(JSON.stringify(result));