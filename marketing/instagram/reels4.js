// REEL 10: pause game. The strawberry swings; only when it is over the blender the party is on. Loops without a cut.
const PAUSE=c=>()=>{D=10;const A=31,PY=-330,L=1000,ang=t=>A*Math.cos(t*Math.PI),X=t=>L*Math.sin(ang(t)*Math.PI/180),ON=t=>Math.abs(X(t))<118;
 const part=(on)=>scene(0,99,()=>{const d=cur;hooks.push(t=>{d.style.display=ON(t)===on?'':'none'});
  const dk=on?'':'filter:brightness(.5) saturate(.6) hue-rotate(12deg)';
  new El(`<img src="${U}bg_${c.bg}.jpg" style="object-fit:cover;object-position:${c.p}">`,W/2,H/2,W,H,'',on?'filter:saturate(1.25) brightness(1.08)':'filter:brightness(.3) saturate(.55) hue-rotate(18deg)');
  if(on){new El('',W/2,800,2300,2300,'rays','--c:rgba(255,236,130,.75)').idle(t=>({r:t*40}))}else new El('',W/2,H/2,W,H,'','background:radial-gradient(circle at 50% 42%,rgba(70,110,190,.35),rgba(4,8,30,.6) 70%)');
  // bulbs on a string
  for(let i=0;i<13;i++){const x=i*90,y=215+Math.sin(i/12*Math.PI)*70,q=['#ff5f6d','#ffd23f','#5fe07a','#4cc9f0','#ff9ff3'][i%5];new El('',x,y,34,44,'',`border-radius:50%;border:5px solid #3b2416;background:${on?q:'#48506a'};${on?`box-shadow:0 0 34px 12px ${q}`:''}`)}
  const k=on?2:1,P=(n,x,y,h,q=k)=>{const e=IM(n+'_'+q,x,y,h,{css:dk}).org('50% 100%');e.idle(on&&q===2?(w=>({y:-26,r:Math.sin(w*20+x)*5})):(w=>({r:Math.sin(w*Math.PI*2/5+x)*1.2})))};
  const SL=[[130,1010,430],[330,985,420],[760,985,420],[960,1010,420],[165,1270,470],[905,1275,470],[340,1330,330],[735,1330,330]];c.crowd.forEach((n,i)=>P(n,...SL[i],n===c.grump?1:k));
  // rope and strawberry share one pivot; the blender stands in front
  const rope=new El('',W/2,PY+L/2-40,14,L-80,'','background:#8a5a2b;border:4px solid #3b2416;border-radius:8px').org('50% '+(-0+0)+'px');rope.f=t=>({r:-ang(t)});
  const s=IM('f_'+c.f+'_'+(on?2:1),W/2,PY+L,270,{css:on?'':'filter:brightness(.92)'}).z(6);s.f=t=>({x:X(t),y:L*(Math.cos(ang(t)*Math.PI/180)-1),r:-ang(t)*.7});
  const b=IM(on?'blend_run':'blend_empty',W/2,1075,560,{css:on?`filter:${c.hue||'none'}`:'filter:brightness(.75)'}).z(7);if(on)b.idle(w=>({r:Math.sin(w*70)*1.6}));
  new El('',W/2,1690,W,620,'',`background:repeating-linear-gradient(90deg,#b5713a 0 212px,#8f5526 212px 218px);border-top:22px solid #d99a55;${on?'':'filter:brightness(.5) saturate(.7)'}`).z(8);
  TX(on?c.win:c.title,W/2,365,on?(c.win.length>12?122:142):(c.title.length>14?118:124),'y').z(20);if(!on)TX(`PAUSE when the ${c.f}<br>is over the blender`,W/2,500,56,'','line-height:1.12;text-align:center').z(20);
  TX(on?c.st+': ON':c.st+': OFF',W/2,1440,112,on?'':'r',on?'color:#7dff5a':'').z(20);TX(on?c.joke:c.off,W/2,1540,56).z(20);
  if(on)for(let i=0;i<70;i++){const q=['#ff5f6d','#ffd23f','#5fe07a','#4cc9f0','#ff9ff3'][i%5];new El('',(i*397)%1080,(i*211)%1330,24,36,'',`background:${q};border-radius:5px`).z(15).idle(w=>({r:i*47+w*300,y:((w*500+i*31)%120)}))}
  LOGO(230,1745,330).z(21);BADGES(735,1745,.86).z(21)});
 part(false);part(true);for(let i=0;i<10;i++)ev(i+.42,'yay')};

SC.reel10=PAUSE({f:'strawberry',bg:'waikiki',p:'60% 50%',crowd:['tiger','surfer','fox','koala2','bear','penguin','monkey','parrot'],grump:'penguin',title:'SAVE THE PARTY!',win:'YOU SAVED IT!',st:'PARTY',joke:'Penguin wanted mango',off:'No shake, no party'});
SC.reel11=PAUSE({f:'mango',bg:'borabora',p:'50% 50%',crowd:['panda','sunnies','otter','sheep','tiger','bear','bunny','cat'],grump:'cat',title:'WAKE THE BEACH!',win:'GOOD MORNING!',st:'SUN',joke:'Cat wanted five more minutes',off:'Everyone needs a mango shake',hue:'hue-rotate(28deg) brightness(1.18)'});
SC.reel12=PAUSE({f:'pineapple',bg:'rio',p:'50% 50%',crowd:['flamingo','beard','capybara','monkey','koala2','fox','penguin','parrot'],grump:'capybara',title:'LIGHTS OUT!',win:'LIGHTS ON!',st:'LIGHTS',joke:'Capybara liked the dark',off:'No shake, no electricity',hue:'hue-rotate(40deg) brightness(1.3)'});
