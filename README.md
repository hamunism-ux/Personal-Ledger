# 記帳本 · Personal Ledger

本地優先的個人記帳 PWA。資料存在自己的 Google 試算表，透過 Apps Script 同步；
介面與帳本快取都在手機上，打開即用、離線也能記，連線後自動補送。

這個儲存庫只放前端（`index.html`、`sw.js`、`manifest.webmanifest`、圖示）。
後端 `Code.gs` 與 `Index.html` 貼在試算表的 Apps Script 專案裡；
網址與密鑰只存在使用者的裝置上，不在這裡。

## 版本與回溯

- 每次上線都用 `tools/release.py` 發版：自動給版本號（如 `v1.16.0`）、commit 訊息以版本號開頭、寫進 [CHANGELOG.md](CHANGELOG.md)，手機會自動更新到新版。
- 要回到某一版：`python3 tools/release.py rollback v1.12.0 "原因"`。舊版內容會當成新版本發出，歷史保留。
- App 設定頁的「App 版本」顯示目前版本號，旁邊可以點「更新紀錄」。
- 帳本資料不在這裡（在 Google 試算表，用試算表的版本記錄還原）；後端 `Code.gs` 也不在這裡（在 Apps Script，用「管理部署作業」選舊版）。
