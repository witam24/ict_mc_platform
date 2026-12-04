# 產生 questions-dse.js：HKDSE 卷一甲部答對率低於 50% 的原題（只收必修 C、D 課題），不作改寫。
# 題目、選項按考評局中英文試卷原文；解說為本平台撰寫。答對率取自各年「答案／評卷參考」。
import json, sys

QS = []
def S(unit, topic, year, no, rate, zh, en, opts, ans, code=None, codeEn=None):
    """單一答案題。opts: [(zh, en, zhWhy, enWhy)]"""
    QS.append(dict(unit=unit, topic=topic, year=year, no=no, rate=rate, zh=zh, en=en, opts=opts, ans=ans, code=code, codeEn=codeEn))
def CB(unit, topic, year, no, rate, sets, truth, zh, en, items, code=None, codeEn=None):
    """組合題。sets: 試卷上 A–D 的組合；items: [(zh, en, zhWhy, enWhy)]"""
    QS.append(dict(unit=unit, topic=topic, year=year, no=no, rate=rate, sets=sets, truth=truth, zh=zh, en=en, items=items, code=code, codeEn=codeEn))
ALL3 = [[1, 2], [1, 3], [2, 3], [1, 2, 3]]
P2O3 = [[1], [2], [1, 3], [2, 3]]
OK, OKE = '正確。', 'Correct. '
Y, YE, N, NE = '正確：', 'Correct: ', '錯誤：', 'Incorrect: '

# ============================ 必修 C ============================
S('C', 'c', 2013, 26, 27, '某公司開發一個內部電郵系統。此系統的電郵採用 HTML 制式而非純文字，原因是',
  'A company develops an internal email system. It adopts HTML format instead of plain text for the email because',
  [('電郵檔案較細。', 'the email size is smaller.', 'HTML 電郵包含標籤，通常比純文字大。', 'HTML email contains tags, so it is usually larger than plain text.'),
   ('瀏覽器能開啟這電郵。', 'browsers can open the email.', '純文字電郵同樣可以用瀏覽器開啟，這不是採用 HTML 的原因。', 'Plain-text email can also be opened in a browser, so this is not the reason.'),
   ('可採用格式化文字。', 'text formatting can be applied.', OK + 'HTML 電郵可以使用字型、顏色、粗體、圖像等格式。', OKE + 'HTML email can use fonts, colours, bold text, images and other formatting.'),
   ('能使用 POP 電郵協定。', 'the POP protocol can be used.', 'POP 用來收取電郵，與電郵是否 HTML 制式無關。', 'POP is for receiving email and does not depend on the email format.')], 2)

CB('C', 'a', 2013, 29, 37, [[1, 2], [3, 4], [1, 2, 4], [2, 3, 4]], [1, 2], '以下哪些是交換器的功能？', 'Which of the following is a function of a switch?',
   [('連接電腦成爲 LAN。', 'Connects computers to form a LAN.', Y + '交換器把電腦連接成區域網絡。', YE + 'a switch connects computers into a LAN.'),
    ('管理網絡上的信息傳輸。', 'Controls the network traffic in a network.', Y + '交換器按 MAC 位址把數據只送往目的地裝置。', YE + 'a switch sends data only to the destination device by MAC address.'),
    ('把兩個網絡連接。', 'Joins two networks.', N + '連接兩個不同網絡要用路由器。', NE + 'a router is needed to join two different networks.'),
    ('連接 LAN 至互聯網。', 'Connects a LAN to the Internet.', N + '這是路由器的功能。', NE + 'this is what a router does.')])

CB('C', 'c', 2015, 19, 47, ALL3, [2, 3], '小麗以 HTML 格式而非文本格式建構了一個檔案。為什麼？', 'Mary creates a file in HTML format instead of text format. Why?',
   [('文本格式不是跨平台的。', 'Text format is not cross-platform.', N + '純文字檔案同樣是跨平台的。', NE + 'plain text files are also cross-platform.'),
    ('這個檔案可儲存超連結。', 'The file can store hyperlinks.', Y + 'HTML 可以用 <a> 標籤加入超連結。', YE + 'HTML can include hyperlinks with the <a> tag.'),
    ('在開啟此檔案時可顯示視像。', 'Videos can be displayed when opening the file.', Y + 'HTML 可以嵌入視像，以瀏覽器開啟時顯示。', YE + 'HTML can embed videos that show when the file is opened in a browser.')])

S('C', 'a', 2017, 26, 36, '志明打算為他的新公司設立一個網站，使顧客可經下列任何一個連結接達網站：<br><code>web.goodcompany.hk</code><br><code>www.goodcompany.hk</code><br><code>www.goodcompany.com.hk</code><br><code>www.goodcompany.com</code><br><code>web.goodcompany.com</code><br>他需要註冊多少個域名？',
  'Peter is going to set up a web site for his new company so that customers can access his web site through any one of the following links:<br><code>web.goodcompany.hk</code><br><code>www.goodcompany.hk</code><br><code>www.goodcompany.com.hk</code><br><code>www.goodcompany.com</code><br><code>web.goodcompany.com</code><br>How many domain names does he need to register?',
  [('1', '1', 'web 及 www 只是主機名稱，但 .hk、.com.hk 及 .com 是三個不同的域名。', 'web and www are only host names, but .hk, .com.hk and .com give three different domain names.'),
   ('2', '2', 'goodcompany.com.hk 與 goodcompany.hk 是兩個不同的域名。', 'goodcompany.com.hk and goodcompany.hk are two different domain names.'),
   ('3', '3', OK + '要註冊 goodcompany.hk、goodcompany.com.hk 及 goodcompany.com；web、www 是同一域名下的主機名稱。', OKE + 'He needs goodcompany.hk, goodcompany.com.hk and goodcompany.com; web and www are host names under the same domain.'),
   ('4', '4', 'web.goodcompany.hk 與 www.goodcompany.hk 屬同一個域名，不用分開註冊。', 'web.goodcompany.hk and www.goodcompany.hk share one domain name, so it is registered once.')], 2)

S('C', 'a', 2018, 16, 47, '連接 ________ 應使用路由器。', 'A router should be used to connect ________.',
  [('兩個不同網絡', 'two different networks', OK + '路由器在不同網絡之間轉送數據包，例如連接 LAN 與互聯網。', OKE + 'A router forwards packets between different networks, e.g. a LAN and the Internet.'),
   ('打印機和局部區域網絡', 'a printer and a local area network', '打印機接入 LAN 用交換器或無線網絡接達點已可。', 'A switch or wireless access point is enough to put a printer on a LAN.'),
   ('兩台電腦', 'two computers', '兩台電腦可以直接連接或經交換器連接。', 'Two computers can be connected directly or through a switch.'),
   ('電腦至伺服器', 'a computer to a server', '同一網絡內的電腦與伺服器經交換器連接即可。', 'A computer and a server on the same network can be connected through a switch.')], 0)

CB('C', 'b', 2018, 28, 33, ALL3, [1, 3], '觀賞採用串流傳輸技術的網站內的視像，與下列哪些項目有關？', 'When watching videos from a web site using streaming technology, which of the following will be involved?',
   [('DNS', 'DNS', Y + '要先由 DNS 把網站的域名轉換為 IP 位址。', YE + 'DNS first translates the site\'s domain name into an IP address.'),
    ('FTP', 'FTP', N + '串流不用 FTP 傳送檔案，FTP 用於上載及下載檔案。', NE + 'streaming does not use FTP, which is for uploading and downloading files.'),
    ('IP', 'IP', Y + '視像數據以 IP 數據包傳送。', YE + 'the video data is sent in IP packets.')])

CB('C', 'a', 2019, 24, 49, P2O3, [1, 3], '以專線而非寬頻用作網絡連接的優點是什麼？', 'What is/are the advantage(s) of using a network connection on a leased line instead of by broadband?',
   [('連接更可靠', 'The connection is more reliable.', Y + '專線由用戶獨用，連接較穩定可靠。', YE + 'a leased line is used by one customer only, so it is more reliable.'),
    ('成本較低', 'The cost is lower.', N + '專線的費用比寬頻高。', NE + 'a leased line costs more than broadband.'),
    ('頻寬有保證', 'The bandwidth is guaranteed.', Y + '專線的頻寬不與其他用戶共用。', YE + 'the bandwidth of a leased line is not shared with other users.')])

CB('C', 'a', 2021, 25, 35, ALL3, [1, 2, 3], '莉莉在她的辦公室可利用其流動電話來控制家中連接 Wi-Fi 網絡的電器。這樣會涉及下列哪項？',
   'Mary can use her mobile phone in her office to control the appliances connecting to a Wi-Fi network at home. Which of the following are involved?',
   [('LAN', 'LAN', Y + '家中的電器連接到家居的 Wi-Fi 區域網絡。', YE + 'the appliances are on the home Wi-Fi LAN.'),
    ('互聯網', 'Internet', Y + '她身在辦公室，指令要經互聯網傳到家中。', YE + 'she is in the office, so the commands travel over the Internet.'),
    ('無線網絡接達點', 'Access Point', Y + '電器以 Wi-Fi 連接，須經無線網絡接達點。', YE + 'the appliances connect by Wi-Fi through an access point.')])

CB('C', 'c', 2022, 24, 49, ALL3, [1, 2, 3], '在設計網頁時，下列哪些需要考慮？', 'Which of the following should be considered when designing web pages?',
   [('載入網頁的時間', 'The time for loading web pages', Y + '載入太慢會令瀏覽者離開。', YE + 'pages that load slowly drive visitors away.'),
    ('瀏覽時的用戶友善程度', 'The user-friendliness of browsing', Y + '導覽清晰、易於使用是網頁設計的重點。', YE + 'clear navigation and ease of use are key to web design.'),
    ('色彩的組合', 'The colour combination', Y + '色彩影響可讀性及觀感。', YE + 'colours affect readability and appearance.')])

S('C', 'd', 2022, 35, 46, '志明剛發現他的辦公室內一台電腦受到勒索軟件攻擊，有些重要檔案因此不能開啟。他需要立刻做什麼？',
  'Peter just finds that he cannot open some important files in a computer in his office due to a ransomware attack. What should he do immediately?',
  [('把硬碟格式化', 'Format the hard disk.', '格式化會令所有資料遺失，不是首要步驟。', 'Formatting loses all the data and is not the first step.'),
   ('中斷網絡連接', 'Disconnect the network connection.', OK + '先中斷網絡，防止勒索軟件經網絡感染其他電腦。', OKE + 'Disconnecting first stops the ransomware spreading to other computers on the network.'),
   ('更新抗電腦病毒軟件', 'Update anti-virus software.', '更新病毒資料要連接網絡，而且不能解鎖已加密的檔案。', 'Updating needs the network and cannot unlock files already encrypted.'),
   ('啟用防火牆', 'Enable a firewall.', '電腦已受感染，啟用防火牆不能阻止它在網絡內擴散。', 'The computer is already infected; a firewall now will not stop it spreading.')], 1)

CB('C', 'a', 2024, 23, 49, P2O3, [2], '吳小姐為學校註冊了域名 <i>abc.edu.hk</i>，她可以使用以下哪個／些 URL？', 'Ms Ng has registered <i>abc.edu.hk</i> as the domain name for a school. Which of the following URLs can she use?',
   [('http://abc.hk', 'http://abc.hk', N + 'abc.hk 是另一個域名。', NE + 'abc.hk is a different domain name.'),
    ('http://hk.abc.edu.hk', 'http://hk.abc.edu.hk', Y + 'hk 只是 abc.edu.hk 之下的主機名稱，她可以自行設定。', YE + 'hk is just a host name under abc.edu.hk, which she can set up herself.'),
    ('http://hk.abc.edu', 'http://hk.abc.edu', N + 'abc.edu 是另一個域名。', NE + 'abc.edu is a different domain name.')])

CB('C', 'b', 2024, 24, 41, P2O3, [2, 3], '音頻串流服務中通常涉及以下哪個／些協定？', 'Which of the following protocols is/are usually involved in audio streaming services?',
   [('FTP', 'FTP', N + '串流不用 FTP。33% 考生誤選含 FTP 的選項。', NE + 'streaming does not use FTP. 33% of candidates chose an option with FTP.'),
    ('DNS', 'DNS', Y + '先由 DNS 把串流服務的域名轉換為 IP 位址。', YE + 'DNS translates the service\'s domain name into an IP address.'),
    ('IP', 'IP', Y + '音頻數據以 IP 數據包傳送。', YE + 'the audio data is sent in IP packets.')])

CB('C', 'a', 2025, 18, 44, P2O3, [2], '以下哪個／些是有效的 IPv4 位址？', 'Which of the following is/are valid IPv4 address(es)?',
   [('<code>10.512.10.0</code>', '<code>10.512.10.0</code>', N + '每組數字只可以是 0 至 255，512 超出範圍。', NE + 'each part must be 0 to 255; 512 is out of range.'),
    ('<code>1.2.3.4</code>', '<code>1.2.3.4</code>', Y + '四組數字都在 0 至 255 之間。', YE + 'all four parts are between 0 and 255.'),
    ('<code>192.168.1.256</code>', '<code>192.168.1.256</code>', N + '256 超出 0 至 255 的範圍。', NE + '256 is outside 0 to 255.')])

CB('C', 'c', 2025, 22, 38, ALL3, [2, 3], '以下哪些關於 HTML 的陳述是正確的？', 'Which of the following statements about HTML are correct?',
   [('它是一種程式編寫語言', 'It is a programming language.', N + 'HTML 是標記語言，沒有變量、選擇及循環等程式結構。', NE + 'HTML is a markup language with no variables, selection or loops.'),
    ('HTML 檔案包含純文字', 'An HTML file consists of plain text.', Y + 'HTML 檔案可以用任何文字編輯器開啟及編輯。', YE + 'an HTML file can be opened and edited in any text editor.'),
    ('它是跨平台的', 'It is cross-platform.', Y + '不同作業系統的瀏覽器都可以顯示 HTML。', YE + 'browsers on any operating system can display HTML.')])

CB('C', 'a', 2025, 24, 49, ALL3, [1, 2], '以下哪些關於利用 TCP/IP 傳送數據的陳述是正確的？', 'Which of the following statements about transmitting data using TCP/IP are correct?',
   [('利用 IP 位址辨認網絡內的裝置', 'An IP address is used to identify a device in a network.', '正確。', 'Correct.'),
    ('數據包在目的地重組為原來的數據', 'Data packets are reassembled back to the original data at the destination.', Y + 'TCP 按序號重組數據包。', YE + 'TCP reassembles the packets by their sequence numbers.'),
    ('IP 決定一條固定的路徑，將數據包傳送到指定的目的地', 'The IP determines a fixed path to send data packets to the specific destination.', N + '每個數據包可以經不同路徑傳送，路徑不是固定的。', NE + 'each packet may take a different route; the path is not fixed.')])

# ============================ 必修 D ============================
S('D', 'b', 2012, 32, 45, '空運行下列包含陣列 AR 的算法。<br>AR[5] 的值是什麼？', 'Dry run the following algorithm on the array AR.<br>What is the value of AR[5]?',
  [('1', '1', 'cnt 在存入 AR 前已加 2，AR 不會儲存 1。', 'cnt is increased by 2 before it is stored, so 1 is never stored.'),
   ('7', '7', '7 存放在 AR[3]。', '7 is stored in AR[3].'),
   ('9', '9', '9 存放在 AR[4]。', '9 is stored in AR[4].'),
   ('11', '11', OK + 'AR[1] 至 AR[5] 依次是 3、5、7、9、11。', OKE + 'AR[1] to AR[5] are 3, 5, 7, 9, 11.')], 3,
  code='cnt ← 1\nind ← 1\n當 cnt < 100\n      cnt ← cnt + 2\n      AR[ind] ← cnt\n      ind ← ind + 1',
  codeEn='cnt ← 1\nind ← 1\nwhile cnt < 100\n      cnt ← cnt + 2\n      AR[ind] ← cnt\n      ind ← ind + 1')

S('D', 'd', 2013, 32, 19, '下列兩個偽代碼程式段是用作搜尋。<br>比較這兩個程式段的執行時間時，以下哪一句子是正確的？',
  'The following two pseudo code segments are used for searching.<br>When comparing the execution times of the two segments, which of the following statements is correct?',
  [('S1 一般是較快的。', 'S1 is generally faster.', 'S1 每次都要比較全部 10000 個元素。', 'S1 always compares all 10000 elements.'),
   ('S2 一般是較快的。', 'S2 is generally faster.', OK + 'S2 找到後把 Flag 設為 1，循環即停止，一般不用比較全部元素。', OKE + 'S2 sets Flag to 1 once found and the loop stops, so it usually does not check every element.'),
   ('它們差不多是一樣的。', 'They are more or less the same.', '只有要找的值在最後或不存在時兩者才差不多。', 'They are similar only when the value is last or missing.'),
   ('未能判斷。', 'The comparison cannot be determined.', '可以判斷：S2 會提早結束循環。', 'It can be determined: S2 ends the loop early.')], 1,
  code='S1\nJ ← 1\n當 J <= 10000\n    如果 st = N[J]\n        Found ← J\n    J ← J + 1\n\nS2\nFlag ← 0\nJ ← 1\n當 J <= 10000 和 Flag = 0\n    如果 st = N[J]\n        Found ← J\n        Flag ← 1\n    J ← J + 1',
  codeEn='S1\nJ ← 1\nwhile J <= 10000\n    if st = N[J]\n        Found ← J\n    J ← J + 1\n\nS2\nFlag ← 0\nJ ← 1\nwhile J <= 10000 and Flag = 0\n    if st = N[J]\n        Found ← J\n        Flag ← 1\n    J ← J + 1')

S('D', 'a', 2013, 33, 35, '在算法設計上使用陣列的主要優點是什麼？', 'What is the major advantage of using an array in algorithm design?',
  [('在設計上可使用模組方法。', 'The modular approach can be used in the design.', '模組方法與是否使用陣列無關。', 'The modular approach has nothing to do with arrays.'),
   ('在迭代設計上是很有用的。', 'It is useful in iteration design.', OK + '陣列可以配合循環及索引逐一處理大量數據。', OKE + 'An array lets a loop process many values one by one through an index.'),
   ('陣列大小有彈性。', 'The size of an array is flexible.', '陣列的大小一般是固定的。', 'The size of an array is usually fixed.'),
   ('使用較少記憶體。', 'The memory used is less.', '陣列儲存同樣數量的數據，不會較省記憶體。', 'An array does not use less memory for the same data.')], 1)

S('D', 'b', 2015, 30, 41, '某陣列 DAT 儲存了英文名，如下圖所示：<br><code>DAT[1]</code> Amy　<code>DAT[2]</code> Bob　<code>DAT[3]</code> Carol　<code>DAT[4]</code> Dave<br>在執行以下算法後，在 DAT 中哪個元素儲存「Carol」？',
  'An array DAT stores English names as shown below.<br><code>DAT[1]</code> Amy　<code>DAT[2]</code> Bob　<code>DAT[3]</code> Carol　<code>DAT[4]</code> Dave<br>After executing the following algorithm, which element in DAT stores \'Carol\'?',
  [('DAT[1]', 'DAT[1]', 'DAT[1] 沒有被改變，仍是 Amy。', 'DAT[1] is not changed and is still Amy.'),
   ('DAT[2]', 'DAT[2]', 'DAT[2] 沒有被改變，仍是 Bob。', 'DAT[2] is not changed and is still Bob.'),
   ('DAT[3]', 'DAT[3]', 'P = 3 時 DAT[3] 被改為 Bob。', 'When P = 3, DAT[3] becomes Bob.'),
   ('DAT[4]', 'DAT[4]', OK + 'P = 4 時 DAT[4] ← DAT[3]（Carol）；P = 3 時 DAT[3] ← DAT[2]；P = 2 時停止。', OKE + 'When P = 4, DAT[4] ← DAT[3] (Carol); when P = 3, DAT[3] ← DAT[2]; it stops at P = 2.')], 3,
  code='P ← 4\n當 P > 2\n   DAT[P] ← DAT[P-1]\n   P ← P - 1', codeEn='P ← 4\nWhile P > 2\n   DAT[P] ← DAT[P-1]\n   P ← P - 1')

S('D', 'b', 2016, 31, 47, '以下算法的輸出是什麼？', 'What is the output of the following algorithm?',
  [('12345', '12345', '循環後還會輸出 S。', 'S is also output after the loop.'),
   ('1234515', '1234515', OK + '循環輸出 1 至 5，之後輸出 S = 1 + 2 + 3 + 4 + 5 = 15。', OKE + 'The loop outputs 1 to 5, then S = 1 + 2 + 3 + 4 + 5 = 15 is output.'),
   ('5432115', '5432115', 'J 由 1 增加至 5，不是由 5 遞減。', 'J goes up from 1 to 5, not down from 5.'),
   ('5432121', '5432121', 'J 由 1 增加至 5，而且 S 是 15。', 'J goes up from 1 to 5, and S is 15.')], 1,
  code='S ← 0\n設 J 由 1 至 5\n    輸出 J\n    S ← S + J\n輸出 S', codeEn='S ← 0\nFor J from 1 to 5\n    Output J\n    S ← S + J\nOutput S')

S('D', 'b', 2017, 32, 41, '細閱下列語句：<br>下列哪個 X、Y 和 Z 值的組合會使 <code>\'***\'</code> 顯示出來？ TRUE 代表「真」，而 FALSE 代表「假」。',
  'Study the following statement:<br>For which of the following combinations of the values X, Y and Z will <code>\'***\'</code> be displayed?',
  [('<code>X = 20, Y = TRUE, Z = TRUE</code>', '<code>X = 20, Y = TRUE, Z = TRUE</code>', 'Y AND Z 為 TRUE，NOT 之後為 FALSE。', 'Y AND Z is TRUE, so NOT gives FALSE.'),
   ('<code>X = 30, Y = FALSE, Z = FALSE</code>', '<code>X = 30, Y = FALSE, Z = FALSE</code>', OK + 'X > 30 是 FALSE（30 不大於 30），Y AND Z 是 FALSE，OR 為 FALSE，NOT 後為 TRUE。', OKE + 'X > 30 is FALSE (30 is not greater than 30), Y AND Z is FALSE, so the OR is FALSE and NOT gives TRUE.'),
   ('<code>X = 40, Y = FALSE, Z = FALSE</code>', '<code>X = 40, Y = FALSE, Z = FALSE</code>', 'X > 30 為 TRUE，NOT 之後為 FALSE。', 'X > 30 is TRUE, so NOT gives FALSE.'),
   ('<code>X = 50, Y = FALSE, Z = TRUE</code>', '<code>X = 50, Y = FALSE, Z = TRUE</code>', 'X > 30 為 TRUE，NOT 之後為 FALSE。', 'X > 30 is TRUE, so NOT gives FALSE.')], 1,
  code="如果 NOT ( X > 30 OR ( Y AND Z ) )\n     則輸出 '***'", codeEn="If NOT ( X > 30 OR ( Y AND Z ) )\n     Then output '***'")

S('D', 'b', 2017, 33, 33, 'A 是一個陣列，以 A[1], A[2], …, A[N] 儲存 N 個非零的數值。以下算法的目的是什麼？',
  'A is an array with A[1], A[2], …, A[N] storing N non-zero values. What is the purpose of the following algorithm?',
  [('移除 A 內第 P 個數值', 'Removes the P-th value in A.', OK + '由第 P 個位置起把後面的數值逐一向前移，最後把 N 減 1，即刪除了第 P 個數值。', OKE + 'From position P, each later value is moved one place forward, then N is reduced by 1, so the P-th value is removed.'),
   ('將 P 的值增加 1', 'Increases the value of P by 1.', '增加 1 的是 K，P 沒有改變。', 'K is increased, not P.'),
   ('當 K <= N-1 時互換 A[K] 和 A[K+1] 的數值', 'Swaps the values of A[K] and A[K+1] for K <= N-1.', '只是把 A[K+1] 複製到 A[K]，沒有互換。', 'A[K+1] is only copied into A[K]; nothing is swapped.'),
   ('計算 A 內數值的總和', 'Calculates the sum of the values in A.', '算法沒有累加數值。', 'The algorithm does not add the values up.')], 0,
  code='輸入 P\nK ← P\n當 K <= N-1 執行\n      A[K] ← A[K+1]\n      K ← K+1\nN ← N-1', codeEn='Input P\nK ← P\nWhile K <= N-1 do\n      A[K] ← A[K+1]\n      K ← K+1\nN ← N-1')

CB('D', 'b', 2019, 29, 41, ALL3, [1, 2], 'age 是整數變量，而 IsStudent 是布爾變量。下列哪些布爾算式會產生相同結果？',
   'age is an integer variable and IsStudent is a Boolean variable. Which of the following Boolean expressions produce the same result?',
   [('<code>(age &lt; 25) AND (IsStudent = TRUE)</code>', '<code>(age &lt; 25) AND (IsStudent = TRUE)</code>', Y + '與 (2) 相同。', YE + 'same as (2).'),
    ('<code>NOT ((age &gt;= 25) OR (IsStudent = FALSE))</code>', '<code>NOT ((age &gt;= 25) OR (IsStudent = FALSE))</code>', Y + 'NOT (A OR B) 等於 (NOT A) AND (NOT B)，即 (age < 25) AND (IsStudent = TRUE)。', YE + 'NOT (A OR B) equals (NOT A) AND (NOT B), i.e. (age < 25) AND (IsStudent = TRUE).'),
    ('<code>(age &gt; 25) OR (IsStudent = TRUE)</code>', '<code>(age &gt; 25) OR (IsStudent = TRUE)</code>', N + '例如 age = 30、IsStudent = TRUE 時 (3) 是 TRUE，但 (1) 是 FALSE。', NE + 'e.g. when age = 30 and IsStudent = TRUE, (3) is TRUE but (1) is FALSE.')])

CB('D', 'a', 2021, 30, 48, P2O3, [2], '編寫了程式源碼後，根據解難程序，應執行下列哪項？', 'After writing the source code of a program, which of the following should be done according to the problem-solving procedures?',
   [('概述問題的輸入和輸出的要求。', 'Outline the input and output requirements of the problem.', N + '這是分析問題階段的工作，應在編寫程式前完成。', NE + 'this belongs to problem analysis, before writing the program.'),
    ('以邊際個案來測試此程式。', 'Test the program with boundary cases.', Y + '編寫程式後便要測試。', YE + 'testing comes after writing the program.'),
    ('界定問題範圍。', 'Define the scope of the problem.', N + '界定問題是解難程序的第一步。', NE + 'defining the problem is the first step.')])

S('D', 'b', 2022, 28, 27, '在以下兩個算法中，X 和 Y 的最終值是相同的：<br>算法 2 中欠缺部分是什麼？', 'The final values of X and Y in the following two algorithms are the same:<br>What is the missing part in Algorithm 2?',
  [('<code>(X = 20) AND (Y &gt; 15)</code>', '<code>(X = 20) AND (Y &gt; 15)</code>', '這是停止的條件，而且把 OR 誤寫成 AND。', 'This is a stopping condition, and OR has wrongly become AND.'),
   ('<code>(X = 20) OR (Y &gt; 15)</code>', '<code>(X = 20) OR (Y &gt; 15)</code>', '「直至」後的是停止條件；「當」要寫繼續的條件，即其相反。', 'UNTIL gives the stopping condition; WHILE needs the condition to continue, its opposite.'),
   ('<code>(X &lt;&gt; 20) AND (Y &lt;= 15)</code>', '<code>(X &lt;&gt; 20) AND (Y &lt;= 15)</code>', OK + 'NOT ((X = 20) OR (Y > 15)) 等於 (X <> 20) AND (Y <= 15)。', OKE + 'NOT ((X = 20) OR (Y > 15)) equals (X <> 20) AND (Y <= 15).'),
   ('<code>(X &lt;&gt; 20) OR (Y &lt;= 15)</code>', '<code>(X &lt;&gt; 20) OR (Y &lt;= 15)</code>', '取相反時 OR 要變為 AND。', 'When negating, OR must become AND.')], 2,
  code='算法 1\nX ← 10\nY ← 0\n重複\n   X ← X + 1\n   Y ← Y + 2\n直至 (X = 20) OR (Y > 15)\n\n算法 2\nX ← 10\nY ← 0\n當 [ 欠缺部分 ] 執行\n   X ← X + 1\n   Y ← Y + 2',
  codeEn='Algorithm 1\nX ← 10\nY ← 0\nREPEAT\n   X ← X + 1\n   Y ← Y + 2\nUNTIL (X = 20) OR (Y > 15)\n\nAlgorithm 2\nX ← 10\nY ← 0\nWHILE [ Missing part ] DO\n   X ← X + 1\n   Y ← Y + 2')

S('D', 'c', 2022, 31, 48, '參考下列算法：<br>數值「888」有什麼作用？', 'Refer to the following algorithm.<br>What is the use of the value \'888\'?',
  [('終止輸入', 'Terminates the input.', OK + '888 是哨兵值，輸入 888 時循環停止。', OKE + '888 is a sentinel value; entering 888 stops the loop.'),
   ('檢測輸入的正數', 'Checks positive input values.', '算法沒有檢查數值是否正數。', 'The algorithm does not check whether values are positive.'),
   ('限制輸入數值的範圍', 'Limits the range of input values.', '算法沒有範圍檢查。', 'The algorithm has no range check.'),
   ('把輸入數值加入 j 內', 'Adds input values to j.', '加入 j 的是 N，888 本身不會加入 j。', 'N is added to j; 888 itself is never added.')], 0,
  code='j ← 0\n輸入 N\n當 N <> 888 執行\n    j ← j + N\n    輸入 N\n輸出 j', codeEn='j ← 0\nInput N\nWhile N <> 888 do\n    j ← j + N\n    Input N\nOutput j')

S('D', 'b', 2023, 30, 38, '以下算法的輸出是什麼？', 'What is the output of the following algorithm?',
  [('16', '16', '16 是循環執行一次後 B 的值，而且輸出的是 A + B。', '16 is B after one pass only, and A + B is output.'),
   ('21', '21', '21 是循環結束後 B 的值，但輸出的是 A + B。', '21 is the final value of B, but A + B is output.'),
   ('26', '26', OK + 'C 由 2 至 3，循環執行兩次：B = 5 + 11 = 16，B = 5 + 16 = 21；輸出 A + B = 5 + 21 = 26。C 原來的值 7 不影響循環次數。', OKE + 'C goes from 2 to 3, so the loop runs twice: B = 5 + 11 = 16, then B = 5 + 16 = 21; A + B = 5 + 21 = 26 is output. The earlier value 7 of C does not affect the loop.'),
   ('32', '32', '循環只執行兩次（C = 2、3），不是三次。', 'The loop runs only twice (C = 2, 3), not three times.')], 2,
  code='A ← 5\nB ← 11\nC ← 7\n設 C 由 2 至 3 執行\n      B ← A + B\n輸出 (A + B)',
  codeEn='A ← 5\nB ← 11\nC ← 7\nFOR C FROM 2 TO 3 DO\n      B ← A + B\nOUTPUT (A + B)')

S('D', 'b', 2023, 31, 41, "以下算法的輸入是 'Y', 'N', 'Y', 'N', 'Y'，其輸出是什麼？", "What is the output of the following algorithm for the input 'Y', 'N', 'Y', 'N', 'Y'?",
  [('1#2#3', '1#2#3', 'S 只在循環結束後輸出一次。', 'S is output only once, after the loop.'),
   ('1#1#1', '1#1#1', 'S 只在循環結束後輸出一次。', 'S is output only once, after the loop.'),
   ('##3', '##3', OK + "兩個 'N' 各輸出一個 #，三個 'Y' 令 S = 3，最後輸出 3。", OKE + "Each 'N' outputs #, the three 'Y's make S = 3, and 3 is output at the end."),
   ('###', '###', "只有 'N' 才輸出 #，而最後還會輸出 S。", "Only 'N' outputs #, and S is output at the end.")], 2,
  code="S ← 0\n設 i 由 1 至 5 執行\n     輸入 CH\n     如果 CH = 'Y' 則\n          S ← S + 1\n     否則\n          輸出 '#'\n輸出 S",
  codeEn="S ← 0\nFOR i FROM 1 TO 5 DO\n     INPUT CH\n     IF CH = 'Y' THEN\n          S ← S + 1\n     ELSE\n          OUTPUT '#'\nOUTPUT S")

S('D', 'b', 2024, 31, 40, '參考下列從陣列 A 中搜尋一個數值的算法。<br>上列遺漏部分是什麼？', 'Refer to the following algorithm that searches for a value in an array A.<br>What is the missing part above?',
  [('OR', 'OR', '用 OR 時，即使找到了（FLAG = TRUE），只要 i <= 10 便會繼續，i 不再增加，形成無限循環。', 'With OR, the loop keeps going while i <= 10 even after FLAG becomes TRUE, and i stops increasing, so it never ends.'),
   ('AND', 'AND', 'FLAG 起初是 FALSE，(i <= 10) AND FLAG 為 FALSE，循環一次也不會執行。26% 考生誤選此項。', 'FLAG starts as FALSE, so (i <= 10) AND FLAG is FALSE and the loop never runs. 26% of candidates chose this.'),
   ('OR NOT', 'OR NOT', '找到後 NOT FLAG 是 FALSE，但 i <= 10 仍為 TRUE，循環不會停止。', 'After finding, NOT FLAG is FALSE but i <= 10 is still TRUE, so the loop does not stop.'),
   ('AND NOT', 'AND NOT', OK + '未找到（NOT FLAG）而且 i <= 10 時才繼續搜尋。', OKE + 'The search continues only while i <= 10 and the value is not yet found (NOT FLAG).')], 3,
  code="i ← 1\nFLAG ← FALSE\n輸入 N\n當 (i <= 10) [ 遺漏部分 ] FLAG 執行\n     如果 A[i] = N 則\n        FLAG ← TRUE\n     否則\n        i ← i + 1\n如果 FLAG 則\n   輸出 i\n否則\n   輸出 '沒有出現'",
  codeEn="i ← 1\nFLAG ← FALSE\ninput N\nwhile (i <= 10) [ Missing part ] FLAG do\n     if A[i] = N then\n        FLAG ← TRUE\n     else\n        i ← i + 1\nif FLAG then\n   output i\nelse\n   output 'Not found'")

CB('D', 'a', 2024, 33, 42, ALL3, [1, 2], '以下哪些是在編寫程式時使用模組的優點？', 'Which of the following are the advantages of using modularity in writing programs?',
   [('有些模組可以重用', 'Some modules can be reused.', '正確。', 'Correct.'),
    ('較容易進行程式除錯', 'It is easier to debug programs.', Y + '每個模組可以獨立測試及除錯。', YE + 'each module can be tested and debugged on its own.'),
    ('較快定義問題', 'It is faster to define a problem.', N + '定義問題在設計模組之前進行，模組化不會令定義問題更快。', NE + 'the problem is defined before modules are designed; modularity does not speed this up.')])

# ============================ 核對及輸出 ============================
def run_checks():
    # 以 Python 重寫程式題核對答案
    cnt, ind, AR = 1, 1, {}
    while cnt < 100: cnt += 2; AR[ind] = cnt; ind += 1
    assert AR[5] == 11
    D = {1: 'Amy', 2: 'Bob', 3: 'Carol', 4: 'Dave'}; P = 4
    while P > 2: D[P] = D[P - 1]; P -= 1
    assert [k for k in D if D[k] == 'Carol'] == [4]
    out = ''; S_ = 0
    for J in range(1, 6): out += str(J); S_ += J
    assert out + str(S_) == '1234515'
    f = lambda X, Y, Z: not (X > 30 or (Y and Z))
    assert [f(20, True, True), f(30, False, False), f(40, False, False), f(50, False, True)] == [False, True, False, False]
    for age in range(0, 60):
        for st in (True, False):
            e1 = age < 25 and st; e2 = not (age >= 25 or st is False); e3 = age > 25 or st
            assert e1 == e2
    assert any((age < 25 and st) != (age > 25 or st) for age in range(60) for st in (True, False))
    X, Y = 10, 0
    while True:
        X += 1; Y += 2
        if X == 20 or Y > 15: break
    X2, Y2 = 10, 0
    while X2 != 20 and Y2 <= 15: X2 += 1; Y2 += 2
    assert (X, Y) == (X2, Y2)
    o, s = '', 0
    for ch in 'YNYNY':
        if ch == 'Y': s += 1
        else: o += '#'
    assert o + str(s) == '##3'
    A, B = 5, 11
    for C in range(2, 4): B = A + B
    assert A + B == 26
run_checks()

ASK_AFTER_CODE = {(2012, 32), (2013, 32), (2017, 32), (2022, 28), (2022, 31), (2024, 31)}
out = []
for q in QS:
    qid = f"{q['unit']}-{q['topic']}-DSE{q['year']}Q{q['no']:02d}"
    o = {'id': qid, 'unit': q['unit'], 'topic': q['topic'], 'src': f"〔{q['year']} 1A Q{q['no']}〕", 'orig': True, 'rate': q['rate']}
    if q.get('code'): o['code'] = q['code']
    if q.get('codeEn'): o['codeEn'] = q['codeEn']
    if 'sets' in q:
        assert q['truth'] in q['sets'] and len(q['sets']) == 4
        o['fmt'] = 'custom' if q['sets'] not in (ALL3, P2O3) else ('all3' if q['sets'] == ALL3 else 'pick2of3')
        if o['fmt'] == 'custom': o['sets'] = q['sets']
        o['truth'] = q['truth']
        o['zh'] = {'stem': q['zh'], 'items': [i[0] for i in q['items']], 'itemWhy': [i[2] for i in q['items']]}
        o['en'] = {'stem': q['en'], 'items': [i[1] for i in q['items']], 'itemWhy': [i[3] for i in q['items']]}
    else:
        assert len(q['opts']) == 4 and q['opts'][q['ans']][2].startswith('正確')
        assert sum(p[2].startswith('正確') for p in q['opts']) == 1, qid
        o['ans'] = q['ans']
        o['zh'] = {'stem': q['zh'], 'opts': [[p[0], p[2]] for p in q['opts']]}
        o['en'] = {'stem': q['en'], 'opts': [[p[1], p[3]] for p in q['opts']]}
    if (q['year'], q['no']) in ASK_AFTER_CODE:   # 試卷上問句在程式之後
        for l in ('zh', 'en'):
            head, ask = o[l]['stem'].rsplit('<br>', 1); o[l]['stem'], o[l]['ask'] = head, ask
    assert q['rate'] < 50
    out.append(o)
assert len({o['id'] for o in out}) == len(out)
head = '''/* HKDSE 卷一甲部原題：答對率低於 50%%（只收必修 C、D 課題，%d 題）
   由 build_dse.py 產生。題目及選項按考評局試卷原文，不作改寫；解說為本平台撰寫。 */
window.QBANK = window.QBANK || [];
window.QBANK.push(
''' % len(out)
js = head + ',\n'.join(json.dumps(o, ensure_ascii=False, separators=(',', ':')) for o in out) + '\n);\n'
open(sys.argv[1], 'w', encoding='utf-8').write(js)
print(len(out), {u: sum(o['unit'] == u for o in out) for u in 'CD'}, file=sys.stderr)
