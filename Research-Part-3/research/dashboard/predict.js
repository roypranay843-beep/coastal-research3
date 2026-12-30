function evaluateRow(model,x){
 let scores=model.bias.slice(),p=0,l=0
 for(let depth of model.depth){
  let k=0
  for(let j=0;j<depth;j++){
   let [f,b]=model.cuts[model.splits[p++]]
   if(x[f]>b)k+=1<<j
  }
  for(let j=0;j<3;j++)scores[j]+=model.leaves[l+3*k+j]
  l+=3*(1<<depth)
 }
 let max=Math.max(...scores),ex=scores.map(s=>Math.exp(s-max)),total=ex.reduce((a,b)=>a+b)
 let pr=ex.map(a=>a/total)
 return [...pr,pr[2]>=0.12500000000000003?'Red':pr[1]+pr[2]>=0.15000000000000002?'Yellow':'Green']
}
function scoreCSV(model,raw){
 const rows=raw.trim().split(/\r?\n/).filter(l=>l.trim())
 const split=l=>l.split(',').map(v=>v.trim().replace(/^"|"$/g,''))
 let header=split(rows.shift()||''),idx=model.names.map(n=>header.indexOf(n))
 if(idx.includes(-1)||new Set(header).size!==header.length)throw Error('Use the example column names once each. Missing fields include '+model.names.filter((n,i)=>idx[i]<0).join(', '))
 if(!rows.length||rows.length>200000)throw Error('Choose a file with 1 to 200,000 data rows.')
 return rows.map((r,i)=>{
 let fields=split(r),x=idx.map(k=>fields[k]===''||/^nan$/i.test(fields[k])?NaN:Math.fround(Number(fields[k])))
 if(fields.length!==header.length||x.some((v,k)=>!Number.isFinite(v)&&(k<9||k===13||k===15||!/^($|nan$)/i.test(fields[idx[k]])))||x[7]<86.5||x[7]>89.5||x[8]<21||x[8]>22.2||Math.abs(x[5]**2+x[6]**2-1)>.00201||![x[13],x[15]].every(Number.isInteger)||x[13]<0||x[13]>7||x[15]<x[13]||x[15]>14)
 throw Error('Check fields, location, monthly encoding or observation counts in data row '+(i+1)+'.')
 return [i+1,Number(fields[idx[7]]),Number(fields[idx[8]]),...evaluateRow(model,x)]
 })
}
