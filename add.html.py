<!DOCTYPE html>
<html lang="de" data-theme="dark">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>NC.OS · PY-Batches + Kompetenz + Schachwertung</title>
<style>
:root{color-scheme:dark;--bg:#070f16;--card:#0d1822;--fg:#e6edf7;--muted:#8aa0b4;--ok:#4ade80;--bad:#f87171;--warn:#f59e0b;--line:#1f3444;--accent:#c9ff2e}
:root[data-theme="light"]{color-scheme:light;--bg:#f4f7fa;--card:#fff;--fg:#10202e;--muted:#5b6f80;--ok:#15803d;--bad:#b91c1c;--warn:#b45309;--line:#cfd9e2;--accent:#4d7c0f}
*{box-sizing:border-box}
body{margin:0;padding:16px;background:var(--bg);color:var(--fg);font-family:Consolas,monospace}
.wrap{max-width:900px;margin:0 auto}
h1{font-size:16px;letter-spacing:2px;margin:0 0 4px}
h2{font-size:13px;letter-spacing:2px;color:var(--muted);margin:0 0 10px}
h3{font-size:14px;margin:0 0 8px}
.sub,.muted{color:var(--muted)}
.sub{margin:0 0 12px;font-size:13px}
.card{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px;margin-bottom:12px}
.controls,.toolbar,.filters,.addform,.chess-form{display:flex;gap:8px;flex-wrap:wrap;align-items:center}
button{min-height:40px;padding:8px 16px;border:1px solid var(--ok);border-radius:6px;background:var(--card);color:var(--ok);font:inherit;cursor:pointer}
button:hover:not(:disabled){background:var(--ok);color:var(--bg)}
button:disabled{opacity:.4;cursor:not-allowed}
button:focus-visible,input:focus-visible,select:focus-visible{outline:2px solid var(--warn);outline-offset:3px}
button.chip{border-color:var(--line);color:var(--muted)}
button.chip[aria-pressed="true"]{border-color:var(--accent);color:var(--accent)}
input,select{padding:10px 12px;border:1px solid var(--line);border-radius:8px;background:var(--bg);color:var(--fg);font:inherit}
.stats{display:grid;grid-template-columns:repeat(5,1fr);gap:8px}
.stat{border:1px solid var(--line);border-radius:8px;padding:10px;text-align:center}
.stat b{display:block;font-size:24px}
.grid{display:grid;grid-template-columns:repeat(7,1fr);gap:6px;margin-top:10px}
.cell{border:1px solid var(--line);border-radius:6px;padding:8px 2px;text-align:center;font-size:12px}
.cell.daneben{cursor:pointer;background:var(--bad);color:var(--bg);border-color:var(--bad)}
.cell.treffer{background:var(--ok);color:var(--bg);border-color:var(--ok)}
.cell.korrigiert{background:var(--warn);color:var(--bg);border-color:var(--warn)}
.cell.offen{color:var(--muted)}
#output{min-height:90px;max-height:220px;overflow:auto;white-space:pre-wrap;font-size:13px}
ul{margin:6px 0 0;padding-left:20px}
li.fixed{color:var(--warn)} li.err{color:var(--bad)}
.row{display:flex;justify-content:space-between;border-bottom:1px solid var(--line);padding:5px 0}
.ok{color:var(--ok)} .bad{color:var(--bad)}
.toolbar{justify-content:space-between;margin-bottom:10px}
.filters{gap:6px}
.search{width:min(100%,260px)}
.kgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}
.kcard{border:1px solid var(--line);border-radius:10px;padding:12px;background:var(--bg)}
.kcard .top{display:flex;justify-content:space-between;align-items:center;gap:8px}
.kcard h3{margin:10px 0 4px;font-size:14px}
.kcard p{margin:3px 0;color:var(--muted);font-size:12px}
.rank{color:var(--accent);font-weight:700;font-size:12px}
.bar{height:7px;background:var(--line);border-radius:99px;overflow:hidden;margin-top:8px}
.bar i{display:block;height:100%;background:var(--accent);border-radius:99px}
.add-name{flex:1;min-width:190px}
.empty{display:none;padding:20px;border:1px dashed var(--line);border-radius:10px;color:var(--muted);text-align:center}
.note{font-size:12px;line-height:1.55}
fieldset{border:1px solid var(--line);border-radius:8px;padding:10px}
legend{color:var(--muted);font-size:12px}
.chess-form label{display:flex;flex-direction:column;gap:4px;color:var(--muted);font-size:12px}
.chess-stats{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
.chess-stat{border:1px solid var(--line);border-radius:8px;padding:10px;text-align:center}
.chess-stat b{display:block;font-size:20px;color:var(--accent)}
@media(max-width:560px){
 .controls{flex-direction:column;align-items:stretch}
 .controls button{width:100%;min-height:48px}
 .stats{grid-template-columns:repeat(2,1fr)}
 .kgrid{grid-template-columns:1fr}
 .grid{grid-template-columns:repeat(4,1fr)}
 .chess-stats{grid-template-columns:1fr}
}
</style>
</head>
<body>
<div class="wrap">
<header>
  <h1>NC.OS · PY-BATCHES + KOMPETENZ</h1>
  <p class="sub">3 × 7 = 21 PY · XP/RANG transparent · Schachwertung unabhängig von PY-XP</p>
</header>

<section class="card">
  <div class="controls">
    <button id="boot" data-testid="boot-btn" type="button">BOOT</button>
    <button id="halt" data-testid="halt-btn" type="button" disabled>HALT</button>
    <button id="theme" data-testid="theme-btn" type="button">THEME</button>
  </div>
</section>

<section class="card" aria-label="PY-Batch-Status">
  <div class="stats">
    <div class="stat"><span class="muted">TREFFER</span><b id="s-treffer">0</b></div>
    <div class="stat"><span class="muted">DANEBEN</span><b id="s-daneben">0</b></div>
    <div class="stat"><span class="muted">OFFEN</span><b id="s-offen">21</b></div>
    <div class="stat"><span class="muted">BATCH</span><b id="s-batch">–</b></div>
    <div class="stat"><span class="muted">RANG Σ</span><b id="s-rang">0</b></div>
  </div>
  <div class="grid" id="grid" aria-label="21 PY-Zellen"></div>
  <p class="muted note">DANEBEN-Zelle anklicken = TARGETEER: Korrektur und +1 XP für die Batch-Kategorie. Batch 3 bleibt offen, bis seine Treffer festgelegt sind.</p>
</section>

<section class="card">
  <h2>KOMPETENZEN · RANG WÄCHST MIT XP</h2>
  <div class="toolbar">
    <div class="filters" role="group" aria-label="Nach Kategorie filtern">
      <button class="chip" type="button" data-filter="Alle" aria-pressed="true">Alle</button>
      <button class="chip" type="button" data-filter="Technik" aria-pressed="false">Technik</button>
      <button class="chip" type="button" data-filter="Kreativ" aria-pressed="false">Kreativ</button>
      <button class="chip" type="button" data-filter="Zusammenarbeit" aria-pressed="false">Zusammenarbeit</button>
    </div>
    <input class="search" id="search" type="search" placeholder="Kompetenz suchen …" aria-label="Kompetenz suchen">
  </div>
  <p class="muted" id="summary" aria-live="polite"></p>
  <div class="kgrid" id="kgrid"></div>
  <p class="empty" id="empty">Keine passenden Kompetenzen gefunden.</p>
  <form class="addform" id="addform">
    <input class="add-name" id="add-name" maxlength="60" placeholder="Neue Kompetenz, z. B. Logik" required aria-label="Name der Kompetenz">
    <select id="add-cat" aria-label="Kategorie">
      <option>Technik</option><option>Kreativ</option><option>Zusammenarbeit</option>
    </select>
    <button type="submit">＋ Kompetenz erweitern</button>
  </form>
</section>

<section class="card">
  <h2>SCHACHWERTUNG · ELO · UNABHÄNGIG VON PY-XP</h2>
  <div class="chess-stats">
    <div class="chess-stat"><span class="muted">Deine Wertung</span><b id="elo-rating">1200</b></div>
    <div class="chess-stat"><span class="muted">Partien</span><b id="elo-games">0</b></div>
    <div class="chess-stat"><span class="muted">Änderung letzte Partie</span><b id="elo-change">0</b></div>
  </div>
  <form class="chess-form" id="chess-form" style="margin-top:12px">
    <label>Gegner-Wertung
      <input id="opponent-rating" type="number" min="100" max="3000" value="1200" required>
    </label>
    <label>Ergebnis
      <select id="game-result">
        <option value="1">Sieg</option>
        <option value="0.5">Remis</option>
        <option value="0">Niederlage</option>
      </select>
    </label>
    <label>K-Faktor
      <select id="k-factor">
        <option value="20">20</option>
        <option value="32">32</option>
        <option value="40">40</option>
      </select>
    </label>
    <button type="submit">Partie werten</button>
  </form>
  <p class="muted note">E = 1 / (1 + 10<sup>(Gegner − eigene Wertung)/400</sup>); neue Wertung = alte Wertung + K × (Ergebnis − E). Diese vereinfachte Einzelpartien-Rechnung ist ein Trainingsmodell, keine offizielle Verbandswertung.</p>
</section>

<section class="card"><div id="output" role="status" aria-live="polite">System bereit. BOOT drücken.</div></section>
<section class="card"><b>Fehlerliste</b><ul id="errs"><li class="muted">Noch keine.</li></ul></section>
<section class="card">
  <b>729-Testkarte</b>
  <span class="muted"> (Verdichtung 729 → 81 → 9 → 3 → 1)</span>
  <div id="t729"></div>
</section>
</div>

<script>
"use strict";
const $ = id => document.getElementById(id);
const FAST = new URLSearchParams(location.search).get("fast") === "1";
const DELAY = FAST ? 5 : 350;
const XP_PER_RANK = 4, MAX_RANK = 5;
const BATCHES = [
  {n:1,cat:"Technik",hits:[2,4,5,7]},
  {n:2,cat:"Kreativ",hits:[10,11,13,14]},
  {n:3,cat:"Zusammenarbeit",hits:null}
];
const BATCH_OF = {};
BATCHES.forEach(batch => {
  for(let i=1;i<=7;i++) BATCH_OF[(batch.n-1)*7+i]=batch;
});
const py = Array(21).fill("offen");
const cats = {Technik:{xp:0},Kreativ:{xp:0},Zusammenarbeit:{xp:0}};
const rankOf = cat => Math.min(MAX_RANK,Math.floor(cats[cat].xp/XP_PER_RANK));
const rankSum = () => Object.keys(cats).reduce((sum,cat)=>sum+rankOf(cat),0);

const competencies = [
  {name:"Webentwicklung",category:"Technik",level:"Fortgeschritten",icon:"⌘",description:"Responsive Oberflächen und moderne Web-Erlebnisse umsetzen."},
  {name:"Künstliche Intelligenz",category:"Technik",level:"Praxiswissen",icon:"✳",description:"KI-Werkzeuge sinnvoll in Arbeitsabläufe integrieren."},
  {name:"Datenanalyse",category:"Technik",level:"Mittelstufe",icon:"⌁",description:"Daten strukturieren, Muster erkennen und Ergebnisse vermitteln."},
  {name:"Visuelles Design",category:"Kreativ",level:"Fortgeschritten",icon:"◈",description:"Klare visuelle Systeme und konsistente Benutzeroberflächen gestalten."},
  {name:"Konzeption",category:"Kreativ",level:"Fortgeschritten",icon:"✎",description:"Ideen in verständliche Konzepte und umsetzbare Schritte verwandeln."},
  {name:"Kommunikation",category:"Zusammenarbeit",level:"Stark",icon:"↗",description:"Komplexe Themen verständlich und zielgruppengerecht erklären."},
  {name:"Teamarbeit",category:"Zusammenarbeit",level:"Stark",icon:"◎",description:"Gemeinsam an Lösungen arbeiten und Wissen teilen."},
  {name:"Projektplanung",category:"Zusammenarbeit",level:"Praxiswissen",icon:"◷",description:"Aufgaben priorisieren, strukturieren und verlässlich koordinieren."},
  {name:"Problemlösung",category:"Technik",level:"Stark",icon:"⌕",description:"Ursachen erkennen und pragmatische Lösungen entwickeln."}
];

let timer=null, running=false, runId=0, activeCategory="Alle";
let elo={rating:1200,games:0,lastChange:0};
const esc=s=>String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;").replace(/'/g,"&#39;");

function log(text){
  const out=$("output");
  if(out.dataset.fresh==="1"){out.textContent="";out.dataset.fresh="0";}
  out.textContent+=text+"\n";
  out.scrollTop=out.scrollHeight;
}
function gainXP(cat,amount,why){
  if(!cats[cat]||amount<=0)return;
  const before=rankOf(cat);
  cats[cat].xp=Math.min(MAX_RANK*XP_PER_RANK,cats[cat].xp+amount);
  const after=rankOf(cat);
  log("RANG "+cat+": +"+amount+" XP ("+why+") → "+cats[cat].xp+" XP · RANG "+after+"/"+MAX_RANK);
  if(after>before)log("★ "+cat+" steigt auf RANG "+after+"!");
  renderK();
}
function render(){
  const count=status=>py.filter(x=>x===status).length;
  $("s-treffer").textContent=count("treffer")+count("korrigiert");
  $("s-daneben").textContent=count("daneben");
  $("s-offen").textContent=count("offen");
  $("s-rang").textContent=rankSum();
  $("grid").innerHTML=py.map((status,i)=>{
    const clickable=status==="daneben";
    return '<button type="button" class="cell '+status+'" data-py="'+(i+1)+'"'+
      (clickable?' aria-label="PY '+(i+1)+' daneben; anklicken zum Korrigieren"':' disabled aria-label="PY '+(i+1)+' '+status+'"')+
      '>PY '+(i+1)+'</button>';
  }).join("");
  const errors=py.map((status,i)=>{
    if(status==="daneben")return '<li class="err">PY '+(i+1)+' — DANEBEN</li>';
    if(status==="korrigiert")return '<li class="fixed">PY '+(i+1)+' — KORRIGIERT → TREFFER</li>';
    return "";
  }).join("");
  $("errs").innerHTML=errors||'<li class="muted">Noch keine.</li>';
  renderK();
}
function renderK(){
  const query=$("search").value.trim().toLocaleLowerCase("de");
  const visible=competencies.filter(item=>
    (activeCategory==="Alle"||item.category===activeCategory)&&
    (item.name+" "+item.category+" "+item.description).toLocaleLowerCase("de").includes(query)
  );
  $("kgrid").innerHTML=visible.map(item=>{
    const xp=cats[item.category].xp;
    const rank=rankOf(item.category);
    const progress=rank>=MAX_RANK?100:(xp%XP_PER_RANK)/XP_PER_RANK*100;
    const progressText=rank>=MAX_RANK?"Maximalrang erreicht":(xp%XP_PER_RANK)+" / "+XP_PER_RANK+" XP bis zum nächsten Rang";
    return '<article class="kcard"><div class="top"><span aria-hidden="true">'+esc(item.icon)+'</span>'+
      '<span class="rank">RANG '+rank+'/'+MAX_RANK+'</span></div><h3>'+esc(item.name)+'</h3>'+
      '<p>'+esc(item.description)+'</p><p>'+esc(item.category)+' · '+esc(item.level)+' · '+xp+' XP</p>'+
      '<p>'+progressText+'</p><div class="bar" role="progressbar" aria-label="Fortschritt '+esc(item.name)+
      '" aria-valuemin="0" aria-valuemax="100" aria-valuenow="'+progress+'"><i style="width:'+progress+'%"></i></div></article>';
  }).join("");
  $("summary").textContent=visible.length+(visible.length===1?" Kompetenz":" Kompetenzen")+
    " angezeigt · RANG Σ "+rankSum()+" · Technik "+rankOf("Technik")+
    " / Kreativ "+rankOf("Kreativ")+" / Zusammenarbeit "+rankOf("Zusammenarbeit");
  $("empty").style.display=visible.length?"none":"block";
}
function setRunning(value){
  running=value;$("boot").disabled=value;$("halt").disabled=!value;
}
function finish(){
  clearTimeout(timer);timer=null;setRunning(false);
}
function boot(){
  clearTimeout(timer);runId++;
  const thisRun=runId;
  py.fill("offen");
  Object.keys(cats).forEach(cat=>cats[cat].xp=0);
  $("output").dataset.fresh="1";
  $("s-batch").textContent="–";
  render();setRunning(true);

  const steps=[];
  BATCHES.forEach(batch=>{
    steps.push(()=>{
      $("s-batch").textContent=batch.n;
      log("BATCH "+batch.n+" — 7 PY · "+batch.cat);
    });
    for(let offset=1;offset<=7;offset++){
      const index=(batch.n-1)*7+offset;
      steps.push(()=>{
        if(batch.hits===null){
          log("PY "+index+": OFFEN · Batch 3 wartet auf Trefferdefinition");
          return;
        }
        const hit=batch.hits.includes(index);
        py[index-1]=hit?"treffer":"daneben";
        log("PY "+index+": "+(hit?"TREFFER":"DANEBEN"));
        if(hit)gainXP(batch.cat,1,"PY "+index+" Treffer");
        render();
      });
    }
  });
  steps.push(()=>{ $("s-batch").textContent="3 · OFFEN";log("Batch 3 bleibt offen: Treffer noch nicht festgelegt."); });
  steps.push(()=>{log("21 PY · Batch 3 offen · HALT = ZIEL");finish();});

  let i=0;
  (function next(){
    if(!running||thisRun!==runId)return;
    if(i>=steps.length){finish();return;}
    steps[i++]();
    if(running&&thisRun===runId)timer=setTimeout(next,DELAY);
  })();
}
function halt(){
  if(!running)return;
  clearTimeout(timer);timer=null;runId++;setRunning(false);
  log("HALT. Stand eingefroren.");
}

$("grid").addEventListener("click",event=>{
  const cell=event.target.closest("[data-py]");
  if(!cell)return;
  const index=Number(cell.dataset.py);
  if(py[index-1]!=="daneben")return;
  py[index-1]="korrigiert";
  const batch=BATCH_OF[index];
  gainXP(batch.cat,1,"PY "+index+" per Klick korrigiert");
  log("TARGETEER · PY "+index+" korrigiert");
  render();
});
$("boot").addEventListener("click",boot);
$("halt").addEventListener("click",halt);
document.querySelectorAll("[data-filter]").forEach(button=>button.addEventListener("click",()=>{
  activeCategory=button.dataset.filter;
  document.querySelectorAll("[data-filter]").forEach(item=>item.setAttribute("aria-pressed",String(item===button)));
  renderK();
}));
$("search").addEventListener("input",renderK);
$("addform").addEventListener("submit",event=>{
  event.preventDefault();
  const name=$("add-name").value.trim(), category=$("add-cat").value;
  if(!name)return;
  if(competencies.some(item=>item.name.toLocaleLowerCase("de")===name.toLocaleLowerCase("de"))){
    log("Kompetenz gibt es schon: "+name);return;
  }
  competencies.push({name,category,level:"Neu",icon:"✦",description:"Neu hinzugefügt — wächst mit den Treffern ihrer Kategorie."});
  $("add-name").value="";
  log("Kompetenz erweitert: "+name+" → "+category);
  renderK();
});

function renderElo(){
  $("elo-rating").textContent=String(elo.rating);
  $("elo-games").textContent=String(elo.games);
  $("elo-change").textContent=(elo.lastChange>0?"+":"")+elo.lastChange;
}
$("chess-form").addEventListener("submit",event=>{
  event.preventDefault();
  const opponent=Number($("opponent-rating").value);
  const result=Number($("game-result").value);
  const k=Number($("k-factor").value);
  if(!Number.isFinite(opponent)||opponent<100||opponent>3000)return;
  const expected=1/(1+10**((opponent-elo.rating)/400));
  const old=elo.rating;
  elo.rating=Math.round(old+k*(result-expected));
  elo.lastChange=elo.rating-old;
  elo.games++;
  renderElo();
  const label=result===1?"Sieg":result===0.5?"Remis":"Niederlage";
  log("SCHACH · "+label+" gegen "+opponent+" · E="+expected.toFixed(3)+
      " · K="+k+" · Elo "+old+" → "+elo.rating+" ("+
      (elo.lastChange>0?"+":"")+elo.lastChange+"). PY-XP unverändert.");
});

const root=document.documentElement;
try{
  const saved=localStorage.getItem("ncos-theme");
  if(saved==="dark"||saved==="light")root.dataset.theme=saved;
  else if(window.matchMedia("(prefers-color-scheme: light)").matches)root.dataset.theme="light";
}catch{}
$("theme").addEventListener("click",()=>{
  const next=root.dataset.theme==="dark"?"light":"dark";
  root.dataset.theme=next;
  try{localStorage.setItem("ncos-theme",next)}catch{}
});

const tests=[[729,9,81],[81,9,9],[9,3,3],[3,3,1]];
$("t729").innerHTML=tests.map(([a,b,c])=>{
  const valid=a/b===c;
  return '<div class="row"><span>'+a+' ÷ '+b+' = '+c+'</span><span class="'+(valid?"ok":"bad")+'">'+(valid?"✓":"✗")+'</span></div>';
}).join("")+'<div class="row"><span>7 + 7 + 7 = 21</span><span class="ok">✓</span></div>';

render();renderElo();
</script>
</body>
</html>
