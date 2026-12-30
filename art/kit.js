// Section layouts shared by the README pages in decepticon.js and projects.js. Each one draws at s.y and
// adds its slices. K: Korean type. C: phone layout.
function kit(s,C,K){const {x,rule,post,glow}=s,W=C?900:1800,M=C?46:96,H=C?80:96,muted={col:MUTE};
  const label=(str,px,py,size,col=RED)=>text(x,str,px,py,size*(K?1.06:1),{w:400,fam:K?SANS:MONO,col,ls:K?0:.06});
  const width=(str,size,o={})=>{x.font=(o.it||'')+(o.w||400)+' '+size+'px '+(o.fam||SANS);return x.measureText(str).width};
  const cta=(str,px,py,size)=>{const w=text(x,str,px,py,size,{w:400});arrow(x,px+w+size*.55,py-size*.66,size*.62,C?3:2.5)};
  // heading at the left, short text at the right (desktop) or below it (phone); returns the last baseline
  const intro=(title,runs)=>{const y=s.y;heading(x,title,M-3,y+(C?132:160),H);return C?para(x,runs,M,y+208,W-2*M,42,56):Math.max(y+160,para(x,runs,980,y+124,W-M-980,36,50))};
  const terminal=(px,top,pw,code,fs,lh)=>{const h=code.length*lh+fs*2;x.beginPath();x.roundRect(px,top,pw,h,14);x.fillStyle='#101214';x.fill();x.strokeStyle='rgba(247,246,240,.14)';x.lineWidth=2;x.stroke();
    code.forEach(([p,l],i)=>{const by=top+fs+lh*(i+.68);if(p)text(x,p,px+fs,by,fs,{w:400,fam:MONO,col:RED});text(x,l,px+fs*2.3,by,fs,{w:400,fam:MONO,col:p||l.startsWith(' ')?SUB:MUTE})});return h};
  const node=(cx,cy,r,first)=>{x.beginPath();x.arc(cx,cy,r,0,7);x.fillStyle=first?RED:'#08090a';x.fill();x.strokeStyle=first?RED:BONE;x.lineWidth=2.5;x.stroke()};
  return {W,M,H,muted,label,width,cta,intro,terminal,

    nav(labels,names){const y=s.y,h=C?116:112,fs=Math.floor(Math.min(34,34*(W/5-20)/Math.max(...labels.map(n=>width(n,34)))));rule(y);rule(y+h);labels.forEach((n,i)=>{const w=W/5;if(i)post(i*w,y,h);if(C)text(x,n,i*w+(w-width(n,fs))/2,y+70,fs,{w:400});else{text(x,n,i*w+(i?44:M),y+68,34,{w:400});arrow(x,i==4?W-M-20:(i+1)*w-62,y+46,20,2.5)}});s.row(h,...names)},

    statement(quote,strong,body,link,name){const y=s.y;rule(y);const size=C?(K?62:74):(K?74:92),lh=size*1.12;let cx=M,by=y+(C?130:170);const o=K?{w:500,ls:-.03}:{w:400,fam:SERIF,it:'italic ',ls:-.02};
      for(const wd of quote.split(' ')){const m=width(wd,size,o)+size*(o.ls*wd.length),sp=size*(K?.26:.22);if(cx>M&&cx+m>W-M-(C?0:120)){cx=M;by+=lh}text(x,wd,cx,by,size,o);cx+=m+sp}
      const e=para(x,[[strong,{}],[body,muted]],M,by+(C?96:104),C?W-2*M:1240,C?44:42,60);if(link)cta(link,M,e+96,C?42:36);s.row(e+(C?160:176)-(link?0:86)-y,name)},

    // panels are [label, lines] or [label, lines, phone lines]; a line is [prompt, text]
    terminals(title,note,panels,name){const y=s.y;rule(y);const e=intro(title,[[note,muted]]);let b=e+(C?50:80);
      if(C){for(const [l,code,phone=code] of panels){text(x,l,M,b+44,38,{w:400});b+=76+terminal(M,b+76,W-2*M,phone,29,54)+44}s.row(b+30-y,name)}
      else{const w=W/2;let h=0;panels.forEach(([l,code],i)=>{const px=i?w+20:M,pw=panels.length>1?w-M-20:W-2*M;text(x,l,px,b+30,34,{w:400});h=Math.max(h,terminal(px,b+62,pw,code,panels.length>1?23:28,panels.length>1?48:54))});s.row(b+h+152-y,name)}},

    // two by two: [title, text] with a drawing each
    cells(title,items,glyphs,head,names){let y=s.y;rule(y);heading(x,title,M-3,y+(C?132:160),H);s.row(C?180:240,head);y=s.y;const w=W/2;
      for(const p of [0,2]){const cell=(i,draw)=>{const l=(i%2)*w+(i%2?(C?34:60):M);if(C){const e=para(x,[[items[i][0],{w:500}]],l,draw?y+338:-9e3,w-70,44,52);return para(x,[[items[i][1],muted]],l,e+58,w-64,36,48)+56}
          return para(x,[[items[i][1],muted]],l,draw?y+346:-9e3,w-150,32,46)+72};
        // measure off-canvas first so both cells get the taller height
        const h=Math.max(cell(p,0),cell(p+1,0))+9e3+(C?338:346);rule(y);post(w,y,h);
        for(const i of [p,p+1]){const l=(i%2)*w,gx=C?l+w/2:l+w-(i%2?270:240),gy=y+(C?152:142);x.save();x.beginPath();x.rect(l+(i%2?1:0),y+1,w-1,h-1);x.clip();glow(gx,gy,C?300:420,.9);glyphs[i](x,gx,gy,C?108:118);x.restore();
          cell(i,1);if(!C){const tl=l+(i%2?60:M);text(x,'0'+(i+1),tl,y+86,32,{w:400,fam:MONO,col:RED});para(x,[[items[i][0],{w:500,ls:-.035}]],tl,y+286,700,K?46:50,58)}}
        s.row(h,names[p],names[p+1]);y=s.y}},

    steps(title,note,items,name){const y=s.y;rule(y);const e=intro(title,[[note,muted]]),n=items.length;x.strokeStyle='rgba(247,246,240,.35)';x.lineWidth=2;x.beginPath();
      if(C){const top=e+70,lh=92;x.moveTo(M+12,top+lh/2);x.lineTo(M+12,top+lh*(n-.5));x.stroke();items.forEach((v,i)=>{const cy=top+lh*(i+.5);node(M+12,cy,11,!i);text(x,v,M+56,cy+15,44,{w:400})});s.row(top+lh*n+46-y,name)}
      else{const cy=e+130,w=(W-2*M)/n;x.moveTo(M+12,cy);x.lineTo(M+(n-1)*w+12,cy);x.stroke();items.forEach((v,i)=>{node(M+12+i*w,cy,12,!i);para(x,[[v,{}]],M+i*w,cy+66,w-24,31,40)});s.row(cy+176-y,name)}},

    words(title,note,list,name){const y=s.y;rule(y);const e=intro(title,[[note,muted]]),size=C?46:50,lh=C?72:76;const b=para(x,list.map((n,i)=>[n.replace(/ /g,'\u00a0')+(i<list.length-1?',':''),i%2?muted:{}]),M,e+(C?100:116),W-2*M,size,lh);s.row(b+(C?66:84)-y,name)},

    // rows of [name, text]; with marks, [name, text, first, second] and two column titles
    table(title,note,rows,marks,name){const y=s.y;rule(y);const e=intro(title,[[note,muted]]);let top=e+(C?(marks?110:60):(marks?130:90));const at=C?[W-M-150,W-M-36]:[700,860];
      if(marks)marks.forEach((m,i)=>{x.font='400 '+(C?26:26)+'px '+MONO;const w=x.measureText(m).width;text(x,m,at[i]-w/2,top-26,26,{w:400,fam:MONO,col:MUTE})});
      for(const [n,d,...on] of rows){const lh=C?0:82;rule(top,M,W-M);
        if(marks)on.forEach((v,i)=>{const cy=top+(C?64:41);x.beginPath();x.arc(at[i],cy,11,0,7);x.strokeStyle=v?RED:'rgba(247,246,240,.3)';x.lineWidth=2.5;if(v){x.fillStyle=RED;x.fill()}x.stroke()});
        if(C){text(x,n,M,top+66,44,{w:400});top=para(x,[[d,muted]],M,top+118,W-2*M-(marks?250:0),36,48)+44}
        else{text(x,n,M,top+54,38,{w:400});text(x,d,marks?980:560,top+54,34,{w:400,col:MUTE,ls:-.01});top+=lh}}
      s.row(top+(C?20:64)-y,name)},

    async picture(title,note,link,src,{zoom,shift,tall,invert},caption,name){const y=s.y;rule(y);const e=intro(title,[[note,muted]]),cy=e+(C?76:64);cta(link,C?M:980,cy,C?42:36);const sw=W-2*M,[p,z]=canvas(sw,tall[C?1:0]),i=await img(src),pad=invert?34:0,k=C?zoom:(sw-2*pad)/i.width;
      z.imageSmoothingQuality='high';z.beginPath();z.roundRect(0,0,sw,p.height+40,18);z.clip();if(invert){z.fillStyle='#fff';z.fillRect(0,0,p.width,p.height)}z.drawImage(i,C?shift:pad,pad,i.width*k,i.height*k);const d=z.getImageData(0,0,p.width,p.height),a=d.data;for(let j=0;j<a.length;j+=4){const v=a[j]*.35+a[j+1]*.45+a[j+2]*.2,o=invert?16+(255-v)*.86:Math.max(0,v-14)*.92;a[j]=o;a[j+1]=o;a[j+2]=o}z.putImageData(d,0,0);
      z.strokeStyle='rgba(247,246,240,.22)';z.lineWidth=3;z.beginPath();z.roundRect(1,1,sw-2,p.height+40,18);z.stroke();const g=z.createLinearGradient(0,p.height*.45,0,p.height);g.addColorStop(0,'#000');g.addColorStop(1,'transparent');z.globalCompositeOperation='destination-in';z.fillStyle=g;z.fillRect(0,0,sw,p.height);if(C&&invert){const r=z.createLinearGradient(sw*.72,0,sw,0);r.addColorStop(0,'#000');r.addColorStop(1,'transparent');z.fillStyle=r;z.fillRect(0,0,sw,p.height)}
      const top=cy+(C?70:90);glow(W/2,top+300,C?600:1000,.8);x.drawImage(p,M,top);let b=top+p.height+(C?0:10);
      if(C)b=para(x,[[caption[1],muted]],M,b+20,W-2*M,34,46);else label(caption[0],M,b,26,MUTE);s.row(b+(C?60:70)-y,name)},

    foot(items,names){const y=s.y,w=W/3,h=C?230:270;rule(y);items.forEach(([a,b],i)=>{if(i)post(i*w,y,h);const m=i*w+(C?(i?24:M):(i?50:M));
      if(C)para(x,[[a,{w:500}]],m,y+84,w-(i?40:60),40,50);else{text(x,a,m-2,y+108,46,{ls:-.035});para(x,[[b,muted]],m,y+164,w-(i==1?90:130),32,46)}});s.row(h,...names)},

    legal(line,license,name){const y=s.y;rule(y);const lw=width(license,34),e=para(x,[[line,{}]],M,y+(C?80:74),C?W-2*M:W-2*M-lw-110,C?38:34,C?52:48);if(C){text(x,license,M,e+62,36,{w:400,col:MUTE});s.row(e+110-y,name)}else{text(x,license,W-M-lw,y+74,34,{w:400,col:MUTE});s.row(e+52-y,name)}},
  }}

// small drawings for cells
const ring=(o,a,red=()=>false,R=.3)=>({f:t=>add(rot([Math.cos(t),Math.sin(t)*.72,0],...a),o),R,NU:96,NV:20,red});
const chain=(x,cx,cy,S)=>tubes(x,[ring([-1.25,.42,0],[.5,.5,-.5],undefined,.24),ring([0,0,0],[-.9,-.5,-.35],()=>true,.24),ring([1.25,-.42,0],[.5,.5,-.5],undefined,.24)],cx,cy,S*.62,1.5);
const loop=(x,cx,cy,S)=>tubes(x,[{...ring([0,0,0],[-.85,.35,.1],u=>u%(1/3)<.13,.3),NU:144}],cx,cy,S*.88,1.6);
const windows=prompt=>(x,cx,cy,S)=>{for(const [i,k] of [2,1,0].entries()){const ox=cx-S*.95+k*S*.27-S*.1,oy=cy-S*.42-k*S*.27+S*.2,w=S*1.55,h=S*1;x.beginPath();x.roundRect(ox,oy,w,h,8);x.fillStyle='#0c0e0f';x.fill();x.strokeStyle='rgba(247,246,240,'+(.25+i*.28)+')';x.lineWidth=2;x.stroke();
  x.beginPath();x.moveTo(ox,oy+S*.17);x.lineTo(ox+w,oy+S*.17);x.stroke();if(i==2){text(x,prompt,ox+S*.13,oy+S*.45,S*.19,{w:400,fam:MONO,col:SUB});x.fillStyle=RED;x.fillRect(ox+S*(.18+.12*prompt.length),oy+S*.3,S*.1,S*.19);x.fillStyle='rgba(247,246,240,.22)';x.fillRect(ox+S*.13,oy+S*.6,S*.95,3);x.fillRect(ox+S*.13,oy+S*.76,S*.6,3)}}};
const boxes=(x,cx,cy,S)=>{const cube=(r,n,col,lw)=>{x.lineWidth=lw;x.strokeStyle=col;const p=(a,b,c)=>{const v=rot([a*r,b*r,c*r],.5,.72,0);return [cx+v[0]*S,cy-v[1]*S]};
  for(let i=0;i<=n;i++){const u=i/n*2-1;for(const [a,b] of [[[u,-1,1],[u,1,1]],[[-1,u,1],[1,u,1]],[[-1,u,-1],[-1,u,1]],[[-1,-1,u],[-1,1,u]],[[u,1,-1],[u,1,1]],[[-1,1,u],[1,1,u]]]){x.beginPath();x.moveTo(...p(...a));x.lineTo(...p(...b));x.stroke()}}};
  cube(.29,6,'rgba(255,82,80,.95)',2);cube(.62,1,'rgba(247,246,240,.8)',2);cube(.62,12,'rgba(247,246,240,.16)',1.2)};
// stacked grids, the Vigilo drawing
function planes(x,cx,cy,S,{layers=5,cells=16,lw=1.3,gap=.36}={}){const mid=layers>>1;
  for(let k=layers-1;k>=0;k--){const q=(u,v)=>[cx+(u-v)*S*.98+(k-mid)*-.03*S,cy+(u+v)*S*.42+(k-mid)*S*gap+(v-u)*S*.06],red=k==mid,c=[q(-.5,-.5),q(.5,-.5),q(.5,.5),q(-.5,.5)];
    x.beginPath();c.forEach((p,i)=>i?x.lineTo(...p):x.moveTo(...p));x.closePath();x.fillStyle=red?'rgba(96,16,20,.82)':'rgba(12,13,14,.8)';x.fill();
    x.lineWidth=lw*.75;x.strokeStyle=red?'rgba(255,82,80,.55)':'rgba(247,246,240,.34)';for(let i=1;i<cells;i++){const u=i/cells-.5;x.beginPath();x.moveTo(...q(u,-.5));x.lineTo(...q(u,.5));x.moveTo(...q(-.5,u));x.lineTo(...q(.5,u));x.stroke()}
    x.lineWidth=lw*1.5;x.strokeStyle=red?'rgba(255,96,94,.95)':'rgba(247,246,240,.85)';x.beginPath();c.forEach((p,i)=>i?x.lineTo(...p):x.moveTo(...p));x.closePath();x.stroke();x.fillStyle=red?RED:BONE;for(const p of c){x.beginPath();x.arc(...p,lw*2,0,7);x.fill()}}}
const layers=(x,cx,cy,S)=>planes(x,cx,cy,S*1.15,{layers:3,cells:9,gap:.32});
const bars=(x,cx,cy,S)=>{[.42,.7,.55,1,.8,1.28].forEach((h,i)=>{const w=S*.24,l=cx-S*.95+i*S*.33,t=cy+S*.62-h*S,b=cy+S*.62,d=S*.09,red=i==3,line=red?'rgba(255,82,80,':'rgba(247,246,240,';
  x.lineWidth=1.6;x.fillStyle=red?'#5a1214':'#101214';x.strokeStyle=line+'.85)';for(const f of [[[l,t],[l+w,t],[l+w,b],[l,b]],[[l,t],[l+d,t-d],[l+w+d,t-d],[l+w,t]],[[l+w,t],[l+w+d,t-d],[l+w+d,b-d],[l+w,b]]]){x.beginPath();f.forEach((p,j)=>j?x.lineTo(...p):x.moveTo(...p));x.closePath();x.fill();x.stroke()}
  x.lineWidth=1.2;x.strokeStyle=line+'.35)';for(let v=b-7;v>t+3;v-=7){x.beginPath();x.moveTo(l,v);x.lineTo(l+w,v);x.stroke()}})};
