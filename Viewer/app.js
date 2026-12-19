'use strict';
window.ASdata={};
const $=id=>document.getElementById(id),box=$('viewer'),stage=$('stage');
let group='全部',release=()=>{},gen=0;
function update(){
  const q=$('query').value.trim().toLowerCase();
  const rows=assets.filter(x=>(group==='全部'||group===x.group)&&[x.id,x.family,x.note,x.status].join(' ').toLowerCase().includes(q));
  $('count').textContent=rows.length+' / '+assets.length;
  $('grid').innerHTML=rows.map(x=>`<article class="card"><button class="shot" data-view="${x.id}" aria-label="查看 ${x.id}"><img src="Viewer/${x.id}.webp" alt="${x.id}"><span class="tag ${x.status==='资料复原'?'':'dim'}">${x.status}　/　${x.group}</span></button><div class="meta"><h2>${x.id}${x.group==="特种系列"?`<a class="details" href="Special.html#${x.id}">设计档案 ↗</a>`:""}</h2><p>${x.note}</p><div class="row"><button data-model="${x.id}">三维预览</button><a href="Exports/${x.id}.glb" download>GLB ↓</a><a href="Renders/Isolated/${x.id}.png" download>PNG ↓</a><small>${x.triangles.toLocaleString()} TRI</small></div></div></article>`).join('')||'<p>没有匹配的资产，请更换关键词。</p>';
}
for(const g of ['全部',...new Set(assets.map(x=>x.group))]){
 const b=document.createElement('button');b.textContent=g;b.classList.toggle('on',g===group);
 b.onclick=()=>{group=g;for(const a of $('filters').querySelectorAll('button'))a.classList.toggle('on',a===b);update()};
 $('filters').insertBefore(b,$('count'));
}
$('query').oninput=update;update();
function show(id,help,html,reset=false){
 $('name').textContent=id;$('hint').textContent=help;$('reset').hidden=!reset;
 stage.innerHTML=html;box.showModal();return ++gen
}
$('close').onclick=()=>box.close();
box.onclose=()=>{gen++;release();release=()=>{};stage.replaceChildren();$('reset').onclick=null};
$('film').onclick=()=>show('AeroStores  /  Depot','18 秒　·　1920 × 1080　·　24 fps','<video src="Renders/AeroStores.mp4" autoplay muted controls playsinline></video>');
$('grid').onclick=e=>{
 const b=e.target.closest('button');if(!b)return;
 const id=b.dataset.view||b.dataset.model;
 if(b.dataset.view){show(id,assets.find(x=>x.id===id).note,'<img alt="独立外观" src="Renders/Isolated/'+id+'.png">');return}
 inspect(id);
};
async function inspect(id){
 const turn=show(id,'左键旋转　 /　右键平移　 /　滚轮缩放　 /　预览贴图已缩小，完整版见 GLB','<span>正在读取本地网格…</span>',true);
 try{
  if(!ASdata[id])await new Promise((yes,no)=>{const s=document.createElement('script');s.src='Viewer/'+id+'.js';s.onload=yes;s.onerror=no;document.head.append(s)});
  const z=Uint8Array.from(atob(ASdata[id]),c=>c.charCodeAt(0));
  const buf=await new Response(new Blob([z]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
  const T=window.THREE,model=(await new T.GLTFLoader().parseAsync(buf,'')).scene;if(gen!==turn)return;
  const sc=new T.Scene(),renderer=new T.WebGLRenderer({antialias:true,alpha:true});
  renderer.setPixelRatio(Math.min(2,devicePixelRatio));renderer.toneMapping=T.ACESFilmicToneMapping;renderer.toneMappingExposure=1.12;
  const pm=new T.PMREMGenerator(renderer),env=pm.fromScene(new T.RoomEnvironment(),.04);
  sc.environment=env.texture;sc.environmentIntensity=.7;pm.dispose();
  sc.add(model);const bb=new T.Box3().setFromObject(model);model.position.sub(bb.getCenter(new T.Vector3()));
  const length=bb.getSize(new T.Vector3()).length();
  const key=new T.DirectionalLight(0xfff6e6,2.1);key.position.set(-3,6,4);sc.add(key);
  const rim=new T.DirectionalLight(0xb3daff,2.4);rim.position.set(3,4,-4);sc.add(rim);
  const cam=new T.PerspectiveCamera(32,1,length/300,length*60);
  stage.replaceChildren(renderer.domElement);
  const controls=new T.OrbitControls(cam,renderer.domElement);
  const draw=()=>renderer.render(sc,cam);
  function home(){
    cam.aspect=stage.clientWidth/stage.clientHeight;cam.updateProjectionMatrix();
    const dist=length*Math.max(1.01,2.13/cam.aspect);
    controls.target.set(0,0,0);cam.position.set(-.47,.31,1).normalize().multiplyScalar(dist);
    controls.minDistance=.09*length;controls.maxDistance=10*length;controls.update();draw();
  }
  const resize=()=>{renderer.setSize(stage.clientWidth,stage.clientHeight);home()};
  $('reset').onclick=home;controls.addEventListener('change',draw);window.addEventListener('resize',resize);
  release=()=>{window.removeEventListener('resize',resize);controls.dispose();env.dispose();model.traverse(o=>{if(o.isMesh){o.geometry.dispose();for(let t of Object.values(o.material))if(t&&t.isTexture)t.dispose();o.material.dispose()}});renderer.dispose();renderer.forceContextLoss()};
  resize();
 }catch(e){if(gen===turn){stage.innerHTML='<img alt="独立外观" src="Renders/Isolated/'+id+'.png">';$('hint').textContent='当前浏览器无法启动三维预览。请使用支持 WebGL 2 的新版浏览器或直接打开 GLB。';$('reset').hidden=true}}
}


function routeToAsset(){
 const id=location.hash.slice(1);
 if(!assets.some(a=>a.id===id))return;
 history.replaceState(null,'',location.href.split('#')[0]);
 inspect(id)
}
window.addEventListener('hashchange',routeToAsset);
routeToAsset();
