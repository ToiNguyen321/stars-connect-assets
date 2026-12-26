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

const dialog = $('dialog');
dialog.onclick = e => { if(e.target===dialog || e.target.closest('button'))dialog.close(); };
let offset = 0;

function showPage(delta){
  offset = (offset+delta+levels.length)%levels.length;
  $('#count').textContent = (offset+1)+'–'+(offset+4)+' / '+levels.length;
  $('#pictures').replaceChildren(...levels.slice(offset,offset+4).map((item,index)=>{
    const caption = copy.names
      ? String(offset+index+1).padStart(2,'0')+' · '+copy.names[offset+index]
      : item.alt;
    const button=document.createElement('button'), img=new Image();
    img.loading='lazy';
    img.src=item.path;
    img.alt='';
    button.append(img,caption);
    button.onclick=()=>{
      $('dialog img').src=item.path;
      $('dialog img').alt=caption;
      $('dialog p').textContent=caption;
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

const ua = navigator.userAgent;
const appleMobile = /iPhone|iPad|iPod/.test(ua) || (navigator.platform==='MacIntel' && navigator.maxTouchPoints>1);
const device = /Android/.test(ua) ? 'Android' : /Windows/.test(ua) ? 'Windows' : /Macintosh/.test(ua) ? 'Mac' : '';
if(appleMobile){
  $('.actions').prepend($('.actions a[href="#guide"]'));
} else if(device){
  const choice = document.querySelector('[data-device="'+device+'"]');
  choice.classList.add('suggested');
  $('.platforms').prepend(choice);
}
function updateDownloads(){
  if(appleMobile) $('#device').textContent=copy.ios;
  else if(device) $('.primary span').textContent=copy.platform.replace('{device}',device);
}
updateDownloads();
document.addEventListener('localechange',()=>{
  showPage(0);
  updateDownloads();
});
