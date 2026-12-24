const $ = s => document.querySelector(s);
const menu = $('.menu');
function toggleMenu(open) {
  $('nav').classList.toggle('open',open);
  menu.setAttribute('aria-expanded',open);
  menu.textContent = open ? '×' : '☰';
}
menu.onclick = () => toggleMenu(!$('nav').classList.contains('open'));
$('nav').onclick = () => toggleMenu(false);
document.addEventListener('keydown', e => { if(e.key==='Escape') toggleMenu(false); });

function sky(){
  const canvas = $('canvas'), ctx = canvas.getContext('2d');
  const w = canvas.clientWidth, h = canvas.clientHeight, d = Math.min(devicePixelRatio,2);
  canvas.width = w*d;
  canvas.height = h*d;
  ctx.scale(d,d);
  let seed = 15;
  const random = () => (seed=seed*16807%2147483647)/2147483647;
  function star(x,y,r){
    ctx.save();
    ctx.translate(x,y);
    ctx.fillStyle='#fff3c4';
    ctx.shadowColor='#ffd997';
    ctx.shadowBlur=10;
    ctx.beginPath();
    for(let i=0;i<8;i++){
      const a=i*Math.PI/4, len=i%2?r*.2:r;
      ctx.lineTo(Math.cos(a)*len*.76,Math.sin(a)*len);
    }
    ctx.fill();
    ctx.restore();
  }
  for(let i=0;i<w*h/1350;i++){
    const x=random()*w,y=random()*h,r=random();
    ctx.fillStyle='rgba(231,240,255,'+(.18+.7*r)+')';
    ctx.beginPath();
    ctx.arc(x,y,.25+r**5*1.1,0,Math.PI*2);
    ctx.fill();
    if(r>.98)star(x,y,3+random()*6);
  }
  if(w<=800)return;
  ctx.lineWidth=.85;
  for(const points of [
    [[.44,.34],[.51,.23],[.59,.26],[.66,.16],[.74,.21]],
    [[.63,.79],[.72,.69],[.82,.73],[.88,.62],[.96,.65]]
  ]){
    ctx.strokeStyle='#ffdf975c';
    ctx.beginPath();
    for(const [x,y] of points)ctx.lineTo(x*w,y*h);
    ctx.stroke();
    for(const [x,y] of points)star(x*w,y*h,6+random()*8);
  }
  ctx.strokeStyle='#ffede640';
  ctx.beginPath();
  ctx.ellipse(.735*w,.476*h,.325*w,.14*h,-.39,0,Math.PI*2);
  ctx.stroke();
}
sky();
window.addEventListener('resize',sky);

const dialog = $('dialog');
dialog.onclick = e => { if(e.target===dialog || e.target.closest('button'))dialog.close(); };
let offset = 0;

function showPage(delta){
  offset = (offset+delta+levels.length)%levels.length;
  $('#count').textContent = (offset+1)+'–'+(offset+4)+' / '+levels.length;
  $('#pictures').replaceChildren(...levels.slice(offset,offset+4).map(item=>{
    const button=document.createElement('button'), img=new Image();
    img.loading='lazy';
    img.src=item.path;
    img.alt='';
    button.append(img,item.alt);
    button.onclick=()=>{
      $('dialog img').src=item.path;
      $('dialog img').alt=item.alt;
      $('dialog p').textContent=item.alt;
      dialog.showModal();
    };
    return button;
  }));
}
$('#back').onclick=()=>showPage(-4);
$('#next').onclick=()=>showPage(4);
showPage(0);

const icon = $('.outline svg');
document.querySelectorAll('.platforms a').forEach(a=>a.prepend(icon.cloneNode(true)));
async function resolveIOS(){
  const ios=$('#ios');
  if(location.protocol==='file:')return;
  if(['localhost','127.0.0.1','[::1]'].includes(location.hostname)){
    try{
      const res=await fetch(ios.href,{method:'HEAD'});
      if(res.ok && !res.headers.get('content-type')?.includes('text/html'))return;
    }catch{ /* Try Releases below. */ }
  }
  ios.removeAttribute('href');
  ios.setAttribute('aria-disabled','true');
  ios.querySelector('svg').remove();
  $('.note').hidden=true;
  ios.removeAttribute('download');
  $('#ios small').textContent='Chưa có bản tải';
  fetch('https://api.github.com/repos/ToiNguyen321/stars-connect-assets/releases/latest')
    .then(r=>r.json()).then(data=>{
      const zip=data.assets?.find(a=>a.name==='Stars-Connect-iOS-Xcode.zip');
      if(zip){
        ios.href=zip.browser_download_url;
        ios.removeAttribute('aria-disabled');
        ios.prepend(icon.cloneNode(true));
        $('.note').hidden=false;
        $('#ios small').textContent='Xcode Workspace · '+Math.round(zip.size/1048576)+' MB';
      }
    }).catch(()=>{ /* Leave iOS unavailable. */ });
}

resolveIOS();
