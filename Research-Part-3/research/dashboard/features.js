const names5=['sst_celsius','wind_speed_m_s','precipitation_mm_day','air_temperature_celsius','relative_humidity_percent']
function dayNum(s){
 const t=Date.parse(s+'T00:00:00Z')
 if(!Number.isFinite(t)||new Date(t).toISOString().slice(0,10)!==s)throw Error('Use dates in YYYY-MM-DD format.')
 return t/86400000
}
const iso5=d=>new Date(d*86400000).toISOString().slice(0,10)
function nearest5(db,x,y){
 if(!(x>=86.5&&x<=89.5&&y>=21&&y<=22.2))throw Error('Location is outside the study window.')
 let best=Infinity,k
 for(let id in db){
 let g=db[id],distance=Math.hypot((x-g[0])*103.7,(y-g[1])*111.2)
 if(distance<best){best=distance;k=id}
 }
 if(best>2.95)throw Error('No study grid within 2.95 km. Choose a location on the study grid.')
 return [k,best]
}
function med(a){let s=a.slice().sort((a,b)=>a-b),n=s.length;return n?(s[(n-1)>>1]+s[n>>1])/2:NaN}
function build5(g,ds,env,extra=[]){
 const d=dayNum(ds),m=Number(ds.slice(5,7)),ref=g[2][m]
 if(ds<'2023-01-01')throw Error('Select a date from 2023 onward.')
 if(!ref)throw Error('This grid lacks a reliable baseline for that calendar month.')
 if(env.length!==5||!env.every(Number.isFinite)||env[1]<0||env[2]<0||env[4]<0||env[4]>100)throw Error('Provide five numbers, nonnegative wind and rainfall, and humidity from 0 to 100%.')
 let obs=g[3].filter(r=>r[0]<d)
 if(ds>'2024-01-01'){
 const added=extra.filter(r=>r[0]<d&&r[0]>=d-30&&r[0]>=dayNum('2024-01-01'))
 if(!added.length)throw Error('Add recent grid-level chlorophyll history for this date. Built-in coverage ends on 31 December 2023.')
 obs=obs.concat(added).sort((a,b)=>a[0]-b[0])
 }
 if(!obs.length)throw Error('No previous reading for this location.')
 const [last,prev]=obs.at(-1),window5=n=>obs.filter(r=>r[0]>=d-n).map(r=>r[1]),a=window5(7),b=window5(14),c=window5(30)
 const summaries=[prev,a.reduce((s,v)=>s+v,0)/a.length,med(a),med(b),med(c)],theta=2*Math.PI*m/12
 return [...env,Math.sin(theta),Math.cos(theta),g[0],g[1],prev,d-last,summaries[1],summaries[2],a.length,summaries[3],b.length,summaries[4],...summaries.map(v=>(v-ref[0])/(1.4826*ref[1]))]
}
