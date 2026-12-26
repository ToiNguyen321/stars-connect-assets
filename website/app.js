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
document.addEventListener('localechange',()=>showPage(0));
