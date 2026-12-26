(() => {
  const hero=$('.hero'), art=$('.art'), button=$('#motion');
  const back=$('#sky').getContext('2d'), front=$('#orbit').getContext('2d');
  const media=matchMedia('(prefers-reduced-motion: reduce)');
  let paused=media.matches, visible=true, frame, last=0, time=0;
  let width,height,cx,cy,radius,stars=[],x=0,y=0,tx=0,ty=0;
  const tau=2*Math.PI;
  function resize(){
    width=hero.clientWidth;
    height=hero.clientHeight;
    const d=Math.min(devicePixelRatio,1.6);
    for(const ctx of [back,front]){
      ctx.canvas.width=width*d;
      ctx.canvas.height=height*d;
      ctx.setTransform(d,0,0,d,0,0);
    }
    const bounds=hero.getBoundingClientRect(), box=art.getBoundingClientRect();
    cx=box.left-bounds.left+box.width/2;
    cy=box.top-bounds.top+box.height/2;
    radius=art.offsetWidth*.55;
    let seed=157;
    const rand=()=> (seed=seed*16807%2147483647)/2147483647;
    stars=Array.from({length:Math.min(1150,Math.ceil(width*height/1150))},()=>({
      x:rand()*(width+120)-60,y:rand()*(height+120)-60,z:rand(),phase:rand()*tau
    }));
    paint();
  }
  function sparkle(ctx,a,b,r){
    ctx.save();
    ctx.translate(a,b);
    ctx.fillStyle='#fff7cb';
    ctx.shadowBlur=10;ctx.shadowColor='#ffd970';
    ctx.beginPath();
    for(let i=0;i<8;i++){
      const angle=i*tau/8, length=i%2?r*.19:r;
      ctx.lineTo(Math.cos(angle)*length*.77,Math.sin(angle)*length);
    }
    ctx.fill();
    ctx.restore();
  }
  // A tilted circular orbit, projected through a perspective camera.
  // Draw its two halves on opposite sides of the whale illustration.
  function project(a,ring){
    const tilt=1.18+ring*.14+y*.14+.06*Math.sin(time*.36);
    const roll=-.39+ring*.18+x*.09;
    const r=radius*(1-ring*.1);
    const u=r*Math.cos(a), v=r*Math.sin(a)*Math.cos(tilt);
    const z=r*Math.sin(a)*Math.sin(tilt);
    const scale=1/(1-z/(radius*3.8));
    return [cx+(u*Math.cos(roll)-v*Math.sin(roll))*scale,
            cy+(u*Math.sin(roll)+v*Math.cos(roll))*scale,scale];
  }
  function paint(){
    for(const ctx of [back,front])ctx.clearRect(0,0,width,height);
    for(const p of stars){
      const depth=1/(1.35-p.z*.88);
      const a=p.x+(x*13+Math.sin(time*.21+p.phase)*3)*depth;
      const b=p.y+(y*9+Math.cos(time*.18+p.phase)*4)*depth;
      back.globalAlpha=.52+.32*Math.sin(p.phase+time*(.45+p.z));
      if(p.z>.984)sparkle(back,a,b,4+p.phase);
      else{
        back.fillStyle='#e2edff';
        back.beginPath();back.arc(a,b,.5*depth,0,tau);back.fill();
      }
    }
    back.globalAlpha=1;
    if(!radius)return;
    for(let k=0;k<2;k++){
      for(const [side,ctx] of [front,back].entries()){
        ctx.beginPath();
        for(let n=0;n<=100;n++){
          const [a,b]=project(Math.PI*(side+n/100),k);
          ctx.lineTo(a,b);
        }
        ctx.strokeStyle=k?'#c4dcff42':'#ffe3ac88';
        ctx.lineWidth=k?.7:1;
        ctx.stroke();
      }
      for(let j=0;j<6;j++){
        const phase=time*(k?-.14:.18)+j*tau/6+.42+k;
        const ctx=Math.sin(phase)>0?front:back;
        const [a,b,s]=project(phase,k);
        if(j%3===0){
          for(let n=1;n<36;n++){
            const [u,v]=project(phase+(k?1:-1)*n*.007,k);
            ctx.fillStyle='rgba(255,229,177,'+(.7-n*.019)+')';
            ctx.beginPath();ctx.arc(u,v,(1.9-.05*n)*s,0,tau);ctx.fill();
          }
          sparkle(ctx,a,b,s*(width<800?7:12));
        }else{
          ctx.fillStyle=k?'#b9eaff':'#ffdf96';
          ctx.beginPath();ctx.arc(a,b,2*s,0,tau);ctx.fill();
        }
      }
    }
  }
  function tick(now){
    if(now-last>=32){
      time+=Math.min(64,now-last)/1000;
      last=now;
      x+=(tx-x)*.07;y+=(ty-y)*.07;
      paint();
    }
    frame=requestAnimationFrame(tick);
  }
  function update(){
    cancelAnimationFrame(frame);
    button.textContent=paused?'▷':'Ⅱ';
    button.title=paused?copy.resume:copy.pause;
    button.setAttribute('aria-label',button.title);
    if(!paused&&visible&&!document.hidden)frame=requestAnimationFrame(tick);
  }
  hero.onpointermove=e=>{
    const box=hero.getBoundingClientRect();
    tx=e.clientX/width*2-1;ty=(e.clientY-box.top)/height*2-1;
  };
  hero.onpointerleave=()=>{tx=ty=0;};
  button.onclick=()=>{paused=!paused;update();};
  media.onchange=()=>{paused=media.matches;update();};
  document.addEventListener('localechange',update);
  document.addEventListener('visibilitychange',update);
  new IntersectionObserver(([entry])=>{visible=entry.isIntersecting;update();}).observe(hero);
  const observer=new ResizeObserver(resize);
  observer.observe(hero);observer.observe(art);
  resize();update();
})();
