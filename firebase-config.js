/* Firebase 設定：按 README「以 Firebase 部署」的步驟填寫。
   config 由 Firebase 主控台 → 專案設定 → 一般 → 你的應用程式 → SDK 設定（Config）複製。
   這些值本身是公開的（會在瀏覽器中看到），真正的存取限制在 firestore.rules。
   config 留空（apiKey 為空字串）時，平台會以示範模式運作。 */
window.FIREBASE_SETUP = {
  config: {
    apiKey: "",
    authDomain: "",
    projectId: "",
    storageBucket: "",
    messagingSenderId: "",
    appId: ""
  },
  // 學校 Google 帳戶的網域（電郵 @ 後面的部分）
  schoolDomain: "school.edu.hk",
  // 教師帳戶（會看到「教師統計」分頁）；必須與 firestore.rules 的名單相同
  teacherEmails: [
    "teacher@school.edu.hk"
  ]
};
