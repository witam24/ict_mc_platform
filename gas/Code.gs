/* ===== ICT MC 練習平台：Google Apps Script 伺服器端 =====
   使用前只需修改下面兩項設定。
   作答紀錄會自動存於你 Google 雲端硬碟內的試算表「ICT MC 練習平台紀錄」（第一次有人使用時自動建立）。
   學生名單：在該試算表的「users」工作表填寫 email、name（姓名）、cls（班別）、no（學號），每個學生一行。
   學生開啟平台時，系統按登入的學校帳戶電郵自動對照名單，學生不用自行輸入任何資料。 */

// 學校 Google 帳戶的網域（電郵 @ 後面的部分）
const SCHOOL_DOMAIN = 'school.edu.hk';

// 可以看「教師統計」的教師電郵（可以列出多個）
const TEACHER_EMAILS = [
  'teacher@school.edu.hk'
];

/* ===== 以下不用修改 ===== */
const ATT_COLS = ['ts', 'email', 'cls', 'no', 'qid', 'unit', 'topic', 'mode', 'choice', 'correct', 'testId'];
const USER_COLS = ['email', 'name', 'cls', 'no'];  // 學生名單的欄位（由教師填寫）

function doGet() {
  return HtmlService.createHtmlOutputFromFile('Index')
    .setTitle('ICT MC 練習平台')
    .addMetaTag('viewport', 'width=device-width, initial-scale=1');
}

function me_() {
  const e = String(Session.getActiveUser().getEmail() || '').toLowerCase();
  if (!e || !e.endsWith('@' + SCHOOL_DOMAIN.toLowerCase())) return null;
  return e;
}
function need_() {
  const e = me_();
  if (!e) throw new Error('只接受 @' + SCHOOL_DOMAIN + ' 的學校帳戶');
  return e;
}
function isTeacher_(e) {
  return TEACHER_EMAILS.map(function (x) { return x.toLowerCase(); }).indexOf(e) >= 0;
}

function ss_() {
  const props = PropertiesService.getScriptProperties();
  const id = props.getProperty('SHEET_ID');
  if (id) {
    try { return SpreadsheetApp.openById(id); } catch (err) { /* 試算表被刪除時重新建立 */ }
  }
  const lock = LockService.getScriptLock();
  lock.waitLock(20000);
  try {
    const again = props.getProperty('SHEET_ID');
    if (again && again !== id) return SpreadsheetApp.openById(again);
    const ss = SpreadsheetApp.create('ICT MC 練習平台紀錄');
    const a = ss.getSheets()[0];
    a.setName('attempts');
    a.appendRow(ATT_COLS);
    a.getRange('C:D').setNumberFormat('@');
    a.setFrozenRows(1);
    const u = ss.insertSheet('users');
    u.appendRow(USER_COLS);
    u.getRange('A:D').setNumberFormat('@');
    u.setFrozenRows(1);
    props.setProperty('SHEET_ID', ss.getId());
    return ss;
  } finally {
    lock.releaseLock();
  }
}
function sheet_(name) { return ss_().getSheetByName(name); }

/* 教師可在編輯器執行一次，取得試算表的連結（在「執行記錄」顯示） */
function setup() {
  Logger.log('作答紀錄試算表：' + ss_().getUrl());
  Logger.log('請在「users」工作表貼上學生名單：email | name | cls | no（第一行標題不要改）');
}

/* 讀取學生名單：按第一行標題找欄位（英文或中文標題都可以），欄位次序不限 */
function roster_() {
  const v = sheet_('users').getDataRange().getDisplayValues();
  if (!v.length) return [];
  const head = v[0].map(function (h) { return String(h).trim().toLowerCase(); });
  const col = function (names) {
    for (let i = 0; i < names.length; i++) { const k = head.indexOf(names[i]); if (k >= 0) return k; }
    return -1;
  };
  const cE = col(['email', '電郵']), cN = col(['name', '姓名']), cC = col(['cls', 'class', '班別']), cNo = col(['no', '學號']);
  if (cE < 0) return [];
  const get = function (r, c) { return c >= 0 ? String(r[c]).trim() : ''; };
  const out = [];
  for (let i = 1; i < v.length; i++) {
    const e = get(v[i], cE).toLowerCase();
    if (e) out.push({ email: e, name: get(v[i], cN), cls: get(v[i], cC).toUpperCase(), no: get(v[i], cNo) });
  }
  return out;
}

function profileOf_(e) {
  const list = roster_();
  for (let i = 0; i < list.length; i++) if (list[i].email === e) return list[i];
  return null;
}

function apiWhoAmI() {
  const e = me_();
  if (!e) return null;
  const p = profileOf_(e);
  return { uid: e, email: e, name: p && p.name ? p.name : '', teacher: isTeacher_(e) };
}

/* 學生的姓名、班別、學號全部由名單取得；名單中沒有該帳戶時回傳 null */
function apiGetProfile() {
  const p = profileOf_(need_());
  return p ? { name: p.name, cls: p.cls, no: p.no } : null;
}

function apiAddAttempts(list) {
  const e = need_();
  if (!Array.isArray(list) || !list.length) return 0;
  const p = profileOf_(e) || { cls: '', no: '' };
  const rows = list.slice(0, 200).map(function (a) {
    return [
      Number(a.ts) || Date.now(), e, p.cls, p.no,
      String(a.qid || '').slice(0, 20), String(a.unit || '').slice(0, 4), String(a.topic || '').slice(0, 4),
      a.mode === 'test' ? 'test' : 'practice',
      Math.max(-1, Math.min(3, Number(a.choice))), a.correct === true, String(a.testId || '').slice(0, 30)
    ];
  });
  const lock = LockService.getScriptLock();
  lock.waitLock(20000);
  try {
    const sh = sheet_('attempts');
    sh.getRange(sh.getLastRow() + 1, 1, rows.length, ATT_COLS.length).setValues(rows);
  } finally {
    lock.releaseLock();
  }
  return rows.length;
}

function readAttempts_() {
  const v = sheet_('attempts').getDataRange().getValues();
  const out = [];
  for (let i = 1; i < v.length; i++) {
    const r = v[i];
    out.push({
      ts: Number(r[0]), email: String(r[1]), uid: String(r[1]), cls: String(r[2]), no: String(r[3]),
      qid: String(r[4]), unit: String(r[5]), topic: String(r[6]), mode: String(r[7]),
      choice: Number(r[8]), correct: r[9] === true || String(r[9]).toUpperCase() === 'TRUE', testId: String(r[10] || '')
    });
  }
  return out;
}

function apiMyAttempts() {
  const e = need_();
  return readAttempts_().filter(function (a) { return a.email === e; });
}

function apiAllAttempts() {
  const e = need_();
  if (!isTeacher_(e)) throw new Error('只限教師帳戶');
  return readAttempts_();
}

function apiAllUsers() {
  const e = need_();
  if (!isTeacher_(e)) throw new Error('只限教師帳戶');
  return roster_().map(function (p) { return { uid: p.email, email: p.email, name: p.name, cls: p.cls, no: p.no }; });
}
