/* HKDSE ICT MC 練習平台：介面及數據處理
   數據儲存有兩種模式：
   - Apps Script 模式（經 Google Apps Script 網頁應用程式開啟）：學生以學校 Google 帳戶開啟，作答紀錄存於 Google 試算表。
   - 示範模式（直接開啟 index.html）：不用登入，作答紀錄只存於這個瀏覽器的 localStorage。
*/
(function(){
"use strict";
const QB=(window.QBANK||[]).slice();
const PREFIX="mcp-";
const $=s=>document.querySelector(s);
const $$=s=>[...document.querySelectorAll(s)];
const esc=s=>String(s==null?"":s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;");
const pref={get(k){try{return localStorage.getItem(PREFIX+k)}catch(e){return null}},set(k,v){try{localStorage.setItem(PREFIX+k,v)}catch(e){}},del(k){try{localStorage.removeItem(PREFIX+k)}catch(e){}}};
const SIZES=[14,15,16,18,20,22];let sizeIdx=SIZES.indexOf(+pref.get("size"));if(sizeIdx<0)sizeIdx=2;
const LETTERS=["A","B","C","D"];
const SEC_PER_Q=90; /* 卷一甲部：40 題 60 分鐘 → 每題 1.5 分鐘 */

/* ---------- 單元及課題 ---------- */
const UNITS={
  A:{zh:"必修 A　資訊處理",en:"Compulsory A · Information Processing",topics:{
    a:{zh:"A(a) 資訊處理簡介",en:"A(a) Introduction to information processing"},
    b:{zh:"A(b) 數據組織及數據控制",en:"A(b) Data organisation and data control"},
    c:{zh:"A(c) 數據表示",en:"A(c) Data representation"},
    d:{zh:"A(d) 數據操縱和分析",en:"A(d) Data manipulation and analysis"}}},
  B:{zh:"必修 B　電腦系統基礎",en:"Compulsory B · Computer System Fundamentals",topics:{
    a:{zh:"B(a) 基本機器組織",en:"B(a) Basic machine organisation"},
    b:{zh:"B(b) 系統軟件",en:"B(b) System software"}}},
  C:{zh:"必修 C　互聯網及其應用",en:"Compulsory C · The Internet and its Applications",topics:{
    a:{zh:"C(a) 建網及互聯網基本知識",en:"C(a) Networking and Internet basics"},
    b:{zh:"C(b) 互聯網服務及應用",en:"C(b) Internet services and applications"},
    c:{zh:"C(c) 初級網頁創作",en:"C(c) Elementary web authoring"},
    d:{zh:"C(d) 網上威脅及保安",en:"C(d) Threats and security on the Internet"}}},
  D:{zh:"必修 D　計算思維與程式編寫",en:"Compulsory D · Computational Thinking and Programming",topics:{
    a:{zh:"D(a) 問題建構和分析",en:"D(a) Problem formulation and analysis"},
    b:{zh:"D(b) 算法設計",en:"D(b) Algorithm design"},
    c:{zh:"D(c) 程式開發",en:"D(c) Program development"},
    d:{zh:"D(d) 程式測試及除錯",en:"D(d) Program testing and debugging"}}},
  E:{zh:"必修 E　資訊及通訊科技對社會的影響",en:"Compulsory E · Social Implications of ICT",topics:{
    a:{zh:"E(a) 科技創新",en:"E(a) Technological innovations"},
    b:{zh:"E(b) 健康及道德議題",en:"E(b) Health and ethical issues"},
    c:{zh:"E(c) 知識產權",en:"E(c) Intellectual property"}}}
};
const SETS={all3:[[1,2],[1,3],[2,3],[1,2,3]],pick2of3:[[1],[2],[1,3],[2,3]],"2of4":[[1,3],[1,4],[2,3],[2,4]]};
const setsOf=q=>q.sets||SETS[q.fmt];
function ansOf(q){if(!q.fmt)return q.ans;const t=q.truth.join();return setsOf(q).findIndex(s=>s.join()===t)}
QB.forEach(q=>{q._ans=ansOf(q);if(!(q._ans>=0&&q._ans<4))console.error("題目答案設定錯誤：",q.id)});
const QMAP=Object.fromEntries(QB.map(q=>[q.id,q]));

/* ---------- 數據儲存：示範模式 ---------- */
const LocalStore={
  mode:"demo",
  _all(){try{return JSON.parse(pref.get("attempts")||"[]")}catch(e){return[]}},
  async init(){return{uid:"demo",email:"demo@school.edu.hk",name:"Demo",teacher:true}},
  async signIn(){return this.init()},
  async signOut(){},
  async getProfile(){return{name:"示範學生",cls:"4A",no:"1"}},
  async addAttempts(u,list){const a=this._all();a.push(...list);pref.set("attempts",JSON.stringify(a))},
  async myAttempts(){return this._all()},
  async allAttempts(){return this._all()},
  async allUsers(){const p=await this.getProfile();return[{uid:"demo",email:"demo@school.edu.hk",...p}]},
  async saveBoard(u,d){pref.set("board",JSON.stringify({...JSON.parse(pref.get("board")||"{}"),...d}))},
  async getMyBoard(){return JSON.parse(pref.get("board")||"null")},
  stamp(){return Date.now()},
  async getAllBoard(){const d=JSON.parse(pref.get("board")||"null");return d?[{email:"demo@school.edu.hk",...d}]:[]},
  async getBoard(field){const d=JSON.parse(pref.get("board")||"null");return d&&d[field]?[{email:"demo@school.edu.hk",...d}]:[]}
};

/* ---------- 數據儲存：Apps Script 模式（伺服器端函數見 Code.gs） ---------- */
const gsr=(fn,...args)=>new Promise((res,rej)=>google.script.run.withSuccessHandler(res).withFailureHandler(rej)[fn](...args));
const GasStore={
  mode:"gas",
  async init(){const u=await gsr("apiWhoAmI");return u&&u.email?u:null},
  async signIn(){return this.init()},
  async signOut(){},
  getProfile(){return gsr("apiGetProfile")},
  addAttempts(u,list){return gsr("apiAddAttempts",list)},
  myAttempts(){return gsr("apiMyAttempts")},
  allAttempts(){return gsr("apiAllAttempts")},
  allUsers(){return gsr("apiAllUsers")}
};

/* ---------- 數據儲存：Firebase 模式（設定見 firebase-config.js，存取權限見 firestore.rules） ----------
   roster/{電郵}：學生名單（姓名、班別、學號），只有教師可寫入
   progress/{電郵}：該學生的全部作答紀錄（attempts 陣列），學生只可讀寫自己的文件 */
const FB=window.FIREBASE_SETUP||{};
const FB_DOMAIN=String(FB.schoolDomain||"").toLowerCase();
const FB_TEACHERS=(FB.teacherEmails||[]).map(e=>String(e).toLowerCase());
const FbStore={
  mode:"firebase",
  _wrap(u){
    if(!u)return null;
    const e=String(u.email||"").toLowerCase();
    if(!FB_DOMAIN||!e.endsWith("@"+FB_DOMAIN)){
      this.auth.signOut();
      loginError=LANG==="en"?"Only @"+FB_DOMAIN+" school accounts are accepted. You used "+e+".":"只接受 @"+FB_DOMAIN+" 的學校帳戶。你剛才使用的是 "+e+"。";
      return null;
    }
    return{uid:e,email:e,name:u.displayName||e,teacher:FB_TEACHERS.includes(e)};
  },
  async init(){
    firebase.initializeApp(FB.config);
    this.auth=firebase.auth();this.db=firebase.firestore();
    try{await this.auth.getRedirectResult()}catch(e){loginError=/initial state|missing-initial-state/i.test(String(e.code)+String(e.message))?(LANG==="zh"?"登入未能完成（瀏覽器分隔了儲存空間）。請再按一次登入；如仍不成功，請用 Safari 或 Chrome 直接開啟平台網址並允許彈出式視窗。":"Sign-in could not finish (the browser partitions storage). Tap sign in again; if it still fails, open the platform address directly in Safari or Chrome and allow pop-ups."):(e.code||e.message)}
    const u=await new Promise(res=>{const off=this.auth.onAuthStateChanged(x=>{off();res(x)})});
    return this._wrap(u);
  },
  async signIn(){
    const p=new firebase.auth.GoogleAuthProvider();
    p.setCustomParameters({hd:FB_DOMAIN,prompt:"select_account"});
    /* 網頁與 authDomain 不同網域（例如 GitHub Pages）時，iPhone／iPad 的瀏覽器會分隔儲存空間，
       轉址登入（signInWithRedirect）會出現 missing initial state，所以只用彈出視窗；同網域時才可轉址。 */
    const sameOrigin=location.hostname===FB.config.authDomain;
    const ios=/iPad|iPhone|iPod/.test(navigator.userAgent)||(navigator.platform==="MacIntel"&&navigator.maxTouchPoints>1);
    try{const r=await this.auth.signInWithPopup(p);return this._wrap(r.user)}
    catch(e){
      if(e.code==="auth/popup-blocked"||e.code==="auth/operation-not-supported-in-this-environment"){
        if(sameOrigin||!ios){await this.auth.signInWithRedirect(p);return null}
        throw{code:LANG==="zh"?"瀏覽器阻擋了登入視窗。請用 Safari 或 Chrome 直接開啟平台網址（不要在 Classroom、WhatsApp 等程式內開啟），在瀏覽器設定允許彈出式視窗，然後再按登入。":"The browser blocked the sign-in window. Open the platform address directly in Safari or Chrome (not inside Classroom, WhatsApp, etc.), allow pop-ups in the browser settings, then sign in again."};
      }
      if(e.code==="auth/popup-closed-by-user"||e.code==="auth/cancelled-popup-request")return null;
      throw e;
    }
  },
  async signOut(){await this.auth.signOut()},
  async getProfile(u){const d=await this.db.collection("roster").doc(u.email).get();return d.exists?d.data():null},
  async addAttempts(u,list){
    await this.db.collection("progress").doc(u.email).set({email:u.email,attempts:firebase.firestore.FieldValue.arrayUnion(...list),updated:firebase.firestore.FieldValue.serverTimestamp()},{merge:true});
  },
  async myAttempts(u){const d=await this.db.collection("progress").doc(u.email).get();return d.exists?(d.data().attempts||[]):[]},
  async allAttempts(){const q=await this.db.collection("progress").get();const out=[];q.forEach(d=>(d.data().attempts||[]).forEach(a=>out.push({...a,email:a.email||d.id})));return out},
  async allUsers(){const q=await this.db.collection("roster").get();const out=[];q.forEach(d=>out.push({uid:d.id,email:d.id,...d.data()}));return out},
  async saveRoster(rows,removeEmails){
    const ops=[];
    rows.forEach(r=>{
      ops.push(b=>b.set(this.db.collection("roster").doc(r.email),{name:r.name,cls:r.cls,no:r.no}));
      ops.push(b=>b.set(this.db.collection("board").doc(r.email),{name:r.name,cls:r.cls},{merge:true}));
    });
    (removeEmails||[]).forEach(e=>{
      ops.push(b=>b.delete(this.db.collection("roster").doc(e)));
      ops.push(b=>b.delete(this.db.collection("board").doc(e)));
    });
    for(let i=0;i<ops.length;i+=400){const b=this.db.batch();ops.slice(i,i+400).forEach(f=>f(b));await b.commit()}
  },
  /* 排行榜：每個學生一份摘要（board/{電郵}），任何已登入的學校帳戶都可讀取，學生只可寫入自己的一份 */
  async saveBoard(u,d){await this.db.collection("board").doc(u.email).set(d,{merge:true})},
  async getMyBoard(u){const d=await this.db.collection("board").doc(u.email).get();return d.exists?d.data():null},
  stamp(){return firebase.firestore.FieldValue.serverTimestamp()},
  async getAllBoard(){const q=await this.db.collection("board").get();const out=[];q.forEach(d=>out.push({email:d.id,...d.data()}));return out},
  async getBoard(field){const q=await this.db.collection("board").orderBy(field,"desc").limit(20).get();const out=[];q.forEach(d=>out.push({email:d.id,...d.data()}));return out}
};
const fbReady=()=>!!(FB.config&&FB.config.apiKey&&window.firebase);

/* ---------- 排行榜計算 ----------
   已完成 = 曾經答對的題目（與題目圖鑑相同）；本週 = 香港時間星期一 00:00 至星期日 23:59 首次答對的題目 */
function weekInfo(ts){
  const H=8*3600e3,d=new Date((ts==null?Date.now():ts)+H);
  const day=(d.getUTCDay()+6)%7;                       /* 星期一 = 0 */
  const start=Date.UTC(d.getUTCFullYear(),d.getUTCMonth(),d.getUTCDate()-day)-H;
  const m=new Date(start+H);                           /* 以該週星期一的日期作為欄位名稱，例如 w20261130 */
  return{key:"w"+m.getUTCFullYear()+String(m.getUTCMonth()+1).padStart(2,"0")+String(m.getUTCDate()).padStart(2,"0"),start,end:start+7*86400e3};
}
function boardStats(){
  const first={};MINE.forEach(a=>{if(a.correct&&(first[a.qid]==null||a.ts<first[a.qid]))first[a.qid]=a.ts});
  const wk=weekInfo(),ids=Object.keys(first).filter(id=>QMAP[id]);
  return{total:ids.length,week:ids.filter(id=>first[id]>=wk.start&&first[id]<wk.end).length,wk};
}
function syncBoard(){
  if(!S||!S.saveBoard||!USER||USER.teacher||!PROFILE)return;
  const b=boardStats();
  const d={name:PROFILE.name||"",cls:PROFILE.cls||"",total:b.total,updated:Date.now()};d[b.wk.key]=b.week;   /* 暱稱只由 saveNick 寫入 */
  return S.saveBoard(USER,d).catch(e=>console.error("排行榜未能更新",e));
}

/* ---------- 練習選題 ----------
   自動配搭：按題目圖鑑的完成比例決定新題（未收集）與溫習題（已收集）的比例。
   已收集比例 c 越高，溫習題越多；新題佔 80%–100%（新題不足時以溫習題補足，反之亦然）。
   新題中未做過的優先；溫習題中最久未做的優先。 */
function pickPractice(pool,n,mode){
  const last=latestByQ(MINE);
  if(mode==="wrong")return shuffle(pool.filter(q=>last[q.id]&&!last[q.id].correct)).slice(0,n);
  const got=new Set(MINE.filter(a=>a.correct).map(a=>a.qid)),cnt=countByQ(MINE);
  const fresh=shuffle(pool.filter(q=>!got.has(q.id))).sort((x,y)=>(cnt[x.id]||0)-(cnt[y.id]||0));
  const review=shuffle(pool.filter(q=>got.has(q.id))).sort((x,y)=>(last[x.id]?last[x.id].ts:0)-(last[y.id]?last[y.id].ts:0));
  const c=pool.length?review.length/pool.length:0,share=Math.min(1,Math.max(.8,1-c));
  let nNew=Math.min(fresh.length,Math.round(n*share)),nRev=Math.min(review.length,n-nNew);
  nNew=Math.min(fresh.length,n-nRev);
  return shuffle(fresh.slice(0,nNew).concat(review.slice(0,nRev)));
}
const collectedSet=()=>new Set(MINE.filter(a=>a.correct).map(a=>a.qid));

/* ---------- 測驗暫存：進行中的測驗存於瀏覽器，網頁意外關閉後可繼續 ---------- */
const testKey=()=>"testState_"+(USER?USER.email:"");
function saveTestState(){const ts=sess.test;if(ts&&!ts.done&&USER)pref.set(testKey(),JSON.stringify(ts))}
function clearTestState(){if(USER)pref.del(testKey())}
function restoreTestState(){
  let ts=null;try{ts=JSON.parse(pref.get(testKey())||"null")}catch(e){}
  if(!ts||ts.done||!Array.isArray(ts.ids)||!ts.ids.every(id=>QMAP[id])){clearTestState();return}
  sess.test=ts;
  if(Date.now()>=ts.end){TAB="test";pendingNotice="timeup";return}
  TAB="test";pendingNotice="resumed";
}
let pendingNotice="";

/* ---------- 作答紀錄暫存：先存於瀏覽器，成功寫入伺服器後才刪除；失敗時自動再試 ---------- */
const queueKey=()=>"pending_"+(USER?USER.email:"");
function qLoad(){try{return JSON.parse(pref.get(queueKey())||"[]")}catch(e){return[]}}
function qSave(a){if(a.length)pref.set(queueKey(),JSON.stringify(a));else pref.del(queueKey())}
const sameRow=(x,y)=>x.qid===y.qid&&x.ts===y.ts&&x.mode===y.mode;
let flushing=null,retryTimer=null,lastFailToast=0;
function flushPending(){
  if(flushing)return flushing;
  const batch=qLoad();if(!batch.length||!S||!USER)return Promise.resolve();
  flushing=S.addAttempts(USER,batch).then(()=>{
    qSave(qLoad().filter(x=>!batch.some(y=>sameRow(x,y))));
    syncBoard();boardCache={};
    if(retryTimer&&!qLoad().length){clearInterval(retryTimer);retryTimer=null}
  }).catch(e=>{
    console.error(e);
    if(Date.now()-lastFailToast>60e3){lastFailToast=Date.now();toastMsg(LANG==="en"?"Your answers could not be saved yet. They are kept in this browser and will be saved automatically when the connection is back.":"暫時未能儲存作答紀錄。紀錄已暫存在這個瀏覽器，網絡恢復後會自動儲存。")}
    if(!retryTimer)retryTimer=setInterval(flushPending,30e3);
  }).finally(()=>{flushing=null});
  return flushing;
}
function toastMsg(msg){const d=document.createElement("div");d.className="toast";d.textContent=msg;document.body.appendChild(d);setTimeout(()=>d.remove(),6000)}
addEventListener("online",()=>flushPending());

/* ---------- 狀態 ---------- */
let S=null,USER=null,PROFILE=null,NICK="",NICK_AT=0,NICK_BANNED=false,MINE=[],LANG=pref.get("lang")==="en"?"en":"zh",TAB=pref.get("tab")||"practice";
let bootError="",loginError="";
const sess={practice:null,test:null};   /* 進行中的練習及測驗 */
let teacherData=null,boardCache={};
let timerId=null;

/* ---------- 小工具 ---------- */
const shuffle=a=>{a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
const pct=(a,b)=>b?Math.round(a*100/b)+"%":"—";
const fmtTime=s=>{s=Math.max(0,Math.round(s));return String(Math.floor(s/60)).padStart(2,"0")+":"+String(s%60).padStart(2,"0")};
function latestByQ(list){const m={};list.slice().sort((x,y)=>x.ts-y.ts).forEach(a=>{m[a.qid]=a});return m}
function countByQ(list){const m={};list.forEach(a=>{m[a.qid]=(m[a.qid]||0)+1});return m}

function start(){
const zh=LANG==="zh",L=(a,b)=>zh?a:b;
const T=o=>o[LANG]||o.zh;
const topicName=(u,t)=>T(UNITS[u].topics[t]);
pref.set("lang",LANG);
document.documentElement.lang=zh?"zh-Hant-HK":"en";
document.title=L("ICT MC 練習平台","ICT MC Practice Platform");

/* ----- 題目顯示 ----- */
function optText(q,k){
  if(!q.fmt)return q[LANG].opts[k][0];
  const s=setsOf(q)[k],n=s.map(x=>"("+x+")"),full=s.length===q.zh.items.length;
  const j=n.length===1?n[0]:zh?n.slice(0,-1).join("、")+" 和 "+n[n.length-1]:n.slice(0,-1).join(", ")+" and "+n[n.length-1];
  return full?j:zh?"只有 "+j:j+" only";
}
function optWhy(q,k){
  if(!q.fmt)return q[LANG].opts[k][1];
  if(k===q._ans)return L("正確。","Correct.");
  const s=setsOf(q)[k],t=q.truth;
  const wrongIn=s.filter(x=>!t.includes(x)).map(x=>"("+x+")"),miss=t.filter(x=>!s.includes(x)).map(x=>"("+x+")");
  const parts=[];
  if(wrongIn.length)parts.push(L("包含錯誤的陳述 "+wrongIn.join("、"),"Includes the incorrect statement"+(wrongIn.length>1?"s ":" ")+wrongIn.join(", ")));
  if(miss.length)parts.push(L("漏選了正確的陳述 "+miss.join("、"),"Misses the correct statement"+(miss.length>1?"s ":" ")+miss.join(", ")));
  return parts.join(L("；","; "))+L("。",".");
}
function codeBlock(q){
  const c=(!zh&&q.codeEn)?q.codeEn:q.code;if(!c)return"";
  return`<pre class="code qcode">${c.split("\n").map((l,k)=>`<span class="ln" data-n="${k+1}">${esc(l)||" "}</span>`).join("")}</pre>`;
}
/* state: {chosen, reveal, mode:"practice"|"test"} */
/* 選項隨機次序：只用於單一答案題；組合題及 DSE 原題維持試卷次序；選項是遞增數字或「第 n 行」時保持原次序。
   order[p] = 顯示在第 p 個位置的原選項索引；作答紀錄一律記錄原選項索引。 */
function optOrder(q){
  if(q.fmt||q.orig)return[0,1,2,3];
  const t=[0,1,2,3].map(k=>String(q.zh.opts[k][0]).replace(/<[^>]+>/g,"").trim());
  const nums=t.map(x=>/^-?[\d.]+$/.test(x)?+x:NaN);
  if(nums.every(x=>!isNaN(x))&&nums.every((x,i)=>i===0||x>nums[i-1]))return[0,1,2,3];
  if(t.every(x=>/^第 ?\d+ ?行$/.test(x)))return[0,1,2,3];
  return shuffle([0,1,2,3]);
}
function qHTML(q,no,st){
  const d=q[LANG],reveal=st.reveal,order=st.order||[0,1,2,3],ansL=LETTERS[order.indexOf(q._ans)];
  const meta=`<div class="qmeta"><span class="qno">${no}</span><span class="small muted">${esc(topicName(q.unit,q.topic))}</span></div>`;
  const items=q.fmt?`<ol class="stmts">${d.items.map((t,i)=>`<li><span class="mono">(${i+1})</span><span>${t}</span></li>`).join("")}</ol>`:"";
  const opts=order.map((k,p)=>{
    let cls="opt";const elim=(st.elim||[]).includes(k);
    if(reveal){if(k===q._ans)cls+=" right";else if(k===st.chosen||elim)cls+=" wrong"}
    else if(elim)cls+=" wrong";
    else if(k===st.chosen)cls+=" sel";
    const why=reveal||elim?`<span class="why">${optWhy(q,k)}</span>`:"";
    return`<button type="button" class="${cls}" data-k="${k}" ${reveal||elim?"disabled":""} aria-pressed="${k===st.chosen}"><span class="lt">${LETTERS[p]}</span><span>${optText(q,k)}</span>${why}</button>`;
  }).join("");
  let after="";
  if(reveal){
    const ok=st.chosen===q._ans;
    after=`<div class="fb ${st.preview?"":ok?"ok":"no"}" ${st.preview?'style="background:var(--sunk)"':""}><h4>${st.retry?(ok?L("再試答對了！","Right on the second try!"):L("答錯了。正確答案是 ","Not quite. The answer is ")+ansL+L("。",".")):st.preview?L("正確答案是 ","The answer is ")+ansL+L("。","."):st.chosen==null?L("未有作答。正確答案是 ","Not answered. The answer is ")+ansL+L("。","."):ok?L("答對了！","Correct!"):L("答錯了。正確答案是 ","Not quite. The answer is ")+ansL+L("。",".")}</h4>
      ${st.retry?`<p class="small">${L("第一次答錯的題目會留在錯題本；下次第一次就答對，才會收集到題目圖鑑及計入排行榜。","A question you got wrong the first time stays in Mistakes; answer it right on the first try next time to collect it and count it on the leaderboard.")}</p>`:""}
      ${q.fmt?`<ul class="whylist">${d.itemWhy.map((w,i)=>`<li><span class="mono">(${i+1})</span> ${w}</li>`).join("")}</ul>`:""}
      ${q.src?(q.orig?`<span class="cite orig">${L("DSE 原題","HKDSE original")} ${esc(q.src)}${q.rate?" · "+L("答對率 ","correct rate ")+q.rate+"%":""}</span>`:`<span class="cite">${L("改編自","Adapted from")} ${esc(q.src)}</span>`):""}</div>`;
  }
  return`<div class="mcq" data-q="${q.id}">${meta}<div class="stem">${d.stem}</div>${codeBlock(q)}${d.ask?`<div class="stem">${d.ask}</div>`:""}${items}<div class="opts">${opts}</div>${after}</div>`;
}

/* ----- 頁面骨架 ----- */
const demo=S&&S.mode==="demo";
const userBox=USER?`<button type="button" class="who mebtn" id="meBtn" title="${L("個人資料","Profile")}">👤 ${esc(PROFILE&&PROFILE.name?PROFILE.name:USER.email)}</button>${S.mode==="firebase"?`<button type="button" class="lang-btn" id="outBtn">${L("登出","Sign out")}</button>`:""}`:"";
const header=`<header class="top">
  <div class="top-row">
    <div><div class="eyebrow">${L("HKDSE ICT · 卷一甲部 多項選擇題","HKDSE ICT · PAPER 1A MULTIPLE-CHOICE")}</div><h1>${L("MC 練習平台","MC Practice Platform")}</h1></div>
    <div class="top-tools">${userBox}
      <button type="button" class="lang-btn" id="langBtn" lang="${zh?"en":"zh-Hant"}">${zh?"⇄ English":"⇄ 中文"}</button>
      <div class="size-ctl"><span>${L("字體","Text size")}</span><button type="button" id="fontDown" aria-label="${L("縮小字體","Smaller text")}">A−</button><button type="button" id="fontUp" aria-label="${L("放大字體","Larger text")}">A+</button></div>
    </div>
  </div>
  ${demo?`<p class="note warn small">${L("示範模式：這是直接開啟的網頁，不用登入，作答紀錄只存於這個瀏覽器。正式使用請按 README 設定 Firebase。","Demo mode: no sign-in is needed and records are kept only in this browser. For real use, set up Firebase as described in the README.")}</p>`:""}
</header>`;
const footer=`<footer>
  <p><b>${L("課程範圍說明：","Syllabus note: ")}</b>${L("題目按 2025 年起適用的 HKDSE ICT 課程（必修部分）編寫，不包括已刪除的文書處理及簡報內容。題目情境為原創；註明「改編自」的題目參考該年公開試的考核重點，並非原題；註明「DSE 原題」的是考評局卷一甲部答對率低於 50% 的原題（只收必修 A 至 E 課題），附當年答對率。","Questions follow the HKDSE ICT curriculum from 2025 (Compulsory Part) and exclude the deleted word processing and presentation topics. Scenarios are original. Questions marked \"Adapted from\" follow the assessment point of that public exam question and are not the original question; questions marked \"HKDSE original\" are original Paper 1A questions (Compulsory A to E) that fewer than 50% of candidates answered correctly, shown with that year's correct rate.")}</p>
  <p>${L("題庫","Question bank")}: ${QB.length} ${L("題","questions")} · ${Object.keys(UNITS).map(u=>T(UNITS[u])).join(" / ")}</p>
</footer>`;

function frame(inner){
  $("#app").innerHTML=header+inner+footer;
  $("#langBtn").onclick=()=>{LANG=zh?"en":"zh";start()};
  const mb=$("#meBtn");if(mb)mb.onclick=openProfile;
  const ob=$("#outBtn");if(ob)ob.onclick=()=>{
    const out=()=>S.signOut().then(()=>location.reload());
    if(testActive()){infoDialog(`<h3>${L("測驗進行中","Test in progress")}</h3><p>${L("登出會結束測驗並立即交卷。確定要登出嗎？","Signing out ends the test and submits it now. Sign out?")}</p>`,[{label:L("繼續作答","Keep working"),primary:true},{label:L("交卷並登出","Submit and sign out"),run:()=>{finishTest();setTimeout(out,800)}}]);return}
    out();
  };
  $("#fontDown").onclick=()=>{sizeIdx=Math.max(0,sizeIdx-1);applySize()};
  $("#fontUp").onclick=()=>{sizeIdx=Math.min(SIZES.length-1,sizeIdx+1);applySize()};
  applySize();
}
function applySize(){document.documentElement.style.fontSize=SIZES[sizeIdx]+"px";pref.set("size",SIZES[sizeIdx])}

/* ----- 錯誤／登入／個人資料 ----- */
if(bootError){frame(`<main><div class="card"><p class="verdict no">${L("平台未能啟動","The platform could not start")}<small>${esc(bootError)}</small></p><p class="small">${L("請檢查 firebase-config.js 及 firestore.rules 的設定（學校網域、教師電郵）、學生名單及網絡連線，然後重新載入。","Check the settings in firebase-config.js and firestore.rules (school domain, teacher emails), the class list and the network connection, then reload.")}</p></div></main>`);return}
if(!USER&&S.mode==="firebase"){
  frame(`<main><section class="tab"><div class="bench-head"><div class="tag">${L("登入","SIGN IN")}</div><h2>${L("請以學校 Google 帳戶登入","Sign in with your school Google account")}</h2>
    <p class="goal">${L("平台只接受 @"+esc(FB_DOMAIN)+" 的學校帳戶。","Only @"+esc(FB_DOMAIN)+" school accounts are accepted.")}</p></div>
    <div class="card">${loginError?`<p class="note warn small">${esc(loginError)}</p>`:""}<div class="row"><button class="btn primary" id="loginBtn">${L("以學校 Google 帳戶登入","Sign in with school Google account")}</button></div></div></section></main>`);
  $("#loginBtn").onclick=async()=>{
    loginError="";$("#loginBtn").disabled=true;
    try{const u=await S.signIn();if(u){USER=u;await afterLogin();return}}
    catch(e){console.error(e);loginError=String(e.code||e.message||e)}
    start();
  };
  return;
}
if(!USER){
  frame(`<main><section class="tab"><div class="bench-head"><div class="tag">${L("未能登入","NOT SIGNED IN")}</div><h2>${L("請以學校 Google 帳戶開啟","Please open with your school Google account")}</h2>
    <p class="goal">${L("平台只接受學校網域的 Google 帳戶。請先在瀏覽器登入學校帳戶（如同時登入了多個帳戶，請先登出其他帳戶），然後重新開啟平台的連結。","Only school Google accounts are accepted. Sign in to your school account in the browser (if you are signed in to several accounts, sign out of the others first), then open the platform link again.")}</p></div>
    <div class="card"><div class="row"><button class="btn primary" id="reloadBtn">${L("重新載入","Reload")}</button></div></div></section></main>`);
  $("#reloadBtn").onclick=()=>{try{window.top.location.reload()}catch(e){location.reload()}};
  return;
}
/* 學生資料由教師的學生名單自動對照（按登入電郵），學生不用輸入；名單中沒有的帳戶仍可使用，但會顯示提示 */
const notInRoster=!PROFILE&&!USER.teacher;

/* ----- 主介面 ----- */
const TABS=[["practice",L("練習","Practice")],["test",L("測驗","Test")],["wrong",L("錯題本","Mistakes")],["dex",L("題目圖鑑","Collection")],["board",L("排行榜","Leaderboard")],["progress",L("我的進度","My progress")]];
if(!S.getBoard)TABS.splice(TABS.findIndex(t=>t[0]==="board"),1);   /* Apps Script 版沒有排行榜 */
if(USER.teacher)TABS.push(["teacher",L("教師統計","Teacher view")]);
if(!TABS.some(t=>t[0]===TAB))TAB="practice";
frame(`<nav class="tabs" role="tablist" aria-label="${L("功能","Sections")}">${TABS.map((t,i)=>`<button type="button" role="tab" data-tab="${t[0]}" aria-selected="${t[0]===TAB}"><span class="n">${i+1}</span>${t[1]}</button>`).join("")}</nav>
<main>${notInRoster?`<p class="note warn small">${L("學生名單中找不到你的帳戶（"+esc(USER.email)+"）。你仍可以練習，紀錄亦會儲存，但請通知老師把你加入名單。","Your account ("+esc(USER.email)+") is not on the class list. You can still practise and your answers are saved, but please ask your teacher to add you.")}</p>`:""}${TABS.map(t=>`<section class="tab" id="tab-${t[0]}" role="tabpanel" ${t[0]===TAB?"":"hidden"}></section>`).join("")}</main>`);
{/* 分頁列在手機會分兩行：記錄實際高度，令測驗計時列等黏附元素不會被遮蓋 */
  const nv=$("nav.tabs"),setH=()=>document.documentElement.style.setProperty("--navh",nv.offsetHeight+"px");setH();
  if(window.ResizeObserver)new ResizeObserver(setH).observe(nv);else addEventListener("resize",setH);}
$$("nav.tabs button").forEach(b=>b.addEventListener("click",()=>{
  const to=b.dataset.tab;
  if(testActive()&&to!=="test"){leaveTestDialog(to);return}
  showTab(to,true);
}));
if(!window.__mcpScroll){window.__mcpScroll=true;addEventListener("scroll",()=>onScroll(),{passive:true})}
function onScroll(){const nav=$("nav.tabs"),top=$("header.top");if(nav&&top)nav.classList.toggle("stuck",scrollY>top.offsetHeight+8)}
function showTab(name,scroll){
  TAB=name;pref.set("tab",name);
  $$("nav.tabs button").forEach(b=>b.setAttribute("aria-selected",String(b.dataset.tab===name)));
  $$("section.tab").forEach(s=>s.hidden=s.id!=="tab-"+name);
  RENDER[name]();
  if(scroll)window.scrollTo({top:0});
}

/* 記錄作答 */
function record(list){
  const base={uid:USER.uid,email:USER.email,cls:(PROFILE&&PROFILE.cls)||"",no:(PROFILE&&PROFILE.no)||""};
  const rows=list.map(a=>({...base,...a}));
  MINE.push(...rows);
  qSave(qLoad().concat(rows));
  return flushPending();
}
function toast(msg){const d=document.createElement("div");d.className="toast";d.textContent=msg;document.body.appendChild(d);setTimeout(()=>d.remove(),5000)}
function attemptRow(q,choice,mode,extra){return{qid:q.id,unit:q.unit,topic:q.topic,choice:choice==null?-1:choice,correct:choice===q._ans,mode,ts:Date.now(),...(extra||{})}}

/* 課題選擇：按單元分組，單元標題的方格可一次選取或取消該單元的全部課題 */
const unitsWithQ=()=>Object.keys(UNITS).filter(u=>QB.some(q=>q.unit===u));
function topicPicker(id,saved){
  const us=unitsWithQ();
  const sel=[];   /* 每次都由全部不選取開始 */
  const on=(u,t)=>sel.includes(u+":"+t)||(u==="C"&&sel.includes(t));
  const cnt=(u,t)=>QB.filter(q=>q.unit===u&&(t==null||q.topic===t)).length;
  return`<fieldset class="pick"><legend>${L("單元及課題","Units and topics")}</legend><div class="units">${us.map(u=>`<div class="unitpick">
    <label class="unit-h"><input type="checkbox" data-unit="${u}" data-for="${id}"> ${esc(T(UNITS[u]))} <span class="muted small">${L(cnt(u)+" 題",cnt(u)+" questions")}</span></label>
    <div class="row">${Object.keys(UNITS[u].topics).filter(t=>cnt(u,t)).map(t=>`<label class="check"><input type="checkbox" name="${id}-topic" value="${u}:${t}" data-u="${u}" ${on(u,t)?"checked":""}> ${esc(topicName(u,t))} <span class="muted small">${cnt(u,t)}</span></label>`).join("")}</div></div>`).join("")}</div></fieldset>`;
}
function wirePicker(host,id){
  const sync=u=>{const box=host.querySelector(`input[data-unit="${u}"][data-for="${id}"]`),ts=$$(`input[name="${id}-topic"][data-u="${u}"]`),n=ts.filter(i=>i.checked).length;
    box.checked=n===ts.length;box.indeterminate=n>0&&n<ts.length};
  host.querySelectorAll(`input[data-for="${id}"]`).forEach(box=>{
    const u=box.dataset.unit;sync(u);
    box.addEventListener("change",()=>{const ts=$$(`input[name="${id}-topic"][data-u="${u}"]`);ts.forEach(i=>i.checked=box.checked);sync(u);if(ts[0])ts[0].dispatchEvent(new Event("change"))});
  });
  $$(`input[name="${id}-topic"]`).forEach(i=>i.addEventListener("change",()=>sync(i.dataset.u)));
}
const pickedTopics=id=>$$(`input[name="${id}-topic"]:checked`).map(i=>i.value);
const inTopics=(q,list)=>list.includes(q.unit+":"+q.topic);

/* ========== 1 練習 ========== */
function renderPractice(){
  const host=$("#tab-practice");
  const ps=sess.practice;
  if(ps&&!ps.done){drawPracticeQ(host);return}
  if(ps&&ps.done){drawPracticeEnd(host);return}
  const savedT=JSON.parse(pref.get("pTopics")||"null"),savedN=pref.get("pNum")||"10";
  host.innerHTML=`<div class="bench-head"><div class="tag">${L("練習模式","PRACTICE")}</div><h2>${L("揀課題，逐題作答","Choose topics and answer one by one")}</h2>
    <p class="goal">${L("選好答案後按「確定」。答對會即時顯示所有選項的解釋；答錯會顯示所揀選項錯誤的原因。","Press Confirm after choosing. If you are right, all explanations are shown; if not, you see why your choice is wrong.")}</p></div>
  <div class="card">${topicPicker("p",savedT)}
    <fieldset class="pick"><legend>${L("題目來源","Questions from")}</legend><div class="row"><label class="check"><input type="radio" name="p-src" value="auto" checked> ${L("自動配搭","Auto mix")}</label><label class="check"><input type="radio" name="p-src" value="wrong"> ${L("只做錯題","Mistakes only")} <span class="muted small" id="pWrongN"></span></label></div></fieldset>
    <fieldset class="pick"><legend>${L("題數","Number of questions")}</legend><div class="row">${["5","10","20"].map(n=>`<label class="check"><input type="radio" name="p-num" value="${n}" ${n===savedN?"checked":""}> ${n}</label>`).join("")}</div></fieldset>
    <div class="row"><button class="btn primary" id="pStart">${L("開始練習","Start practice")}</button><span class="small muted" id="pAvail"></span></div></div>`;
  const avail=()=>{const t=pickedTopics("p");return QB.filter(q=>inTopics(q,t))};
  const lastQ=latestByQ(MINE),isWrong=q=>lastQ[q.id]&&!lastQ[q.id].correct;
  const upd=()=>{
    const a=avail(),w=a.filter(isWrong).length,got=collectedSet(),g=a.filter(q=>got.has(q.id)).length,src=$('input[name="p-src"]:checked').value;
    $("#pWrongN").textContent=a.length?L("（"+w+" 題）","("+w+")"):"";
    $("#pAvail").textContent=!a.length?L("符合條件的題目：0 題","Matching questions: 0"):src==="wrong"?L("所選課題的錯題："+w+" 題","Mistakes in these topics: "+w):L("所選課題共 "+a.length+" 題，已收集 "+g+" 題","These topics: "+a.length+" questions, "+g+" collected");
  };
  wirePicker(host,"p");host.querySelectorAll("input").forEach(i=>i.addEventListener("change",upd));upd();
  $("#pStart").onclick=()=>{
    const pool=avail();if(!pool.length){$("#pAvail").innerHTML=`<span style="color:var(--bad)">${L("請最少揀一個課題。","Choose at least one topic.")}</span>`;return}
    pref.set("pTopics",JSON.stringify(pickedTopics("p")));pref.set("pNum",$('input[name="p-num"]:checked').value);
    const n=+$('input[name="p-num"]:checked').value,src=$('input[name="p-src"]:checked').value;
    const order=pickPractice(pool,n,src);
    if(!order.length){$("#pAvail").innerHTML=`<span style="color:var(--bad)">${L("所選課題沒有錯題。","There are no mistakes in these topics.")}</span>`;return}
    startPractice(order.map(q=>q.id));
  };
}
function startPractice(ids){sess.practice={ids,i:0,chosen:null,pick:null,score:0,results:[],done:false,gotBefore:[...collectedSet()],weekBefore:boardStats().week,orders:Object.fromEntries(ids.map(id=>[id,optOrder(QMAP[id])]))};showTab("practice",true)}
/* 練習：第一次答錯只顯示所揀選項錯誤的原因，讓學生再試一次；再作答後才顯示正確答案及全部解釋。
   只記錄第一次的作答，所以只有第一次就答對的題目才會收集到圖鑑及計入排行榜。 */
function drawPracticeQ(host){
  const ps=sess.practice,q=QMAP[ps.ids[ps.i]],revealed=ps.chosen!=null,retrying=!revealed&&ps.firstWrong!=null;
  host.innerHTML=`<div class="bench-head"><div class="tag">${L("練習模式","PRACTICE")}</div></div>
  <div class="card"><div class="row" style="justify-content:space-between"><span class="small muted">${L("第 "+(ps.i+1)+" / "+ps.ids.length+" 題","Question "+(ps.i+1)+" of "+ps.ids.length)}</span><span class="score">${L("答對","Correct")} ${ps.score} / ${ps.results.length}</span></div>
    <div class="bar"><i style="width:${ps.results.length*100/ps.ids.length}%"></i></div>
    ${qHTML(q,"Q"+(ps.i+1),{chosen:revealed?ps.chosen:ps.pick,reveal:revealed,order:(ps.orders||{})[q.id],elim:ps.firstWrong!=null?[ps.firstWrong]:[],retry:revealed&&ps.firstWrong!=null})}
    ${retrying?`<div class="fb no" id="pRetry"><h4>${L("答錯了，再試一次。","Not quite. Try again.")}</h4><p class="small">${L("上面已顯示你所揀選項錯誤的原因。再揀一個答案後，便會顯示正確答案及所有選項的解釋。","The reason your choice is wrong is shown above. Choose again to see the answer and all the explanations.")}</p></div>`:""}
    <div class="row">${revealed?"":`<button class="btn primary" id="pConfirm" ${ps.pick==null?"disabled":""}>${retrying?L("再試","Try again"):L("確定","Confirm")}</button>`}${revealed?`<button class="btn primary" id="pNext">${ps.i+1<ps.ids.length?L("下一題","Next question"):L("看結果","See results")}</button>`:""}<button class="btn" id="pQuit">${L("結束練習","End practice")}</button></div></div>`;
  if(!revealed){
    const cf=$("#pConfirm");
    host.querySelectorAll(".opt:not([disabled])").forEach(b=>b.onclick=()=>{
      ps.pick=+b.dataset.k;
      host.querySelectorAll(".opt").forEach(o=>{const on=+o.dataset.k===ps.pick;o.classList.toggle("sel",on);o.setAttribute("aria-pressed",String(on))});
      cf.disabled=false;
    });
    cf.onclick=()=>{
      if(ps.pick==null)return;
      const k=ps.pick,ok=k===q._ans;ps.pick=null;
      if(ps.firstWrong==null){
        record([attemptRow(q,k,"practice")]);           /* 只記錄第一次作答 */
        ps.results.push({id:q.id,ok});
        if(ok){ps.score++;ps.chosen=k}else ps.firstWrong=k;
      }else ps.chosen=k;                                 /* 再試：不記錄，只顯示答案 */
      drawPracticeQ(host);
      const fb=host.querySelector(".fb");if(fb)fb.scrollIntoView({block:"nearest",behavior:"smooth"});
    };
  }
  const nx=$("#pNext");if(nx)nx.onclick=()=>{ps.i++;ps.chosen=null;ps.firstWrong=null;if(ps.i>=ps.ids.length)ps.done=true;renderPractice();window.scrollTo({top:0})};
  $("#pQuit").onclick=()=>{if(ps.results.length)ps.done=true;else sess.practice=null;renderPractice()};
}
function drawPracticeEnd(host){
  const ps=sess.practice,wrong=ps.results.filter(r=>!r.ok).map(r=>r.id);
  const before=new Set(ps.gotBefore||[]),fresh=[...new Set(ps.results.filter(r=>r.ok&&!before.has(r.id)).map(r=>r.id))],me=boardStats();
  host.innerHTML=`<div class="bench-head"><div class="tag">${L("練習完成","PRACTICE DONE")}</div><h2>${L("答對 "+ps.score+" / "+ps.results.length+" 題","You got "+ps.score+" of "+ps.results.length+" right")}</h2></div>
  <div class="grid3 sumgrid">
    <div class="stat"><div class="k">${L("新解鎖的題目","Newly unlocked")}</div><div class="v">${fresh.length}</div><div class="small muted">${L("圖鑑已收集 "+me.total+" / "+QB.length,"Collection: "+me.total+" / "+QB.length)}</div></div>
    <div class="stat"><div class="k">${L("本週新完成","New this week")}</div><div class="v">${me.week}</div><div class="small muted">${L("練習前："+(ps.weekBefore||0)+" 題","Before: "+(ps.weekBefore||0))}</div></div>
    <div class="stat" id="pRank"><div class="k">${L("本週新星排行榜","Rising stars rank")}</div><div class="v">…</div><div class="small muted"></div></div>
  </div>
  <div class="card"><div class="tablewrap"><table><thead><tr><th>${L("題目","Question")}</th><th>${L("課題","Topic")}</th><th>${L("結果","Result")}</th></tr></thead><tbody>
  ${ps.results.map((r,i)=>{const q=QMAP[r.id];return`<tr class="${r.ok?"pass":"fail"}"><td class="mono">Q${i+1}</td><td>${esc(topicName(q.unit,q.topic))}</td><td class="res">${r.ok?"✓":"✗"}</td></tr>`}).join("")}</tbody></table></div>
  <div class="row">${wrong.length?`<button class="btn primary" id="pRedo">${L("重做答錯的 "+wrong.length+" 題","Redo the "+wrong.length+" wrong")}</button>`:""}<button class="btn" id="pNew">${L("新的練習","New practice")}</button></div></div>`;
  const rd=$("#pRedo");if(rd)rd.onclick=()=>startPractice(shuffle(wrong));
  /* 本週排行榜名次變化（只讀取首 20 名） */
  const rk=$("#pRank");
  if(!S.getBoard||USER.teacher||!PROFILE){rk.remove();return}
  const wk=weekInfo(),key=wk.key,b0=ps.weekBefore||0,b1=me.week;
  const show=(v,sub)=>{rk.querySelector(".v").textContent=v;rk.querySelector(".small").textContent=sub};
  S.getBoard(key).then(rows=>{
    const others=rows.filter(r=>r.email!==USER.email).map(r=>r[key]||0).filter(v=>v>0);
    const rankOf=v=>v>0?1+others.filter(o=>o>v).length:null;
    const full=others.length>=19,cut=full?Math.min(...others):0;
    const r0=rankOf(b0),r1=rankOf(b1),in20=v=>v>0&&(!full||v>=cut);
    if(!in20(b1)){show(L("未入首 20 名","Not in top 20"),L("再完成 "+(cut-b1+1)+" 題新題目便可進入首 20 名","Complete "+(cut-b1+1)+" more new questions to reach the top 20"));return}
    const up=in20(b0)&&r0?r0-r1:null;
    show(L("第 "+r1+" 名","No. "+r1),up>0?L("上升 "+up+" 位 ▲","Up "+up+" ▲"):up===0?L("名次不變","No change"):L("進入首 20 名！","You made the top 20!"));
  }).catch(()=>rk.remove());
  $("#pNew").onclick=()=>{sess.practice=null;renderPractice()};
}

/* ========== 2 測驗 ========== */
function pickTest(pool,n){
  return shuffle(pool).slice(0,n).sort((x,y)=>x.id.localeCompare(y.id));
}
function renderTest(){
  const host=$("#tab-test"),ts=sess.test;
  if(ts&&!ts.done){drawTest(host);return}
  if(ts&&ts.done){drawTestResult(host);return}
  const savedT=JSON.parse(pref.get("tTopics")||"null"),savedN=pref.get("tNum")||"20";
  host.innerHTML=`<div class="bench-head"><div class="tag">${L("測驗模式","TEST")}</div><h2>${L("限時作答，交卷後才看答案","Timed test with answers after you submit")}</h2>
    <p class="goal">${L("題目從所選課題隨機抽出，時間到會自動交卷。測驗期間按其他分頁會結束測驗。","Questions are drawn at random from the chosen topics, and the test is submitted automatically when time is up. Opening another tab during the test ends it.")}</p></div>
  <div class="card">${topicPicker("t",savedT)}
    <fieldset class="pick"><legend>${L("題數","Number of questions")}</legend><div class="row">${["10","20","40"].map(n=>`<label class="check"><input type="radio" name="t-num" value="${n}" ${n===savedN?"checked":""}> ${n}${L(" 題（"+fmtTime(n*SEC_PER_Q)+"）"," ("+fmtTime(n*SEC_PER_Q)+")")}</label>`).join("")}</div></fieldset>
    <div class="row"><button class="btn primary" id="tStart">${L("開始測驗","Start test")}</button><span class="small muted" id="tAvail"></span></div></div>`;
  const avail=()=>QB.filter(q=>inTopics(q,pickedTopics("t")));
  const upd=()=>{const a=avail().length,n=+$('input[name="t-num"]:checked').value;$("#tAvail").textContent=L("可用題目："+a+" 題","Available: "+a)+(a<n?L("（題目不足，會出全部 "+a+" 題）"," (not enough; all "+a+" will be used)"):"")};
  wirePicker(host,"t");host.querySelectorAll("input").forEach(i=>i.addEventListener("change",upd));upd();
  $("#tStart").onclick=()=>{
    const pool=avail();if(!pool.length){$("#tAvail").innerHTML=`<span style="color:var(--bad)">${L("請最少揀一個課題。","Choose at least one topic.")}</span>`;return}
    pref.set("tTopics",JSON.stringify(pickedTopics("t")));pref.set("tNum",$('input[name="t-num"]:checked').value);
    const qs=pickTest(pool,+$('input[name="t-num"]:checked').value);
    sess.test={id:"T"+Date.now(),ids:qs.map(q=>q.id),ans:{},flags:{},orders:Object.fromEntries(qs.map(q=>[q.id,optOrder(q)])),end:Date.now()+qs.length*SEC_PER_Q*1000,done:false,confirm:false};
    saveTestState();
    showTab("test",true);
  };
}
function drawTest(host){
  const ts=sess.test;
  ts.flags=ts.flags||{};
  const navOpen=pref.get("tNavOpen")!=null?pref.get("tNavOpen")==="1":matchMedia("(min-width:700px)").matches;
  host.innerHTML=`<div class="testbar"><span class="timer" id="tTimer">${fmtTime((ts.end-Date.now())/1000)}</span><span class="small muted" id="tCount"></span><button type="button" class="btn" id="tNavBtn" aria-expanded="${navOpen}" aria-controls="tNav">${L("題號","Questions")} ${navOpen?"▴":"▾"}</button><button class="btn primary" id="tSubmit">${L("交卷","Submit")}</button>
    <div class="tnav" id="tNav" ${navOpen?"":"hidden"}>${ts.ids.map((id,i)=>`<button type="button" data-go="${i}" aria-label="${L("第 "+(i+1)+" 題","Question "+(i+1))}">${i+1}</button>`).join("")}
      <span class="small muted tnav-key"><i class="k-done"></i>${L("已答","Answered")} <i class="k-flag"></i>${L("稍後再看","Review later")} <i></i>${L("未答","Unanswered")}</span></div></div>
  <p class="small muted">${L("離開測驗界面會結束測驗。如網頁意外關閉，重新開啟平台可繼續作答（時間照計）。","Leaving ends the test. If the page closes by accident, reopen the platform to continue (the timer keeps running).")}</p>
  <div class="card"><div style="display:grid;gap:28px">${ts.ids.map((id,i)=>`<div class="tq" id="tq${i}">${qHTML(QMAP[id],"Q"+(i+1),{chosen:ts.ans[id],reveal:false,order:(ts.orders||{})[id]})}<button type="button" class="flag" data-flag="${id}" aria-pressed="${!!ts.flags[id]}">⚑ ${L("稍後再看","Review later")}</button></div>`).join("")}</div>
  <div class="row"><button class="btn primary" id="tSubmit2">${L("交卷","Submit")}</button><span class="small" id="tMsg"></span></div></div>`;
  const count=()=>{
    const n=Object.keys(ts.ans).length;$("#tCount").textContent=L("已答 "+n+" / "+ts.ids.length,"Answered "+n+" / "+ts.ids.length);
    host.querySelectorAll("[data-go]").forEach(b=>{const id=ts.ids[+b.dataset.go];b.classList.toggle("done",ts.ans[id]!=null);b.classList.toggle("flag",!!ts.flags[id])});
    saveTestState();
  };count();
  $("#tNavBtn").onclick=()=>{const nav=$("#tNav"),open=nav.hidden;nav.hidden=!open;pref.set("tNavOpen",open?"1":"0");$("#tNavBtn").setAttribute("aria-expanded",String(open));$("#tNavBtn").innerHTML=L("題號","Questions")+" "+(open?"▴":"▾")};
  host.querySelectorAll("[data-go]").forEach(b=>b.onclick=()=>{
    const el=$("#tq"+b.dataset.go),bar=host.querySelector(".testbar");
    const nh=($("nav.tabs")||{}).offsetHeight||50;window.scrollTo({top:el.getBoundingClientRect().top+window.scrollY-bar.offsetHeight-nh-16,behavior:"smooth"});
    if(!matchMedia("(min-width:700px)").matches){$("#tNav").hidden=true;pref.set("tNavOpen","0");$("#tNavBtn").setAttribute("aria-expanded","false");$("#tNavBtn").innerHTML=L("題號","Questions")+" ▾"}
  });
  host.querySelectorAll("[data-flag]").forEach(b=>b.onclick=()=>{const id=b.dataset.flag;ts.flags[id]=!ts.flags[id];if(!ts.flags[id])delete ts.flags[id];b.setAttribute("aria-pressed",String(!!ts.flags[id]));count()});
  host.querySelectorAll(".mcq").forEach(m=>{const id=m.dataset.q;m.querySelectorAll(".opt").forEach(b=>b.onclick=()=>{
    ts.ans[id]=+b.dataset.k;ts.confirm=false;m.querySelectorAll(".opt").forEach(o=>{const on=+o.dataset.k===ts.ans[id];o.classList.toggle("sel",on);o.setAttribute("aria-pressed",String(on))});count();
  })});
  const submit=force=>{
    const left=ts.ids.length-Object.keys(ts.ans).length;
    if(left&&!force&&!ts.confirm){ts.confirm=true;$("#tMsg").innerHTML=`<span style="color:var(--warn)">${L("尚有 "+left+" 題未答。再按一次「交卷」確認。","You have "+left+" unanswered. Press Submit again to confirm.")}</span>`;$("#tMsg").scrollIntoView({block:"nearest"});return}
    finishTest();
  };
  $("#tSubmit").onclick=()=>submit(false);$("#tSubmit2").onclick=()=>submit(false);
  clearInterval(timerId);
  timerId=setInterval(()=>{const s=(ts.end-Date.now())/1000,el=$("#tTimer");if(el){el.textContent=fmtTime(s);el.classList.toggle("low",s<60)}if(s<=0)finishTest()},500);
}
/* 測驗進行中離開測驗界面的提示 */
function testActive(){return !!(sess.test&&!sess.test.done)}
function infoDialog(html,buttons){
  let d=$("#infoDlg");if(d)d.remove();
  d=document.createElement("dialog");d.id="infoDlg";d.className="dex-dlg";
  d.innerHTML=`<div class="stem">${html}</div><div class="row">${buttons.map((b,i)=>`<button type="button" class="btn ${b.primary?"primary":""}" data-i="${i}">${b.label}</button>`).join("")}</div>`;
  document.body.appendChild(d);
  d.querySelectorAll("[data-i]").forEach(el=>el.onclick=()=>{const b=buttons[+el.dataset.i];if(!b.keep)d.close();if(b.run)b.run()});
  d.addEventListener("close",()=>d.remove());
  d.showModal();
}
function leaveTestDialog(to){
  const left=sess.test.ids.length-Object.keys(sess.test.ans).length;
  infoDialog(`<h3>${L("測驗進行中","Test in progress")}</h3><p>${L("離開測驗界面會<b>結束測驗並立即交卷</b>"+(left?"，未答的 "+left+" 題當作答錯":"")+"。確定要離開嗎？","Leaving the test <b>ends the test and submits it now</b>"+(left?"; the "+left+" unanswered questions count as wrong":"")+". Do you want to leave?")}</p>`,
    [{label:L("繼續作答","Keep working"),primary:true},{label:L("交卷並離開","Submit and leave"),run:()=>{finishTest();showTab(to,true)}}]);
}
if(!window.__mcpLeave){window.__mcpLeave=true;
  addEventListener("beforeunload",e=>{if(testActive()){e.preventDefault();e.returnValue=""}});
}
function finishTest(){
  const ts=sess.test;if(!ts||ts.done)return;clearInterval(timerId);
  ts.done=true;ts.finished=Date.now();clearTestState();
  record(ts.ids.map(id=>attemptRow(QMAP[id],ts.ans[id]==null?null:ts.ans[id],"test",{testId:ts.id})));
  if(TAB==="test")renderTest();
}
function drawTestResult(host){
  const ts=sess.test,qs=ts.ids.map(id=>QMAP[id]);
  const ok=qs.filter(q=>ts.ans[q.id]===q._ans).length;
  const byTp=[...new Set(qs.map(q=>q.unit+":"+q.topic))].sort().map(k=>{const a=qs.filter(q=>q.unit+":"+q.topic===k);return[k,a.filter(q=>ts.ans[q.id]===q._ans).length,a.length]});
  host.innerHTML=`<div class="bench-head"><div class="tag">${L("測驗結果","TEST RESULT")}</div><h2>${L("得分 "+ok+" / "+qs.length,"Score "+ok+" / "+qs.length)}（${pct(ok,qs.length)}）</h2></div>
  <div class="card"><div class="grid3">${byTp.map(([k,a,b])=>`<div class="stat"><div class="k">${esc(topicName(...k.split(":")))}</div><div class="v">${a} / ${b}</div></div>`).join("")}</div>
    <div class="row"><button class="btn" id="tNew">${L("新的測驗","New test")}</button>${qs.some(q=>ts.ans[q.id]!==q._ans)?`<button class="btn primary" id="tRedo">${L("練習答錯的題目","Practise the wrong ones")}</button>`:""}</div></div>
  <div class="card"><h3>${L("逐題檢討","Review")}</h3><div style="display:grid;gap:28px">${qs.map((q,i)=>qHTML(q,"Q"+(i+1),{chosen:ts.ans[q.id],reveal:true,order:(ts.orders||{})[q.id]})).join("")}</div></div>`;
  $("#tNew").onclick=()=>{sess.test=null;renderTest()};
  const rd=$("#tRedo");if(rd)rd.onclick=()=>startPractice(qs.filter(q=>ts.ans[q.id]!==q._ans).map(q=>q.id));
}

/* ========== 3 錯題本 ========== */
function renderWrong(){
  const host=$("#tab-wrong"),last=latestByQ(MINE);
  const wrong=Object.values(last).filter(a=>!a.correct&&QMAP[a.qid]).map(a=>QMAP[a.qid]);
  host.innerHTML=`<div class="bench-head"><div class="tag">${L("錯題本","MISTAKES")}</div><h2>${L("最近一次答錯的題目","Questions you got wrong last time")}</h2>
    <p class="goal">${L("重做時答對，題目便會移出錯題本。","A question leaves this list once you answer it correctly.")}</p></div>
  <div class="card">${wrong.length?`<div class="row"><button class="btn primary" id="wAll">${L("重做全部 "+wrong.length+" 題","Redo all "+wrong.length)}</button></div>
    <div class="tablewrap"><table><thead><tr><th>${L("課題","Topic")}</th><th>${L("題目","Question")}</th><th></th></tr></thead><tbody>
    ${wrong.map(q=>`<tr><td class="small">${esc(topicName(q.unit,q.topic))}</td><td>${q[LANG].stem.replace(/<[^>]+>/g," ").slice(0,70)}…</td><td><button class="btn" data-redo="${q.id}">${L("重做","Redo")}</button></td></tr>`).join("")}</tbody></table></div>`
    :`<p class="muted">${L("暫時沒有錯題。","No mistakes for now.")}</p>`}</div>`;
  const all=$("#wAll");if(all)all.onclick=()=>startPractice(shuffle(wrong.map(q=>q.id)));
  host.querySelectorAll("[data-redo]").forEach(b=>b.onclick=()=>startPractice([b.dataset.redo]));
}

/* 教師上載學生名單（Firebase 模式）：由試算表複製「電郵、姓名、班別、學號」四欄貼上 */
function rosterCard(){
  const host=$("#tab-teacher"),card=document.createElement("div");card.className="card";
  card.innerHTML=`<h3>${L("學生名單","Class list")}</h3>
    <p class="small muted">${L("目前名單有 "+(teacherData.u||[]).length+" 人。由試算表複製四欄（電郵、姓名、班別、學號）貼在下面，每個學生一行；第一行如是標題會自動略過。電郵相同的會更新為新資料。","The list has "+(teacherData.u||[]).length+" students. Copy four columns (email, name, class, class number) from a spreadsheet and paste them below, one student per line; a heading row is skipped. Rows with an existing email are updated.")}</p>
    <textarea id="rosterTxt" rows="6" style="width:100%;font-family:var(--f-mono);font-size:.85rem" placeholder="s123456@${esc(FB_DOMAIN)}	陳大文	4A	12"></textarea>
    <label class="check" style="width:max-content"><input type="checkbox" id="rosterReplace"> ${L("以這份名單取代整份名單（刪除不在這份名單內的學生，例如已畢業或離校的學生；他們的作答紀錄會保留）","Replace the whole list (remove students not on this list, e.g. those who have left; their answer records are kept)")}</label>
    <div class="row"><button type="button" class="btn primary" id="rosterSave">${L("上載名單","Upload list")}</button><span class="small" id="rosterMsg"></span></div>`;
  host.appendChild(card);
  $("#rosterSave").onclick=async()=>{
    const msg=$("#rosterMsg"),rows=[],bad=[];
    $("#rosterTxt").value.split(/\r?\n/).forEach((line,i)=>{
      if(!line.trim())return;
      const c=line.split(/\t|,/).map(x=>x.trim());
      const e=(c[0]||"").toLowerCase();
      if(i===0&&!e.includes("@"))return;
      if(!e.endsWith("@"+FB_DOMAIN)){bad.push(i+1);return}
      rows.push({email:e,name:c[1]||"",cls:(c[2]||"").toUpperCase(),no:c[3]||""});
    });
    if(bad.length){msg.textContent=L("第 "+bad.join("、")+" 行的電郵不是 @"+FB_DOMAIN+" 帳戶，請修正後再上載。","Lines "+bad.join(", ")+" do not have an @"+FB_DOMAIN+" email. Fix them and upload again.");return}
    if(!rows.length){msg.textContent=L("沒有可上載的資料。","Nothing to upload.");return}
    const keep=new Set(rows.map(r=>r.email));
    const remove=$("#rosterReplace").checked?(teacherData.u||[]).map(p=>String(p.email).toLowerCase()).filter(e=>!keep.has(e)):[];
    if(remove.length&&!window.confirm(L("會從名單刪除 "+remove.length+" 名學生（作答紀錄會保留）。確定嗎？","This removes "+remove.length+" students from the list (their records are kept). Continue?")))return;
    msg.textContent=L("上載中……","Uploading…");
    try{await S.saveRoster(rows,remove);teacherData=null;toast(L("已上載 "+rows.length+" 名學生。","Uploaded "+rows.length+" students."));renderTeacher()}
    catch(e){msg.textContent=L("未能上載：","Could not upload: ")+(e.code||e.message)}
  };
}

/* ========== 題目圖鑑 ==========
   曾經答對的題目才會解鎖，可按下重溫題目、答案及解釋；答錯或未做過的題目以「?」顯示，不會顯示答案。 */
function renderDex(){
  const host=$("#tab-dex");
  const T_ALL=!!USER.teacher;   /* 教師版本：全部題目開啟 */
  const got=T_ALL?new Set(QB.map(q=>q.id)):new Set(MINE.filter(a=>a.correct).map(a=>a.qid)),tried=new Set(MINE.map(a=>a.qid));
  const plain=h=>String(h).replace(/<[^>]+>/g," ").replace(/&lt;/g,"<").replace(/&gt;/g,">").replace(/&amp;/g,"&").replace(/\s+/g," ").trim();
  const no={};unitsWithQ().forEach(u=>QB.filter(q=>q.unit===u).forEach((q,i)=>no[q.id]=u+"-"+String(i+1).padStart(3,"0")));
  const done=QB.filter(q=>got.has(q.id)).length;
  const tile=q=>{
    if(!got.has(q.id)){const t=tried.has(q.id);
      return`<div class="tile unk" title="${t?L("答錯了，答對後便會解鎖","Wrong so far. Answer it correctly to unlock it"):L("未做過","Not done yet")}"><span class="no">${no[q.id]}${t?`<b class="tried">${L("未答對","Not yet")}</b>`:""}</span><span class="qm" aria-label="${L("未解鎖","Locked")}">?</span></div>`}
    return`<button type="button" class="tile done ${T_ALL?"":"ok"}" data-dex="${q.id}" title="${L("按此重溫","Press to review")}"><span class="no">${no[q.id]}${T_ALL?"":"<b>✓</b>"}</span><span class="snip">${esc(plain(q[LANG].stem))}</span></button>`};
  const us=unitsWithQ();let fu=pref.get("dexUnit")||"";if(fu&&!us.includes(fu))fu="";
  const chip=(v,label,n,tot)=>`<button type="button" class="chip" data-du="${v}" aria-pressed="${fu===v}">${esc(label)} <span class="muted small">${n} / ${tot}</span></button>`;
  host.innerHTML=`<div class="bench-head"><div class="tag">${L("題目圖鑑","COLLECTION")}</div><h2>${T_ALL?L("全部 "+QB.length+" 題","All "+QB.length+" questions"):L("已收集 "+done+" / "+QB.length+" 題","Collected "+done+" of "+QB.length)}</h2>
    ${T_ALL?`<p class="goal">${L("教師版本：全部題目已開啟，按一下可查看題目、答案及解釋。學生只會看到自己答對的題目。","Teacher view: every question is open; press one to see it with the answer and explanations. Students only see the questions they have answered correctly.")}</p>`:""}<p class="goal" ${T_ALL?"hidden":""}>${L("答對的題目會在圖鑑解鎖，按一下可以重溫題目、答案及解釋。答錯或未做過的題目以「?」顯示，到練習或測驗答對後便會解鎖。","Questions you answer correctly are unlocked here. Press one to review it with the answer and explanations. Questions you got wrong or have not done show “?” until you answer them correctly in Practice or Test.")}</p></div>
  <div class="row chips" role="group" aria-label="${L("按單元篩選","Filter by unit")}">${chip("",L("全部","All"),done,QB.length)}${us.map(u=>{const uq=QB.filter(q=>q.unit===u);return chip(u,T(UNITS[u]),uq.filter(q=>got.has(q.id)).length,uq.length)}).join("")}</div>
  ${us.filter(u=>!fu||u===fu).map(u=>{const uq=QB.filter(q=>q.unit===u),ud=uq.filter(q=>got.has(q.id)).length;
    return`<div class="card"><div class="row" style="justify-content:space-between"><h3>${esc(T(UNITS[u]))}</h3><span class="score">${ud} / ${uq.length}</span></div><div class="bar"><i style="width:${ud*100/uq.length}%"></i></div>
    ${Object.keys(UNITS[u].topics).map(t=>{const tq=uq.filter(q=>q.topic===t);if(!tq.length)return"";const td=tq.filter(q=>got.has(q.id)).length;
      return`<div class="dex-topic"><div class="row" style="justify-content:space-between"><h4>${esc(topicName(u,t))}</h4><span class="small muted">${td} / ${tq.length}</span></div><div class="dex">${tq.map(tile).join("")}</div></div>`}).join("")}</div>`}).join("")}`;
  host.querySelectorAll("[data-dex]").forEach(b=>b.onclick=()=>openDex(b.dataset.dex,no[b.dataset.dex]));
  host.querySelectorAll("[data-du]").forEach(b=>b.onclick=()=>{pref.set("dexUnit",b.dataset.du);renderDex()});
}
function openDex(id,label){
  const q=QMAP[id];
  if(!USER.teacher&&!MINE.some(a=>a.qid===id&&a.correct))return;   /* 未答對的題目不顯示答案（教師除外） */
  let d=$("#dexDlg");if(d)d.remove();
  d=document.createElement("dialog");d.id="dexDlg";d.className="dex-dlg";
  d.innerHTML=`${qHTML(q,label,{chosen:null,reveal:true,preview:true})}
    <div class="row"><button type="button" class="btn" data-close>${L("關閉","Close")}</button></div>`;
  document.body.appendChild(d);
  d.querySelector("[data-close]").onclick=()=>d.close();
  d.addEventListener("click",e=>{if(e.target===d)d.close()});
  d.addEventListener("close",()=>d.remove());
  d.showModal();
}

/* ========== 個人資料（暱稱） ========== */
/* 暱稱限制：老師可按需要增刪以下字詞。比對前會轉為小寫、全形轉半形、移除空格及符號，並把常見替代字（0→o、1→i、3→e、4→a、5→s、@→a、$→s）還原。 */
const NICK_BLOCK=[
  /* 粗言穢語（粵語） */"屌","𨳒","閪","柒","撚","鳩","𨶙","仆街","冚家","冚家鏟","食屎","死全家","老母","老味","on9","戇鳩","傻閪","含撚","躝屍","契弟","扑街",
  /* 粗言穢語（普通話） */"操你","他媽","他妈","傻逼","傻b","煞筆","婊","妓","賤人","贱人","去死","滾蛋",
  /* 侮辱、歧視 */"低能","智障","白痴","白癡","弱智","廢柴","垃圾","廢物","死肥","死仔","黑鬼","支那",
  /* 色情、暴力 */"性交","做愛","色情","鹹濕","咸濕","強姦","强奸","殺人","自殺","炸彈",
  /* 冒認身分 */"老師","老师","校長","校长","主任","管理員","管理员","官方","教師","教师"
];
/* 英文：以下字詞只要在任何一個英文字之內出現便阻擋（例如 fuckboy） */
const NICK_BLOCK_EN=["fuck","fuk","fck","fvck","fcuk","phuck","fuq","cunt","nigg","fagg","bitch","whore","slut","porn","asshole","bastard","retard","hitler","nazi","suicide","motherf","pussy","teacher","principal","moderator"];
/* 英文：以下字詞只在獨立成字時阻擋，避免誤擋 Dickson、skill、grape、Shi Ting 等正常名字 */
const NICK_BLOCK_WORD=["shit","shitty","dick","sex","sexy","kill","rape","stupid","idiot","die","ass","damn","admin","sir","miss","mr","mrs","ms"];
function nickProblem(v){
  if(!v)return"";
  if(v.length>12)return L("暱稱最多 12 個字。","A nickname can have at most 12 characters.");
  if(!/^[\p{L}\p{N}\p{Extended_Pictographic}‍️ _.·\-]+$/u.test(v))return L("暱稱只可以使用中文、英文字母、數字、空格、表情符號及 _ . · -。","Use only letters, Chinese characters, digits, spaces, emoji and _ . · -");
  if(!/[\p{L}\p{N}]/u.test(v))return L("暱稱最少要有一個文字或數字。","Use at least one letter or digit.");
  if(/https?|www\.|\.com|\.hk|@/i.test(v)||/\d{6,}/.test(v))return L("暱稱不可以包含網址、電郵或電話號碼。","No links, emails or phone numbers.");
  const base=v.normalize("NFKC").toLowerCase();
  const leet=t=>t.replace(/[0134$@]/g,c=>({"0":"o","1":"i","3":"e","4":"a","$":"s","@":"a"}[c]));
  const zhNorm=base.replace(/[\s_.·\-]/g,"");
  const words=leet(base).split(/[^a-z0-9]+/).filter(Boolean);
  const bad=L("暱稱包含不適當的字詞，請更改。","The nickname contains an inappropriate word. Please change it.");
  if(NICK_BLOCK.some(w=>zhNorm.includes(w)))return /老師|老师|校長|校长|主任|管理員|管理员|官方|教師|教师/.test(zhNorm)?L("暱稱不可以冒認老師或學校的身分。","The nickname must not pretend to be a teacher or the school."):bad;
  if(words.some(w=>NICK_BLOCK_EN.some(b=>w.includes(b)))||NICK_BLOCK_EN.some(b=>leet(base).replace(/[^a-z]/g,"").includes(b)&&b.length>=4))return bad;
  if(words.some(w=>["sir","miss","mr","mrs","ms"].includes(w)))return L("暱稱不可以冒認老師或其他人的身分。","The nickname must not pretend to be a teacher or someone else.");
  if(words.some(w=>NICK_BLOCK_WORD.includes(w)))return bad;
  if(PROFILE&&teacherNameClash(v))return L("暱稱不可以使用其他同學的姓名。","Do not use another student's name.");
  return"";
}
/* 避免用其他同學的姓名作暱稱：比對排行榜已載入的姓名（自己的姓名除外） */
function teacherNameClash(v){
  const n=v.replace(/\s/g,"");
  return Object.values(boardCache||{}).some(rows=>(rows||[]).some(r=>r.email!==USER.email&&r.name&&r.name.replace(/\s/g,"")===n));
}

const NICK_GAP=7*86400e3;   /* 每 7 日只可更改一次暱稱 */
function openProfile(){
  const me=boardStats(),fmtDT=t=>{const d=new Date(t+8*3600e3);return d.getUTCFullYear()+"/"+(d.getUTCMonth()+1)+"/"+d.getUTCDate()+" "+String(d.getUTCHours()).padStart(2,"0")+":"+String(d.getUTCMinutes()).padStart(2,"0")};
  const eligible=!!(S.saveBoard&&PROFILE&&!USER.teacher),nextAt=NICK_AT?NICK_AT+NICK_GAP:0,wait=nextAt>Date.now();
  const can=eligible&&!NICK_BANNED&&!wait;
  const row=(k,v)=>`<tr><th>${k}</th><td>${esc(v||"—")}</td></tr>`;
  infoDialog(`<h3>${L("個人資料","Profile")}</h3>
    <table class="kv">${row(L("姓名","Name"),PROFILE&&PROFILE.name)}${row(L("班別","Class"),PROFILE&&PROFILE.cls)}${row(L("學號","Class no."),PROFILE&&PROFILE.no)}${row(L("電郵","Email"),USER.email)}${row(L("圖鑑已收集","Collected"),me.total+" / "+QB.length)}</table>
    <p class="small muted">${L("姓名、班別及學號由老師的學生名單提供，如有錯誤請通知老師。","Your name, class and number come from your teacher's class list. Tell your teacher if anything is wrong.")}</p>
    ${eligible&&!can?`<label class="nick"><b>${L("排行榜暱稱","Leaderboard nickname")}</b><input value="${esc(NICK)}" placeholder="${esc(PROFILE.name||"")}" disabled></label>
      <p class="note warn small">${NICK_BANNED?L("老師已取消你設定暱稱的權限，排行榜會顯示你的姓名。如有疑問，請聯絡老師。","Your teacher has turned off nickname changes for you, so the leaderboard shows your name. Ask your teacher if you have questions."):L("你在 "+fmtDT(NICK_AT)+" 更改了暱稱。每 7 日只可以更改一次，下次可於 "+fmtDT(nextAt)+" 之後再更改。","You changed your nickname at "+fmtDT(NICK_AT)+". You can change it once every 7 days; next change after "+fmtDT(nextAt)+".")}</p>`:""}
    ${can?`<label class="nick"><b>${L("排行榜暱稱","Leaderboard nickname")}</b><input id="nickIn" maxlength="12" value="${esc(NICK)}" placeholder="${esc(PROFILE.name||"")}"></label>
    <ul class="small muted nickrules">${L("<li>設定後，排行榜會顯示暱稱而不是姓名；留空則顯示姓名。</li><li>最多 12 個字，只可以使用中文、英文字母、數字、空格及表情符號。</li><li>不可以包含粗言穢語、侮辱或歧視字詞、網址、電話號碼。</li><li>不可以冒認老師或其他同學。</li><li>每 7 日只可以更改一次（包括清除暱稱）。</li><li>老師可以看到暱稱屬於哪位同學，並會清除不當暱稱；如設定不當，老師可以取消你設定暱稱的權限。</li>","<li>Once set, the leaderboard shows your nickname instead of your name; leave it empty to show your name.</li><li>Up to 12 characters: letters, Chinese characters, digits, spaces and emoji only.</li><li>No rude, insulting or discriminatory words, links or phone numbers.</li><li>Do not pretend to be a teacher or another student.</li><li>You can change it once every 7 days (clearing counts as a change).</li><li>Your teacher can see whose nickname it is, will clear inappropriate ones, and can turn off your nickname changes.</li>")}</ul><p class="small" id="nickMsg"></p>`
      :eligible?"":`<p class="small muted">${USER.teacher?L("教師帳戶不會出現在排行榜。","Teacher accounts are not on the leaderboard."):L("你的帳戶不在學生名單內，暫時未能設定排行榜暱稱。","Your account is not on the class list, so you cannot set a nickname yet.")}</p>`}`,
    can?[{label:L("儲存","Save"),primary:true,keep:true,run:saveNick},{label:L("關閉","Close")}]:[{label:L("關閉","Close"),primary:true}]);
}
async function saveNick(){
  const v=$("#nickIn").value.replace(/<[^>]*>/g,"").replace(/[<>&"'`\\]/g,"").replace(/\s+/g," ").trim().slice(0,12),msg=$("#nickMsg");
  const bad=nickProblem(v);
  if(bad){msg.innerHTML=`<span style="color:var(--bad)">${esc(bad)}</span>`;return}
  if(v===NICK){msg.textContent=L("暱稱沒有改變。","The nickname has not changed.");return}
  if(!window.confirm(L("儲存後 7 日內不能再更改暱稱。確定使用「"+(v||PROFILE.name)+"」嗎？","You cannot change your nickname again for 7 days. Use “"+(v||PROFILE.name)+"”?")))return;
  msg.textContent=L("儲存中……","Saving…");
  try{
    const b=boardStats(),d={name:PROFILE.name||"",cls:PROFILE.cls||"",nick:v,nickAt:S.stamp(),total:b.total,updated:Date.now()};d[b.wk.key]=b.week;
    await S.saveBoard(USER,d);NICK=v;NICK_AT=Date.now();boardCache={};
    const dl=$("#infoDlg");if(dl)dl.close();
    toast(v?L("已儲存暱稱：「"+v+"」","Nickname saved: "+v):L("已清除暱稱，排行榜會顯示你的姓名。","Nickname cleared; the leaderboard shows your name."));
    if(TAB==="board")renderBoard();
  }catch(e){msg.textContent=(e.code==="permission-denied"?L("未能儲存：可能未夠 7 日，或老師已取消你設定暱稱的權限。請重新載入平台查看。","Could not save: it may be less than 7 days since your last change, or your teacher has turned off nickname changes. Reload to check."):L("未能儲存：","Could not save: ")+(e.code||e.message))}
}
/* 教師：清除暱稱、取消或恢復設定暱稱的權限 */
function nickAction(email,act){
  const d=act==="clear"?{nick:""}:act==="ban"?{nick:"",nickBanned:true}:{nickBanned:false};
  return S.saveBoard({email},d).then(()=>{boardCache={};toast(act==="clear"?L("已清除該同學的暱稱。","Nickname cleared."):act==="ban"?L("已清除暱稱，並取消該同學設定暱稱的權限。","Nickname cleared and nickname changes turned off."):L("已恢復該同學設定暱稱的權限。","Nickname changes turned back on."))})
    .catch(e=>toast(L("未能更改：","Could not change: ")+(e.code||e.message)));
}

/* ========== 排行榜 ========== */
function renderBoard(){
  const host=$("#tab-board"),wk=weekInfo(),me=boardStats();
  const kind=pref.get("boardKind")==="week"?"week":"all",field=kind==="week"?wk.key:"total";
  const fmtD=t=>{const d=new Date(t+8*3600e3);return(d.getUTCMonth()+1)+"/"+d.getUTCDate()};
  const range=fmtD(wk.start)+" – "+fmtD(wk.end-1);
  const chip=(v,label)=>`<button type="button" class="chip" data-bk="${v}" aria-pressed="${kind===v}">${label}</button>`;
  host.innerHTML=`<div class="bench-head"><div class="tag">${L("排行榜","LEADERBOARD")}</div><h2>${kind==="week"?L("本週新星","Rising stars this week"):L("總排行榜","Overall")}</h2>
    <p class="goal">${kind==="week"?L("按本週（"+range+"）新完成的題目數量排名。題目第一次答對便算完成，每週一重新計算。","Ranked by questions completed for the first time this week ("+range+"). The count restarts every Monday."):L("按已完成的題目數量排名。題目曾經答對便算完成，與題目圖鑑的「已收集」相同。","Ranked by the number of questions completed (answered correctly at least once), the same as Collected in the Collection.")}</p></div>
  <div class="row chips">${chip("all",L("總排行榜","Overall"))}${chip("week",L("本週新星","This week"))}<button type="button" class="btn" id="bdRefresh">${L("重新載入","Reload")}</button></div>
  ${USER.teacher||!PROFILE?"":`<p class="small muted">${L("你的成績：已完成 <b>"+me.total+"</b> 題；本週新完成 <b>"+me.week+"</b> 題。","You: <b>"+me.total+"</b> completed; <b>"+me.week+"</b> new this week.")}</p>`}
  ${!USER.teacher&&!PROFILE?`<p class="note warn small">${L("你的帳戶不在學生名單內，所以不會出現在排行榜。","Your account is not on the class list, so it does not appear on the leaderboard.")}</p>`:""}
  <div class="card" id="bdCard"><p class="loading">${L("載入中……","Loading…")}</p></div>`;
  host.querySelectorAll("[data-bk]").forEach(b=>b.onclick=()=>{pref.set("boardKind",b.dataset.bk);renderBoard()});
  $("#bdRefresh").onclick=()=>{boardCache={};renderBoard()};
  const draw=rows=>{
    rows=rows.filter(r=>(r[field]||0)>0).sort((a,b)=>(b[field]||0)-(a[field]||0)||(a.updated||0)-(b.updated||0));
    const card=$("#bdCard");if(!card)return;
    if(!rows.length){card.innerHTML=`<p class="muted">${kind==="week"?L("本週還未有人完成新題目。","No one has completed a new question this week yet."):L("還未有人完成題目。","No one has completed a question yet.")}</p>`;return}
    let rank=0,prev=null;
    card.innerHTML=`<table class="board"><thead><tr><th>${L("名次","Rank")}</th><th>${L("班別","Class")}</th><th>${L("姓名","Name")}</th><th class="num">${kind==="week"?L("本週完成","This week"):L("已完成","Completed")}</th></tr></thead><tbody>${rows.map((r,i)=>{
      const v=r[field]||0;if(v!==prev){rank=i+1;prev=v}
      const medal=rank<=3?["🥇","🥈","🥉"][rank-1]+" ":"";
      const nm=r.nick?(USER.teacher?esc(r.nick)+` <span class="muted small">（${esc(r.name||"")}）</span> <button type="button" class="linkbtn" data-nickact="clear" data-em="${esc(r.email)}">${L("清除暱稱","Clear")}</button> <button type="button" class="linkbtn" data-nickact="ban" data-em="${esc(r.email)}">${L("取消權限","Turn off")}</button>`:esc(r.nick)):esc(r.name||"");
      return`<tr class="${r.email===USER.email?"me":""}"><td>${medal}${rank}</td><td>${esc(r.cls||"")}</td><td>${nm}</td><td class="num">${v}</td></tr>`}).join("")}</tbody></table>
      <p class="small muted">${L("只顯示首 20 名；同分時較早達到的排前。有設定暱稱的同學會顯示暱稱（按頁頂自己的名字可設定）。","Top 20 only; on a tie, whoever got there first ranks higher. Students with a nickname appear by nickname (press your name at the top to set one).")}</p>`;
    card.querySelectorAll("[data-nickact]").forEach(b=>b.onclick=()=>nickAction(b.dataset.em,b.dataset.nickact).then(()=>renderBoard()));
  };
  if(boardCache[field]){draw(boardCache[field]);return}
  S.getBoard(field).then(rows=>{boardCache[field]=rows;if(TAB==="board")draw(rows)})
    .catch(e=>{const c=$("#bdCard");if(c)c.innerHTML=`<p class="verdict no">${L("未能讀取排行榜","Could not load the leaderboard")}<small>${esc(e.code||e.message)}${L("。請確認 firestore.rules 已加入排行榜（board）的規則並已發布。",". Check that firestore.rules includes the board rules and has been published.")}</small></p>`});
}

/* ========== 4 我的進度 ========== */
function renderProgress(){
  const host=$("#tab-progress"),last=latestByQ(MINE);
  const tot=MINE.length,ok=MINE.filter(a=>a.correct).length,done=Object.keys(last).filter(id=>QMAP[id]).length;
  const tests={};MINE.filter(a=>a.testId).forEach(a=>{(tests[a.testId]=tests[a.testId]||{ts:a.ts,n:0,ok:0});tests[a.testId].n++;if(a.correct)tests[a.testId].ok++});
  const rows=[];Object.keys(UNITS).forEach(u=>Object.keys(UNITS[u].topics).forEach(t=>rows.push([u,t])));
  const cell=(u,t)=>{const a=MINE.filter(x=>x.unit===u&&x.topic===t),c=a.filter(x=>x.correct).length,bank=QB.filter(q=>q.unit===u&&q.topic===t),seen=bank.filter(q=>last[q.id]).length;
    return`<td class="num">${a.length}</td><td class="num"><b>${pct(c,a.length)}</b></td><td class="num">${seen} / ${bank.length}</td>`};
  host.innerHTML=`<div class="bench-head"><div class="tag">${L("我的進度","MY PROGRESS")}</div><h2>${L("各課題的答對率","Accuracy by topic")}</h2></div>
  <div class="card"><div class="grid3">
    <div class="stat"><div class="k">${L("作答次數","Answers")}</div><div class="v">${tot}</div></div>
    <div class="stat"><div class="k">${L("整體答對率","Overall accuracy")}</div><div class="v">${pct(ok,tot)}</div></div>
    <div class="stat"><div class="k">${L("做過的題目","Questions tried")}</div><div class="v">${done} / ${QB.length}</div></div></div>
    <div class="tablewrap"><table><thead><tr><th>${L("課題","Topic")}</th><th>${L("作答次數","Answers")}</th><th>${L("答對率","Accuracy")}</th><th>${L("做過的題目","Questions tried")}</th></tr></thead><tbody>
    ${rows.map(([u,t])=>`<tr><td>${esc(topicName(u,t))}</td>${cell(u,t)}</tr>`).join("")}</tbody></table></div></div>
  <div class="card"><h3>${L("測驗紀錄","Test history")}</h3>${Object.keys(tests).length?`<div class="tablewrap"><table><thead><tr><th>${L("日期","Date")}</th><th>${L("得分","Score")}</th></tr></thead><tbody>
    ${Object.values(tests).sort((a,b)=>b.ts-a.ts).map(x=>`<tr><td class="mono">${new Date(x.ts).toLocaleString(zh?"zh-HK":"en-GB")}</td><td class="mono">${x.ok} / ${x.n}（${pct(x.ok,x.n)}）</td></tr>`).join("")}</tbody></table></div>`:`<p class="muted">${L("未有測驗紀錄。","No tests yet.")}</p>`}</div>`;
}

/* ========== 5 教師統計 ========== */
function renderTeacher(){
  renderTeacherCore();
  if(teacherData&&S.saveRoster)rosterCard();
  if(teacherData&&S.getAllBoard&&S.mode!=="demo")nickCard();
}
/* 教師：暱稱管理（列出已設定暱稱或已取消權限的學生；可搜尋全部學生） */
function nickCard(){
  const host=$("#tab-teacher"),card=document.createElement("div");card.className="card";
  card.innerHTML=`<h3>${L("暱稱管理","Nicknames")}</h3><p class="small muted">${L("列出已設定暱稱或已被取消權限的學生。輸入姓名、班別或電郵可搜尋其他學生。學生每 7 日只可更改一次暱稱。","Students with a nickname or with nickname changes turned off. Search by name, class or email to find others. Students can change their nickname once every 7 days.")}</p>
    <input type="search" id="nkQ" placeholder="${L("搜尋學生","Search students")}" style="font:inherit;padding:6px 10px;border:1px solid var(--line);border-radius:8px;max-width:18rem">
    <div id="nkList"><p class="loading">${L("載入中……","Loading…")}</p></div>`;
  host.appendChild(card);
  let all=[];
  const draw=()=>{
    const q=$("#nkQ").value.trim().toLowerCase();
    const rows=all.filter(r=>q?((r.name||"")+(r.cls||"")+r.email+(r.nick||"")).toLowerCase().includes(q):(r.nick||r.nickBanned)).sort((a,b)=>(a.cls||"").localeCompare(b.cls||"")||(a.name||"").localeCompare(b.name||""));
    $("#nkList").innerHTML=rows.length?`<div class="tablewrap"><table><thead><tr><th>${L("班別","Class")}</th><th>${L("姓名","Name")}</th><th>${L("暱稱","Nickname")}</th><th>${L("權限","Status")}</th><th></th></tr></thead><tbody>${rows.map(r=>`<tr><td>${esc(r.cls||"")}</td><td>${esc(r.name||"")}</td><td>${esc(r.nick||"—")}</td><td>${r.nickBanned?`<span style="color:var(--bad)">${L("已取消","Off")}</span>`:L("可設定","On")}</td><td>
      ${r.nick?`<button type="button" class="linkbtn" data-nk="clear" data-em="${esc(r.email)}">${L("清除暱稱","Clear")}</button> `:""}
      ${r.nickBanned?`<button type="button" class="linkbtn" data-nk="unban" data-em="${esc(r.email)}">${L("恢復權限","Turn on")}</button>`:`<button type="button" class="linkbtn" data-nk="ban" data-em="${esc(r.email)}">${L("取消權限","Turn off")}</button>`}</td></tr>`).join("")}</tbody></table></div>`
      :`<p class="muted small">${q?L("找不到符合的學生。","No matching students."):L("目前沒有學生設定暱稱。","No student has set a nickname.")}</p>`;
    $("#nkList").querySelectorAll("[data-nk]").forEach(b=>b.onclick=()=>{
      if(b.dataset.nk==="ban"&&!window.confirm(L("清除這位同學的暱稱並取消設定暱稱的權限？","Clear this student's nickname and turn off nickname changes?")))return;
      nickAction(b.dataset.em,b.dataset.nk).then(load);
    });
  };
  const load=()=>S.getAllBoard().then(r=>{all=r;draw()}).catch(e=>{$("#nkList").innerHTML=`<p class="verdict no">${L("未能讀取","Could not load")}<small>${esc(e.code||e.message)}</small></p>`});
  $("#nkQ").oninput=draw;load();
}
function renderTeacherCore(){
  const host=$("#tab-teacher");
  if(!teacherData){
    host.innerHTML=`<div class="bench-head"><div class="tag">${L("教師統計","TEACHER VIEW")}</div><h2>${L("全班作答分析","Class results")}</h2></div><div class="card"><p class="loading">${L("載入中……","Loading…")}</p></div>`;
    Promise.all([S.allAttempts(),S.allUsers()]).then(([a,u])=>{teacherData={a,u};if(TAB==="teacher")renderTeacher()})
      .catch(e=>{host.querySelector(".card").innerHTML=`<p class="verdict no">${L("未能讀取數據","Could not read the data")}<small>${esc(e.code||e.message)}${L("。請確認 firestore.rules 及 firebase-config.js 的教師名單已包括你的帳戶。",". Check that your email is in TEACHER_EMAILS in Code.gs.")}</small></p>`});
    return;
  }
  const R={};(teacherData.u||[]).forEach(p=>R[String(p.email).toLowerCase()]=p);
  /* 教師帳戶（firebase-config.js 的 teacherEmails）的作答不計入統計 */
  const all=teacherData.a.filter(a=>!FB_TEACHERS.includes(String(a.email).toLowerCase())).map(a=>{const p=R[String(a.email).toLowerCase()];return p?{...a,name:p.name||"",cls:p.cls||a.cls,no:p.no||a.no}:{...a,name:""}});
  const classes=[...new Set(all.map(a=>a.cls).filter(Boolean))].sort();
  const fc=pref.get("tcCls")||"",ft=pref.get("tcTopic")||"",fm=pref.get("tcMode")||"";
  const A=all.filter(a=>(!fc||a.cls===fc)&&(!ft||(a.unit+":"+a.topic)===ft)&&(!fm||a.mode===fm));
  const students={};A.forEach(a=>{const s=students[a.email]=students[a.email]||{email:a.email,name:a.name,cls:a.cls,no:a.no,n:0,ok:0,top:{}};s.n++;if(a.correct)s.ok++;const k=a.unit+":"+a.topic;s.top[k]=s.top[k]||[0,0];s.top[k][1]++;if(a.correct)s.top[k][0]++});
  const perQ={};A.forEach(a=>{const p=perQ[a.qid]=perQ[a.qid]||{n:0,ok:0,c:[0,0,0,0],blank:0};p.n++;if(a.correct)p.ok++;if(a.choice>=0)p.c[a.choice]++;else p.blank++});
  const qrows=Object.keys(perQ).filter(id=>QMAP[id]).map(id=>({q:QMAP[id],...perQ[id]})).sort((x,y)=>x.ok/x.n-y.ok/y.n);
  const ok=A.filter(a=>a.correct).length;
  const opt=(v,t,cur)=>`<option value="${esc(v)}" ${v===cur?"selected":""}>${esc(t)}</option>`;
  host.innerHTML=`<div class="bench-head"><div class="tag">${L("教師統計","TEACHER VIEW")}</div><h2>${L("全班作答分析","Class results")}</h2>
    <p class="goal">${L("題目按答對率由低至高排列。按「查看」可看題目及各選項的解釋。統計不包括教師帳戶的作答。","Questions are sorted from lowest to highest accuracy. Press View to see the question and option explanations. Teacher accounts are not counted.")}</p></div>
  <div class="card"><div class="row filters">
    <label>${L("班別","Class")} <select id="fCls">${opt("",L("全部","All"),fc)}${classes.map(c=>opt(c,c,fc)).join("")}</select></label>
    <label>${L("課題","Topic")} <select id="fTopic">${opt("",L("全部","All"),ft)}${unitsWithQ().map(u=>`<optgroup label="${esc(T(UNITS[u]))}">${Object.keys(UNITS[u].topics).map(t=>opt(u+":"+t,topicName(u,t),ft)).join("")}</optgroup>`).join("")}</select></label>
    <label>${L("模式","Mode")} <select id="fMode">${opt("",L("全部","All"),fm)}${opt("practice",L("練習","Practice"),fm)}${opt("test",L("測驗","Test"),fm)}</select></label>
    <button class="btn" id="tcReload">${L("重新載入","Reload")}</button><button class="btn" id="tcCsv">${L("匯出 CSV","Export CSV")}</button></div>
    <div class="grid3"><div class="stat"><div class="k">${L("學生人數","Students")}</div><div class="v">${Object.keys(students).length}</div></div>
      <div class="stat"><div class="k">${L("作答次數","Answers")}</div><div class="v">${A.length}</div></div>
      <div class="stat"><div class="k">${L("整體答對率","Overall accuracy")}</div><div class="v">${pct(ok,A.length)}</div></div></div></div>
  <div class="card"><h3>${L("題目分析","Question analysis")}</h3>${qrows.length?`<div class="tablewrap"><table><thead><tr><th>${L("題號","ID")}</th><th>${L("課題","Topic")}</th><th>${L("作答","Answers")}</th><th>${L("答對率","Accuracy")}</th><th>${L("各選項比例","Option split")}</th><th></th></tr></thead><tbody>
    ${qrows.map(r=>{const maxWrong=[0,1,2,3].filter(k=>k!==r.q._ans).sort((x,y)=>r.c[y]-r.c[x])[0];
      return`<tr><td class="mono">${r.q.id}</td><td class="small">${esc(topicName(r.q.unit,r.q.topic))}</td><td class="num">${r.n}</td><td class="num"><b>${pct(r.ok,r.n)}</b></td>
      <td><div class="dist">${[0,1,2,3].map(k=>`<span class="${k===r.q._ans?"c":k===maxWrong&&r.c[k]?"w":""}">${LETTERS[k]} ${pct(r.c[k],r.n)}</span>`).join("")}${r.blank?`<span>${L("未答","Blank")} ${pct(r.blank,r.n)}</span>`:""}</div></td>
      <td><button class="btn" data-view="${r.q.id}">${L("查看","View")}</button></td></tr><tr class="qprev" id="prev-${r.q.id}" hidden><td colspan="6"></td></tr>`}).join("")}</tbody></table></div>
      <p class="small muted">${L("綠色為正確答案；紅色為最多人選的錯誤選項。","Green is the correct answer; red is the most chosen wrong option.")}</p>`:`<p class="muted">${L("未有作答紀錄。","No answers yet.")}</p>`}</div>
  <div class="card"><h3>${L("學生表現","Students")}</h3>${Object.keys(students).length?`<div class="tablewrap"><table><thead><tr><th>${L("班別","Class")}</th><th>${L("學號","No.")}</th><th>${L("姓名","Name")}</th><th>${L("電郵","Email")}</th><th>${L("作答","Answers")}</th><th>${L("答對率","Accuracy")}</th><th>${L("最弱課題","Weakest topic")}</th></tr></thead><tbody>
    ${Object.values(students).sort((a,b)=>(a.cls+String(a.no).padStart(3,"0")).localeCompare(b.cls+String(b.no).padStart(3,"0"))).map(s=>{
      const w=Object.entries(s.top).filter(([,v])=>v[1]>=3).sort((x,y)=>x[1][0]/x[1][1]-y[1][0]/y[1][1])[0];
      return`<tr><td>${esc(s.cls)}</td><td class="num">${esc(s.no)}</td><td>${esc(s.name||"")}</td><td class="small">${esc(s.email)}</td><td class="num">${s.n}</td><td class="num">${pct(s.ok,s.n)}</td><td class="small">${w?esc(topicName(...w[0].split(":")))+"（"+pct(w[1][0],w[1][1])+"）":"—"}</td></tr>`}).join("")}</tbody></table></div>
      <p class="small muted">${L("最弱課題只計算作答 3 次或以上的課題。","Weakest topic only counts topics with 3 or more answers.")}</p>`:`<p class="muted">${L("未有作答紀錄。","No answers yet.")}</p>`}</div>`;
  $("#fCls").onchange=e=>{pref.set("tcCls",e.target.value);renderTeacher()};
  $("#fTopic").onchange=e=>{pref.set("tcTopic",e.target.value);renderTeacher()};
  $("#fMode").onchange=e=>{pref.set("tcMode",e.target.value);renderTeacher()};
  $("#tcReload").onclick=()=>{teacherData=null;renderTeacher()};
  $("#tcCsv").onclick=()=>{
    const head=["time","class","no","name","email","qid","topic","mode","choice","correct","testId"];
    const lines=[head.join(",")].concat(A.map(a=>[new Date(a.ts).toISOString(),a.cls,a.no,a.name||"",a.email,a.qid,a.unit+"("+a.topic+")",a.mode,a.choice>=0?LETTERS[a.choice]:"",a.correct?1:0,a.testId||""].map(v=>'"'+String(v==null?"":v).replace(/"/g,'""')+'"').join(",")));
    const blob=new Blob(["﻿"+lines.join("\n")],{type:"text/csv;charset=utf-8"});
    const a=document.createElement("a");a.href=URL.createObjectURL(blob);a.download="ict-mc-results.csv";document.body.appendChild(a);a.click();a.remove();
  };
  host.querySelectorAll("[data-view]").forEach(b=>b.onclick=()=>{
    const id=b.dataset.view,row=$("#prev-"+id);row.hidden=!row.hidden;
    b.textContent=row.hidden?L("查看","View"):L("收起","Close");b.setAttribute("aria-expanded",String(!row.hidden));
    if(!row.hidden&&!row.firstElementChild.innerHTML){
      row.firstElementChild.innerHTML=qHTML(QMAP[id],id,{chosen:null,reveal:true,preview:true})+`<div class="row"><button type="button" class="btn" data-close-prev>${L("收起","Close")}</button></div>`;
      row.querySelector("[data-close-prev]").onclick=()=>{row.hidden=true;b.textContent=L("查看","View");b.setAttribute("aria-expanded","false");b.scrollIntoView({block:"nearest"})};
    }
  });
}

const RENDER={practice:renderPractice,test:renderTest,wrong:renderWrong,dex:renderDex,board:renderBoard,progress:renderProgress,teacher:renderTeacher};
if(pendingNotice){
  const n=pendingNotice;pendingNotice="";
  if(n==="timeup"&&testActive())finishTest();
  setTimeout(()=>toast(n==="timeup"?L("上次的測驗在你離開期間已經到時，已按你當時的答案自動交卷。","Your last test ran out of time while you were away, so it was submitted with the answers you had given."):L("已恢復上次未完成的測驗，時間照計。","Your unfinished test has been restored. The timer kept running.")),300);
}
showTab(TAB,false);
}

async function afterLogin(){
  try{
    PROFILE=await S.getProfile(USER);MINE=await S.myAttempts(USER);
    if(S.getMyBoard){try{const mb=await S.getMyBoard(USER)||{};NICK=mb.nick||"";NICK_BANNED=!!mb.nickBanned;NICK_AT=mb.nickAt?(mb.nickAt.toMillis?mb.nickAt.toMillis():+mb.nickAt):0}catch(e){}}
    const pend=qLoad().filter(p=>!MINE.some(m=>sameRow(m,p)));qSave(pend);MINE.push(...pend);
    restoreTestState();
    if(pend.length)flushPending();else syncBoard();
  }
  catch(e){bootError=(e.code||e.message)+"";}
  start();
}

async function boot(){
  try{
    S=fbReady()?FbStore:(window.google&&google.script&&google.script.run)?GasStore:LocalStore;
    USER=await S.init();
    if(USER){await afterLogin();return}
  }catch(e){console.error(e);bootError=String(e&&(e.code||e.message)||e)}
  start();
}
boot();
})();
