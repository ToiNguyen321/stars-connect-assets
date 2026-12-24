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

const ua = navigator.userAgent;
const appleMobile = /iPhone|iPad|iPod/.test(ua) || (navigator.platform==='MacIntel' && navigator.maxTouchPoints>1);
const device = /Android/.test(ua) ? 'Android' : /Windows/.test(ua) ? 'Windows' : /Macintosh/.test(ua) ? 'Mac' : '';
if(appleMobile){
  $('#device').textContent='Chưa có bản cho iPhone và iPad. Bạn có thể chơi thử ngay trên trang này.';
  $('.actions').prepend($('.actions a[href="#guide"]'));
} else if(device){
  const choice = document.querySelector('[data-device="'+device+'"]');
  choice.classList.add('suggested');
  $('.platforms').prepend(choice);
  $('.primary').lastChild.textContent='Tải cho '+device;
}
