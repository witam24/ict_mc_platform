# 產生 questions-dse.js：HKDSE 卷一甲部答對率低於 50% 的原題（只收必修 A 至 E 課題），不作改寫。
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

# ============================ 必修 A ============================
CB('A', 'c', 2013, 11, 37, ALL3, [1, 2], '在 8 位元二進制反碼中，以下哪些運作可引致溢出誤差？', 'With 8-bit two\'s complement representation, which of the following operations can produce an overflow error?',
   [('兩個正整數相加', 'Addition of two positive integers', Y + '結果可能超過 +127。（試卷中文版的「反碼」即英文版的 two\'s complement，二補碼。）', YE + 'the result may go above +127.'),
    ('兩個負整數相加', 'Addition of two negative integers', Y + '結果可能小於 −128。', YE + 'the result may go below −128.'),
    ('一正整數和一負整數相加', 'Addition of a positive integer and a negative integer', N + '結果一定在兩數之間，不會超出範圍。', NE + 'the result always lies between the two numbers, so it stays in range.')])

S('A', 'd', 2013, 16, 39, '小嘉使用試算表的「假設」分析來解決一問題，以下哪一句子關於這項分析是正確的？', 'Cathy uses \'what-if\' analysis in a spreadsheet to solve a problem. Which of the following statements about the analysis is correct?',
  [('這項「假設」分析涉及不同數據集。', 'The \'what-if\' analysis involves different data sets.', OK + '假設分析以不同的輸入數據集，比較對結果的影響。', OKE + 'What-if analysis compares the effect of different sets of input data on the result.'),
   ('這項「假設」分析涉及這個問題的不同描述。', 'The \'what-if\' analysis involves different descriptions of the problem.', '問題本身不變，改變的是輸入數據。', 'The problem stays the same; only the input data changes.'),
   ('這個問題涉及一數據庫檔案。', 'The problem involves a database file.', '假設分析在試算表內進行，不需要數據庫檔案。', 'What-if analysis is done in a spreadsheet and needs no database file.'),
   ('這個問題涉及一文件檔案。', 'The problem involves a document file.', '假設分析與文件檔案無關。', 'What-if analysis has nothing to do with document files.')], 0)

S('A', 'c', 2015, 2, 23, '把下列 4 個位元二進制補碼數字，以遞增方式排列。<br>(1) <code>1000</code>　(2) <code>0100</code>　(3) <code>0111</code>　(4) <code>1111</code>',
  'Arrange the following 4-bit numbers using two\'s complement representation in ascending order.<br>(1) <code>1000</code>　(2) <code>0100</code>　(3) <code>0111</code>　(4) <code>1111</code>',
  [('(4) < (1) < (3) < (2)', '(4) < (1) < (3) < (2)', '1111 是 −1，比 1000（−8）大。', '1111 is −1, which is greater than 1000 (−8).'),
   ('(1) < (4) < (2) < (3)', '(1) < (4) < (2) < (3)', OK + '(1) = −8，(4) = −1，(2) = 4，(3) = 7。', OKE + '(1) = −8, (4) = −1, (2) = 4, (3) = 7.'),
   ('(2) < (3) < (1) < (4)', '(2) < (3) < (1) < (4)', '最左位元是 1 的是負數，應排在前面。', 'Numbers starting with 1 are negative and come first.'),
   ('(3) < (2) < (4) < (1)', '(3) < (2) < (4) < (1)', '這是把它們當作無符號數字的相反次序。', 'This treats them as unsigned numbers, in reverse.')], 1)

S('A', 'c', 2015, 5, 46, '有 10,000 名選手參加某馬拉松比賽。每名選手的其中一隻鞋內附貼了一枚 RFID（無線射頻識別系統）標籤，儲存獨一識別號碼。每枚標籤最少需要多少儲存容量？',
  '10,000 runners participate in a marathon competition. Each runner has a unique identity code stored in a RFID (radio-frequency identification) tag on one of his or her shoes. What is the minimum storage size required in each tag?',
  [('1 字節', '1 byte', '1 字節只有 2⁸ = 256 種組合。', '1 byte gives only 2⁸ = 256 combinations.'),
   ('2 字節', '2 bytes', OK + '2 字節 = 16 位元，有 2¹⁶ = 65 536 種組合，足夠 10 000 名選手。', OKE + '2 bytes = 16 bits, giving 2¹⁶ = 65 536 combinations, enough for 10 000 runners.'),
   ('3 字節', '3 bytes', '2 字節已經足夠。', '2 bytes are already enough.'),
   ('4 字節', '4 bytes', '若以文字儲存 4 位數字才需更多字節；以二進制儲存 2 字節已足夠。', '2 bytes in binary are already enough.')], 1)

S('A', 'd', 2016, 1, 37, '在試算表儲存格內輸入某體育學會的 5 位數字會員號碼 00001, 00002, ..., 99999，須使用下列哪個儲存格格式？',
  'In a spreadsheet, 5-digit membership numbers for a sports club, 00001, 00002, ..., 99999, are entered in some cells. Which of the following cell formats should be used?',
  [('通用格式', 'General format', '通用格式會把 00001 當作數值 1，刪去前導零。', 'General format treats 00001 as the number 1 and drops the leading zeros.'),
   ('數值格式', 'Number format', '數值格式會刪去前導零。', 'Number format drops the leading zeros.'),
   ('文字格式', 'Text format', OK + '會員號碼不用作計算，以文字格式才可保留前導零。', OKE + 'Membership numbers are not used in calculations, and text format keeps the leading zeros.'),
   ('科學記號格式', 'Scientific notation format', '科學記號格式用於很大或很小的數值。', 'Scientific notation is for very large or very small numbers.')], 2)

S('A', 'c', 2016, 2, 18, '某裝置分別使用 8 個位元和 16 個位元來儲存一個字符和一個整數。需要多少個字節來儲存字串「<code>HKDSE5</code>」？',
  'In a device, 8 bits and 16 bits are used to store a character and an integer respectively. How many bytes are required to store the string \'<code>HKDSE5</code>\'?',
  [('6 個字節', '6 bytes', OK + '字串中的「5」也是字符，6 個字符 × 1 字節 = 6 字節。', OKE + 'The "5" in a string is also a character, so 6 characters × 1 byte = 6 bytes.'),
   ('7 個字節', '7 bytes', '「5」是字符，不是以 16 位元儲存的整數。', 'The "5" is a character, not a 16-bit integer.'),
   ('48 個字節', '48 bytes', '48 是位元數目，不是字節。', '48 is the number of bits, not bytes.'),
   ('56 個字節', '56 bytes', '單位及計算都有誤。', 'Both the unit and the working are wrong.')], 0)

S('A', 'c', 2016, 8, 39, '<code>1111 1111</code> 是一個 8 位二進制補碼數字，其十進制數值是什麼？', '<code>11111111</code> is an 8-bit number using two\'s complement representation. What is its decimal value?',
  [('−1', '−1', OK + '反轉得 0000 0000，加 1 得 1，所以是 −1；或 255 − 256 = −1。', OKE + 'Inverting gives 0000 0000, adding 1 gives 1, so it is −1; or 255 − 256 = −1.'),
   ('0', '0', '0 是 0000 0000。', '0 is 0000 0000.'),
   ('1', '1', '最左位元是 1，表示負數。', 'The leftmost bit is 1, so it is negative.'),
   ('255', '255', '這是以無符號整數解讀的結果。', 'This reads it as an unsigned integer.')], 0)

S('A', 'd', 2017, 10, 44, '在數據庫管理系統內使用表格的主要好處是什麼？', 'What is the major benefit of using a form in a database management system?',
  [('簡化輸入數據', 'Simplifies data entry.', OK + '表格（表單）提供易用的輸入介面，亦可減少輸入錯誤。', OKE + 'A form gives an easy input interface and can reduce input errors.'),
   ('簡化列印報告', 'Simplifies report printing.', '列印報告用報表功能。', 'Reports are printed with the report feature.'),
   ('節省儲存空間', 'Saves storage space.', '表格不會減少儲存空間。', 'A form does not save storage space.'),
   ('在單一數據庫表篩選數據', 'Filters data in a single database table.', '篩選數據用篩選或查詢功能。', 'Filtering uses the filter or query feature.')], 0)

S('A', 'c', 2017, 12, 39, '下列運算涉及 8 位二補碼數字。哪一項會產生上溢錯誤？', 'The following calculations involve 8-bit numbers using two\'s complement representation. Which one will generate an overflow error?',
  [('<code>0001 0101 + 1000 1000</code>', '<code>0001 0101 + 1000 1000</code>', '21 + (−120) = −99，正數加負數不會溢出。', '21 + (−120) = −99; a positive plus a negative never overflows.'),
   ('<code>0111 0011 + 1000 1000</code>', '<code>0111 0011 + 1000 1000</code>', '115 + (−120) = −5，不會溢出。', '115 + (−120) = −5; no overflow.'),
   ('<code>1100 0110 + 1000 1000</code>', '<code>1100 0110 + 1000 1000</code>', OK + '(−58) + (−120) = −178，小於 −128；兩個負數相加得出正數 0100 1110。', OKE + '(−58) + (−120) = −178, below −128; two negatives give the positive 0100 1110.'),
   ('<code>1111 1100 + 1000 1000</code>', '<code>1111 1100 + 1000 1000</code>', '(−4) + (−120) = −124，在範圍內。', '(−4) + (−120) = −124, within range.')], 2)

S('A', 'c', 2018, 7, 48, '某公司設計了一個處理員工記錄的流動應用程式。每筆記錄中，以 10 個位元來儲存員工號碼和 12 個字節來儲存中文姓名。這個流動應用程式可支援多少筆員工記錄？',
  'A company designs a mobile application to process staff records. In each record, 10 bits are used to store staff numbers and 12 bytes are used to store Chinese names. How many staff records can the mobile application support?',
  [('2¹⁰', '2¹⁰', OK + '每筆記錄有獨一的員工號碼，10 位元只有 2¹⁰ 個不同號碼；姓名可以重複，與記錄數目無關。', OKE + 'Each record needs a unique staff number, and 10 bits give only 2¹⁰ different numbers; names can repeat and do not limit the number of records.'),
   ('2¹²', '2¹²', '12 是姓名的字節數，與記錄數目無關。', '12 is the number of bytes for names, which does not limit the records.'),
   ('2²²', '2²²', '不應把員工號碼的位元與姓名的字節相加。', 'Do not add the bits of the staff number to the bytes of the name.'),
   ('2⁹⁶', '2⁹⁶', '12 字節 = 96 位元是姓名，同名的員工可以有不同記錄。', '12 bytes = 96 bits are for names; staff with the same name can have different records.')], 0)

S('A', 'c', 2018, 11, 38, '某文字檔包含字符串「<code>*IT*</code>」。志明利用一個程式去檢視該字符串以十六進制表示的 ASCII 編碼，如下展示：<br><code>2A 49 54 2A</code><br>儲存該字符串需要多少個位元？',
  'A text file contains a character string \'<code>*IT*</code>\'. Peter uses a program to view the ASCII codes of the character string in the hexadecimal number system, as shown below:<br><code>2A 49 54 2A</code><br>How many bits are required to store the character string?',
  [('8', '8', '每個字符要 8 位元，4 個字符共 32 位元。', 'Each character needs 8 bits, so 4 characters need 32 bits.'),
   ('16', '16', '每個十六進制數字代表 4 位元，每個字符有 2 個十六進制數字，即 8 位元。', 'Each hex digit is 4 bits, and each character has 2 hex digits, i.e. 8 bits.'),
   ('32', '32', OK + '4 個字符 × 8 位元 = 32 位元。', OKE + '4 characters × 8 bits = 32 bits.'),
   ('64', '64', '每個字符是 8 位元，不是 16 位元。', 'Each character is 8 bits, not 16.')], 2)

CB('A', 'c', 2018, 12, 24, ALL3, [1, 2, 3], '下列哪些元素可以包括在 PDF 檔案內？', 'Which of the following elements can be included in a PDF file?',
   [('照片', 'Photos', Y + 'PDF 可以包含圖像。', YE + 'PDF can contain images.'),
    ('視像', 'Videos', Y + 'PDF 可以嵌入多媒體元素。', YE + 'PDF can embed multimedia.'),
    ('超連結', 'Hyperlinks', Y + 'PDF 可以包含超連結。', YE + 'PDF can contain hyperlinks.')])

CB('A', 'c', 2019, 1, 44, P2O3, [2], '下列哪項（些）關於二進制補碼的句子是正確的？', 'Which of the following statements about two\'s complement is/are correct?',
   [('算術運算中不會出現溢出誤差。', 'Overflow errors will not occur in arithmetic operations.', N + '兩個同號的數相加可能溢出。', NE + 'adding two numbers of the same sign may overflow.'),
    ('8 位元數字的最大值是 <code>0111 1111</code>。', 'The maximum value for an 8-bit number is <code>01111111</code>.', Y + '0111 1111 = +127。', YE + '0111 1111 = +127.'),
    ('8 位元數字的最小值是 <code>1111 1111</code>。', 'The minimum value for an 8-bit number is <code>11111111</code>.', N + '1111 1111 是 −1；最小值是 1000 0000（−128）。', NE + '1111 1111 is −1; the minimum is 1000 0000 (−128).')])

STU = '<div class="tablewrap"><table class="sheet"><caption>STUDENT</caption><tr><th>NAME</th><th>SID</th><th>CLASS</th></tr><tr><td>John Ho</td><td>18110</td><td>1A</td></tr><tr><td>Mary Li</td><td>09544</td><td>2C</td></tr><tr><td>Peter Wong</td><td>17623</td><td>3B</td></tr><tr><td>Greg Li</td><td>06308</td><td>2A</td></tr><tr><td>⋮</td><td>⋮</td><td>⋮</td></tr></table></div>'
CB('A', 'd', 2019, 6, 49, P2O3, [2], '參考以下數據庫表 STUDENT：' + STU + 'STUDENT 中的 SID 可能是什麼數據類型？', 'Refer to the following database table STUDENT.' + STU + 'What is/are the possible data type(s) for SID in STUDENT?',
   [('整數', 'Integer', N + '09544、06308 有前導零，以整數儲存會失去前導零。', NE + '09544 and 06308 have leading zeros, which an integer would lose.'),
    ('字符', 'Character', Y + '可以保留前導零；SID 不用作計算。', YE + 'it keeps the leading zeros, and SID is not used in calculations.'),
    ('布爾', 'Boolean', N + '布爾只有真或假兩個值。', NE + 'Boolean has only two values, true or false.')])

S('A', 'd', 2019, 7, 33, '參考以下數據庫表 STUDENT：' + STU + '將 STUDENT 匯出至試算表。哪項試算表功能可產生與在 DBMS 工具下執行下列 SQL 指令後的輸出相似？<br><code>SELECT CLASS, COUNT(*) FROM STUDENT GROUP BY CLASS</code>',
  'Refer to the following database table STUDENT.' + STU + 'STUDENT is exported into a spreadsheet. What spreadsheet feature produces a similar output to executing the following SQL command in a DBMS tool?<br><code>SELECT CLASS, COUNT(*) FROM STUDENT GROUP BY CLASS</code>',
  [('排序', 'Sorting', '排序只改變次序，不會計算每班人數。', 'Sorting only changes the order; it does not count each class.'),
   ('在公式內使用儲存格參照', 'Cell references in formulas', '儲存格參照本身不會按班別分組計算。', 'Cell references alone do not group and count by class.'),
   ('物件連結與嵌入', 'Object Linking and Embedding', '這是把其他程式的物件放入文件的功能。', 'This puts objects from other programs into a file.'),
   ('樞紐分析表', 'Pivot table', OK + '以 CLASS 作列、計數作值，即可得出每班人數。', OKE + 'With CLASS in ROWS and a count in VALUES, it gives the number in each class.')], 3)

CB('A', 'c', 2020, 8, 41, P2O3, [2], '莉莉傳送了附有一份文件的電郵，該文件是 PDF 格式，而不是 DOC 格式。原因可能是什麼？', 'Mary sends an email with a document in PDF instead of DOC format. What is/are the possible reason(s) for this?',
   [('可加密此文件。', 'The document can be encrypted.', N + 'DOC 文件同樣可以加密，這不是改用 PDF 的原因。', NE + 'DOC files can also be encrypted, so this is not a reason to choose PDF.'),
    ('可保留此文件的頁面設計。', 'The page layout of the document can be preserved.', Y + 'PDF 在不同電腦上顯示的版面一致。', YE + 'PDF looks the same on different computers.'),
    ('可包含多媒體元素。', 'Multimedia elements can be included.', N + 'DOC 文件同樣可以包含多媒體元素。', NE + 'DOC files can also include multimedia.')])

S('A', 'c', 2021, 2, 42, '下列哪個以 8 位元二進制補碼表示數字的加法運算，會引至上溢錯誤？', 'Which of the following additions of numbers in 8-bit two\'s complement representation will result in an overflow error?',
  [('<code>0011 0110 + 0011 1100</code>', '<code>0011 0110 + 0011 1100</code>', '54 + 60 = 114，在範圍內。', '54 + 60 = 114, within range.'),
   ('<code>0100 0010 + 1000 0001</code>', '<code>0100 0010 + 1000 0001</code>', '66 + (−127) = −61，正數加負數不會溢出。', '66 + (−127) = −61; a positive plus a negative never overflows.'),
   ('<code>1001 1100 + 1111 0110</code>', '<code>1001 1100 + 1111 0110</code>', '(−100) + (−10) = −110，在範圍內。', '(−100) + (−10) = −110, within range.'),
   ('<code>1011 1010 + 1100 0100</code>', '<code>1011 1010 + 1100 0100</code>', OK + '(−70) + (−60) = −130，小於 −128；兩個負數相加得出正數 0111 1110。', OKE + '(−70) + (−60) = −130, below −128; two negatives give the positive 0111 1110.')], 3)

S('A', 'b', 2022, 1, 39, '某電腦接收了三組數據序列如下，每組序列包含一個奇偶檢驗位，發現其中兩組序列在傳送時損壞了。<br>第一組：<code>0101 0111</code><br>第二組：<code>1101 0101</code><br>第三組：<code>1110 1011</code><br>以下哪項最能描述此情況？（損壞的數據序列；奇偶檢驗）',
  'A computer receives the three data sequences, shown below. Each sequence includes a parity bit. Two of the sequences are found to be corrupted during transmission.<br>First: <code>0101 0111</code><br>Second: <code>1101 0101</code><br>Third: <code>1110 1011</code><br>Which of the following best describes the situation? (Corrupted data sequence; Parity check)',
  [('第一組和第二組；偶數', 'The first and second; Even', OK + '第一、二組各有 5 個 1（奇數），第三組有 6 個 1（偶數）。只有兩組出錯，所以是偶檢驗下第一、二組損壞。', OKE + 'The first and second each have 5 ones (odd) and the third has 6 (even). Only two are corrupted, so it is even parity with the first two corrupted.'),
   ('第二組和第三組；偶數', 'The second and third; Even', '第三組有 6 個 1，符合偶檢驗。', 'The third has 6 ones, which fits even parity.'),
   ('第一組和第二組；奇數', 'The first and second; Odd', '第一、二組有奇數個 1，在奇檢驗下是正確的。', 'The first and second have an odd number of ones, which is correct under odd parity.'),
   ('第二組和第三組；奇數', 'The second and third; Odd', '第二組有 5 個 1，在奇檢驗下是正確的。', 'The second has 5 ones, which is correct under odd parity.')], 0)

S('A', 'a', 2022, 6, 43, '下列哪項是正確的？（資訊處理；例子）', 'Which of the following is correct? (Information process; Example)',
  [('數據收集；製作統計圖表', 'Data collection; Creating a statistical chart', '製作統計圖表屬數據演示。', 'Creating a chart is data presentation.'),
   ('數據預備；輸入前核實問卷資料', 'Data preparation; Validating questionnaires before input', OK + '輸入前檢查問卷屬數據預備。', OKE + 'Checking questionnaires before input is data preparation.'),
   ('數據處理；把問卷排序以便輸入數據', 'Data processing; Sorting questionnaires for data entry', '為輸入而排好問卷屬數據組織／預備，不是處理。', 'Sorting questionnaires for entry is organisation or preparation, not processing.'),
   ('數據組織；設計線上問卷', 'Data organisation; Designing an online questionnaire', '設計問卷屬數據收集的準備。', 'Designing a questionnaire prepares for data collection.')], 1)

CB('A', 'c', 2022, 11, 25, P2O3, [1], '為什麼字符在電腦內需要以一些例如 ASCII 的字符集來表示？', 'Why should characters be represented by character sets such as ASCII in computers?',
   [('標準化數據的表示', 'To standardise the data representation', Y + '不同電腦以相同編碼表示同一字符，才可以互通。', YE + 'computers must use the same code for each character to exchange data.'),
    ('加強數據加密', 'To enhance the data encryption', N + '字符集與加密無關。', NE + 'character sets have nothing to do with encryption.'),
    ('電腦內的數據是以二進制數字來儲存的', 'As data in computers is stored in binary numbers', N + '這只說明需要編碼，不是需要「字符集」標準的原因。2022 年只有 25% 考生答對。', NE + 'this only shows coding is needed, not why a standard character set is needed. Only 25% of candidates got this right in 2022.')])

S('A', 'c', 2022, 20, 7, '有一百個 300GB 的監控視像檔案。在沒有任何檔案重組和壓縮下，需要多少個 2TB 硬碟來儲存所有視像檔案呢？',
  'There are one hundred 300GB surveillance video files. Without any file reorganisation and compression, how many 2TB hard disks are needed to store all the video files?',
  [('15', '15', '以總容量 30 000 GB ÷ 2048 GB 計算會忽略檔案不能分拆。', 'Dividing the total 30 000 GB by 2048 GB ignores that files cannot be split.'),
   ('16', '16', '仍然是以總容量相除。', 'This still divides the total size.'),
   ('17', '17', OK + '每個 2 TB 硬碟只放得下 6 個 300 GB 檔案（2048 ÷ 300 ≈ 6.8），100 ÷ 6 ≈ 16.7，要 17 個。2022 年只有 7% 考生答對。', OKE + 'Each 2 TB disk holds only 6 files of 300 GB (2048 ÷ 300 ≈ 6.8), and 100 ÷ 6 ≈ 16.7, so 17 disks. Only 7% of candidates got this right in 2022.'),
   ('32', '32', '每個硬碟可放 6 個檔案，不是 3 個。', 'Each disk holds 6 files, not 3.')], 2)

CB('A', 'c', 2023, 4, 32, ALL3, [1, 2, 3], '在以下 8 位元表示法中，哪些會令整數 <code>01100000</code> 與 <code>01100000</code> 相加時產生溢出誤差？', 'In which of the following 8-bit representations will adding the integers <code>01100000</code> and <code>01100000</code> produce an overflow error?',
   [('符號及值', 'Sign-and-magnitude', Y + '96 + 96 = 192，超出 +127，結果的符號位變成 1。', YE + '96 + 96 = 192, beyond +127, and the sign bit becomes 1.'),
    ('一補碼', 'Ones\' complement', Y + '最大值同樣只有 +127。', YE + 'the maximum is also only +127.'),
    ('二補碼', 'Two\'s complement', Y + '最大值是 +127，192 超出範圍。2023 年只有 32% 考生答對。', YE + 'the maximum is +127, so 192 is out of range. Only 32% of candidates got this right in 2023.')])

CB('A', 'c', 2024, 3, 31, P2O3, [2, 3], '以下哪個／些是圖像檔案格式？', 'Which of the following is/are image file format(s)?',
   [('mov', 'mov', N + 'mov 是視像格式。', NE + 'mov is a video format.'),
    ('png', 'png', Y + 'png 是點陣圖像格式。', YE + 'png is a bitmap image format.'),
    ('ai', 'ai', Y + 'ai 是向量圖形格式。2024 年 64% 考生只選了 png。', YE + 'ai is a vector graphics format. In 2024, 64% of candidates chose png only.')])

S('A', 'd', 2024, 11, 38, '參考以下試算表：' + '<div class="tablewrap"><table class="sheet"><tr><th></th><th>A</th><th>B</th></tr><tr><th>1</th><td>Choice</td><td>Point</td></tr><tr><th>2</th><td>P</td><td>3</td></tr><tr><th>3</th><td>P</td><td>3</td></tr><tr><th>4</th><td>Q</td><td>3</td></tr><tr><th>5</th><td>Q</td><td>0</td></tr><tr><th>6</th><td>P</td><td>0</td></tr><tr><th>7</th><td>Q</td><td>0</td></tr></table></div>' + '以下兩條公式的結果是什麼？<br><code>=COUNT(B2:B7)</code>　<code>=RANK(3, B2:B7)</code>', 'Refer to the following spreadsheet.' + '<div class="tablewrap"><table class="sheet"><tr><th></th><th>A</th><th>B</th></tr><tr><th>1</th><td>Choice</td><td>Point</td></tr><tr><th>2</th><td>P</td><td>3</td></tr><tr><th>3</th><td>P</td><td>3</td></tr><tr><th>4</th><td>Q</td><td>3</td></tr><tr><th>5</th><td>Q</td><td>0</td></tr><tr><th>6</th><td>P</td><td>0</td></tr><tr><th>7</th><td>Q</td><td>0</td></tr></table></div>' + 'What are the results of the following two formulas?<br><code>=COUNT(B2:B7)</code>　<code>=RANK(3, B2:B7)</code>',
  [('3；1', '3; 1', 'COUNT 計算所有數值儲存格，0 亦是數值。', 'COUNT counts every number cell, and 0 is a number.'),
   ('3；2', '3; 2', 'COUNT 計算所有數值儲存格；RANK 預設由大至小，3 是最大值。', 'COUNT counts all number cells; RANK ranks from largest by default, and 3 is the largest.'),
   ('6；1', '6; 1', OK + 'B2:B7 六格都是數值；RANK 預設遞減，3 是最大值，排第 1。', OKE + 'All six cells in B2:B7 are numbers; RANK is descending by default, so 3, the largest, is 1st.'),
   ('6；2', '6; 2', 'RANK 預設由大至小排名，最大值 3 排第 1。', 'RANK ranks from largest by default, so 3 is 1st.')], 2)

# ============================ 必修 B ============================
S('B', 'a', 2012, 17, 48, '小芬打算把她的電腦由 DDR II 2G 667 MHz RAM 升級至有較高數據傳輸速率的 DDR III 2G 1333MHz RAM。她應該留意下列哪項特性？', 'Carey wants to upgrade the DDR II 2G 667 MHz RAM of her computer to DDR III 2G 1333MHz RAM with a higher data transfer rate. Which of the following features should be considered?',
  [('主機板設計', 'Motherboard design', OK + '主機板要支援新一代的 RAM，否則不能安裝。', OKE + 'The motherboard must support the new type of RAM, or it cannot be fitted.'),
   ('CPU 運算能力', 'CPU computational power', 'RAM 能否使用主要取決於主機板。', 'Whether the RAM can be used depends mainly on the motherboard.'),
   ('耗電量', 'Power consumption', '耗電量不是升級 RAM 時的主要考慮。', 'Power use is not the main concern when upgrading RAM.'),
   ('ROM 的大小', 'ROM size', 'ROM 與升級 RAM 無關。', 'ROM has nothing to do with upgrading RAM.')], 0)

CB('B', 'a', 2013, 22, 43, ALL3, [2, 3], '提取指令周期內會涉及下列哪些寄存器？', 'In an instruction fetch cycle, which of the following registers are involved?',
   [('累加器', 'Accumulator', N + '累加器在執行階段儲存運算結果。', NE + 'the accumulator stores results in the execute stage.'),
    ('記憶體數據寄存器（MDR）', 'Memory Data Register (MDR)', Y + '由記憶體讀出的指令先放在 MDR。', YE + 'the instruction read from memory is placed in the MDR.'),
    ('記憶體位址寄存器（MAR）', 'Memory Address Register (MAR)', Y + '要提取的指令位址放在 MAR。', YE + 'the address of the instruction is placed in the MAR.')])

S('B', 'a', 2015, 13, 42, '中央處理器（CPU）內，下列哪項部件由主記憶體提取指令？', 'Which of the following components in a Central Processing Unit (CPU) fetches an instruction from the main memory?',
  [('算術及邏輯運算部件（ALU）', 'Arithmetic and Logic Unit (ALU)', 'ALU 負責運算。', 'The ALU performs calculations.'),
   ('記憶體位址寄存器（MAR）', 'Memory Address Register (MAR)', 'MAR 只存放位址，不會主動提取指令。', 'The MAR only holds an address; it does not fetch instructions.'),
   ('程式計數器（PC）', 'Program Counter (PC)', 'PC 只存放下一個指令的位址。', 'The PC only holds the address of the next instruction.'),
   ('控制部件（CU）', 'Control Unit (CU)', OK + 'CU 負責提取及譯碼指令。', OKE + 'The CU fetches and decodes instructions.')], 3)

S('B', 'a', 2018, 22, 47, '下列哪句關於 CPU 內提取—譯碼—執行周期是正確的？', 'Which of the following statements about the fetch-decode-execute cycle in a CPU is correct?',
  [('在這周期中使用了寄存器。', 'Registers are used in the cycle.', OK + '例如 PC、MAR、MDR、IR 都在周期中使用。', OKE + 'For example, the PC, MAR, MDR and IR are all used.'),
   ('這周期是一個匯編語言程式。', 'The cycle is an assembly language program.', '這是 CPU 執行每個指令的過程，不是程式。', 'It is how the CPU carries out each instruction, not a program.'),
   ('這周期內指令的順序主要取決於 CPU 的時鐘頻率。', 'The sequence of the instructions in the cycle mainly depends on the CPU clock rate.', '時鐘頻率影響速度，不決定指令次序。', 'The clock rate affects speed, not the order of instructions.'),
   ('這周期主要是用作執行算術運算。', 'The cycle is mainly used to perform arithmetic operations.', '周期用於執行所有指令，不只算術運算。', 'The cycle carries out all kinds of instructions, not only arithmetic.')], 0)

CB('B', 'a', 2019, 17, 38, P2O3, [1], '志偉有一張音樂會電子入場券，入場券上有一個二維碼（QR 碼）。<br>下列哪項（些）關於電子入場券上的條碼的句子是正確的？', 'Peter has an e-ticket for a concert, which shows a 2D barcode (QR code).<br>Which of the following statements about the barcode on the e-ticket is/are correct?',
   [('即使條碼的一部分損毀，條碼上的資料仍可被解碼。', 'Information on the barcode may be decoded even if part of the barcode is damaged.', Y + '二維碼有糾錯功能。', YE + 'QR codes have error correction.'),
    ('每次只能把一種數據類型編碼，例如數字數據。', 'Only one type of data, such as numeric data, can be encoded at a time.', N + '二維碼可以同時包含數字、文字等。', NE + 'a QR code can hold digits, letters and more together.'),
    ('條碼最多可在三個方向成功掃描。', 'The barcode can be scanned successfully in a maximum of three directions.', N + '二維碼可以從任何方向掃描。', NE + 'a QR code can be scanned from any direction.')])

S('B', 'b', 2019, 18, 30, '下列哪個系統依賴網絡連接？', 'Which of the following systems depends on network connectivity?',
  [('實時系統', 'Real-time system', '實時系統可以在單一電腦運行，例如汽車的嵌入式系統。', 'A real-time system can run on one computer, e.g. a car\'s embedded system.'),
   ('單用戶系統', 'Single-user system', '單用戶系統不需要網絡。', 'A single-user system does not need a network.'),
   ('成批工作處理系統', 'Batch processing system', '成批處理可以在單一電腦進行。', 'Batch processing can run on one computer.'),
   ('分布式處理系統', 'Distributed processing system', OK + '分布式處理以網絡連接多部電腦分擔工作。2019 年只有 30% 考生答對。', OKE + 'Distributed processing shares work among computers linked by a network. Only 30% of candidates got this right in 2019.')], 3)

S('B', 'a', 2019, 19, 38, '把下列各項按數據傳輸速率以遞增方式排列。<br>(1) 固態硬碟（SSD）　(2) 快取記憶體　(3) RAM', 'Arrange the following in ascending order by data transfer rate.<br>(1) Solid State Drive (SSD)　(2) Memory cache　(3) RAM',
  [('(1)、(3)、(2)', '(1), (3), (2)', OK + 'SSD < RAM < 快取記憶體。', OKE + 'SSD < RAM < cache.'),
   ('(1)、(2)、(3)', '(1), (2), (3)', '快取記憶體比 RAM 快。', 'Cache is faster than RAM.'),
   ('(3)、(2)、(1)', '(3), (2), (1)', 'SSD 最慢，應排第一。', 'The SSD is the slowest and comes first.'),
   ('(3)、(1)、(2)', '(3), (1), (2)', 'RAM 比 SSD 快。', 'RAM is faster than an SSD.')], 0)

CB('B', 'b', 2019, 20, 44, ALL3, [1, 3], '下列哪些是典型電腦操作系統的主要網絡功能？', 'Which of the following are the major networking functions of a typical computer operating system?',
   [('允許電腦之間的通訊。', 'Allowing communication between computers', Y, YE.rstrip(': ') + '.'),
    ('控制兩台電腦之間連接的網絡頻寬。', 'Controlling the network bandwidth of a connection between two computers', N + '頻寬取決於網絡設備及連線，不是操作系統的主要網絡功能。', NE + 'bandwidth depends on network devices and links, not mainly on the OS.'),
    ('提供一些網絡安全措施，以保護電腦免被未經授權存取。', 'Providing some measure of network security to protect the computers from unauthorised access', Y + '例如內置防火牆。', YE + 'e.g. a built-in firewall.')])

S('B', 'a', 2020, 15, 47, '參考下列電腦 X、Y 和 Z 的規格。所有電腦使用相同的操作系統。' + '<div class="tablewrap"><table class="sheet"><tr><th></th><th>X</th><th>Y</th><th>Z</th></tr><tr><th>CPU</th><td>四核， 2.8 GHz</td><td>雙核， 1.8 GHz</td><td>四核， 2.4 GHz</td></tr><tr><th>RAM</th><td>4 GB</td><td>2 GB</td><td>4 GB</td></tr><tr><th>儲存裝置</th><td>2TB 硬碟機</td><td>512 GB SSD</td><td>512 GB SSD</td></tr><tr><th>網絡</th><td>LAN 埠 (1000 Mbps)</td><td>802.11ac WiFi</td><td>LAN 埠 (1000 Mbps)<br>802.11ac WiFi</td></tr></table></div>' + '哪台（些）電腦的啟動時間最短？', 'Refer to the following specifications of computers X, Y and Z. All computers use the same operating system.' + '<div class="tablewrap"><table class="sheet"><tr><th></th><th>X</th><th>Y</th><th>Z</th></tr><tr><th>CPU</th><td>Quad-core, 2.8 GHz</td><td>Dual-core, 1.8 GHz</td><td>Quad-core, 2.4 GHz</td></tr><tr><th>RAM</th><td>4 GB</td><td>2 GB</td><td>4 GB</td></tr><tr><th>Storage</th><td>2TB hard drive</td><td>512 GB SSD</td><td>512 GB SSD</td></tr><tr><th>Network</th><td>LAN port (1000 Mbps)</td><td>802.11ac WiFi</td><td>LAN port (1000 Mbps)<br>802.11ac WiFi</td></tr></table></div>' + 'Which computer(s) take(s) the shortest time to boot up?',
  [('X', 'X', 'X 用傳統硬碟，載入操作系統較慢。', 'X uses a hard drive, so loading the OS is slower.'),
   ('Y', 'Y', 'Y 雖有 SSD，但 CPU 較慢、RAM 較少。', 'Y has an SSD, but its CPU is slower and it has less RAM.'),
   ('Z', 'Z', OK + 'Z 有 SSD，CPU 及 RAM 亦比 Y 好；要同時考慮儲存裝置及 CPU。', OKE + 'Z has an SSD and a better CPU and RAM than Y; both storage and CPU matter.'),
   ('X 和 Z', 'X and Z', 'X 用傳統硬碟，開機較慢。', 'X uses a hard drive and boots more slowly.')], 2)

S('B', 'a', 2020, 22, 33, '下列哪句關於電腦內的部件的描述是<b>不</b>正確的？', 'Which of the following statements about the components in a computer is <b>not</b> correct?',
  [('算術及邏輯運算部件（ALU）是用來執行算術運算。', 'The arithmetic and logic unit (ALU) is used to perform arithmetic operations.', '這句正確。', 'This statement is correct.'),
   ('累加器是儲存算術及邏輯運算結果的寄存器。', 'The accumulator is a register that stores arithmetic and logic results.', '這句正確。', 'This statement is correct.'),
   ('寄存器的數據傳輸率高於主記憶體的數據傳輸率。', 'The data transfer rate of registers is higher than that of the main memory.', '這句正確：寄存器在 CPU 內，最快。', 'This statement is correct: registers are inside the CPU and fastest.'),
   ('數據匯流排是用於在主機板和輸入／輸出設備之間傳送控制訊號。', 'Data buses are used to transfer control signals between the main board and input/output devices.', OK + '這句不正確：控制訊號由控制匯流排傳送。', OKE + 'This statement is wrong: control signals travel on the control bus.')], 3)

CB('B', 'a', 2021, 14, 36, ALL3, [1, 2, 3], '下列哪項可以是掃描文件和照片的掃描器的規格？', 'Which of the following can be the specifications of a scanner for scanning documents and photos?',
   [('支援 802.11n', '802.11n supported', Y + '掃描器可以經 Wi-Fi 連接。', YE + 'a scanner can connect by Wi-Fi.'),
    ('24 位色深', '24-bit colour depth', Y + '彩色掃描需要色深。', YE + 'colour scanning needs a colour depth.'),
    ('內置 64 MB RAM', 'Built-in 64 MB RAM', Y + '掃描器可以內置記憶體暫存影像。', YE + 'a scanner can have built-in memory to buffer images.')])

CB('B', 'a', 2022, 14, 48, P2O3, [1, 3], '下列哪項／些是家用打印機的常見規格？', 'Which of the following is/are the common specification(s) of a home use printer?',
   [('802.11n', '802.11n', Y + '家用打印機多支援 Wi-Fi。', YE + 'home printers often support Wi-Fi.'),
    ('並行埠', 'Parallel port', N + '並行埠已很少使用。', NE + 'parallel ports are rarely used now.'),
    ('1200 dpi', '1200 dpi', Y + 'dpi 是打印解像度。', YE + 'dpi is the print resolution.')])

S('B', 'b', 2022, 21, 49, '在一般情況下，P、Q 和 R 會是什麼？' + '<svg viewBox="0 0 330 120" width="330" style="max-width:100%;display:block;margin:6px 0" font-family="sans-serif" font-size="14" fill="none" stroke="currentColor"><rect x="2" y="40" width="70" height="30"/><text x="37" y="60" text-anchor="middle" fill="currentColor" stroke="none">用戶</text><line x1="74" y1="55" x2="118" y2="55"/><polyline points="80,50 74,55 80,60"/><polyline points="112,50 118,55 112,60"/><rect x="120" y="4" width="200" height="96"/><text x="220" y="22" text-anchor="middle" fill="currentColor" stroke="none">P</text><rect x="160" y="30" width="120" height="66"/><text x="220" y="48" text-anchor="middle" fill="currentColor" stroke="none">Q</text><rect x="195" y="56" width="50" height="36"/><text x="220" y="79" text-anchor="middle" fill="currentColor" stroke="none">R</text><text x="220" y="116" text-anchor="middle" fill="currentColor" stroke="none">電腦</text></svg>', 'In a typical situation, what are P, Q and R?' + '<svg viewBox="0 0 330 120" width="330" style="max-width:100%;display:block;margin:6px 0" font-family="sans-serif" font-size="14" fill="none" stroke="currentColor"><rect x="2" y="40" width="70" height="30"/><text x="37" y="60" text-anchor="middle" fill="currentColor" stroke="none">User</text><line x1="74" y1="55" x2="118" y2="55"/><polyline points="80,50 74,55 80,60"/><polyline points="112,50 118,55 112,60"/><rect x="120" y="4" width="200" height="96"/><text x="220" y="22" text-anchor="middle" fill="currentColor" stroke="none">P</text><rect x="160" y="30" width="120" height="66"/><text x="220" y="48" text-anchor="middle" fill="currentColor" stroke="none">Q</text><rect x="195" y="56" width="50" height="36"/><text x="220" y="79" text-anchor="middle" fill="currentColor" stroke="none">R</text><text x="220" y="116" text-anchor="middle" fill="currentColor" stroke="none">Computer</text></svg>',
  [('P：操作系統；Q：硬件；R：應用軟件', 'P: Operating system; Q: Hardware; R: Application software', '用戶直接接觸的是應用軟件，硬件在最內層。', 'Users deal directly with application software; hardware is innermost.'),
   ('P：應用軟件；Q：操作系統；R：硬件', 'P: Application software; Q: Operating system; R: Hardware', OK + '用戶使用應用軟件，應用軟件經操作系統使用硬件。', OKE + 'Users work with application software, which uses the hardware through the operating system.'),
   ('P：應用軟件；Q：硬件；R：操作系統', 'P: Application software; Q: Hardware; R: Operating system', '操作系統在應用軟件與硬件之間。', 'The operating system sits between application software and hardware.'),
   ('P：操作系統；Q：應用軟件；R：硬件', 'P: Operating system; Q: Application software; R: Hardware', '應用軟件在最外層，直接與用戶互動。', 'Application software is the outer layer that users interact with.')], 1)

CB('B', 'b', 2023, 3, 37, P2O3, [2, 3], '莉莉只有一台沒有連接任何網絡的電腦，她可以執行以下哪個／些系統？', 'Lily has only one computer that is not connected to any network. Which of the following system(s) can she run?',
   [('分布式處理系統', 'Distributed processing system', N + '分布式處理必須有網絡。', NE + 'distributed processing needs a network.'),
    ('實時系統', 'Real-time system', Y + '實時處理可以在單機進行。', YE + 'real-time processing can run on a single computer.'),
    ('成批工作處理系統', 'Batch processing system', Y + '成批處理可以在單機進行。2023 年只有 37% 考生答對。', YE + 'batch processing can run on a single computer. Only 37% of candidates got this right in 2023.')])

CB('B', 'a', 2024, 22, 32, ALL3, [1, 2], '以下哪些會暫存數據或指令？', 'Which of the following temporarily hold the data or instructions?',
   [('累加器', 'Accumulator', Y + '暫存運算數據及結果。', YE + 'it holds data and results.'),
    ('指令寄存器', 'Instruction register', Y + '暫存正在執行的指令。', YE + 'it holds the instruction being executed.'),
    ('記憶體位址寄存器', 'Memory address register', N + 'MAR 暫存的是位址，不是數據或指令。2024 年只有 32% 考生答對。', NE + 'the MAR holds addresses, not data or instructions. Only 32% of candidates got this right in 2024.')])

CB('B', 'b', 2025, 12, 45, ALL3, [1, 2, 3], '以下哪些是操作系統的功能？', 'Which of the following are the functions of an operating system?',
   [('管理輸入和輸出裝置', 'Managing input and output devices.', Y, YE.rstrip(': ') + '.'),
    ('管理系統保安', 'Managing system security.', Y + '例如用戶帳戶及權限；考生常漏選這項。', YE + 'e.g. user accounts and permissions; candidates often missed this.'),
    ('管理電腦的記憶體', 'Managing computer\'s memory.', Y, YE.rstrip(': ') + '.')])

CB('B', 'a', 2025, 16, 47, P2O3, [1, 3], '當掃瞄一台個人電腦來檢查電腦病毒時，哪類／些記憶體將用作儲存病毒偵測程式及其數據？', 'When scanning a personal computer to detect computer viruses, which type(s) of memory will be used to store a virus checker and its data?',
   [('快取記憶體', 'Cache memory', Y + '常用的程式指令及數據會放入快取記憶體。', YE + 'frequently used instructions and data are kept in cache.'),
    ('ROM', 'ROM', N + 'ROM 是唯讀的，儲存啟動程式，不會載入防毒程式。', NE + 'ROM is read-only and holds the boot program, not the virus checker.'),
    ('RAM', 'RAM', Y + '執行中的程式及其數據載入 RAM。', YE + 'running programs and their data are loaded into RAM.')])

# ============================ 必修 E ============================
S('E', 'c', 2016, 39, 45, '莉莉從互聯網下載了三類程式 P、Q 和 R。她能試用 P 一段時間、改寫 Q 的源碼和只可使用 R 的部分功能。哪類程式是共享軟件？', 'Mary downloads three types of programs, P, Q and R from the Internet. She can use P for a trial period, changes the source code of Q and only uses some functions in R. Which type(s) of program is/are shareware?',
  [('只有 P', 'P only', 'R 只可使用部分功能，亦是共享軟件常見的試用形式。', 'R, with only some functions usable, is also a common form of shareware.'),
   ('只有 Q', 'Q only', '可以改寫源碼的是開放源碼軟件。', 'Software whose source code can be changed is open source.'),
   ('只有 P 和 R', 'P and R only', OK + '共享軟件可限時試用，或只開放部分功能，付費後才可完整使用。', OKE + 'Shareware may be time-limited or have only some features until it is paid for.'),
   ('只有 Q 和 R', 'Q and R only', 'Q 可改寫源碼，屬開放源碼軟件。', 'Q\'s source code can be changed, so it is open source.')], 2)

CB('E', 'b', 2018, 35, 49, ALL3, [2, 3], '在軟件設計中從人體工學方面有什麼良好的做法？', 'What are the good ergonomic practices in software design?',
   [('固定字體大小', 'Fixed font size', N + '用戶應可按需要調校字體大小。', NE + 'users should be able to adjust the font size.'),
    ('給用戶適當的系統信息', 'Appropriate system messages to users', Y, YE.rstrip(': ') + '.'),
    ('一致的用戶界面', 'Consistent user interface', Y, YE.rstrip(': ') + '.')])

CB('E', 'b', 2020, 40, 26, ALL3, [2, 3], '下圖展示使用電腦的人體工學的良好用法。（圖中 P 為椅子的手托，Q 為顯示器，R 為桌子的高度。）<br>下列哪些設定是必需的？', 'The picture below illustrates good ergonomic practices for using a computer. (In the picture, P is the armrest of the chair, Q is the display unit and R is the height of the table.)<br>Which of the following settings are necessary?',
   [('位於 P 的手托的角度應可調校。', 'The angle of the armrest at P should be adjustable.', N + '手托角度可調不是必需的。2020 年只有 26% 考生答對。', NE + 'an adjustable armrest angle is not necessary. Only 26% of candidates got this right in 2020.'),
    ('位於 Q 的顯示器的角度應可調校。', 'The angle of the display unit at Q should be adjustable.', Y + '令視線與屏幕保持適當角度。', YE + 'it keeps a suitable viewing angle.'),
    ('位於 R 的桌子的高度應可調校。', 'The height of the table at R should be adjustable.', Y + '令手臂及手腕保持適當位置。', YE + 'it keeps the arms and wrists in a suitable position.')])

CB('E', 'c', 2024, 37, 40, P2O3, [2], '莉莉是一名攝影師，她與志明和志偉分享相片。以下哪項／些行動很可能侵犯她的知識產權？', 'Mary is a photographer and shares her photos with Peter and John. Which of the following will probably violate her intellectual property rights?',
   [('莉莉透過點對點檔案分享（BT）把相片分享給志明和志偉', 'Mary shares the photos with Peter and John via Bit Torrent (BT).', N + '作者自己分享作品沒有侵權。', NE + 'the author sharing her own work infringes nothing.'),
    ('志明把相片賣給廣告公司', 'Peter sells the photos to an advertising company.', Y + '未經許可出售他人作品。', YE + 'he sells someone else\'s work without permission.'),
    ('志明以非法複製的軟件修改這些相片', 'Peter edits the photos using illegally copied software.', N + '這侵犯的是軟件商的知識產權，不是莉莉的。', NE + 'this infringes the software company\'s rights, not Mary\'s.')])

CB('E', 'c', 2026, 40, 41, P2O3, [2], '志明開發了一個開放源碼軟件。下列哪項／些是正確的？', 'Chi-ming develops an open-source program. Which of the following is/are correct?',
   [('志明放棄了該軟件的版權', 'Chi-ming has given up the copyright of the program', N + '作者仍擁有版權。2026 年 43% 考生誤選此項。', NE + 'the author keeps the copyright. 43% of candidates chose this in 2026.'),
    ('志明可以出售該軟件的副本', 'Chi-ming can sell copies of the program', Y, YE.rstrip(': ') + '.'),
    ('用戶必需獲取志明的批准才可修改源碼', 'Users must get Chi-ming\'s approval before modifying the source code', N + '開放源碼許可已容許修改源碼。', NE + 'the open-source licence already allows changes to the source code.')])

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
head = '''/* HKDSE 卷一甲部原題：答對率低於 50%%（只收必修 A 至 E 課題，%d 題）
   由 build_dse.py 產生。題目及選項按考評局試卷原文，不作改寫；解說為本平台撰寫。 */
window.QBANK = window.QBANK || [];
window.QBANK.push(
''' % len(out)
js = head + ',\n'.join(json.dumps(o, ensure_ascii=False, separators=(',', ':')) for o in out) + '\n);\n'
open(sys.argv[1], 'w', encoding='utf-8').write(js)
print(len(out), {u: sum(o['unit'] == u for o in out) for u in 'ABCDE'}, file=sys.stderr)
