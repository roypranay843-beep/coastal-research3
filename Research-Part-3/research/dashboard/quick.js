const ui=id=>document.getElementById(id)
const labels5=['Sea surface (°C)','Wind speed (m/s)','Rainfall (mm/day)','Air temperature (°C)','Humidity (%)']
ui('measure5').innerHTML=labels5.map((s,i)=>'<label>'+s+'<input required type="number" step="any" id="m5'+i+'" '+([1,2,4].includes(i)?'min="0"':'')+(i===4?' max="100"':'')+'></label>').join('')
let archive5,example5=false,revision5=0
function csvLink(id,rows){
 const a=ui(id)
 if(a.href)URL.revokeObjectURL(a.href)
 a.href=URL.createObjectURL(new Blob([rows.map(r=>r.map(x=>Number.isNaN(x)?'':x).join(',')).join('\r\n')],{type:'text/csv'}))
 a.hidden=false
}
function clear5(){
 revision5++
 ui('scoreout').replaceChildren()
 ui('feedback').textContent=''
 ui('save5').hidden=ui('features5').hidden=true
}
function sync5(){
 clear5()
 const date=ui('when5').value
 ui('historyPanel').open=date>'2024-01-01'
 ui('templateH').hidden=true
 if(!archive5)return
 try{
 const [id,dist]=nearest5(archive5,+ui('lon5').value,+ui('lat5').value)
 let d=dayNum(date),g=archive5[id]
 ui('gridnote').textContent=id+' · '+dist.toFixed(2)+' km from selection · '+(!g[2][+date.slice(5,7)]?'No monthly baseline':date>'2024-01-01'?'Additional history required':'Built-in history available')
 csvLink('templateH',[['date','grid_id','chlorophyll_a_mg_m3'],...Array.from({length:30},(_,i)=>[iso5(d-30+i),id,'']).filter(r=>r[0]>='2024-01-01')])
 }catch(e){ui('gridnote').textContent=e.message}
}
function toggle5(){
 const batch=ui('entry5').value==='csv'
 ui('measure5').hidden=batch;ui('csv5').hidden=!batch
 for(let el of ui('measure5').querySelectorAll('input'))el.disabled=batch
 ui('env5').required=batch
}
ui('form5').oninput=()=>{clear5();example5=false;ui('sampleNote').textContent=''}
for(let k of ['when5','lon5','lat5'])ui(k).onchange=sync5
ui('entry5').onchange=toggle5
ui('sample5').onclick=()=>{
 ui('entry5').value='manual'
 ui('when5').value='2024-01-01'
 ui('lon5').value='88.22'
 ui('lat5').value='21.30'
 ui('extra5').value=''
 toggle5();sync5()
 ;[27,4,1,26,78].forEach((v,i)=>ui('m5'+i).value=v)
 example5=true;ui('sampleNote').textContent='Synthetic weather example'
}
async function parse5(file,keys){
 if(!file)throw Error('Choose a CSV file.')
 const split=l=>l.split(',').map(t=>t.trim().replace(/^"|"$/g,''))
 let lines=(await file.text()).trim().split(/\r?\n/).filter(l=>l.trim()),h=split(lines.shift()||'')
 if(new Set(h).size!==h.length||keys.some(k=>!h.includes(k)))throw Error('Required columns — '+keys.join(', '))
 if(!lines.length||lines.length>200000)throw Error('Provide 1 to 200,000 CSV rows.')
 return lines.map((line,i)=>{
 const r=split(line)
 if(r.length!==h.length||keys.some(k=>!r[h.indexOf(k)]))throw Error('Missing or invalid field in data row '+(i+1))
 return Object.fromEntries(h.map((k,j)=>[k,r[j]]))
 })
}
ui('form5').onsubmit=async event=>{
 event.preventDefault();clear5()
 let rev=revision5,f=ui('feedback');f.className='';f.textContent='Preparing model inputs…'
 try{
 if(!archive5)throw Error('Grid data unavailable. Refresh and try again.')
 model??=await fetch('trees.json').then(r=>r.json())
 const extras=new Map(),seen=new Set(),cache=new Map()
 if(ui('extra5').files.length){
 for(let r of await parse5(ui('extra5').files[0],['date','grid_id','chlorophyll_a_mg_m3'])){
 let k=r.grid_id,v=Number(r.chlorophyll_a_mg_m3),d=dayNum(r.date)
 if(!Object.hasOwn(archive5,k)||!(v>0&&Number.isFinite(v))||seen.has(k+d))throw Error('Check grid IDs, positive chlorophyll values and duplicate dates in history.')
 seen.add(k+d);if(!extras.has(k))extras.set(k,[])
 extras.get(k).push([d,v])
 }}
 const rows=ui('entry5').value==='csv'?await parse5(ui('env5').files[0],names5):[Object.fromEntries(names5.map((k,i)=>[k,ui('m5'+i).value]))]
 if(rev!==revision5)return
 const inputs=[],results=[],counts={Green:0,Yellow:0,Red:0}
 for(let [i,r] of rows.entries()){
 try{
 let ds=r.date??ui('when5').value,x=+(r.longitude??ui('lon5').value),y=+(r.latitude??ui('lat5').value)
 if(['date','longitude','latitude'].some(k=>k in r)&&!['date','longitude','latitude'].every(k=>r[k]))throw Error('Include date, longitude and latitude together or omit all three.')
 let key=x+','+y
 if(!cache.has(key))cache.set(key,nearest5(archive5,x,y)[0])
 let id=cache.get(key),v=build5(archive5[id],ds,names5.map(k=>Number(r[k])),extras.get(id))
 let [n,a,h,w]=evaluateRow(model,v.map(Math.fround))
 if(!Number.isFinite(n+a+h))throw Error('Invalid model result.')
 counts[w]++;inputs.push(v);results.push([i+1,ds,id,iso5(dayNum(ds)-v[10]),n,a,h,w])
 }catch(e){throw Error('Row '+(i+1)+' — '+e.message)}
 if(i%500===499){f.textContent='Scored '+(i+1)+' of '+rows.length;await new Promise(r=>setTimeout(r,0));if(rev!==revision5)return}
 }
 let headers=['Row','Date','Grid','Last reading','Normal','Moderate','High','Warning']
 f.textContent=(example5?'Synthetic example · ':'')+Object.entries(counts).map(([k,v])=>k+' '+v).join(' · ')+(rows.length>20?' · First 20 shown':'')
 ui('scoreout').innerHTML='<table><tr>'+headers.map(h=>'<th>'+h+'</th>').join('')+'</tr>'+results.slice(0,20).map(r=>'<tr>'+r.map((v,i)=>'<td class="'+(i===7?v.toLowerCase():'')+'">'+(i>=4&&i<=6?(v*100).toFixed(2)+'%':v)+'</td>').join('')+'</tr>').join('')+'</table>'
 csvLink('save5',[headers,...results]);csvLink('features5',[model.names,...inputs])
 }catch(e){if(rev===revision5){f.className='error';f.textContent=e.message;if(e.message.includes('history'))ui('historyPanel').open=true}}
}
ui('submit5').disabled=true
fetch('history.json').then(r=>r.json()).then(db=>{archive5=db;sync5();ui('submit5').disabled=false}).catch(()=>ui('gridnote').textContent='Could not load historical data. Refresh to retry.')
