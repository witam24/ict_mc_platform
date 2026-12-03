# HKDSE ICT MC 練習平台

高中 ICT 多項選擇題練習平台。學生以學校 Google 帳戶登入，按課題及難度（簡單／中等／困難）練習，作答紀錄存於 Firebase，教師可以看全班的答對率及各選項的分佈。

目前題庫：**必修 C 互聯網及其應用，48 題**（C(a)–C(d) 每個課題各難度 4 題），中英對照。

## 功能

| 分頁 | 內容 |
|---|---|
| 1 練習 | 揀課題、難度、題數；每答一題即顯示答案及每個選項的解釋；未做過的題目優先出現 |
| 2 測驗 | 限時（每題 1.5 分鐘，與卷一甲部相同）；約三成簡單、四成中等、三成困難；交卷後逐題檢討 |
| 3 錯題本 | 最近一次答錯的題目；重做答對後自動移出 |
| 4 我的進度 | 各課題 × 難度的答對率、已做題數、測驗紀錄；修改班別及學號 |
| 5 教師統計 | 只有教師帳戶看到：按班別、課題、模式篩選；題目按答對率排列並顯示 A–D 選擇比例；學生表現及最弱課題；匯出 CSV |

## 檔案

| 檔案 | 用途 |
|---|---|
| `index.html` | 網頁及樣式 |
| `app.js` | 介面、登入及數據處理 |
| `firebase-config.js` | **需要修改**：Firebase 設定、學校網域、教師電郵 |
| `questions-c.js` | 必修 C 題庫 |
| `firestore.rules` | **需要修改**：Firestore 保安規則 |
| `firebase.json` | Firebase Hosting 設定 |

`firebase-config.js` 的 `firebase` 保持 `null` 時，平台以**示範模式**運作：不用登入，紀錄只存於該瀏覽器，可用來先試用介面。

## 設定步驟

### 1. 建立 Firebase 專案
1. 最好用**學校的 Google Workspace 教師帳戶**登入 <https://console.firebase.google.com>（這樣 OAuth 同意畫面可設為「內部」，只限學校帳戶）。
2. 「新增專案」→ 輸入名稱（例如 `ict-mc`）→ 可以不啟用 Google Analytics。免費的 Spark 方案已足夠。

### 2. 加入網頁應用程式
1. 專案總覽 → 按 `</>`（網頁）→ 輸入暱稱 → 註冊。
2. 複製顯示的 `firebaseConfig`，貼到 `firebase-config.js` 的 `firebase:`（取代 `null`）。
3. 同時修改 `schoolDomain`（例如 `stc.edu.hk`）及 `teacherEmails`。

### 3. 啟用 Google 登入
建構 → Authentication → 開始使用 → Sign-in method → Google → 啟用 → 儲存。

### 4. 建立 Firestore 數據庫
1. 建構 → Firestore Database → 建立資料庫。
2. 位置建議揀 `asia-east2`（香港）。
3. 以「正式版模式」建立。
4. 到「規則」分頁，貼上 `firestore.rules` 的內容，並修改：
   - `school[.]edu[.]hk` → 學校網域（點號寫成 `[.]`）
   - `teacher@school.edu.hk` → 教師電郵（與 `firebase-config.js` 相同）
5. 按「發布」。

### 5. 放上網
**方法 A：Firebase Hosting（建議）**
```bash
npm install -g firebase-tools
firebase login
firebase use --add      # 揀剛建立的專案
firebase deploy         # 同時部署網頁及 firestore.rules
```
網址：`https://<專案ID>.web.app`

**方法 B：GitHub Pages**
1. 本 repo → Settings → Pages → Deploy from a branch → `main`、`/ (root)` → Save。
2. 網址：`https://witam24.github.io/ict_mc_platform/`
3. 回到 Firebase：Authentication → 設定 → 已授權網域 → 新增 `witam24.github.io`。
4. 注意：有些瀏覽器（例如 iPhone Safari）在 GitHub Pages 上用彈出視窗登入可能較不穩定，如遇問題請改用方法 A。

### 6. 請學校 IT 管理員設定（重要）
如果學生帳戶在 Google 管理控制台被標記為**未滿 18 歲**，未經設定的第三方應用程式會被封鎖。學生第一次登入時可能看到「需要管理員審查」。請 IT 管理員：
- 管理控制台 → 安全性 → 存取權和資料控制 → API 控制項 → 應用程式存取權控制 → 把這個應用程式（Firebase 專案的 OAuth 用戶端）設為「信任」，或處理學生提出的存取要求。
- 學校須按需要取得家長同意（Google 的規定）。

## 新增題目
在 `questions-*.js` 加入題目物件（格式見檔案開首的說明）。新增其他單元時：
1. 建立 `questions-a.js` 等新檔案，並在 `index.html` 加入 `<script src="questions-a.js"></script>`。
2. 在 `app.js` 的 `UNITS` 加入該單元及課題名稱。

組合題只需填寫 `fmt` 及 `truth`，答案及每個選項的解釋由程式自動產生。

## 數據及私隱
- 只儲存學校電郵、班別、學號及作答紀錄（題號、所選答案、對錯、時間）。
- 學生只可讀取自己的紀錄，不能修改或刪除；只有 `firestore.rules` 列明的教師可讀取全部紀錄。
- 題庫存於網頁檔案，懂得查看原始碼的學生可以看到答案；平台用於練習，不宜作正式評估。
