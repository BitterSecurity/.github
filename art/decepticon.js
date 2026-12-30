// Decepticon's README, drawn like the organization page with the helpers in index.html.
// Every entry is [English, Korean, Turkish]; in headings *word* is set in the italic serif.
// Keep facts here stable: anything that changes between releases belongs in the README text.
const README = {
  tagline: ['Autonomous red team *agent*', '자율 레드팀 에이전트', 'Otonom kırmızı takım *ajanı*'],
  lead: ['Runs realistic attack chains inside the scope you approve.', '사용자가 승인한 범위 안에서 현실적인 공격 체인을 실행합니다.', 'Onayladığınız kapsam içinde gerçekçi saldırı zincirleri yürütür.'],
  nav: [['Website', 'Docs', 'Discord', '한국어', 'Türkçe'], ['홈페이지', '문서', 'Discord', 'English', 'Türkçe'], ['Web sitesi', 'Belgeler', 'Discord', 'English', '한국어']],
  quote: ['“Another AI hacker? Let us guess — it runs nmap and writes a report.”', '“또 AI 해킹 툴이야? nmap 돌리고 리포트 쓰는 거 아니야?”', '“Bir yapay zekâ hacker daha mı? Tahmin edelim — nmap çalıştırıp rapor yazıyor.”'],
  not: ["That's not what this is.", 'Decepticon은 다릅니다.', 'Bu, o değil.'],
  answer: ['Decepticon moves through reconnaissance, exploitation, privilege escalation, lateral movement and C2 the way a real adversary would, not the way a scanner does.', '정찰, 초기 침투, 권한 상승, 횡이동, C2까지 스캐너가 아닌 실제 공격자의 방식으로 움직입니다.', 'Keşif, sömürü, yetki yükseltme, yanal hareket ve C2 adımlarını bir tarayıcı gibi değil, gerçek bir saldırgan gibi yürütür.'],
  demo: ['Watch the CLI demo', 'CLI 데모 보기', 'CLI demosunu izle'],
  install: ['Install', '설치', 'Kurulum'],
  needs: ['Needs Docker with Compose v2, running. Copy the commands from the text below.', 'Compose v2를 포함한 Docker가 실행 중이어야 합니다. 명령은 아래 텍스트에서 복사하세요.', 'Compose v2 ile Docker çalışıyor olmalıdır. Komutları aşağıdaki metinden kopyalayın.'],
  desktop: ['Decepticon *Desktop*', 'Decepticon Desktop', 'Decepticon *Desktop*'],
  soon: ['Coming soon to macOS, Windows and Linux.', 'macOS, Windows, Linux용으로 준비 중입니다.', 'Yakında macOS, Windows ve Linux için.'],
  wait: ['Join the waitlist', '대기자 명단 등록', 'Bekleme listesine katıl'],
  shot: ['SITE PREVIEW WITH SAMPLE DATA. NOT PART OF THE OSS RELEASE.', '샘플 데이터를 사용한 사이트 미리보기입니다. OSS 릴리스에는 포함되지 않습니다.', 'ÖRNEK VERİLİ SİTE ÖNİZLEMESİ. OSS SÜRÜMÜNÜN PARÇASI DEĞİLDİR.'],
  proof: [['Every result and trace', 'Compared with other agents'], ['전체 결과와 트레이스', '다른 에이전트와 비교'], ['Tüm sonuçlar ve izler', 'Diğer ajanlarla karşılaştırma']],
  why: ['Why *Decepticon*', '왜 Decepticon인가', 'Neden *Decepticon*'],
  reasons: [[['Real kill chains', 'Follows the operation plan through whatever path opens up: pivoting, adapting, chaining techniques.'], ['Interactive shells', 'Keeps msfconsole, sliver-client and evil-winrm open in tmux and answers their prompts.'], ['Isolated sandbox', 'Commands run in a Kali Linux sandbox on its own network, apart from the management plane.'], ['Offense serves defense', 'Planned: an attack, defend, verify loop that turns findings into better defenses.']],
    [['실제 킬체인', '작전 계획을 따라 열린 경로로 목표를 추적합니다. 피벗하고, 적응하고, 기술을 연결합니다.'], ['인터랙티브 셸', 'msfconsole, sliver-client, evil-winrm을 tmux에 열어 두고 프롬프트에 응답합니다.'], ['격리된 샌드박스', '명령은 관리망과 분리된 전용 네트워크의 Kali Linux 샌드박스에서 실행됩니다.'], ['방어를 위한 공격', '계획 중: 발견 사항을 공격, 방어, 검증 사이클로 방어 개선에 연결합니다.']],
    [['Gerçek saldırı zincirleri', 'Operasyon planını açılan yoldan izler: dönüş yapar, uyum sağlar, teknikleri zincirler.'], ['Etkileşimli kabuklar', 'msfconsole, sliver-client ve evil-winrm araçlarını tmux içinde açık tutar, istemlerini yanıtlar.'], ['Yalıtılmış sandbox', 'Komutlar, yönetim düzleminden ayrı bir ağdaki Kali Linux sandbox içinde çalışır.'], ['Savunma için saldırı', 'Planlanan: bulguları savunmaya dönüştüren saldır, savun, doğrula döngüsü.']]],
  arch: ['Two *networks*', '분리된 두 네트워크', 'İki ayrı *ağ*'],
  apart: ['The agents are managed on one network and act on another.', '에이전트를 관리하는 네트워크와 공격을 실행하는 네트워크가 다릅니다.', 'Ajanlar bir ağda yönetilir, başka bir ağda çalışır.'],
  planes: [['Management', 'Operations'], ['관리', '작전'], ['Yönetim', 'Operasyon']],
  nodes: [[['Agent runtime', 'LiteLLM', 'PostgreSQL', 'Skillogy'], ['Kali sandbox', 'C2 server', 'Targets']], [['에이전트 런타임', 'LiteLLM', 'PostgreSQL', 'Skillogy'], ['Kali 샌드박스', 'C2 서버', '대상 시스템']], [['Ajan çalışma zamanı', 'LiteLLM', 'PostgreSQL', 'Skillogy'], ['Kali sandbox', 'C2 sunucusu', 'Hedefler']]],
  graph: ['knowledge graph', '지식 그래프', 'bilgi grafiği'],
  demand: ['Started only when needed:', '필요할 때만 시작:', 'Yalnızca gerektiğinde başlar:'],
  agents: ['Agents for *every phase*', '단계별 에이전트', 'Her aşamada *uzman*'],
  fresh: ['Each objective starts with a fresh context window, so noise never piles up.', '목표마다 새로운 컨텍스트 윈도우로 시작해 노이즈가 쌓이지 않습니다.', 'Her hedef taze bir bağlam penceresiyle başlar; gürültü birikmez.'],
  phases: [['Orchestration', 'Reconnaissance', 'Exploitation', 'Post-exploitation', 'Vulnerability research', 'Domain specialists'], ['오케스트레이션', '정찰', '초기 침투', '사후 익스플로잇', '취약점 연구', '도메인 전문'], ['Orkestrasyon', 'Keşif', 'Sömürü', 'Sömürü sonrası', 'Açık araştırması', 'Alan uzmanları']],
  models: ['Your *models*', '원하는 모델로', 'Kendi *modeliniz*'],
  chain: ['List your credentials in order. Decepticon builds the fallback chain.', '자격 증명을 우선순위로 등록하면 폴백 체인을 구성합니다.', 'Kimlik bilgilerinizi sıralayın; yedekleme zincirini Decepticon kurar.'],
  road: ['What comes *next*', '로드맵', 'Yol *haritası*'],
  order: ['In priority order. Not release dates.', '우선순위 순서이며 출시일이 아닙니다.', 'Öncelik sırasıyla. Yayın tarihi değildir.'],
  steps: [[['Rust port', 'In progress'], ['Quantum Agent runtime', 'In progress'], ['Desktop app', 'Not released'], ['Mobile app', 'Not started'], ['AutoBot integration', 'Planned']], [['Rust 이식', '진행 중'], ['Quantum Agent 런타임', '진행 중'], ['데스크톱 앱', '미출시'], ['모바일 앱', '시작 전'], ['AutoBot 통합', '계획']], [["Rust'a geçiş", 'Devam ediyor'], ['Quantum Agent çalışma zamanı', 'Devam ediyor'], ['Masaüstü uygulaması', 'Yayınlanmadı'], ['Mobil uygulama', 'Başlanmadı'], ['AutoBot entegrasyonu', 'Planlandı']]],
  foot: [[['Contribute', 'First PR? Request a vouch before you start'], ['Report a vulnerability', 'Privately, through the security policy'], ['Community', 'Ask questions and compare notes on Discord']], [['기여하기', '기여 안내를 먼저 확인하세요'], ['취약점 제보', '보안 정책에 따라 비공개로 제보해 주세요'], ['커뮤니티', 'Discord에서 질문하고 토론하세요']], [['Katkı', "İlk PR'ınız mı? Başlamadan önce vouch isteyin"], ['Güvenlik açığı bildir', 'Özel olarak, güvenlik politikası üzerinden'], ['Topluluk', "Discord'da soru sorun ve tartışın"]]],
  legal: ['Use it only where the system owner has given you written authorization.', '시스템 소유자가 서면으로 허가한 환경에서만 사용하세요.', 'Yalnızca sistem sahibinin yazılı izin verdiği yerlerde kullanın.'],
};
const PROVIDERS = ['Anthropic', 'OpenAI', 'Google Gemini', 'DeepSeek', 'xAI', 'Mistral', 'MiniMax', 'OpenRouter', 'Nvidia NIM', 'Ollama'];

const ring=(o,a,red=()=>false,R=.3)=>({f:t=>add(rot([Math.cos(t),Math.sin(t)*.72,0],...a),o),R,NU:96,NV:20,red});
const GLYPHS=[
  (x,cx,cy,S)=>tubes(x,[ring([-1.25,.42,0],[.5,.5,-.5],undefined,.24),ring([0,0,0],[-.9,-.5,-.35],()=>true,.24),ring([1.25,-.42,0],[.5,.5,-.5],undefined,.24)],cx,cy,S*.62,1.5),
  (x,cx,cy,S)=>{for(const [i,k] of [2,1,0].entries()){const ox=cx-S*.95+k*S*.27-S*.1,oy=cy-S*.42-k*S*.27+S*.2,w=S*1.55,h=S*1;x.beginPath();x.roundRect(ox,oy,w,h,8);x.fillStyle='#0c0e0f';x.fill();x.strokeStyle='rgba(247,246,240,'+(.25+i*.28)+')';x.lineWidth=2;x.stroke();
      x.beginPath();x.moveTo(ox,oy+S*.17);x.lineTo(ox+w,oy+S*.17);x.stroke();if(i==2){text(x,'msf6 >',ox+S*.13,oy+S*.45,S*.19,{w:400,fam:MONO,col:SUB});x.fillStyle=RED;x.fillRect(ox+S*.9,oy+S*.3,S*.1,S*.19);x.fillStyle='rgba(247,246,240,.22)';x.fillRect(ox+S*.13,oy+S*.6,S*.95,3);x.fillRect(ox+S*.13,oy+S*.76,S*.6,3)}}},
  (x,cx,cy,S)=>{const cube=(r,n,col,lw)=>{x.lineWidth=lw;x.strokeStyle=col;const p=(a,b,c)=>{const v=rot([a*r,b*r,c*r],.5,.72,0);return [cx+v[0]*S,cy-v[1]*S]};
      for(let i=0;i<=n;i++){const u=i/n*2-1;for(const [a,b] of [[[u,-1,1],[u,1,1]],[[-1,u,1],[1,u,1]],[[-1,u,-1],[-1,u,1]],[[-1,-1,u],[-1,1,u]],[[u,1,-1],[u,1,1]],[[-1,1,u],[1,1,u]]]){x.beginPath();x.moveTo(...p(...a));x.lineTo(...p(...b));x.stroke()}}};
      cube(.29,6,'rgba(255,82,80,.95)',2);cube(.62,1,'rgba(247,246,240,.8)',2);cube(.62,12,'rgba(247,246,240,.16)',1.2)},
  (x,cx,cy,S)=>tubes(x,[{...ring([0,0,0],[-.85,.35,.1],u=>u%(1/3)<.13,.3),NU:144}],cx,cy,S*.88,1.6),
];

async function readme(L,C){const K=L==1,W=C?900:1800,M=C?46:96,t=k=>README[k][L],s=sheet(W,C?12000:9000,K),{x,rule,post,glow}=s;
  let y=0;const row=(...a)=>{s.row(...a);y=s.y},H=C?80:96,muted={col:MUTE};
  const label=(str,px,py,size,col=RED)=>text(x,str,px,py,size*(K?1.06:1),{w:400,fam:K?SANS:MONO,col,ls:K?0:.06});
  const width=(str,size,o={})=>{x.font=(o.it||'')+(o.w||400)+' '+size+'px '+(o.fam||SANS);return x.measureText(str).width};
  const cta=(str,px,py,size)=>{const w=text(x,str,px,py,size,{w:400});arrow(x,px+w+size*.55,py-size*.66,size*.62,C?3:2.5)};
  // heading at the left, short text at the right (desktop) or below it (phone); returns the last baseline
  const intro=(h,runs)=>{heading(x,t(h),M-3,y+(C?132:160),H);return C?para(x,runs,M,y+208,W-2*M,42,56):Math.max(y+160,para(x,runs,980,y+124,W-M-980,36,50))};
  const terminal=(px,top,pw,code,fs,lh)=>{const h=code.length*lh+fs*2;x.beginPath();x.roundRect(px,top,pw,h,14);x.fillStyle='#101214';x.fill();x.strokeStyle='rgba(247,246,240,.14)';x.lineWidth=2;x.stroke();
    code.forEach(([p,l],i)=>{const by=top+fs+lh*(i+.68);if(p)text(x,p,px+fs,by,fs,{w:400,fam:MONO,col:RED});text(x,l,px+fs*2.3,by,fs,{w:400,fam:MONO,col:SUB})});return h};

  // opening
  if(C){glow(450,470,640);knot(x,455,470,104,2.5);label('BITTER SECURITY',M,92,34);
    text(x,'Decepticon',M-7,990,164,{ls:-.05});heading(x,t('tagline'),M-2,1084,K?60:64);const e=para(x,[[t('lead'),muted]],M,1168,W-2*M,44,60);row(e+70,'hero')}
  else{glow(1345,450,900);knot(x,1345,452,107,2.6);x.fillStyle=RED;x.fillRect(M,150,58,3);text(x,'BITTER SECURITY',M+84,162,32,{w:400,fam:MONO,col:RED,ls:.08});
    text(x,'Decepticon',M-9,470,172,{ls:-.05});heading(x,t('tagline'),M-2,572,K?62:58);para(x,[[t('lead'),muted]],M,668,640,38,56);row(900,'hero')}
  {const h=C?116:112;rule(y);rule(y+h);t('nav').forEach((n,i)=>{const w=W/5;if(i)post(i*w,y,h);if(C)text(x,n,i*w+(w-width(n,34))/2,y+70,34,{w:400});else{text(x,n,i*w+(i?44:M),y+68,34,{w:400});arrow(x,i==4?W-M-20:(i+1)*w-62,y+46,20,2.5)}});
    row(h,'nav-website','nav-docs','nav-discord','nav-language-a','nav-language-b')}
  s.live(C?260:214);y=s.y;

  // what it is
  {rule(y);const size=C?(K?62:74):(K?74:92),lh=size*1.12,runs=t('quote').split(' ');let cx=M,by=y+(C?130:170);const o=K?{w:500,ls:-.03}:{w:400,fam:SERIF,it:'italic ',ls:-.02};
    for(const wd of runs){const m=width(wd,size,o)+size*(o.ls*wd.length),sp=size*(K?.26:.22);if(cx>M&&cx+m>W-M-(C?0:120)){cx=M;by+=lh}text(x,wd,cx,by,size,o);cx+=m+sp}
    const e=para(x,[[t('not'),{}],[t('answer'),muted]],M,by+(C?96:104),C?W-2*M:1240,C?44:42,C?60:60);cta(t('demo'),M,e+(C?96:96),C?42:36);row(e+(C?160:176)-y,'about')}

  // install
  {rule(y);const e=intro('install',[[t('needs'),muted]]);let b=e+(C?50:80);
    const unix=[['$','curl -fsSL https://decepticon.red/install | bash'],['$','decepticon onboard'],['$','decepticon']],win=[['>','irm https://decepticon.red/install.ps1 | iex'],['>','decepticon onboard'],['>','decepticon']],w=W/2;
    if(C){for(const [l,code] of [['macOS, Linux, WSL2',[['$','curl -fsSL \\'],['','  https://decepticon.red/install | bash'],...unix.slice(1)]],['Windows PowerShell',[['>','irm `'],['','  https://decepticon.red/install.ps1 | iex'],...win.slice(1)]]]){text(x,l,M,b+44,38,{w:400});b+=76+terminal(M,b+76,W-2*M,code,29,54)+44}row(b+30-y,'install')}
    else{let h;[['macOS, Linux, WSL2',unix],['Windows PowerShell',win]].forEach(([l,code],i)=>{const px=i?w+20:M;text(x,l,px,b+30,34,{w:400});h=terminal(px,b+62,w-M-20,code,23,48)});row(b+h+152-y,'install')}}

  // below the benchmark chart, which live.py draws
  {    const h=C?170:112,w=W/2;rule(y);post(w,y,h);t('proof').forEach((p,i)=>{const l=i*w+(i?(C?34:60):M);if(C){para(x,[[p,{}]],l,y+74,w-130,38,48);arrow(x,(i+1)*w-60,y+48,26,3)}else{text(x,p,l,y+68,34,{w:400});arrow(x,(i+1)*w-(i?M:60)-20,y+46,20,2.5)}});row(h,'results','comparison')}

  // why
  {rule(y);heading(x,t('why'),M-3,y+(C?132:160),H);row(C?180:240,'why');const w=W/2,names=['kill-chains','shells','sandbox','vaccine'],r=t('reasons');
    for(const p of [0,2]){let h=0;const cell=(i,draw)=>{const l=(i%2)*w+(i%2?(C?34:60):M);if(C){const e=para(x,[[r[i][0],{w:500}]],l,draw?y+338:-9e3,w-70,44,52);return para(x,[[r[i][1],muted]],l,e+58,w-64,36,48)+56}
          return para(x,[[r[i][1],muted]],l,draw?y+346:-9e3,w-150,32,46)+72};
      // measure off-canvas first so both cells get the taller height
      h=Math.max(cell(p,0),cell(p+1,0))+9e3+(C?338:346);rule(y);post(w,y,h);
      for(const i of [p,p+1]){const l=(i%2)*w,gx=C?l+w/2:l+w-(i%2?270:240),gy=y+(C?152:142);x.save();x.beginPath();x.rect(l+(i%2?1:0),y+1,w-1,h-1);x.clip();glow(gx,gy,C?300:420,.9);GLYPHS[i](x,gx,gy,C?108:118);x.restore();
        cell(i,1);if(!C){const tl=l+(i%2?60:M);text(x,'0'+(i+1),tl,y+86,32,{w:400,fam:MONO,col:RED});para(x,[[r[i][0],{w:500,ls:-.035}]],tl,y+286,700,K?46:50,58)}}
      row(h,names[p],names[p+1])}}

  // architecture
  {rule(y);const e=intro('arch',[[t('apart'),muted]]),top=e+(C?70:100),[L1,L2]=t('nodes'),nets=['decepticon-net','sandbox-net'],lh=C?74:84;
    const panel=(px,py,pw,i,list)=>{const h=list.length*lh+(C?120:136);glow(px+pw/2,py+h/2,C?420:560,.7);x.beginPath();x.roundRect(px,py,pw,h,18);x.fillStyle='rgba(16,18,20,.75)';x.fill();x.strokeStyle='rgba(247,246,240,.2)';x.lineWidth=2;x.stroke();
      text(x,t('planes')[i],px+36,py+62,C?38:36);const n=nets[i];x.font='400 28px '+MONO;text(x,n,px+pw-36-x.measureText(n).width,py+60,28,{w:400,fam:MONO,col:MUTE});
      list.forEach((nm,j)=>{const ry=py+(C?96:108)+j*lh;rule(ry,px+36,px+pw-36);x.strokeStyle='rgba(247,246,240,.7)';x.lineWidth=2.5;x.beginPath();x.arc(px+48,ry+lh/2,8,0,7);x.stroke();text(x,nm,px+78,ry+lh/2+13,C?38:36,{w:400,col:SUB})});return h};
    const hub=(cx,cy)=>{x.beginPath();x.arc(cx,cy,15,0,7);x.fillStyle=RED;x.fill();x.beginPath();x.arc(cx,cy,34,0,7);x.strokeStyle='rgba(251,96,94,.5)';x.lineWidth=2;x.stroke()};let bottom;
    x.strokeStyle=RED;
    if(C){const h1=panel(M,top,W-2*M,0,L1),mid=top+h1+85,h2=panel(M,top+h1+170,W-2*M,1,L2);x.strokeStyle=RED;x.lineWidth=3;x.beginPath();x.moveTo(M+120,top+h1);x.lineTo(M+120,top+h1+170);x.stroke();hub(M+120,mid);const n=text(x,'Neo4j',M+180,mid+14,40);text(x,t('graph'),M+196+n,mid+14,36,{w:400,col:MUTE});bottom=top+h1+170+h2}
    else{const pw=640,h=panel(M,top,pw,0,L1);const l2=W-M-pw,h2=L2.length*lh+136,t2=top+(h-h2)/2;panel(l2,t2,pw,1,L2);const cy=top+h/2;x.strokeStyle=RED;x.lineWidth=3;x.beginPath();x.moveTo(M+pw,cy);x.lineTo(l2,cy);x.stroke();hub(W/2,cy);text(x,'Neo4j',W/2-width('Neo4j',38,{w:500})/2,cy-62,38);const g=t('graph');text(x,g,W/2-width(g,30)/2,cy+82,30,{w:400,col:MUTE});bottom=top+h}
    const b=para(x,[[t('demand'),muted],['BloodHound\u00a0CE, Sliver\u00a0C2, REA\u00a0/\u00a0Ghidra',{}]],M,bottom+(C?84:82),W-2*M,C?40:34,C?54:48);row(b+(C?66:76)-y,'architecture')}

  // agents
  {rule(y);const e=intro('agents',[[t('fresh'),muted]]),p=t('phases');
    if(C){const top=e+70,lh=92;x.strokeStyle='rgba(247,246,240,.35)';x.lineWidth=2;x.beginPath();x.moveTo(M+12,top+lh/2);x.lineTo(M+12,top+lh*5.5);x.stroke();p.forEach((n,i)=>{const cy=top+lh*(i+.5);x.beginPath();x.arc(M+12,cy,11,0,7);x.fillStyle=i?'#08090a':RED;x.fill();x.strokeStyle=i?BONE:RED;x.lineWidth=2.5;x.stroke();text(x,n,M+56,cy+15,44,{w:400})});row(top+lh*6+46-y,'agents')}
    else{const cy=e+130,w=(W-2*M)/6;x.strokeStyle='rgba(247,246,240,.35)';x.lineWidth=2;x.beginPath();x.moveTo(M+12,cy);x.lineTo(M+5*w+12,cy);x.stroke();p.forEach((n,i)=>{const cx=M+12+i*w;x.beginPath();x.arc(cx,cy,12,0,7);x.fillStyle=i?'#08090a':RED;x.fill();x.strokeStyle=i?BONE:RED;x.lineWidth=2.5;x.stroke();para(x,[[n,{}]],M+i*w,cy+66,w-24,31,40)});row(cy+176-y,'agents')}}

  // models
  {rule(y);const e=intro('models',[[t('chain'),muted]]);const size=C?46:50,lh=C?72:76;const b=para(x,PROVIDERS.map((n,i)=>[n.replace(/ /g,'\u00a0')+(i<PROVIDERS.length-1?',':''),i%2?{col:MUTE}:{}]),M,e+(C?100:116),W-2*M,size,lh);row(b+(C?66:84)-y,'models')}

  // desktop
  {rule(y);const e=intro('desktop',[[t('soon'),muted]]),cy=e+(C?76:64);cta(t('wait'),C?M:980,cy,C?42:36);const sw=W-2*M,sx=C?300:0,[p,z]=canvas(sw,C?560:760),i=await img('source/decepticon-workspace.webp'),k=C?.78:sw/i.width;
    z.imageSmoothingQuality='high';z.beginPath();z.roundRect(0,0,sw,p.height+40,18);z.clip();z.drawImage(i,C?-150:0,0,i.width*k,i.height*k);const d=z.getImageData(0,0,p.width,p.height),a=d.data;for(let j=0;j<a.length;j+=4){const v=a[j]*.35+a[j+1]*.45+a[j+2]*.2,o=Math.max(0,v-14)*.92;a[j]=o;a[j+1]=o;a[j+2]=o}z.putImageData(d,0,0);
    z.strokeStyle='rgba(247,246,240,.22)';z.lineWidth=3;z.beginPath();z.roundRect(1,1,sw-2,p.height+40,18);z.stroke();const g=z.createLinearGradient(0,p.height*.45,0,p.height);g.addColorStop(0,'#000');g.addColorStop(1,'transparent');z.globalCompositeOperation='destination-in';z.fillStyle=g;z.fillRect(0,0,sw,p.height);
    const top=cy+(C?70:90);glow(W/2,top+300,C?600:1000,.8);x.drawImage(p,M,top);let b=top+p.height+(C?0:10);
    if(C)b=para(x,[[t('shot').toLocaleLowerCase(['en','ko','tr'][L]).replace(/(^|\. )\p{L}/gu,m=>m.toLocaleUpperCase(['en','ko','tr'][L])).replace(/oss/g,'OSS'),muted]],M,b+20,W-2*M,34,46);else label(t('shot'),M,b,26,MUTE);row(b+(C?60:70)-y,'desktop')}

  // roadmap
  {rule(y);const e=intro('road',[[t('order'),muted]]),st=t('steps');
    if(C){let top=e+56;st.forEach(([a,b],i)=>{rule(top,M,W-M);text(x,String(i+1),M,top+68,38,{w:400,fam:MONO,col:RED});const q=para(x,[[a,{}]],M+64,top+68,W-2*M-64,44,54);text(x,b,M+64,q+52,36,{w:400,col:MUTE});top=q+90});row(top+20-y,'roadmap')}
    else{const top=e+90,w=(W-2*M)/5;st.forEach(([a,b],i)=>{const l=M+i*w;rule(top,l,l+w-32);text(x,String(i+1),l,top+58,30,{w:400,fam:MONO,col:RED});const q=para(x,[[a,{w:500}]],l,top+120,w-40,36,44);text(x,b,l,top+218,30,{w:400,col:i<2?SUB:MUTE})});row(top+290-y,'roadmap')}}

  // ways in
  {const w=W/3,h=C?230:270;rule(y);t('foot').forEach(([a,b],i)=>{if(i)post(i*w,y,h);const m=i*w+(C?(i?24:M):(i?50:M));
      if(C)para(x,[[a,{w:500}]],m,y+84,w-(i?40:60),40,50);else{text(x,a,m-2,y+108,46,{ls:-.035});para(x,[[b,muted]],m,y+164,w-(i==1?90:130),32,46)}});row(h,'contribute','report','community')}
  {rule(y);const e=para(x,[[t('legal'),{}]],M,y+(C?80:74),C?W-2*M:W-2*M-300,C?38:34,C?52:48);if(C){text(x,'Apache-2.0',M,e+62,36,{w:400,col:MUTE});row(e+110-y,'legal')}else{text(x,'Apache-2.0',W-M-width('Apache-2.0',34),y+74,34,{w:400,col:MUTE});row(e+52-y,'legal')}}
  return s.export('decepticon',['','-ko','-tr'][L]+(C?'-compact':''))}
