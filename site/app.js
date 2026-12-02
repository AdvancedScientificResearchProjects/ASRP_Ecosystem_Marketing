/* ASRP Money Engine — financial-analysis WebGL view.
   The renderer separates cash, owner claims, modelled potential and targets. */
const DATA = JSON.parse(document.getElementById('graph-data').textContent);
const SOURCES = JSON.parse(document.getElementById('source-data').textContent);
const nodeBy = Object.fromEntries(DATA.nodes.map(n => [n.id, n]));
const edgeBy = Object.fromEntries(DATA.edges.map(e => [e.id, e]));
const sourceBy = Object.fromEntries(SOURCES.map(s => [s.id, s]));
const statusColors = {
  VERIFIED_REPOSITORY_EVIDENCE:'#35d39a', VERIFIED_PUBLIC_ASSET:'#35d39a', PUBLIC_SOURCE:'#55b8ff',
  MODELLED_POTENTIAL:'#f2c14e', OWNER_STATED_NOT_VERIFIED:'#ff9f43', TARGET:'#7aa7ff',
  CONCEPT:'#b28cff', UNKNOWN:'#ff6b6b', REQUIRES_VERIFICATION:'#ff9f43', PUBLIC_SOURCE_UNRETRIEVED:'#ff9f43'
};
let FINANCIAL = [];
let lang = 'en', paused = false, viewMode = 'money', activeContour = null, selectedFinance = null, selectedNode = null;
let zoom = 1, pitch = -0.08, yaw = 0.18, dragging = false, lastX = 0, lastY = 0, labelsDirty = true;
const text = n => n?.['label_' + lang] || n?.label_en || '';
const detailText = n => n?.['detail_' + lang] || n?.detail_en || '';
const statusText = s => String(s || '').replaceAll('_', ' ');
const money = value => value == null ? 'UNKNOWN' : '$' + Number(value).toLocaleString('en-US', {maximumFractionDigits:0});
const moneyRange = f => {
  if (f.gross_amount_low != null && f.gross_amount_high != null) return `${money(f.gross_amount_low)}–${money(f.gross_amount_high)}`;
  if (f.gross_amount_base != null) return `${money(f.gross_amount_low)} / ${money(f.gross_amount_base)} / ${money(f.gross_amount_high)}`;
  if (f.gross_amount != null) return money(f.gross_amount);
  return 'UNKNOWN';
};
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#039;'}[c]));
const color = status => statusColors[status] || '#9fb0d2';
const hex = s => { const h = s.replace('#',''); return [parseInt(h.slice(0,2),16)/255,parseInt(h.slice(2,4),16)/255,parseInt(h.slice(4,6),16)/255]; };

function buildShell() {
  const header = document.querySelector('header');
  header.querySelector('#title').textContent = lang === 'en' ? 'ASRP Money Engine' : 'Финансовый двигатель ASRP';
  header.querySelector('#subtitle').textContent = lang === 'en' ? 'Read the system from evidence to cash — not from decoration' : 'Читайте систему от доказательств к деньгам — не по декорациям';
  if (!document.querySelector('#metrics')) {
    const metrics = document.createElement('section'); metrics.id = 'metrics'; header.after(metrics);
  }
  const left = document.querySelector('.panel.left');
  left.innerHTML = `<div class="panel-title">${lang === 'en' ? 'How to read it' : 'Как читать схему'}</div>
    <div class="read-path"><b>1</b><span>${lang === 'en' ? 'Choose a view' : 'Выберите режим'}</span><b>2</b><span>${lang === 'en' ? 'Follow arrows' : 'Следуйте стрелкам'}</span><b>3</b><span>${lang === 'en' ? 'Inspect evidence' : 'Откройте доказательства'}</span></div>
    <h2>${lang === 'en' ? 'Views' : 'Режимы'}</h2><div id="views" class="view-buttons"></div>
    <h2>${lang === 'en' ? 'Financial contours' : 'Финансовые контуры'}</h2><div id="contours"></div>
    <h2>${lang === 'en' ? 'Flow filters' : 'Фильтры потоков'}</h2>
    <div class="flow-filters">${['all','money','education','data','research','product','attention','legal','credential','role','market'].map(x => `<label><input type="checkbox" data-flow="${x}" ${x === 'all' || x === 'money' ? 'checked' : ''}> ${x === 'all' ? (lang === 'en' ? 'All' : 'Все') : x}</label>`).join('')}</div>
    <div class="legend"><span class="live"></span>${lang === 'en' ? 'verified / repository' : 'проверено / репозиторий'}<br><span class="model"></span>${lang === 'en' ? 'modelled potential' : 'модельный потенциал'}<br><span class="owner"></span>${lang === 'en' ? 'owner-stated, unverified' : 'заявлено владельцем, не проверено'}<br><span class="target"></span>${lang === 'en' ? 'target / concept' : 'цель / концепция'}<br><span class="unknown"></span>${lang === 'en' ? 'unknown / blocked' : 'неизвестно / заблокировано'}</div>`;
  if (!document.querySelector('#edge-labels')) { const layer = document.createElement('div'); layer.id = 'edge-labels'; document.querySelector('#viewport').appendChild(layer); }
  const right = document.querySelector('.panel.right');
  right.innerHTML = `<div id="detail"><h2>${lang === 'en' ? 'Select a line or node' : 'Выберите поток или узел'}</h2><p>${lang === 'en' ? 'The map separates received cash from claims, models and targets.' : 'Карта отделяет полученные деньги от заявлений, моделей и целей.'}</p></div><div id="ledger"></div>`;
  document.querySelector('#pause').textContent = paused ? (lang === 'en' ? 'Play' : 'Пуск') : (lang === 'en' ? 'Pause' : 'Пауза');
  document.querySelector('#reset').textContent = lang === 'en' ? 'Reset view' : 'Сбросить вид';
}

const canvas = document.querySelector('#glcanvas');
const labels = document.querySelector('#labels');
const viewport = document.querySelector('#viewport');
let edgeLabels;
const gl = canvas.getContext('webgl', {antialias:true, alpha:false});
const fallback = document.querySelector('#webgl-fallback');

const MONEY_POS = {
  daat:[-8,5,-2], chocolate:[-8,3,-1], school:[-8,1,0], media:[-8,-1,0], science:[-8,-3,1], neuro:[-8,-5,2], sleep:[-6,-7,2],
  market:[-3,-1,2], grant:[-3,5,3], tender:[-3,2,4], research:[1,5,4], product_rev:[6,3,1], course_rev:[6,1,2], media_rev:[6,-1,2], apc_rev:[6,-3,3], dealer_rev:[6,-5,3], contract_rev:[6,2,4]
};
const SYSTEM_POS = {audience:[-8,0,-3],media:[-5,-2,-2],school:[-5,2,-1],research:[-1,2,1],publication:[2,3,2],science:[4,1,3],market:[4,-2,3],product_rev:[7,-2,4],grant:[4,5,4],feedback:[0,-4,3],graduates:[2,-5,3],uaptech:[6,5,4],contract_rev:[8,5,5],hub:[0,0,0]};
function position(n) {
  const p = (viewMode === 'money' ? MONEY_POS[n.id] : SYSTEM_POS[n.id]) || [n.x,n.y,n.z];
  return [p[0]/1.55, -p[1]/1.8, p[2]/2.1];
}
function financialObjects() {
  return FINANCIAL.map(f => ({id:f.id, from:f.from, to:f.to, flow_type:'money', status:f.status, finance:f})).filter(e => nodeBy[e.from] && nodeBy[e.to]);
}
function currentEdges() {
  let edges = viewMode === 'money' ? financialObjects() : (viewMode === 'evidence' ? DATA.edges : DATA.edges.filter(e => ['audience','media','school','research','publication','science','market','product_rev','grant','feedback','graduates','uaptech','contract_rev','hub'].includes(e.from) && ['audience','media','school','research','publication','science','market','product_rev','grant','feedback','graduates','uaptech','contract_rev','hub'].includes(e.to)));
  if (activeContour) {
    const ids = new Set(DATA.contours.find(c => c.id === activeContour)?.edge_ids || []);
    edges = DATA.edges.filter(e => ids.has(e.id)).map(e => ({...e, finance:null}));
  }
  const controls = [...document.querySelectorAll('[data-flow]')];
  const checked = new Set(controls.filter(c => c.checked).map(c => c.dataset.flow));
  if (checked.has('all')) return edges;
  return edges.filter(e => checked.has(e.flow_type));
}
function currentNodes(edges) {
  const ids = new Set(); edges.forEach(e => {ids.add(e.from);ids.add(e.to);});
  if (viewMode === 'system' && !activeContour) ids.add('hub');
  return DATA.nodes.filter(n => ids.has(n.id));
}
function formatMetric(value, fallback='—') { return value == null ? fallback : money(value); }
function renderMetrics() {
  const received = FINANCIAL.filter(f=>f.received).reduce((a,f)=>a+(f.gross_amount||0),0);
  const owner = FINANCIAL.filter(f=>f.status==='OWNER_STATED_NOT_VERIFIED').reduce((a,f)=>a+(f.gross_amount||0),0);
  const modelled = FINANCIAL.filter(f=>f.status==='MODELLED_POTENTIAL').reduce((a,f)=>a+(f.gross_amount_base ?? f.gross_amount ?? 0),0);
  const target = FINANCIAL.filter(f=>f.status==='TARGET');
  const low = target.reduce((a,f)=>a+(f.gross_amount_low||0),0), high=target.reduce((a,f)=>a+(f.gross_amount_high||0),0);
  const cards = lang === 'en' ? [
    ['RECEIVED CASH',formatMetric(received),'verified receipts only','live'],
    ['OWNER-STATED',formatMetric(owner),'not independently verified','owner'],
    ['MODELLED BASE',formatMetric(modelled),'potential; not cash','model'],
    ['TARGET ENVELOPE',`${money(low)}–${money(high)}`,'future target; not awarded','target'],
    ['UNKNOWN LINES',String(FINANCIAL.filter(f=>f.status==='UNKNOWN').length),'terms / prices missing','unknown']
  ] : [
    ['ПОЛУЧЕНО ДЕНЕГ',formatMetric(received),'только подтверждённые receipts','live'],
    ['ЗАЯВЛЕНО ВЛАДЕЛЬЦЕМ',formatMetric(owner),'независимо не проверено','owner'],
    ['МОДЕЛЬНАЯ БАЗА',formatMetric(modelled),'потенциал; не cash','model'],
    ['ЦЕЛЕВОЙ ДИАПАЗОН',`${money(low)}–${money(high)}`,'будущее; не присуждено','target'],
    ['НЕИЗВЕСТНЫЕ ЛИНИИ',String(FINANCIAL.filter(f=>f.status==='UNKNOWN').length),'нет ставок / цен','unknown']
  ];
  document.querySelector('#metrics').innerHTML = cards.map(c=>`<div class="metric ${c[3]}"><b>${c[0]}</b><strong>${c[1]}</strong><small>${c[2]}</small></div>`).join('');
}
function renderViews() {
  const labels = lang === 'en' ? {money:'Money map',system:'How system works',evidence:'All evidence'} : {money:'Денежная карта',system:'Как работает система',evidence:'Все доказательства'};
  document.querySelector('#views').innerHTML = Object.entries(labels).map(([id,label])=>`<button class="view ${viewMode===id?'active':''}" data-mode="${id}">${label}</button>`).join('');
  document.querySelectorAll('[data-mode]').forEach(b=>b.onclick=()=>{viewMode=b.dataset.mode;activeContour=null;selectedFinance=null;renderViews();labelsDirty=true;renderLedger();requestAnimationFrame(draw);});
}
function renderContours() {
  document.querySelector('#contours').innerHTML = DATA.contours.map(c=>`<button class="contour ${activeContour===c.id?'active':''}" data-c="${c.id}"><i style="background:${color(c.status)}"></i>${esc(c[lang])}</button>`).join('');
  document.querySelectorAll('[data-c]').forEach(b=>b.onclick=()=>{activeContour=Number(b.dataset.c);viewMode='evidence';renderViews();renderContours();labelsDirty=true;requestAnimationFrame(draw);});
}
function renderLedger() {
  const title = lang === 'en' ? 'Financial lines' : 'Финансовые линии';
  document.querySelector('#ledger').innerHTML = `<h2>${title}</h2><p class="ledger-note">${lang === 'en' ? 'Amounts are not additive: each line has its own evidence status.' : 'Суммы не складываются автоматически: у каждой линии свой статус доказательств.'}</p>` + FINANCIAL.map(f=>`<button class="ledger-row ${selectedFinance===f.id?'active':''}" data-fin="${f.id}"><span class="ledger-dot" style="background:${color(f.status)}"></span><span><b>${esc(lang==='en'?f.line:f.line)}</b><small>${moneyRange(f)} · ${statusText(f.status)}</small></span></button>`).join('');
  document.querySelectorAll('[data-fin]').forEach(b=>b.onclick=()=>{selectedFinance=b.dataset.fin;const f=FINANCIAL.find(x=>x.id===selectedFinance);showFinancial(f);labelsDirty=true;requestAnimationFrame(draw);});
}
function showFinancial(f) {
  if (!f) return;
  const from=nodeBy[f.from], to=nodeBy[f.to];
  document.querySelector('#detail').innerHTML = `<div class="status" style="color:${color(f.status)}">${statusText(f.status)}</div><h2>${esc(lang==='en'?f.line:f.line)}</h2><div class="big-amount" style="color:${color(f.status)}">${moneyRange(f)}</div><div class="flow-route"><span>${esc(text(from))}</span><b>→</b><span>${esc(text(to))}</span></div><dl class="facts"><dt>${lang==='en'?'Basis':'Основание'}</dt><dd>${esc(f.basis)}</dd><dt>${lang==='en'?'Time horizon':'Горизонт'}</dt><dd>${esc(f.time_horizon)}</dd><dt>${lang==='en'?'Legal / evidence gate':'Юридический / доказательный гейт'}</dt><dd>${esc(f.legal_status)}</dd></dl><h3>${lang==='en'?'Sources':'Источники'}</h3><ul>${(f.evidence||[]).map(id=>`<li><code>${id}</code> ${esc(sourceBy[id]?.title||'source')}</li>`).join('')}</ul><p class="warning">${lang==='en'?'This line is not received cash unless status says received and receipts are evidenced.':'Эта линия не является полученными деньгами без статуса received и receipts.'}</p>`;
}
function showNode(n) {
  selectedNode=n.id; selectedFinance=null;
  document.querySelector('#detail').innerHTML = `<div class="status" style="color:${color(n.status)}">${statusText(n.status)}</div><h2>${esc(text(n))}</h2><p>${esc(detailText(n))}</p><h3>${lang==='en'?'Monetisation / role':'Монетизация / роль'}</h3><ul>${(n.revenue_lines||[]).map(x=>`<li>${esc(x)}</li>`).join('')||'<li>—</li>'}</ul><h3>${lang==='en'?'Evidence':'Доказательства'}</h3><ul>${(n.evidence||[]).map(id=>`<li><code>${id}</code> ${esc(sourceBy[id]?.title||'source')}</li>`).join('')||'<li>—</li>'}</ul><p class="warning">${lang==='en'?'Status is not a promise of revenue.':'Статус не является обещанием дохода.'}</p>`;
  labelsDirty=true;
}
function edgeTag(e, p, q) {
  const tag=document.createElement('button'); tag.className='edge-tag'; tag.dataset.edge=e.id; tag.style.left=`${(p.x+q.x)/2}px`; tag.style.top=`${(p.y+q.y)/2}px`; tag.style.setProperty('--edge-color',color(e.status));
  const finance=e.finance; tag.innerHTML=`<span>→</span> ${finance?esc(moneyRange(finance)):esc(e.label_en||e.flow_type)}`; tag.onclick=()=>finance?showFinancial(finance):null; edgeLabels.appendChild(tag);
}

if (!gl) { fallback.hidden=false; } else {
  const vs=`attribute vec3 a_position;attribute vec3 a_color;uniform mat4 u_matrix;uniform float u_size;varying vec3 v_color;void main(){gl_Position=u_matrix*vec4(a_position,1.0);gl_PointSize=u_size;v_color=a_color;}`;
  const fs=`precision mediump float;varying vec3 v_color;uniform float u_round;void main(){vec2 p=gl_PointCoord-vec2(.5);if(u_round>.5&&length(p)>.5)discard;gl_FragColor=vec4(v_color,1.0);}`;
  function shader(type,src){const s=gl.createShader(type);gl.shaderSource(s,src);gl.compileShader(s);if(!gl.getShaderParameter(s,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(s));return s;}
  const program=gl.createProgram();gl.attachShader(program,shader(gl.VERTEX_SHADER,vs));gl.attachShader(program,shader(gl.FRAGMENT_SHADER,fs));gl.linkProgram(program);gl.useProgram(program);gl.enable(gl.DEPTH_TEST);gl.enable(gl.BLEND);gl.blendFunc(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA);
  const posLoc=gl.getAttribLocation(program,'a_position'),colorLoc=gl.getAttribLocation(program,'a_color'),matrixLoc=gl.getUniformLocation(program,'u_matrix'),sizeLoc=gl.getUniformLocation(program,'u_size'),roundLoc=gl.getUniformLocation(program,'u_round'),posBuffer=gl.createBuffer(),colBuffer=gl.createBuffer();
  const perspective=(fov,aspect,near,far)=>{const f=1/Math.tan(fov/2),nf=1/(near-far);return[f/aspect,0,0,0,0,f,0,0,0,0,(far+near)*nf,-1,0,0,2*far*near*nf,0];};
  const multiply=(a,b)=>{const o=new Array(16).fill(0);for(let c=0;c<4;c++)for(let r=0;r<4;r++)for(let k=0;k<4;k++)o[c*4+r]+=a[k*4+r]*b[c*4+k];return o;};
  const rxm=a=>[1,0,0,0,0,Math.cos(a),Math.sin(a),0,0,-Math.sin(a),Math.cos(a),0,0,0,0,1],rym=a=>[Math.cos(a),0,-Math.sin(a),0,0,1,0,0,Math.sin(a),0,Math.cos(a),0,0,0,0,1],tr=(x,y,z)=>[1,0,0,0,0,1,0,0,0,0,1,0,x,y,z,1];
  const matrix=()=>multiply(perspective(1.02,canvas.width/canvas.height,.1,100),multiply(tr(0,0,-13/zoom),multiply(rxm(pitch),rym(yaw))));
  function project(v){const m=matrix(),q=[v[0]*m[0]+v[1]*m[4]+v[2]*m[8]+m[12],v[0]*m[1]+v[1]*m[5]+v[2]*m[9]+m[13],v[0]*m[2]+v[1]*m[6]+v[2]*m[10]+m[14],v[0]*m[3]+v[1]*m[7]+v[2]*m[11]+m[15]];return{x:(q[0]/q[3]*.5+.5)*canvas.clientWidth,y:(1-(q[1]/q[3]*.5+.5))*canvas.clientHeight,z:q[2]/q[3]};}
  function buffers(points,colors){gl.bindBuffer(gl.ARRAY_BUFFER,posBuffer);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(points),gl.DYNAMIC_DRAW);gl.enableVertexAttribArray(posLoc);gl.vertexAttribPointer(posLoc,3,gl.FLOAT,false,0,0);gl.bindBuffer(gl.ARRAY_BUFFER,colBuffer);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(colors),gl.DYNAMIC_DRAW);gl.enableVertexAttribArray(colorLoc);gl.vertexAttribPointer(colorLoc,3,gl.FLOAT,false,0,0);}
  function resize(){const d=Math.min(devicePixelRatio||1,2),w=Math.max(1,Math.floor(canvas.clientWidth*d)),h=Math.max(1,Math.floor(canvas.clientHeight*d));if(canvas.width!==w||canvas.height!==h){canvas.width=w;canvas.height=h;}}
  function updateLabels(nodes,edges){labels.innerHTML='';edgeLabels=document.querySelector('#edge-labels');edgeLabels.innerHTML='';const projected=new Map();for(const n of nodes){const p=project(position(n));projected.set(n.id,p);if(p.z>1)continue;const b=document.createElement('button');b.className=`gl-label ${n.group}`+(selectedNode===n.id?' selected':'');b.style.left=`${p.x}px`;b.style.top=`${p.y}px`;b.style.setProperty('--node-color',color(n.status));b.innerHTML=`<span>${esc(text(n))}</span><small>${esc(statusText(n.status))}</small>`;b.onclick=()=>showNode(n);labels.appendChild(b);}for(const e of edges){const a=project(position(nodeBy[e.from])),b=project(position(nodeBy[e.to]));if(a.z<=1&&b.z<=1)edgeTag(e,a,b);}}
  function draw(now){resize();const edges=currentEdges(),nodes=currentNodes(edges),m=matrix();gl.viewport(0,0,canvas.width,canvas.height);gl.clearColor(.018,.028,.075,1);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);gl.useProgram(program);gl.uniformMatrix4fv(matrixLoc,false,new Float32Array(m));const lp=[],lc=[],pp=[],pc=[],np=[],nc=[];for(const e of edges){const a=position(nodeBy[e.from]),b=position(nodeBy[e.to]),c=hex(color(e.status));lp.push(...a,...b);lc.push(...c,...c);const t=paused?0:((now/2200)+(e.id.charCodeAt(0)%9)/9)%1;pp.push(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t);pc.push(1,1,1);}buffers(lp,lc);gl.uniform1f(sizeLoc,selectedFinance?3.5:2);gl.uniform1f(roundLoc,0);gl.drawArrays(gl.LINES,0,lp.length/3);buffers(pp,pc);gl.uniform1f(sizeLoc,7);gl.uniform1f(roundLoc,1);gl.drawArrays(gl.POINTS,0,pp.length/3);for(const n of nodes){const c=hex(color(n.status));np.push(...position(n));nc.push(...c);}buffers(np,nc);gl.uniform1f(sizeLoc,selectedNode?23:19);gl.drawArrays(gl.POINTS,0,np.length/3);if(labelsDirty){updateLabels(nodes,edges);labelsDirty=false;}if(!paused)requestAnimationFrame(draw);}
  function hook(){document.querySelector('#lang').onclick=()=>{lang=lang==='en'?'ru':'en';document.querySelector('#lang').textContent=lang==='en'?'RU':'EN';buildShell();renderMetrics();renderViews();renderContours();renderLedger();labelsDirty=true;requestAnimationFrame(draw);};document.querySelector('#pause').onclick=()=>{paused=!paused;document.querySelector('#pause').textContent=paused?(lang==='en'?'Play':'Пуск'):(lang==='en'?'Pause':'Пауза');if(!paused)requestAnimationFrame(draw);};document.querySelector('#reset').onclick=()=>{pitch=-.08;yaw=.18;zoom=1;labelsDirty=true;requestAnimationFrame(draw);};viewport.onpointerdown=e=>{dragging=true;lastX=e.clientX;lastY=e.clientY;viewport.setPointerCapture(e.pointerId);};viewport.onpointermove=e=>{if(!dragging)return;yaw+=(e.clientX-lastX)*.008;pitch=Math.max(-1.0,Math.min(1.0,pitch+(e.clientY-lastY)*.008));lastX=e.clientX;lastY=e.clientY;labelsDirty=true;};viewport.onpointerup=()=>dragging=false;viewport.onwheel=e=>{e.preventDefault();zoom=Math.max(.55,Math.min(1.8,zoom-e.deltaY*.0008));labelsDirty=true;};document.querySelectorAll('[data-flow]').forEach(x=>x.onchange=()=>{const all=document.querySelector('[data-flow="all"]');if(x.dataset.flow==='all'&&x.checked)document.querySelectorAll('[data-flow]').forEach(y=>y.checked=true);if(x.dataset.flow!=='all'&&!x.checked)all.checked=false;labelsDirty=true;requestAnimationFrame(draw);});}
  buildShell(); hook(); renderViews(); renderContours(); renderMetrics(); renderLedger(); window.addEventListener('resize',()=>{labelsDirty=true;requestAnimationFrame(draw);});
  fetch('money_engine_financial_edges.json').then(r=>r.json()).then(x=>{FINANCIAL=x.edges||[];renderMetrics();renderLedger();labelsDirty=true;requestAnimationFrame(draw);}).catch(()=>{FINANCIAL=[];renderMetrics();});
  requestAnimationFrame(draw);
}
