# HKDSE ICT MC 練習平台

高中 ICT 多項選擇題練習平台，以 **Google Apps Script** 運作：學生用學校 Google 帳戶開啟連結即可使用，作答紀錄存於教師雲端硬碟內的 Google 試算表，教師可以看全班的答對率及各選項的分佈。

目前題庫：**224 題**，不分難度，中英對照。
- **必修 C 互聯網及其應用，106 題**（C(a) 33、C(b) 20、C(c) 15、C(d) 38）
- **必修 D 計算思維與程式編寫，118 題**（D(a) 13、D(b) 40、D(c) 36、D(d) 29）：程式以 Python 為主，「重複…直至」等題目用公開試式偽代碼；不涉及嵌套循環、break、try-except 等課程以外的內容。所有追蹤及輸出題的答案已實際執行程式核對（見 `tools/build_d.py`）。

題目參考課程學習重點、教科書，以及卷一甲部和卷一乙部的考核內容。每個選項都是「必定正確」或「必定錯誤」，錯誤選項以公開試常見錯誤概念設計，並避免正確答案總是最長的選項。

## 功能

| 分頁 | 內容 |
|---|---|
| 1 練習 | 按單元揀課題（每次開啟都不預先選取；單元標題的方格可一次選取整個單元）及題數；選好答案後按「確定」，才顯示答案及每個選項的解釋；未做過的題目優先出現 |
| 2 測驗 | 限時（每題 1.5 分鐘，與卷一甲部相同）；從所選課題隨機抽題；交卷後顯示各課題得分及逐題檢討；測驗期間按其他分頁會先提示「離開會結束測驗」，確定後立即交卷；切換到其他瀏覽器分頁或程式不受影響；關閉或重新載入頁面時瀏覽器會先詢問 |
| 3 錯題本 | 最近一次答錯的題目；重做答對後自動移出 |
| 4 題目圖鑑 | 頂部有「全部」及各單元的按鈕（顯示已收集數目），可只顯示某一單元；按單元及課題列出全部題目：曾經答對的題目才解鎖，顯示題號及題幹開首，按下可重溫題目、答案及解釋；答錯或未做過的題目以「?」顯示，不顯示答案（答錯過的另標「未答對」） |
| 5 我的進度 | 各課題的作答次數、答對率、做過的題目；測驗紀錄 |
| 6 教師統計 | 只有教師帳戶看到：按班別、課題、模式篩選；題目按答對率排列並顯示 A–D 選擇比例；學生表現（班別、學號、姓名）及最弱課題；匯出 CSV |

## 檔案

| 檔案 | 用途 |
|---|---|
| `firebase-config.js` | **Firebase 設定**：貼上 Firebase 專案的 config，並填寫學校網域及教師電郵 |
| `firestore.rules` | **Firestore 存取權限**：只准學校帳戶存取；學生只可讀寫自己的紀錄；**需要修改**學校網域及教師電郵 |
| `firebase.json` | Firebase Hosting 設定（只在用 Firebase Hosting 時需要） |
| `gas/Code.gs` | （備用）**貼到 Apps Script**：伺服器端程式；**需要修改**學校網域及教師電郵 |
| `gas/Index.html` | （備用）**貼到 Apps Script**：整個網頁（已合併樣式、題庫及程式） |
| `gas/appsscript.json` | Apps Script 專案設定（可選） |
| `index.html`、`app.js`、`questions-c.js`、`questions-d.js` | 網頁本身。`firebase-config.js` 已填寫時以 Firebase 運作；未填寫時以**示範模式**運作（不用登入，紀錄只存於該瀏覽器） |
| `tools/build_gas.py` | 修改原始檔後，重新產生 `gas/Index.html` |
| `tools/build_d.py` | 必修 D 題庫的原始資料；執行 `python3 tools/build_d.py questions-d.js` 會核對所有程式題的答案並產生 `questions-d.js` |

## 以 Firebase 部署（建議，約 20 分鐘）

用**個人 Google 帳戶**建立 Firebase 專案（免費 Spark 計劃，不用信用卡），登入則限制為學校網域的帳戶。

### 1. 建立 Firebase 專案
1. 以個人帳戶打開 <https://console.firebase.google.com> → **新增專案**。專案 ID 會成為網址的一部分（例如 `stc-ict-mc` → `https://stc-ict-mc.web.app`），宜短而易記。Google Analytics 可以不啟用。
2. **Build → Authentication → 開始使用 → Sign-in method → Google → 啟用**，填寫支援電郵後儲存。
3. **Build → Firestore Database → 建立資料庫** → 選 **正式版模式（production mode）**，位置選 `asia-east2 (Hong Kong)`。
4. **專案設定（齒輪）→ 一般 → 你的應用程式 → 網頁（`</>`）** → 註冊應用程式（不用勾選 Hosting），複製顯示的 `firebaseConfig`。

### 2. 修改設定並上傳到 GitHub
1. `firebase-config.js`：把 `firebaseConfig` 的六個值貼到 `config`；`schoolDomain` 填學校網域（例如 `stc.edu.hk`）；`teacherEmails` 填教師的學校電郵。這些值本身是公開的，可以放在公開的 repo。
2. `firestore.rules`：修改 `emailInSchool()` 內的網域（點號寫成 `[.]`，例如 `stc[.]edu[.]hk`）及 `isTeacher()` 內的教師電郵。
3. 回到 Firebase 主控台 **Firestore Database → 規則（Rules）**，刪除原有內容，貼上 `firestore.rules` 的全部內容 → **發布**。

### 3. 放上網（二選一）
- **GitHub Pages（最簡單，不用安裝任何程式）**：repo 的 **Settings → Pages → Build and deployment** 揀 **Deploy from a branch**，分支 `main`、資料夾 `/ (root)` → Save。約一分鐘後網址是 `https://witam24.github.io/ict_mc_platform/`。然後在 Firebase **Authentication → 設定 → 已授權的網域** 加入 `witam24.github.io`。
- **Firebase Hosting（網址較短）**：電腦需安裝 Node.js，然後在 repo 資料夾執行 `npm install -g firebase-tools`、`firebase login`、`firebase use --add`（揀你的專案）、`firebase deploy`。網址是 `https://專案ID.web.app`，已自動授權，不用另外加網域。

### 4. 上載學生名單
以教師帳戶登入 → **教師統計** 分頁最底的「學生名單」：由試算表複製四欄（電郵、姓名、班別、學號）貼上 → **上載名單**。學生登入後頁頂只顯示姓名；名單中沒有的學生仍可使用，但會看到提示。

### 更新平台或題庫
- GitHub Pages：把修改推送到 `main`，約一分鐘後自動更新。
- Firebase Hosting：推送後再執行一次 `firebase deploy`。
- 網頁的程式檔已加上版本號，學生重新載入便會用新版本。

### 常見問題（Firebase）
- **學生按登入後出現「此應用程式已被封鎖」或「存取遭拒」**：學校 Google Workspace 管理員限制了第三方應用程式存取學校帳戶。請 IT 同事在 **管理控制台 → 安全性 → API 控制項 → 應用程式存取權控管** 把這個 Firebase 應用程式設為「信任」，或容許學生帳戶登入未設定的第三方應用程式。
- **學生看到「只接受 @… 的學校帳戶」**：學生用了私人帳戶登入。請按登入後在帳戶選擇畫面揀學校帳戶。
- **登入視窗沒有出現**：瀏覽器封鎖了彈出式視窗，平台會改為轉頁登入；如仍不成功，請允許該網站的彈出式視窗。
- **教師看不到「教師統計」或讀取失敗**：檢查 `firebase-config.js` 的 `teacherEmails` 及 `firestore.rules` 的 `isTeacher()` 是否都有你的電郵，並已在主控台**發布**規則。
- **免費額度**：Spark 計劃每日 50,000 次讀取及 20,000 次寫入。每次交答案寫入 1 次；學生登入約讀取 2 次；教師開啟統計讀取的次數約等於學生人數。一般學校使用遠低於上限。
- **非學校帳戶能否登入**：Google 登入本身無法完全阻止私人帳戶完成登入，但平台會立即把它登出，而 `firestore.rules` 亦會拒絕它讀寫任何數據。

## 以 Google Apps Script 部署（備用）

如學校帳戶可以使用 Apps Script，亦可以按以下步驟部署；`gas/Index.html` 不包含 Firebase 部分。

### 部署步驟（約 10 分鐘）

1. 以學校教師帳戶打開 <https://script.google.com> → **新專案**，把專案命名為「ICT MC 練習平台」。
2. 把預設的 `程式碼.gs` 內容全部刪除，貼上 `gas/Code.gs` 的內容，然後修改最上面兩項：
   ```js
   const SCHOOL_DOMAIN = 'stc.edu.hk';            // 學校網域
   const TEACHER_EMAILS = ['chan@stc.edu.hk'];     // 教師電郵，可列出多個
   ```
3. 左邊「檔案」旁按 **＋ → HTML**，檔案名稱輸入 `Index`（不用輸入 .html），刪除預設內容，貼上 `gas/Index.html` 的全部內容。
4. 按 **儲存**。
5. （建議）在上方函式選單揀 `setup` → **執行** → 按指示授權。執行記錄會顯示作答紀錄試算表的連結（試算表名為「ICT MC 練習平台紀錄」）。
6. 右上角 **部署 → 新增部署作業** → 齒輪揀 **網頁應用程式**：
   - 執行身分：**我**
   - 誰可以存取：**「學校網域」內的所有使用者**
7. 按 **部署**，複製「網頁應用程式網址」（以 `/exec` 結尾），經 Google Classroom 等發給學生。
8. **貼上學生名單**：打開試算表「ICT MC 練習平台紀錄」的 `users` 工作表，第一行標題保持為 `email | name | cls | no`，由第二行起每個學生一行（學校電郵、姓名、班別、學號）。可以由 WebSAMS 或學校電郵清單整理後直接貼上。

> 學生**不用輸入任何資料**：平台按登入的學校帳戶電郵對照名單，頁頂只顯示學生姓名。班別及學號只用於教師統計。名單中找不到的帳戶仍可使用（作答紀錄照樣儲存），但會看到「請通知老師」的提示；把該學生加入名單後，教師統計會自動顯示其班別及姓名，包括之前的紀錄。教師帳戶（列在 `TEACHER_EMAILS`）會多一個「教師統計」分頁。
>
> 每年升班時，只需更新 `users` 工作表的班別及學號。

### 更新平台或題庫（Apps Script）
1. 用新的 `gas/Index.html`（或 `gas/Code.gs`）取代 Apps Script 內的檔案並儲存。
2. **部署 → 管理部署作業** → 按鉛筆圖示 → 版本揀 **新版本** → **部署**。網址保持不變。

### 常見問題（Apps Script）
- **學生看到「請以學校 Google 帳戶開啟」**：瀏覽器同時登入了多個 Google 帳戶時，Apps Script 可能用了非學校帳戶。請學生登出其他帳戶，或用無痕視窗只登入學校帳戶。
- **學生看到「名單中找不到你的帳戶」**：檢查 `users` 工作表的電郵是否與學生的學校帳戶完全相同（大小寫不影響）。
- **之前已部署舊版本**：舊版的 `users` 工作表標題是 `email | cls | no | updated`。請把標題改為 `email | name | cls | no`，再貼上學生名單。
- **教師看不到「教師統計」**：檢查 `TEACHER_EMAILS` 的電郵是否正確，修改後要按「管理部署作業」部署新版本。
- **紀錄存在哪裏**：教師雲端硬碟內的試算表「ICT MC 練習平台紀錄」，有 `attempts`（作答紀錄）及 `users`（學生名單）兩個工作表。請勿更改 `attempts` 的欄位次序；`users` 按第一行標題讀取（亦接受中文標題 `電郵 | 姓名 | 班別 | 學號`）。

## 新增題目或單元
1. 在 `questions-*.js` 加入題目物件（格式見檔案開首的說明）。新增單元時建立新的題庫檔（如 `questions-a.js`），在 `index.html` 加入對應的 `<script>`，並在 `app.js` 的 `UNITS` 加入單元及課題名稱。練習、測驗的課題選擇及題目圖鑑會自動按單元分組顯示（只顯示已有題目的單元）。
2. Firebase：推送到 GitHub（如用 Firebase Hosting 再執行 `firebase deploy`）。Apps Script：執行 `python3 tools/build_gas.py .` 重新產生 `gas/Index.html`，再按上面「更新」步驟部署。

組合題只需填寫 `fmt` 及 `truth`，答案及每個選項的解釋由程式自動產生。

## 數據及私隱
- 只儲存學校電郵、姓名、班別、學號（由教師上載的名單）及作答紀錄（題號、所選答案、對錯、時間）。Firebase 版存於教師個人帳戶的 Firebase 專案（Firestore，香港數據中心）；Apps Script 版存於教師的學校雲端硬碟。
- 學生的電郵由 Google 帳戶取得，學生不能冒認他人；學生只可讀寫自己的紀錄，只有教師名單內的帳戶可讀取全部紀錄及修改學生名單。
- 數據存於個人帳戶的專案，請先確認符合學校處理學生個人資料的指引；學年完結後可在 Firestore 刪除 `progress` 及 `roster`。
- 題庫存於網頁內，懂得查看原始碼的學生可以看到答案；平台用於練習，不宜作正式評估。
