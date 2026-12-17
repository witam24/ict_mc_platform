# 產生 questions-b.js：必修 B 電腦系統基礎（改編題）。計算題由本程式核對。
# 用法：python3 -I tools/build_b.py questions-b.js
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
Y, YE, N, NE = '正確：', 'Correct: ', '錯誤：', 'Incorrect: '

# ============================ B(a) 基本機器組織 ============================
S('a', '', '中央處理器（CPU）內，哪個部件負責把指令譯碼，並協調其他部件執行指令？', 'Which part of the CPU decodes instructions and coordinates the other parts to carry them out?',
  [('算術及邏輯運算部件（ALU）', 'Arithmetic and logic unit (ALU)', 'ALU 負責算術及邏輯運算。', 'The ALU performs arithmetic and logic operations.'),
   ('控制部件（CU）', 'Control unit (CU)', OK + 'CU 負責提取及譯碼指令，並發出控制訊號。', OKE + 'The CU fetches and decodes instructions and sends control signals.'),
   ('累加器（ACC）', 'Accumulator (ACC)', '累加器是暫存運算結果的寄存器。', 'The accumulator is a register that holds results.'),
   ('快取記憶體', 'Cache memory', '快取記憶體儲存常用的數據及指令。', 'Cache memory stores frequently used data and instructions.')], 1)

S('a', '', '哪個寄存器儲存<b>下一個</b>要提取的指令的位址？', 'Which register stores the address of the <b>next</b> instruction to be fetched?',
  [('程式計數器（PC）', 'Program counter (PC)', OK + 'PC 指向下一個指令的位址，每次提取後會更新。', OKE + 'The PC points to the address of the next instruction and is updated after each fetch.'),
   ('指令寄存器（IR）', 'Instruction register (IR)', 'IR 儲存正在譯碼及執行的指令本身。', 'The IR holds the instruction itself while it is decoded and executed.'),
   ('記憶體數據寄存器（MDR）', 'Memory data register (MDR)', 'MDR 儲存由記憶體讀取或寫入記憶體的數據。', 'The MDR holds data read from or written to memory.'),
   ('累加器（ACC）', 'Accumulator (ACC)', '累加器暫存 ALU 的運算結果。', 'The accumulator holds ALU results.')], 0)

S('a', '', 'CPU 要從主記憶體位址 2040 讀取數據。位址 2040 會先放在哪個寄存器？', 'The CPU needs to read data from main memory address 2040. In which register is the address 2040 placed first?',
  [('記憶體數據寄存器（MDR）', 'Memory data register (MDR)', 'MDR 存放讀出來的數據，不是位址。', 'The MDR holds the data read, not the address.'),
   ('記憶體位址寄存器（MAR）', 'Memory address register (MAR)', OK + 'MAR 存放要存取的記憶體位址，再經位址匯流排送出。', OKE + 'The MAR holds the memory address to access, which is then sent along the address bus.'),
   ('指令寄存器（IR）', 'Instruction register (IR)', 'IR 存放指令。', 'The IR holds instructions.'),
   ('累加器（ACC）', 'Accumulator (ACC)', '累加器存放運算結果。', 'The accumulator holds results.')], 1)

CB('a', '〔2024 1A Q22〕', 'all3', [1, 2], '下列有關 CPU 寄存器的描述，哪些正確？', 'Which of the following about CPU registers are correct?',
   [('累加器暫存 ALU 運算的結果', 'The accumulator holds the results of ALU operations', '正確。', 'Correct.'),
    ('指令寄存器暫存正在譯碼及執行的指令', 'The instruction register holds the instruction being decoded and executed', '正確。', 'Correct.'),
    ('記憶體位址寄存器暫存由記憶體讀出的數據', 'The memory address register holds data read from memory', '錯誤：MAR 存放的是位址；數據存於 MDR。2024 年同類題目只有 32% 考生答對。', 'Incorrect: the MAR holds addresses; data goes in the MDR. Only 32% of candidates answered a similar question correctly in 2024.')])

CB('a', '〔2022 1B Q5(g)〕', 'all3', [1, 2], '在「提取」階段會發生下列哪些事情？', 'Which of the following happen during the "fetch" stage?',
   [('程式計數器的內容複製到記憶體位址寄存器', 'The contents of the program counter are copied to the memory address register', '正確。', 'Correct.'),
    ('指令由主記憶體經數據匯流排送到記憶體數據寄存器', 'The instruction travels from main memory along the data bus to the memory data register', '正確。', 'Correct.'),
    ('ALU 進行算術運算', 'The ALU performs arithmetic', '錯誤：運算在「執行」階段進行。', 'Incorrect: calculations happen in the "execute" stage.')])

S('a', '〔2018 1A Q22〕', 'CPU 執行指令的機器周期，次序是甚麼？', 'What is the order of the CPU machine cycle?',
  [('提取 → 譯碼 → 執行', 'Fetch → decode → execute', OK + '先由記憶體取得指令，再譯碼，最後執行。', OKE + 'The instruction is fetched from memory, decoded, then executed.'),
   ('譯碼 → 提取 → 執行', 'Decode → fetch → execute', '指令要先提取才可以譯碼。', 'An instruction must be fetched before it can be decoded.'),
   ('執行 → 提取 → 譯碼', 'Execute → fetch → decode', '指令要先提取及譯碼才可以執行。', 'An instruction must be fetched and decoded before it is executed.'),
   ('提取 → 執行 → 譯碼', 'Fetch → execute → decode', 'CPU 要先譯碼才知道如何執行。', 'The CPU must decode an instruction to know how to execute it.')], 0)

S('a', '〔2020 1A Q22〕', '哪種匯流排把 CPU 要存取的記憶體位置送到主記憶體？', 'Which bus carries the memory location the CPU wants to access to main memory?',
  [('數據匯流排', 'Data bus', '數據匯流排傳送數據及指令。', 'The data bus carries data and instructions.'),
   ('位址匯流排', 'Address bus', OK + '位址匯流排把位址由 CPU 送到記憶體或其他設備。', OKE + 'The address bus carries addresses from the CPU to memory or other devices.'),
   ('控制匯流排', 'Control bus', '控制匯流排傳送控制訊號，例如讀或寫。2020 年只有 33% 考生分清數據匯流排與控制匯流排。', 'The control bus carries control signals such as read or write. Only 33% of candidates told the data and control buses apart in 2020.'),
   ('USB', 'USB', 'USB 連接周邊設備。', 'USB connects peripheral devices.')], 1)

S('a', '', '一部電腦的位址匯流排有 16 條線。它最多可以定址多少個記憶體位置？', 'A computer has a 16-line address bus. At most how many memory locations can it address?',
  [('16', '16', 'n 條位址線可以表示 2ⁿ 個不同位址。', 'n address lines give 2ⁿ different addresses.'),
   ('256', '256', '256 = 2⁸，是 8 條位址線的數目。', '256 = 2⁸, for 8 address lines.'),
   ('65 536', '65 536', OK + '2¹⁶ = 65 536。', OKE + '2¹⁶ = 65 536.'),
   ('16 × 1024', '16 × 1024', '要計算 2¹⁶，不是 16 × 1024。', 'Work out 2¹⁶, not 16 × 1024.')], 2, check=2**16 == 65536)

S('a', '〔2019 1A Q16〕', '一部 64 位元系統的數據匯流排每次可以傳送多少個字節？', 'How many bytes can the data bus of a 64-bit system carry at a time?',
  [('4', '4', '4 字節 = 32 位元。', '4 bytes = 32 bits.'),
   ('8', '8', OK + '64 位元 ÷ 8 = 8 字節。', OKE + '64 bits ÷ 8 = 8 bytes.'),
   ('64', '64', '64 是位元數目，不是字節。', '64 is the number of bits, not bytes.'),
   ('512', '512', '要把位元除以 8，不是乘以 8。', 'Divide bits by 8; do not multiply.')], 1, check=64 // 8 == 8)

T = 2 / 4e9
S('a', '', '一個單核心 CPU 的時鐘頻率是 4 GHz，每個指令需要 2 個時鐘周期。每個指令需時多少？', 'A single-core CPU has a clock rate of 4 GHz, and each instruction takes 2 clock cycles. How long does each instruction take?',
  [('0.5 納秒', '0.5 ns', OK + '每個周期 1 ÷ (4 × 10⁹) = 0.25 納秒，2 個周期 = 0.5 納秒。', OKE + 'Each cycle takes 1 ÷ (4 × 10⁹) = 0.25 ns, so 2 cycles take 0.5 ns.'),
   ('2 納秒', '2 ns', '要以周期數除以時鐘頻率。', 'Divide the number of cycles by the clock rate.'),
   ('0.125 納秒', '0.125 ns', '要乘以 2 個周期，不是除以 2。', 'Multiply by 2 cycles; do not divide by 2.'),
   ('8 微秒', '8 μs', '4 GHz 是每秒 4 × 10⁹ 個周期，單位亦錯了。', '4 GHz is 4 × 10⁹ cycles per second, and the unit is wrong too.')], 0, check=abs(T - 0.5e-9) < 1e-15)

S('a', '', '下列哪項按時間<b>由長至短</b>排列？', 'Which of the following lists the time units from <b>longest to shortest</b>?',
  [('毫秒 → 微秒 → 納秒 → 微微秒', 'Millisecond → microsecond → nanosecond → picosecond', OK + '10⁻³ → 10⁻⁶ → 10⁻⁹ → 10⁻¹² 秒。', OKE + '10⁻³ → 10⁻⁶ → 10⁻⁹ → 10⁻¹² s.'),
   ('微秒 → 毫秒 → 納秒 → 微微秒', 'Microsecond → millisecond → nanosecond → picosecond', '毫秒（10⁻³ 秒）比微秒（10⁻⁶ 秒）長。', 'A millisecond (10⁻³ s) is longer than a microsecond (10⁻⁶ s).'),
   ('納秒 → 微秒 → 毫秒 → 微微秒', 'Nanosecond → microsecond → millisecond → picosecond', '納秒比微秒短。', 'A nanosecond is shorter than a microsecond.'),
   ('微微秒 → 納秒 → 微秒 → 毫秒', 'Picosecond → nanosecond → microsecond → millisecond', '這是由短至長。', 'This is from shortest to longest.')], 0)

CB('a', '〔2023 1A Q14〕', 'pick2of3', [1], '一部電腦使用 8 核心 CPU。下列哪項／些描述正確？', 'A computer has an 8-core CPU. Which of the following is/are correct?',
   [('CPU 可以同時處理更多指令', 'The CPU can process more instructions at the same time', Y + '每個核心可以並行處理指令。', YE + 'each core can process instructions in parallel.'),
    ('每個程式只可以使用一個核心', 'Each program can use only one core', N + '一個程式可以使用多於一個核心。', NE + 'a program can use more than one core.'),
    ('電腦最多只可以同時執行 8 個程式', 'The computer can run at most 8 programs at the same time', N + '核心數目不限制同時執行的程式數目。2023 年約 45% 考生誤選。', NE + 'the number of cores does not limit how many programs run. About 45% of candidates chose this in 2023.')])

S('a', '', 'CPU 的字長由 32 位元增加至 64 位元，主要好處是甚麼？', 'What is the main benefit of increasing a CPU\'s word length from 32 bits to 64 bits?',
  [('CPU 每次處理的位元較多', 'The CPU processes more bits at a time', OK + '字長是 CPU 同一時間處理的位元數。', OKE + 'Word length is the number of bits the CPU processes at a time.'),
   ('時鐘頻率會加倍', 'The clock rate doubles', '字長與時鐘頻率無關。', 'Word length has nothing to do with clock rate.'),
   ('核心數目會加倍', 'The number of cores doubles', '字長與核心數目無關。', 'Word length has nothing to do with the number of cores.'),
   ('硬碟容量會增加', 'The hard disk capacity increases', '字長不影響輔助儲存的容量。', 'Word length does not affect secondary storage capacity.')], 0)

S('a', '〔2025 1A Q17〕', '電腦 P 的記憶體位址是 64 位元，電腦 Q 的是 32 位元。下列哪項正確？', 'Computer P uses 64-bit memory addresses and computer Q uses 32-bit ones. Which of the following is correct?',
  [('P 可以存取較大的記憶體空間', 'P can access a larger memory space', OK + '位址位元越多，可定址的記憶體位置越多。', OKE + 'More address bits mean more memory locations can be addressed.'),
   ('P 的時鐘頻率一定較高', 'P must have a higher clock rate', '位址大小與時鐘頻率無關。', 'Address size has nothing to do with clock rate.'),
   ('P 的網絡傳輸速度一定較快', 'P must have a faster network speed', '位址大小與網絡速度無關。', 'Address size has nothing to do with network speed.'),
   ('P 的硬碟一定較大', 'P must have a larger hard disk', '記憶體位址指主記憶體，與硬碟容量無關。', 'Memory addresses refer to main memory, not hard disk size.')], 0)

CB('a', '', 'all3', [1, 2], '下列哪些工作適合使用 GPU？', 'Which of the following tasks are suitable for a GPU?',
   [('訓練人工智能模型', 'Training AI models', '適合：GPU 有數以千計的核心，可大量並行運算。', 'Yes: a GPU has thousands of cores for massive parallel computing.'),
    ('渲染 3D 遊戲畫面', 'Rendering 3D game graphics', '適合。', 'Yes.'),
    ('管理硬碟內的檔案', 'Managing files on the hard disk', '不適合：這是操作系統的工作。', 'No: this is the job of the operating system.')])

CB('a', '〔2021 1B Q2(b)〕', 'all3', [1, 2], '下列有關 RAM 的描述，哪些正確？', 'Which of the following about RAM are correct?',
   [('關機後內容會消失', 'Its contents are lost when the power is turned off', '正確：RAM 是易失性的。', 'Correct: RAM is volatile.'),
    ('CPU 可以直接存取 RAM', 'The CPU can access RAM directly', '正確。', 'Correct.'),
    ('用來長期儲存用戶的檔案', 'It is used to store users\' files long term', '錯誤：長期儲存要用硬碟、SSD 等輔助儲存設備。', 'Incorrect: long-term storage needs secondary storage such as a hard disk or SSD.')])

S('a', '〔2024 1A Q19〕', '電腦的啟動程式一般儲存在哪裏？', 'Where is a computer\'s boot program usually stored?',
  [('RAM', 'RAM', 'RAM 是易失性的，關機後內容會消失。', 'RAM is volatile; its contents are lost at power-off.'),
   ('ROM', 'ROM', OK + 'ROM 是非易失性的，開機時便可讀取啟動程式。', OKE + 'ROM is non-volatile, so the boot program is available at start-up.'),
   ('快取記憶體', 'Cache memory', '快取記憶體是易失性的。', 'Cache memory is volatile.'),
   ('寄存器', 'Registers', '寄存器只暫存少量數據。', 'Registers only hold a little data temporarily.')], 1)

S('a', '〔2024 1A Q20〕', '下列有關快取記憶體的描述，哪項正確？', 'Which of the following about cache memory is correct?',
  [('儲存常用數據及指令，比 RAM 快', 'It holds frequently used data and is faster than RAM', OK, OKE.rstrip()),
   ('容量比 RAM 大得多', 'It is much larger than RAM', '快取記憶體容量比 RAM 小得多。', 'Cache is much smaller than RAM.'),
   ('關機後仍會保留其內容', 'It keeps its contents at power-off', '快取記憶體是易失性的。', 'Cache memory is volatile.'),
   ('用來儲存電腦的啟動程式', 'It stores the computer\'s boot program', '啟動程式存於 ROM。', 'The boot program is stored in ROM.')], 0)

S('a', '〔2019 1A Q19〕', '下列哪項按數據傳輸速率<b>由慢至快</b>排列？', 'Which of the following is in order of data transfer rate from <b>slowest to fastest</b>?',
  [('硬碟 → SSD → RAM → 快取記憶體', 'Hard disk → SSD → RAM → cache', OK + '2019 年同類題目只有 38% 考生答對。', OKE + 'Only 38% of candidates answered a similar question correctly in 2019.'),
   ('SSD → 硬碟 → RAM → 快取記憶體', 'SSD → hard disk → RAM → cache', 'SSD 比硬碟快。', 'An SSD is faster than a hard disk.'),
   ('硬碟 → SSD → 快取記憶體 → RAM', 'Hard disk → SSD → cache → RAM', '快取記憶體比 RAM 快。', 'Cache is faster than RAM.'),
   ('RAM → 快取記憶體 → SSD → 硬碟', 'RAM → cache → SSD → hard disk', '這接近由快至慢，而且次序有誤。', 'This is roughly fastest to slowest, and the order is wrong.')], 0)

S('a', '〔2023 1B Q1(b)〕', '為甚麼增加 RAM 一般可以令電腦同時執行多個程式時更流暢？', 'Why does adding RAM usually make a computer run smoother when several programs are open?',
  [('減少存取較慢的輔助儲存器', 'Less use of slower secondary storage', OK + '數據可以留在讀寫較快的 RAM，減少暫存到輔助儲存器；答案要說明 RAM 比輔助儲存器快。', OKE + 'More data stays in faster RAM instead of being swapped to secondary storage; the answer must explain that RAM is faster.'),
   ('RAM 可以長期儲存更多檔案', 'RAM can store more files long term', 'RAM 是易失性的，不用作長期儲存。', 'RAM is volatile and is not for long-term storage.'),
   ('CPU 的時鐘頻率會提高', 'The CPU clock rate increases', 'RAM 容量不影響時鐘頻率。', 'RAM size does not affect the clock rate.'),
   ('網絡速度會加快', 'The network speed increases', 'RAM 與網絡速度無關。', 'RAM has nothing to do with network speed.')], 0)

S('a', '〔2024 1A Q16〕', '電腦突然停電。重新開機後，文書軟件可以還原部分未儲存的工作。還原的數據最可能儲存在哪裏？', 'A computer suddenly loses power. After restarting, the software recovers some unsaved work. Where was the recovered data most likely stored?',
  [('RAM', 'RAM', 'RAM 是易失性的，停電後內容會消失。', 'RAM is volatile, so its contents are lost in a power cut.'),
   ('ROM', 'ROM', 'ROM 不會儲存用戶數據。', 'ROM does not store user data.'),
   ('快取記憶體', 'Cache memory', '快取記憶體亦是易失性的。', 'Cache memory is also volatile.'),
   ('硬碟', 'Hard disk', OK + '軟件會定時把工作自動儲存到非易失性的硬碟。', OKE + 'The software autosaves work to the non-volatile hard disk at intervals.')], 3)

S('a', '', '一部電腦有 2 GB RAM，即是多少 MB？', 'A computer has 2 GB of RAM. How many MB is this?',
  [('2000', '2000', '電腦記憶體以 1 GB = 1024 MB 計算。', 'Computer memory uses 1 GB = 1024 MB.'),
   ('2048', '2048', OK + '2 × 1024 = 2048 MB。', OKE + '2 × 1024 = 2048 MB.'),
   ('2 097 152', '2 097 152', '這是 KB 的數目。', 'This is the number of KB.'),
   ('256', '256', '要乘以 1024，不是除以 8。', 'Multiply by 1024; do not divide by 8.')], 1, check=2 * 1024 == 2048 and 2 * 1024 * 1024 == 2097152)

CB('a', '〔2020 1A Q16〕', 'all3', [1, 2], '下列哪些是固態硬碟（SSD）勝於傳統硬碟的優點？', 'Which of the following are advantages of an SSD over a traditional hard disk?',
   [('較抗震', 'More resistant to shock', '正確：SSD 沒有活動部件。', 'Correct: an SSD has no moving parts.'),
    ('存取時間較短', 'Shorter access time', '正確。', 'Correct.'),
    ('每 GB 的成本較低', 'Lower cost per GB', '錯誤：SSD 每單位容量的成本較高。', 'Incorrect: an SSD costs more per unit of capacity.')])

S('a', '', '公司每星期把伺服器上數 TB 的數據備份，備份很少需要讀取。下列哪種儲存媒體最適合？', 'A company backs up several TB of server data every week, and the backups are rarely read. Which storage medium is most suitable?',
  [('磁帶', 'Magnetic tape', OK + '磁帶容量大、每單位成本低，適合順序寫入的備份。', OKE + 'Tape has a large capacity and low cost per unit, which suits sequential backups.'),
   ('USB 閃存', 'USB flash drive', 'USB 閃存容量較小，不適合數 TB 的定期備份。', 'USB flash drives are too small for regular multi-TB backups.'),
   ('藍光光碟', 'Blu-ray disc', '每張光碟容量太小，需要大量光碟。', 'Each disc is too small, so many discs would be needed.'),
   ('快取記憶體', 'Cache memory', '快取記憶體是易失性的。', 'Cache memory is volatile.')], 0)

S('a', '', '學校考試以多項選擇題答題紙作答。要快速讀取學生在答題紙上塗黑的答案，應使用哪種輸入裝置？', 'A school exam uses multiple-choice answer sheets. Which input device reads the marks students shade on the sheets quickly?',
  [('條碼閱讀機', 'Barcode reader', '條碼閱讀機讀取條碼。', 'A barcode reader reads barcodes.'),
   ('光標閱讀機（OMR）', 'Optical mark reader (OMR)', OK + 'OMR 偵測指定位置有沒有塗黑。', OKE + 'An OMR detects whether set positions are shaded.'),
   ('數碼輸入板', 'Graphics tablet', '數碼輸入板用來繪圖。', 'A graphics tablet is for drawing.'),
   ('麥克風', 'Microphone', '麥克風輸入聲音。', 'A microphone inputs sound.')], 1)

S('a', '', '圖書館要把大量印刷文件轉為可以編輯的文字檔。應使用下列哪個組合？', 'A library wants to turn many printed documents into editable text files. Which combination should be used?',
  [('掃描器及 OCR 軟件', 'A scanner and OCR software', OK + '掃描器取得影像，OCR 把影像中的文字轉為文字檔。', OKE + 'The scanner captures an image and OCR turns the text in it into a text file.'),
   ('數碼相機及圖像編輯軟件', 'A digital camera and image-editing software', '只得到圖像，不能編輯文字。', 'This only gives images, not editable text.'),
   ('光標閱讀機及試算表軟件', 'An OMR and spreadsheet software', 'OMR 只讀取塗黑位置。', 'An OMR only reads shaded marks.'),
   ('麥克風及語音識別軟件', 'A microphone and speech-recognition software', '需要有人逐字讀出，效率很低。', 'Someone would have to read every word aloud.')], 0)

CB('a', '〔2019 1A Q17〕', 'pick2of3', [1], '下列有關二維碼（如 QR 碼）的描述，哪項／些正確？', 'Which of the following about 2D codes (such as QR codes) is/are correct?',
   [('可以儲存比一維條碼更多的數據', 'They can store more data than 1D barcodes', '正確。', 'Correct.'),
    ('只可以用專用的條碼閱讀機讀取', 'They can only be read with a dedicated barcode reader', '錯誤：智能手機的相機亦可讀取。', 'Incorrect: smartphone cameras can read them too.'),
    ('只可以儲存數字', 'They can only store digits', '錯誤：可以儲存文字、網址等。', 'Incorrect: they can store text, URLs and more.')])

S('a', '', '便利店收銀處要即時列印收據，打印機要細小、寧靜而且不需要墨水。應使用哪種打印機？', 'A convenience store till needs to print receipts at once with a small, quiet printer that needs no ink. Which printer should be used?',
  [('激光打印機', 'Laser printer', '激光打印機需要碳粉，體積亦較大。', 'A laser printer needs toner and is bulky.'),
   ('噴墨打印機', 'Inkjet printer', '噴墨打印機需要墨水。', 'An inkjet printer needs ink.'),
   ('感熱式打印機', 'Thermal printer', OK + '加熱熱敏紙顯示文字，不用墨水，常用於收銀系統。', OKE + 'It heats thermal paper and needs no ink; it is common at tills.'),
   ('繪圖儀', 'Plotter', '繪圖儀用來列印大型圖則。', 'A plotter prints large drawings.')], 2)

CB('a', '〔2023 1A Q17〕', 'all3', [1, 2], '下列哪些可以是投影機的規格？', 'Which of the following can be specifications of a projector?',
   [('3500 流明', '3500 lumens', '可以：表示亮度。', 'Yes: it shows brightness.'),
    ('1920 × 1080 解像度', '1920 × 1080 resolution', '可以。', 'Yes.'),
    ('7200 rpm', '7200 rpm', '不可以：rpm 是硬碟的轉速。2023 年同類題目只有 50% 考生答對。', 'No: rpm is a hard disk\'s speed. Only 50% of candidates answered a similar question correctly in 2023.')])

S('a', '', '顯示器規格中的「144 Hz」是指甚麼？', 'What does "144 Hz" mean in a monitor\'s specifications?',
  [('更新頻率', 'Refresh rate', OK + '顯示器每秒更新畫面 144 次。', OKE + 'The screen is redrawn 144 times per second.'),
   ('解像度', 'Resolution', '解像度以像素表示，例如 1920 × 1080。', 'Resolution is given in pixels, e.g. 1920 × 1080.'),
   ('CPU 時鐘頻率', 'CPU clock rate', '這是顯示器的規格，不是 CPU。', 'This is a monitor specification, not a CPU one.'),
   ('色彩深度', 'Colour depth', '色彩深度以位元表示。', 'Colour depth is given in bits.')], 0)

S('a', '', '下列哪項裝置同時屬於輸入及輸出裝置？', 'Which of the following devices is both an input and an output device?',
  [('觸控屏幕', 'Touch screen', OK + '既可顯示畫面，又可接收觸控輸入。', OKE + 'It displays images and also receives touch input.'),
   ('掃描器', 'Scanner', '掃描器只是輸入裝置。', 'A scanner is an input device only.'),
   ('揚聲器', 'Speaker', '揚聲器只是輸出裝置。', 'A speaker is an output device only.'),
   ('鍵盤', 'Keyboard', '鍵盤只是輸入裝置。', 'A keyboard is an input device only.')], 0)

S('a', '〔2022 1B Q1(b)〕', '志明用電腦剪接及渲染 4K 影片，渲染非常慢。升級下列哪項硬件最能縮短渲染時間？', 'Chi-ming edits and renders 4K videos, and rendering is very slow. Upgrading which hardware would best shorten the rendering time?',
  [('顯示卡（GPU）', 'Graphics card (GPU)', OK + 'GPU 有大量核心，可並行處理影像渲染。', OKE + 'A GPU has many cores that render video in parallel.'),
   ('揚聲器', 'Speakers', '揚聲器與渲染無關。', 'Speakers have nothing to do with rendering.'),
   ('USB 埠的數目', 'Number of USB ports', 'USB 埠數目不影響處理速度。', 'The number of USB ports does not affect processing speed.'),
   ('ROM 的容量', 'ROM capacity', 'ROM 儲存啟動程式，與渲染無關。', 'ROM stores the boot program and does not affect rendering.')], 0)

S('a', '〔2012 1A Q18〕', 'CPU 內快取記憶體的主要目的是甚麼？', 'What is the main purpose of the cache memory in a CPU?',
  [('減少 CPU 等待 RAM 的時間', 'To cut the time the CPU waits for RAM', OK + '常用的數據及指令放在較快的快取記憶體。', OKE + 'Frequently used data and instructions are kept in faster cache.'),
   ('增加電腦的總儲存容量', 'To increase the total storage capacity', '快取記憶體容量很小，不是為了增加容量。', 'Cache is tiny; it is not for increasing capacity.'),
   ('長期保存用戶檔案', 'To keep users\' files long term', '快取記憶體是易失性的。', 'Cache memory is volatile.'),
   ('儲存啟動程式', 'To store the boot program', '啟動程式存於 ROM。', 'The boot program is stored in ROM.')], 0)


S('a', '〔2023 1A Q17〕', '硬碟規格中的「7200 rpm」是指甚麼？', 'What does "7200 rpm" mean in a hard disk\'s specifications?',
  [('磁碟每分鐘旋轉的次數', 'The number of times the disk spins per minute', OK + '轉速越高，數據傳輸速率一般越高。', OKE + 'A higher speed usually gives a higher data transfer rate.'),
   ('每秒可讀取的檔案數目', 'The number of files read per second', 'rpm 是每分鐘轉數。', 'rpm means revolutions per minute.'),
   ('硬碟的容量', 'The capacity of the disk', '容量以 GB 或 TB 表示。', 'Capacity is given in GB or TB.'),
   ('每分鐘可列印的頁數', 'Pages printed per minute', '這是打印機的 ppm。', 'This is a printer\'s ppm.')], 0)

S('a', '', '下列哪種記憶體是<b>易失性</b>的？', 'Which of the following types of memory is <b>volatile</b>?',
  [('ROM', 'ROM', 'ROM 是非易失性的。', 'ROM is non-volatile.'),
   ('RAM', 'RAM', OK + '關機後 RAM 的內容會消失。', OKE + 'RAM loses its contents when the power is off.'),
   ('SSD', 'SSD', 'SSD 是非易失性的輔助儲存器。', 'An SSD is non-volatile secondary storage.'),
   ('USB 閃存', 'USB flash drive', 'USB 閃存是非易失性的。', 'A USB flash drive is non-volatile.')], 1)

CB('a', '', 'all3', [1, 2], '公司在辦公室設置網絡附加儲存（NAS）。下列哪些是好處？', 'A company installs network-attached storage (NAS) in its office. Which of the following are benefits?',
   [('員工可以集中儲存及共用檔案', 'Staff can store and share files in one place', '正確。', 'Correct.'),
    ('可以設定不同員工的存取權限', 'Access rights can be set for different staff', '正確。', 'Correct.'),
    ('不需要網絡亦可以存取 NAS 的檔案', 'Files on the NAS can be reached without a network', '錯誤：NAS 經網絡存取。', 'Incorrect: a NAS is reached over the network.')])

S('a', '', '下列哪項是噴墨打印機勝於激光打印機的優點？', 'Which of the following is an advantage of an inkjet printer over a laser printer?',
  [('打印機的售價一般較低', 'The printer itself usually costs less', OK + '而且適合在家列印彩色相片。', OKE + 'It also suits printing colour photos at home.'),
   ('列印速度較快', 'It prints faster', '激光打印機一般較快。', 'Laser printers are usually faster.'),
   ('每頁的列印成本較低', 'The cost per page is lower', '噴墨打印機每頁成本一般較高。', 'Inkjet printing usually costs more per page.'),
   ('可以列印多聯表單', 'It can print multi-part forms', '多聯表單要用點陣式打印機。', 'Multi-part forms need a dot-matrix printer.')], 0)

S('a', '', '學校以指紋代替學生證點名。點名系統需要哪種輸入裝置？', 'A school uses fingerprints instead of student cards for attendance. Which input device does the system need?',
  [('指紋掃描器', 'Fingerprint scanner', OK + '屬生物識別輸入裝置。', OKE + 'It is a biometric input device.'),
   ('光標閱讀機', 'Optical mark reader', 'OMR 讀取塗黑的位置。', 'An OMR reads shaded marks.'),
   ('數碼輸入板', 'Graphics tablet', '數碼輸入板用來繪圖。', 'A graphics tablet is for drawing.'),
   ('條碼閱讀機', 'Barcode reader', '條碼閱讀機讀取學生證上的條碼，不能讀取指紋。', 'A barcode reader reads barcodes, not fingerprints.')], 0)

S('a', '', 'CPU 的時鐘頻率由 2.5 GHz 提升至 3.5 GHz，表示甚麼？', 'A CPU\'s clock rate goes up from 2.5 GHz to 3.5 GHz. What does this mean?',
  [('CPU 每秒可以完成更多機器周期', 'The CPU can complete more machine cycles per second', OK + '時鐘頻率是每秒的時鐘周期數。', OKE + 'The clock rate is the number of clock cycles per second.'),
   ('CPU 的核心數目增加', 'The CPU has more cores', '時鐘頻率與核心數目無關。', 'Clock rate has nothing to do with the number of cores.'),
   ('RAM 的容量增加', 'The RAM capacity increases', '時鐘頻率不影響 RAM 的容量。', 'Clock rate does not affect RAM size.'),
   ('字長由 32 位元變為 64 位元', 'The word length changes from 32 to 64 bits', '時鐘頻率與字長無關。', 'Clock rate has nothing to do with word length.')], 0)

# ============================ B(b) 系統軟件 ============================
S('b', '', '下列哪項屬於<b>應用軟件</b>？', 'Which of the following is <b>application software</b>?',
  [('試算表軟件', 'Spreadsheet software', OK + '應用軟件為用戶執行特定工作。', OKE + 'Application software does specific jobs for users.'),
   ('打印機驅動程式', 'Printer driver', '驅動程式屬系統軟件。', 'A driver is system software.'),
   ('磁碟重組工具', 'Disk defragmenter', '實用程式屬系統軟件。', 'A utility is system software.'),
   ('Android', 'Android', 'Android 是操作系統，屬系統軟件。', 'Android is an operating system, which is system software.')], 0)

S('b', '〔2022 1A Q21〕', '用戶使用電腦時，下列哪項正確描述用戶、應用軟件、操作系統及硬件之間的關係？', 'Which of the following correctly shows the relationship between the user, application software, operating system and hardware?',
  [('用戶 ↔ 應用軟件 ↔ 操作系統 ↔ 硬件', 'User ↔ application software ↔ operating system ↔ hardware', OK + '應用軟件經操作系統使用硬件。', OKE + 'Application software uses the hardware through the operating system.'),
   ('用戶 ↔ 操作系統 ↔ 硬件 ↔ 應用軟件', 'User ↔ operating system ↔ hardware ↔ application software', '應用軟件不會在硬件之外。', 'Application software does not sit beyond the hardware.'),
   ('用戶 ↔ 硬件 ↔ 應用軟件 ↔ 操作系統', 'User ↔ hardware ↔ application software ↔ operating system', '操作系統直接管理硬件。', 'The operating system manages the hardware directly.'),
   ('用戶 ↔ 應用軟件 ↔ 硬件 ↔ 操作系統', 'User ↔ application software ↔ hardware ↔ operating system', '應用軟件要經操作系統才可以使用硬件。2022 年同類題目只有 49% 考生答對。', 'Application software must go through the operating system. Only 49% of candidates answered a similar question correctly in 2022.')], 0)

CB('b', '〔2024 1A Q21〕', 'all3', [1, 2], '下列哪些是操作系統的功能？', 'Which of the following are functions of an operating system?',
   [('分配記憶體給正在執行的程式', 'Allocating memory to running programs', '正確。', 'Correct.'),
    ('控制周邊設備的輸入及輸出', 'Controlling input and output of peripheral devices', '正確。', 'Correct.'),
    ('播放影片', 'Playing videos', '錯誤：這是應用軟件的工作。', 'Incorrect: this is done by application software.')])

S('b', '〔2022 1B Q1(c)(i)〕', '下列哪項是<b>實用程式</b>的工作，而不是操作系統的主要功能？', 'Which of the following is a job of a <b>utility program</b> rather than a main function of the operating system?',
  [('磁碟重組', 'Disk defragmentation', OK + '磁碟重組屬實用程式；考生常誤把它當作操作系統功能。', OKE + 'Disk defragmentation is a utility; candidates often mistake it for an OS function.'),
   ('記憶體管理', 'Memory management', '這是操作系統的功能。', 'This is an OS function.'),
   ('管理用戶界面', 'Managing the user interface', '這是操作系統的功能。', 'This is an OS function.'),
   ('進程管理', 'Process management', '這是操作系統的功能。', 'This is an OS function.')], 0)

S('b', '〔2020 1A Q17〕', '驅動程式的主要功能是甚麼？', 'What is the main function of a driver program?',
  [('讓操作系統與特定硬件設備溝通', 'To let the operating system communicate with a particular hardware device', OK + '例如打印機驅動程式讓操作系統控制打印機。', OKE + 'For example, a printer driver lets the OS control the printer.'),
   ('管理硬碟內的檔案', 'To manage files on the hard disk', '這是操作系統的檔案管理功能。', 'This is the OS\'s file management.'),
   ('監察 RAM 的使用量', 'To monitor RAM usage', '這是系統監察工具的工作。', 'This is done by a system monitor.'),
   ('偵測電腦病毒', 'To detect computer viruses', '這是防毒軟件的工作。', 'This is done by antivirus software.')], 0)

S('b', '〔2024 1A Q17〕', '學校把電腦的操作系統升級後，舊的掃描器不能再使用，但掃描器本身沒有損壞。最可能的解決方法是甚麼？', 'After a school upgrades its computers\' operating system, an old scanner no longer works, although the scanner itself is fine. What is the most likely fix?',
  [('安裝新版本的驅動程式', 'Install an updated driver', OK + '舊的驅動程式可能與新的操作系統不兼容。', OKE + 'The old driver may not be compatible with the new operating system.'),
   ('執行磁碟重組', 'Run disk defragmentation', '磁碟重組只會重新排列檔案的位置。', 'Defragmentation only rearranges file locations.'),
   ('增加 RAM', 'Add more RAM', 'RAM 與設備能否被控制無關。', 'RAM does not decide whether a device can be controlled.'),
   ('更換更大的硬碟', 'Fit a larger hard disk', '硬碟容量與此問題無關。', 'Disk size has nothing to do with this problem.')], 0)

CB('b', '〔2018 1B Q3(c)〕', 'all3', [1, 2], '下列有關磁碟重組的描述，哪些正確？', 'Which of the following about disk defragmentation are correct?',
   [('把同一檔案分散的部分重新存放到連續的位置', 'It moves the scattered parts of a file into continuous locations', '正確。', 'Correct.'),
    ('可以加快硬碟存取檔案的速度', 'It can speed up file access on a hard disk', '正確。', 'Correct.'),
    ('可以增加硬碟的可用空間', 'It increases the free space on the hard disk', '錯誤：磁碟重組只重新排列數據，不會改變檔案大小或增加可用空間。', 'Incorrect: it only rearranges data; it does not change file sizes or add free space.')])

S('b', '〔2018 1B Q2(a)(i)〕', '為甚麼要定期更新防毒軟件？', 'Why should antivirus software be updated regularly?',
  [('取得最新的病毒定義', 'To get the latest virus definitions', OK + '才可以偵測新出現的病毒。'+'「保持軟件良好狀態」「掃描得更仔細」等空泛答案在公開試不給分。', OKE + 'New viruses can then be detected. Vague answers such as "keeping the software in good condition" score no marks in the exam.'),
   ('令硬碟的容量增加', 'To increase the hard disk capacity', '更新防毒軟件不會增加硬碟容量。', 'Updating antivirus software does not add disk capacity.'),
   ('令 CPU 的時鐘頻率提高', 'To raise the CPU clock rate', '軟件更新不會改變時鐘頻率。', 'Software updates do not change the clock rate.'),
   ('令電腦不再需要防火牆', 'So that a firewall is no longer needed', '防毒軟件不能取代防火牆。', 'Antivirus software cannot replace a firewall.')], 0)

S('b', '', '開機時，ROM 內的啟動程式主要做甚麼？', 'At start-up, what does the boot program in ROM mainly do?',
  [('檢查硬件並載入操作系統', 'Checks the hardware and loads the OS', OK + '操作系統會載入主記憶體。', OKE + 'The OS is loaded into main memory.'),
   ('把硬碟所有檔案複製到 RAM', 'Copies every file on disk into RAM', '只會載入操作系統，不會複製所有檔案。', 'Only the OS is loaded, not all files.'),
   ('執行磁碟重組', 'Runs disk defragmentation', '磁碟重組是實用程式，開機時不會自動執行。', 'Defragmentation is a utility and does not run at boot.'),
   ('掃描所有檔案有沒有病毒', 'Scans all files for viruses', '這是防毒軟件的工作。', 'This is done by antivirus software.')], 0)

S('b', '', '網絡管理員多數使用命令行界面（CLI），而不是圖形用戶界面（GUI）管理伺服器。下列哪項是 CLI 的優點？', 'Network administrators often manage servers with a command-line interface (CLI) instead of a GUI. Which of the following is an advantage of a CLI?',
  [('可用指令稿自動執行重複工作', 'Scripts can automate repeated tasks', OK + '而且佔用較少系統資源。', OKE + 'It also uses fewer system resources.'),
   ('不用記指令，初學者易用', 'No commands to remember; easy for beginners', '這是 GUI 的優點。', 'This is an advantage of a GUI.'),
   ('可以用滑鼠拖放檔案', 'Files can be dragged and dropped with a mouse', '這是 GUI 的特點。', 'This is a feature of a GUI.'),
   ('可以顯示圖示及視窗', 'It can show icons and windows', '這是 GUI 的特點。', 'This is a feature of a GUI.')], 0)

S('b', '〔2018 1B Q2(b)(i)〕', '銀行每晚把全日的交易一次過處理，更新客戶的戶口結餘。這屬於哪種處理模式？', 'A bank processes the whole day\'s transactions in one go every night to update account balances. Which processing mode is this?',
  [('成批處理', 'Batch processing', OK + '在一段時間內累積數據，之後一次過處理。', OKE + 'Data collected over a period is processed in one go.'),
   ('實時處理', 'Real-time processing', '實時處理會在輸入後立即處理。', 'Real-time processing handles input at once.'),
   ('網上互動處理', 'Online interactive processing', '網上互動處理要即時回應用戶。', 'Online interactive processing responds to users at once.'),
   ('虛擬化', 'Virtualisation', '虛擬化是在同一硬件上運行多個系統。', 'Virtualisation runs several systems on the same hardware.')], 0)

S('b', '', '汽車的安全氣袋系統在偵測到撞擊後，要在極短時間內打開氣袋。這屬於哪種處理模式？', 'A car airbag system must open the airbag within a very short time after detecting a crash. Which processing mode is this?',
  [('成批處理', 'Batch processing', '成批處理會累積數據後才處理，不能即時回應。', 'Batch processing waits to collect data first, so it cannot respond at once.'),
   ('實時處理', 'Real-time processing', OK + '輸入後立即處理並作出反應；不需要網絡。', OKE + 'Input is processed and acted on at once; no network is needed.'),
   ('分布式處理', 'Distributed processing', '分布式處理需要網絡連接多部電腦。', 'Distributed processing needs a network of computers.'),
   ('虛擬化', 'Virtualisation', '虛擬化與即時反應無關。', 'Virtualisation has nothing to do with responding at once.')], 1)

S('b', '〔2019 1B Q1(a)〕', '演唱會門票網站讓數以千計的用戶同時選位及購票，並即時更新剩餘座位。這主要屬於哪種處理模式？', 'A concert ticket website lets thousands of users choose seats and buy tickets at the same time, updating available seats at once. Which processing mode is this mainly?',
  [('網上互動處理', 'Online interactive processing', OK + '多名用戶同時使用，系統即時回應每個要求。', OKE + 'Many users use it at once and the system responds to each request immediately.'),
   ('成批處理', 'Batch processing', '成批處理不會即時更新座位。', 'Batch processing would not update seats at once.'),
   ('並行式處理', 'Parallel processing', '並行式處理指同一部電腦內多個處理器同時運算。', 'Parallel processing means several processors in one machine working at once.'),
   ('虛擬化', 'Virtualisation', '虛擬化與用戶同時購票無關。', 'Virtualisation has nothing to do with users buying at once.')], 0)

S('b', '〔2023 1A Q3〕', '下列有關分布式處理的描述，哪項正確？', 'Which of the following about distributed processing is correct?',
  [('由網絡連接的多部電腦分擔同一項工作', 'Several computers connected by a network share the same job', OK + '分布式處理必須依賴網絡。2019 年只有 30% 考生答對同類題目。', OKE + 'Distributed processing must rely on a network. Only 30% of candidates answered a similar question correctly in 2019.'),
   ('只可以在一部沒有網絡的電腦上運行', 'It can only run on a computer without a network', '分布式處理必須有網絡。', 'Distributed processing must have a network.'),
   ('是同一部電腦內多個核心同時運算', 'It is several cores in one computer working at once', '這是並行式處理。', 'This is parallel processing.'),
   ('是累積數據後一次過處理', 'It processes data in one go after collecting it', '這是成批處理。', 'This is batch processing.')], 0)

CB('b', '〔2025 1A Q13〕', 'all3', [1, 2], '下列哪些是虛擬化的應用？', 'Which of the following are applications of virtualisation?',
   [('在同一部實體伺服器上運行多部虛擬伺服器', 'Running several virtual servers on one physical server', '正確。2025 年同類題目只有 52% 考生答對。', 'Correct. Only 52% of candidates answered a similar question correctly in 2025.'),
    ('在 macOS 內以虛擬機器運行 Windows', 'Running Windows in a virtual machine on macOS', '正確。', 'Correct.'),
    ('把檔案壓縮以節省儲存空間', 'Compressing files to save storage space', '錯誤：這是檔案壓縮實用程式的工作。', 'Incorrect: this is done by a file-compression utility.')])

S('b', '', '學校把全校電腦的系統更新安排在深夜以成批處理進行。這樣做的主要好處是甚麼？', 'A school schedules system updates for all its computers as a batch job late at night. What is the main benefit?',
  [('善用非繁忙時段的系統資源，不影響日間使用', 'System resources are used in off-peak hours without affecting daytime use', OK, OKE.rstrip()),
   ('每部電腦都可以即時看到更新結果', 'Every computer sees the results immediately', '成批處理不是即時處理。', 'Batch processing is not immediate.'),
   ('不需要操作系統', 'No operating system is needed', '更新仍需操作系統。', 'Updates still need an operating system.'),
   ('可以減少網絡保安風險', 'It reduces network security risks', '安排時間與保安風險無直接關係。', 'Scheduling has no direct link to security risks.')], 0)

S('b', '〔2023 1B Q1(c)(ii)〕', '子晴下載了一個軟件，但安裝時顯示錯誤，硬碟的可用空間亦足夠。最可能的原因是甚麼？', 'Tsz-ching downloads some software, but installation fails although there is enough disk space. What is the most likely reason?',
  [('與操作系統不兼容', 'It is not compatible with the OS', OK + '答案要寫「操作系統」，只寫「系統」在公開試不給分。', OKE + 'The answer must say "operating system"; just "system" scores no marks.'),
   ('顯示器的解像度太低', 'The monitor resolution is too low', '顯示器解像度一般不會令安裝失敗。', 'Monitor resolution does not usually stop installation.'),
   ('鍵盤沒有連接', 'The keyboard is not connected', '鍵盤與安裝是否成功無關。', 'The keyboard has nothing to do with installation.'),
   ('ROM 的容量太小', 'The ROM is too small', '軟件不會安裝到 ROM。', 'Software is not installed in ROM.')], 0)

S('b', '', '下列哪個操作系統主要用於智能手機？', 'Which of the following operating systems is mainly used on smartphones?',
  [('Android', 'Android', OK + 'Android、iOS 是流動操作系統。', OKE + 'Android and iOS are mobile operating systems.'),
   ('Windows Server', 'Windows Server', 'Windows Server 用於伺服器。', 'Windows Server is for servers.'),
   ('macOS', 'macOS', 'macOS 用於蘋果的桌上及筆記型電腦。', 'macOS is for Apple desktops and laptops.'),
   ('Microsoft Excel', 'Microsoft Excel', 'Excel 是應用軟件，不是操作系統。', 'Excel is application software, not an operating system.')], 0)


S('b', '', '下列哪個實用程式可以修正硬碟上檔案系統的邏輯錯誤？', 'Which utility program can fix logical errors in the file system on a hard disk?',
  [('磁碟掃描', 'Disk scan', OK, OKE.rstrip()),
   ('檔案壓縮', 'File compression', '檔案壓縮用來縮小檔案。', 'File compression makes files smaller.'),
   ('磁碟重組', 'Disk defragmentation', '磁碟重組只把分散的數據存到連續位置。', 'Defragmentation only moves scattered data into continuous locations.'),
   ('系統監察', 'System monitor', '系統監察只顯示資源使用情況。', 'A system monitor only shows resource usage.')], 0)

S('b', '', '下列哪項是<b>並行式處理</b>？', 'Which of the following is <b>parallel processing</b>?',
  [('同一部電腦內多個處理器同時處理不同指令', 'Several processors in one computer process different instructions at the same time', OK, OKE.rstrip()),
   ('由網絡連接的多部電腦分擔同一項工作', 'Several computers linked by a network share one job', '這是分布式處理。', 'This is distributed processing.'),
   ('把工作累積後一次過處理', 'Jobs are collected and processed in one go', '這是成批處理。', 'This is batch processing.'),
   ('在一部伺服器上運行多部虛擬機器', 'Several virtual machines run on one server', '這是虛擬化。', 'This is virtualisation.')], 0)

S('b', '', '學生把 200 張相片傳送給老師前先以 ZIP 壓縮。下列哪項是使用壓縮實用程式的主要好處？', 'A student compresses 200 photos with ZIP before sending them to a teacher. What is the main benefit of the compression utility?',
  [('可以把多個檔案合成一個檔案，方便傳送', 'Many files are combined into one file, which is easier to send', OK + '相片已經是 JPG 壓縮格式，ZIP 不會令檔案大幅縮小，但方便傳送。', OKE + 'The photos are already compressed JPGs, so ZIP will not shrink them much, but sending is easier.'),
   ('相片的解像度會提高', 'The photo resolution increases', '壓縮不會提高解像度。', 'Compression does not raise resolution.'),
   ('可以清除相片中的病毒', 'Viruses in the photos are removed', '壓縮不會清除病毒。', 'Compression does not remove viruses.'),
   ('檔案大小一定會減少一半以上', 'The file size always drops by more than half', 'JPG 已經壓縮過，再壓縮效果不大。', 'JPGs are already compressed, so compressing again has little effect.')], 0)

S('b', '', '學校伺服器要讓數百名學生同時登入及存取檔案。下列哪類操作系統最適合？', 'A school server must let hundreds of students log in and access files at the same time. Which kind of operating system is most suitable?',
  [('多用戶的網絡操作系統', 'A multi-user network OS', OK + '例如 Linux 或 Windows Server。', OKE + 'e.g. Linux or Windows Server.'),
   ('流動操作系統', 'A mobile OS', '流動操作系統是為單一用戶的手機設計。', 'A mobile OS is designed for a single user\'s phone.'),
   ('試算表軟件', 'Spreadsheet software', '試算表軟件是應用軟件。', 'Spreadsheet software is application software.'),
   ('驅動程式', 'A driver program', '驅動程式只負責與硬件溝通。', 'A driver only communicates with hardware.')], 0)

# ============================ 輸出 ============================
cnt = {}
out = []
for qd in QS:
    t = qd['topic']; cnt[t] = cnt.get(t, 0) + 1
    o = {'id': 'B-%s-%02d' % (t, cnt[t]), 'topic': t, 'src': qd['src'], 'unit': 'B'}
    for k in ('ans', 'fmt', 'truth'):
        if k in qd: o[k] = qd[k]
    o['zh'] = qd['zh']; o['en'] = qd['en']
    out.append(o)
head = '''/* 必修 B 電腦系統基礎：MC 題庫（%d 題，不分難度）
   由 tools/build_b.py 產生，計算題經程式核對。欄位與 questions-c.js 相同。 */
window.QBANK = window.QBANK || [];
window.QBANK.push(
''' % len(out)
open(sys.argv[1], 'w', encoding='utf-8').write(head + ',\n'.join(json.dumps(o, ensure_ascii=False, separators=(',', ':')) for o in out) + '\n);\n')
print(len(out), cnt, file=sys.stderr)
