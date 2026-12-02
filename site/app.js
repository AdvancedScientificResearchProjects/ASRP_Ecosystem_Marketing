/* ASRP Money Engine v2 — dependency-free WebGL renderer.
   The graph data is embedded by money_engine_v2.py. */
const DATA = JSON.parse(document.getElementById('graph-data').textContent);
const SOURCES = JSON.parse(document.getElementById('source-data').textContent);
const nodeBy = Object.fromEntries(DATA.nodes.map(n => [n.id, n]));
const sourceBy = Object.fromEntries(SOURCES.map(s => [s.id, s]));
const canvas = document.getElementById('glcanvas');
const labels = document.getElementById('labels');
const viewport = document.getElementById('viewport');
const detail = document.getElementById('detail');
const fallback = document.getElementById('webgl-fallback');
let lang = 'en', paused = false, zoom = 1, pitch = -0.10, yaw = 0.25, activeContour = null, showAll = false;
let dragging = false, moved = false, lastX = 0, lastY = 0, lastTime = 0, labelsDirty = true;
let selectedEdges = new Set();
const statusColors = {
  VERIFIED_REPOSITORY_EVIDENCE:'#35d39a', VERIFIED_PUBLIC_ASSET:'#35d39a',
  PUBLIC_SOURCE:'#55b8ff', MODELLED_POTENTIAL:'#f2c14e',
  OWNER_STATED_NOT_VERIFIED:'#ff9f43', TARGET:'#7aa7ff', CONCEPT:'#b28cff',
  UNKNOWN:'#ff6b6b', REQUIRES_VERIFICATION:'#ff9f43',
  PUBLIC_SOURCE_UNRETRIEVED:'#ff9f43'
};
const text = n => n['label_' + lang];
const detailText = n => n['detail_' + lang];
const color = status => hex(statusColors[status] || '#9fb0d2');
function hex(s){ const h=s.replace('#',''); return [parseInt(h.slice(0,2),16)/255,parseInt(h.slice(2,4),16)/255,parseInt(h.slice(4,6),16)/255]; }

const gl = canvas.getContext('webgl', {antialias:true, alpha:false});
if (!gl) {
  fallback.hidden = false;
} else {
  const vs = `attribute vec3 a_position; attribute vec3 a_color; uniform mat4 u_matrix; uniform float u_size; varying vec3 v_color; void main(){gl_Position=u_matrix*vec4(a_position,1.0);gl_PointSize=u_size;v_color=a_color;}`;
  const fs = `precision mediump float; varying vec3 v_color; uniform float u_round; void main(){vec2 p=gl_PointCoord-vec2(.5);float d=length(p);if(u_round>0.5&&d>.5)discard;gl_FragColor=vec4(v_color,1.0);}`;
  function shader(type, source){const s=gl.createShader(type);gl.shaderSource(s,source);gl.compileShader(s);if(!gl.getShaderParameter(s,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(s));return s;}
  const program=gl.createProgram();gl.attachShader(program,shader(gl.VERTEX_SHADER,vs));gl.attachShader(program,shader(gl.FRAGMENT_SHADER,fs));gl.linkProgram(program);
  if(!gl.getProgramParameter(program,gl.LINK_STATUS)) throw Error(gl.getProgramInfoLog(program));
  gl.useProgram(program); gl.enable(gl.DEPTH_TEST); gl.enable(gl.BLEND); gl.blendFunc(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA);
  const posLoc=gl.getAttribLocation(program,'a_position'), colorLoc=gl.getAttribLocation(program,'a_color');
  const matrixLoc=gl.getUniformLocation(program,'u_matrix'), sizeLoc=gl.getUniformLocation(program,'u_size'), roundLoc=gl.getUniformLocation(program,'u_round');
  const positionBuffer=gl.createBuffer(), colorBuffer=gl.createBuffer();
  const world=n=>[n.x/1.75, -n.y/2.0, n.z/2.2];
  const perspective=(fov,aspect,near,far)=>{const f=1/Math.tan(fov/2),nf=1/(near-far);return [f/aspect,0,0,0,0,f,0,0,0,0,(far+near)*nf,-1,0,0,2*far*near*nf,0];};
  const multiply=(a,b)=>{const o=new Array(16).fill(0);for(let c=0;c<4;c++)for(let r=0;r<4;r++)for(let k=0;k<4;k++)o[c*4+r]+=a[k*4+r]*b[c*4+k];return o;};
  const rx=a=>[1,0,0,0,0,Math.cos(a),Math.sin(a),0,0,-Math.sin(a),Math.cos(a),0,0,0,0,1];
  const ry=a=>[Math.cos(a),0,-Math.sin(a),0,0,1,0,0,Math.sin(a),0,Math.cos(a),0,0,0,0,1];
  const tr=(x,y,z)=>[1,0,0,0,0,1,0,0,0,0,1,0,x,y,z,1];
  const matrix=()=>multiply(perspective(1.0,canvas.width/canvas.height,.1,100),multiply(tr(0,0,-12/zoom),multiply(rx(pitch),ry(yaw))));
  function setBuffers(points, colors){gl.bindBuffer(gl.ARRAY_BUFFER,positionBuffer);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(points),gl.DYNAMIC_DRAW);gl.enableVertexAttribArray(posLoc);gl.vertexAttribPointer(posLoc,3,gl.FLOAT,false,0,0);gl.bindBuffer(gl.ARRAY_BUFFER,colorBuffer);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(colors),gl.DYNAMIC_DRAW);gl.enableVertexAttribArray(colorLoc);gl.vertexAttribPointer(colorLoc,3,gl.FLOAT,false,0,0);}
  function visibleEdges(){const controls=[...document.querySelectorAll('[data-flow]')];const all=controls.find(c=>c.dataset.flow==='all')?.checked;const set=new Set(controls.filter(c=>c.checked).map(c=>c.dataset.flow));return DATA.edges.filter(e=>all||set.has(e.flow_type));}
  function project(v){const m=matrix();const x=v[0],y=v[1],z=v[2],q=[x*m[0]+y*m[4]+z*m[8]+m[12],x*m[1]+y*m[5]+z*m[9]+m[13],x*m[2]+y*m[6]+z*m[10]+m[14],x*m[3]+y*m[7]+z*m[11]+m[15]];return {x:(q[0]/q[3]*.5+.5)*canvas.clientWidth,y:(1-(q[1]/q[3]*.5+.5))*canvas.clientHeight,z:q[2]/q[3]};}
  function draw(now){resize();const m=matrix();gl.viewport(0,0,canvas.width,canvas.height);gl.clearColor(.018,.028,.075,1);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);gl.useProgram(program);gl.uniformMatrix4fv(matrixLoc,false,new Float32Array(m));
    const edges=visibleEdges(), lp=[],lc=[], np=[],nc=[], pp=[],pc=[];
    for(const e of edges){const a=world(nodeBy[e.from]),b=world(nodeBy[e.to]);const c=color(e.status);lp.push(...a,...b);lc.push(...c,...c);const t=paused?0:((now/2600)+(e.id.charCodeAt(1)%11)/11)%1;pp.push(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t);pc.push(1,1,1);}
    setBuffers(lp,lc);gl.uniform1f(sizeLoc,selectedEdges.size?2.5:1.6);gl.uniform1f(roundLoc,0);gl.drawArrays(gl.LINES,0,lp.length/3);
    setBuffers(pp,pc);gl.uniform1f(sizeLoc,6);gl.uniform1f(roundLoc,1);gl.drawArrays(gl.POINTS,0,pp.length/3);
    for(const n of DATA.nodes){const c=color(n.status);const p=world(n);np.push(...p);nc.push(...c);}
    setBuffers(np,nc);gl.uniform1f(sizeLoc,18);gl.uniform1f(roundLoc,1);gl.drawArrays(gl.POINTS,0,np.length/3);if(labelsDirty){updateLabels();labelsDirty=false;}if(!paused)requestAnimationFrame(draw);}
  function updateLabels(){
    labels.innerHTML='';let labelNodes;
    if(showAll)labelNodes=DATA.nodes;
    else if(activeContour){const ids=new Set(['hub']);const contour=DATA.contours.find(c=>c.id===activeContour);for(const eid of contour.edge_ids){const e=DATA.edges.find(x=>x.id===eid);if(e){ids.add(e.from);ids.add(e.to);}}labelNodes=DATA.nodes.filter(n=>ids.has(n.id));}
    else{const macro=new Set(['hub','school','media','science','research','market','grant','graduates','uaptech','time']);labelNodes=DATA.nodes.filter(n=>macro.has(n.id));}
    const macroMode=!showAll&&!activeContour;const vw=canvas.clientWidth,vh=canvas.clientHeight;
    const macroScreen={hub:[.50,.50],media:[.13,.22],school:[.13,.70],science:[.34,.18],research:[.52,.20],market:[.82,.24],grant:[.82,.68],graduates:[.55,.76],uaptech:[.72,.47],time:[.76,.84]};
    const placed=[];const offsets=[[0,0],[0,-78],[0,78],[-190,0],[190,0],[-150,-70],[150,-70],[-150,70],[150,70],[0,-150],[0,150]];
    for(const n of labelNodes){const p=project(world(n));if(p.z>1)continue;const bw=n.group==='hub'?190:175,bh=64;let chosen=null;
      if(macroMode&&macroScreen[n.id]){const q=macroScreen[n.id];const x=q[0]*vw,y=q[1]*vh;chosen={x,y,box:{l:x-bw/2,r:x+bw/2,t:y-bh/2,b:y+bh/2}};}
      else{for(const [ox,oy] of offsets){let x=Math.max(bw/2+4,Math.min(vw-bw/2-4,p.x+ox)),y=Math.max(bh/2+4,Math.min(vh-bh/2-4,p.y+oy));const box={l:x-bw/2,r:x+bw/2,t:y-bh/2,b:y+bh/2};if(!placed.some(q=>box.l<q.r&&box.r>q.l&&box.t<q.b&&box.b>q.t)){chosen={x,y,box};break;}}if(!chosen){chosen={x:Math.max(bw/2+4,Math.min(vw-bw/2-4,p.x)),y:Math.max(bh/2+4,Math.min(vh-bh/2-4,p.y)),box:{l:p.x-bw/2,r:p.x+bw/2,t:p.y-bh/2,b:p.y+bh/2}};}}
      placed.push(chosen);const b=document.createElement('button');b.className='gl-label '+n.group;b.dataset.id=n.id;b.style.left=chosen.x+'px';b.style.top=chosen.y+'px';b.style.setProperty('--node-color',statusColors[n.status]||'#fff');b.innerHTML=`<span>${escapeHtml(text(n))}</span><small>${escapeHtml(n.status.replaceAll('_',' '))}</small>`;b.onclick=()=>show(n);labels.appendChild(b);
    }
  }
  function escapeHtml(s){return String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#039;'}[c]));}
  function show(n){detail.innerHTML=`<div class="status" style="color:${statusColors[n.status]||'#fff'}">${escapeHtml(n.status.replaceAll('_',' '))}</div><h2>${escapeHtml(text(n))}</h2><p>${escapeHtml(detailText(n)||'')}</p><h3>Revenue lines</h3><ul>${(n.revenue_lines||[]).map(x=>`<li>${escapeHtml(x)}</li>`).join('')||'<li>None recorded</li>'}</ul><h3>Evidence</h3><ul>${(n.evidence||[]).map(id=>{const s=sourceBy[id];return `<li><code>${id}</code> ${escapeHtml(s?s.title:'source record')}${s&&s.url?`<br><a href="${s.url}" target="_blank" rel="noopener">source</a>`:''}</li>`}).join('')||'<li>No source linked</li>'}</ul><p class="warning">Unknown, modelled and target values are not received cash.</p>`;}
  function resize(){const dpr=Math.min(devicePixelRatio||1,2),w=canvas.clientWidth*dpr,h=canvas.clientHeight*dpr;if(canvas.width!==w||canvas.height!==h){canvas.width=w;canvas.height=h;}}
  function renderContours(){document.querySelector('#contours').innerHTML=DATA.contours.map(c=>`<button class="contour" data-c="${c.id}"><i style="background:${statusColors[c.status]||'#fff'}"></i>${escapeHtml(c[lang])}</button>`).join('');document.querySelectorAll('.contour').forEach(b=>b.onclick=()=>{activeContour=Number(b.dataset.c);showAll=false;selectedEdges=new Set(DATA.contours.find(c=>c.id==activeContour).edge_ids);labelsDirty=true;});document.querySelector('#all-nodes').onclick=()=>{showAll=!showAll;activeContour=null;labelsDirty=true;document.querySelector('#all-nodes').textContent=showAll?'Show macro nodes':'Show all graph nodes';};}
  document.querySelectorAll('[data-flow]').forEach(x=>x.onchange=()=>{const all=document.querySelector('[data-flow="all"]');if(x.dataset.flow==='all'&&x.checked)document.querySelectorAll('[data-flow]').forEach(y=>y.checked=true);if(x.dataset.flow!=='all'&&!x.checked)all.checked=false;labelsDirty=true;requestAnimationFrame(draw);});
  document.querySelector('#lang').onclick=()=>{lang=lang==='en'?'ru':'en';document.querySelector('#lang').textContent=lang==='en'?'RU':'EN';labelsDirty=true;renderContours();};
  document.querySelector('#pause').onclick=()=>{paused=!paused;document.querySelector('#pause').textContent=paused?'Play':'Pause';if(!paused)requestAnimationFrame(draw);};
  document.querySelector('#reset').onclick=()=>{pitch=-.10;yaw=.25;zoom=1;};
  viewport.onpointerdown=e=>{dragging=true;moved=false;lastX=e.clientX;lastY=e.clientY;viewport.setPointerCapture(e.pointerId);};
  viewport.onpointermove=e=>{if(!dragging)return;const dx=e.clientX-lastX,dy=e.clientY-lastY;if(Math.abs(dx)+Math.abs(dy)>3)moved=true;yaw+=dx*.008;pitch=Math.max(-1.1,Math.min(1.1,pitch+dy*.008));labelsDirty=true;lastX=e.clientX;lastY=e.clientY;};
  viewport.onpointerup=e=>{dragging=false;};viewport.onwheel=e=>{e.preventDefault();zoom=Math.max(.55,Math.min(1.8,zoom-e.deltaY*.0008));labelsDirty=true;};
  window.addEventListener('resize',()=>{labelsDirty=true;requestAnimationFrame(draw);});renderContours();requestAnimationFrame(draw);
}
