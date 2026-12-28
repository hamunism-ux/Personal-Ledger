# 更新紀錄

每個版本都對應 GitHub 上的一個 commit（舊版本列在下方，新版本的 commit 訊息以版本號開頭），可以隨時回到那一版。
版本號規則：中間的數字＋1 是新功能或行為改變，最後的數字＋1 是修正或小調整。

## 怎麼回到某個版本

跟 Claude 說「回到 v1.12.0」，或自己執行 `python3 tools/release.py rollback v1.12.0 "原因"`。
回溯會把 App 的檔案換回那一版，再當成一個**新版本**發出去：手機會像平常一樣自動更新，歷史不會被刪掉，之後也能再回來。

回溯只影響 App 本身，要注意兩件事：
- **帳本資料**在 Google 試算表，不跟著回去。要還原資料，用試算表的「檔案 → 版本記錄」。
- **後端** `Code.gs` 在 Apps Script，不在這個儲存庫。標了「需要更新後端」的版本，回到它之前的版本時，後端通常不用動（新後端相容舊 App）；若要連後端一起回去，在 Apps Script 的「部署 → 管理部署作業」選舊的部署版本。有些後端升級（例如分類改名）已經改過試算表的資料，退回後端也不會復原。

## v1.37.4 — 2026-12-28

- 家用那一項預算改稱「家庭生活費」
- build `61097a01`

## v1.37.3 — 2026-12-28

- 統計總計的進度條不畫線
- build `1b55a666`

## v1.37.2 — 2026-12-28

- 統計總計的進度條加回一條線，標出今天的日期位置
- build `a384230a`

## v1.37.1 — 2026-12-28

- 統計總計改回一條進度條；今天的線只留在生活費
- build `2c50a80c`

## v1.37.0 — 2026-12-28

- 統計進度條改版：黑線一律是今天的日期位置；固定開銷與日常花費分開顯示，超出預算不再用黑線標示
- build `5fe50f53`

## v1.36.1 — 2026-12-28

- 檢視連結完全不顯示專項帳，也拿掉「含專項」勾選
- 需要更新後端：檢視連結不再送出專項資料（選擇性更新）
- build `6ddb8162`

## v1.36.0 — 2026-12-28

- 固定預算新增「房租細項」：可設幾個月繳一次、租期與最晚繳交日；該繳的那個月在記一筆上方提醒，一鍵帶入並自動攤提
- build `11091c63`

## v1.35.1 — 2026-12-28

- 記帳設定精簡：「預算」改稱「固定預算」，細項按鈕只顯示名稱與金額
- build `ac44b1da`

## v1.35.0 — 2026-12-28

- 帶入家庭生活費時，紀錄名稱與轉帳備註相同（繁體）；新舊名稱都認得出這個月是否記過
- build `737d6a99`

## v1.34.0 — 2026-12-28

- 三個細項重新排版（一張摘要卡＋一張清單）；基本費帶入時進位到百元；「旅程」改稱「設定旅行期間」
- build `9d5dad78`

## v1.33.0 — 2026-12-28

- 細項可設開始與結束月份，到了那個月金額自動改變，並先顯示之後的金額
- build `588a6f10`

## v1.32.0 — 2026-12-28

- 修正細項按鈕在寬螢幕的排版；家庭生活費細項可記支出日期，並有轉帳備註（自動帶日期區間、簡體）一鍵複製
- build `19a0bef1`

## v1.31.0 — 2026-12-28

- 「每月固定支出」改名並移除重複的細項按鈕；每月固定的生活費改稱「家庭生活費」，記帳設定新增「家庭生活費細項」
- 需要更新後端：檢視連結不再送出任何細項與附件（選擇性更新）
- build `1aa33c6c`

## v1.30.0 — 2026-12-28

- 「基本費細項」「個人社保成本細項」改成醒目的大按鈕；細項裡可附加圖片、PDF 與連結，PDF 直接在 App 裡看
- 需要更新後端：附加檔案需要（存在試算表 Files 分頁）；只用連結可不更新
- build `49746c1a`

## v1.29.0 — 2026-12-28

- 新增「記帳設定」分頁（預算、計算方式、匯率）；專項帳移到統計頁最下面；右上角齒輪只留系統與開發相關設定
- build `39d2b5ac`

## v1.28.0 — 2026-12-28

- 明細分頁壓縮：一筆一行、同一天只寫一次日期，篩選收進按鈕，一屏可看的筆數約多一倍；修正往下捲時搜尋列的位置
- build `d93b5913`

## v1.27.1 — 2026-12-28

- 個人社保成本記帳時帶入的金額進位到百元，明細仍顯示精確數字
- build `d45a3668`

## v1.27.0 — 2026-12-28

- 個人社保成本明細可記金流：付出、領回、不算成本與每月幾日，自動算出每月實質成本；明細可用「貼上匯入」一次帶入
- 需要更新後端：分享連結不再送出基本費與社保明細（選擇性更新）
- build `402a8ad6`

## v1.26.0 — 2026-12-28

- 「社保(扣除醫保、公積金)」改稱「個人社保成本」，並新增成本明細：可逐項計入或扣除，記帳時帶入合計
- build `61a89851`

## v1.25.0 — 2026-12-28

- 統計頁精簡：淨支出與年度預算合併成一張卡，金額只出現一次，說明改成一行一個數字
- build `c61aa612`

## v1.24.0 — 2026-12-28

- 設定頁重新設計：分組清單、左邊名稱右邊數值，改了就自動儲存；修正日期欄在 iPhone 上超出畫面
- build `d9f9ddf1`

## v1.23.1 — 2026-12-28

- 統計頁摘要精簡：不再重複列出支出，有補貼時才顯示「已扣補貼」
- build `707c6f11`

## v1.23.0 — 2026-12-28

- 記一筆畫面重新設計：深色只留給「記入」，選取狀態改淡綠底，金額與品項合成一張卡，每月固定獨立一區不再被切掉
- build `d2950f4b`

## v1.22.0 — 2026-12-28

- 基本費明細重新設計：合計在最上面，平常是清楚的清單，點一項才展開修改；入口改成醒目的按鈕
- build `0d9fa5c2`

## v1.21.3 — 2026-12-28

- 統計頁「調整預算」移到「各項參考」右邊，改成醒目的按鈕
- build `9adca222`

## v1.21.2 — 2026-12-28

- AI 記帳：輸入框不再顯示提示文字
- build `418f7b8b`

## v1.21.1 — 2026-12-28

- 手動記一筆：「買了什麼」欄位不再顯示提示文字
- build `85b3bdf4`

## v1.21.0 — 2026-12-28

- 專項頁的金額平常模糊，點一下才顯示；離開頁面或切到別的 App 會自動蓋回
- build `d97d59b2`

## v1.20.0 — 2026-12-28

- 記一筆畫面精簡：「支出／補貼」與「常規帳」收進最下面的「更多」；選了補貼或專項時金額下方才出現提示，記完自動回到支出
- build `bd765c68`

## v1.19.1 — 2026-12-28

- 修正：v1.19.0 的「專項」頁打不開（改版時誤刪了那一頁的程式），已復原；帳目資料不受影響
- build `af319457`

## v1.19.0 — 2026-12-28

- 預算編輯重新設計：上方看全年合計與分布，金額直接改、旁邊對照實際花費，其他設定點開才出現；沒存的修改會保留。設定新增「開發備註」
- 需要更新後端：開發備註不隨檢視連結送出
- build `0336f393`

## v1.18.0 — 2026-12-27

- 預算歸屬新規則（試算模式）：旅程、大額詢問、記帳時顯示「算進哪一項」；旅行與機動費用不再比時間進度。按啟用前統計照舊
- 需要更新後端：upgradeV8：Records 加「歸屬」「旅程」兩欄、新增 Trips 分頁
- build `ee02f1e3`

## v1.17.1 — 2026-12-14

- 統計頁的年度預算預設顯示「本月」，每次打開統計都從本月看起
- build `17d9bf04`

## v1.17.0 — 2026-12-12

- 設定頁加「查看版本紀錄」；公開程式碼移除個人預設資料（基本費清單、預算金額），改由後端寫進試算表
- 需要更新後端：upgradeV7：沒有基本費明細時寫入初始清單
- build `14cc7c0f`

## v1.16.1 — 2026-12-12

- 發版工具改用 commit 對應版本（不靠遠端標籤）；更新紀錄補上 v1.16.0 的 commit
- build `77cd4f32`

## v1.16.0 — 2026-12-12

- 版本管理：每版有版本號與 git 標籤、CHANGELOG 更新紀錄、發版／回溯工具；設定頁顯示版本號與更新紀錄連結
- build `9a27c5e0` · commit [`4d88289`](https://github.com/hamunism-ux/Personal-Ledger/commit/4d88289)

## v1.15.0 — 2026-12-12

- 基本費明細分類別：預設「一般」與「訂閱服務費」，各自小計；可新增類別、把項目移到別的類別
- build `22ee9304` · commit [`ccefa15`](https://github.com/hamunism-ux/Personal-Ledger/commit/ccefa15)

## v1.14.1 — 2026-12-12

- 修正每月固定那排被撐開：基本費明細連結移出可橫滑的區塊，chip 不再被拉高
- build `722e94e2` · commit [`1b4e42a`](https://github.com/hamunism-ux/Personal-Ledger/commit/1b4e42a)

## v1.14.0 — 2026-12-12

- 基本費明細：可新增／刪除項目、金額、幣別、支付方式；帶入基本費時用明細合計
- build `f0925303` · commit [`821d694`](https://github.com/hamunism-ux/Personal-Ledger/commit/821d694)

## v1.13.2 — 2026-12-03

- 預算正常進度改為按天計：每月固定開銷只算過完的月份＋本月已付，不再月初就把整月算成應花
- build `951d8abb` · commit [`7b01700`](https://github.com/hamunism-ux/Personal-Ledger/commit/7b01700)

## v1.13.1 — 2026-11-18

- 預算總進度條分兩段：固定開銷（灰）與其他（綠），並標出金額
- build `e17eb981` · commit [`a9a49fc`](https://github.com/hamunism-ux/Personal-Ledger/commit/a9a49fc)

## v1.13.0 — 2026-11-18

- 新增子分類「家庭人情／小荷包注資」（算進生活費）；輸入「小荷包」自動歸類
- 需要更新後端：upgradeV6：分類表加「小荷包注資」
- build `5c4c1c81` · commit [`9f6dc58`](https://github.com/hamunism-ux/Personal-Ledger/commit/9f6dc58)

## v1.12.0 — 2026-11-18

- 檢視模式：用檢視密鑰的連結只看統計頁、不能修改；設定頁可分享／換新檢視連結
- 需要更新後端：檢視密鑰 api_viewToken、密鑰不再隨資料送出
- build `f61e2101` · commit [`e66766c`](https://github.com/hamunism-ux/Personal-Ledger/commit/e66766c)

## v1.11.1 — 2026-11-18

- 預算卡：一律顯示與正常進度的差額，不再顯示「剛好在進度上」
- build `741b3004` · commit [`55b442e`](https://github.com/hamunism-ux/Personal-Ledger/commit/55b442e)

## v1.11.0 — 2026-11-18

- 預算設定新增「對應總覽」：結構圖（每個預算項目包含哪些分類）與逐一調整
- build `c215e997` · commit [`6faa887`](https://github.com/hamunism-ux/Personal-Ledger/commit/6faa887)

## v1.10.2 — 2026-11-18

- 統計頁上方摘要改為精簡版：淨支出＋一行日均／月均／本月／上月
- build `fd9ff02c` · commit [`ec74d36`](https://github.com/hamunism-ux/Personal-Ledger/commit/ec74d36)

## v1.10.1 — 2026-11-18

- 每月圖表：本年度月份不足 12 個時補上年度月份作對照；最外層底色改為封面色（處理 iOS 狀態列灰霧）
- build `8184efb3` · commit [`0886f0b`](https://github.com/hamunism-ux/Personal-Ledger/commit/0886f0b)

## v1.10.0 — 2026-11-18

- 預算卡：不再顯示「還剩」，改為與正常進度比較（省下／多花多少）
- build `5dbfece8` · commit [`5c8aa22`](https://github.com/hamunism-ux/Personal-Ledger/commit/5c8aa22)

## v1.9.4 — 2026-11-18

- 預算「本月」：註明不含按年計的項目，並顯示它們本月花了多少
- build `0fad5228` · commit [`ccd5f5e`](https://github.com/hamunism-ux/Personal-Ledger/commit/ccd5f5e)

## v1.9.3 — 2026-11-18

- 統計期間選單：年度後面標出起訖月份，例如 2027 年度（2026.11-2027.11）
- build `ad29aabb` · commit [`884a28e`](https://github.com/hamunism-ux/Personal-Ledger/commit/884a28e)

## v1.9.2 — 2026-11-18

- 彈出面板更好關：右上角關閉鈕、往下拉關閉、上方留出狀態列以下的可點區域
- build `430552c5` · commit [`5bc9414`](https://github.com/hamunism-ux/Personal-Ledger/commit/5bc9414)

## v1.9.1 — 2026-11-18

- 年度起算日預設改為 11/1（到隔年 10/31），與月份對齊
- build `630566aa` · commit [`683a0fc`](https://github.com/hamunism-ux/Personal-Ledger/commit/683a0fc)

## v1.9.0 — 2026-11-18

- 年度改為每年 11/18 起算（可在設定調整）；預算各項可點進去看分類方式與算進來的紀錄
- 需要更新後端：年度定義 fy_()（問帳本用）
- build `bb3aea73` · commit [`b77d90a`](https://github.com/hamunism-ux/Personal-Ledger/commit/b77d90a)

## v1.8.3 — 2026-11-01

- 刪除提示只顯示「已刪除」
- build `6022d23d` · commit [`325ea1f`](https://github.com/hamunism-ux/Personal-Ledger/commit/325ea1f)

## v1.8.2 — 2026-11-01

- AI 記帳：解析中改為跳動點點，不讀秒；確定記入時加上「已記」印章回饋
- build `cc3e4900` · commit [`192e565`](https://github.com/hamunism-ux/Personal-Ledger/commit/192e565)

## v1.8.1 — 2026-11-01

- 預算全年推估改與進度線同一基準（實花÷應花×全年預算），避免 bar 未過線卻說會超出
- build `9aedc5cf` · commit [`3dd31f6`](https://github.com/hamunism-ux/Personal-Ledger/commit/3dd31f6)

## v1.8.0 — 2026-11-01

- 自動更新：以 version.json 檢查版本，不同就清快取重新載入；App 殼改為先快取後背景更新
- build `f2838229` · commit [`7b3e511`](https://github.com/hamunism-ux/Personal-Ledger/commit/7b3e511)

## v1.7.1 — 2026-11-01

- 預設預算：社保金額調整
- 需要更新後端：upgradeV5：社保改名與金額調整
- build `a0c9a8ee` · commit [`c17b0d3`](https://github.com/hamunism-ux/Personal-Ledger/commit/c17b0d3)

## v1.7.0 — 2026-10-31

- 簡體聽寫自動轉繁體；AI 解析修正同音錯字
- build `3a5317f5` · commit [`f99c7c9`](https://github.com/hamunism-ux/Personal-Ledger/commit/f99c7c9)

## v1.6.2 — 2026-10-31

- AI 記帳改回與手動一致的淺色風格；AI 解析的今天改用手機日期
- build `eef22e81` · commit [`11998cb`](https://github.com/hamunism-ux/Personal-Ledger/commit/11998cb)

## v1.6.1 — 2026-10-31

- AI 記帳：幣別選擇、極簡文案、深色面板風格
- build `7072eca7` · commit [`30deb4e`](https://github.com/hamunism-ux/Personal-Ledger/commit/30deb4e)

## v1.6.0 — 2026-10-31

- 記一筆分成 AI 記帳／手動兩個模式；AI 解析顯示耗時
- build `5badebd6` · commit [`82d8583`](https://github.com/hamunism-ux/Personal-Ledger/commit/82d8583)

## v1.5.4 — 2026-10-31

- 本機解析：拆開黏在一起的多筆、單獨 $ 視為人民幣
- build `308120bb` · commit [`90642a3`](https://github.com/hamunism-ux/Personal-Ledger/commit/90642a3)

## v1.5.3 — 2026-10-31

- 剛開啟時自動套用新版本；回到前景時檢查更新
- build `66f803e9` · commit [`00e0b6b`](https://github.com/hamunism-ux/Personal-Ledger/commit/00e0b6b)

## v1.5.2 — 2026-10-31

- 設定加「檢查更新」
- build `db73c16b` · commit [`5bc5678`](https://github.com/hamunism-ux/Personal-Ledger/commit/5bc5678)

## v1.5.1 — 2026-10-31

- 修正：手機端放行 api_parse
- build `bad57725` · commit [`b5fade7`](https://github.com/hamunism-ux/Personal-Ledger/commit/b5fade7)

## v1.5.0 — 2026-10-31

- AI 記帳：一句話（語音）解析成多筆，確認後記入
- 需要更新後端：api_parse（AI 記帳）
- build `560282c5` · commit [`9156877`](https://github.com/hamunism-ux/Personal-Ledger/commit/9156877)

## v1.4.0 — 2026-10-31

- Agent 連結自動連線；Agent 密鑰登入時收起刪除與管理功能
- 需要更新後端：Agent 密鑰（makeAgentToken）
- build `9ebac111` · commit [`e5810a3`](https://github.com/hamunism-ux/Personal-Ledger/commit/e5810a3)

## v1.3.0 — 2026-10-28

- 分類改用線條小圖示
- build `fc78b5af` · commit [`c083020`](https://github.com/hamunism-ux/Personal-Ledger/commit/c083020)

## v1.2.3 — 2026-10-28

- 明細不再顯示每月合計
- build `57011d5e` · commit [`5301305`](https://github.com/hamunism-ux/Personal-Ledger/commit/5301305)

## v1.2.2 — 2026-10-28

- 設定頁顯示 App 版本
- build `8b696551` · commit [`fbbfc73`](https://github.com/hamunism-ux/Personal-Ledger/commit/fbbfc73)

## v1.2.1 — 2026-10-28

- 移除餐飲的外賣子分類
- build `392b7dc8` · commit [`61ca90c`](https://github.com/hamunism-ux/Personal-Ledger/commit/61ca90c)

## v1.2.0 — 2026-10-28

- 外賣改為標籤；餐飲依時間自動選早午晚餐
- build `196a7894` · commit [`9ebcfe1`](https://github.com/hamunism-ux/Personal-Ledger/commit/9ebcfe1)

## v1.1.0 — 2026-10-28

- 記一筆頁面縱向壓縮：整張表單在一個手機畫面內
- build `f7d64b37` · commit [`fbe7f63`](https://github.com/hamunism-ux/Personal-Ledger/commit/fbe7f63)

## v1.0.0 — 2026-10-28

- 記帳本 PWA：本地優先介面，透過 Apps Script 同步到 Google 試算表
- build `23e5030f` · commit [`73d7132`](https://github.com/hamunism-ux/Personal-Ledger/commit/73d7132)
