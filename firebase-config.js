/* ===== 平台設定（只需修改這個檔案） =====
   firebase：在 Firebase 主控台「專案設定 → 一般 → 你的應用程式」複製網頁應用程式的設定，
             貼在下面取代 null。保持 null 時，平台以「示範模式」運作：不用登入，紀錄只存於該瀏覽器。
   schoolDomain：學校 Google 帳戶的網域（電郵 @ 後面的部分），只有這個網域的帳戶可以登入。
   teacherEmails：可以看「教師統計」的教師電郵。這裏只控制介面；
                  真正的權限由 firestore.rules 控制，兩處都要填寫相同的教師電郵。
*/
window.APP_CONFIG = {
  firebase: null,
  /* 例子：
  firebase: {
    apiKey: "AIza…",
    authDomain: "ict-mc-xxxx.firebaseapp.com",
    projectId: "ict-mc-xxxx",
    storageBucket: "ict-mc-xxxx.appspot.com",
    messagingSenderId: "1234567890",
    appId: "1:1234567890:web:abcdef"
  },
  */
  schoolDomain: "school.edu.hk",
  teacherEmails: ["teacher@school.edu.hk"],
  firebaseVersion: "10.12.2"
};
