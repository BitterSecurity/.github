// The READMEs of AutoBot, Quantum Agent, portage and Vigilo, drawn with the layouts in kit.js.
// Keep facts here stable: versions and anything else that changes between releases belong in the README text.

// AutoBot: a guarded core
function sentinel(x,cx,cy,S,lw){const turn=[-.78,.5,.32],circle=a=>t=>rot([a*Math.cos(t),a*Math.sin(t),0],...turn);
  tubes(x,[{f:circle(1.52),R:.42,NU:180,NV:28,red:u=>u>.36&&u<.41},{f:circle(.88),R:.13,NU:120,NV:14,red:()=>false},
    {f:t=>rot([0,0,(t/Math.PI-1)*.46],...turn),R:t=>.46*Math.sqrt(Math.max(0,1-(t/Math.PI-1)**2)),NU:44,NV:40,red:()=>true}],cx,cy,S,lw)}
// Quantum Agent: a closed, twisted band with one red edge
function ribbon(x,cx,cy,S,lw){const NU=168,NV=14,q=[],P=(i,j)=>{const u=i/NU*2*Math.PI,a=2*u+.5,w=(j/NV*2-1)*.6,r=1.42+.1*Math.cos(3*u)+w*Math.cos(a);return rot([r*Math.cos(u),r*Math.sin(u),w*Math.sin(a)+.2*Math.sin(2*u)],-.42,.36,.2)};
  for(let i=0;i<NU;i++)for(let j=0;j<NV;j++){const v=[P(i,j),P(i+1,j),P(i+1,j+1),P(i,j+1)];q.push({v,i,j,z:v.reduce((a,p)=>a+p[2],0)/4,r:j>=NV-2})}
  q.sort((a,b)=>a.z-b.z);const X=p=>[cx+p[0]*S,cy-p[1]*S];
  for(const {v,i,j,z,r} of q){const p=v.map(X),d=Math.max(0,Math.min(1,(z+1)/2));x.beginPath();p.forEach((e,k)=>k?x.lineTo(...e):x.moveTo(...e));x.closePath();
    x.fillStyle=r?'rgb('+(70+80*d|0)+','+(16+8*d|0)+','+(20+8*d|0)+')':'rgb('+(13+12*d|0)+','+(14+12*d|0)+','+(15+12*d|0)+')';x.fill();x.strokeStyle=x.fillStyle;x.lineWidth=.8;x.stroke();
    if(r||i%2==0){x.beginPath();x.moveTo(...p[0]);x.lineTo(...p[3]);x.strokeStyle=r?'rgba(255,82,80,'+(.35+.55*d)+')':'rgba(247,246,240,'+(.22+.62*d)+')';x.lineWidth=lw;x.stroke()}
    if(j==0||j==NV/2){x.beginPath();x.moveTo(...p[0]);x.lineTo(...p[1]);x.strokeStyle='rgba(247,246,240,'+(j?.12+.16*d:.3+.5*d)+')';x.lineWidth=lw*.8;x.stroke()}}}

// name lines, tagline and drawing
function opening(s,k,C,label,name,tagline,lead,draw){const {x}=s,{W,M,muted}=k,two=name.length>1;
  if(C){s.glow(450,450,640);draw(x,450,450,1);s.tag(label,M,92,40);name.forEach((n,i)=>text(x,n,M-7,(two?930:990)+i*136,two?144:164,{ls:-.05}));const y=two?1160:1084;heading(x,tagline,M-2,y,64);const e=para(x,[[lead,muted]],M,y+84,W-2*M,44,60);s.row(e+70,'hero')}
  else{s.glow(1345,450,900);draw(x,1345,452,1.13);s.tag(label,M,162,36);name.forEach((n,i)=>text(x,n,M-9,(two?400:470)+i*146,two?160:172,{ls:-.05}));const y=two?640:572;heading(x,tagline,M-2,y,58);para(x,[[lead,muted]],M,y+92,700,38,56);s.row(900,'hero')}}

// Quantum Agent's model and tools loop
function agentLoop(s,k,C,title,note,name){const {x}=s,{W,M,muted,intro}=k,y=s.y;s.rule(y);const e=intro(title,[[note,muted]]);
  const box=(cx,cy,w,h,str,sub,red)=>{x.beginPath();x.roundRect(cx-w/2,cy-h/2,w,h,16);x.fillStyle=red?'#1c0f10':'#101214';x.fill();x.strokeStyle=red?RED:'rgba(247,246,240,.35)';x.lineWidth=2.5;x.stroke();const f=C?42:40;x.font='500 '+f+'px '+SANS;const m=x.measureText(str).width;text(x,str,cx-m/2,cy-4,f);x.font='400 '+(C?34:28)+'px '+SANS;const m2=x.measureText(sub).width;text(x,sub,cx-m2/2,cy+40,C?34:28,{w:400,col:MUTE})};
  const line=(pts,red)=>{x.strokeStyle=x.fillStyle=red?RED:'rgba(247,246,240,.6)';x.lineWidth=2.5;x.beginPath();pts.forEach((p,i)=>i?x.lineTo(...p):x.moveTo(...p));x.stroke();const [a,b]=pts.slice(-2),t=Math.atan2(b[1]-a[1],b[0]-a[0]);x.beginPath();x.moveTo(...b);for(const d of [.42,-.42])x.lineTo(b[0]-18*Math.cos(t+d),b[1]-18*Math.sin(t+d));x.closePath();x.fill()};
  const note2=(str,px,py)=>text(x,str,px,py,C?34:28,{w:400,col:SUB});
  if(C){const t=e+90;s.glow(450,t+260,520,.8);box(450,t+60,360,120,'Your input','a message',0);line([[450,t+120],[450,t+226]]);box(450,t+300,420,144,'agent','calls the model',1);
    line([[340,t+372],[340,t+516]],1);line([[250,t+516],[250,t+372]]);line([[640,t+372],[640,t+516]]);box(250,t+590,400,144,'tools','run in Rust',0);box(680,t+590,350,144,'Answer','back to you',0);s.row(t+740-y,name)}
  else{const c=e+250;s.glow(860,c,620,.8);box(290,c,390,140,'Your input','a message',0);line([[485,c],[655,c]]);box(850,c,380,160,'agent','calls the model',1);
    line([[1040,c-50],[1330,c-100]],1);line([[1330,c-60],[1040,c-10]]);line([[1040,c+45],[1330,c+110]]);box(1517,c-100,370,140,'tools','run in Rust',0);box(1517,c+110,370,140,'Answer','back to you',0);s.row(c+270-y,name)}}

const DISCORD='Discord';
const PROJECTS={
  autobot:(s,k,C)=>{
    opening(s,k,C,LABEL.autobot,['AutoBot'],'Blue team *defense*','An autonomous defense agent, designed as the counterpart to Decepticon.',(x,cx,cy,z)=>sentinel(x,cx,cy,170*z,2.1));
    k.nav(['Design','Changes','Decepticon','Cybertron',DISCORD],['nav-design','nav-changes','nav-decepticon','nav-cybertron','nav-discord']);
    k.statement('Detect. Defend. Respond. Evolve.','AutoBot is pre-release.','This repository holds Python sensor and investigation prototypes and separate Rust units for matching rules and triage. It is not a supported product, and no release date is announced.',null,'about');
    k.cells('What you can *try*',[['Rule matching','A read-only Rust crate checks structured events against your rules and rejects malformed ones.'],['Offline review','Groups rule matches from a local event database into a queue, without changing the database.'],['Event trends','Counts events over time by their source severity, in text, JSON or a script-free HTML page.'],['Read-only by design','A match is an observation, never a confirmed incident. The review tools run no response.']],[layers,windows('review'),bars,boxes],'today',['rules','review','trends','boundaries']);
    k.terminals('Review *offline*','Run from rust/autobot-local-rule-view with an existing event database and a rules file.',[['Review queue',[['$','cargo run --locked --bin autobot-local-review -- \\'],['','  --db /private/autobot/events.sqlite3 \\'],['','  --rules /absolute/path/rules.jsonl \\'],['','  --limit 20 --format text']],[['$','cargo run --locked \\'],['','  --bin autobot-local-review -- \\'],['','  --db /path/events.sqlite3 \\'],['','  --rules /path/rules.jsonl \\'],['','  --limit 20 --format text']]]],'start');
    k.words('What is *planned*','None of this has shipped yet, and it may change.',['Threat intelligence','Threat hunting','Investigation','Detection engineering','Incident response','Automation'],'planned');
    k.foot([['Decepticon','The red team agent AutoBot is designed to answer'],['Contribute','Pick an issue and open a pull request'],['Report a vulnerability','Privately, through the security policy']],['decepticon','contribute','report']);
    k.legal('Pre-release prototypes. Not a supported product.','Apache-2.0','legal')},
  'quantum-agent':(s,k,C)=>{
    opening(s,k,C,LABEL['quantum-agent'],['Quantum','Agent'],'Stateful agents in *Rust*','Graphs, checkpoints, interrupts, streaming and long-term stores.',(x,cx,cy,z)=>ribbon(x,cx,cy,163*z,2));
    k.nav(['Runtime','CLI','Examples','Changes',DISCORD],['nav-architecture','nav-cli','nav-examples','nav-changes','nav-discord']);
    k.statement('Pause it. Look back. Pick it up again.','The graph keeps its state between runs.','Give it a checkpointer and a thread ID, then inspect its history or continue from an earlier checkpoint. Inspired by LangGraph, written in Rust.',null,'about');
    agentLoop(s,k,C,'The agent *loop*','The model calls tools and reads the results until it has an answer.','loop');
    k.cells('What you *get*',[['Saved state','Keep each thread in memory, SQLite or PostgreSQL, and replay it from any checkpoint.'],['Human approval','A node can stop and ask. Resume the same thread once you have the answer.'],['Live streaming','Receive updates, custom events, model tokens and full state while the graph runs.'],['Web and desktop apps','The API server streams registered graphs to AG-UI clients over server-sent events.']],[layers,loop,bars,windows('ag-ui')],'features',['state','approval','streaming','agui']);
    k.terminals('Run it *offline*','Both examples run from a clone of this repository, without a model key.',[['Your first graph',[['$','cargo run -p quantum-agent-examples \\'],['','  --bin quickstart'],['','It is sunny in Seoul.']]],['A server for web apps',[['$','cargo run -p quantum-agent-api \\'],['','  --example agui_server']]]],'start');
    k.words('Take what you *need*','Each part is its own crate. Rust 1.100 or newer.',['runtime','language models','agent harness','SQLite','PostgreSQL','API server','SDK','CLI'],'crates');
    k.foot([['Contribute','Read the guide and the local test steps'],['Report a vulnerability','Privately, through the security policy'],['Examples','Small graphs that all run offline']],['contribute','report','examples']);
    k.legal('The API crate also contains Apache-2.0 and Elastic-2.0 files. Read its notice before hosting it.','MIT','legal')},
  portage:(s,k,C)=>{
    opening(s,k,C,LABEL.portage,['portage'],'Carry a session *across*','Move an AI coding session from one tool to another, and resume it there.',(x,cx,cy,z)=>carry(x,cx,cy,196*z,2.1));
    k.nav(['Install','Releases','Design','Skill',DISCORD],['nav-install','nav-releases','nav-design','nav-skill','nav-discord']);
    k.statement('Hit a limit in one tool? Continue in another.','portage finds the session, converts it and writes it into the other tool.','The name is the act of carrying a canoe overland between two rivers. One static binary, no API keys, and nothing leaves your machine.',null,'about');
    k.terminals('Two *commands*','Describe the session in your own words. You do not need its path.',[['Codex to Claude Code',[['$','portage find --from codex "login page password encryption"'],['$','portage convert --from codex --to claude-code \\'],['','  --match "login encryption" --cwd "$PWD"'],['$','claude --resume <id>']],[['$','portage find --from codex \\'],['','  "login page encryption"'],['$','portage convert \\'],['','  --from codex --to claude-code \\'],['','  --match "login encryption" \\'],['','  --cwd "$PWD"'],['$','claude --resume <id>']]]],'start');
    k.table('Where it *works*','Tool formats are private and can change. Check a real resume with your version.',[['Claude Code','Resume verified on a real install',1,1],['Codex CLI','Reading verified on real sessions',1,1],['opencode','Read and resume verified on a live store',1,1],['Qwen Code','Tested with synthetic sessions',1,1],['Kimi Code','Tested with synthetic sessions',1,1],['Copilot CLI','Reader not verified yet',1,0],['OMP','Tested with synthetic sessions',1,0]],['FROM','TO'],'tools');
    k.cells('More than a *copy*',[['A short handoff','By default the next agent gets the task, files touched, commands run and recent turns.'],['Or the full replay','Carry every message one to one, for archives and debugging.'],['Workspace included','The branch, uncommitted files and recent commits travel with the session.'],['Losses are reported','Anything that cannot be carried over is listed, not silently dropped.']],[chain,layers,boxes,windows('notes')],'how',['handoff','replay','workspace','losses']);
    k.foot([['Contribute','Adding a tool takes a reader and a writer'],['Report a vulnerability','Privately, through the security policy'],['Releases','Downloads come with build provenance']],['contribute','report','releases']);
    k.legal('Sessions can contain secrets. Handle converted files and backups with care.','MIT or Apache-2.0','legal')},
  vigilo:async(s,k,C)=>{
    opening(s,k,C,LABEL.vigilo,['Vigilo'],'I watch, I *guard*','An auditing agent for Web3 smart contracts.',(x,cx,cy,z)=>planes(x,cx,cy,308*z,{cells:20,lw:1.8,gap:.33}));
    k.nav(['Install','Finding','Usage','Benchmark',DISCORD],['nav-install','nav-finding','nav-usage','nav-benchmark','nav-discord']);
    k.statement('Find the vulnerability before the attacker does.','A legion for your contracts.','Vigilo runs inside OpenCode or Claude Code. It sends specialist agents over a codebase in parallel and backs its findings with proofs of concept.',null,'about');
    k.table('The *legion*','Organized like the command structure of the Roman army.',[['Vigilo','Runs the audit from start to finish'],['Quaestor','Interviews you and plans the scope'],['Explorator','Maps the code, its structure and flows'],['Speculator','Reads the docs for design and invariants'],['Centuriones','Eight specialists, chosen by protocol type']],null,'legion');
    k.steps('One *audit*','Start it with /audit in your project.',['Scope','Recon','Deep analysis','Proof of concept','Report'],'audit');
    await k.picture('From a live *contest*','A High severity rounding bug, reported on Cantina and closed as a duplicate of a confirmed finding.','Read the report','source/vigilo-finding.webp',{zoom:.86,shift:34,tall:[620,470],invert:true},['CANTINA FINDING #690, JANUARY 2026','Cantina finding #690, January 2026'],'finding');
    k.words('What it looks *for*','In Solidity, Vyper, Cairo and Rust.',['Reentrancy','Oracles','Access control','Flash loans','Logic','DeFi','Tokens','Cross-chain'],'classes');
    k.terminals('Run from *source*','Source only for now. It is not a supported product.',[['Claude Code',[['$','git clone https://github.com/BitterSecurity/Vigilo'],['$','claude --plugin-dir Vigilo/packages/claude'],['>','/audit']],[['$','git clone \\'],['','  https://github.com/BitterSecurity/Vigilo'],['$','claude \\'],['','  --plugin-dir Vigilo/packages/claude'],['>','/audit']]],['OpenCode 1.x',[['$','cd Vigilo/packages/opencode'],['$','bun install'],['$','bun run build']]]],'start');
    k.foot([['Contribute','Set up the plugin from source'],['Report a bug','Open an issue on GitHub'],['Commercial license','Needed for production use']],['contribute','report','license']);
    k.legal('Free for non-production use. Becomes Apache-2.0 on 21 January 2029.','BSL 1.1','legal')},
};
async function project(name,C){const s=sheet(C?900:1800,C?12000:9000,0),k=kit(s,C,0);await PROJECTS[name](s,k,C);return s.export(name,C?'-compact':'')}
