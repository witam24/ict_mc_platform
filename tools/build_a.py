# 產生 questions-a.js：必修 A 資訊處理（改編題）。所有計算、進制轉換、試算表函數及 SQL 結果均由本程式核對。
# 用法：python3 -I tools/build_a.py questions-a.js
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
def sheet(rows, first=1):
    """試算表樣式的表格：rows 第一行為 A1 起的內容。"""
    cols = max(len(r) for r in rows)
    h = '<div class="tablewrap"><table class="sheet"><tr><th></th>' + ''.join('<th>%s</th>' % chr(65 + i) for i in range(cols)) + '</tr>'
    for n, r in enumerate(rows):
        h += '<tr><th>%d</th>' % (first + n) + ''.join('<td>%s</td>' % x for x in r) + '<td></td>' * (cols - len(r)) + '</tr>'
    return h + '</table></div>'
def dbtable(name, head, rows):
    h = '<div class="tablewrap"><table class="sheet"><caption>%s</caption><tr>' % name + ''.join('<th>%s</th>' % x for x in head) + '</tr>'
    for r in rows: h += '<tr>' + ''.join('<td>%s</td>' % x for x in r) + '</tr>'
    return h + '</table></div>'

# ============================ A(a) 資訊處理簡介 ============================
S('a', '', '下列哪項是<b>資訊</b>而不是數據？', 'Which of the following is <b>information</b> rather than data?',
  [('一份列出全級 180 名學生考試分數的清單', 'A list of the exam marks of all 180 students in a form', '這些是未經處理的原始分數，屬數據。', 'These are raw marks that have not been processed, so they are data.'),
   ('「4C 班的平均分是全級最低」', '"Class 4C has the lowest average mark in the form"', OK + '這是把分數計算平均及比較後得出、有意義並可助決策的結果。', OKE + 'It comes from calculating and comparing the marks, so it is meaningful and helps decision-making.'),
   ('學生在問卷中填寫的「4」', 'The "4" a student wrote on a questionnaire', '單一個未有上文下理的數值，本身沒有意義。', 'A single value without context has no meaning by itself.'),
   ('溫度感應器每分鐘記錄的讀數', 'Readings recorded by a temperature sensor every minute', '這些是收集得來的原始讀數，屬數據。', 'These are raw readings collected, so they are data.')], 1)

CB('a', '', 'all3', [1, 2], '學校圖書館使用借書系統。下列哪些配對資訊系統元素的例子正確？', 'A school library uses a book-loan system. Which of the following examples are correctly matched to the elements of an information system?',
   [('書本記錄及借閱記錄 —— 數據', 'Book records and loan records — data', '正確。', 'Correct.'),
    ('條碼閱讀器及伺服器 —— 科技', 'Barcode readers and the server — technology', '正確：科技包括硬件、軟件及網絡。', 'Correct: technology includes hardware, software and networks.'),
    ('借書的學生 —— 系統功能', 'Students borrowing books — system function', '錯誤：使用系統的學生屬從業員（終端用戶）；系統功能是指系統的目的，例如管理借還書。', 'Incorrect: students using the system are people (end-users); the system function is its purpose, e.g. managing loans.')])

S('a', '', '學校計劃開發新的網上請假系統。哪位資訊系統專業人員負責了解用戶的需要，並設計系統？', 'A school plans to develop a new online leave-application system. Which IT professional finds out what users need and designs the system?',
  [('程式員', 'Programmer', '程式員按設計編寫及測試程式碼，通常由系統分析員帶領。', 'A programmer writes and tests code from the design, usually led by a systems analyst.'),
   ('系統分析員', 'Systems analyst', OK + '系統分析員確定系統的目標、需求及限制，並設計系統。', OKE + 'A systems analyst sets the goals, requirements and constraints of the system and designs it.'),
   ('網絡管理員', 'Network administrator', '網絡管理員負責監察網絡的保安及效能。', 'A network administrator monitors network security and performance.'),
   ('技術員', 'Technician', '技術員負責技術支援、維修及故障排除。', 'A technician provides technical support, maintenance and troubleshooting.')], 1)

S('a', '', '某公司的伺服器經常出現網絡擠塞，而且曾經有人嘗試入侵。哪位資訊系統專業人員最需要跟進？', 'A company\'s servers often suffer network congestion, and someone has tried to break in. Which IT professional should follow this up?',
  [('網絡管理員', 'Network administrator', OK + '網絡管理員監察網絡的效能及保安。', OKE + 'A network administrator monitors network performance and security.'),
   ('數據庫管理員', 'Database administrator', '數據庫管理員負責管理及整理數據庫內的數據。', 'A database administrator manages and organises the data in databases.'),
   ('程式員', 'Programmer', '程式員負責編寫及測試程式碼。', 'A programmer writes and tests program code.'),
   ('系統分析員', 'Systems analyst', '系統分析員負責分析需求及設計系統。', 'A systems analyst analyses requirements and designs systems.')], 0)

S('a', '〔2020 1A Q13〕', '診所以電腦系統記錄病人的體溫。下列哪項是<b>數據收集</b>的例子？', 'A clinic uses a computer system to keep records of patients\' body temperatures. Which of the following is an example of <b>data collection</b>?',
  [('護士以溫度計量度病人的體溫', 'A nurse measures a patient\'s temperature with a thermometer', OK + '量度並取得原始讀數是數據收集。', OKE + 'Measuring to obtain raw readings is data collection.'),
   ('把記錄表上的體溫輸入電腦', 'Typing the temperatures on a record sheet into the computer', '數據已經收集在記錄表上，這是數據輸入，不是收集。2020 年只有 53% 考生答對同類題目。', 'The data has already been collected on the sheet; this is data entry, not collection. Only 53% of candidates answered a similar question correctly in 2020.'),
   ('計算病人一天內的平均體溫', 'Working out a patient\'s average temperature in a day', '這是數據處理。', 'This is data processing.'),
   ('把體溫變化製成折線圖給醫生參考', 'Turning the temperature changes into a line chart for the doctor', '這是數據演示。', 'This is data presentation.')], 0)

S('a', '〔2022 1A Q6〕', '下列哪項配對資訊處理過程及例子正確？', 'Which of the following correctly matches an information process with an example?',
  [('數據收集 —— 把問卷結果製成棒形圖', 'Data collection — making a bar chart of the questionnaire results', '製作圖表是數據演示。', 'Making a chart is data presentation.'),
   ('數據傳送 —— 把整理好的報告以電郵寄給校長', 'Data transmission — emailing the finished report to the principal', OK + '把數據或資訊由一處送到另一處屬數據傳送。', OKE + 'Sending data or information from one place to another is data transmission.'),
   ('數據分析 —— 把問卷按班別放入不同文件夾', 'Data analysis — putting questionnaires into folders by class', '按類別放好問卷屬數據整理（組織）。', 'Putting questionnaires in order by class is data organisation.'),
   ('數據儲存 —— 計算每班的平均分', 'Data storage — working out the average mark of each class', '計算平均分屬數據處理。', 'Calculating averages is data processing.')], 1)

S('a', '〔2025 1A Q2〕', '學校把成績處理系統由舊伺服器搬到運算速度較快的新伺服器，處理程序沒有改變。下列哪項會影響系統產生的成績報告內容？', 'A school moves its results-processing system from an old server to a faster new server, without changing the processing procedures. Which of the following affects the content of the report cards produced by the system?',
  [('伺服器的運算速度', 'The processing speed of the server', '運算速度只影響產生報告所需的時間。', 'Speed only affects how long it takes to produce the reports.'),
   ('輸入系統的分數', 'The marks entered into the system', OK + '處理程序不變時，輸出由輸入的數據決定（無用輸入，無用輸出）。', OKE + 'With the same procedures, the output depends on the input data (garbage in, garbage out).'),
   ('負責操作系統的職員', 'The staff member operating the system', '換了操作的人，同樣的輸入及處理程序會得出同樣的報告。', 'With the same input and procedures, a different operator gets the same reports.'),
   ('伺服器的品牌', 'The brand of the server', '硬件品牌不會改變處理結果。', 'The hardware brand does not change the results.')], 1)

CB('a', '〔2016 1A Q9〕', 'all3', [1, 2], '下列哪些是資訊時代的特點？', 'Which of the following are features of the information age?',
   [('資訊可以經互聯網迅速及廣泛地傳播', 'Information can spread quickly and widely over the Internet', '正確。', 'Correct.'),
    ('人工智能及大數據等技術改變了就業市場', 'Technologies such as AI and big data have changed the job market', '正確。', 'Correct.'),
    ('網上的資訊都已經過核實，可以直接引用', 'Information online has all been checked and can be quoted directly', '錯誤：網上資訊不一定準確，須自行查證。', 'Incorrect: online information is not always accurate and must be checked.')])

CB('a', '', 'all3', [1, 2], '子晴為專題研習搜集資料。下列哪些做法表現出資訊素養？', 'Tsz-ching collects information for a project. Which of the following show information literacy?',
   [('引用網上資料前，先比較多個來源以查證', 'Comparing several sources to check online information before using it', '正確：懂得審查資訊來源。', 'Correct: she evaluates the sources.'),
    ('在報告中註明所引用資料的出處', 'Citing the sources of the information used in the report', '正確：合乎道德及法例地使用資訊。', 'Correct: she uses information ethically and legally.'),
    ('只採用搜尋結果中第一個網站的內容', 'Using only the content of the first web site in the search results', '錯誤：沒有評估資訊的可靠性。', 'Incorrect: she does not evaluate how reliable the information is.')])

CB('a', '', 'all3', [1, 2, 3], '下列哪些是知識型社會的關鍵要素？', 'Which of the following are key elements of a knowledge-based society?',
   [('電腦', 'Computers', '正確。', 'Correct.'),
    ('通訊網絡', 'Communication networks', '正確。', 'Correct.'),
    ('具備資訊素養的人才', 'People with information literacy', '正確：人力資源是知識型社會的關鍵要素之一。', 'Correct: human resources are one of the key elements.')])

S('a', '', '下列哪項屬於<b>非電腦</b>方式的數據收集？', 'Which of the following is a <b>non-computer</b> method of data collection?',
  [('以網上問卷收集家長意見', 'Collecting parents\' views with an online questionnaire', '網上問卷以電腦收集數據。', 'An online questionnaire collects data by computer.'),
   ('在街上以紙本問卷訪問市民', 'Interviewing people in the street with paper questionnaires', OK, OKE.rstrip()),
   ('以感應器自動記錄課室的溫度', 'Recording classroom temperatures automatically with sensors', '感應器配合電腦自動收集數據。', 'Sensors collect the data automatically with a computer.'),
   ('以條碼閱讀器讀取貨品編號', 'Reading product codes with a barcode reader', '條碼閱讀器是電腦輸入裝置。', 'A barcode reader is a computer input device.')], 1)

# ============================ A(b) 數據組織及數據控制 ============================
S('b', '', '學校網上表格的「班別」欄只接受 4A、4B、4C 或 4D。這是哪種有效性檢驗？', 'The "Class" field of a school online form only accepts 4A, 4B, 4C or 4D. Which validation check is this?',
  [('格式檢查', 'Format check', '格式檢查只檢查「數字＋字母」等格式，4E 亦會通過。', 'A format check only checks the pattern, e.g. a digit then a letter, so 4E would pass.'),
   ('範圍檢查', 'Range check', '範圍檢查用於有上下限的數值。', 'A range check is for values with upper and lower limits.'),
   ('固定值檢查', 'Fixed value check', OK + '只可以是幾個指定值之一。2025 年考生大多未能辨識這種檢查。', OKE + 'Only one of a few given values is allowed. Most candidates failed to identify this check in 2025.'),
   ('長度檢查', 'Length check', '長度檢查只檢查字符數目，4Z 亦會通過。', 'A length check only checks the number of characters, so 4Z would pass.')], 2)

S('b', '', '會員登記表格要求電郵地址必須包含「@」及「.」。這是哪種有效性檢驗？', 'A membership form requires the email address to contain "@" and ".". Which validation check is this?',
  [('格式檢查', 'Format check', OK + '檢查數據是否符合指定的格式。', OKE + 'It checks whether the data follows a given pattern.'),
   ('完整性檢查', 'Presence check', '完整性檢查只檢查欄位是否留空。', 'A presence check only checks that the field is not empty.'),
   ('類型檢查', 'Type check', '電郵地址本身是字串，類型檢查不能檢查是否含「@」。', 'An email address is a string; a type check cannot check for "@".'),
   ('檢查數位', 'Check digit', '檢查數位用於編號，例如身份證號碼。', 'Check digits are used for codes such as identity card numbers.')], 0)

CB('b', '〔2024 1B Q1(a)(iii)〕', 'all3', [1, 2], '數據表中「是否出席」欄只可以是 0（缺席）或 1（出席）。下列哪些有效性檢驗可以確保這欄只輸入 0 或 1？', 'The "Present" field of a data table can only be 0 (absent) or 1 (present). Which of the following validation checks can make sure only 0 or 1 is entered?',
   [('固定值檢查', 'Fixed value check', '可以：只接受 0 或 1。', 'Yes: only 0 or 1 is accepted.'),
    ('範圍檢查（0 至 1 的整數）', 'Range check (integers from 0 to 1)', '可以：0 至 1 的整數只有 0 和 1。', 'Yes: the only integers from 0 to 1 are 0 and 1.'),
    ('長度檢查（1 個字符）', 'Length check (1 character)', '不可以：2 至 9 亦只有 1 個字符。', 'No: 2 to 9 are also one character long.')])

S('b', '〔2025 1A Q6〕', '下列哪項屬於<b>數據驗證</b>（verification）？', 'Which of the following is <b>data verification</b>?',
  [('檢查新密碼最少有 8 個字符', 'Checking that a new password has at least 8 characters', '這是有效性檢驗（長度檢查）。', 'This is validation (a length check).'),
   ('檢查出生日期不遲於今天', 'Checking that the date of birth is not later than today', '這是有效性檢驗（範圍檢查）。', 'This is validation (a range check).'),
   ('要求用戶把新密碼輸入兩次，並比較兩者是否相同', 'Asking the user to enter the new password twice and comparing them', OK + '驗證確認輸入的數據與原本的數據相符。', OKE + 'Verification makes sure the data entered matches the original.'),
   ('以檢查數位檢查會員編號', 'Checking a membership number with a check digit', '這是有效性檢驗。', 'This is validation.')], 2)

S('b', '〔2025 1B Q9(b)〕', '下列有關檢查數位的描述，哪項正確？', 'Which of the following about check digits is correct?',
  [('可以保證輸入的編號一定正確', 'It guarantees that the code entered is correct', '輸入錯誤的編號亦可能計出相同的檢查數位。', 'A wrongly entered code may give the same check digit.'),
   ('不能偵測所有輸入錯誤', 'It cannot detect all input errors', OK + '例如 1A24 與 1A14 計出的檢查數位可能相同，錯誤便偵測不到。', OKE + 'For example, 1A24 and 1A14 may give the same check digit, so the error is missed.'),
   ('主要用來偵測傳輸錯誤', 'It is mainly used to detect transmission errors', '傳輸錯誤用奇偶檢測等方法偵測；檢查數位屬輸入時的有效性檢驗。', 'Transmission errors are detected by parity checks and similar methods; a check digit is an input validation check.'),
   ('只可用於全部由數字組成的編號', 'It can only be used for codes made up of digits only', '香港身份證號碼包含英文字母，亦有檢查數位。', 'Hong Kong identity card numbers contain letters and still have a check digit.')], 1)

PAR = ['1011 0010', '0110 1001', '1100 1110', '0000 0000']
ones = [p.count('1') for p in PAR]
S('b', '〔2019 1A Q10〕', '電腦以<b>偶</b>同位檢測接收下列四組數據（每組最後一個位元是同位位元）。哪一組在傳送時出錯？', 'A computer receives the following four data groups using <b>even</b> parity (the last bit of each group is the parity bit). Which group was corrupted in transmission?',
  [(c(PAR[0]), c(PAR[0]), '有 4 個 1，是偶數。', 'It has 4 ones, an even number.'),
   (c(PAR[1]), c(PAR[1]), '有 4 個 1，是偶數。', 'It has 4 ones, an even number.'),
   (c(PAR[2]), c(PAR[2]), OK + '有 5 個 1，是奇數，不符合偶同位。', OKE + 'It has 5 ones, an odd number, which breaks even parity.'),
   (c(PAR[3]), c(PAR[3]), '0 個 1，0 是偶數。', 'It has 0 ones, and 0 is even.')], 2,
  check=[o % 2 for o in ones] == [0, 0, 1, 0])

DATA7 = '1010110'; pb = '1' if DATA7.count('1') % 2 == 0 else '0'
S('b', '〔2024 1B Q4(a)(ii)〕', '以<b>奇</b>同位檢測傳送 7 位元數據 <code>1010110</code>，同位位元加在最後。傳送的位元模式是甚麼？', 'The 7-bit data <code>1010110</code> is sent using <b>odd</b> parity, with the parity bit added at the end. What bit pattern is sent?',
  [(c('1010 1100'), c('1010 1100'), '加上 0 後只有 4 個 1，是偶數。', 'Adding 0 leaves 4 ones, an even number.'),
   (c('1010 1101'), c('1010 1101'), OK + '數據有 4 個 1，要加上 1 令 1 的總數成為奇數（5 個）。', OKE + 'The data has 4 ones, so 1 is added to make the total odd (5).'),
   (c('1101 0110'), c('1101 0110'), '這是把同位位元加在最前；題目要求加在最後。', 'This puts the parity bit at the front; it must go at the end.'),
   (c('0101 0110'), c('0101 0110'), '同位位元加在最前，而且加上 0 後只有 4 個 1，不是奇數。', 'The parity bit is at the front, and adding 0 leaves only 4 ones, which is not odd.')], 1,
  check=(DATA7 + pb) == '10101101')

CB('b', '〔2024 2B Q4(d)〕', 'pick2of3', [1], '下列有關同位檢測的描述，哪項／些正確？', 'Which of the following about parity checks is/are correct?',
   [('一個位元在傳送時出錯，可以偵測得到', 'An error in one bit during transmission can be detected', '正確：1 的數目的奇偶性會改變。', 'Correct: the number of ones changes from odd to even or the other way round.'),
    ('兩個位元同時出錯，可以偵測得到', 'Errors in two bits at the same time can be detected', '錯誤：兩個位元同時改變，1 的數目的奇偶性不變。', 'Incorrect: when two bits change, the parity stays the same.'),
    ('可以找出是哪一個位元出錯並自動更正', 'It can find which bit is wrong and correct it automatically', '錯誤：只能知道有錯，不知道哪一個位元出錯。', 'Incorrect: it only shows there is an error, not which bit.')])

S('b', '〔2023 1B Q4(d)(i)〕', '下列哪種方法可用來偵測數據在<b>傳送</b>時出現的錯誤？', 'Which of the following can detect errors that occur when data is <b>transmitted</b>?',
  [('範圍檢查', 'Range check', '範圍檢查是輸入時的有效性檢驗。', 'A range check is an input validation check.'),
   ('檢查數位', 'Check digit', '檢查數位是輸入時的有效性檢驗，不用於偵測傳輸錯誤。', 'A check digit validates input; it is not used for transmission errors.'),
   ('同位檢測', 'Parity check', OK + '同位位元隨數據傳送，接收方檢查 1 的數目便知道是否出錯。', OKE + 'The parity bit travels with the data, so the receiver can check the number of ones.'),
   ('雙重數據輸入', 'Double data entry', '雙重數據輸入是輸入時的驗證方法。', 'Double data entry is an input verification method.')], 2)

S('b', '', '下列哪項按由小至大的次序排列數據分級組織？', 'Which of the following lists the data hierarchy from smallest to largest?',
  [('欄 → 記錄 → 數據表 → 數據庫', 'Field → record → table → database', OK + '多個欄組成記錄，多個記錄組成數據表（檔案），多個數據表組成數據庫。', OKE + 'Fields make up a record, records make up a table (file), and tables make up a database.'),
   ('記錄 → 欄 → 數據表 → 數據庫', 'Record → field → table → database', '記錄由多個欄組成，欄較小。', 'A record is made up of fields, so a field is smaller.'),
   ('欄 → 數據表 → 記錄 → 數據庫', 'Field → table → record → database', '數據表由多個記錄組成。', 'A table is made up of records.'),
   ('數據庫 → 數據表 → 記錄 → 欄', 'Database → table → record → field', '這是由大至小的次序。', 'This is from largest to smallest.')], 0)

S('b', '〔2024 1B Q1(b)〕', '數據表 ATTEND 記錄員工每天的上班時間，欄位包括 <code>EID</code>（員工編號）、<code>ADATE</code>（日期）及 <code>TIME_IN</code>（上班時間）。每位員工每天只有一個記錄。主關鍵碼應是甚麼？',
  'The table ATTEND records the time staff start work each day. Its fields are <code>EID</code> (staff number), <code>ADATE</code> (date) and <code>TIME_IN</code> (time in). Each staff member has one record per day. What should the primary key be?',
  [(c('EID'), c('EID'), '同一員工每天都有記錄，EID 會重複。', 'The same staff member has a record every day, so EID repeats.'),
   (c('ADATE'), c('ADATE'), '同一天有多位員工的記錄，ADATE 會重複。', 'Many staff have records on the same day, so ADATE repeats.'),
   (c('EID + ADATE'), c('EID + ADATE'), OK + '每位員工每天只有一個記錄，兩者合起來是獨一的；複合主關鍵碼用「+」表示。', OKE + 'Each staff member has one record per day, so the two together are unique; a composite key is written with "+".'),
   (c('EID + ADATE + TIME_IN'), c('EID + ADATE + TIME_IN'), '主關鍵碼應用最少的欄位；EID + ADATE 已經足夠。', 'A primary key should use as few fields as possible; EID + ADATE is enough.')], 2)

S('b', '〔2016 1A Q3〕', '學生數據表包括下列欄位。哪個欄位最適合作主關鍵碼？', 'A student table has the following fields. Which field is the most suitable primary key?',
  [('學生編號', 'Student number', OK + '每位學生的編號獨一，而且不會是空值。', OKE + 'Each student\'s number is unique and never empty.'),
   ('姓名', 'Name', '可能有同名同姓的學生。', 'Two students may have the same name.'),
   ('班別', 'Class', '同一班有很多學生。', 'Many students are in the same class.'),
   ('出生日期', 'Date of birth', '不同學生可能同日出生。', 'Different students may share a birthday.')], 0)

CB('b', '〔2023 1A Q1〕', 'all3', [1, 2], '下列有關<b>直接存取</b>的描述，哪些正確？', 'Which of the following about <b>direct access</b> are correct?',
   [('可以按任意次序存取記錄', 'Records can be accessed in any order', '正確。', 'Correct.'),
    ('硬碟支援直接存取', 'A hard disk supports direct access', '正確。', 'Correct.'),
    ('必須由儲存媒體的開頭逐一讀取記錄', 'Records must be read one by one from the start of the storage medium', '錯誤：這是順序存取。', 'Incorrect: this is sequential access.')])

S('b', '', '下列哪項工作最適合以<b>順序存取</b>的儲存媒體進行？', 'Which of the following tasks is most suitable for a <b>sequential-access</b> storage medium?',
  [('每晚把全日的交易記錄備份到磁帶', 'Backing up the whole day\'s transaction records to tape every night', OK + '備份時所有記錄都按次序寫入，不需要跳到個別記錄。', OKE + 'During backup all records are written in order, with no need to jump to individual records.'),
   ('在自動櫃員機查詢戶口結餘', 'Checking an account balance at an ATM', '要即時找出個別戶口，需要直接存取。', 'Finding one account at once needs direct access.'),
   ('在圖書館查詢某本書是否在架上', 'Checking whether a book is on the shelf in a library', '要即時找出個別記錄，需要直接存取。', 'Finding one record at once needs direct access.'),
   ('網上訂購演唱會門票時選擇座位', 'Choosing seats when buying concert tickets online', '要即時讀取及更新個別座位，需要直接存取。', 'Reading and updating particular seats at once needs direct access.')], 0)

S('b', '', '職員把貨品編號 1593 輸入為 1539。這屬於哪種錯誤？', 'A clerk enters the product code 1593 as 1539. What kind of error is this?',
  [('數據來源錯誤', 'Source data error', '原本的數據是正確的。', 'The original data is correct.'),
   ('位置調換錯誤', 'Transposition error', OK + '9 和 3 的位置調換了。', OKE + 'The 9 and 3 have swapped places.'),
   ('溢出誤差', 'Overflow error', '溢出誤差是數值超出表示範圍。', 'An overflow error is a value going beyond the range that can be represented.'),
   ('傳輸錯誤', 'Transmission error', '錯誤在輸入時出現，不是在傳送時。', 'The error happens during input, not transmission.')], 1)

S('b', '〔2025 1A Q3〕', '數據控制的主要目的是甚麼？', 'What is the main purpose of data control?',
  [('確保輸入數據的準確性', 'To make sure the input data is accurate', OK + '2025 年只有 59% 考生答對同類題目。', OKE + 'Only 59% of candidates answered a similar question correctly in 2025.'),
   ('加快數據處理的速度', 'To speed up data processing', '數據控制會增加檢查步驟，目的不是加快處理。', 'Data control adds checks; speed is not its purpose.'),
   ('減少數據所佔的儲存空間', 'To reduce the storage space used by data', '這是數據壓縮的目的。', 'This is the purpose of data compression.'),
   ('防止黑客竊取數據', 'To stop hackers stealing data', '這是保安措施的目的。', 'This is the purpose of security measures.')], 0)

CB('b', '〔2022 1A Q3〕', 'all3', [1, 2], '網上報名表格以下拉式選單讓學生選擇班別，而不是讓學生自行輸入。這樣做有甚麼好處？', 'An online application form lets students choose their class from a drop-down list instead of typing it. What are the benefits?',
   [('避免輸入不存在的班別', 'It stops classes that do not exist being entered', '正確。', 'Correct.'),
    ('令輸入更方便', 'It makes input easier', '正確。', 'Correct.'),
    ('保證學生選擇的班別一定正確', 'It guarantees that the class chosen is correct', '錯誤：學生仍可能選錯另一個存在的班別。2022 年同類題目只有 39% 考生答對。', 'Incorrect: a student may still pick another class that exists. Only 39% of candidates answered a similar question correctly in 2022.')])

S('b', '', '老師把分數紙上的 67 分誤輸入為 76 分。下列哪種方法最能找出這個錯誤？', 'A teacher wrongly enters a mark of 67 on the mark sheet as 76. Which of the following is the best way to find this error?',
  [('範圍檢查（0 至 100）', 'Range check (0 to 100)', '76 在範圍內，會通過檢查。', '76 is within range, so it passes.'),
   ('類型檢查', 'Type check', '76 是數值，會通過檢查。', '76 is a number, so it passes.'),
   ('由另一人把輸入的分數與分數紙核對', 'Having another person check the entered marks against the mark sheet', OK + '這是驗證，可以找出合理但與來源不符的數據。', OKE + 'This is verification, which finds data that is reasonable but does not match the source.'),
   ('長度檢查（最多 3 個字符）', 'Length check (at most 3 characters)', '76 只有 2 個字符，會通過檢查。', '76 has 2 characters, so it passes.')], 2)

S('b', '', '「無用輸入，無用輸出」（GIGO）的意思是甚麼？', 'What does "garbage in, garbage out" (GIGO) mean?',
  [('輸入的數據有錯，系統輸出的資訊亦會有錯', 'If the input data is wrong, the information output will also be wrong', OK, OKE.rstrip()),
   ('系統會自動刪除無用的數據', 'The system automatically deletes useless data', 'GIGO 不是系統功能。', 'GIGO is not a system function.'),
   ('輸出的資訊越多，輸入的數據越少', 'The more information output, the less data input', '兩者沒有這種關係。', 'There is no such relationship.'),
   ('有效性檢驗可以找出所有錯誤數據', 'Validation can find all wrong data', '有效性檢驗只能找出不合理的數據。', 'Validation only finds unreasonable data.')], 0)

# ============================ A(c) 數據表示 ============================
def tc(b):
    b = b.replace(' ', ''); v = int(b, 2); return v - (1 << len(b)) if b[0] == '1' else v
def b8(v): return format(v & 0xFF, '08b')[:4] + ' ' + format(v & 0xFF, '08b')[4:]
def ovf(x, y):
    s = tc(x) + tc(y); return not (-128 <= s <= 127)

S('c', '〔2025 1A Q7〕', '一個顯示屏的每個像素以 5 個位元表示顏色。每個像素最多可以顯示多少種顏色？', 'Each pixel of a display uses 5 bits to represent its colour. At most how many colours can each pixel show?',
  [('5', '5', '這是位元數，不是組合數。', 'This is the number of bits, not the number of combinations.'),
   ('10', '10', '組合數是 2⁵，不是 5 × 2。', 'The number of combinations is 2⁵, not 5 × 2.'),
   ('25', '25', '組合數是 2⁵，不是 5²。', 'The number of combinations is 2⁵, not 5².'),
   ('32', '32', OK + 'n 個位元有 2ⁿ 種組合，2⁵ = 32。', OKE + 'n bits give 2ⁿ combinations, and 2⁵ = 32.')], 3, check=2**5 == 32)

S('c', '', '一個系統要以不同的位元模式表示 200 種產品類別。最少需要多少個位元？', 'A system needs a different bit pattern for each of 200 product categories. What is the minimum number of bits needed?',
  [('7', '7', '2⁷ = 128，不足 200。', '2⁷ = 128, which is fewer than 200.'),
   ('8', '8', OK + '2⁸ = 256 ≥ 200，而 2⁷ = 128 不足。', OKE + '2⁸ = 256 ≥ 200, while 2⁷ = 128 is not enough.'),
   ('100', '100', '每個位元有 2 種狀態，不用每兩種類別一個位元。', 'Each bit has 2 states; you do not need one bit for every two categories.'),
   ('200', '200', '不用每種類別一個位元。', 'You do not need one bit per category.')], 1, check=2**7 < 200 <= 2**8)

S('c', '', '十進制數 45 的二進制表示是甚麼？', 'What is the decimal number 45 in binary?',
  [(c('101101'), c('101101'), OK + '45 = 32 + 8 + 4 + 1。', OKE + '45 = 32 + 8 + 4 + 1.'),
   (c('101011'), c('101011'), '101011 = 43。', '101011 = 43.'),
   (c('110101'), c('110101'), '110101 = 53；餘數要由下而上排列。', '110101 = 53; the remainders must be read from bottom to top.'),
   (c('100101'), c('100101'), '100101 = 37。', '100101 = 37.')], 0,
  check=format(45, 'b') == '101101' and int('101011', 2) == 43 and int('110101', 2) == 53 and int('100101', 2) == 37)

S('c', '', '十六進制數 2B 的十進制值是甚麼？', 'What is the decimal value of the hexadecimal number 2B?',
  [('27', '27', '十六進制的 B 是 11，不是 7；而且 2 代表 2 × 16。', 'B in hexadecimal is 11, not 7, and 2 stands for 2 × 16.'),
   ('32', '32', '漏了加上 B（11）。', 'B (11) has not been added.'),
   ('43', '43', OK + '2 × 16 + 11 = 43。', OKE + '2 × 16 + 11 = 43.'),
   ('211', '211', '211 是十進制數 211，不是把 2 及 11 並排。', 'You cannot just write 2 and 11 side by side.')], 2, check=int('2B', 16) == 43)

S('c', '', '二進制數 <code>1101 0110</code> 的十六進制表示是甚麼？', 'What is the binary number <code>1101 0110</code> in hexadecimal?',
  [('C6', 'C6', '1101 是 13，即 D，不是 C。', '1101 is 13, which is D, not C.'),
   ('D6', 'D6', OK + '每 4 個位元一組：1101 = D，0110 = 6。', OKE + 'Group into 4 bits: 1101 = D and 0110 = 6.'),
   ('6D', '6D', '兩組的次序倒轉了。', 'The two groups are in the wrong order.'),
   ('214', '214', '214 是十進制值，不是十六進制。', '214 is the decimal value, not hexadecimal.')], 1, check=format(0b11010110, 'X') == 'D6')

S('c', '', '下列三個數值：<br>(1) 二進制 <code>1001 0110</code>　(2) 十六進制 9A　(3) 十進制 148<br>按由小至大排列，次序是甚麼？', 'Arrange the following values in ascending order:<br>(1) binary <code>1001 0110</code>　(2) hexadecimal 9A　(3) decimal 148',
  [('(3)、(1)、(2)', '(3), (1), (2)', OK + '(1) = 150，(2) = 154，(3) = 148。', OKE + '(1) = 150, (2) = 154, (3) = 148.'),
   ('(1)、(3)、(2)', '(1), (3), (2)', '(1) 是 150，比 148 大。', '(1) is 150, which is greater than 148.'),
   ('(3)、(2)、(1)', '(3), (2), (1)', '(2) 是 154，比 150 大。', '(2) is 154, which is greater than 150.'),
   ('(2)、(1)、(3)', '(2), (1), (3)', '這是由大至小的次序。', 'This is from largest to smallest.')], 0,
  check=int('10010110', 2) == 150 and int('9A', 16) == 154)

S('c', '', '以 12 位元<b>無符號</b>二進制整數可以表示的最大值是甚麼？', 'What is the largest value that can be represented by a 12-bit <b>unsigned</b> binary integer?',
  [('2047', '2047', '2047 = 2¹¹ − 1，是 12 位元有符號整數的最大值。', '2047 = 2¹¹ − 1, the largest 12-bit signed value.'),
   ('4095', '4095', OK + '2¹² − 1 = 4095。', OKE + '2¹² − 1 = 4095.'),
   ('4096', '4096', '4096 是組合數，但由 0 開始，最大值是 4095。', '4096 is the number of combinations, but counting starts at 0, so the largest is 4095.'),
   ('144', '144', '最大值是 2¹² − 1，不是 12²。', 'The largest value is 2¹² − 1, not 12².')], 1, check=2**12 - 1 == 4095)

S('c', '〔2024 1A Q1〕', '以 8 位元二進制補碼表示的整數，範圍是甚麼？', 'What is the range of integers represented in 8-bit two\'s complement?',
  [('−127 至 +127', '−127 to +127', '這是符號及值或一補碼的範圍。', 'This is the range of sign-and-magnitude or ones\' complement.'),
   ('−128 至 +127', '−128 to +127', OK + '−2⁷ 至 2⁷ − 1；0 只有一種表示，所以負數多一個。2024 年只有 55% 考生答對。', OKE + '−2⁷ to 2⁷ − 1; 0 has only one representation, so there is one more negative value. Only 55% of candidates got this right in 2024.'),
   ('−128 至 +128', '−128 to +128', '共有 256 個值，連 0 在內正數只到 +127。', 'There are 256 values; with 0 included, the positives only go up to +127.'),
   ('0 至 255', '0 to 255', '這是 8 位元無符號整數的範圍。', 'This is the range of 8-bit unsigned integers.')], 1)

S('c', '', '十進制數 −30 以 8 位元二進制補碼表示是甚麼？', 'What is −30 in 8-bit two\'s complement?',
  [(c('1001 1110'), c('1001 1110'), '這是符號及值表示法。', 'This is sign-and-magnitude.'),
   (c('1110 0001'), c('1110 0001'), '這是一補碼，未加 1。', 'This is the ones\' complement; 1 has not been added.'),
   (c('1110 0010'), c('1110 0010'), OK + '30 = 0001 1110 → 反轉 1110 0001 → 加 1 = 1110 0010。', OKE + '30 = 0001 1110 → invert to 1110 0001 → add 1 = 1110 0010.'),
   (c('0001 1110'), c('0001 1110'), '這是 +30。', 'This is +30.')], 2, check=b8(-30) == '1110 0010')

S('c', '', '<code>1101 0110</code> 是一個 8 位元二進制補碼。它的十進制值是甚麼？', '<code>1101 0110</code> is an 8-bit two\'s complement number. What is its decimal value?',
  [('−42', '−42', OK + '214 − 256 = −42；或反轉加 1 得 0010 1010 = 42，再加上負號。', OKE + '214 − 256 = −42; or invert and add 1 to get 0010 1010 = 42, then make it negative.'),
   ('−86', '−86', '這是以符號及值解讀的結果。', 'This reads it as sign-and-magnitude.'),
   ('−41', '−41', '這是以一補碼解讀的結果。', 'This reads it as ones\' complement.'),
   ('214', '214', '這是以無符號整數解讀的結果。', 'This reads it as an unsigned integer.')], 0,
  check=tc('11010110') == -42 and -int('1010110', 2) == -86)

S('c', '', '以 4 位元二進制補碼可以表示的最小值是甚麼？', 'What is the smallest value that can be represented in 4-bit two\'s complement?',
  [('−7', '−7', '−7 是 4 位元符號及值的最小值。', '−7 is the smallest 4-bit sign-and-magnitude value.'),
   ('−8', '−8', OK + '−2³ = −8（1000）。', OKE + '−2³ = −8 (1000).'),
   ('−15', '−15', '4 位元共只有 16 個值，分佈在 −8 至 +7。', '4 bits give only 16 values, from −8 to +7.'),
   ('−16', '−16', '4 位元共只有 16 個值，分佈在 −8 至 +7。', '4 bits give only 16 values, from −8 to +7.')], 1, check=tc('1000') == -8)

OV = ['0101 0000 + 0011 0000', '0101 0000 + 1011 0000', '1100 0000 + 1110 0000', '0011 1111 + 0100 0000']
S('c', '〔2024 1A Q14〕', '下列哪個 8 位元二進制補碼加法會產生溢出誤差？', 'Which of the following additions of 8-bit two\'s complement numbers produces an overflow error?',
  [(c(OV[0]), c(OV[0]), OK + '80 + 48 = 128，超出 +127；兩個正數相加得出負數（1000 0000）。', OKE + '80 + 48 = 128, beyond +127; two positives give a negative (1000 0000).'),
   (c(OV[1]), c(OV[1]), '80 + (−80) = 0；正數加負數不會溢出。', '80 + (−80) = 0; a positive plus a negative never overflows.'),
   (c(OV[2]), c(OV[2]), '(−64) + (−32) = −96，在範圍內；忽略最左的進位。', '(−64) + (−32) = −96, within range; the carry out is ignored.'),
   (c(OV[3]), c(OV[3]), '63 + 64 = 127，剛好是最大值。', '63 + 64 = 127, exactly the largest value.')], 0,
  check=[ovf(*o.split(' + ')) for o in OV] == [True, False, False, False])

CB('c', '〔2021 1A Q2〕', 'all3', [1, 2], '進行 8 位元二進制補碼加法時，下列哪些結果表示出現了溢出誤差？', 'In 8-bit two\'s complement addition, which of the following results show an overflow error?',
   [('兩個正數相加，得出負數', 'Two positive numbers add up to a negative number', '正確。', 'Correct.'),
    ('兩個負數相加，得出正數', 'Two negative numbers add up to a positive number', '正確。', 'Correct.'),
    ('一個正數與一個負數相加，得出負數', 'A positive and a negative number add up to a negative number', '錯誤：正數加負數的結果一定在範圍內，不會溢出。', 'Incorrect: the sum of a positive and a negative is always within range.')])

S('c', '', '<code>0110 1011 + 0011 0110</code> 的結果是甚麼？（以 8 位元無符號二進制計算）', 'What is <code>0110 1011 + 0011 0110</code>? (8-bit unsigned binary)',
  [(c('1010 0001'), c('1010 0001'), OK + '107 + 54 = 161 = 1010 0001。', OKE + '107 + 54 = 161 = 1010 0001.'),
   (c('1001 0001'), c('1001 0001'), '漏了一個進位。', 'A carry has been missed.'),
   (c('1010 0011'), c('1010 0011'), '最右兩位的計算有誤：1 + 0 = 1，1 + 1 = 10。', 'The rightmost bits are wrong: 1 + 0 = 1 and 1 + 1 = 10.'),
   (c('0011 0101'), c('0011 0101'), '這是兩數相減的結果，不是相加。', 'This is the difference, not the sum.')], 0,
  check=0b01101011 + 0b00110110 == 0b10100001 and 0b01101011 - 0b00110110 == 0b00110101 and 0b01101011 + 0b00110110 - 0b10010001 == 16)

S('c', '', '<code>1001 0000 − 0011 0101</code> 的結果是甚麼？（以 8 位元無符號二進制計算）', 'What is <code>1001 0000 − 0011 0101</code>? (8-bit unsigned binary)',
  [(c('0110 0101'), c('0110 0101'), '這是逐位相減但沒有處理借位的結果。', 'This subtracts bit by bit without borrowing.'),
   (c('0101 1011'), c('0101 1011'), OK + '144 − 53 = 91 = 0101 1011。', OKE + '144 − 53 = 91 = 0101 1011.'),
   (c('0101 1101'), c('0101 1101'), '91 = 0101 1011，最右三位有誤。', '91 = 0101 1011; the rightmost three bits are wrong.'),
   (c('1100 0101'), c('1100 0101'), '這是兩數相加的結果。', 'This is the sum, not the difference.')], 1,
  check=0b10010000 - 0b00110101 == 0b01011011 and 0b10010000 + 0b00110101 == 0b11000101)

S('c', '〔2018 1A Q11〕', '電腦以 ASCII 儲存字串 <code>ICT2026</code>，每個字符佔 8 個位元。儲存這個字串需要多少個位元？', 'A computer stores the string <code>ICT2026</code> in ASCII, using 8 bits per character. How many bits are needed?',
  [('7', '7', '這是字符數目，不是位元數目。', 'This is the number of characters, not bits.'),
   ('14', '14', '每個字符佔 8 位元，不是 2 位元。', 'Each character takes 8 bits, not 2.'),
   ('56', '56', OK + '7 個字符 × 8 位元 = 56 位元；數字「2026」亦是 4 個字符。', OKE + '7 characters × 8 bits = 56 bits; the digits "2026" are 4 characters too.'),
   ('112', '112', 'ASCII 每個字符佔 8 位元，不是 16 位元。', 'Each ASCII character takes 8 bits, not 16.')], 2, check=len('ICT2026') * 8 == 56)

S('c', '〔2021 1A Q3〕', '在 ASCII 中，字母 <code>a</code> 的編碼以十六進制表示是 61。字母 <code>f</code> 的編碼以十六進制表示是甚麼？', 'In ASCII, the code of the letter <code>a</code> is 61 in hexadecimal. What is the code of <code>f</code> in hexadecimal?',
  [('65', '65', 'f 是 a 之後第 5 個字母：61 + 5 = 66。', 'f is 5 letters after a: 61 + 5 = 66.'),
   ('66', '66', OK + 'ASCII 的字母按次序編碼：61 + 5 = 66。', OKE + 'ASCII codes letters in order: 61 + 5 = 66.'),
   ('6F', '6F', '十六進制的 F 是 15，不是字母 f 的位置。', 'F in hexadecimal is 15, not the position of the letter f.'),
   ('102', '102', '102 是十進制值。', '102 is the decimal value.')], 1, check=format(ord('f'), 'X') == '66' and format(ord('a'), 'X') == '61')

S('c', '〔2024 1A Q5〕', '一份文件同時包含英文、繁體中文及日文。應以哪種字符集儲存？', 'A document contains English, Traditional Chinese and Japanese. Which character set should be used to store it?',
  [('ASCII', 'ASCII', 'ASCII 只可以表示英文字母及標點。', 'ASCII can only represent English letters and punctuation.'),
   ('Big-5', 'Big-5', 'Big-5 可表示繁體中文及英文，但不包括日文假名。', 'Big-5 covers Traditional Chinese and English, but not Japanese kana.'),
   ('GB', 'GB', 'GB 用於簡體中文。', 'GB is for Simplified Chinese.'),
   ('Unicode（例如 UTF-8）', 'Unicode (e.g. UTF-8)', OK + 'Unicode 包括全球現存的語言。', OKE + 'Unicode covers all living languages in the world.')], 3)

CB('c', '〔2023 1A Q13〕', 'all3', [1, 2], '下列有關 Big-5 的描述，哪些正確？', 'Which of the following about Big-5 are correct?',
   [('可以表示繁體中文字', 'It can represent Traditional Chinese characters', '正確。', 'Correct.'),
    ('可以表示英文字母', 'It can represent English letters', '正確：Big-5 包括 ASCII 字符。', 'Correct: Big-5 includes the ASCII characters.'),
    ('可以表示全球所有語言', 'It can represent all languages in the world', '錯誤：這是 Unicode。', 'Incorrect: that is Unicode.')])

S('c', '', '下列哪項是<b>模擬</b>數據？', 'Which of the following is <b>analogue</b> data?',
  [('水銀溫度計顯示的溫度', 'The temperature shown on a mercury thermometer', OK + '水銀柱的高度連續變化。', OKE + 'The height of the mercury column changes continuously.'),
   ('數碼相機拍攝的相片', 'A photo taken with a digital camera', '數碼相片以離散的像素值儲存。', 'A digital photo is stored as discrete pixel values.'),
   ('電腦內的 MP3 歌曲', 'An MP3 song on a computer', 'MP3 是數碼音效檔案。', 'MP3 is a digital audio file.'),
   ('電子手錶顯示的時間', 'The time shown on a digital watch', '電子手錶以數字逐步顯示時間，屬數碼。', 'A digital watch shows time in discrete steps.')], 0)

CB('c', '', 'all3', [1, 2], '志明以電腦錄音。下列哪些設定可以提高錄音的質素？', 'Chi-ming records sound on a computer. Which of the following settings improve the recording quality?',
   [('提高取樣率', 'Increasing the sampling rate', '正確：每秒取樣次數越多，越接近原音。', 'Correct: more samples per second are closer to the original sound.'),
    ('提高位元解像度', 'Increasing the bit resolution', '正確：每個樣本可以表示更多不同的音量級別。', 'Correct: each sample can represent more volume levels.'),
    ('改為儲存成 MP3 格式', 'Saving it in MP3 format instead', '錯誤：MP3 是有損壓縮，會降低質素。', 'Incorrect: MP3 is lossy compression and lowers the quality.')])

AUD = 2 * 16 * 44100 * 30 // 8
S('c', '', '一段 30 秒、未壓縮的立體聲錄音，取樣率是 44.1 kHz，位元解像度是 16 位元。檔案大小約是多少？', 'A 30-second uncompressed stereo recording has a sampling rate of 44.1 kHz and a bit resolution of 16 bits. What is the approximate file size?',
  [('約 2.5 MB', 'About 2.5 MB', '這是單聲道的大小；立體聲有 2 個聲道。', 'This is the mono size; stereo has 2 channels.'),
   ('約 5 MB', 'About 5 MB', OK + '2 × 16 × 44100 × 30 ÷ 8 = 5 292 000 字節 ≈ 5 MB。', OKE + '2 × 16 × 44100 × 30 ÷ 8 = 5 292 000 bytes ≈ 5 MB.'),
   ('約 40 MB', 'About 40 MB', '沒有把位元除以 8 轉為字節。', 'The bits have not been divided by 8 to get bytes.'),
   ('約 0.3 MB', 'About 0.3 MB', '漏乘了時間或取樣率。', 'The time or sampling rate has been left out.')], 1,
  check=4.9e6 < AUD < 5.3e6 and 2.4e6 < AUD / 2 < 2.7e6)

IMG = 800 * 600 * 24 // 8
S('c', '', '一張 800 × 600 像素、色彩深度為 24 位元的未壓縮 BMP 圖像，檔案大小約是多少？', 'An uncompressed BMP image is 800 × 600 pixels with a colour depth of 24 bits. What is its approximate file size?',
  [('約 1.4 MB', 'About 1.4 MB', OK + '800 × 600 × 24 ÷ 8 = 1 440 000 字節 ≈ 1.4 MB。', OKE + '800 × 600 × 24 ÷ 8 = 1 440 000 bytes ≈ 1.4 MB.'),
   ('約 11.5 MB', 'About 11.5 MB', '沒有把位元除以 8 轉為字節。', 'The bits have not been divided by 8.'),
   ('約 0.5 MB', 'About 0.5 MB', '漏乘了色彩深度；每像素佔 3 個字節。', 'The colour depth has been left out; each pixel takes 3 bytes.'),
   ('約 1.4 KB', 'About 1.4 KB', '單位錯誤：1 440 000 字節約為 1406 KB，即約 1.4 MB。', 'Wrong unit: 1 440 000 bytes is about 1406 KB, i.e. about 1.4 MB.')], 0,
  check=IMG == 1440000)

S('c', '〔2022 1A Q5〕', '一個 16 × 16 像素的黑白圖示（每個像素只有黑或白）最少需要多少個位元儲存？', 'A 16 × 16-pixel black-and-white icon (each pixel is either black or white) needs at least how many bits to store?',
  [('32', '32', '要計算像素總數 16 × 16，不是 16 + 16。', 'Count all 16 × 16 pixels, not 16 + 16.'),
   ('256', '256', OK + '每個像素 1 位元，16 × 16 = 256 位元。2022 年同類題目只有 39% 考生答對。', OKE + 'Each pixel needs 1 bit, and 16 × 16 = 256 bits. Only 39% of candidates answered a similar question correctly in 2022.'),
   ('2048', '2048', '黑白像素只需 1 位元，不是 8 位元。', 'A black-and-white pixel needs 1 bit, not 8.'),
   ('2²⁵⁶', '2²⁵⁶', '這是可以畫出的不同圖案數目，不是所需位元。', 'This is the number of different patterns, not the bits needed.')], 1, check=16 * 16 == 256)

CB('c', '〔2023 1A Q11〕', 'all3', [1, 2], '下列哪些圖像格式支援透明背景？', 'Which of the following image formats support transparent backgrounds?',
   [('PNG', 'PNG', '正確。', 'Correct.'),
    ('GIF', 'GIF', '正確。', 'Correct.'),
    ('JPG', 'JPG', '錯誤：JPG 不支援透明背景。', 'Incorrect: JPG does not support transparency.')])

S('c', '', '下列哪一組格式<b>全部</b>使用有損壓縮？', 'In which of the following are <b>all</b> the formats lossy?',
  [('JPG、MP3', 'JPG, MP3', OK, OKE.rstrip()),
   ('WAV、BMP', 'WAV, BMP', '兩者一般都沒有壓縮。', 'Both are usually uncompressed.'),
   ('PNG、MP3', 'PNG, MP3', 'PNG 是無損壓縮。', 'PNG uses lossless compression.'),
   ('JPG、PNG', 'JPG, PNG', 'PNG 是無損壓縮。', 'PNG uses lossless compression.')], 0)

S('c', '', '學會要設計一個標誌，日後會印在徽章及大型橫額上，放大後不可以變得模糊。應使用哪種圖像？', 'A club is designing a logo that will be printed on badges and large banners. It must not become blurred when enlarged. Which kind of image should be used?',
  [('向量圖形，例如 SVG', 'A vector graphic, e.g. SVG', OK + '向量圖形以數學公式描述，放大後仍然清晰。', OKE + 'Vector graphics are defined by formulas, so they stay sharp when enlarged.'),
   ('高壓縮比的 JPG 圖像', 'A highly compressed JPG image', 'JPG 是點陣圖，放大後會模糊，高壓縮比亦會降低質素。', 'JPG is a bitmap that blurs when enlarged, and high compression lowers quality.'),
   ('256 色的 GIF 圖像', 'A 256-colour GIF image', 'GIF 是點陣圖，放大後會出現鋸齒。', 'GIF is a bitmap and becomes jagged when enlarged.'),
   ('低解像度的 BMP 圖像', 'A low-resolution BMP image', 'BMP 是點陣圖，解像度低更易模糊。', 'BMP is a bitmap, and low resolution blurs even more.')], 0)

CB('c', '〔2020 1A Q8〕', 'pick2of3', [1], '老師以 PDF 而不是 DOCX 格式派發筆記。下列哪項／些是可能的原因？', 'A teacher sends out notes in PDF instead of DOCX format. What is/are the possible reason(s)?',
   [('在不同電腦及作業系統上顯示的版面一致', 'The layout looks the same on different computers and operating systems', '正確：2024 年 70% 考生答對同類題目。', 'Correct: 70% of candidates answered a similar question correctly in 2024.'),
    ('檔案可以包含超連結', 'The file can contain hyperlinks', '錯誤：DOCX 同樣可以包含超連結，這不是改用 PDF 的原因。', 'Incorrect: DOCX can also contain hyperlinks, so this is not a reason to choose PDF.'),
    ('PDF 檔案一定比 DOCX 檔案小', 'A PDF file is always smaller than a DOCX file', '錯誤：檔案大小視乎內容，PDF 不一定較小。', 'Incorrect: the size depends on the content; PDF is not always smaller.')])

S('c', '〔2018 1A Q4〕', '以 ZIP 壓縮一個 5 MB 的 MP3 檔案，最可能出現甚麼結果？', 'What is most likely to happen when a 5 MB MP3 file is compressed with ZIP?',
  [('檔案大小只會略為減少', 'The file size is only slightly reduced', OK + 'MP3 已經壓縮過，再壓縮效果不大。', OKE + 'MP3 is already compressed, so compressing again has little effect.'),
   ('檔案大小會減少一半以上', 'The file size is reduced by more than half', '已壓縮的檔案很難再大幅縮小。', 'An already compressed file can hardly be shrunk much more.'),
   ('音質會變差', 'The sound quality becomes worse', 'ZIP 是無損壓縮，解壓後與原檔相同。', 'ZIP is lossless, so the file is the same after decompression.'),
   ('檔案會被加密', 'The file is encrypted', '壓縮不等於加密。', 'Compression is not encryption.')], 0)

S('c', '〔2022 1A Q20〕', '有 50 個 700 GB 的錄影檔案。在不分拆及不壓縮檔案的情況下，最少需要多少個 4 TB 的硬碟儲存所有檔案？', 'There are fifty 700 GB video files. Without splitting or compressing the files, at least how many 4 TB hard disks are needed to store all of them?',
  [('5', '5', '5 是每個硬碟可放的檔案數目，不是硬碟數目。', '5 is the number of files per disk, not the number of disks.'),
   ('9', '9', '以總容量相除（50 × 700 GB ÷ 4 TB ≈ 8.5）會忽略了檔案不能分拆。', 'Dividing the total size (50 × 700 GB ÷ 4 TB ≈ 8.5) ignores that files cannot be split.'),
   ('10', '10', OK + '每個 4 TB 硬碟只放得下 5 個 700 GB 的檔案（4096 ÷ 700 ≈ 5.85），50 ÷ 5 = 10。2022 年同類題目只有 7% 考生答對。', OKE + 'Each 4 TB disk holds only 5 files of 700 GB (4096 ÷ 700 ≈ 5.85), and 50 ÷ 5 = 10. Only 7% of candidates answered a similar question correctly in 2022.'),
   ('18', '18', '每個硬碟可放 5 個檔案，不是 3 個。', 'Each disk holds 5 files, not 3.')], 2,
  check=(4096 // 700) == 5 and -(-50 * 700 // 4096) == 9 and (4000 // 700) == 5 and -(-50 // 5) == 10)

T100 = 100 * 1024 * 1024 * 8 / 20e6
S('c', '〔2024 1B Q2(b)(i)〕', '一個 100 MB 的檔案經 20 Mbps 的網絡傳送。不計其他因素，傳送時間約是多少？', 'A 100 MB file is sent over a 20 Mbps network. Ignoring other factors, about how long does it take?',
  [('約 5 秒', 'About 5 seconds', '沒有把字節乘以 8 轉為位元。', 'The bytes have not been multiplied by 8 to get bits.'),
   ('約 40 至 42 秒', 'About 40 to 42 seconds', OK + '100 × 8 ÷ 20 = 40 秒（檔案以 1024 計約 42 秒）；傳輸速率 1 Mbps = 1 000 000 bps。', OKE + '100 × 8 ÷ 20 = 40 s (about 42 s if the file uses 1024); 1 Mbps = 1 000 000 bps.'),
   ('約 2000 秒', 'About 2000 seconds', '應以檔案大小除以傳輸速率，不是相乘。', 'Divide the file size by the speed; do not multiply.'),
   ('約 0.6 秒', 'About 0.6 seconds', '單位換算有誤。', 'The unit conversion is wrong.')], 1, check=41 < T100 < 42.5)

# ============================ A(d) 數據操縱和分析 ============================
ZH_ROWS = [['學生編號', '姓名', '班別', '分數'], ['S01', '陳大文', '4A', '78'], ['S02', '李小明', '4B', '65'], ['S03', '張美儀', '4A', '92'], ['S04', '黃志強', '4C', '缺席'], ['S05', '何家欣', '4B', '65']]
EN_ROWS = [['Student ID', 'Name', 'Class', 'Mark'], ['S01', 'Chan Tai-man', '4A', '78'], ['S02', 'Lee Siu-ming', '4B', '65'], ['S03', 'Cheung Mei-yi', '4A', '92'], ['S04', 'Wong Chi-keung', '4C', 'ABS'], ['S05', 'Ho Ka-yan', '4B', '65']]
SZ, SE = sheet(ZH_ROWS), sheet(EN_ROWS)
D = [78, 65, 92, None, 65]; CL = ['4A', '4B', '4A', '4C', '4B']
nums = [x for x in D if x is not None]
def rank_desc(v, arr): return 1 + sum(1 for x in arr if x > v)
PZ, PE = '下列試算表記錄了學生的測驗分數。', 'The spreadsheet below records students\' test marks.'

S('d', '〔2024 1A Q11〕', PZ + SZ + '儲存格中輸入了公式 <code>=COUNT(D2:D6)</code>。結果是甚麼？', PE + SE + 'The formula <code>=COUNT(D2:D6)</code> is entered in a cell. What is the result?',
  [('5', '5', 'COUNT 只計算包含數值的儲存格；「缺席」是文字。', 'COUNT only counts cells containing numbers; "ABS" is text.'),
   ('4', '4', OK + 'D5 是文字，不計算在內。2024 年同類題目只有 38% 考生答對。', OKE + 'D5 is text and is not counted. Only 38% of candidates answered a similar question correctly in 2024.'),
   ('300', '300', '這是 SUM 的結果。', 'This is what SUM gives.'),
   ('3', '3', '兩個 65 分都要計算。', 'Both marks of 65 are counted.')], 1, check=len(nums) == 4 and sum(nums) == 300)

S('d', '〔2024 1A Q11〕', PZ + SZ + '儲存格中輸入了公式 <code>=RANK(D6,$D$2:$D$6)</code>。結果是甚麼？', PE + SE + 'The formula <code>=RANK(D6,$D$2:$D$6)</code> is entered in a cell. What is the result?',
  [('1', '1', 'RANK 預設由大至小排名，最大值（92）才排第 1。', 'RANK ranks from largest to smallest by default, so the largest value (92) is 1st.'),
   ('2', '2', '78 排第 2，65 比 78 小。', '78 is 2nd, and 65 is smaller than 78.'),
   ('3', '3', OK + '92 第 1、78 第 2，兩個 65 同樣排第 3。', OKE + '92 is 1st, 78 is 2nd, and both 65s are 3rd.'),
   ('4', '4', '同分的數值名次相同，都是第 3。', 'Equal values share the same rank, 3rd.')], 2, check=rank_desc(65, nums) == 3)

S('d', '', PZ + SZ + '儲存格中輸入了公式 <code>=SUMIF(C2:C6,"4B",D2:D6)</code>。結果是甚麼？', PE + SE + 'The formula <code>=SUMIF(C2:C6,"4B",D2:D6)</code> is entered in a cell. What is the result?',
  [('2', '2', '這是 COUNTIF 的結果（4B 有 2 位學生）。', 'This is what COUNTIF gives (4B has 2 students).'),
   ('65', '65', '4B 有兩位學生，兩個分數都要加起來。', '4B has two students, and both marks are added.'),
   ('130', '130', OK + '班別是 4B 的分數：65 + 65 = 130。', OKE + 'Marks of class 4B: 65 + 65 = 130.'),
   ('170', '170', '這是 4A 的總分。', 'This is the total for 4A.')], 2,
  check=sum(d for d, k in zip(D, CL) if k == '4B') == 130 and sum(d for d, k in zip(D, CL) if k == '4A') == 170)

S('d', '', PZ + SZ + '儲存格中輸入了公式 <code>=AVERAGE(D2:D6)</code>。結果是甚麼？', PE + SE + 'The formula <code>=AVERAGE(D2:D6)</code> is entered in a cell. What is the result?',
  [('60', '60', 'AVERAGE 會忽略文字儲存格，所以除以 4，不是 5。', 'AVERAGE ignores text cells, so it divides by 4, not 5.'),
   ('75', '75', OK + '(78 + 65 + 92 + 65) ÷ 4 = 75。', OKE + '(78 + 65 + 92 + 65) ÷ 4 = 75.'),
   ('78.5', '78.5', '要計算全部四個數值的平均。', 'All four numbers must be averaged.'),
   ('#VALUE!', '#VALUE!', 'AVERAGE 會忽略範圍內的文字，不會出錯。', 'AVERAGE ignores text in a range; it does not give an error.')], 1, check=sum(nums) / len(nums) == 75)

S('d', '〔2019 1B Q3(a)(i)〕', PZ + SZ + '儲存格 E3 輸入了公式：<br><code>=IF(D3>=80,"優",IF(D3>=60,"合格","不合格"))</code><br>E3 顯示甚麼？',
  PE + SE + 'Cell E3 contains the formula:<br><code>=IF(D3>=80,"Merit",IF(D3>=60,"Pass","Fail"))</code><br>What does E3 show?',
  [('優', 'Merit', 'D3 是 65，未達 80。', 'D3 is 65, which is below 80.'),
   ('合格', 'Pass', OK + '65 不是 ≥ 80，所以進入第二個 IF；65 ≥ 60，結果是「合格」。', OKE + '65 is not ≥ 80, so the second IF is checked; 65 ≥ 60 gives "Pass".'),
   ('不合格', 'Fail', '65 ≥ 60 成立。', '65 ≥ 60 is true.'),
   ('FALSE', 'FALSE', '兩個 IF 都有指定結果，不會顯示 FALSE。', 'Both IFs have results given, so FALSE is not shown.')], 1)

S('d', '', PZ + SZ + '儲存格中輸入了公式 <code>=IF(AND(D3>=60,C3="4A"),"Y","N")</code>。結果是甚麼？', PE + SE + 'The formula <code>=IF(AND(D3>=60,C3="4A"),"Y","N")</code> is entered in a cell. What is the result?',
  [('Y', 'Y', 'AND 要兩個條件同時成立；C3 是 4B。', 'AND needs both conditions to be true; C3 is 4B.'),
   ('N', 'N', OK + 'D3 ≥ 60 成立，但 C3 不是 4A，AND 的結果是 FALSE。', OKE + 'D3 ≥ 60 is true, but C3 is not 4A, so AND gives FALSE.'),
   ('TRUE', 'TRUE', 'IF 會顯示指定的 "Y" 或 "N"。', 'IF shows the given "Y" or "N".'),
   ('FALSE', 'FALSE', 'IF 會顯示指定的 "Y" 或 "N"。', 'IF shows the given "Y" or "N".')], 1)

S('d', '', PZ + SZ + '儲存格中輸入了公式 <code>=XLOOKUP("S09",A2:A6,B2:B6,"沒有")</code>。結果是甚麼？',
  PE + SE + 'The formula <code>=XLOOKUP("S09",A2:A6,B2:B6,"None")</code> is entered in a cell. What is the result?',
  [('何家欣', 'Ho Ka-yan', 'XLOOKUP 預設要完全符合，不會傳回最後一個值。', 'XLOOKUP looks for an exact match by default; it does not return the last value.'),
   ('沒有', 'None', OK + '找不到 S09，所以傳回第 4 個參數指定的值。', OKE + 'S09 is not found, so the value given in the 4th argument is returned.'),
   ('#N/A', '#N/A', '已指定找不到時的結果，不會顯示 #N/A。', 'A result for "not found" is given, so #N/A is not shown.'),
   ('0', '0', 'XLOOKUP 不會傳回 0。', 'XLOOKUP does not return 0.')], 1)

S('d', '', PZ + SZ + '老師要在 E2 輸入公式計算每位學生的分數出現了多少次，然後把公式向下複製到 E6。E2 應輸入哪條公式？',
  PE + SE + 'The teacher wants to enter a formula in E2 to count how many times each student\'s mark appears, then copy it down to E6. Which formula should be entered in E2?',
  [(c('=COUNTIF(D2:D6,D2)'), c('=COUNTIF(D2:D6,D2)'), '範圍沒有鎖定，複製到 E3 後會變成 D3:D7。', 'The range is not locked; in E3 it becomes D3:D7.'),
   (c('=COUNTIF($D$2:$D$6,D2)'), c('=COUNTIF($D$2:$D$6,D2)'), OK + '範圍用絕對參照固定，條件 D2 用相對參照，複製後會變成 D3、D4……', OKE + 'The range is fixed with absolute references, while D2 is relative and becomes D3, D4 … when copied.'),
   (c('=COUNTIF($D$2:$D$6,$D$2)'), c('=COUNTIF($D$2:$D$6,$D$2)'), '條件被鎖定，每行都只會計算 78 出現的次數。', 'The criterion is locked, so every row counts only 78.'),
   (c('=COUNT($D$2:$D$6,D2)'), c('=COUNT($D$2:$D$6,D2)'), 'COUNT 只計算數值的數目，不能按條件計算。', 'COUNT only counts numbers; it cannot count by a condition.')], 1)

S('d', '', '儲存格 F2 的公式是 <code>=$B2*C$1</code>。把它複製到 G3 後，公式會變成甚麼？', 'Cell F2 contains <code>=$B2*C$1</code>. What does the formula become when copied to G3?',
  [(c('=$B3*D$1'), c('=$B3*D$1'), OK + '向右移 1 欄、向下移 1 行：$B 固定欄、2 變 3；C 變 D、$1 固定行。', OKE + 'Moving 1 column right and 1 row down: $B keeps its column and 2 becomes 3; C becomes D and $1 keeps its row.'),
   (c('=$B2*D$1'), c('=$B2*D$1'), 'B2 的行號沒有鎖定，向下複製會變成 3。', 'The row of B2 is not locked, so it becomes 3.'),
   (c('=$C3*D$2'), c('=$C3*D$2'), '有 $ 的部分不會改變：$B 不變，$1 不變。', 'Parts with $ do not change: $B and $1 stay the same.'),
   (c('=$B3*C$1'), c('=$B3*C$1'), 'C 的欄沒有鎖定，向右複製會變成 D。', 'The column C is not locked, so it becomes D.')], 0)

S('d', '', '公式 <code>=MID("HKDSE2026",6,2)</code> 的結果是甚麼？', 'What is the result of <code>=MID("HKDSE2026",6,2)</code>?',
  [('"SE"', '"SE"', '第 4 至 5 個字符才是 SE。', 'SE is the 4th and 5th characters.'),
   ('"E2"', '"E2"', 'MID 由第 6 個字符開始，第 6 個字符是 2。', 'MID starts at the 6th character, which is 2.'),
   ('"20"', '"20"', OK + '由第 6 個字符起取 2 個字符：「20」。', OKE + 'Starting at the 6th character, 2 characters are taken: "20".'),
   ('"2026"', '"2026"', '只取 2 個字符。', 'Only 2 characters are taken.')], 2, check='HKDSE2026'[5:7] == '20')

S('d', '', '公式 <code>=LEN("ICT 2026")</code> 的結果是甚麼？', 'What is the result of <code>=LEN("ICT 2026")</code>?',
  [('7', '7', '空格亦是一個字符。', 'A space is a character too.'),
   ('8', '8', OK + '3 個字母 + 1 個空格 + 4 個數字 = 8。', OKE + '3 letters + 1 space + 4 digits = 8.'),
   ('4', '4', 'LEN 計算整個字串的字符數目。', 'LEN counts all characters in the string.'),
   ('2026', '2026', 'LEN 傳回字符數目，不是字串中的數字。', 'LEN returns the number of characters, not the number in the text.')], 1, check=len('ICT 2026') == 8)

S('d', '〔2026 1B Q1(b)〕', '儲存格 A1 的內容是 <code>tom@abc.edu.hk</code>。公式 <code>=LEFT(A1,FIND("@",A1)-1)</code> 的結果是甚麼？', 'Cell A1 contains <code>tom@abc.edu.hk</code>. What is the result of <code>=LEFT(A1,FIND("@",A1)-1)</code>?',
  [('"tom"', '"tom"', OK + 'FIND 找到「@」在第 4 個位置，減 1 後取左邊 3 個字符。', OKE + 'FIND gives 4 for "@", and taking 4 − 1 = 3 characters from the left gives "tom".'),
   ('"tom@"', '"tom@"', '公式已減 1，不包括「@」。', 'The formula subtracts 1, so "@" is not included.'),
   ('"abc"', '"abc"', 'LEFT 取左邊的字符。', 'LEFT takes characters from the left.'),
   ('4', '4', '4 是 FIND 的結果，公式最後以 LEFT 取出文字。', '4 is the result of FIND; LEFT then takes the text.')], 0,
  check='tom@abc.edu.hk'[:'tom@abc.edu.hk'.find('@')] == 'tom')

S('d', '', '公式 <code>=INT(-2.5)</code> 的結果是甚麼？', 'What is the result of <code>=INT(-2.5)</code>?',
  [('−2', '−2', 'INT 傳回不大於該數的最大整數，−2 比 −2.5 大。', 'INT returns the largest integer not greater than the number; −2 is greater than −2.5.'),
   ('−3', '−3', OK + 'INT 向較小的方向取整數，−2.5 → −3。', OKE + 'INT rounds down to the smaller integer: −2.5 → −3.'),
   ('−2.5', '−2.5', 'INT 只傳回整數。', 'INT returns an integer only.'),
   ('3', '3', 'INT 不會改變正負號。', 'INT does not change the sign.')], 1)

S('d', '', '公式 <code>=ROUND(3.456,1)</code> 的結果是甚麼？', 'What is the result of <code>=ROUND(3.456,1)</code>?',
  [('3', '3', '第二個參數 1 表示保留 1 個小數位。', 'The second argument 1 keeps 1 decimal place.'),
   ('3.4', '3.4', 'ROUND 會四捨五入，3.456 → 3.5。', 'ROUND rounds, so 3.456 → 3.5.'),
   ('3.5', '3.5', OK + '四捨五入至 1 個小數位。', OKE + 'Rounded to 1 decimal place.'),
   ('3.46', '3.46', '這是保留 2 個小數位的結果。', 'This keeps 2 decimal places.')], 2, check=round(3.456, 1) == 3.5)

S('d', '〔2021 1A Q13〕', '試算表記錄了數百次網上會議的出席紀錄，每行一個記錄，欄位包括「日期」、「會議編號」及「參加者」。要以樞紐分析表找出每位參加者出席了多少次會議，「參加者」應放在哪裏？',
  'A spreadsheet records attendance at hundreds of online meetings, one record per row, with the fields "Date", "Meeting ID" and "Participant". To find how many meetings each participant attended with a pivot table, where should "Participant" be put?',
  [('只放在「篩選」', 'In FILTERS only', '篩選只會選出部分記錄，不會逐人列出次數。', 'FILTERS only selects some records; it does not list a count per person.'),
   ('只放在「值」', 'In VALUES only', '這樣只得出一個總數，不會按參加者分行。', 'This gives one total, not a row for each participant.'),
   ('放在「欄」及「篩選」', 'In COLUMNS and FILTERS', '沒有放在「值」便不會計算次數。', 'Without VALUES nothing is counted.'),
   ('放在「列」及「值」（計數）', 'In ROWS and VALUES (count)', OK + '「列」令每位參加者一行，「值」以計數計算出席次數。2021 年同類題目只有 28% 考生答對。', OKE + 'ROWS gives each participant a row, and VALUES counts the records. Only 28% of candidates answered a similar question correctly in 2021.')], 3)

S('d', '〔2019 1A Q7〕', '下列 SQL 指令可以找出每班的學生人數：<br><code>SELECT CLASS, COUNT(*) FROM STUDENT GROUP BY CLASS</code><br>把數據匯出至試算表後，哪項功能可以得出相近的結果？',
  'The following SQL command finds the number of students in each class:<br><code>SELECT CLASS, COUNT(*) FROM STUDENT GROUP BY CLASS</code><br>After exporting the data to a spreadsheet, which feature gives a similar result?',
  [('排序', 'Sorting', '排序只改變次序，不會計算人數。', 'Sorting only changes the order; it does not count.'),
   ('篩選', 'Filtering', '篩選只顯示部分記錄。', 'Filtering only shows some records.'),
   ('樞紐分析表', 'Pivot table', OK + '以「班別」作列、「計數」作值，即可得出每班人數。2019 年同類題目只有 33% 考生答對。', OKE + 'With class in ROWS and a count in VALUES, it gives the number per class. Only 33% of candidates answered a similar question correctly in 2019.'),
   ('假設分析', 'What-if analysis', '假設分析用來比較不同輸入對結果的影響。', 'What-if analysis compares the effect of different inputs.')], 2)

S('d', '', '氣象站要展示一年內每月的平均氣溫變化。最適合用哪種圖表？', 'A weather station wants to show how the average temperature changes month by month over a year. Which chart is most suitable?',
  [('圓形圖', 'Pie chart', '圓形圖用來顯示各部分佔整體的比例。', 'A pie chart shows the proportion of each part of a whole.'),
   ('折線圖', 'Line chart', OK + '折線圖適合顯示數值隨時間的趨勢。', OKE + 'A line chart shows how values change over time.'),
   ('散點圖', 'Scatter chart', '散點圖用來顯示兩個變量之間的關係。', 'A scatter chart shows the relationship between two variables.'),
   ('雷達圖', 'Radar chart', '雷達圖用來比較多個項目的不同方面。', 'A radar chart compares several aspects of items.')], 1)

CB('d', '〔2020 1A Q10〕', 'pick2of3', [1, 3], '下列哪項／些工作適合使用試算表的「假設分析」？', 'For which of the following tasks is spreadsheet "what-if" analysis suitable?',
   [('估算不同票價下的總收入', 'Estimating the total income at different ticket prices', '適合：改變票價，觀察對總收入的影響。', 'Yes: change the price and see the effect on income.'),
    ('找出測驗分數高於 80 分的學生', 'Finding students who scored above 80 in a test', '不適合：這是篩選。', 'No: this is filtering.'),
    ('比較不同參加人數下的每人旅行費用', 'Comparing the cost per person of a trip for different numbers of people', '適合：改變人數，觀察對每人費用的影響。', 'Yes: change the number of people and see the effect on the cost.')])

S('d', '', PZ + SZ + '老師只想顯示 4A 班學生的記錄，並暫時隱藏其他記錄。應使用哪項功能？', PE + SE + 'The teacher wants to show only the records of class 4A and hide the others for now. Which feature should be used?',
  [('排序', 'Sorting', '排序會改變次序，但所有記錄仍會顯示。', 'Sorting changes the order, but all records are still shown.'),
   ('篩選', 'Filtering', OK + '篩選只顯示符合條件的記錄。', OKE + 'Filtering shows only the records that meet the condition.'),
   ('樞紐分析表', 'Pivot table', '樞紐分析表用來匯總數據。', 'A pivot table summarises data.'),
   ('假設分析', 'What-if analysis', '假設分析用來比較不同輸入的結果。', 'What-if analysis compares results of different inputs.')], 1)

S('d', '〔2024 1B Q1(a)(iv)〕', '老師要把學生記錄排列成：各班按班別次序排列，同一班內的學生按分數由高至低排列。應如何設定排序？', 'The teacher wants records ordered by class, and within each class by mark from highest to lowest. How should sorting be set?',
  [('主要鍵：分數（遞減）；次要鍵：班別（遞增）', 'Main key: mark (descending); secondary key: class (ascending)', '這樣全部學生會先按分數排列，同一班的學生會分散。', 'All students would be ordered by mark first, and classes would be mixed.'),
   ('主要鍵：班別（遞增）；次要鍵：分數（遞減）', 'Main key: class (ascending); secondary key: mark (descending)', OK + '先按班別分開，班別相同時再按分數由高至低排列。', OKE + 'Records are grouped by class first, then by mark from highest to lowest within a class.'),
   ('主要鍵：班別（遞增）；次要鍵：分數（遞增）', 'Main key: class (ascending); secondary key: mark (ascending)', '分數會由低至高排列。', 'Marks would go from lowest to highest.'),
   ('只以分數（遞減）排序', 'Sort by mark (descending) only', '同一班的學生不會排在一起。', 'Students of the same class would not be together.')], 1)

S('d', '〔2016 1A Q1〕', '試算表中要輸入股票編號，例如 00005、00700。這些儲存格應使用哪種格式？', 'Stock codes such as 00005 and 00700 are entered in a spreadsheet. Which cell format should be used?',
  [('數值格式', 'Number format', '數值格式會刪去前導零，00005 會變成 5。', 'Number format drops leading zeros, so 00005 becomes 5.'),
   ('文字格式', 'Text format', OK + '編號不用作計算，而且要保留前導零。', OKE + 'The codes are not used in calculations, and the leading zeros must be kept.'),
   ('百分比格式', 'Percentage format', '編號不是百分比。', 'The codes are not percentages.'),
   ('科學記數格式', 'Scientific notation format', '科學記數格式會刪去前導零。', 'Scientific notation drops leading zeros.')], 1)

# ---- SQL（以 sqlite 核對）----
MROWS = [('M01', 'Amy', '4A', 'R', 78), ('M02', 'Ben', '4B', 'G', 65), ('M03', 'Cathy', '5A', 'R', 92),
         ('M04', 'David', '4C', 'B', 55), ('M05', 'Eva', '4A', 'G', 80), ('M06', 'Fred', '5B', 'R', 60)]
db = sqlite3.connect(':memory:')
db.execute('CREATE TABLE MEMBER (MID TEXT, NAME TEXT, CLASS TEXT, HOUSE TEXT, SCORE INTEGER)')
db.executemany('INSERT INTO MEMBER VALUES (?,?,?,?,?)', MROWS)
q = lambda s: db.execute(s).fetchall()
MT = dbtable('MEMBER', ['MID', 'NAME', 'CLASS', 'HOUSE', 'SCORE'], MROWS)
MZ, ME = '參考以下數據表 MEMBER：' + MT, 'Refer to the table MEMBER below.' + MT

def sqlq(topic, src, sql, ask_zh, ask_en, opts, ans, check):
    S(topic, src, MZ + '執行以下 SQL 指令：<br><code>' + sql + '</code><br>' + ask_zh, ME + 'The following SQL command is executed:<br><code>' + sql + '</code><br>' + ask_en, opts, ans, check=check)

sql = "SELECT COUNT(*) FROM MEMBER WHERE HOUSE = 'R'"
sqlq('d', '〔2025 1A Q10〕', sql, '輸出是甚麼？', 'What is the output?',
  [('1', '1', 'COUNT(*) 只輸出一行，但數值是符合條件的記錄數目。', 'COUNT(*) gives one row, but its value is the number of matching records.'),
   ('3', '3', OK + 'HOUSE 是 R 的記錄有 M01、M03、M06。', OKE + 'M01, M03 and M06 have HOUSE R.'),
   ('6', '6', 'WHERE 只計算 HOUSE 是 R 的記錄。', 'WHERE counts only records with HOUSE R.'),
   ('230', '230', '這是 SUM(SCORE) 的結果。', 'This is SUM(SCORE).')], 1, check=q(sql) == [(3,)] and q("SELECT SUM(SCORE) FROM MEMBER WHERE HOUSE='R'") == [(230,)])

sql = 'SELECT HOUSE, SUM(SCORE) FROM MEMBER GROUP BY HOUSE'
sqlq('d', '〔2023 1B Q2(d)(ii)〕', sql, '輸出有多少行（不計標題）？', 'How many rows are output (excluding the heading)?',
  [('1', '1', 'GROUP BY 會為每個 HOUSE 輸出一行。', 'GROUP BY outputs one row per HOUSE.'),
   ('3', '3', OK + 'HOUSE 有 R、G、B 三組，每組一行。', OKE + 'There are three houses, R, G and B, one row each.'),
   ('6', '6', 'GROUP BY 會把同一 HOUSE 的記錄合併。', 'GROUP BY combines records of the same house.'),
   ('430', '430', '這是全部分數的總和。', 'This is the total of all scores.')], 1, check=len(q(sql)) == 3 and q('SELECT SUM(SCORE) FROM MEMBER') == [(430,)])

sql = "SELECT NAME FROM MEMBER WHERE CLASS LIKE '4%'"
sqlq('d', '〔2025 1B Q7(d)〕', sql, '輸出有多少行（不計標題）？', 'How many rows are output (excluding the heading)?',
  [('2', '2', "'4%' 包括 4A、4B 及 4C，不只 4A。", "'4%' includes 4A, 4B and 4C, not just 4A."),
   ('3', '3', '4A 有兩位會員，都要計算。', '4A has two members, and both count.'),
   ('4', '4', OK + "Amy（4A）、Ben（4B）、David（4C）、Eva（4A）；% 代表零個或多個字符。", OKE + 'Amy (4A), Ben (4B), David (4C) and Eva (4A); % stands for zero or more characters.'),
   ('6', '6', '5A 及 5B 不以 4 開頭。', '5A and 5B do not start with 4.')], 2, check=len(q(sql)) == 4)

sql = 'SELECT NAME FROM MEMBER WHERE SCORE BETWEEN 60 AND 80'
sqlq('d', '', sql, '輸出有多少行（不計標題）？', 'How many rows are output (excluding the heading)?',
  [('2', '2', 'BETWEEN 包括兩端的 60 及 80。', 'BETWEEN includes both ends, 60 and 80.'),
   ('3', '3', 'BETWEEN 包括兩端，80 分的 Eva 亦要計算。', 'BETWEEN includes both ends, so Eva with 80 counts too.'),
   ('4', '4', OK + 'Amy 78、Ben 65、Eva 80、Fred 60；BETWEEN 包括邊界值。', OKE + 'Amy 78, Ben 65, Eva 80 and Fred 60; BETWEEN includes the limits.'),
   ('5', '5', 'David 55 分不在範圍內。', 'David\'s 55 is outside the range.')], 2, check=len(q(sql)) == 4)

sql = 'SELECT NAME FROM MEMBER ORDER BY SCORE DESC'
sqlq('d', '', sql, '輸出的第一行是甚麼？', 'What is the first row of the output?',
  [('Amy', 'Amy', '沒有 ORDER BY 時才可能按原來次序輸出。', 'Original order applies only without ORDER BY.'),
   ('Cathy', 'Cathy', OK + 'DESC 由大至小排列，Cathy 的 92 分最高。', OKE + 'DESC sorts from largest to smallest, and Cathy\'s 92 is the highest.'),
   ('David', 'David', 'David 的分數最低，DESC 會把他排在最後。', 'David has the lowest score, so DESC puts him last.'),
   ('Fred', 'Fred', 'ORDER BY 按分數排列，不是按名字。', 'ORDER BY sorts by score, not name.')], 1, check=q(sql)[0] == ('Cathy',))

sql = 'SELECT CLASS FROM MEMBER GROUP BY CLASS HAVING COUNT(*) >= 2'
sqlq('d', '〔2024 1B Q1(b)(iii)〕', sql, '輸出是甚麼？', 'What is the output?',
  [('4A', '4A', OK + '只有 4A 有兩位會員。', OKE + 'Only 4A has two members.'),
   ('4A、4B', '4A, 4B', '4B 只有一位會員。', '4B has only one member.'),
   ('4A、5A', '4A, 5A', '5A 只有一位會員。', '5A has only one member.'),
   ('沒有輸出', 'No output', '4A 有兩位會員，符合 HAVING 的條件。', '4A has two members, which meets the HAVING condition.')], 0, check=q(sql) == [('4A',)])

sql = "SELECT AVG(SCORE) FROM MEMBER WHERE CLASS LIKE '5_'"
sqlq('d', '', sql, '輸出是甚麼？', 'What is the output?',
  [('60', '60', '5A 的 Cathy 亦符合條件。', 'Cathy in 5A also matches.'),
   ('76', '76', OK + "'5_' 是 5 之後再有一個字符：5A 的 92 及 5B 的 60，平均 76。", OKE + "'5_' is 5 followed by one character: 92 (5A) and 60 (5B), average 76."),
   ('152', '152', '這是 SUM，不是 AVG。', 'This is SUM, not AVG.'),
   ('71.7', '71.7', '只計算班別以 5 開頭的會員。', 'Only members whose class starts with 5 are included.')], 1, check=q(sql) == [(76.0,)])

sql = 'SELECT DISTINCT CLASS FROM MEMBER'
sqlq('d', '', sql, '輸出有多少行（不計標題）？', 'How many rows are output (excluding the heading)?',
  [('3', '3', '這是 HOUSE 的種類數目。', 'This is the number of houses.'),
   ('4', '4', '班別有 4A、4B、5A、4C、5B。', 'The classes are 4A, 4B, 5A, 4C and 5B.'),
   ('5', '5', OK + 'DISTINCT 刪去重複值，4A 只輸出一次。', OKE + 'DISTINCT removes duplicates, so 4A appears once.'),
   ('6', '6', 'DISTINCT 會刪去重複的 4A。', 'DISTINCT removes the repeated 4A.')], 2, check=len(q(sql)) == 5)

S('d', '〔2024 1A Q13〕', '體育會的會員數據表中，哪個欄位最適合使用布爾數據類型？', 'In a sports club\'s member table, which field is most suitable for the Boolean data type?',
  [('是否已繳交年費', 'Whether the annual fee has been paid', OK + '只有「是」或「否」兩個值。', OKE + 'It has only two values, yes or no.'),
   ('電話號碼', 'Phone number', '電話號碼應用字符型。', 'A phone number should be character data.'),
   ('會員級別（普通、銀卡、金卡）', 'Membership level (ordinary, silver, gold)', '有三個值，不能用布爾。', 'It has three values, so Boolean cannot be used.'),
   ('入會日期', 'Date joined', '應用日期型。', 'It should be a date.')], 0)

S('d', '', '健康中心的數據表要記錄學生的體重（公斤，準確至一個小數位）。這欄應使用哪種數據類型？', 'A health centre\'s table records students\' weights (kg, to one decimal place). Which data type should this field use?',
  [('整數', 'Integer', '整數不能儲存小數位。', 'Integers cannot store decimal places.'),
   ('實數', 'Real', OK + '實數可以儲存帶小數的數值。', OKE + 'Real numbers can store values with decimals.'),
   ('布爾', 'Boolean', '布爾只有真或假兩個值。', 'Boolean has only two values, true or false.'),
   ('字符', 'Character', '字符型不方便計算平均值等。', 'Character data cannot easily be used for calculations such as averages.')], 1)

S('d', '〔2017 1A Q10〕', '校長要一份按班別分組、列出各班平均分並可以列印的文件。在 DBMS 中應使用哪項功能？', 'The principal wants a printable document that groups students by class and lists each class\'s average mark. Which DBMS feature should be used?',
  [('表單', 'Form', '表單主要用來輸入數據。', 'A form is mainly for data entry.'),
   ('報表', 'Report', OK + '報表可按需要分組、計算並格式化，方便列印。', OKE + 'A report can group, calculate and format data for printing.'),
   ('數據表', 'Table', '數據表儲存原始記錄，不會分組列出平均分。', 'A table stores raw records and does not group or average them.'),
   ('排序', 'Sorting', '排序只改變次序。', 'Sorting only changes the order.')], 1)

CB('d', '〔2021 1A Q11〕', 'pick2of3', [1], '在 DBMS 中以表單輸入數據的主要好處是甚麼？', 'What is the main benefit of using a form to enter data in a DBMS?',
   [('減少輸入錯誤', 'Fewer input errors', '正確：表單可以加入下拉式選單及有效性檢驗。', 'Correct: a form can include drop-down lists and validation.'),
    ('縮短執行 SQL 查詢的時間', 'SQL queries run faster', '錯誤：表單與查詢速度無關。', 'Incorrect: forms do not affect query speed.'),
    ('減少數據庫所佔的儲存空間', 'The database takes up less storage space', '錯誤：表單不會減少儲存空間。2021 年同類題目只有 52% 考生答對。', 'Incorrect: forms do not save storage space. Only 52% of candidates answered a similar question correctly in 2021.')])

S('d', '〔2024 1B Q1(b)(iv)〕', '數據表已儲存每次測驗的分數。學校考慮另外再設一欄儲存每位學生的「平均分」。為甚麼一般<b>不</b>需要這樣做？', 'A table already stores the marks of every test. The school considers adding a field for each student\'s "average mark". Why is this usually <b>not</b> needed?',
  [('平均分是衍生數據，可以隨時用 SQL 計算出來', 'The average is derived data that can be calculated with SQL at any time', OK + '儲存衍生數據會浪費空間，而且分數更改後平均分可能不一致。', OKE + 'Storing derived data wastes space, and the average may become inconsistent when marks change.'),
   ('數據表最多只可以有 5 個欄位', 'A table can have at most 5 fields', '數據表沒有這個限制。', 'There is no such limit.'),
   ('平均分不可以是實數', 'An average cannot be a real number', '平均分可以是實數。', 'An average can be a real number.'),
   ('SQL 不能計算平均值', 'SQL cannot calculate averages', 'SQL 可以用 AVG 計算平均值。', 'SQL can use AVG to calculate averages.')], 0)

# ============================ 輸出 ============================
cnt = {}
out = []
for qd in QS:
    t = qd['topic']; cnt[t] = cnt.get(t, 0) + 1
    o = {'id': 'A-%s-%02d' % (t, cnt[t]), 'topic': t, 'src': qd['src'], 'unit': 'A'}
    for k in ('ans', 'fmt', 'truth'):
        if k in qd: o[k] = qd[k]
    o['zh'] = qd['zh']; o['en'] = qd['en']
    out.append(o)
head = '''/* 必修 A 資訊處理：MC 題庫（%d 題，不分難度）
   由 tools/build_a.py 產生，計算、進制轉換、試算表函數及 SQL 結果均經程式核對。
   欄位與 questions-c.js 相同。 */
window.QBANK = window.QBANK || [];
window.QBANK.push(
''' % len(out)
open(sys.argv[1], 'w', encoding='utf-8').write(head + ',\n'.join(json.dumps(o, ensure_ascii=False, separators=(',', ':')) for o in out) + '\n);\n')
print(len(out), cnt, file=sys.stderr)
