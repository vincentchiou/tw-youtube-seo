# Changelog / 更新日誌

所有關於 `tw-youtube-seo` 的重要變更皆記錄於此。

---

## [v1.3.0] - 2026-12-03

### Added & Changed
- **封面生圖雙引擎容災**：當雲端 `image-generator` 回報 `HTTP 503` 時，自動切換本機 Pillow + NumPy 多字體合成管線（標楷體＋3D 擠出立體粗黑體＋細黑體＋3D 公仔去背），確保 100% 零錯字交付。
- **確定性驗證閘門 (`scripts/verify_seo_pack.py`)**：導入 SpaceX `pstack` 檢查器思維，自動驗證 YouTube Chapters（`00:00` 起頭、≥3 個時間碼、嚴格遞增、間隔 `≥10s`、不超過影片總長）與 `#Hashtag` 數量規範。
- **Stage 5 升級為「多字體整合生圖」**：生圖時直接將繁體中文封面大字與場景光影一併渲染，並混搭多種不同字體風格（超粗立體幾何黑體、手寫刷筆字、俐落圓體／無襯線體），大幅提升雜誌級視覺張力與質感。

---

## [v1.2.0] - 2026-12-03

### Changed
- **Stage 5 升級為預設自動必做**：只要呼叫 `/tw-youtube-seo`，即自動同步產出「SEO 資訊欄打包」與「含主角公仔情境之 A4 橫式吸睛封面照」，不須額外提醒。

---

## [v1.1.0] - 2026-12-03

### Added
- **Stage 5｜高點擊 YouTube 吸睛封面照設計**：新增 A4 橫式 (`1.414:1`) 與 `16:9` 雙規格規範，支援以 `source/` 講者 3D 公仔作為參考主角生成情境底圖，再以高對比 `Microsoft JhengHei` 繁中大字疊加（徹底防 AI 生字亂碼）。

---

## [v1.0.0] - 2026-12-03

### Added
- **初版發佈 `SKILL.md`**：定義台灣繁體中文 YouTube SEO 四階段自動化打包管線。
- **時間碼位移校準鐵律**：支援自動計算 `tw-ai-video-editor` 拆條起訖點與 `intro-outro-master` 片頭／章節卡位移秒數（`+8s`）。
- **五大上架要素規範**：含 3 組風格 SEO 標題、200 字內摘要重點、簡短一句話 `00:00` 章節段落、Tags 與 3–5 個 `#Hashtag`。
- **完整發佈文件與圖文說明書**：建立 `README.md`、`CHANGELOG.md`、`LICENSE` (MIT) 與 `tw-youtube-seo_使用說明書.docx`，並同步登錄至 `skills/LIST.md`。
