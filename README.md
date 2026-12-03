# 📺 tw-youtube-seo

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Version](https://img.shields.io/badge/Version-1.3.0-brightgreen.svg)](CHANGELOG.md)
[![Platform](https://img.shields.io/badge/Platform-Antigravity%20%7C%20Claude%20Code-orange.svg)]()

> **台灣繁體中文 YouTube SEO 爆款打包大師（Agent Skill）**  
> 專為研習錄影、教學課程、訪談與 AI 科技長片設計：從繁中逐字稿自動校準片頭／章節卡位移時間碼，一次產出「高點擊 SEO 標題、200 字內摘要重點、含時間標記的一句話章節段落、YouTube Tags 關鍵字與 `#Hashtag`」，並歸檔至 `output/<專案資料夾>/`。

---

## ✨ 核心特色

- ⏱️ **精準時間碼位移校準**：自動計入 `intro-outro-master` 片頭與章節卡秒數（例如 `+8s`），確保 `00:00` 到片尾的每一秒都與實際成片完美對齊。
- 🎯 **高張力 SEO 標題三連發**：提供主推薦（痛點／成果）、好奇心與實務派三組標題，前 28 字鎖定手機版黃金可視區。
- 📝 **200 字內精煉摘要**：符合 YouTube 搜尋權重配置，自然嵌入講者、工具與核心價值。
- 🧩 **簡短一句話章節表**：拒絕流水帳，可直接複製貼上 YouTube 資訊欄自動觸發影片分段進度條。
- 🏷️ **金字塔關鍵字與 Hashtag**：精選 12–18 個 Tags 與 3–5 個 `#Hashtag`，最大化長尾搜尋流量。
- 🖼️ **吸睛封面照設計（Stage 5）**：結合 `source/` 主角 3D 公仔情境與**多字體整合生圖**（立體黑體＋手寫刷筆字＋圓體混搭），產出 A4 橫式／16:9 高點擊封面。

---

## 📦 安裝方式 (Installation)

### Antigravity
```bash
git clone https://github.com/vincentchiou/tw-youtube-seo.git C:\Users\%USERNAME%\.gemini\config\skills\tw-youtube-seo
```

### Claude Code
```bash
git clone https://github.com/vincentchiou/tw-youtube-seo.git ~/.claude/skills/tw-youtube-seo
```

---

## 🚀 使用方式

```text
/tw-youtube-seo 請根據逐字稿幫我產出 output/科技教育聊聊天-11511 內三支影片的 SEO 標題、200 字內摘要、章節時間碼、關鍵字與 Hashtag。
```

詳細規範請參閱 [SKILL.md](SKILL.md)。

---

## 📄 授權條款

採用 [MIT License](LICENSE) 開源釋出。
