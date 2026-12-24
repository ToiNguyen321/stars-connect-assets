// Same graph as the game's practice hourglass, in board percentages.
(() => {
  const board = $('#board');
  const points=[[50,50],[19,12],[50,12],[81,12],[19,88],[50,88],[81,88]];
  const edges=[[0,1],[1,2],[2,3],[3,0],[0,4],[4,5],[5,6],[6,0]];
  const steps=[], used=[];
  const lines=edges.map(([a,b])=>{
    const line=document.createElementNS('http://www.w3.org/2000/svg','line');
    for(const [n,index] of [a,b].entries()){
      line.setAttribute('x'+(n+1),points[index][0]);
      line.setAttribute('y'+(n+1),points[index][1]);
    }
    $('#board svg').append(line);
    return line;
  });
  const stars=points.map(([x,y],i)=>{
    const button=document.createElement('button');
    button.style.left=x+'%';
    button.style.top=y+'%';
    button.setAttribute('aria-label','Sao '+['giữa','trên trái','trên giữa','trên phải','dưới trái','dưới giữa','dưới phải'][i]);
    button.textContent='✦';
    button.onclick=e=>{ if(e.detail===0)visit(i); };
    board.append(button);
    return button;
  });
  function draw(){
    const current=steps.at(-1), done=used.length===edges.length;
    const moves=edges.some((pair,i)=>pair.includes(current)&&!used.includes(i));
    board.classList.toggle('won',done);
    stars.forEach((star,i)=>{
      star.classList.toggle('active',i===current);
      star.classList.toggle('lit',steps.includes(i));
    });
    lines.forEach((line,i)=>line.classList.toggle('lit',used.includes(i)));
    $('#undo').disabled=!steps.length;
    $('#hint').textContent=done?'✦ Bạn đã thắp sáng chiếc đồng hồ cát!':
      !steps.length?'Chạm vào một ngôi sao để bắt đầu':
      !moves?'Đường cụt rồi. Hãy lùi một bước.':used.length+' / 8 đoạn đã sáng';
  }
  function visit(i){
    const last=steps.at(-1);
    if(last===i || used.length===edges.length)return;
    if(steps.length){
      const edge=edges.findIndex(pair=>pair.includes(last)&&pair.includes(i));
      if(edge<0 || used.includes(edge)){
        $('#hint').textContent=edge<0?'Hãy chọn sao liền kề.':'Đoạn này đã sáng. Thử hướng khác nhé!';
        return;
      }
      used.push(edge);
    }
    steps.push(i);
    draw();
  }
  let previous=-1;
  function touch(e){
    const rect=board.getBoundingClientRect();
    const i=points.findIndex(([x,y])=>Math.hypot(rect.left+x*rect.width/100-e.clientX,rect.top+y*rect.height/100-e.clientY)<26);
    if(i!==previous && i>=0)visit(i);
    previous=i;
  }
  board.onpointerdown=e=>{
    if(!e.isPrimary || e.button!==0)return;
    board.setPointerCapture(e.pointerId);
    previous=-1;
    touch(e);
  };
  board.onpointermove=e=>{if(board.hasPointerCapture(e.pointerId))touch(e);};
  $('#undo').onclick=()=>{steps.pop();used.pop();draw();};
  $('#reset').onclick=()=>{steps.length=used.length=0;draw();};
  draw();
})();
