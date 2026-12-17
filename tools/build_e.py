# 產生 questions-e.js：必修 E 資訊及通訊科技對社會的影響（改編題）。
# 用法：python3 -I tools/build_e.py questions-e.js
import json, sys, sqlite3

QS = []
OK, OKE = '正確。', 'Correct. '
def S(topic, src, zh, en, opts, ans, check=None):
    assert len(opts) == 4 and opts[ans][2].startswith('正確'), zh[:20]
    assert sum(o[2].startswith('正確') for o in opts) == 1, zh[:20]
    if check is not None: assert check, zh[:30]
    QS.append(dict(topic=topic, src=src, ans=ans, zh={'stem': zh, 'opts': [[o[0], o[2]] for o in opts]},
                   en={'stem': en, 'opts': [[o[1], o[3]] for o in opts]}))
def CB(topic, src, fmt, truth, zh, en, items, check=None):
    if check is not None: assert check, zh[:30]
    QS.append(dict(topic=topic, src=src, fmt=fmt, truth=truth,
                   zh={'stem': zh, 'items': [i[0] for i in items], 'itemWhy': [i[2] for i in items]},
                   en={'stem': en, 'items': [i[1] for i in items], 'itemWhy': [i[3] for i in items]}))
c = lambda s: '<code>' + s + '</code>'

# ============================ E(a) 科技創新 ============================
S('a', '', '停車場以相機拍攝進場車輛，電腦自動辨認車牌號碼並開閘。這主要應用了哪種技術？', 'A car park camera photographs arriving cars, and a computer reads the licence plate number automatically and opens the gate. Which technology is mainly used?',
  [('人工智能的圖形識別', 'Pattern recognition in AI', OK + '系統由影像中辨認出車牌上的字符。', OKE + 'The system recognises the characters on the plate from the image.'),
   ('虛擬實境（VR）', 'Virtual reality (VR)', 'VR 讓用戶沉浸在虛擬世界。', 'VR immerses users in a virtual world.'),
   ('3D 打印', '3D printing', '3D 打印用來製作實物。', '3D printing makes physical objects.'),
   ('數碼水印', 'Digital watermarking', '數碼水印用來保護版權。', 'Digital watermarks protect copyright.')], 0)

S('a', '', '學生以平板電腦的相機對準課本上的心臟圖片，屏幕上便在圖片上方顯示可轉動的立體心臟模型。這是甚麼技術？', 'A student points a tablet camera at a picture of a heart in a textbook, and the screen shows a 3D heart model on top of the picture that can be turned. Which technology is this?',
  [('擴增實境（AR）', 'Augmented reality (AR)', OK + 'AR 把數碼資訊疊加在現實環境的影像上。', OKE + 'AR places digital information on top of a view of the real world.'),
   ('虛擬實境（VR）', 'Virtual reality (VR)', 'VR 以完全虛擬的環境取代現實環境。', 'VR replaces the real world with a fully virtual one.'),
   ('3D 打印', '3D printing', '沒有製作實物。', 'No physical object is made.'),
   ('數據科學', 'Data science', '數據科學分析大量數據。', 'Data science analyses large amounts of data.')], 0)

S('a', '', '下列哪項最能說明<b>虛擬實境（VR）</b>的應用？', 'Which of the following best shows an application of <b>virtual reality (VR)</b>?',
  [('機師戴上頭戴式裝置，在模擬的駕駛艙中練習起飛及降落', 'A pilot wears a headset and practises take-off and landing in a simulated cockpit', OK + '用戶沉浸在電腦產生的虛擬環境中並與之互動。', OKE + 'The user is immersed in a computer-generated environment and interacts with it.'),
   ('遊客以手機相機對準景點，屏幕顯示景點介紹', 'A tourist points a phone at a landmark and the screen shows information about it', '這是 AR：資訊疊加在現實影像上。', 'This is AR: information is laid over the real view.'),
   ('工程師以 3D 打印機製作零件原型', 'An engineer makes a prototype part with a 3D printer', '這是 3D 打印。', 'This is 3D printing.'),
   ('商場以感應器統計人流', 'A mall counts visitors with sensors', '這是物聯網及數據分析。', 'This is IoT and data analysis.')], 0)

CB('a', '', 'all3', [1, 2], '下列哪些是 3D 打印的好處？', 'Which of the following are benefits of 3D printing?',
   [('可以快速製作產品原型', 'Prototypes can be made quickly', '正確。', 'Correct.'),
    ('可以按個人需要製作獨特的物件', 'Unique objects can be made for individual needs', '正確：例如度身訂造的義肢。', 'Correct: e.g. custom-made prostheses.'),
    ('大量生產時每件的成本一定比傳統方法低', 'Mass production always costs less per item than traditional methods', '錯誤：大量生產時傳統方法通常較便宜，3D 打印亦較慢。', 'Incorrect: traditional methods are usually cheaper for mass production, and 3D printing is slower.')])

S('a', '', '3D 打印機如何製作物件？', 'How does a 3D printer make an object?',
  [('按電腦模型逐層堆疊材料', 'It builds up material layer by layer from a computer model', OK, OKE.rstrip()),
   ('把一整塊材料切削成形', 'It cuts a solid block of material into shape', '這是傳統的切削加工。', 'This is traditional machining.'),
   ('把影像投射在空氣中', 'It projects images into the air', '這不是 3D 打印。', 'This is not 3D printing.'),
   ('把紙張摺成立體形狀', 'It folds paper into 3D shapes', '這不是 3D 打印。', 'This is not 3D printing.')], 0)

S('a', '〔2025 1B Q4(b)〕', '公司要訓練人工智能系統從監控影像中辨認火警。下列哪項最重要？', 'A company wants to train an AI system to recognise fires in surveillance video. Which of the following is most important?',
  [('收集大量有火及沒有火的不同影像', 'Collect many varied images with and without fire', OK + '樣本要多、要有不同類型，亦要有反例。2025 年考生多答版權或私隱而失分。', OKE + 'Samples must be many and varied, with counter-examples too. In 2025 many candidates wrongly wrote about copyright or privacy.'),
   ('只使用一張高解像度的火警相片', 'Use only one high-resolution photo of a fire', '一張相片不足以訓練系統。', 'One photo is not enough to train a system.'),
   ('只收集沒有火的影像', 'Collect only images without fire', '系統要學會辨認有火的影像。', 'The system must learn what fire looks like.'),
   ('把影像全部轉為黑白', 'Turn all images black and white', '顏色是辨認火的重要特徵。', 'Colour is an important feature for recognising fire.')], 0)

S('a', '', '下列哪項最能說明數據科學的用途？', 'Which of the following best describes a use of data science?',
  [('分析大量購物紀錄以預測銷量', 'Analysing shopping records to predict sales', OK + '從大量數據中找出規律以支援決策。', OKE + 'It finds patterns in large data to support decisions.'),
   ('以打印機列印顧客的發票', 'Printing customers\' invoices', '這只是輸出。', 'This is only output.'),
   ('以防毒軟件掃描公司電腦', 'Scanning office computers for viruses', '這是電腦保安。', 'This is computer security.'),
   ('為伺服器硬碟進行磁碟重組', 'Defragmenting the server\'s hard disk', '這是系統維護。', 'This is system maintenance.')], 0)

S('a', '', '下列哪項<b>不是</b>人工智能的應用？', 'Which of the following is <b>not</b> an application of AI?',
  [('以計算機計算 3 + 5', 'Working out 3 + 5 with a calculator', OK + '按固定規則計算，不涉及模擬人類的智能，例如學習或辨認。', OKE + 'It follows fixed rules and does not imitate human intelligence such as learning or recognition.'),
   ('手機以容貌識別解鎖', 'Unlocking a phone with facial recognition', '容貌識別是 AI 的圖形識別。', 'Facial recognition is AI pattern recognition.'),
   ('把語音即時轉為文字', 'Turning speech into text in real time', '語音識別是 AI 的應用。', 'Speech recognition is an AI application.'),
   ('網上商店按瀏覽紀錄推介產品', 'An online shop recommends products from browsing history', '推介系統以機器學習分析用戶行為。', 'Recommendation systems use machine learning on user behaviour.')], 0)

# ============================ E(b) 健康及道德議題 ============================
S('b', '', '長時間看電腦屏幕可能引致電腦視覺綜合症（CVS）。下列哪項是它的症狀？', 'Looking at a screen for a long time may cause computer vision syndrome (CVS). Which of the following is a symptom?',
  [('眼睛乾澀及視力模糊', 'Dry eyes and blurred vision', OK, OKE.rstrip()),
   ('手腕及手指疼痛', 'Pain in the wrist and fingers', '這是重複性勞損（RSI）。', 'This is repetitive strain injury (RSI).'),
   ('聽力逐漸下降', 'Gradual hearing loss', '這與看屏幕無關。', 'This is not linked to looking at screens.'),
   ('發燒及喉嚨痛', 'Fever and sore throat', '這與看屏幕無關。', 'This is not linked to looking at screens.')], 0)

S('b', '〔2024 1B Q2(d)〕', '文員每天長時間打字，手腕經常疼痛。下列哪項措施最能減低這個問題？', 'A clerk types for long hours every day and often has wrist pain. Which of the following best reduces this problem?',
  [('使用人體工學鍵盤及腕墊', 'Use an ergonomic keyboard and a wrist rest', OK + '手腕疼痛屬重複性勞損（RSI）；措施要針對手腕。只寫「停一停」在公開試不給分。', OKE + 'Wrist pain is RSI, so the measure must target the wrist. Just writing "take a break" scores no marks.'),
   ('把屏幕亮度調至最高', 'Turn the screen brightness to maximum', '這與手腕無關，亦會令眼睛疲勞。', 'This has nothing to do with the wrist and strains the eyes.'),
   ('換上解像度較高的顯示器', 'Use a higher-resolution monitor', '顯示器與手腕勞損無關。', 'The monitor does not affect wrist strain.'),
   ('使用較大的硬碟', 'Use a larger hard disk', '硬碟與健康無關。', 'The hard disk has nothing to do with health.')], 0)

CB('b', '〔2020 1A Q40〕', 'all3', [1, 2], '下列哪些是使用電腦時良好的人體工學設定？', 'Which of the following are good ergonomic settings for using a computer?',
   [('顯示器頂部約與眼睛同高，並可調校角度', 'The top of the monitor is about eye level and its angle can be adjusted', '正確。', 'Correct.'),
    ('椅子的高度可以調校，令雙腳可平放地上', 'The chair height can be adjusted so the feet rest flat on the floor', '正確。', 'Correct.'),
    ('屏幕亮度越高越好', 'The brighter the screen, the better', '錯誤：亮度應配合環境光線，太亮會令眼睛疲勞。', 'Incorrect: brightness should match the room lighting; too bright strains the eyes.')])

S('b', '', '「20-20-20 法則」建議用電腦時怎樣做？', 'What does the "20-20-20 rule" suggest when using a computer?',
  [('每 20 分鐘望向 20 呎外的物件 20 秒', 'Every 20 minutes, look at something 20 feet away for 20 seconds', OK + '讓眼睛放鬆，減低 CVS 的機會。', OKE + 'It lets the eyes relax and lowers the risk of CVS.'),
   ('每 20 分鐘把屏幕亮度降低 20%', 'Lower the screen brightness by 20% every 20 minutes', '這不是 20-20-20 法則。', 'This is not the 20-20-20 rule.'),
   ('每天最多用電腦 20 小時', 'Use a computer for at most 20 hours a day', '這不是 20-20-20 法則。', 'This is not the 20-20-20 rule.'),
   ('屏幕與眼睛保持 20 厘米距離', 'Keep the screen 20 cm from the eyes', '20 厘米太近。', '20 cm is too close.')], 0)

CB('b', '〔2018 1A Q35〕', 'all3', [1, 2], '下列哪些是軟件設計上良好的人體工學做法？', 'Which of the following are good ergonomic practices in software design?',
   [('各頁面使用一致的用戶界面', 'A consistent user interface across pages', '正確。', 'Correct.'),
    ('出錯時顯示清楚的提示訊息', 'Clear messages when something goes wrong', '正確。', 'Correct.'),
    ('盡量使用細小字型以顯示更多內容', 'Using small fonts as much as possible to show more content', '錯誤：字型應可按需要調校。2018 年同類題目只有 49% 考生答對。', 'Incorrect: font size should be adjustable. Only 49% of candidates answered a similar question correctly in 2018.')])

CB('b', '〔2021 1A Q38〕', 'all3', [1, 2], '下列哪些措施有助收窄數碼隔閡？', 'Which of the following measures help narrow the digital divide?',
   [('為低收入家庭的學生提供平板電腦及上網服務', 'Providing tablets and Internet access to students from low-income families', '有助：解決硬件及上網的存取問題。', 'Yes: it solves access to hardware and the Internet.'),
    ('為長者舉辦智能手機使用班', 'Running smartphone classes for the elderly', '有助：提升使用科技的知識。', 'Yes: it improves knowledge of using technology.'),
    ('餐廳改用自助點餐機', 'Restaurants switching to self-service ordering machines', '無助：只提高效率，反而可能令不懂科技的人更難使用。', 'No: it only improves efficiency and may make things harder for people who cannot use technology.')])

S('b', '', '下列哪項是協助視障人士使用電腦的輔助技術？', 'Which of the following is an assistive technology that helps visually impaired people use computers?',
  [('屏幕閱讀器', 'Screen reader', OK + '把屏幕上的文字讀出來。', OKE + 'It reads out the text on the screen.'),
   ('光學滑鼠', 'Optical mouse', '一般滑鼠需要看着屏幕使用。', 'An ordinary mouse needs the user to look at the screen.'),
   ('高解像度顯示器', 'High-resolution monitor', '解像度高對完全失明的人士沒有幫助。', 'Higher resolution does not help people who are blind.'),
   ('防火牆', 'Firewall', '防火牆是保安措施。', 'A firewall is a security measure.')], 0)

S('b', '', '下列哪項是資訊自由的<b>壞處</b>？', 'Which of the following is a <b>drawback</b> of freedom of information?',
  [('大量資訊未經核實', 'Much information is unchecked', OK + '而且來源可能不可靠。', OKE + 'Sources may also be unreliable.'),
   ('可以隨時取得最新資訊', 'Up-to-date information is available at any time', '這是好處。', 'This is a benefit.'),
   ('資訊種類繁多', 'There is a wide variety of information', '這是好處。', 'This is a benefit.'),
   ('很多資訊可以免費取得', 'Much information is free', '這是好處。', 'This is a benefit.')], 0)

CB('b', '〔2022 1A Q37〕', 'all3', [1, 2], '學生沉溺於使用手機，可能出現下列哪些後果？', 'Which of the following may result from a student being addicted to using a mobile phone?',
   [('影響睡眠及學業', 'Poor sleep and schoolwork', '正確。', 'Correct.'),
    ('與家人及朋友疏離', 'Growing distant from family and friends', '正確。', 'Correct.'),
    ('體能得到改善', 'Better physical fitness', '錯誤：長時間使用手機會減少運動。', 'Incorrect: long hours on a phone mean less exercise.')])

S('b', '', '有人在社交媒體公開他人的住址、電話及相片，並煽動其他人滋擾當事人。這屬於甚麼行為？', 'Someone posts another person\'s address, phone number and photos on social media and urges others to harass them. What is this?',
  [('起底', 'Doxxing', OK + '未經同意披露他人的個人資料，可能違法。', OKE + 'It discloses personal data without consent and may be illegal.'),
   ('數碼共融', 'Digital inclusion', '數碼共融是令所有人都可使用科技。', 'Digital inclusion is making technology usable by everyone.'),
   ('資訊素養', 'Information literacy', '資訊素養是有效及合乎道德地使用資訊的能力。', 'Information literacy is the ability to use information well and ethically.'),
   ('數碼水印', 'Digital watermarking', '數碼水印用來保護版權。', 'Digital watermarks protect copyright.')], 0)

S('b', '', '學校以容貌識別系統記錄學生出席。下列哪項是最主要的道德考慮？', 'A school records attendance with a facial recognition system. Which of the following is the main ethical concern?',
  [('容貌數據外洩，影響私隱', 'Facial data leaks, harming privacy', OK + '容貌是不能更改的個人資料，外洩後影響深遠。', OKE + 'A face is personal data that cannot be changed, so a leak has lasting effects.'),
   ('系統會令學生的視力下降', 'The system will harm students\' eyesight', '容貌識別不會影響視力。', 'Facial recognition does not affect eyesight.'),
   ('系統一定比人手點名慢', 'The system must be slower than taking attendance by hand', '這不是道德問題，而且一般較快。', 'This is not an ethical issue, and it is usually faster.'),
   ('系統會增加電子廢物', 'The system will create e-waste', '這不是最主要的考慮。', 'This is not the main concern.')], 0)

# ============================ E(c) 知識產權 ============================
S('c', '〔2023 1B Q1(d)(ii)〕', '子晴畫了一幅畫並上載到網上。她的作品甚麼時候受版權保護？', 'Tsz-ching draws a picture and uploads it online. When is her work protected by copyright?',
  [('作品完成時便自動受保護', 'Automatically, as soon as the work is created', OK + '版權在作品創作完成後自動產生，不需要註冊。', OKE + 'Copyright arises automatically when the work is created; no registration is needed.'),
   ('向知識產權署註冊後', 'After registering with the Intellectual Property Department', '版權不需要註冊；需要註冊的是商標、專利、外觀設計等。', 'Copyright needs no registration; trademarks, patents and designs do.'),
   ('加上 © 符號後', 'After adding the © symbol', '© 只是提醒他人，沒有 © 亦受保護。', '© is only a reminder; the work is protected without it.'),
   ('作品被出售後', 'After the work is sold', '版權與作品是否出售無關。', 'Copyright does not depend on selling the work.')], 0)

S('c', '〔2019 1B Q2(b)(iii)〕', '志明想在學會網站使用一張網上找到的相片。他應該怎樣做才合法？', 'Chi-ming wants to use a photo he found online on his club\'s website. What should he do to use it legally?',
  [('取得版權擁有者的許可', 'Get permission from the copyright owner', OK + '只是「通知」或「詢問」擁有者在公開試不給分，須取得同意。', OKE + 'Merely "informing" or "asking" the owner scores no marks; permission must be obtained.'),
   ('通知版權擁有者會使用相片', 'Tell the copyright owner he will use the photo', '通知不等於取得同意。', 'Telling is not the same as getting permission.'),
   ('把相片稍為修改後使用', 'Change the photo slightly before using it', '修改他人作品仍需許可。', 'Changing someone\'s work still needs permission.'),
   ('只在網站上使用，不用作商業用途', 'Use it only on the website, not for business', '非商業用途亦可能侵犯版權。', 'Non-commercial use can still infringe copyright.')], 0)

CB('c', '〔2024 1A Q38〕', 'all3', [1, 2], '下列有關開放源碼軟件的描述，哪些正確？', 'Which of the following about open-source software are correct?',
   [('用戶可以取得及修改源碼', 'Users can get and modify the source code', '正確。', 'Correct.'),
    ('修改後的軟件可以再發佈', 'Modified software can be redistributed', '正確。', 'Correct.'),
    ('開發者有責任提供更新及技術支援', 'The developer is obliged to provide updates and technical support', '錯誤：開放源碼軟件的支援通常有限或沒有。', 'Incorrect: open-source software usually has limited or no support.')])

CB('c', '〔2026 1B Q9(d)〕', 'pick2of3', [1], '一間公司把自己開發的軟件以開放源碼方式發佈。從<b>公司</b>的角度看，下列哪項／些是好處？', 'A company releases its own software as open source. From the <b>company\'s</b> point of view, which of the following is/are benefits?',
   [('可以借助用戶社群找出及修正錯誤', 'The user community can help find and fix bugs', '正確。', 'Correct.'),
    ('可以向每位用戶收取許可證費用', 'It can charge every user a licence fee', '錯誤：開放源碼軟件難以靠許可證收費，這是壞處。', 'Incorrect: open-source software is hard to charge licence fees for; this is a drawback.'),
    ('競爭對手可以免費取得及修改源碼', 'Competitors can get and modify the source code for free', '錯誤：這是公司要承受的風險。2026 年考生多只從一般角度作答而失分。', 'Incorrect: this is a risk to the company. In 2026 many candidates answered only in general terms and lost marks.')])

S('c', '〔2016 1A Q39〕', '下列哪項描述<b>共享軟件</b>？', 'Which of the following describes <b>shareware</b>?',
  [('可免費試用，之後須付費才可繼續使用', 'Free to try, then must be paid for to keep using', OK + '試用版亦可能只提供部分功能。', OKE + 'A trial may also offer only some features.'),
   ('可以取得源碼並自由修改及發佈', 'Its source code can be changed and shared freely', '這是開放源碼軟件。', 'This is open-source software.'),
   ('永遠免費，但不提供源碼', 'It is always free but its source code is not provided', '這是免費軟件。', 'This is freeware.'),
   ('必須先購買許可證才可以使用', 'A licence must be bought before it can be used at all', '這是版權（商業）軟件。', 'This is proprietary (commercial) software.')], 0)

S('c', '〔2022 1B Q1(d)〕', '開放源碼軟件與免費軟件最主要的分別是甚麼？', 'What is the main difference between open-source software and freeware?',
  [('開放源碼軟件的源代碼可被查看、修改及再發佈', 'The source code of open-source software can be viewed, changed and redistributed', OK + '答案必須提到「源代碼」，只寫「軟件可被修改」在公開試不給分。', OKE + 'The answer must mention "source code"; just "the software can be changed" scores no marks.'),
   ('只有開放源碼軟件是免費的', 'Only open-source software is free', '兩者一般都可免費使用。', 'Both are usually free to use.'),
   ('免費軟件一定沒有版權', 'Freeware has no copyright', '免費軟件同樣受版權保護。', 'Freeware is also protected by copyright.'),
   ('開放源碼軟件只可在 Linux 上使用', 'Open-source software only runs on Linux', '開放源碼軟件可在不同平台使用。', 'Open-source software runs on many platforms.')], 0)

S('c', '', '學校電腦室有 40 部電腦，要合法安裝同一套繪圖軟件。應購買哪種許可證最合適？', 'A school computer room has 40 computers that need the same drawing software installed legally. Which licence is most suitable?',
  [('站戶（多用戶）許可證', 'Site (multi-user) licence', OK + '一個許可證容許在指定地點的多部電腦使用。', OKE + 'One licence covers many computers at a given site.'),
   ('一個單用戶許可證', 'One single-user licence', '單用戶許可證只可在一部電腦使用。', 'A single-user licence covers one computer only.'),
   ('不需要許可證，因為用於教育', 'No licence is needed because it is for education', '教育用途亦須取得許可。', 'Educational use still needs a licence.'),
   ('下載共享軟件的試用版，試用期後繼續使用', 'Download a shareware trial and keep using it after the trial ends', '試用期後未付費繼續使用屬侵權。', 'Using it after the trial without paying is infringement.')], 0)

S('c', '', '攝影師在相片中加入肉眼看不見的版權資訊，以便日後證明相片屬於自己。這是甚麼技術？', 'A photographer embeds copyright information that cannot be seen into her photos, so she can later prove they are hers. What is this?',
  [('數碼水印', 'Digital watermark', OK, OKE.rstrip()),
   ('數據壓縮', 'Data compression', '壓縮用來縮小檔案。', 'Compression makes files smaller.'),
   ('奇偶檢測', 'Parity check', '奇偶檢測偵測傳輸錯誤。', 'A parity check detects transmission errors.'),
   ('防火牆', 'Firewall', '防火牆過濾網絡流量。', 'A firewall filters network traffic.')], 0)

S('c', '', '一間公司為自己的標誌申請保護，防止其他商戶使用相同的標誌。這屬於哪種知識產權？', 'A company protects its logo so that other businesses cannot use the same logo. Which kind of intellectual property is this?',
  [('商標', 'Trademark', OK + '商標用來識別不同商戶的產品及服務。', OKE + 'A trademark identifies the goods and services of a business.'),
   ('專利', 'Patent', '專利保護發明。', 'A patent protects inventions.'),
   ('註冊外觀設計', 'Registered design', '註冊外觀設計保護產品的外觀。', 'A registered design protects the look of a product.'),
   ('共享軟件', 'Shareware', '共享軟件是軟件類別。', 'Shareware is a type of software.')], 0)

S('c', '', '在香港，哪個部門負責就侵犯版權的行為採取執法行動？', 'In Hong Kong, which department takes enforcement action against copyright infringement?',
  [('香港海關', 'Customs and Excise Department', OK + '知識產權署則負責註冊及政策。', OKE + 'The Intellectual Property Department handles registration and policy.'),
   ('個人資料私隱專員公署', 'Office of the Privacy Commissioner for Personal Data', '私隱專員公署負責個人資料私隱。', 'The PCPD handles personal data privacy.'),
   ('教育局', 'Education Bureau', '教育局負責教育政策。', 'The Education Bureau handles education policy.'),
   ('通訊事務管理局辦公室', 'Office of the Communications Authority', '通訊辦負責電訊及廣播。', 'OFCA handles telecommunications and broadcasting.')], 0)

CB('c', '〔2025 1A Q40〕', 'all3', [1, 2], '下列哪些行為侵犯知識產權？', 'Which of the following infringe intellectual property rights?',
   [('下載盜版電影', 'Downloading pirated films', '正確。', 'Correct.'),
    ('把電視節目片段上載到影片分享網站', 'Uploading clips of TV programmes to a video-sharing site', '正確。', 'Correct.'),
    ('購買正版軟件並安裝在自己的電腦', 'Buying genuine software and installing it on one\'s own computer', '錯誤：這是合法使用。', 'Incorrect: this is legal use.')])

CB('c', '〔2024 1A Q37〕', 'pick2of3', [2], '阿玲是一名作曲家，她把自己創作的歌曲分享給阿傑。下列哪項／些行為很可能侵犯<b>阿玲</b>的知識產權？', 'Ling is a composer and shares her songs with Kit. Which of the following will probably infringe <b>Ling\'s</b> intellectual property rights?',
   [('阿玲把歌曲上載到自己的網站', 'Ling uploads the songs to her own website', '錯誤：作者自己發佈作品沒有侵權。', 'Incorrect: the author publishing her own work infringes nothing.'),
    ('阿傑把歌曲在網上出售', 'Kit sells the songs online', '正確：未經許可出售他人作品。', 'Correct: he sells someone else\'s work without permission.'),
    ('阿傑以盜版軟件剪輯這些歌曲', 'Kit edits the songs with pirated software', '錯誤：這侵犯的是軟件商的知識產權，不是阿玲的。2024 年同類題目只有 40% 考生答對。', 'Incorrect: this infringes the software company\'s rights, not Ling\'s. Only 40% of candidates answered a similar question correctly in 2024.')])

S('c', '', '學生在專題報告中引用了網上文章的內容。他應該怎樣做？', 'A student quotes content from an online article in a project report. What should he do?',
  [('註明資料的出處', 'Cite the source of the information', OK + '養成註明出處的習慣，避免抄襲。', OKE + 'Citing sources avoids plagiarism.'),
   ('把文章的字眼改得完全不同，便不用註明出處', 'Reword the article so it need not be cited', '改寫他人的意念仍應註明出處。', 'Paraphrased ideas should still be cited.'),
   ('只在報告最後寫「資料來自互聯網」', 'Just write "information from the Internet" at the end', '要寫明具體的來源。', 'The specific source must be given.'),
   ('因為是網上資料，所以不用註明', 'No citation is needed because it is online', '網上資料同樣受版權保護。', 'Online material is also protected by copyright.')], 0)

# ============================ 輸出 ============================
cnt = {}
out = []
for qd in QS:
    t = qd['topic']; cnt[t] = cnt.get(t, 0) + 1
    o = {'id': 'E-%s-%02d' % (t, cnt[t]), 'topic': t, 'src': qd['src'], 'unit': 'E'}
    for k in ('ans', 'fmt', 'truth'):
        if k in qd: o[k] = qd[k]
    o['zh'] = qd['zh']; o['en'] = qd['en']
    out.append(o)
head = '''/* 必修 E 資訊及通訊科技對社會的影響：MC 題庫（%d 題，不分難度）
   由 tools/build_e.py 產生。欄位與 questions-c.js 相同。 */
window.QBANK = window.QBANK || [];
window.QBANK.push(
''' % len(out)
open(sys.argv[1], 'w', encoding='utf-8').write(head + ',\n'.join(json.dumps(o, ensure_ascii=False, separators=(',', ':')) for o in out) + '\n);\n')
print(len(out), cnt, file=sys.stderr)
