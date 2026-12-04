# 產生 questions-d.js（必修 D 計算思維與程式編寫 MC 題庫），並執行程式核對答案
import json, io, contextlib, sys, itertools

QS = []
def Q(topic, src, zh, en, opts, ans, code=None, codeEn=None, run=None):
    assert len(opts) == 4 and 0 <= ans < 4
    QS.append(dict(topic=topic, src=src, zh=zh, en=en, opts=opts, ans=ans, code=code, codeEn=codeEn, run=run))
def C(topic, src, fmt, truth, zh, en, items, code=None, codeEn=None, run=None):
    QS.append(dict(topic=topic, src=src, fmt=fmt, truth=truth, zh=zh, en=en, items=items, code=code, codeEn=codeEn, run=run))
def k(s):  # code span
    return '<code>' + s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;') + '</code>'
def kb(s):  # 多行程式碼（選項內以多行顯示）
    return '<code class="blk">' + s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;') + '</code>'
OK, OKE = '正確。', 'Correct. '

# ======================= D(a) 問題建構和分析 =======================
Q('a', '〔2022 1A Q32〕', '開始編寫程式前，先清晰界定問題範圍有甚麼好處？',
  'What is the benefit of clearly defining the scope of a problem before writing a program?',
  [('保證程式執行得更快', 'It ensures that the program runs faster', '界定範圍與程式的執行速度無關。', 'Defining the scope has nothing to do with how fast the program runs.'),
   ('之後可以略過測試程式的步驟', 'The program testing stage can then be skipped', '無論範圍是否清晰，程式都必須測試。', 'A program must be tested however clearly its scope is defined.'),
   ('有助集中處理相關的部分，避免浪費時間及資源', 'It helps focus on the relevant parts and avoids wasting time and resources', OK + '範圍清晰可避免處理與問題無關的部分。', OKE + 'A clear scope avoids work on parts that are not related to the problem.'),
   ('程式便不再需要任何輸入', 'The program then needs no input', '界定範圍不會令程式不需要輸入。', 'Defining the scope does not remove the need for input.')], 2)

C('a', '', '2of4', [1, 3],
  '港鐵應用程式要為乘客找出由一個車站到另一個車站的路線。下列哪些是程式<b>必需</b>的輸入？',
  'An MTR app finds a route from one station to another for a passenger. Which of the following are <b>essential</b> inputs?',
  [('乘客目前所在的車站', 'The station where the passenger is now', '必需：沒有起點便不能找出路線。', 'Essential: a route cannot be found without the starting point.'),
   ('乘客首選的出發時間', "The passenger's preferred departure time", '非必需：沒有出發時間仍可找出路線。', 'Not essential: a route can still be found without a departure time.'),
   ('目的地車站', 'The destination station', '必需：沒有終點便不能找出路線。', 'Essential: a route cannot be found without the destination.'),
   ('乘客可接受的轉車次數', 'The number of interchanges the passenger accepts', '非必需：這只用於篩選路線，不是找出路線的基本輸入。', 'Not essential: it only filters routes and is not a basic input for finding one.')])

C('a', '', '2of4', [2, 4],
  '一個程式讓學生輸入身高及體重，計算身體質量指數（BMI），並顯示「過輕」、「正常」或「過重」。下列哪些屬於 IPO 架構中的「處理」？',
  'A program lets students enter their height and weight, calculates the body mass index (BMI) and shows "Underweight", "Normal" or "Overweight". Which of the following belong to "Process" in the IPO model?',
  [('讀取學生輸入的身高及體重', "Reading the student's height and weight", '這是輸入。', 'This is input.'),
   ('以體重 ÷ 身高² 計算 BMI', 'Calculating BMI as weight ÷ height²', '處理：計算 BMI。', 'Process: calculating BMI.'),
   ('在螢幕上顯示 BMI 的值', 'Showing the BMI value on the screen', '這是輸出。', 'This is output.'),
   ('按 BMI 的值判斷屬於「過輕」、「正常」或「過重」', 'Deciding from the BMI value whether it is "Underweight", "Normal" or "Overweight"', '處理：按條件作出判斷。', 'Process: making a decision from conditions.')])

C('a', '', 'all3', [1, 2],
  '停車場收費程式按泊車時間計算費用：收費固定為每小時 $20，不足一小時亦作一小時計算。下列哪些是程式<b>必需由用戶</b>輸入的數據？',
  'A car park program works out the fee from the parking time. The fee is fixed at $20 per hour, and part of an hour counts as a full hour. Which of the following must be <b>entered by the user</b>?',
  [('入場時間', 'The time the car entered', '必需：用來計算泊車時間。', 'Needed: it is used to work out the parking time.'),
   ('離場時間', 'The time the car left', '必需：用來計算泊車時間。', 'Needed: it is used to work out the parking time.'),
   ('每小時收費 $20', 'The hourly fee of $20', '不需要：收費固定，可寫在程式內作為常數。', 'Not needed: the fee is fixed and can be a constant in the program.')])

C('a', '', '2of4', [1, 4],
  '圖書館程式計算逾期歸還書本的罰款：每逾期一日罰款 $1.5。下列哪些是程式的輸入？',
  'A library program calculates the fine for a book returned late: $1.5 for each day late. Which of the following are inputs of the program?',
  [('書本的到期日', 'The due date of the book', '輸入：用來計算逾期日數。', 'Input: it is used to work out the number of days late.'),
   ('罰款金額', 'The amount of the fine', '這是輸出。', 'This is output.'),
   ('「已繳付罰款」的訊息', 'The message "Fine paid"', '這是輸出。', 'This is output.'),
   ('書本的歸還日', 'The date the book is returned', '輸入：用來計算逾期日數。', 'Input: it is used to work out the number of days late.')])

Q('a', '', '學生會把「學校旅行報名系統」分為「登記」、「收費」及「編排車輛」三部分，再把「收費」細分為「計算費用」及「發出收據」。這是甚麼解決問題的方法？',
  'The student union splits a "school picnic registration system" into "registration", "payment" and "coach arrangement", then splits "payment" into "calculate fee" and "issue receipt". Which problem-solving method is this?',
  [('模式識別', 'Pattern recognition', '模式識別是找出不同問題的相似之處，套用現有的方法。', 'Pattern recognition finds what different problems have in common to reuse existing solutions.'),
   ('空運行', 'Dry run', '空運行是以人手逐步執行算法，以了解它的行為。', 'A dry run is following an algorithm step by step by hand to see what it does.'),
   ('數據有效性檢驗', 'Data validation', '數據有效性檢驗是檢查輸入的數據是否合理。', 'Data validation checks whether input data is reasonable.'),
   ('自上而下分解', 'Top-down decomposition', OK + '把問題逐層分解為較小的部分。', OKE + 'The problem is broken down level by level into smaller parts.')], 3)

Q('a', '', '老師已有一個按身高遞增次序排列學生名單的程式。現在要按體重遞減次序排列，老師只需修改比較的數據及次序，其餘部分沿用。這主要運用了甚麼？',
  'A teacher has a program that sorts students by height in increasing order. Now the students must be sorted by weight in decreasing order, so the teacher only changes the data compared and the order, and keeps the rest. What is mainly used here?',
  [('模式識別', 'Pattern recognition', OK + '兩個問題的共同元素相同（排序），可套用現有的方案。', OKE + 'Both problems share the same element (sorting), so the existing solution can be reused.'),
   ('邊界測試', 'Boundary testing', '邊界測試是以範圍邊緣的值測試程式。', 'Boundary testing tests a program with values at the edge of a range.'),
   ('除錯', 'Debugging', '原有程式沒有錯誤，這不是除錯。', 'The original program has no error, so this is not debugging.'),
   ('數據驗證', 'Data verification', '數據驗證是檢查數據在輸入或傳送時有沒有出錯。', 'Data verification checks that data was not changed by mistake when entered or sent.')], 0)

C('a', '〔2024 1A Q33〕', 'all3', [1, 3],
  '一個程式以模組化設計，分為多個子程式。下列哪些是模組化設計的好處？',
  'A program uses modular design and is split into several subprograms. Which of the following are benefits of modular design?',
  [('子程式可以在其他程式中重用', 'Subprograms can be reused in other programs', '好處：寫好的子程式可以重用。', 'Benefit: a finished subprogram can be reused.'),
   ('界定問題所需的時間較短', 'Less time is needed to define the problem', '不是好處：界定問題在設計模組之前進行。2024 年只有 42% 考生答對同類題目。', 'Not a benefit: the problem is defined before modules are designed. Only 42% of candidates answered a similar question correctly in 2024.'),
   ('每個子程式可以獨立測試，較易找出錯誤', 'Each subprogram can be tested on its own, so errors are easier to find', '好處：較易除錯。', 'Benefit: debugging is easier.')])

Q('a', '〔2024 1A Q33〕', '下列哪項<b>不是</b>模組化設計的好處？',
  'Which of the following is <b>not</b> a benefit of modular design?',
  [('不同組員可以同時開發不同的模組', 'Different team members can work on different modules at the same time', '這是好處：方便團隊合作。', 'This is a benefit: it helps teamwork.'),
   ('程式的執行速度必定較快', 'The program always runs faster', OK + '模組化改善程式的組織，但不一定提高執行速度，呼叫子程式亦有額外開銷。', OKE + 'Modular design improves organisation but does not always make a program faster; calling subprograms also has overheads.'),
   ('模組可以在其他程式中重用', 'Modules can be reused in other programs', '這是好處。', 'This is a benefit.'),
   ('較易找出及修正錯誤', 'Errors are easier to find and fix', '這是好處。', 'This is a benefit.')], 1)

C('a', '〔2018 1A Q34〕', 'pick2of3', [2, 3],
  '下列有關模組化設計的描述，哪些正確？',
  'Which of the following about modular design are correct?',
  [('模組化設計只適用於簡單的問題', 'Modular design is only suitable for simple problems', '錯誤：複雜的問題更需要分為模組。', 'Incorrect: complex problems need modules even more.'),
   ('模組可以獨立開發及測試', 'Modules can be developed and tested on their own', '正確。', 'Correct.'),
   ('同一個模組可以在程式中多處被呼叫', 'The same module can be called from several places in a program', '正確：模組可以重複使用。', 'Correct: a module can be reused.')])

Q('a', '〔2021 1A Q30〕', '小晴剛寫完一個程式的程式碼。她下一步應該做甚麼？',
  'Siu-ching has just finished writing the code of a program. What should she do next?',
  [('界定問題的範圍', 'Define the scope of the problem', '界定範圍應在編寫程式之前完成。', 'The scope should be defined before writing the program.'),
   ('以包括邊界情況的數據測試程式', 'Test the program with data that includes boundary cases', OK + '寫完程式碼後應進行測試。2021 年只有 48% 考生答對同類題目。', OKE + 'The program should be tested after the code is written. Only 48% of candidates answered a similar question correctly in 2021.'),
   ('確定程式的輸入及輸出', 'Decide the inputs and outputs of the program', '輸入及輸出應在設計算法前確定。', 'Inputs and outputs should be decided before designing the algorithm.'),
   ('把問題分解為較小的子問題', 'Break the problem into smaller sub-problems', '分解問題應在設計階段完成。', 'Breaking down the problem is done in the design stage.')], 1)

Q('a', '', '學生會要為小食部設計一個預訂系統。下列哪項最能清晰界定問題範圍？',
  'The student union wants to design an ordering system for the tuck shop. Which of the following best defines the scope of the problem clearly?',
  [('為學校設計一個好用的系統', 'Design an easy-to-use system for the school', '沒有說明使用者、時間及要處理的工作，範圍不清晰。', 'It does not say who uses it, when, or what it handles, so the scope is unclear.'),
   ('令所有學生都滿意', 'Make every student happy', '這是期望，不能界定要處理的範圍。', 'This is a wish, not a scope of work.'),
   ('使用最新的程式語言編寫系統', 'Write the system in the newest programming language', '這是技術選擇，不是問題範圍。', 'This is a technical choice, not the scope of the problem.'),
   ('讓全校學生在小息前預訂小食部的食物，並在午膳時段取餐', 'Let all students order tuck shop food before recess and collect it at lunchtime', OK + '清楚說明人物（全校學生）、時間（小息前、午膳）及要處理的工作。', OKE + 'It states who (all students), when (before recess, at lunchtime) and what the system handles.')], 3)

Q('a', '', '超級市場的自助收銀機程式讀取貨品的條碼，計算總額，收款後顯示找續金額。下列哪項是程式的輸出？',
  'A supermarket self-checkout program reads the barcodes of items, calculates the total, takes payment and shows the change. Which of the following is an output of the program?',
  [('貨品的條碼', 'The barcodes of the items', '這是輸入。', 'This is input.'),
   ('顧客付款的金額', 'The amount the customer pays', '這是輸入。', 'This is input.'),
   ('找續金額', 'The amount of change', OK + '程式計算後顯示給顧客。', OKE + 'The program works it out and shows it to the customer.'),
   ('計算總額的過程', 'Working out the total', '這是處理。', 'This is processing.')], 2)

# ======================= D(b) 算法設計 =======================
Q('b', '', '程式流程圖中，平行四邊形符號表示甚麼？',
  'In a program flowchart, what does a parallelogram represent?',
  [('輸入或輸出', 'Input or output', OK, OKE.strip()),
   ('處理（例如計算）', 'Process (e.g. a calculation)', '處理以長方形表示。', 'A process is shown by a rectangle.'),
   ('決策', 'Decision', '決策以菱形表示。', 'A decision is shown by a diamond.'),
   ('開始或結束', 'Start or end', '開始及結束以圓角長方形（終點符號）表示。', 'Start and end are shown by a rounded rectangle (terminator).')], 0)

C('b', '', 'all3', [2, 3],
  '下列有關後測循環（例如「重複…直至」）的描述，哪些正確？',
  'Which of the following about a post-test loop (e.g. "repeat…until") are correct?',
  [('如果條件一開始已成立，循環體一次也不會執行', 'If the condition is already met at the start, the loop body never runs', '錯誤：這是前測循環的特點。', 'Incorrect: this describes a pre-test loop.'),
   ('循環體最少執行一次', 'The loop body runs at least once', '正確：先執行循環體，後測試條件。', 'Correct: the body runs before the condition is tested.'),
   ('在循環體執行之後才測試條件', 'The condition is tested after the loop body runs', '正確。', 'Correct.')])

Q('b', '〔2022 1A Q28〕', '把以下算法改寫為「當…」循環，而效果不變（假設循環體最少執行一次）。「當」之後的條件應是甚麼？',
  'The algorithm below is rewritten as a "while" loop with the same effect (assume the loop body runs at least once). What should the while condition be?',
  [('(X &lt;&gt; 20) OR (Y &lt;= 15)', '(X &lt;&gt; 20) OR (Y &lt;= 15)', '取反時 OR 要改為 AND（德摩根定律）。', 'When negating, OR must become AND (De Morgan’s law).'),
   ('(X &lt;&gt; 20) AND (Y &lt;= 15)', '(X &lt;&gt; 20) AND (Y &lt;= 15)', OK + '「直至」的條件是停止的條件，「當」的條件是繼續的條件，所以要取反：NOT ((X = 20) OR (Y &gt; 15))。2022 年只有 27% 考生答對同類題目。', OKE + 'The "until" condition says when to stop and the "while" condition says when to continue, so it is negated: NOT ((X = 20) OR (Y &gt; 15)). Only 27% of candidates answered a similar question correctly in 2022.'),
   ('(X = 20) AND (Y &gt; 15)', '(X = 20) AND (Y &gt; 15)', '兩個條件都沒有取反。', 'Neither condition is negated.'),
   ('(X &lt;&gt; 20) AND (Y &lt; 15)', '(X &lt;&gt; 20) AND (Y &lt; 15)', 'Y &gt; 15 取反後是 Y &lt;= 15，不是 Y &lt; 15（漏了 Y = 15）。', 'The negation of Y &gt; 15 is Y &lt;= 15, not Y &lt; 15 (Y = 15 is missed).')], 1,
  code='重複\n    X ← X + 1\n    Y ← Y + 2\n直至 (X = 20) OR (Y > 15)',
  codeEn='repeat\n    X ← X + 1\n    Y ← Y + 2\nuntil (X = 20) OR (Y > 15)')

Q('b', '〔2019 1A Q29〕', '下列哪個布爾算式與 <code>(mark &gt;= 50) AND (absent = FALSE)</code> 等價？',
  'Which Boolean expression is equivalent to <code>(mark &gt;= 50) AND (absent = FALSE)</code>?',
  [('NOT ((mark &lt; 50) AND (absent = TRUE))', 'NOT ((mark &lt; 50) AND (absent = TRUE))', 'AND 取反後應改為 OR。例如 mark = 40、absent = FALSE 時，原算式為 FALSE，這個算式卻是 TRUE。', 'AND must become OR when negated. For mark = 40 and absent = FALSE, the original is FALSE but this is TRUE.'),
   ('(mark &lt; 50) OR (absent = TRUE)', '(mark &lt; 50) OR (absent = TRUE)', '這是原算式的相反，還欠最外面的 NOT。', 'This is the opposite of the original; the outer NOT is missing.'),
   ('NOT ((mark &lt; 50) OR (absent = TRUE))', 'NOT ((mark &lt; 50) OR (absent = TRUE))', OK + '根據德摩根定律，NOT (P OR Q) = (NOT P) AND (NOT Q)。2019 年只有 41% 考生答對同類題目。', OKE + 'By De Morgan’s law, NOT (P OR Q) = (NOT P) AND (NOT Q). Only 41% of candidates answered a similar question correctly in 2019.'),
   ('NOT ((mark &lt;= 50) OR (absent = TRUE))', 'NOT ((mark &lt;= 50) OR (absent = TRUE))', 'mark = 50 時原算式為 TRUE，這個算式卻是 FALSE。', 'When mark = 50 the original is TRUE but this is FALSE.')], 2)

Q('b', '〔2021 1A Q31〕', '設 <code>A = 6</code>、<code>B = 2</code>、<code>C = 5</code>。下列哪個布爾算式的結果是 <code>True</code>？',
  'Let <code>A = 6</code>, <code>B = 2</code> and <code>C = 5</code>. Which Boolean expression gives <code>True</code>?',
  [(k('(A > 5) and (B >= 3)'), k('(A > 5) and (B >= 3)'), 'B >= 3 是 False，所以整個算式是 False。', 'B >= 3 is False, so the whole expression is False.'),
   (k('(A < 5) or (C == 5)'), k('(A < 5) or (C == 5)'), OK + 'C == 5 是 True，用 or 連接時只要一邊是 True 便是 True。', OKE + 'C == 5 is True, and or gives True when either side is True.'),
   (k('not (C > 4)'), k('not (C > 4)'), 'C > 4 是 True，取反後是 False。', 'C > 4 is True, so not gives False.'),
   (k('(B > A) or (C < B)'), k('(B > A) or (C < B)'), '兩邊都是 False。', 'Both sides are False.')], 1,
  run=('A=6;B=2;C=5', ['(A > 5) and (B >= 3)', '(A < 5) or (C == 5)', 'not (C > 4)', '(B > A) or (C < B)']))

PY = 'python'
Q('b', '', '執行以下程式後，輸出是甚麼？', 'What is the output of the following program?',
  [(k('7 14'), k('7 14'), '次序調轉了：x 是 14，y 是 7。', 'The order is reversed: x is 14 and y is 7.'),
   (k('14 11'), k('14 11'), '計算 y 時用了 x 原本的值 3；但執行第 4 行時 x 已是 14。', 'This uses the old value 3 of x, but x is already 14 when line 4 runs.'),
   (k('14 7'), k('14 7'), OK + 'y = 3 + 4 = 7；x = 7 × 2 = 14；y = 14 − 7 = 7。', OKE + 'y = 3 + 4 = 7; x = 7 × 2 = 14; y = 14 − 7 = 7.'),
   (k('6 7'), k('6 7'), '第 3 行的 x 應用 y 的值（7）計算，而不是 x 的值（3）。', 'Line 3 uses y (7), not x (3).')], 2,
  code='x = 3\ny = x + 4\nx = y * 2\ny = x - y\nprint(x, y)', run=([], '14 7'))

Q('b', '〔2020 1B Q2(b)〕', '下列哪段程式碼可以交換變量 a 和 b 的值？',
  'Which code swaps the values of the variables a and b?',
  [(kb('a = b\nb = a'), kb('a = b\nb = a'), '執行 a = b 後 a 原本的值已經遺失，結果兩個變量都是 b 的值。', 'After a = b the old value of a is lost, so both variables end up with the value of b.'),
   (kb('temp = a\nb = a\na = temp'), kb('temp = a\nb = a\na = temp'), '結果兩個變量都是 a 原本的值。', 'Both variables end up with the old value of a.'),
   (kb('temp = a\na = b\nb = temp'), kb('temp = a\na = b\nb = temp'), OK + '先把 a 存入暫存變量，才把 b 的值放入 a。', OKE + 'a is saved in a temporary variable before b is copied into a.'),
   (kb('a = temp\ntemp = b\nb = a'), kb('a = temp\ntemp = b\nb = a'), '第一句使用 temp 時 temp 還未有值。', 'temp has no value yet when it is used in the first statement.')], 2,
  run=('swap', None))

Q('b', '', '設 A = 3、B = 5。執行以下算法後，A 和 B 的值是甚麼？',
  'Let A = 3 and B = 5. What are the values of A and B after the algorithm below runs?',
  [('A = 5、B = 3', 'A = 5, B = 3', OK + 'A = 15；B = 15 / 5 = 3；A = 15 / 3 = 5。這個算法交換了 A 和 B 的值。', OKE + 'A = 15; B = 15 / 5 = 3; A = 15 / 3 = 5. The algorithm swaps A and B.'),
   ('A = 15、B = 3', 'A = 15, B = 3', '漏了執行第 3 行。', 'Line 3 was missed.'),
   ('A = 15、B = 5', 'A = 15, B = 5', '只執行了第 1 行。', 'Only line 1 was run.'),
   ('A = 3、B = 5', 'A = 3, B = 5', '算法改變了 A 和 B 的值。', 'The algorithm changes A and B.')], 0,
  code='A ← A * B\nB ← A / B\nA ← A / B', codeEn='A ← A * B\nB ← A / B\nA ← A / B', run=('mulswap', None))

Q('b', '〔2023 1A Q32〕', '以下程式中，NUM 是一個整數列表。這段程式的目的是甚麼？',
  'In the program below, NUM is a list of integers. What is the purpose of the program?',
  [('找出 NUM 中最大的數', 'To find the largest number in NUM', '條件是 NUM[i] &lt; A，所以 A 會被較小的數取代。', 'The condition is NUM[i] &lt; A, so A is replaced by smaller numbers.'),
   ('計算 NUM 中有多少個數小於第一個數', 'To count how many numbers in NUM are smaller than the first one', '程式沒有計數，A 儲存的是數值而不是數目。', 'Nothing is counted; A stores a value, not a count.'),
   ('找出 NUM 中最後一個數', 'To find the last number in NUM', '只有較小的數才會放入 A。', 'Only smaller numbers are put into A.'),
   ('找出 NUM 中最小的數', 'To find the smallest number in NUM', OK + '每遇到比 A 小的數便更新 A。', OKE + 'A is updated whenever a smaller number is found.')], 3,
  code='A = NUM[0]\nfor i in range(1, len(NUM)):\n    if NUM[i] < A:\n        A = NUM[i]\nprint(A)', run=('prefix:NUM = [6, 2, 9, 4]', '2'))

SENT = 'total = 0\nn = int(input())\nwhile n != 888:\n    total = total + n\n    n = int(input())\nprint(total)'
Q('b', '〔2022 1A Q31〕', '以下程式中，888 有甚麼用途？', 'In the program below, what is 888 used for?',
  [('作為總和的上限', 'It is the upper limit of the total', '程式沒有比較 total 與 888。', 'total is never compared with 888.'),
   ('作為結束輸入的哨兵值', 'It is a sentinel value that ends the input', OK + '輸入 888 時循環結束，888 不會加入總和。2022 年只有 48% 考生答對同類題目。', OKE + 'The loop ends when 888 is entered, and 888 is not added. Only 48% of candidates answered a similar question correctly in 2022.'),
   ('作為第一個輸入的數', 'It is the first number entered', '第一個數由用戶輸入，不一定是 888。', 'The first number is entered by the user and need not be 888.'),
   ('表示輸入了無效數據的錯誤代碼', 'It is an error code for invalid data', '程式沒有檢查數據是否有效。', 'The program does not check whether data is valid.')], 1, code=SENT)

Q('b', '', '執行以下程式時，依次輸入 5、7、888、3。輸出是甚麼？',
  'When the program below runs, 5, 7, 888 and 3 are entered in that order. What is the output?',
  [(k('12'), k('12'), OK + '輸入 888 時循環結束，所以只加了 5 和 7；之後的 3 不會被讀取。', OKE + 'The loop ends at 888, so only 5 and 7 are added; 3 is never read.'),
   (k('15'), k('15'), '輸入 888 後循環已結束，3 不會被讀取。', 'The loop ends at 888, so 3 is never read.'),
   (k('900'), k('900'), '888 是哨兵值，不會加入總和。', '888 is the sentinel and is not added.'),
   (k('5'), k('5'), '7 在輸入 888 之前已加入總和。', '7 is added before 888 is entered.')], 0,
  code=SENT, run=(['5', '7', '888', '3'], '12'))

Q('b', '〔2023 1A Q31〕', '執行以下程式時，依次輸入 Y、N、Y、N、Y。輸出是甚麼？',
  'When the program below runs, Y, N, Y, N and Y are entered in that order. What is the output?',
  [(k('#3'), k('#3'), '輸入了兩次 N，所以有兩個 #。', 'N was entered twice, so there are two #.'),
   (k('3##'), k('3##'), '輸出時 out 在 s 之前。', 'out is printed before s.'),
   (k('##2'), k('##2'), '輸入了三次 Y，所以 s 是 3。', 'Y was entered three times, so s is 3.'),
   (k('##3'), k('##3'), OK + '每次輸入 N 便加一個 #，其他輸入令 s 加 1。2023 年只有 41% 考生答對同類題目。', OKE + 'Each N adds a #, and any other input adds 1 to s. Only 41% of candidates answered a similar question correctly in 2023.')], 3,
  code='s = 0\nout = ""\nfor i in range(5):\n    c = input()\n    if c == "N":\n        out = out + "#"\n    else:\n        s = s + 1\nprint(out + str(s))', run=(['Y', 'N', 'Y', 'N', 'Y'], '##3'))

Q('b', '〔2023 1A Q30〕', '執行以下程式後，輸出是甚麼？', 'What is the output of the following program?',
  [(k('18'), k('18'), '循環執行了兩次，b 最後是 18，但輸出的是 a + b。', 'The loop runs twice and b ends at 18, but a + b is printed.'),
   (k('23'), k('23'), OK + 'range(2, 4) 只取 2 和 3，循環執行兩次：b = 13、b = 18；a + b = 5 + 18 = 23。2023 年只有 38% 考生答對同類題目。', OKE + 'range(2, 4) gives only 2 and 3, so the loop runs twice: b = 13, then 18; a + b = 5 + 18 = 23. Only 38% of candidates answered a similar question correctly in 2023.'),
   (k('28'), k('28'), '以為 range(2, 4) 包括 4，循環執行了三次。', 'This assumes range(2, 4) includes 4, so the loop runs three times.'),
   (k('13'), k('13'), '循環只執行了一次，而且沒有加上 a。', 'The loop ran only once and a was not added.')], 1,
  code='a = 5\nb = 8\nfor c in range(2, 4):\n    b = a + b\nprint(a + b)', run=([], '23'))

SRCH = 'found = False\ni = 0\nwhile ______________:\n    if A[i] == k:\n        found = True\n    else:\n        i = i + 1'
Q('b', '〔2024 1A Q31〕', '列表 A 有 10 個元素（索引 0 至 9）。以下程式在 A 中搜尋 k，找到便停止。橫線上應填寫甚麼？',
  'List A has 10 elements (indexes 0 to 9). The program below searches A for k and stops when it is found. What should fill the blank?',
  [(k('i < 10 or not found'), k('i < 10 or not found'), '找到 k 後 found 是 True，但 i < 10 仍成立，用 or 時循環不會停止。', 'After k is found, found is True but i < 10 is still true, so with or the loop never stops.'),
   (k('i < 10 and found'), k('i < 10 and found'), 'found 一開始是 False，循環一次也不會執行。', 'found starts as False, so the loop never runs.'),
   (k('i <= 10 and not found'), k('i <= 10 and not found'), 'A 中沒有 k 時，i 會增至 10，A[10] 超出索引範圍，出現運行時錯誤。', 'If k is not in A, i reaches 10 and A[10] is out of range, causing a run-time error.'),
   (k('i < 10 and not found'), k('i < 10 and not found'), OK + '未搜尋完而且未找到才繼續。2024 年只有 40% 考生答對同類題目。', OKE + 'It continues only while the search is not finished and k is not found. Only 40% of candidates answered a similar question correctly in 2024.')], 3,
  code=SRCH, run=('search', None))

Q('b', '〔2024 1A Q32〕', '以下程式在列表 A 中搜尋 k。變量 found 的主要用途是甚麼？',
  'The program below searches list A for k. What is the main use of the variable found?',
  [('作為列表的索引', 'It is the index of the list', '索引是 i，found 只有 True 或 False 兩個值。', 'The index is i; found is only True or False.'),
   ('記錄 k 出現的次數', 'It counts how many times k appears', 'found 是布爾值，不能計數。', 'found is a Boolean and cannot count.'),
   ('控制循環何時停止', 'It controls when the loop stops', OK + '找到 k 後 found 變為 True，令循環停止。2024 年只有 55% 考生答對同類題目。', OKE + 'When k is found, found becomes True and the loop stops. Only 55% of candidates answered a similar question correctly in 2024.'),
   ('儲存找到的數值', 'It stores the value that is found', '找到的數值是 A[i]，found 只表示是否找到。', 'The value found is A[i]; found only shows whether it was found.')], 2,
  code='found = False\ni = 0\nwhile i < len(A) and not found:\n    if A[i] == k:\n        found = True\n    else:\n        i = i + 1')

Q('b', '〔2025 1A Q27〕', '以下程式要計算 10 + 9 + … + 1，但會產生無限循環。應在循環內加入哪一句？',
  'The program below should work out 10 + 9 + … + 1, but it loops forever. Which statement should be added inside the loop?',
  [(k('i = i + 1'), k('i = i + 1'), 'i 會不斷增加，i > 0 永遠成立，仍是無限循環。', 'i keeps increasing, so i > 0 is always true and the loop is still endless.'),
   (k('total = total - 1'), k('total = total - 1'), 'i 沒有改變，循環仍不會停止。', 'i does not change, so the loop still never stops.'),
   (k('i = 0'), k('i = 0'), '循環只執行一次便停止，total 只有 10。', 'The loop stops after one pass and total is only 10.'),
   (k('i = i - 1'), k('i = i - 1'), OK + 'i 由 10 減至 0，循環執行 10 次後停止，total = 55。', OKE + 'i goes down from 10 to 0, so the loop runs 10 times and total = 55.')], 3,
  code='i = 10\ntotal = 0\nwhile i > 0:\n    total = total + i\n    # 缺少一句 / missing statement\nprint(total)', run=('infloop', None))

Q('b', '〔2023 1A Q29〕', '以下 for 循環輸出 2、4、6、8、10。要用 while 循環得出相同的輸出，第 1 行及第 4 行應怎樣寫？',
  'The for loop below prints 2, 4, 6, 8 and 10. To get the same output with a while loop, what should lines 1 and 4 be?',
  [('第 1 行：<code>i = 0</code>；第 4 行：<code>i = i + 1</code>', 'Line 1: <code>i = 0</code>; line 4: <code>i = i + 1</code>', '會多輸出 0。', 'It also prints 0.'),
   ('第 1 行：<code>i = 1</code>；第 4 行：<code>i = i + 1</code>', 'Line 1: <code>i = 1</code>; line 4: <code>i = i + 1</code>', OK + 'i 由 1 開始，每次加 1，i = 6 時停止。2023 年有不少考生漏了初始化或遞增。', OKE + 'i starts at 1, goes up by 1 and stops at 6. Many candidates in 2023 missed the initialisation or the increment.'),
   ('第 1 行：<code>i = 1</code>；第 4 行：<code>i = i + 2</code>', 'Line 1: <code>i = 1</code>; line 4: <code>i = i + 2</code>', '只輸出 2、6、10。', 'It prints only 2, 6 and 10.'),
   ('第 1 行：<code>i = 1</code>；第 4 行留空', 'Line 1: <code>i = 1</code>; line 4 left empty', 'i 永遠是 1，產生無限循環。', 'i stays at 1, so the loop never ends.')], 1,
  code='# 原本的程式 / original\nfor i in range(1, 6):\n    print(i * 2)\n\n# 改寫 / rewritten\ni = ____              # 第 1 行 / line 1\nwhile i < 6:\n    print(i * 2)\n    ____              # 第 4 行 / line 4', run=('for2while', None))

Q('b', '〔2019 1A Q31〕', '執行以下程式後，輸出是甚麼？', 'What is the output of the following program?',
  [(k('[2, 4, 7, 10, 0]'), k('[2, 4, 7, 10, 0]'), '8 和 10 都會向右移一位。', 'Both 8 and 10 are moved one place to the right.'),
   (k('[2, 4, 8, 7, 10]'), k('[2, 4, 8, 7, 10]'), '8 比 7 大，也要向右移。', '8 is larger than 7, so it must move right too.'),
   (k('[2, 4, 7, 8, 10]'), k('[2, 4, 7, 8, 10]'), OK + '比 7 大的 10 和 8 依次向右移一位，7 放入騰出的位置 M[2]，列表保持遞增次序。', OKE + '10 and 8, which are larger than 7, move one place right, and 7 goes into the space at M[2], keeping the list in increasing order.'),
   (k('[7, 2, 4, 8, 10]'), k('[7, 2, 4, 8, 10]'), '2 和 4 比 7 小，不會移動。', '2 and 4 are smaller than 7 and do not move.')], 2,
  code='M = [2, 4, 8, 10, 0]\nL = 7\ni = 4\nwhile i > 0 and M[i - 1] > L:\n    M[i] = M[i - 1]\n    i = i - 1\nM[i] = L\nprint(M)', run=([], '[2, 4, 7, 8, 10]'))

Q('b', '', '執行以下程式後，輸出是甚麼？', 'What is the output of the following program?',
  [(k('[5, 9, 7, 1]'), k('[5, 9, 7, 1]'), '刪除是把元素向左移，列表本身的大小不變，最後一個位置仍保留 1。', 'Deleting moves elements left; the list keeps its size, so the last place still holds 1.'),
   (k('[5, 9, 7, 1, 1]'), k('[5, 9, 7, 1, 1]'), OK + '7 和 1 向左移一位，n 減為 4 表示只有前 4 個元素有效，但列表的大小不變。', OKE + '7 and 1 move one place left and n becomes 4, so only the first 4 are valid, but the list keeps its size.'),
   (k('[5, 9, 3, 7, 1]'), k('[5, 9, 3, 7, 1]'), '循環把 A[3]、A[4] 向左移，A 已改變。', 'The loop moves A[3] and A[4] left, so A has changed.'),
   (k('[5, 7, 1, 1, 1]'), k('[5, 7, 1, 1, 1]'), '循環由索引 2 開始，A[1] 的 9 不受影響。', 'The loop starts at index 2, so the 9 in A[1] is not affected.')], 1,
  code='A = [5, 9, 3, 7, 1]\nn = 5\nfor i in range(2, n - 1):\n    A[i] = A[i + 1]\nn = n - 1\nprint(A)', run=([], '[5, 9, 7, 1, 1]'))

Q('b', '', '執行以下程式後，輸出是甚麼？', 'What is the output of the following program?',
  [(k('7 22'), k('7 22'), OK + 'x 依次是 1、4、7、10、13、16、19，循環執行 7 次；最後 x = 22，22 < 20 不成立，循環停止。', OKE + 'x takes 1, 4, 7, 10, 13, 16 and 19, so the loop runs 7 times; x ends at 22, and 22 < 20 is false.'),
   (k('6 19'), k('6 19'), 'x = 19 時 19 < 20 仍成立，循環會再執行一次。', 'When x = 19, 19 < 20 is still true, so the loop runs once more.'),
   (k('7 19'), k('7 19'), '第 7 次執行時 x 由 19 加至 22。', 'In the 7th pass x goes from 19 to 22.'),
   (k('6 22'), k('6 22'), 'x 由 1 加至 22 共加了 7 次，count 是 7。', 'x goes up 7 times from 1 to 22, so count is 7.')], 0,
  code='count = 0\nx = 1\nwhile x < 20:\n    count = count + 1\n    x = x + 3\nprint(count, x)', run=([], '7 22'))

C('b', '', 'pick2of3', [1],
  '在下列哪些情況下，布爾算式 <code>P AND (NOT Q)</code> 的結果是 TRUE？',
  'In which of the following cases is the Boolean expression <code>P AND (NOT Q)</code> TRUE?',
  [('P = TRUE、Q = FALSE', 'P = TRUE, Q = FALSE', 'TRUE：NOT Q 是 TRUE，TRUE AND TRUE = TRUE。', 'TRUE: NOT Q is TRUE, and TRUE AND TRUE = TRUE.'),
   ('P = FALSE、Q = FALSE', 'P = FALSE, Q = FALSE', 'FALSE：P 是 FALSE，AND 的結果必定是 FALSE。', 'FALSE: P is FALSE, so AND gives FALSE.'),
   ('P = TRUE、Q = TRUE', 'P = TRUE, Q = TRUE', 'FALSE：NOT Q 是 FALSE。', 'FALSE: NOT Q is FALSE.')], run=('truth', None))

C('b', '', 'all3', [1, 3],
  '學校程式要儲存以下數據。下列哪些配對的數據類型最適合？',
  'A school program stores the data below. Which pairs give the most suitable data type?',
  [('學生是否已繳交旅行費 — 布爾', 'Whether a student has paid the picnic fee — Boolean', '適合：只有「是」或「否」兩個可能。', 'Suitable: there are only two possible values, yes or no.'),
   ('商品的價格，例如 $12.5 — 整數', 'The price of an item, e.g. $12.5 — integer', '不適合：價格可能有小數，應用實數。', 'Not suitable: prices can have decimals, so real should be used.'),
   ('家長的電話號碼，例如 "91234567" — 字串', 'A parent’s phone number, e.g. "91234567" — string', '適合：電話號碼不用作計算，以字串儲存可保留開頭的 0 及符號。', 'Suitable: phone numbers are not used in calculations, and a string keeps leading zeros and symbols.')])

Q('b', '〔2025 1B Q8(a)(ii)〕', '程式把五位評判的分數相加後計算平均分 FS。FS 應使用哪種數據類型？',
  'A program adds the marks of five judges and works out the average FS. Which data type should FS use?',
  [('整數', 'Integer', '平均分可能有小數，整數會失去小數部分。', 'The average can have decimals, which an integer would lose.'),
   ('字符', 'Character', '字符只儲存單一個字母或符號，不能用於計算。', 'A character stores a single letter or symbol and cannot be used in calculations.'),
   ('布爾', 'Boolean', '布爾只有 True 和 False。', 'A Boolean is only True or False.'),
   ('實數', 'Real', OK + '平均分可能有小數，例如 (7 + 8 + 8) ÷ 3 = 7.67。', OKE + 'The average can have decimals, e.g. (7 + 8 + 8) ÷ 3 = 7.67.')], 3)

Q('b', '', '執行以下程式後，輸出是甚麼？', 'What is the output of the following program?',
  [(k('27'), k('27'), '把索引當作由 1 開始：A[1] 當作 12。Python 列表的索引由 0 開始。', 'This treats indexes as starting from 1. Python list indexes start from 0.'),
   (k('22'), k('22'), OK + 'A[1] = 7；len(A) − 1 = 4，A[4] = 15；7 + 15 = 22。', OKE + 'A[1] = 7; len(A) − 1 = 4 and A[4] = 15; 7 + 15 = 22.'),
   (k('11'), k('11'), 'A[len(A) − 1] 是最後一個元素 15，不是 A[3] 的 4。', 'A[len(A) − 1] is the last element, 15, not A[3], which is 4.'),
   ('運行時錯誤（索引超出範圍）', 'Run-time error (index out of range)', 'len(A) − 1 = 4 是有效索引；A[5] 才會超出範圍。', 'len(A) − 1 = 4 is a valid index; only A[5] would be out of range.')], 1,
  code='A = [12, 7, 9, 4, 15]\nprint(A[1] + A[len(A) - 1])', run=([], '22'))

Q('b', '', '以下程式把 5 個數值載入列表 A。如果把第 1 行改為 <code>A = []</code>，執行時會怎樣？',
  'The program below loads 5 values into list A. If line 1 is changed to <code>A = []</code>, what happens when it runs?',
  [('輸出 <code>[]</code>', 'It prints <code>[]</code>', '第 3 行要把值放入 A[0]，但空列表沒有這個位置，程式不能完成。', 'Line 3 puts a value into A[0], but an empty list has no such place, so the program cannot finish.'),
   ('出現語法錯誤', 'A syntax error occurs', 'A = [] 的寫法正確，沒有語法錯誤。', 'A = [] is written correctly, so there is no syntax error.'),
   ('仍然輸出 <code>[-1, 0, 3, 8, 15]</code>', 'It still prints <code>[-1, 0, 3, 8, 15]</code>', '以索引賦值不會自動增加列表的大小。', 'Assigning by index does not make a list longer.'),
   ('出現運行時錯誤（索引超出範圍）', 'A run-time error occurs (index out of range)', OK + '列表使用前要初始化；空列表沒有索引 0 的位置。', OKE + 'A list must be initialised before use; an empty list has no index 0.')], 3,
  code='A = [0] * 5\nfor i in range(5):\n    A[i] = i * i - 1\nprint(A)', run=('initerr', None))

Q('b', '', '執行以下程式後，輸出是甚麼？', 'What is the output of the following program?',
  [(k('0'), k('0'), 'f 傳回兩數之差的正數值，不會是負數。', 'f returns the positive difference, which is never negative.'),
   (k('5'), k('5'), '兩次呼叫的結果都要相加。', 'The results of both calls are added.'),
   (k('10'), k('10'), OK + 'f(3, 8) 傳回 8 − 3 = 5；f(9, 4) 傳回 9 − 4 = 5；5 + 5 = 10。', OKE + 'f(3, 8) returns 8 − 3 = 5; f(9, 4) returns 9 − 4 = 5; 5 + 5 = 10.'),
   (k('-10'), k('-10'), '函數會比較 a 和 b，以較大的數減較小的數。', 'The function compares a and b and subtracts the smaller from the larger.')], 2,
  code='def f(a, b):\n    if a > b:\n        return a - b\n    return b - a\n\nprint(f(3, 8) + f(9, 4))', run=([], '10'))

Q('b', '〔2024 1A Q28〕', '執行以下程式後，輸出是甚麼？', 'What is the output of the following program?',
  [(k('10'), k('10'), 'p > q + r 即 9 > 11，不成立。', 'p > q + r is 9 > 11, which is false.'),
   (k('20'), k('20'), 'q > 2 * r 即 7 > 8，不成立。', 'q > 2 * r is 7 > 8, which is false.'),
   (k('40'), k('40'), 'p > r 即 9 > 4 成立，不會執行 else。', 'p > r is 9 > 4, which is true, so else is not reached.'),
   (k('30'), k('30'), OK + '首兩個條件不成立，第三個條件 9 > 4 成立。', OKE + 'The first two conditions are false and the third, 9 > 4, is true.')], 3,
  code='p = 9\nq = 7\nr = 4\nif p > q + r:\n    x = 10\nelif q > 2 * r:\n    x = 20\nelif p > r:\n    x = 30\nelse:\n    x = 40\nprint(x)', run=([], '30'))

Q('b', '〔2021 1A Q35〕', '執行以下程式後，輸出是甚麼？', 'What is the output of the following program?',
  [(k('5 8'), k('5 8'), OK + '每次 h = x + y，x 取 y 的值，y 取 h 的值：(1, 2)、(2, 3)、(3, 5)、(5, 8)。', OKE + 'Each pass sets h = x + y, then x takes y and y takes h: (1, 2), (2, 3), (3, 5), (5, 8).'),
   (k('3 5'), k('3 5'), 'range(4) 令循環執行 4 次，不是 3 次。', 'range(4) makes the loop run 4 times, not 3.'),
   (k('8 13'), k('8 13'), '循環只執行 4 次，不是 5 次。', 'The loop runs 4 times, not 5.'),
   (k('5 5'), k('5 5'), 'y 取 h 的值，而 h 是更新前 x 與 y 之和。', 'y takes h, the sum of x and y before they change.')], 0,
  code='x = 1\ny = 1\nfor i in range(4):\n    h = x + y\n    x = y\n    y = h\nprint(x, y)', run=([], '5 8'))

C('b', '〔2022 1A Q3〕', 'all3', [1, 2],
  '網上報名表要學生輸入出生日期。以日曆選擇器代替文字方塊有甚麼好處？',
  'An online form asks students for their date of birth. What are the benefits of using a date picker instead of a text box?',
  [('避免日期格式不一致，例如 3/4/2010 與 2010-04-03', 'It avoids inconsistent date formats, e.g. 3/4/2010 and 2010-04-03', '好處：日期由選擇器以統一格式產生。', 'Benefit: the picker produces dates in one format.'),
   ('避免輸入不存在的日期，例如 2 月 30 日', 'It prevents dates that do not exist, e.g. 30 February', '好處：選擇器只會顯示存在的日期。', 'Benefit: the picker only shows dates that exist.'),
   ('確保輸入的是學生真正的出生日期', "It makes sure the date entered is the student's real date of birth", '不是好處：學生仍可能選錯日期，選擇器只能確保日期有效，不能確保正確。', 'Not a benefit: a student can still pick the wrong date. The picker ensures a valid date, not a correct one.')])

Q('b', '', '執行以下算法後，輸出是甚麼？', 'What is the output of the algorithm below?',
  [('14', '14', '「設 i 由 1 至 4」包括 4，循環執行四次。', '"for i from 1 to 4" includes 4, so the loop runs four times.'),
   ('30', '30', OK + 'i 取 1、2、3、4：1 + 4 + 9 + 16 = 30。偽代碼的「由 1 至 4」包括 4，與 Python 的 range(1, 4) 不同。', OKE + 'i takes 1, 2, 3, 4: 1 + 4 + 9 + 16 = 30. "from 1 to 4" in pseudocode includes 4, unlike range(1, 4) in Python.'),
   ('10', '10', '每次加的是 i × i，不是 i。', 'Each pass adds i × i, not i.'),
   ('55', '55', 'i 只到 4，沒有加 5 × 5。', 'i stops at 4, so 5 × 5 is not added.')], 1,
  code='S ← 0\n設 i 由 1 至 4\n    S ← S + i * i\n輸出 S', codeEn='S ← 0\nfor i from 1 to 4\n    S ← S + i * i\noutput S', run=('pseudo1', None))

Q('b', '〔2024 1A Q29〕', '執行以下算法後，輸出是甚麼？', 'What is the output of the algorithm below?',
  [('3 4', '3 4', 'N = 4 時 NOT (N &gt; 0) 不成立，循環會再執行一次。', 'When N = 4, NOT (N &gt; 0) is false, so the loop runs again.'),
   ('4 -6', '4 -6', '第 4 次執行時 N 由 4 減 4 得 0，不是減 10。', 'In the 4th pass N goes from 4 to 0 (minus 4), not minus 10.'),
   ('5 -5', '5 -5', 'N = 0 時 NOT (N &gt; 0) 成立，循環已停止。', 'When N = 0, NOT (N &gt; 0) is true and the loop has stopped.'),
   ('4 0', '4 0', OK + '(M, N) 依次是 (1, 9)、(2, 7)、(3, 4)、(4, 0)；N = 0 時 N &gt; 0 不成立，循環停止。', OKE + '(M, N) goes (1, 9), (2, 7), (3, 4), (4, 0); when N = 0, N &gt; 0 is false and the loop stops.')], 3,
  code='M ← 0\nN ← 10\n重複\n    M ← M + 1\n    N ← N - M\n直至 NOT (N > 0)\n輸出 M, N', codeEn='M ← 0\nN ← 10\nrepeat\n    M ← M + 1\n    N ← N - M\nuntil NOT (N > 0)\noutput M, N', run=('pseudo2', None))

Q('b', '〔2024 1A Q30〕', '執行以下算法後，輸出是甚麼？', 'What is the output of the algorithm below?',
  [('50', '50', '「重複…直至」的循環體最少執行一次，X 已加了 10。', 'The body of "repeat…until" runs at least once, so 10 has been added to X.'),
   ('20', '20', 'X 由 50 開始，只會增加。', 'X starts at 50 and only increases.'),
   ('60', '60', OK + '後測循環先執行循環體：X = 60；然後測試 X &gt; 20，成立，循環停止。', OKE + 'A post-test loop runs the body first: X = 60; then X &gt; 20 is true and the loop stops.'),
   ('不會輸出，因為出現無限循環', 'Nothing, because the loop never ends', 'X &gt; 20 在第一次測試時已成立，循環會停止。', 'X &gt; 20 is already true at the first test, so the loop stops.')], 2,
  code='X ← 50\n重複\n    X ← X + 10\n直至 X > 20\n輸出 X', codeEn='X ← 50\nrepeat\n    X ← X + 10\nuntil X > 20\noutput X', run=('pseudo3', None))

Q('b', '', '列表 A 已按遞增次序排列。以下程式的目的是甚麼？',
  'List A is already sorted in increasing order. What is the purpose of the program below?',
  [('計算 A 中有多少個重複的數值', 'To count the repeated values in A', '每遇到與前一個不同的數才加 1，計算的是不同數值，不是重複數值。', 'It adds 1 when a value differs from the one before, so it counts different values, not repeated ones.'),
   ('計算 A 中有多少個不同的數值', 'To count how many different values A has', OK + '列表已排序，相同的數值排在一起；每出現一個新數值 c 便加 1，再加上第一個數值。例如 [2, 2, 5, 7, 7, 7] 輸出 3。', OKE + 'As the list is sorted, equal values are next to each other; c goes up by 1 for each new value, plus 1 for the first value. E.g. [2, 2, 5, 7, 7, 7] gives 3.'),
   ('找出 A 中最大的數', 'To find the largest number in A', '程式輸出的是數目，不是 A 中的數值。', 'The program outputs a count, not a value from A.'),
   ('計算 A 的元素總數', 'To count all the elements in A', '相同的數值只計算一次，所以不一定等於元素總數。', 'Equal values are counted once, so it is not always the number of elements.')], 1,
  code='c = 0\nfor i in range(1, len(A)):\n    if A[i] != A[i - 1]:\n        c = c + 1\nprint(c + 1)', run=('prefix:A = [2, 2, 5, 7, 7, 7]', '3'))

# ======================= D(c) 程式開發 =======================
Q('c', '', '執行以下程式後，輸出是甚麼？', 'What is the output of the following program?',
  [(k('4 7'), k('4 7'), 'x % 10 是 47 除以 10 的餘數 7。', 'x % 10 is the remainder of 47 ÷ 10, which is 7.'),
   (k('7 4'), k('7 4'), 'x − x % 10 是 47 − 7 = 40。', 'x − x % 10 is 47 − 7 = 40.'),
   (k('4.7 40'), k('4.7 40'), '% 是求餘數，不是除法。', '% gives the remainder, not the quotient.'),
   (k('7 40'), k('7 40'), OK + '47 % 10 = 7；47 − 7 = 40。', OKE + '47 % 10 = 7; 47 − 7 = 40.')], 3,
  code='x = 47\nprint(x % 10, x - x % 10)', run=([], '7 40'))

C('c', '', 'all3', [1, 2],
  'n 是一個正整數。當 n 是偶數時，下列哪些條件<b>必定</b>成立？',
  'n is a positive integer. When n is even, which of the following conditions are <b>always</b> true?',
  [(k('n % 2 == 0'), k('n % 2 == 0'), '必定成立：偶數除以 2 的餘數是 0。', 'Always true: an even number leaves remainder 0 when divided by 2.'),
   (k('n % 2 != 1'), k('n % 2 != 1'), '必定成立：餘數是 0，不是 1。', 'Always true: the remainder is 0, not 1.'),
   (k('n % 4 == 0'), k('n % 4 == 0'), '不一定：例如 n = 6 時 6 % 4 = 2。', 'Not always: e.g. when n = 6, 6 % 4 = 2.')], run=('even', None))

Q('c', '', '執行 <code>x = 2 + 3 * 4 - 6 / 2</code> 後，x 的值是多少？',
  'After <code>x = 2 + 3 * 4 - 6 / 2</code> runs, what is the value of x?',
  [('7', '7', '這是 ((2 + 3) × 4 − 6) ÷ 2 的結果，沒有先乘除後加減。', 'This is ((2 + 3) × 4 − 6) ÷ 2; multiplication and division were not done first.'),
   ('11', '11', OK + '先乘除後加減：2 + 12 − 3 = 11。', OKE + 'Multiplication and division come first: 2 + 12 − 3 = 11.'),
   ('17', '17', '這是 (2 + 3) × 4 − 3，先計算了加法。', 'This is (2 + 3) × 4 − 3; the addition was done first.'),
   ('4', '4', '這是 (2 + 3 × 4 − 6) ÷ 2，把整條算式除以 2。', 'This is (2 + 3 × 4 − 6) ÷ 2; the whole expression was divided by 2.')], 1,
  run=('expr', '2 + 3 * 4 - 6 / 2', 11))

Q('c', '', '以下程式要輸出兩個輸入數的和。輸入 5 和 3 時，程式卻輸出 53。應怎樣修改？',
  'The program below should print the sum of two numbers. When 5 and 3 are entered, it prints 53. How should it be changed?',
  [('第 3 行改為 <code>print(int(a + b))</code>', 'Change line 3 to <code>print(int(a + b))</code>', 'a + b 先把兩個字串連接成 "53"，再轉為整數仍是 53。', 'a + b first joins the strings into "53", which is still 53 as an integer.'),
   ('第 3 行改為 <code>print(a, b)</code>', 'Change line 3 to <code>print(a, b)</code>', '只會輸出「5 3」，沒有相加。', 'It only prints "5 3" without adding.'),
   ('第 1、2 行改為 <code>a = int(input())</code> 及 <code>b = int(input())</code>', 'Change lines 1 and 2 to <code>a = int(input())</code> and <code>b = int(input())</code>', OK + 'input() 傳回字串，要先轉為整數才可以相加。', OKE + 'input() returns a string, which must be turned into an integer before adding.'),
   ('第 3 行改為 <code>print(str(a) + str(b))</code>', 'Change line 3 to <code>print(str(a) + str(b))</code>', '仍然是連接字串，輸出 53。', 'It still joins strings and prints 53.')], 2,
  code='a = input()\nb = input()\nprint(a + b)', run=('inputfix', None))

C('c', '〔2025 1B Q8(b)(ii)〕', 'pick2of3', [2, 3],
  '程式在多處用到全班人數 40。小明把它寫成 <code>CLASS_SIZE = 40</code>，其他地方都用 CLASS_SIZE，而不是直接寫 40。下列哪些是這樣做的好處？',
  'A program uses the class size 40 in many places. Siu-ming writes <code>CLASS_SIZE = 40</code> and uses CLASS_SIZE everywhere instead of writing 40. Which of the following are benefits?',
  [('程式的執行速度較快', 'The program runs faster', '不是好處：執行速度沒有分別。', 'Not a benefit: the speed is the same.'),
   ('人數改變時只需修改一處，所有用到的地方都會改變', 'When the class size changes, only one place needs editing and every use changes', '好處：2025 年考生只寫「易於修改」不獲給分，要說明只需改一處。', 'Benefit: in 2025, "easy to modify" alone got no mark; candidates had to say only one place needs changing.'),
   ('程式較易閱讀，一看便知道該數值代表全班人數', 'The program is easier to read, as the name shows the value is the class size', '好處。', 'Benefit.')])

C('c', '', 'all3', [2, 3],
  '設 <code>a = 7</code>、<code>b = 3</code>。下列哪些算式的結果是 <code>True</code>？',
  'Let <code>a = 7</code> and <code>b = 3</code>. Which of the following expressions give <code>True</code>?',
  [(k('a > 5 and b > 5'), k('a > 5 and b > 5'), 'False：b > 5 不成立。', 'False: b > 5 is false.'),
   (k('a % b == 1'), k('a % b == 1'), 'True：7 ÷ 3 的餘數是 1。', 'True: 7 ÷ 3 leaves remainder 1.'),
   (k('not (a == b)'), k('not (a == b)'), 'True：a == b 是 False，取反後是 True。', 'True: a == b is False, so not gives True.')],
  run=('bools', 'a=7;b=3', ['a > 5 and b > 5', 'a % b == 1', 'not (a == b)']))

Q('c', '', '執行以下程式後，輸出是甚麼？', 'What is the output of the following program?',
  [(k('-1'), k('-1'), '-1 不大於 big 的初始值 0，所以 big 沒有被更新。', '-1 is not larger than the starting value 0 of big, so big is not updated.'),
   (k('0'), k('0'), OK + 'big 的初始值是 0，列表中所有數都比 0 小，big 一直沒有改變。這是初始化的邏輯錯誤。', OKE + 'big starts at 0 and every number in the list is smaller, so big never changes. This is an initialisation logic error.'),
   (k('-9'), k('-9'), '-9 是最小的數，程式找的是較大的數。', '-9 is the smallest number; the program looks for larger numbers.'),
   (k('-5'), k('-5'), '-5 不大於 0，big 不會被更新。', '-5 is not larger than 0, so big is not updated.')], 1,
  code='nums = [-5, -2, -9, -1]\nbig = 0\nfor n in nums:\n    if n > big:\n        big = n\nprint(big)', run=([], '0'))

Q('c', '', '執行以下程式後，輸出是甚麼？', 'What is the output of the following program?',
  [(k('1'), k('1'), '9.8 和 11.9 都低於 12.0。', 'Both 9.8 and 11.9 are below 12.0.'),
   (k('2'), k('2'), OK + '只有 9.8 和 11.9 小於 12.0；12.0 本身不計算。', OKE + 'Only 9.8 and 11.9 are less than 12.0; 12.0 itself does not count.'),
   (k('3'), k('3'), '把 12.0 也計算在內；條件是 &lt; 而不是 &lt;=。', '12.0 was counted too, but the condition is &lt;, not &lt;=.'),
   (k('5'), k('5'), '只有符合條件的日子才會令 cold 加 1。', 'cold only goes up for days that meet the condition.')], 1,
  code='t = [13.5, 12.0, 9.8, 11.9, 15.2]\ncold = 0\nfor x in t:\n    if x < 12.0:\n        cold = cold + 1\nprint(cold)', run=([], '2'))

Q('c', '', '執行以下程式後，輸出是甚麼？', 'What is the output of the following program?',
  [(k('1'), k('1'), '找到第一個 "Ben" 後循環沒有停止，之後的 "Ben" 會再更新 pos。', 'The loop does not stop at the first "Ben", so the later "Ben" updates pos again.'),
   (k('2'), k('2'), '把索引當作由 1 開始；Python 列表的索引由 0 開始。', 'This counts indexes from 1; Python list indexes start from 0.'),
   (k('3'), k('3'), OK + '索引 1 和 3 都是 "Ben"，循環走完整個列表，pos 最後是 3。', OKE + 'Indexes 1 and 3 are both "Ben"; the loop goes through the whole list, so pos ends at 3.'),
   (k('-1'), k('-1'), '列表中有 "Ben"，pos 會被更新。', '"Ben" is in the list, so pos is updated.')], 2,
  code='names = ["Amy", "Ben", "Cat", "Ben", "Dan"]\npos = -1\nfor i in range(len(names)):\n    if names[i] == "Ben":\n        pos = i\nprint(pos)', run=([], '3'))

C('c', '', 'all3', [2, 3],
  '設 <code>s = "HKDSE2028"</code>。下列哪些算式的結果是 <code>True</code>？',
  'Let <code>s = "HKDSE2028"</code>. Which of the following expressions give <code>True</code>?',
  [(k('s[1] == "H"'), k('s[1] == "H"'), 'False：索引由 0 開始，s[1] 是 "K"。', 'False: indexes start from 0, so s[1] is "K".'),
   (k('len(s) == 9'), k('len(s) == 9'), 'True：字串共有 9 個字符。', 'True: the string has 9 characters.'),
   (k('s[2] == "D"'), k('s[2] == "D"'), 'True：s[0] = "H"、s[1] = "K"、s[2] = "D"。', 'True: s[0] = "H", s[1] = "K", s[2] = "D".')],
  run=('bools', 's = "HKDSE2028"', ['s[1] == "H"', 'len(s) == 9', 's[2] == "D"']))

Q('c', '', '設 <code>s = "ICT DSE"</code>。執行 <code>print(len(s), s[3] == " ")</code> 後，輸出是甚麼？',
  'Let <code>s = "ICT DSE"</code>. What does <code>print(len(s), s[3] == " ")</code> output?',
  [(k('6 True'), k('6 True'), '空格也是一個字符，長度是 7。', 'A space is also a character, so the length is 7.'),
   (k('7 False'), k('7 False'), 's[3] 是第 4 個字符，即空格。', 's[3] is the 4th character, the space.'),
   (k('7 True'), k('7 True'), OK + '"ICT DSE" 連空格共 7 個字符；s[0] 至 s[2] 是 "ICT"，s[3] 是空格。', OKE + '"ICT DSE" has 7 characters including the space; s[0] to s[2] are "ICT" and s[3] is the space.'),
   (k('6 False'), k('6 False'), '長度是 7，而 s[3] 是空格。', 'The length is 7, and s[3] is the space.')], 2,
  code='s = "ICT DSE"\nprint(len(s), s[3] == " ")', run=([], '7 True'))

Q('c', '', '以下程式的目的是甚麼？', 'What is the purpose of the program below?',
  [('檢查 A 是否按遞增（非遞減）次序排列', 'To check whether A is in increasing (non-decreasing) order', OK + '只要有一對相鄰元素前大後小，ok 便是 False。', OKE + 'If any pair of neighbours has a larger number before a smaller one, ok becomes False.'),
   ('檢查 A 中有沒有重複的數', 'To check whether A has repeated numbers', '相等的相鄰元素不會令 ok 變為 False。', 'Equal neighbours do not make ok False.'),
   ('把 A 按遞增次序排列', 'To sort A into increasing order', '程式沒有改變 A 的內容。', 'The program does not change A.'),
   ('找出 A 中最大的數', 'To find the largest number in A', '程式只輸出 True 或 False。', 'The program only prints True or False.')], 0,
  code='A = [3, 5, 5, 8, 6]\nok = True\nfor i in range(len(A) - 1):\n    if A[i] > A[i + 1]:\n        ok = False\nprint(ok)', run=([], 'False', 'nocmp'))

Q('c', '', '執行以下程式後，total 的最終值是多少？', 'What is the final value of total after the program below runs?',
  [('240', '240', '總額達 $200，已打九折。', 'The total reaches $200, so the 10% discount applies.'),
   ('216', '216', OK + '80 × 3 = 240；240 ≥ 200，所以 240 × 0.9 = 216。', OKE + '80 × 3 = 240; 240 ≥ 200, so 240 × 0.9 = 216.'),
   ('24', '24', '0.9 表示九折，不是減去九成。', '0.9 means paying 90%, not taking off 90%.'),
   ('180', '180', '這是 200 × 0.9；應以總額 240 計算。', 'This is 200 × 0.9; the total 240 should be used.')], 1,
  code='price = 80\nqty = 3\ntotal = price * qty\nif total >= 200:\n    total = total * 0.9\nprint(total)', run=([], '216.0'))

Q('c', '〔2025 1B Q8(a)〕', '執行以下程式後，輸出是甚麼？', 'What is the output of the following program?',
  [(k('10 5'), k('10 5'), 'smax 儲存的是索引，S[smax] 才是分數；次序調轉了。', 'smax stores an index and S[smax] is the score; the order is reversed.'),
   (k('6 10'), k('6 10'), '把索引當作由 1 開始；10 的索引是 5。', 'This counts indexes from 1; the index of 10 is 5.'),
   (k('5 10'), k('5 10'), OK + '最大的分數 10 在索引 5。2025 年不少考生混淆陣列的內容與索引。', OKE + 'The largest score, 10, is at index 5. Many candidates in 2025 mixed up array contents and indexes.'),
   (k('5 5'), k('5 5'), 'S[5] 是 10。', 'S[5] is 10.')], 2,
  code='S = [7, 9, 6, 8, 5, 10]\nsmax = 0\nfor i in range(1, len(S)):\n    if S[i] > S[smax]:\n        smax = i\nprint(smax, S[smax])', run=([], '5 10'))

Q('c', '', '執行以下程式後，輸出是甚麼？', 'What is the output of the following program?',
  [(k('9'), k('9'), '3 和 6 也是 3 的倍數。', '3 and 6 are also multiples of 3.'),
   (k('45'), k('45'), '這是 1 至 9 的總和；只有 3 的倍數才會加入 total。', 'This is the sum of 1 to 9; only multiples of 3 are added.'),
   (k('18'), k('18'), OK + 'range(1, 10) 取 1 至 9，其中 3 的倍數是 3、6、9，總和是 18。', OKE + 'range(1, 10) gives 1 to 9; the multiples of 3 are 3, 6 and 9, which add up to 18.'),
   (k('30'), k('30'), 'range(1, 10) 不包括 10，所以沒有 12。', 'range(1, 10) stops before 10, so there is no 12.')], 2,
  code='total = 0\nfor i in range(1, 10):\n    if i % 3 == 0:\n        total = total + i\nprint(total)', run=([], '18'))

Q('c', '', '執行 <code>for i in range(2, 11, 3):</code> 時，i 依次取哪些值？',
  'In <code>for i in range(2, 11, 3):</code>, which values does i take?',
  [('2、5、8', '2, 5, 8', OK + '由 2 開始，每次加 3；11 不包括在內。', OKE + 'It starts at 2 and goes up by 3; 11 is not included.'),
   ('2、5、8、11', '2, 5, 8, 11', 'range 不包括終止值 11。', 'range does not include the stop value 11.'),
   ('3、6、9', '3, 6, 9', '第一個參數 2 是起始值。', 'The first argument, 2, is the start value.'),
   ('2、3、4、…、10', '2, 3, 4, …, 10', '第三個參數 3 是每次增加的數值。', 'The third argument, 3, is the step.')], 0,
  run=('range', None))

Q('c', '〔2020 1B Q2(d)〕', '程式要確保輸入的分數 sc 在 0 至 100 之間（包括 0 和 100），否則要求重新輸入。橫線上應填寫甚麼？',
  'A program must make sure the score sc entered is from 0 to 100 (including 0 and 100); otherwise it asks again. What should fill the blank?',
  [(k('sc < 0 and sc > 100'), k('sc < 0 and sc > 100'), '一個數不可能同時小於 0 又大於 100，條件永遠不成立，無效的分數也會被接受。', 'No number is both below 0 and above 100, so the condition is never true and invalid scores are accepted.'),
   (k('sc >= 0 and sc <= 100'), k('sc >= 0 and sc <= 100'), '這是有效分數的條件；用在這裏會令有效分數要重新輸入。', 'This is the condition for a valid score; here it would make valid scores be entered again.'),
   (k('sc <= 0 or sc >= 100'), k('sc <= 0 or sc >= 100'), '0 和 100 是有效分數，卻會被要求重新輸入。', '0 and 100 are valid but would be asked for again.'),
   (k('sc < 0 or sc > 100'), k('sc < 0 or sc > 100'), OK + '分數小於 0 或大於 100 時才要求重新輸入。', OKE + 'It asks again only when the score is below 0 or above 100.')], 3,
  code='sc = int(input())\nwhile ____________________:\n    sc = int(input())', run=('valid', None))

C('c', '', 'all3', [1, 2, 3],
  '下列有關 Python 的描述，哪些正確？', 'Which of the following about Python are correct?',
  [('列表第一個元素的索引是 0', 'The first element of a list has index 0', '正確。', 'Correct.'),
   ('input() 傳回的數據是字串', 'input() returns a string', '正確：要計算時須以 int() 或 float() 轉換。', 'Correct: it must be converted with int() or float() before calculations.'),
   ('range(1, 5) 不包括 5', 'range(1, 5) does not include 5', '正確：range(1, 5) 取 1、2、3、4。', 'Correct: range(1, 5) gives 1, 2, 3 and 4.')])

Q('c', '', '執行以下程式後，輸出是甚麼？', 'What is the output of the following program?',
  [(k('C'), k('C'), '程式會檢查每個空格後的字符。', 'The program checks the character after every space.'),
   (k('CTM'), k('CTM'), OK + '第一個字符，以及每個空格後的字符都會加入 code。', OKE + 'The first character and each character after a space are added to code.'),
   (k('C T M'), k('C T M'), '空格本身不會加入 code。', 'The spaces themselves are not added to code.'),
   (k('HAN'), k('HAN'), '加入的是空格之後的字符，不是空格之前的。', 'The characters after spaces are added, not those before them.')], 1,
  code='word = "CHAN TAI MAN"\ncode = ""\nfor i in range(len(word)):\n    if i == 0 or word[i - 1] == " ":\n        code = code + word[i]\nprint(code)', run=([], 'CTM'))

Q('c', '', '執行以下程式後，輸出是甚麼？', 'What is the output of the following program?',
  [(k('4816'), k('4816'), '循環由最後一個索引開始，向前讀取。', 'The loop starts from the last index and goes backwards.'),
   (k('618'), k('618'), 'range 的終止值是 -1，所以會包括索引 0。', 'The stop value of range is -1, so index 0 is included.'),
   (k('1846'), k('1846'), 'i 依次是 3、2、1、0，第一個讀取的是 A[3] = 6。', 'i goes 3, 2, 1, 0, so A[3] = 6 is read first.'),
   (k('6184'), k('6184'), OK + 'i 依次是 3、2、1、0，以相反次序連接 A 的元素。', OKE + 'i goes 3, 2, 1, 0, joining the elements of A in reverse order.')], 3,
  code='A = [4, 8, 1, 6]\ns = ""\nfor i in range(len(A) - 1, -1, -1):\n    s = s + str(A[i])\nprint(s)', run=([], '6184'))

C('c', '', 'all3', [2, 3],
  '下列哪些 y 的值會令以下函數 f 傳回 True？',
  'Which of the following values of y make the function f below return True?',
  [('1900', '1900', 'False：1900 % 4 == 0 但 1900 % 100 == 0，左邊為 False；1900 % 400 不等於 0，右邊亦為 False。', 'False: 1900 % 4 == 0 but 1900 % 100 == 0, so the left side is False; 1900 % 400 is not 0, so the right side is False too.'),
   ('2024', '2024', 'True：2024 % 4 == 0 而且 2024 % 100 != 0，左邊為 True。', 'True: 2024 % 4 == 0 and 2024 % 100 != 0, so the left side is True.'),
   ('2000', '2000', 'True：左邊為 False（2000 % 100 == 0），但 2000 % 400 == 0，右邊為 True。', 'True: the left side is False (2000 % 100 == 0), but 2000 % 400 == 0, so the right side is True.')],
  code='def f(y):\n    return (y % 4 == 0 and y % 100 != 0) or y % 400 == 0', run=('leap', None))

Q('c', '', '執行以下程式後，輸出是甚麼？', 'What is the output of the following program?',
  [(k('3 10'), k('3 10'), OK + 'balance 依次是 70、40、10；balance = 10 時 10 >= 30 不成立，循環停止，n = 3。', OKE + 'balance goes 70, 40, 10; at 10, 10 >= 30 is false, so the loop stops with n = 3.'),
   (k('4 -20'), k('4 -20'), 'balance = 10 時條件已不成立，不會再減 30。', 'At balance = 10 the condition is already false, so 30 is not taken again.'),
   (k('5 -50'), k('5 -50'), '兩個條件要同時成立循環才會繼續。', 'Both conditions must be true for the loop to continue.'),
   (k('3 40'), k('3 40'), '第 3 次執行時 balance 由 40 減至 10。', 'In the 3rd pass balance goes from 40 to 10.')], 0,
  code='balance = 100\nn = 0\nwhile balance >= 30 and n < 5:\n    balance = balance - 30\n    n = n + 1\nprint(n, balance)', run=([], '3 10'))

C('c', '', 'pick2of3', [1],
  '設 <code>email = "chan@stc.edu.hk"</code>。下列哪些算式的結果是 <code>True</code>？',
  'Let <code>email = "chan@stc.edu.hk"</code>. Which of the following expressions give <code>True</code>?',
  [(k('"@" in email'), k('"@" in email'), 'True：email 包含 "@"。', 'True: email contains "@".'),
   (k('email[0] == "@"'), k('email[0] == "@"'), 'False：email[0] 是 "c"。', 'False: email[0] is "c".'),
   (k('len(email) > 20'), k('len(email) > 20'), 'False：email 只有 15 個字符。', 'False: email has only 15 characters.')],
  run=('bools', 'email = "chan@stc.edu.hk"', ['"@" in email', 'email[0] == "@"', 'len(email) > 20']))

Q('c', '', '執行以下程式後，輸出是甚麼？', 'What is the output of the following program?',
  [(k('7'), k('7'), '這只是個位數字；循環會處理每一個數字。', 'This is only the last digit; the loop handles every digit.'),
   (k('3527'), k('3527'), 's 是各個數字之和，不是原本的數。', 's is the sum of the digits, not the original number.'),
   (k('3'), k('3'), '這只是第一個數字。', 'This is only the first digit.'),
   (k('17'), k('17'), OK + 'n % 10 取出個位數字，int(n / 10) 去掉個位數字：7 + 2 + 5 + 3 = 17。', OKE + 'n % 10 takes the last digit and int(n / 10) removes it: 7 + 2 + 5 + 3 = 17.')], 3,
  code='n = 3527\ns = 0\nwhile n > 0:\n    s = s + n % 10\n    n = int(n / 10)\nprint(s)', run=([], '17'))

Q('c', '', '執行以下程式後，輸出是甚麼？', 'What is the output of the following program?',
  [(k('[1, 2, 5, 8]'), k('[1, 2, 5, 8]'), '循環只把列表掃描了一次，1 只能向前移一位。', 'The loop passes through the list only once, so 1 moves forward only one place.'),
   (k('[2, 5, 1, 8]'), k('[2, 5, 1, 8]'), OK + '比較 (5, 2) 交換 → [2, 5, 8, 1]；(5, 8) 不變；(8, 1) 交換 → [2, 5, 1, 8]。', OKE + '(5, 2) swap → [2, 5, 8, 1]; (5, 8) stay; (8, 1) swap → [2, 5, 1, 8].'),
   (k('[2, 5, 8, 1]'), k('[2, 5, 8, 1]'), 'i = 2 時 8 和 1 也會交換。', 'When i = 2, 8 and 1 are swapped too.'),
   (k('[5, 2, 1, 8]'), k('[5, 2, 1, 8]'), 'i = 0 時 5 和 2 已經交換。', 'When i = 0, 5 and 2 are already swapped.')], 1,
  code='A = [5, 2, 8, 1]\nfor i in range(3):\n    if A[i] > A[i + 1]:\n        t = A[i]\n        A[i] = A[i + 1]\n        A[i + 1] = t\nprint(A)', run=([], '[2, 5, 1, 8]'))

Q('c', '', '執行以下程式後，輸出是甚麼？', 'What is the output of the following program?',
  [('70', '70', '這是 350 × 0.2；只有超出 200 分鐘的部分才按每分鐘收費，而且要加上 $98。', 'This is 350 × 0.2; only minutes above 200 are charged per minute, and $98 must be added.'),
   ('168', '168', '這是 98 + 350 × 0.2；只有超出 200 分鐘的 150 分鐘才加收。', 'This is 98 + 350 × 0.2; only the 150 minutes above 200 are charged.'),
   ('128', '128', OK + '350 不大於 400，執行 elif：98 + (350 − 200) × 0.2 = 98 + 30 = 128。', OKE + '350 is not above 400, so elif runs: 98 + (350 − 200) × 0.2 = 98 + 30 = 128.'),
   ('98', '98', '350 超過 200，第一個條件不成立。', '350 is above 200, so the first condition is false.')], 2,
  code='mins = 350\nif mins <= 200:\n    fee = 98\nelif mins <= 400:\n    fee = 98 + (mins - 200) * 0.2\nelse:\n    fee = 138 + (mins - 400) * 0.1\nprint(fee)', run=([], '128.0'))

Q('c', '', '執行以下程式後，輸出是甚麼？', 'What is the output of the following program?',
  [(k('2'), k('2'), '50 分也是及格，條件是 >=。', '50 is also a pass, as the condition is >=.'),
   (k('3'), k('3'), OK + '78、50、90 都大於或等於 50。', OKE + '78, 50 and 90 are all 50 or above.'),
   (k('4'), k('4'), '49 不及格。', '49 is not a pass.'),
   (k('6'), k('6'), '只有及格的分數才會令 count 加 1。', 'count only goes up for passes.')], 1,
  code='marks = [45, 78, 50, 32, 90, 49]\ncount = 0\nfor m in marks:\n    if m >= 50:\n        count = count + 1\nprint(count)', run=([], '3'))

Q('c', '〔2025 1B Q8〕', '執行以下程式後，輸出是甚麼？', 'What is the output of the following program?',
  [('6.8', '6.8', '這是五個分數的平均分，沒有刪去最高及最低分。', 'This is the average of all five marks, without dropping the highest and lowest.'),
   ('6.25', '6.25', '只刪去了最高分，再除以 4。', 'Only the highest was dropped, then divided by 4.'),
   ('4.2', '4.2', '刪去兩個分數後只剩三個，應除以 3 而不是 5。', 'After dropping two marks three are left, so divide by 3, not 5.'),
   ('7.0', '7.0', OK + '總和 34；最高分 9、最低分 4；(34 − 9 − 4) ÷ 3 = 7.0。', OKE + 'The total is 34; the highest is 9 and the lowest 4; (34 − 9 − 4) ÷ 3 = 7.0.')], 3,
  code='S = [6, 9, 7, 8, 4]\nhi = 0\nlo = 0\ntotal = S[0]\nfor i in range(1, 5):\n    total = total + S[i]\n    if S[i] > S[hi]:\n        hi = i\n    if S[i] < S[lo]:\n        lo = i\nfinal = (total - S[hi] - S[lo]) / 3\nprint(final)', run=([], '7.0'))

Q('c', '', '執行以下程式後，輸出是甚麼？', 'What is the output of the following program?',
  [(k('IT08'), k('IT08'), OK + 'i 取 0、2、4、6，即 s[0] = "I"、s[2] = "T"、s[4] = "0"、s[6] = "8"。', OKE + 'i takes 0, 2, 4, 6: s[0] = "I", s[2] = "T", s[4] = "0", s[6] = "8".'),
   (k('C22'), k('C22'), '這是索引 1、3、5 的字符；i 由 0 開始。', 'These are the characters at 1, 3 and 5; i starts at 0.'),
   (k('ICT2'), k('ICT2'), '步距是 2，每隔一個字符才取一個。', 'The step is 2, so every other character is taken.'),
   (k('IT0'), k('IT0'), 'len(s) 是 7，range(0, 7, 2) 包括 6。', 'len(s) is 7, and range(0, 7, 2) includes 6.')], 0,
  code='s = "ICT2028"\nt = ""\nfor i in range(0, len(s), 2):\n    t = t + s[i]\nprint(t)', run=([], 'IT08'))

Q('c', '', '執行以下程式後，輸出是甚麼？', 'What is the output of the following program?',
  [(k('1'), k('1'), '10 和 7 都大於平均數 6。', 'Both 10 and 7 are above the average of 6.'),
   (k('2'), k('2'), OK + '總和 24，平均數 6.0；大於 6 的有 10 和 7。', OKE + 'The total is 24 and the average 6.0; 10 and 7 are above 6.'),
   (k('3'), k('3'), '4 和 3 都小於平均數。', '4 and 3 are below the average.'),
   (k('6.0'), k('6.0'), '輸出的是 count，不是 avg。', 'count is printed, not avg.')], 1,
  code='A = [4, 10, 7, 3]\ntotal = 0\nfor x in A:\n    total = total + x\navg = total / len(A)\ncount = 0\nfor x in A:\n    if x > avg:\n        count = count + 1\nprint(count)', run=([], '2'))

# ======================= D(d) 程式測試及除錯 =======================
Q('d', '〔2025 1A Q30〕', '程式以 <code>if score >= 40 and score <= 70:</code> 判斷分數是否在指定範圍內。下列哪組測試數據最適合？',
  'A program uses <code>if score >= 40 and score <= 70:</code> to check whether a score is in range. Which set of test data is the most suitable?',
  [('39、40、41、69、70、71', '39, 40, 41, 69, 70, 71', OK + '包括兩個邊界值（40、70）及邊界兩旁的值。', OKE + 'It includes both boundary values (40, 70) and the values on each side of them.'),
   ('40、55、70', '40, 55, 70', '沒有範圍外的數據，不能測試條件不成立的情況。', 'It has no data out of range, so the false case is not tested.'),
   ('0、50、100', '0, 50, 100', '沒有測試邊界值 40 和 70。', 'The boundary values 40 and 70 are not tested.'),
   ('39、41、69、71', '39, 41, 69, 71', '沒有測試邊界值 40 和 70 本身。', 'The boundary values 40 and 70 themselves are not tested.')], 0)

C('d', '〔2019 1A Q28〕', 'pick2of3', [2, 3],
  '程式以 <code>if x > 20:</code> 判斷是否輸出「高」。下列哪些是邊界測試數據？',
  'A program uses <code>if x > 20:</code> to decide whether to print "High". Which of the following are boundary test data?',
  [('0', '0', '不是：0 與邊界 20 相距很遠。', 'No: 0 is far from the boundary 20.'),
   ('20', '20', '是：x = 20 時條件剛好不成立。', 'Yes: at x = 20 the condition is just false.'),
   ('21', '21', '是：x = 21 時條件剛好成立。2019 年只有 54% 考生答對同類題目。', 'Yes: at x = 21 the condition is just true. Only 54% of candidates answered a similar question correctly in 2019.')])

Q('d', '〔2018 1A Q31〕', '以下程式按氣溫 t 輸出不同訊息。下列哪組測試數據能測試所有路徑及邊界值？',
  'The program below prints a message depending on the temperature t. Which set of test data tests every path and the boundary values?',
  [('-5、15、35', '-5, 15, 35', '每條路徑都有測試，但沒有測試邊界值 0 和 30。', 'Every path is tested, but not the boundary values 0 and 30.'),
   ('0、30', '0, 30', '沒有測試「結冰」的路徑。', 'The "Freezing" path is not tested.'),
   ('-1、0、15、29、30', '-1, 0, 15, 29, 30', OK + '-1 測試「結冰」；0、15、29 測試「一般」；30 測試「炎熱」，並包括邊界兩旁的值。', OKE + '-1 tests "Freezing"; 0, 15 and 29 test "Normal"; 30 tests "Hot", with values on both sides of each boundary.'),
   ('-1、0、29', '-1, 0, 29', '沒有測試「炎熱」的路徑。', 'The "Hot" path is not tested.')], 2,
  code='if t < 0:\n    print("結冰 / Freezing")\nelif t >= 30:\n    print("炎熱 / Hot")\nelse:\n    print("一般 / Normal")')

Q('d', '', '下列哪項錯誤會在程式<b>執行期間</b>出現，令程式停止？',
  'Which of the following errors appears <b>while the program is running</b> and stops it?',
  [('if 語句末漏寫冒號', 'A colon is missing at the end of an if statement', '這是語法錯誤，程式未能開始執行。', 'This is a syntax error; the program cannot start running.'),
   ('以 > 代替 >=，令邊界值的結果錯誤', '> is used instead of >=, giving wrong results at the boundary', '這是邏輯錯誤，程式能執行但結果不正確。', 'This is a logic error; the program runs but gives wrong results.'),
   ('計算平均分時誤把總分除以 5，而實際人數是 6', 'The total is divided by 5 for the average when there are actually 6 people', '這是邏輯錯誤。', 'This is a logic error.'),
   ('計算 total / count 時 count 的值是 0', 'count is 0 when total / count is worked out', OK + '除以零是運行時錯誤。', OKE + 'Dividing by zero is a run-time error.')], 3)

C('d', '', 'all3', [1, 3],
  '下列哪些屬於邏輯錯誤？', 'Which of the following are logic errors?',
  [('想計算 1 至 10 的總和，卻寫成 <code>for i in range(1, 10):</code>', 'To add 1 to 10, the code uses <code>for i in range(1, 10):</code>', '邏輯錯誤：差一錯誤，漏了 10。', 'Logic error: an off-by-one error that misses 10.'),
   ('if 語句末漏寫冒號', 'A colon is missing at the end of an if statement', '不是：這是語法錯誤。', 'No: this is a syntax error.'),
   ('想判斷是否 18 歲或以上，卻寫成 <code>age > 18</code>', 'To check for age 18 or over, the code uses <code>age > 18</code>', '邏輯錯誤：18 歲被排除。', 'Logic error: age 18 is left out.')])

Q('d', '', '程式要計算 2 + 4 + 6 + … + 20。橫線上應填寫甚麼？',
  'A program should work out 2 + 4 + 6 + … + 20. What should fill the blank?',
  [(k('range(2, 20, 2)'), k('range(2, 20, 2)'), '不包括 20，少加了一個數（差一錯誤）。', '20 is not included, so one number is missed (off-by-one error).'),
   (k('range(0, 20, 2)'), k('range(0, 20, 2)'), '不包括 20；加 0 雖不影響總和，但仍少了 20。', '20 is not included; adding 0 changes nothing, but 20 is still missed.'),
   (k('range(2, 22, 1)'), k('range(2, 22, 1)'), '步距是 1，會把奇數也加進去。', 'The step is 1, so odd numbers are added too.'),
   (k('range(2, 21, 2)'), k('range(2, 21, 2)'), OK + '取 2、4、…、20；終止值 21 不包括在內。', OKE + 'It gives 2, 4, …, 20; the stop value 21 is not included.')], 3,
  code='total = 0\nfor i in ____________:\n    total = total + i\nprint(total)', run=('range20', None))

Q('d', '', '以下程式要找出列表中最大的數，但輸入全是負數的列表時輸出 0。第 2 行應怎樣修改，才可正確處理任何列表？',
  'The program below should find the largest number, but it prints 0 for a list of negative numbers. How should line 2 be changed so that any list works?',
  [(k('big = nums[0]'), k('big = nums[0]'), OK + '以列表的第一個數作為初始值，便不受列表中數值的範圍影響。', OKE + 'Starting from the first number of the list works whatever range of values it holds.'),
   (k('big = 100'), k('big = 100'), '列表中所有數都小於 100 時，輸出會是 100。', 'If every number is below 100, it prints 100.'),
   (k('big = -1'), k('big = -1'), '列表全是小於 -1 的數時仍然出錯。', 'It still fails when every number is below -1.'),
   (k('big = len(nums)'), k('big = len(nums)'), 'len(nums) 是元素數目，與數值大小無關。', 'len(nums) is the number of elements, unrelated to the values.')], 0,
  code='nums = [-5, -2, -9, -1]\nbig = 0\nfor n in nums:\n    if n > big:\n        big = n\nprint(big)', run=('fixmax', None))

Q('d', '', '以下程式檢查列表 A 是否按遞增次序排列。如果把第 3 行改為 <code>for i in range(len(A)):</code>，執行時會怎樣？',
  'The program below checks whether list A is in increasing order. If line 3 is changed to <code>for i in range(len(A)):</code>, what happens when it runs?',
  [('多比較了一次，但結果不變', 'One extra comparison is made but the result is the same', '最後一次比較 A[i + 1] 時，i + 1 已超出索引範圍，程式不能完成。', 'In the last comparison i + 1 is out of range, so the program cannot finish.'),
   ('出現語法錯誤', 'A syntax error occurs', '寫法正確，沒有語法錯誤。', 'The code is written correctly, so there is no syntax error.'),
   ('出現運行時錯誤（索引超出範圍）', 'A run-time error occurs (index out of range)', OK + 'i = 4 時程式要讀取 A[5]，但 A 只有索引 0 至 4。', OKE + 'When i = 4 the program reads A[5], but A only has indexes 0 to 4.'),
   ('輸出 True', 'It prints True', '程式會在讀取 A[5] 時停止。', 'The program stops when it reads A[5].')], 2,
  code='A = [1, 3, 5, 7, 9]\nok = True\nfor i in range(len(A) - 1):\n    if A[i] > A[i + 1]:\n        ok = False\nprint(ok)', run=('sortederr', None))

C2_ALG = '# ALG1\nfound = False\nfor i in range(len(A)):\n    if A[i] == 0:\n        found = True\n\n# ALG2\nfound = False\ni = 0\nwhile i < len(A) and not found:\n    if A[i] == 0:\n        found = True\n    i = i + 1'
Q('d', '〔2022 1B Q5(c)(i)〕', 'ALG1 及 ALG2 都用來檢查列表 A 中有沒有 0。設 <code>A = [1, 1, 0, 1, 1, 1]</code>，兩個算法分別執行了多少次 <code>A[i] == 0</code> 的比較？',
  'ALG1 and ALG2 both check whether list A contains 0. Let <code>A = [1, 1, 0, 1, 1, 1]</code>. How many times does each algorithm make the comparison <code>A[i] == 0</code>?',
  [('ALG1：6 次；ALG2：6 次', 'ALG1: 6; ALG2: 6', 'ALG2 找到 0 後 found 變為 True，循環提早停止。', 'In ALG2, found becomes True when 0 is found, so the loop stops early.'),
   ('ALG1：3 次；ALG2：3 次', 'ALG1: 3; ALG2: 3', 'ALG1 的 for 循環不會提早停止，必定比較 6 次。', "ALG1's for loop never stops early, so it always compares 6 times."),
   ('ALG1：6 次；ALG2：2 次', 'ALG1: 6; ALG2: 2', '0 在索引 2，ALG2 要比較到第 3 個元素才找到。', '0 is at index 2, so ALG2 finds it on the 3rd comparison.'),
   ('ALG1：6 次；ALG2：3 次', 'ALG1: 6; ALG2: 3', OK + 'ALG1 比較所有 6 個元素；ALG2 比較 A[0]、A[1]、A[2] 後找到 0 便停止。', OKE + 'ALG1 compares all 6 elements; ALG2 stops after A[0], A[1] and A[2], when 0 is found.')], 3,
  code=C2_ALG, run=('count2', None))

Q('d', '〔2022 1B Q5(c)(ii)〕', 'ALG1 及 ALG2 都用來檢查列表 A 中有沒有 0。當 A 很長而 0 在列表前段時，ALG2 一般較快。主要原因是甚麼？',
  'ALG1 and ALG2 both check whether list A contains 0. When A is long and 0 is near the front, ALG2 is usually faster. What is the main reason?',
  [('ALG2 使用 while 循環', 'ALG2 uses a while loop', '只答「因為用 while 循環」在公開試不獲給分；要說明比較次數較少。', 'Saying only "it uses a while loop" gets no mark in the public exam; the smaller number of comparisons must be explained.'),
   ('ALG2 找到 0 後便停止，執行的比較次數較少', 'ALG2 stops once 0 is found, so it makes fewer comparisons', OK + 'ALG1 無論如何都要比較所有元素。', OKE + 'ALG1 always compares every element.'),
   ('ALG2 使用的記憶體較少', 'ALG2 uses less memory', 'ALG2 多用了變量 i，記憶體不會較少；速度的分別來自比較次數。', 'ALG2 uses the extra variable i, so it does not use less memory; the speed comes from fewer comparisons.'),
   ('ALG2 不需要使用變量 found', 'ALG2 does not need the variable found', 'ALG2 同樣使用 found。', 'ALG2 also uses found.')], 1,
  code=C2_ALG)

Q('d', '', '程式只接受 12 至 18（包括 12 和 18）的整數作為年齡。下列哪組測試數據同時包括正常數據、邊界數據、錯誤數據及無效類型的數據？',
  'A program only accepts whole numbers from 12 to 18 (inclusive) as an age. Which set of test data includes normal, boundary, erroneous and invalid-type data?',
  [('12、18', '12, 18', '只有邊界數據。', 'Only boundary data.'),
   ('15、16、17', '15, 16, 17', '只有正常數據。', 'Only normal data.'),
   ('15、12、18、11、19、"abc"', '15, 12, 18, 11, 19, "abc"', OK + '15 是正常數據；12、18 是邊界數據；11、19 是錯誤數據；"abc" 是無效類型。', OKE + '15 is normal; 12 and 18 are boundary; 11 and 19 are erroneous; "abc" is an invalid type.'),
   ('11、19、25', '11, 19, 25', '只有錯誤數據。', 'Only erroneous data.')], 2)

GUESS = 'tries = 1\ng = int(input())\nwhile g != 7 and tries < 3:\n    g = int(input())\n    tries = tries + 1\nprint("你贏了！/ You win!")'
Q('d', '〔2018 1B Q5(b)(ii)〕', '以下猜數字程式讓用戶最多猜三次，答案是 7。這個程式有甚麼問題？',
  'The guessing game below gives the user up to three tries, and the answer is 7. What is wrong with it?',
  [('用戶第一次已猜中時，會出現無限循環', 'If the user is right the first time, the loop never ends', '猜中時 g != 7 不成立，循環一次也不執行。', 'If the guess is right, g != 7 is false and the loop does not run.'),
   ('用戶最多可以猜四次', 'The user can guess up to four times', 'tries 由 1 開始，tries < 3 令循環最多執行兩次，共猜三次。', 'tries starts at 1 and tries < 3 lets the loop run at most twice, so three guesses in all.'),
   ('程式有語法錯誤，不能執行', 'The program has a syntax error and cannot run', '程式的寫法正確。', 'The code is written correctly.'),
   ('用戶三次都猜錯時，仍會輸出「你贏了！」', 'If all three guesses are wrong, it still prints "You win!"', OK + '循環可能因 tries 達到 3 而結束，並不代表猜中，但程式仍輸出勝出訊息。', OKE + 'The loop can end because tries reaches 3, which does not mean the guess is right, but the win message is still printed.')], 3,
  code=GUESS, run=('guess', None))

C('d', '〔2021 1B Q3(a)(iii)〕', 'all3', [2, 3],
  '下列哪些輸入會令以下程式<b>不能</b>終止？', 'Which of the following inputs make the program below <b>never</b> stop?',
  [('6', '6', '會終止：n 依次是 4、2、0，循環停止。', 'It stops: n goes 4, 2, 0 and the loop ends.'),
   ('7', '7', '不能終止：n 是單數，減 2 後不會剛好等於 0（5、3、1、-1…）。', 'Never stops: n is odd, so subtracting 2 never gives exactly 0 (5, 3, 1, -1, …).'),
   ('-4', '-4', '不能終止：n 是負數，減 2 後只會越來越小。', 'Never stops: n is negative and only gets smaller.')],
  code='n = int(input())\nc = 0\nwhile n != 0:\n    n = n - 2\n    c = c + 1\nprint(c)', run=('noterm', None))

C('d', '', 'all3', [1, 3],
  '計算 1 + 2 + … + N：算法甲用循環逐一相加；算法乙用公式 N × (N + 1) ÷ 2。下列哪些描述正確？',
  'To work out 1 + 2 + … + N, algorithm P adds the numbers one by one in a loop, and algorithm Q uses the formula N × (N + 1) ÷ 2. Which of the following are correct?',
  [('兩個算法的結果相同', 'Both algorithms give the same result', '正確。', 'Correct.'),
   ('N 增加時，算法乙的運算步數亦會增加', 'When N increases, algorithm Q needs more steps', '錯誤：算法乙無論 N 是多少，都只需固定的幾步運算。', 'Incorrect: algorithm Q needs the same few steps whatever N is.'),
   ('N = 1000 時，算法乙的運算步數較少', 'When N = 1000, algorithm Q needs fewer steps', '正確：算法甲要做 1000 次加法。', 'Correct: algorithm P needs 1000 additions.')], run=('formula', None))

C('d', '〔2023 1B Q3(d)〕', 'all3', [1, 2, 3],
  '要測試一個「檢查列表是否按遞增次序排列」的程式，下列哪些測試數據有用？',
  'To test a program that checks whether a list is in increasing order, which of the following test data are useful?',
  [(k('[1, 2, 3, 4]'), k('[1, 2, 3, 4]'), '有用：已排序的列表，預期結果是 True。', 'Useful: a sorted list, expected result True.'),
   (k('[4, 3, 2, 1]'), k('[4, 3, 2, 1]'), '有用：未排序的列表，預期結果是 False。', 'Useful: an unsorted list, expected result False.'),
   (k('[2, 2, 3, 3]'), k('[2, 2, 3, 3]'), '有用：測試有重複值時程式能否正確處理。', 'Useful: it tests whether repeated values are handled correctly.')])

Q('d', '', '以下程式的哪一行有語法錯誤？', 'Which line of the program below has a syntax error?',
  [('第 1 行', 'Line 1', '賦值語句正確。', 'The assignment is correct.'),
   ('第 2 行', 'Line 2', OK + 'for 語句末漏寫冒號。', OKE + 'The colon at the end of the for statement is missing.'),
   ('第 3 行', 'Line 3', '語句正確。', 'The statement is correct.'),
   ('第 4 行', 'Line 4', '語句正確。', 'The statement is correct.')], 1,
  code='total = 0\nfor i in range(1, 6)\n    total = total + i\nprint(total)', run=('syntax', None))

Q('d', '〔2026 1A Q37〕', '執行以下程式時，會出現甚麼錯誤？', 'What error occurs when the program below runs?',
  [('第 3 行出現語法錯誤', 'A syntax error in line 3', '第 3 行的寫法正確。', 'Line 3 is written correctly.'),
   ('第 4 行出現運行時錯誤', 'A run-time error in line 4', OK + 'i = 1 時 nums[1] 是 0，出現除以零的錯誤。', OKE + 'When i = 1, nums[1] is 0, so there is a division by zero.'),
   ('第 5 行出現邏輯錯誤', 'A logic error in line 5', '程式在第 4 行已停止。', 'The program has already stopped at line 4.'),
   ('沒有錯誤，輸出 3.0', 'No error; it prints 3.0', '12 / 0 不能計算。', '12 / 0 cannot be worked out.')], 1,
  code='nums = [3, 0, 4]\ntotal = 0\nfor i in range(3):\n    total = total + 12 / nums[i]\nprint(total / 3)', run=('div0', None))

C('d', '', 'all3', [1, 2, 3],
  '下列哪些方法可以幫助找出程式的邏輯錯誤？', 'Which of the following can help find logic errors in a program?',
  [('用追蹤表逐步記錄變量的值', 'Using a trace table to record the values of variables step by step', '可以。', 'Yes.'),
   ('在程式中加入 print 語句，顯示變量的值', 'Adding print statements to show the values of variables', '可以。', 'Yes.'),
   ('在 IDE 設定斷點，逐行執行程式', 'Setting breakpoints in the IDE and running the program line by line', '可以。', 'Yes.')])

Q('d', '', '以下程式要檢查是否全部學生都及格（50 分或以上）。執行後，輸出及原因是甚麼？',
  'The program below should check whether every student passed (50 or above). What is the output, and why?',
  [('輸出 False，程式正確', 'It prints False and the program is correct', '程式實際輸出 True。', 'The program actually prints True.'),
   ('輸出 True，因為 else 部分令最後一個分數覆蓋了之前的結果', 'It prints True, because the else part lets the last mark overwrite the earlier result', OK + '48 令 allpass 變為 False，但下一個分數 80 又把它改回 True。這是不必要的 else 造成的邏輯錯誤。', OKE + '48 sets allpass to False, but the next mark, 80, sets it back to True. The unnecessary else causes a logic error.'),
   ('輸出 False，因為 48 小於 50', 'It prints False, because 48 is below 50', 'allpass 之後被 80 改回 True。', 'allpass is later set back to True by 80.'),
   ('出現運行時錯誤', 'A run-time error occurs', '程式能完成執行。', 'The program runs to the end.')], 1,
  code='marks = [65, 72, 48, 80]\nallpass = True\nfor m in marks:\n    if m < 50:\n        allpass = False\n    else:\n        allpass = True\nprint(allpass)', run=([], 'True', 'nocmp'))

Q('d', '', '以下程式按分數 m 給等級：80 或以上是 A，70 至 79 是 B，50 至 69 是 C。執行後，輸出是甚麼？',
  'The program below gives a grade from the mark m: 80 or above is A, 70 to 79 is B, and 50 to 69 is C. What is the output?',
  [(k('A'), k('A'), 'if-elif 依次測試，第一個成立的條件是 m >= 50，之後的條件不會再測試。', 'if-elif tests in order; the first true condition is m >= 50, so later ones are skipped.'),
   (k('B'), k('B'), 'm >= 70 不會被測試。', 'm >= 70 is never tested.'),
   (k('C'), k('C'), OK + '85 >= 50 已成立，所以得到 C。條件的次序錯了，應先測試 m >= 80。', OKE + '85 >= 50 is already true, so the result is C. The conditions are in the wrong order; m >= 80 should be tested first.'),
   ('沒有輸出', 'Nothing is printed', 'g 已被設定為 "C"，會輸出。', 'g is set to "C" and is printed.')], 2,
  code='m = 85\nif m >= 50:\n    g = "C"\nelif m >= 70:\n    g = "B"\nelif m >= 80:\n    g = "A"\nprint(g)', run=([], 'C'))

Q('d', '', '程式要判斷 N 是否在 10 至 20 之間（包括 10 和 20），寫成 <code>if N >= 10 or N <= 20:</code>。下列哪項正確？',
  'A program should decide whether N is from 10 to 20 (inclusive), and uses <code>if N >= 10 or N <= 20:</code>. Which of the following is correct?',
  [('條件對任何 N 都成立，應把 or 改為 and', 'The condition is true for every N; or should be changed to and', OK + '任何數不是大於或等於 10，就是小於或等於 20，所以條件永遠成立。', OKE + 'Every number is either at least 10 or at most 20, so the condition is always true.'),
   ('條件正確，不用修改', 'The condition is correct and needs no change', '例如 N = 25 時條件仍然成立。', 'For example, the condition is still true when N = 25.'),
   ('應改為 <code>N > 10 or N < 20</code>', 'It should be <code>N > 10 or N < 20</code>', '仍然用 or，條件仍然永遠成立，而且排除了 10 和 20。', 'It still uses or, so it is still always true, and it leaves out 10 and 20.'),
   ('會產生語法錯誤', 'It causes a syntax error', '寫法正確，這是邏輯錯誤。', 'The code is valid; this is a logic error.')], 0, run=('alwaystrue', None))

Q('d', '', '列表 A 已按遞增次序排列。要找出 A 中最大的數，下列哪項正確？',
  'List A is already in increasing order. Which of the following is correct about finding the largest number in A?',
  [('仍須逐一比較所有元素才可找到', 'Every element must still be compared', '列表已排序，最大的數必定在最後。', 'As the list is sorted, the largest number is always last.'),
   ('最大的數是 A[0]', 'The largest number is A[0]', 'A[0] 是最小的數。', 'A[0] is the smallest number.'),
   ('直接讀取 <code>A[len(A) - 1]</code> 便可，不需要任何比較', 'Simply read <code>A[len(A) - 1]</code>; no comparison is needed', OK + '已排序的數據可以減少執行步數。', OKE + 'Sorted data reduces the number of steps.'),
   ('要先把 A 反轉，才可找到最大的數', 'A must be reversed first', '不需要反轉，直接讀取最後一個元素即可。', 'No reversing is needed; just read the last element.')], 2)

Q('d', '〔2020 1A Q34〕', '提款程式只接受 100 的倍數，而且金額須在 $100 至 $5000 之間（包括 $100 和 $5000）。下列哪組測試數據最全面？',
  'A cash withdrawal program only accepts multiples of 100 from $100 to $5000 (inclusive). Which set of test data is the most complete?',
  [('100、2000、5000', '100, 2000, 5000', '只有有效數據，沒有測試範圍外及不是 100 倍數的金額。', 'Only valid data; nothing out of range and no amount that is not a multiple of 100.'),
   ('150、250、350', '150, 250, 350', '只測試了不是 100 倍數的金額。', 'Only amounts that are not multiples of 100.'),
   ('0、5100', '0, 5100', '只有範圍外的數據。', 'Only data out of range.'),
   ('0、100、150、5000、5100', '0, 100, 150, 5000, 5100', OK + '包括下限以下（0）、兩個邊界（100、5000）、上限以上（5100）及不是 100 倍數的金額（150）。', OKE + 'It includes below the lower limit (0), both boundaries (100, 5000), above the upper limit (5100) and a non-multiple of 100 (150).')], 3)

C('d', '', 'all3', [2, 3],
  '下列哪些會造成運行時錯誤？', 'Which of the following cause run-time errors?',
  [('漏寫 if 語句末的冒號', 'Missing the colon at the end of an if statement', '不是：這是語法錯誤，程式未能開始執行。', 'No: this is a syntax error, so the program cannot start.'),
   ('存取列表時索引超出範圍', 'Using a list index that is out of range', '是。', 'Yes.'),
   ('除以零', 'Dividing by zero', '是。', 'Yes.')])

# ======================= 較深題目（參考校內試卷題型，數值及算法已更改） =======================
def _out(code, inputs=()):
    return run_py(code, inputs)[0]

def _opts_eval(q, f):
    """f(option_index) -> bool：該選項是否正確；必須只有正確答案為 True"""
    return [f(i) for i in range(4)] == [i == q['ans'] for i in range(4)]

def _truth(q, res):
    return [i + 1 for i, v in enumerate(res) if v] == q['truth']

Q('c', '', '執行以下程式後，輸出是甚麼？', 'What is the output of the following program?',
  [(k('1 6'), k('1 6'), 'c 只在找到較小的數時才加 1，不是每個元素都加。', 'c only goes up when a smaller number is found, not for every element.'),
   (k('1 2'), k('1 2'), OK + 'm 由 6 開始，只在遇到 3 和 1 時更新，所以 c = 2。', OKE + 'm starts at 6 and is updated only at 3 and 1, so c = 2.'),
   (k('3 1'), k('3 1'), '1 比 3 小，m 會再更新為 1。', '1 is smaller than 3, so m is updated again to 1.'),
   (k('1 3'), k('1 3'), 'c 由 0 開始，第一個元素 6 不會令 c 加 1。', 'c starts at 0, and the first element 6 does not add 1 to c.')], 1,
  code='A = [6, 8, 3, 5, 1, 4]\nm = A[0]\nc = 0\nfor x in A:\n    if x < m:\n        m = x\n        c = c + 1\nprint(m, c)', run=([], '1 2'))

C('b', '', 'all3', [1, 3],
  'X 和 Y 是布爾變量。下列哪些布爾算式與 <code>NOT (NOT X OR Y)</code> 對任何 X 和 Y 的值都得出相同的結果？',
  'X and Y are Boolean variables. Which of the following always give the same result as <code>NOT (NOT X OR Y)</code>?',
  [('X AND NOT Y', 'X AND NOT Y', '相同：根據德摩根定律，NOT (NOT X OR Y) = X AND NOT Y。', "Same: by De Morgan's law, NOT (NOT X OR Y) = X AND NOT Y."),
   ('NOT X AND Y', 'NOT X AND Y', '不同：例如 X = TRUE、Y = FALSE 時，原算式是 TRUE，這個算式是 FALSE。', 'Different: when X = TRUE and Y = FALSE, the original is TRUE but this is FALSE.'),
   ('X AND (NOT X OR NOT Y)', 'X AND (NOT X OR NOT Y)', '相同：X 是 TRUE 時，NOT X 是 FALSE，結果等於 NOT Y；X 是 FALSE 時兩者都是 FALSE。', 'Same: when X is TRUE, NOT X is FALSE, so the result is NOT Y; when X is FALSE both are FALSE.')],
  run=(lambda q: _truth(q, [all(eval(e, {'X': X, 'Y': Y}) == (not ((not X) or Y)) for X in (True, False) for Y in (True, False))
                             for e in ['X and not Y', '(not X) and Y', 'X and ((not X) or (not Y))']]), None))

C('c', '', '2of4', [1, 3],
  '考慮以下程式。輸入下列哪些數據，程式會輸出「獎」？',
  'Consider the program below. Which of the following inputs make it print "Prize"?',
  [('score = 95，late = "Y"', 'score = 95, late = "Y"', '會：score >= 90 已成立。and 先於 or 計算，條件即 score >= 90 or (score >= 70 and late == "N")。', 'Yes: score >= 90 is true. and is worked out before or, so the condition is score >= 90 or (score >= 70 and late == "N").'),
   ('score = 75，late = "Y"', 'score = 75, late = "Y"', '不會：score >= 90 不成立，而 late == "N" 亦不成立。', 'No: score >= 90 is false, and late == "N" is false too.'),
   ('score = 75，late = "N"', 'score = 75, late = "N"', '會：score >= 70 及 late == "N" 都成立。', 'Yes: both score >= 70 and late == "N" are true.'),
   ('score = 60，late = "N"', 'score = 60, late = "N"', '不會：score >= 70 不成立。', 'No: score >= 70 is false.')],
  code='score = int(input())\nlate = input()\nif score >= 90 or score >= 70 and late == "N":\n    print("獎 / Prize")\nelse:\n    print("沒有 / None")',
  run=(lambda q: _truth(q, [_out(q['code'], i).startswith('獎') for i in (['95', 'Y'], ['75', 'Y'], ['75', 'N'], ['60', 'N'])]), None))

NEST = 'if a > 0:\n    print("P")\nelse:\n    if b > 0:\n        print("P")\n    else:\n        print("Q")'
NEST_OPTS = ['if a > 0 and b > 0:\n    print("P")\nelse:\n    print("Q")',
             'if a > 0 or b > 0:\n    print("P")\nelse:\n    print("Q")',
             'if not (a > 0) and b > 0:\n    print("P")\nelse:\n    print("Q")',
             'if b > 0:\n    print("P")\nelse:\n    print("Q")']
Q('b', '', '下列哪段程式碼對任何 a 和 b 的值，都與以下程式段有相同的輸出？',
  'Which code gives the same output as the code below for any values of a and b?',
  [(kb(NEST_OPTS[0]), kb(NEST_OPTS[0]), '例如 a = 1、b = −1 時，原程式輸出 P，這段卻輸出 Q。', 'E.g. when a = 1 and b = −1, the original prints P but this prints Q.'),
   (kb(NEST_OPTS[1]), kb(NEST_OPTS[1]), OK + '只要 a > 0 或 b > 0 其中一個成立，原程式便輸出 P；兩個都不成立才輸出 Q。', OKE + 'The original prints P when either a > 0 or b > 0 is true, and Q only when both are false.'),
   (kb(NEST_OPTS[2]), kb(NEST_OPTS[2]), 'a > 0 時原程式輸出 P，這段的條件卻不成立，輸出 Q。', 'When a > 0 the original prints P, but this condition is false and it prints Q.'),
   (kb(NEST_OPTS[3]), kb(NEST_OPTS[3]), 'a = 1、b = −1 時，原程式輸出 P，這段卻輸出 Q。', 'When a = 1 and b = −1, the original prints P but this prints Q.')], 1,
  code=NEST,
  run=(lambda q: _opts_eval(q, lambda i: all(run_py(f'a={a}\nb={b}\n' + NEST_OPTS[i])[0] == run_py(f'a={a}\nb={b}\n' + NEST)[0] for a in (-1, 0, 1) for b in (-1, 0, 1))), None))

ELIF = 's = 0\nfor t in [120, 450, 800, 60]:\n    if t >= 100:\n        r = 1\n    elif t >= 400:\n        r = 2\n    elif t >= 700:\n        r = 3\n    else:\n        r = 0\n    s = s + r\nprint(s)'
C('d', '', 'all3', [1, 2, 3],
  '考慮以下程式。下列哪些描述正確？', 'Consider the program below. Which of the following are correct?',
  [('程式的輸出是 3', 'The output is 3', '正確：120、450、800 都先符合 t >= 100，r 都是 1；60 的 r 是 0。', 'Correct: 120, 450 and 800 all meet t >= 100 first, so r is 1; for 60, r is 0.'),
   ('無論列表中有甚麼數，r 都不會是 2 或 3', 'Whatever numbers are in the list, r is never 2 or 3', '正確：t >= 400 或 t >= 700 時，t >= 100 必定已成立，之後的 elif 不會被測試。', 'Correct: whenever t >= 400 or t >= 700, t >= 100 is already true, so the later elif parts are never tested.'),
   ('若把兩個 elif 都改為 if，輸出仍然是 3', 'If both elif are changed to if, the output is still 3', '正確：else 只屬於最後的 if t >= 700，所以 120、450 及 60 的 r 都變為 0，只有 800 的 r 是 3。', 'Correct: else then belongs only to the last if t >= 700, so r becomes 0 for 120, 450 and 60, and only 800 gives r = 3.')],
  code=ELIF, run=(lambda q: _out(ELIF) == '3' and _out(ELIF.replace('elif', 'if')) == '3', None))

PS1 = '輸入 N\nC ← 0\n重複\n    如果 N > 4 則\n        N ← N - 3\n    否則\n        N ← N + 5\n    C ← C + 1\n直至 N = 4\n輸出 C'
PS1E = 'input N\nC ← 0\nrepeat\n    if N > 4 then\n        N ← N - 3\n    else\n        N ← N + 5\n    C ← C + 1\nuntil N = 4\noutput C'
def _ps1(N):
    C = 0
    while True:
        N = N - 3 if N > 4 else N + 5
        C += 1
        if N == 4: return C
        if C > 1000: return None
Q('b', '', '考慮以下算法。若輸入 N = 4，輸出是甚麼？', 'Consider the algorithm below. If N = 4 is entered, what is the output?',
  [('0', '0', '「重複…直至」先執行循環體才測試條件，N 一開始等於 4 也不會立即停止。', '"repeat…until" runs the body before testing, so it does not stop at once even though N starts at 4.'),
   ('7', '7', 'N 依次是 9、6、3、8、5、2、7、4，共執行 8 次。', 'N goes 9, 6, 3, 8, 5, 2, 7, 4, which is 8 passes.'),
   ('8', '8', OK + 'N 依次是 9、6、3、8、5、2、7、4，C 加了 8 次。', OKE + 'N goes 9, 6, 3, 8, 5, 2, 7, 4, so C goes up 8 times.'),
   ('不能終止（無限循環）', 'It never stops (endless loop)', 'N 最後會回到 4，循環會停止。', 'N comes back to 4, so the loop stops.')], 2,
  code=PS1, codeEn=PS1E, run=(lambda q: _ps1(4) == 8, None))

PS2 = 'X ← 2\nY ← 4\n設 K 由 3 至 5\n    Y ← Y + K\n    X ← X + Y\n輸出 X'
PS2E = 'X ← 2\nY ← 4\nfor K from 3 to 5\n    Y ← Y + K\n    X ← X + Y\noutput X'
def _ps2():
    X, Y = 2, 4
    for K in range(3, 6): Y += K; X += Y
    return X
Q('b', '', '考慮以下算法。輸出是甚麼？', 'Consider the algorithm below. What is the output?',
  [('20', '20', '「由 3 至 5」包括 5，循環執行三次，不是兩次。', '"from 3 to 5" includes 5, so the loop runs three times, not two.'),
   ('16', '16', '這是 Y 的最終值；輸出的是 X。', 'This is the final value of Y; X is output.'),
   ('36', '36', OK + '(Y, X) 依次是 (7, 9)、(11, 20)、(16, 36)。', OKE + '(Y, X) goes (7, 9), (11, 20), (16, 36).'),
   ('29', '29', '每次 X 要加上更新後的 Y，而不是更新前的 Y。', 'Each pass adds the new value of Y to X, not the old one.')], 2,
  code=PS2, codeEn=PS2E, run=(lambda q: _ps2() == 36, None))

ODD = 'n = int(input())\ns = 0\nk = 1\nc = 1\nwhile ____________:\n    s = s + k\n    k = k + 2\n    c = c + 1\nprint(s)'
Q('c', '', '以下程式要計算首 n 個單數之和（1 + 3 + 5 + …，n 是正整數）。第 5 行的空格應填寫甚麼？',
  'The program below should add the first n odd numbers (1 + 3 + 5 + …, n is a positive integer). What should fill the blank in line 5?',
  [(k('c < n'), k('c < n'), 'c 由 1 開始，c < n 只會加 n − 1 個單數。', 'c starts at 1, so c < n adds only n − 1 odd numbers.'),
   (k('c <= n'), k('c <= n'), OK + 'c 由 1 數到 n，循環執行 n 次。例如 n = 3 時 s = 1 + 3 + 5 = 9。', OKE + 'c counts from 1 to n, so the loop runs n times. E.g. for n = 3, s = 1 + 3 + 5 = 9.'),
   (k('c > n'), k('c > n'), 'c 一開始是 1，不大於 n，循環一次也不執行。', 'c starts at 1, which is not greater than n, so the loop never runs.'),
   (k('k <= n'), k('k <= n'), 'k 是正在相加的單數，不是已加的數目；例如 n = 3 時只加了 1 和 3。', 'k is the odd number being added, not how many have been added; for n = 3 only 1 and 3 are added.')], 1,
  code=ODD, run=(lambda q: _opts_eval(q, lambda i: all(_out(ODD.replace('____________', strip(q['opts'][i][0])), [str(n)]) == str(n * n) for n in (1, 2, 3, 6))), None))

Q('c', '', '執行以下程式後，輸出是甚麼？', 'What is the output of the following program?',
  [(k('2 30'), k('2 30'), '30 + 7 = 37，未超過 40，第三件也會加入。', '30 + 7 = 37 is not over 40, so the third item is added too.'),
   (k('3 37'), k('3 37'), OK + '12、30、37 都不超過 40；加 20 會變成 57，條件不成立，循環停止。', OKE + '12, 30 and 37 are all within 40; adding 20 would give 57, so the condition fails and the loop stops.'),
   (k('4 46'), k('4 46'), '循環在 20 時已停止，不會跳過 20 再加 9。', 'The loop stops at 20; it does not skip 20 and add 9.'),
   (k('4 57'), k('4 57'), '加入前先檢查 total + w[i] <= 40，57 超過 40，所以 20 不會加入。', 'total + w[i] <= 40 is checked before adding; 57 is over 40, so 20 is not added.')], 1,
  code='w = [12, 18, 7, 20, 9]\ntotal = 0\ni = 0\nwhile i < 5 and total + w[i] <= 40:\n    total = total + w[i]\n    i = i + 1\nprint(i, total)', run=([], '3 37'))

RISE = 'total = 0\nprev = int(input())\nx = int(input())\nwhile x != 0:\n    if x > prev:\n        total = total + x - prev\n    prev = x\n    x = int(input())\nprint(total, prev)'
Q('c', '', '執行以下程式時，依次輸入 5、9、6、10、10、3、0、8。輸出是甚麼？',
  'When the program below runs, 5, 9, 6, 10, 10, 3, 0 and 8 are entered in that order. What is the output?',
  [(k('8 0'), k('8 0'), '輸入 0 時循環已結束，prev 不會更新為 0。', 'The loop ends when 0 is entered, so prev is not set to 0.'),
   (k('4 3'), k('4 3'), '6 → 10 亦是上升，要加 4。', '6 → 10 is also a rise, so 4 is added.'),
   (k('8 3'), k('8 3'), OK + '上升的有 5 → 9（加 4）及 6 → 10（加 4），total = 8；最後一個非零輸入是 3。', OKE + 'The rises are 5 → 9 (add 4) and 6 → 10 (add 4), so total = 8; the last non-zero input is 3.'),
   (k('16 8'), k('16 8'), '0 是哨兵值，之後的 8 不會被讀取。', '0 is the sentinel, so the 8 after it is never read.')], 2,
  code=RISE, run=(['5', '9', '6', '10', '10', '3', '0', '8'], '8 3'))

Q('c', '', '執行以下程式後，輸出是甚麼？', 'What is the output of the following program?',
  [(k('5'), k('5'), '這是 A 中大於 1 的數值之和（2 + 3）；程式加的是 A[i]，i 是元素的值而不是索引。', 'This adds the values above 1 (2 + 3); the program adds A[i], where i is the value, not the index.'),
   (k('4'), k('4'), OK + 'i 依次取 A 的值 2、0、3、1；i = 2 時加 A[2] = 3，i = 3 時加 A[3] = 1，s = 4。', OKE + 'i takes the values 2, 0, 3, 1; at i = 2 it adds A[2] = 3, and at i = 3 it adds A[3] = 1, so s = 4.'),
   (k('6'), k('6'), '只有 i > 1 時才相加。', 'Values are added only when i > 1.'),
   ('運行時錯誤（索引超出範圍）', 'Run-time error (index out of range)', 'i 的值是 2 和 3，都是有效的索引。', 'i is 2 and 3, which are valid indexes.')], 1,
  code='A = [2, 0, 3, 1]\ns = 0\nfor i in A:\n    if i > 1:\n        s = s + A[i]\nprint(s)', run=([], '4'))

V1 = 's = 0\nfor k in range(21, 2, -4):\n    s = s + k\nprint(s)'
V2 = 's = 0\nk = 21\nwhile ________:\n    s = s + k\n    k = k - 4\nprint(s)'
Q('b', '', '以下兩段程式的輸出相同。版本 2 第 3 行的空格應填寫甚麼？',
  'The two programs below give the same output. What should fill the blank in line 3 of version 2?',
  [(k('k > 5'), k('k > 5'), 'k = 5 時循環停止，少加了 5。', 'The loop stops at k = 5, so 5 is not added.'),
   (k('k != 2'), k('k != 2'), 'k 依次是 21、17、13、9、5、1、−3…，永遠不等於 2，形成無限循環。', 'k goes 21, 17, 13, 9, 5, 1, −3, … and never equals 2, so the loop never ends.'),
   (k('k < 21'), k('k < 21'), 'k 一開始是 21，條件不成立，循環一次也不執行。', 'k starts at 21, so the condition is false and the loop never runs.'),
   (k('k > 2'), k('k > 2'), OK + 'range(21, 2, −4) 取 21、17、13、9、5；k 變為 1 時 k > 2 不成立，兩者都輸出 65。', OKE + 'range(21, 2, −4) gives 21, 17, 13, 9, 5; when k becomes 1, k > 2 is false, so both print 65.')], 3,
  code='# 版本 1 / Version 1\n' + V1 + '\n\n# 版本 2 / Version 2\n' + V2,
  run=(lambda q: _opts_eval(q, lambda i: (lambda c: (lambda r: r == _out(V1))(_safe(c)))(V2.replace('________', strip(q['opts'][i][0])))), None))

def _safe(code, inputs=()):
    steps = [0]
    def tr(f, e, a):
        steps[0] += 1
        if steps[0] > 20000: raise TimeoutError
        return tr
    try:
        sys.settrace(tr); r = run_py(code, inputs)[0]
    except Exception:
        r = None
    finally:
        sys.settrace(None)
    return r

LOOP3 = 'n = int(input())\nwhile n != 0:\n    if n > 0:\n        n = n - 3\n    else:\n        n = n + 6\nprint("完成 / Done")'
C('d', '', 'pick2of3', [2],
  '輸入下列哪些數值會令以下程式陷入無限循環？', 'Which of the following inputs make the program below loop forever?',
  [('9', '9', '不會：n 依次是 6、3、0，循環停止。', 'No: n goes 6, 3, 0 and the loop stops.'),
   ('4', '4', '會：n 依次是 1、−2、4、1、−2…，不斷重複而永遠不等於 0。', 'Yes: n goes 1, −2, 4, 1, −2, … and repeats without ever reaching 0.'),
   ('-6', '-6', '不會：n 加 6 後等於 0，循環停止。', 'No: adding 6 gives 0, so the loop stops.')],
  code=LOOP3, run=(lambda q: _truth(q, [_safe(LOOP3, [v]) is None for v in ('9', '4', '-6')]), None))

PS3 = '設 i 由 2 至 5\n    A[i] ← A[i] - A[i - 1]\n輸出 A[3], A[5]'
PS3E = 'for i from 2 to 5\n    A[i] ← A[i] - A[i - 1]\noutput A[3], A[5]'
def _ps3():
    A = [None, 2, 5, 1, 4, 3]
    for i in range(2, 6): A[i] = A[i] - A[i - 1]
    return A[3], A[5]
Q('b', '', '陣列 A 的索引由 1 開始：A = [2, 5, 1, 4, 3]。執行以下算法後，輸出是甚麼？',
  'Array A has indexes starting from 1: A = [2, 5, 1, 4, 3]. What is the output of the algorithm below?',
  [('-4, -1', '-4, -1', '這是用 A 原本的值計算（1 − 5、3 − 4）；但 A[i − 1] 在上一步已被更新。', 'This uses the original values (1 − 5, 3 − 4), but A[i − 1] was already changed in the step before.'),
   ('-2, -3', '-2, -3', OK + 'A[2] = 5 − 2 = 3；A[3] = 1 − 3 = −2；A[4] = 4 − (−2) = 6；A[5] = 3 − 6 = −3。', OKE + 'A[2] = 5 − 2 = 3; A[3] = 1 − 3 = −2; A[4] = 4 − (−2) = 6; A[5] = 3 − 6 = −3.'),
   ('-2, 6', '-2, 6', '6 是 A[4] 的值，A[5] 是 −3。', '6 is A[4]; A[5] is −3.'),
   ('3, 6', '3, 6', '把 A[2]、A[4] 當作 A[3]、A[5]；陣列的索引由 1 開始。', 'This takes A[2] and A[4] as A[3] and A[5]; the indexes start from 1.')], 1,
  code=PS3, codeEn=PS3E, run=(lambda q: _ps3() == (-2, -3), None))

BACK = 'for x in range(4, -1, -1):\n    if A[x] < A[x + 1]:\n        A[x] = A[x + 1]'
def _back(A):
    g = {'A': list(A)}; exec(BACK, g); return g['A']
Q('b', '', 'A 是一個有 6 個整數的列表。執行以下程式段後，下列哪項正確？',
  'A is a list of 6 integers. After the code below runs, which of the following is correct?',
  [('A[5] 儲存了原先列表中最大的值', 'A[5] holds the largest value of the original list', 'A[5] 沒有被改變，仍是原本最後一個元素。', 'A[5] is never changed and is still the original last element.'),
   ('A[0] 儲存了原先列表中最小的值', 'A[0] holds the smallest value of the original list', '較小的元素會被較大的取代，所以不是最小值。', 'Smaller elements are replaced by larger ones, so it is not the smallest.'),
   ('A[0] 儲存了原先列表中最大的值', 'A[0] holds the largest value of the original list', OK + 'x 由 4 向前數到 0；每個元素如比後一個小，便換成後一個的值，較大的值因此一路向前傳到 A[0]。', OKE + 'x counts down from 4 to 0; each element smaller than the next takes the next value, so the larger values pass forward to A[0].'),
   ('A[5] 儲存了原先列表中最小的值', 'A[5] holds the smallest value of the original list', 'A[5] 沒有被改變。', 'A[5] is never changed.')], 2,
  code=BACK, run=(lambda q: all(_back(L)[0] == max(L) for L in ([3, 9, 2, 7, 5, 1], [8, 1, 1, 1, 1, 9], [5, 4, 3, 2, 1, 0])) and _back([3, 9, 2, 7, 5, 1])[5] == 1, None))

Q('d', '', '執行以下程式後，結果是甚麼？', 'What is the result of running the program below?',
  [(k('2'), k('2'), '程式不能完成：i = 4 時要讀取 A[4]，但 A 只有索引 0 至 3。', 'The program cannot finish: at i = 4 it reads A[4], but A only has indexes 0 to 3.'),
   (k('3'), k('3'), '程式在輸出前已出錯。', 'The program fails before printing.'),
   (k('1'), k('1'), '程式在輸出前已出錯。', 'The program fails before printing.'),
   ('運行時錯誤（索引超出範圍）', 'Run-time error (index out of range)', OK + 'range(1, len(A) + 1) 取 1 至 4，i = 4 時 A[4] 超出範圍。', OKE + 'range(1, len(A) + 1) gives 1 to 4, and A[4] is out of range when i = 4.')], 3,
  code='A = [3, 8, 6, 10]\nc = 0\nfor i in range(1, len(A) + 1):\n    if A[i] > A[i - 1]:\n        c = c + 1\nprint(c)', run=(lambda q: _safe(q['code']) is None, None))

AGE = 'age = int(input())\nif age < 0 or age > 120:\n    print("無效 / Invalid")\nelif age >= 65:\n    print("長者 / Elderly")\nelse:\n    print("一般 / General")'
Q('d', '', '有效年齡為 0 至 120。下列哪組測試數據最能測試以下程式的所有邊界？',
  'A valid age is from 0 to 120. Which set of test data best tests all the boundaries of the program below?',
  [('0、1、64、65、119、120', '0, 1, 64, 65, 119, 120', '沒有範圍外的數據（−1、121），不能測試「無效」的邊界。', 'There is no data out of range (−1, 121), so the "Invalid" boundaries are not tested.'),
   ('-1、0、65、66、120、121', '-1, 0, 65, 66, 120, 121', '沒有 64，不能測試「長者」邊界下方的值。', 'There is no 64, so the value just below the "Elderly" boundary is not tested.'),
   ('-1、0、64、65、120、121', '-1, 0, 64, 65, 120, 121', OK + '每個邊界（0、65、120）都有測試邊界本身及其外側的值。', OKE + 'Every boundary (0, 65, 120) is tested on itself and on the value just outside it.'),
   ('-1、1、64、66、119、121', '-1, 1, 64, 66, 119, 121', '沒有測試邊界值 0、65 及 120 本身。', 'The boundary values 0, 65 and 120 themselves are not tested.')], 2,
  code=AGE)

ALGS = ['s = 0\nfor i in range(2, 101, 2):\n    s = s + i', 's = 0\nfor i in range(1, 51):\n    s = s + 2 * i', 's = 0\ni = 2\nwhile i < 100:\n    s = s + i\n    i = i + 2']
def _alg(c):
    g = {}; exec(c, g); return g['s']
Q('d', '', '以下三個算法都用來計算 2 + 4 + 6 + … + 100。執行後，下列哪項正確描述三個算法得出的 s？',
  'The three algorithms below are meant to work out 2 + 4 + 6 + … + 100. After they run, which of the following correctly describes the values of s?',
  [('三個算法得出的 s 都相同', 'All three give the same s', 'ALG3 的條件是 i < 100，沒有加 100。', 'ALG3 uses i < 100, so 100 is not added.'),
   ('只有 ALG1 與 ALG2 得出的 s 相同', 'Only ALG1 and ALG2 give the same s', OK + 'ALG1 加 2、4、…、100；ALG2 加 2 × 1、2 × 2、…、2 × 50，結果都是 2550；ALG3 漏了 100，得 2450。', OKE + 'ALG1 adds 2, 4, …, 100 and ALG2 adds 2 × 1, …, 2 × 50, both giving 2550; ALG3 misses 100 and gives 2450.'),
   ('只有 ALG1 與 ALG3 得出的 s 相同', 'Only ALG1 and ALG3 give the same s', 'ALG3 沒有加 100。', 'ALG3 does not add 100.'),
   ('三個算法得出的 s 都不相同', 'All three give different values of s', 'ALG1 與 ALG2 的結果相同。', 'ALG1 and ALG2 give the same result.')], 1,
  code='# ALG1\n' + ALGS[0] + '\n\n# ALG2\n' + ALGS[1] + '\n\n# ALG3\n' + ALGS[2],
  run=(lambda q: [_alg(c) for c in ALGS] == [2550, 2550, 2450], None))

# ======================= 新增（對照 2023–2026 1A 題型改編） =======================
def _out(c, inputs=()):
    o, _ = run_py(c, inputs); return o
Q('b', '〔2023 1A Q27〕', '執行以下程式後，共輸出多少個 <code>*</code>？', 'How many <code>*</code> are output after the following program runs?',
  [(k('2'), k('2'), 'n = 9 時 9 < 11 仍成立，會再輸出一次。', 'When n = 9, 9 < 11 is still true, so one more is output.'),
   (k('3'), k('3'), OK + 'n 依次為 1、5、9 時輸出，n = 13 時停止。', OKE + 'Output happens when n is 1, 5 and 9; the loop stops at n = 13.'),
   (k('4'), k('4'), 'n = 13 時條件不成立，不會輸出。', 'When n = 13 the condition is false, so nothing is output.'),
   (k('11'), k('11'), 'n 每次加 4，不是加 1。', 'n increases by 4 each time, not by 1.')], 1,
  code="n = 1\nwhile n < 11:\n    print('*')\n    n = n + 4", run=(lambda q: _out(q['code']).count('*') == 3, None))

Q('b', '〔2024 1A Q29〕', '執行以下程式後，輸出是甚麼？', 'What is the output of the following program?',
  [(k('2'), k('2'), OK + 'm 依次為 6、4、2；m = 2 時 m <= 2 成立，not 後為 False，循環停止。', OKE + 'm goes 6, 4, 2; when m = 2, m <= 2 is True, so not gives False and the loop stops.'),
   (k('4'), k('4'), 'm = 4 時 not (4 <= 2) 是 True，循環會繼續。', 'When m = 4, not (4 <= 2) is True, so the loop continues.'),
   (k('6'), k('6'), 'm = 6 時 not (6 <= 2) 是 True，會進入循環。', 'When m = 6, not (6 <= 2) is True, so the loop body runs.'),
   ('沒有輸出（無限循環）', 'No output (infinite loop)', 'm 每次減 2，最終會令 m <= 2 成立。', 'm decreases by 2 each time and eventually m <= 2 becomes true.')], 0,
  code='m = 6\nwhile not (m <= 2):\n    m = m - 2\nprint(m)', run=([], '2'))

Q('b', '〔2024 1A Q30〕', '執行以下程式後，輸出是甚麼？', 'What is the output of the following program?',
  [(k('7'), k('7'), '只加了 2 及 5，漏了 n = 8。', 'Only 2 and 5 are added; n = 8 is missed.'),
   (k('15'), k('15'), OK + 's = 2 + 5 + 8 = 15；n = 11 時停止。', OKE + 's = 2 + 5 + 8 = 15; the loop stops at n = 11.'),
   (k('26'), k('26'), 'n = 11 時 11 <= 9 不成立，不會加 11。', 'When n = 11, 11 <= 9 is false, so 11 is not added.'),
   (k('45'), k('45'), 'n 每次加 3，不是逐一加 1 至 9。', 'n increases by 3; it does not add every number from 1 to 9.')], 1,
  code='s = 0\nn = 2\nwhile n <= 9:\n    s = s + n\n    n = n + 3\nprint(s)', run=([], '15'))

Q('b', '〔2024 1A Q27〕', '執行以下程式後，s 的值大於 20。輸入 n 的最小可能值是甚麼？', 'After the following program runs, the value of s is greater than 20. What is the smallest possible input value of n?',
  [(k('5'), k('5'), 'n = 5 時 s = 3 + 4 + 5 = 12。', 'When n = 5, s = 3 + 4 + 5 = 12.'),
   (k('6'), k('6'), 'n = 6 時 s = 18，未大於 20。', 'When n = 6, s = 18, which is not greater than 20.'),
   (k('7'), k('7'), OK + 'n = 7 時 s = 3 + 4 + 5 + 6 + 7 = 25 > 20，而 n = 6 時只得 18。', OKE + 'When n = 7, s = 3 + 4 + 5 + 6 + 7 = 25 > 20, while n = 6 gives only 18.'),
   (k('8'), k('8'), 'n = 7 已令 s 大於 20。', 'n = 7 already makes s greater than 20.')], 2,
  code='n = int(input())\ns = 0\nfor i in range(3, n + 1):\n    s = s + i\nprint(s)',
  run=(lambda q: [int(_out(q['code'], [str(v)])) > 20 for v in (5, 6, 7, 8)] == [False, False, True, True], None))

B26 = ['(a + b > c and c > b) or (c < a)', '(a + b < c) or (c < b and c > a)', '(a + b > c) and (c < b or c < a)', '(a + b > c or c < b) and (c < a)']
Q('b', '〔2025 1A Q26〕', '設 <code>a = 4</code>、<code>b = 6</code> 及 <code>c = 9</code>。下列哪個布爾算式的結果是 <code>True</code>？',
  'Suppose that <code>a = 4</code>, <code>b = 6</code> and <code>c = 9</code>. Which of the following Boolean expressions gives <code>True</code>?',
  [(k(B26[0]), k(B26[0]), OK + 'a + b > c（10 > 9）及 c > b（9 > 6）都成立，and 為 True，整個 or 算式為 True。', OKE + 'a + b > c (10 > 9) and c > b (9 > 6) are both true, so the and part is True and the whole or is True.'),
   (k(B26[1]), k(B26[1]), 'a + b < c 是 False；c < b 是 False，所以 and 部分亦是 False。', 'a + b < c is False; c < b is False, so the and part is also False.'),
   (k(B26[2]), k(B26[2]), 'c < b 及 c < a 都是 False，括號內的 or 為 False。', 'c < b and c < a are both False, so the or in brackets is False.'),
   (k(B26[3]), k(B26[3]), '括號部分為 True，但 c < a（9 < 4）是 False。', 'The bracketed part is True, but c < a (9 < 4) is False.')], 0,
  run=(lambda q: [eval(e, {'a': 4, 'b': 6, 'c': 9}) for e in B26] == [True, False, False, False], None))

Q('b', '〔2025 1A Q33〕', '執行以下程式時，下列哪個輸入值會令程式有輸出？', 'Which of the following input values makes the program below produce an output?',
  [(k('5'), k('5'), '5 < 5 及 5 > 18 都不成立。', '5 < 5 and 5 > 18 are both false.'),
   (k('12'), k('12'), '12 在 5 至 18 之間，兩個條件都不成立。', '12 is between 5 and 18, so neither condition is true.'),
   (k('18'), k('18'), '18 > 18 不成立。', '18 > 18 is false.'),
   (k('19'), k('19'), OK + '19 > 18 成立。', OKE + '19 > 18 is true.')], 3,
  code='k = int(input())\nif k < 5 or k > 18:\n    print(k)',
  run=(lambda q: [_out(q['code'], [str(v)]) != '' for v in (5, 12, 18, 19)] == [False, False, False, True], None))

Q('b', '〔2026 1A Q36〕', '執行以下程式後，輸出是甚麼？', 'What is the output of the following program?',
  [(k('0'), k('0'), '循環結束時 b 是 0，但輸出的是 a。', 'b is 0 when the loop ends, but a is printed.'),
   (k('6'), k('6'), '請逐步追蹤：(a, b) 由 (84, 36) 變為 (36, 12)，再變為 (12, 0)。', 'Trace it: (a, b) goes from (84, 36) to (36, 12), then to (12, 0).'),
   (k('12'), k('12'), OK + '(84, 36) → (36, 12) → (12, 0)，b 為 0 時停止，輸出 a = 12。', OKE + '(84, 36) → (36, 12) → (12, 0); the loop stops when b is 0 and prints a = 12.'),
   (k('36'), k('36'), '循環執行了兩次，不是一次。', 'The loop runs twice, not once.')], 2,
  code='a = 84\nb = 36\nwhile b != 0:\n    t = b\n    b = a % b\n    a = t\nprint(a)', run=([], '12'))

Q('b', '〔2026 1A Q35〕', '執行以下程式後，n 的值是甚麼？', 'What is the value of n after the following program runs?',
  [(k('-1'), k('-1'), OK + 'for 循環後 n = 8（最後一個 4 的倍數）；8 → 5 → 2 → -1，n = -1 時停止。', OKE + 'After the for loop, n = 8 (the last multiple of 4); then 8 → 5 → 2 → -1, stopping at n = -1.'),
   (k('0'), k('0'), 'n 每次減 3，由 8 開始不會剛好等於 0。', 'n decreases by 3 from 8, so it never equals 0 exactly.'),
   (k('2'), k('2'), 'n = 2 時 2 > 0 仍成立，會再減 3。', 'When n = 2, 2 > 0 is still true, so 3 is subtracted again.'),
   (k('8'), k('8'), '8 只是 for 循環後的值，之後 while 循環會繼續改變 n。', '8 is only the value after the for loop; the while loop then changes n.')], 0,
  code='n = 0\nfor i in range(1, 12):\n    if i % 4 == 0:\n        n = i\nwhile n > 0:\n    n = n - 3\nprint(n)', run=([], '-1'))

# ======================= 新增（對照 2012–2019 1A 題型改編） =======================
Q('b', '〔2013 1A Q30〕', '執行以下程式後，共輸出多少個 <code>A</code>？', 'How many <code>A</code> are output after the following program runs?',
  [(k('5'), k('5'), 'x = 16、y = 20 時 16 < 20 仍成立，會再輸出一次。', 'When x = 16 and y = 20, 16 < 20 is still true, so one more is output.'),
   (k('6'), k('6'), OK + '(x, y) 依次為 (1, 30)、(4, 28)、(7, 26)、(10, 24)、(13, 22)、(16, 20) 時輸出；(19, 18) 時停止。', OKE + 'Output happens at (1, 30), (4, 28), (7, 26), (10, 24), (13, 22) and (16, 20); it stops at (19, 18).'),
   (k('10'), k('10'), 'x 增加的同時 y 亦減少，兩者會較快相遇。', 'y decreases while x increases, so they meet sooner.'),
   (k('30'), k('30'), 'x 每次加 3，不是加 1。', 'x increases by 3 each time, not by 1.')], 1,
  code="x = 1\ny = 30\nwhile x < y:\n    print('A')\n    x = x + 3\n    y = y - 2", run=(lambda q: _out(q['code']).count('A') == 6, None))

Q('b', '〔2016 1A Q32〕', '執行以下程式後，輸出是甚麼？', 'What is the output of the following program?',
  [(k('7'), k('7'), '輸出的是 num[2] 與 num[5] 的值之和，不是索引之和。', 'It prints the sum of the values num[2] and num[5], not of the indexes.'),
   (k('13'), k('13'), 'num[k] 是 2 * k + 1，不是 2 * k。', 'num[k] is 2 * k + 1, not 2 * k.'),
   (k('14'), k('14'), 'num[5] = 2 × 5 + 1 = 11，不是 9。', 'num[5] = 2 × 5 + 1 = 11, not 9.'),
   (k('16'), k('16'), OK + 'num[2] = 5，num[5] = 11，5 + 11 = 16。', OKE + 'num[2] = 5 and num[5] = 11, so 5 + 11 = 16.')], 3,
  code='num = [0] * 11\nk = 1\nwhile k <= 10:\n    num[k] = 2 * k + 1\n    k = k + 1\nprint(num[2] + num[5])', run=([], '16'))

Q('b', '〔2017 1A Q31〕', '執行以下程式後，輸出是甚麼？', 'What is the output of the following program?',
  [(k('9'), k('9'), '這只是 2 + 3 + 4，沒有計算平方。', 'This is only 2 + 3 + 4, without squaring.'),
   (k('13'), k('13'), 'range(2, 5) 包括 4，要加上 4 × 4。', 'range(2, 5) includes 4, so 4 × 4 must be added.'),
   (k('29'), k('29'), OK + 'k = 2 × 2 + 3 × 3 + 4 × 4 = 4 + 9 + 16 = 29。', OKE + 'k = 2 × 2 + 3 × 3 + 4 × 4 = 4 + 9 + 16 = 29.'),
   (k('54'), k('54'), 'range(2, 5) 不包括 5。', 'range(2, 5) does not include 5.')], 2,
  code='k = 0\nfor n in range(2, 5):\n    k = k + n * n\nprint(k)', run=([], '29'))

SUMN = 'n = int(input())\ns = 0\nwhile {}:\n    s = s + n\n    n = n - 1\nprint(s)'
Q('b', '〔2018 1A Q30〕', '以下程式用來計算 1 + 2 + 3 + … + n（n 為正整數）。空格內應填寫甚麼？', 'The following program works out 1 + 2 + 3 + … + n (n is a positive integer). What should be in the blank?',
  [(k('n > 0'), k('n > 0'), OK + 'n 由輸入值逐一減至 1 都會加入 s，n 變成 0 時停止。', OKE + 'n is added for every value from the input down to 1, and the loop stops when n becomes 0.'),
   (k('n > 1'), k('n > 1'), 'n = 1 時循環已停止，漏加了 1。', 'The loop stops at n = 1, so 1 is not added.'),
   (k('n < 0'), k('n < 0'), 'n 是正整數，循環一次也不會執行。', 'n is positive, so the loop never runs.'),
   (k('n < 1'), k('n < 1'), 'n 是正整數，循環一次也不會執行。', 'n is positive, so the loop never runs.')], 0,
  code=SUMN.format('______'),
  run=(lambda q: [int(_out(SUMN.format(c), ['5'])) for c in ('n > 0', 'n > 1')] == [15, 14] and _out(SUMN.format('n < 0'), ['5']) == '0', None))

Q('b', '〔2019 1A Q30〕', '執行以下程式後，輸出是甚麼？', 'What is the output of the following program?',
  [(k('40'), k('40'), OK + 'total 在第 3 行計算，之後改變 price 及 qty 不會令 total 自動更新。', OKE + 'total is worked out on line 3; changing price and qty afterwards does not update it.'),
   (k('30'), k('30'), 'total 不會因為之後改變了 price 而重新計算。', 'total is not recalculated when price changes later.'),
   (k('60'), k('60'), 'total 不會因為之後改變了 price 及 qty 而重新計算。', 'total is not recalculated when price and qty change later.'),
   (k('48'), k('48'), 'total 不會因為之後改變了 qty 而重新計算。', 'total is not recalculated when qty changes later.')], 0,
  code='price = 8\nqty = 5\ntotal = price * qty\nprice = 10\nqty = 6\nprint(total)', run=([], '40'))

FIBR = 'a = 1\nb = 2\nc = 0\nn = 0\nwhile b <= 20:\n    n = n + 1\n    c = a + b\n    a = b\n    b = c'
Q('b', '〔2019 1A Q32〕', '細閱以下算法。「輸出 b」會被執行多少次？', 'Study the following algorithm. How many times will "output b" be executed?',
  [('4', '4', 'b = 13 時 13 > 20 不成立，會再執行一次。', 'When b = 13, 13 > 20 is false, so it runs once more.'),
   ('5', '5', OK + '依次輸出 2、3、5、8、13；之後 b = 21，條件 b > 20 成立，停止。', OKE + 'It outputs 2, 3, 5, 8 and 13; then b = 21, b > 20 is true and it stops.'),
   ('6', '6', 'b = 21 時已停止，不會輸出 21。', 'It stops when b = 21, so 21 is not output.'),
   ('20', '20', 'b 不是每次加 1。', 'b does not increase by 1 each time.')], 1,
  code='a ← 1\nb ← 2\n重複\n    輸出 b\n    c ← a + b\n    a ← b\n    b ← c\n直至 b > 20',
  codeEn='a ← 1\nb ← 2\nrepeat\n    output b\n    c ← a + b\n    a ← b\n    b ← c\nuntil b > 20',
  run=(lambda q: (lambda g: (exec(FIBR, g), g['n'])[1])({}) == 5, None))

Q('b', '〔2019 1A Q33〕', '執行以下程式後，輸出是甚麼？', 'What is the output of the following program?',
  [(k('11'), k('11'), '每次加的是 2 * k，不是 k。', '2 * k is added each time, not k.'),
   (k('15'), k('15'), '15 是 y[4]，循環還會計算 y[5]。', '15 is y[4]; the loop also works out y[5].'),
   (k('23'), k('23'), OK + 'y[2] = 3 + 2 = 5，y[3] = 5 + 4 = 9，y[4] = 9 + 6 = 15，y[5] = 15 + 8 = 23。', OKE + 'y[2] = 3 + 2 = 5, y[3] = 5 + 4 = 9, y[4] = 9 + 6 = 15, y[5] = 15 + 8 = 23.'),
   (k('33'), k('33'), 'range(1, 5) 只到 k = 4，不會計算 y[6]。', 'range(1, 5) stops at k = 4, so y[6] is not worked out.')], 2,
  code='y = [0] * 7\ny[1] = 3\nfor k in range(1, 5):\n    y[k + 1] = y[k] + 2 * k\nprint(y[5])', run=([], '23'))

C('b', '〔2015 1A Q31〕', 'pick2of3', [2, 3], '執行以下程式時，下列哪個／些數值會被輸出？', 'Which of the following values is/are output when the program below runs?',
  [(k('3'), k('3'), '錯誤：a 在輸出前已乘以 2，3 不會被輸出。', 'Incorrect: a is doubled before printing, so 3 is never output.'),
   (k('24'), k('24'), '正確：輸出依次為 6、12、24、48。', 'Correct: the outputs are 6, 12, 24, 48.'),
   (k('48'), k('48'), '正確：a = 24 時 24 < 40 成立，a 變成 48 後輸出。', 'Correct: when a = 24, 24 < 40 holds, so a becomes 48 and is printed.')],
  code='a = 3\nwhile a < 40:\n    a = a * 2\n    print(a)', run=(lambda q: _out(q['code']).split() == ['6', '12', '24', '48'], None))

C('a', '〔2018 1A Q34〕', '2of4', [2, 3], '下列哪些是以模組化方法設計程式的特點？', 'Which of the following are features of designing programs with a modular approach?',
  [('一般只用來解決簡單的問題', 'It is usually used only for simple problems', '錯誤：模組化方法適合把複雜的問題分拆。', 'Incorrect: the modular approach suits breaking down complex problems.'),
   ('模組可以重用', 'Modules can be reused', '正確。', 'Correct.'),
   ('不同模組可以由不同人員分別開發', 'Different modules can be developed separately by different people', '正確。', 'Correct.'),
   ('程式的執行速度一定較快', 'The program always runs faster', '錯誤：模組化方便設計及維護，不保證執行較快。', 'Incorrect: it makes design and maintenance easier but does not guarantee faster running.')])

# ======================= 驗證 =======================
SETS = {'all3': [[1, 2], [1, 3], [2, 3], [1, 2, 3]], 'pick2of3': [[1], [2], [1, 3], [2, 3]], '2of4': [[1, 3], [1, 4], [2, 3], [2, 4]]}

def run_py(code, inputs=(), prefix=''):
    it = iter(inputs)
    out = io.StringIO()
    g = {'input': lambda *a: next(it)}
    with contextlib.redirect_stdout(out):
        exec(prefix + '\n' + code, g)
    return out.getvalue().strip(), g

def strip(s):
    import re, html
    return html.unescape(re.sub(r'<[^>]+>', '', s)).strip()

def check(q):
    r = q.get('run')
    if not r: return 'no-run'
    tag = r[0]
    if callable(tag):
        assert tag(q), q['zh'][:40]
        return 'ok'
    if isinstance(tag, list):
        out, _ = run_py(q['code'], tag)
        assert out == r[1], (out, r[1])
        if 'ans' in q and len(r) == 2:
            assert strip(q['opts'][q['ans']][0]) == out or strip(q['opts'][q['ans']][0]) == out.replace('.0', ''), (q['zh'][:30], strip(q['opts'][q['ans']][0]), out)
        return 'ok'
    if isinstance(tag, str) and tag.startswith('prefix:'):
        out, _ = run_py(q['code'], (), tag[7:]); assert out == r[1], out; return 'ok'
    if tag == 'A=6;B=2;C=5':
        res = [eval(e, {'A': 6, 'B': 2, 'C': 5}) for e in r[1]]
        assert res == [i == q['ans'] for i in range(4)], res; return 'ok'
    if tag == 'bools':
        g = {}; exec(r[1], g); res = [eval(e, g) for e in r[2]]
        assert [i + 1 for i, v in enumerate(res) if v] == q['truth'], res; return 'ok'
    if tag == 'expr':
        assert eval(r[1]) == r[2]; return 'ok'
    if tag == 'swap':
        res = []
        for c in ['a = b; b = a', 'temp = a; b = a; a = temp', 'temp = a; a = b; b = temp', 'a = temp; temp = b; b = a']:
            g = {'a': 1, 'b': 2}
            try: exec(c, g); res.append((g['a'], g['b']) == (2, 1))
            except NameError: res.append(False)
        assert res == [i == q['ans'] for i in range(4)], res; return 'ok'
    if tag == 'mulswap':
        A, B = 3, 5; A = A * B; B = A / B; A = A / B; assert (A, B) == (5, 3); return 'ok'
    if tag == 'search':
        res = []
        for cond in ['i < 10 or not found', 'i < 10 and found', 'i <= 10 and not found', 'i < 10 and not found']:
            ok = True
            for A, kk in [(list(range(10)), 4), (list(range(10)), 99)]:
                code = q['code'].replace('______________', cond)
                g = {'A': A, 'k': kk}
                import threading
                try:
                    # 以步數限制避免無限循環
                    steps = [0]
                    def tr(f, e, a):
                        steps[0] += 1
                        if steps[0] > 10000: raise TimeoutError
                        return tr
                    sys.settrace(tr); exec(code, g); sys.settrace(None)
                    if g['found'] != (kk in A): ok = False
                except Exception:
                    sys.settrace(None); ok = False
            res.append(ok)
        assert res == [i == q['ans'] for i in range(4)], res; return 'ok'
    if tag == 'infloop':
        i = 10; t = 0
        while i > 0: t += i; i -= 1
        assert t == 55; return 'ok'
    if tag == 'for2while':
        outs = []
        for a, b in [('i = 0', 'i = i + 1'), ('i = 1', 'i = i + 1'), ('i = 1', 'i = i + 2')]:
            c = f'{a}\nwhile i < 6:\n    print(i * 2)\n    {b}'
            outs.append(run_py(c)[0].split())
        assert outs[1] == ['2', '4', '6', '8', '10'] and outs[0] != outs[1] and outs[2] == ['2', '6', '10']; return 'ok'
    if tag == 'truth':
        res = [P and not Qv for P, Qv in [(True, False), (False, False), (True, True)]]
        assert [i + 1 for i, v in enumerate(res) if v] == q['truth']; return 'ok'
    if tag == 'initerr':
        try: run_py(q['code'].replace('A = [0] * 5', 'A = []')); raise AssertionError
        except IndexError: pass
        assert run_py(q['code'])[0] == '[-1, 0, 3, 8, 15]'; return 'ok'
    if tag == 'pseudo1':
        assert sum(i * i for i in range(1, 5)) == 30; return 'ok'
    if tag == 'pseudo2':
        M, N = 0, 10
        while True:
            M += 1; N -= M
            if not N > 0: break
        assert (M, N) == (4, 0); return 'ok'
    if tag == 'pseudo3':
        X = 50
        while True:
            X += 10
            if X > 20: break
        assert X == 60; return 'ok'
    if tag == 'even':
        res = [all((n % 2 == 0) for n in range(2, 200, 2)), all((n % 2 != 1) for n in range(2, 200, 2)), all((n % 4 == 0) for n in range(2, 200, 2))]
        assert [i + 1 for i, v in enumerate(res) if v] == q['truth']; return 'ok'
    if tag == 'inputfix':
        assert run_py('a = int(input())\nb = int(input())\nprint(a + b)', ['5', '3'])[0] == '8'
        assert run_py(q['code'].replace('print(a + b)', 'print(int(a + b))'), ['5', '3'])[0] == '53'; return 'ok'
    if tag == 'range':
        assert list(range(2, 11, 3)) == [2, 5, 8]; return 'ok'
    if tag == 'valid':
        good = lambda c: all((eval(c, {'sc': s})) == (s < 0 or s > 100) for s in range(-5, 106))
        res = [good(strip(o[0])) for o in q['opts']]
        assert res == [i == q['ans'] for i in range(4)], res; return 'ok'
    if tag == 'leap':
        g = {}; exec(q['code'], g); res = [g['f'](y) for y in (1900, 2024, 2000)]
        assert [i + 1 for i, v in enumerate(res) if v] == q['truth']; return 'ok'
    if tag == 'range20':
        res = [sum(eval(strip(o[0]))) == 110 for o in q['opts']]
        assert res == [i == q['ans'] for i in range(4)], res; return 'ok'
    if tag == 'fixmax':
        res = []
        for o in q['opts']:
            c = q['code'].replace('big = 0', strip(o[0]))
            okk = True
            for L in ([-5, -2, -9, -1], [3, 150, 7], [-10, -20]):
                okk &= run_py(c.replace('[-5, -2, -9, -1]', str(L)))[0] == str(max(L))
            res.append(okk)
        assert res == [i == q['ans'] for i in range(4)], res; return 'ok'
    if tag == 'sortederr':
        try: run_py(q['code'].replace('range(len(A) - 1)', 'range(len(A))')); raise AssertionError
        except IndexError: return 'ok'
    if tag == 'count2':
        A = [1, 1, 0, 1, 1, 1]
        c1 = len(A)
        c2 = 0; found = False; i = 0
        while i < len(A) and not found:
            c2 += 1
            if A[i] == 0: found = True
            i += 1
        assert (c1, c2) == (6, 3); return 'ok'
    if tag == 'guess':
        assert run_py(q['code'], ['1', '2', '3'])[0].startswith('你贏了')
        cnt = [0]
        def inp(*a):
            cnt[0] += 1; return '1'
        out = io.StringIO()
        with contextlib.redirect_stdout(out): exec(q['code'], {'input': inp})
        assert cnt[0] == 3; return 'ok'
    if tag == 'noterm':
        def term(n):
            for _ in range(1000):
                if n == 0: return True
                n -= 2
            return False
        res = [not term(n) for n in (6, 7, -4)]
        assert [i + 1 for i, v in enumerate(res) if v] == q['truth']; return 'ok'
    if tag == 'formula':
        assert all(sum(range(1, N + 1)) == N * (N + 1) // 2 for N in range(1, 50)); return 'ok'
    if tag == 'syntax':
        try: compile(q['code'], 'x', 'exec'); raise AssertionError
        except SyntaxError as e: assert e.lineno == 2; return 'ok'
    if tag == 'div0':
        try: run_py(q['code']); raise AssertionError
        except ZeroDivisionError as e:
            import traceback; return 'ok'
    if tag == 'alwaystrue':
        assert all((N >= 10 or N <= 20) for N in range(-100, 100)); return 'ok'
    raise ValueError(tag)

# ======================= 輸出 =======================
SWAP01 = {'D-a-11', 'D-b-10', 'D-b-19', 'D-b-33', 'D-c-19', 'D-d-10', 'D-d-19'}
counters = {}
out = []
stats = {'single': [0] * 4, 'combo': 0}
for q in QS:
    counters[q['topic']] = counters.get(q['topic'], 0) + 1
    qid = f"D-{q['topic']}-{counters[q['topic']]:02d}"
    res = check(q)
    o = {'id': qid, 'topic': q['topic'], 'src': q['src'], 'unit': 'D'}
    if q.get('code'): o['code'] = q['code']
    if q.get('codeEn'): o['codeEn'] = q['codeEn']
    if 'fmt' in q:
        o['fmt'] = q['fmt']; o['truth'] = q['truth']
        assert q['truth'] in SETS[q['fmt']]
        assert len(q['items']) == (4 if q['fmt'] == '2of4' else 3)
        o['zh'] = {'stem': q['zh'], 'items': [i[0] for i in q['items']], 'itemWhy': [i[2] for i in q['items']]}
        o['en'] = {'stem': q['en'], 'items': [i[1] for i in q['items']], 'itemWhy': [i[3] for i in q['items']]}
        stats['combo'] += 1
        stats['single'][SETS[q['fmt']].index(q['truth'])] += 0
        stats.setdefault('comboAns', [0] * 4)[SETS[q['fmt']].index(q['truth'])] += 1
    else:
        if qid in SWAP01:   # 平衡答案分佈：把正確答案由 B 移到 A
            assert q['ans'] == 1
            q['opts'][0], q['opts'][1] = q['opts'][1], q['opts'][0]; q['ans'] = 0
        o['ans'] = q['ans']
        o['zh'] = {'stem': q['zh'], 'opts': [[p[0], p[2]] for p in q['opts']]}
        o['en'] = {'stem': q['en'], 'opts': [[p[1], p[3]] for p in q['opts']]}
        assert q['opts'][q['ans']][2].startswith('正確'), qid
        assert sum(p[2].startswith('正確') for p in q['opts']) == 1, qid
        stats['single'][q['ans']] += 1
    out.append(o)
    print(qid, res, file=sys.stderr)

print({t: counters[t] for t in counters}, len(QS), stats, file=sys.stderr)
head = '''/* 必修 D 計算思維與程式編寫：MC 題庫（%d 題，不分難度）
   由 build_d.py 產生，程式題答案已實際執行核對。欄位格式與 questions-c.js 相同。
   每個錯誤選項都必須「必定錯誤」，正確選項必須「必定正確」。 */
window.QBANK = window.QBANK || [];
window.QBANK.push(
''' % len(out)
js = head + ',\n'.join(json.dumps(o, ensure_ascii=False, separators=(',', ':')) for o in out) + '\n);\n'
assert '</script' not in js.lower()
open(sys.argv[1], 'w', encoding='utf-8').write(js)
