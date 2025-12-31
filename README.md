# ⌨️ 英打測速專家 (Typing Speed Professional)

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python)
![CustomTkinter](https://img.shields.io/badge/GUI-CustomTkinter-blueviolet?style=for-the-badge)
![Manager](https://img.shields.io/badge/Manager-uv-purple?style=for-the-badge)

一個現代化、美觀且功能強大的 Python 打字速度測試應用程式。使用 `Before/After` 的設計思維，將原本簡單的工具升級為專業的練習軟體。

![Screenshot](1.png)
*(請將您的截圖命名為 1.png 並放置於專案根目錄，或更換此處連結)*

## ✨ 主要特色 (Features)

- **🎨 現代化深色介面**：採用 `CustomTkinter` 打造的高質感深色模式，保護眼睛並提供專業氛圍。
- **⚡ 即時色彩回饋**：
  - <span style="color:#2ECC71">**綠色**</span>：輸入正確
  - <span style="color:#E74C3C">**紅色**</span>：輸入錯誤
  - 讓您即時掌握打字準確度，無需等待結束。
- **🏁 自動結束判定**：輸入完最後一個字元自動結算，流暢不卡頓。
- **📊 精準 WPM 計算**：即時計算每分鐘字數 (Words Per Minute)，準確評估您的實力。
- **🌏 繁體中文介面**：全介面在地化，親切易懂。

## 🚀 快速開始 (Quick Start)

本專案使用現代化 Python 套件管理器 **[uv](https://github.com/astral-sh/uv)** 進行管理，確保安裝快速且環境乾淨。

### 1. 安裝環境

如果您尚未安裝 `uv`，請先執行：

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### 2. 取得專案並執行

```bash
# Clone 專案 (如果您是從 GitHub 下載)
git clone https://github.com/your-username/Python-Typing-Speed.git
cd Python-Typing-Speed

# 初始化並執行 (uv 會自動處理虛擬環境與套件安裝)
uv run main.py
```

## 🎮 操作說明

1. **啟動程式**：執行 `uv run main.py`。
2. **準備開始**：視窗會顯示一段英文句子。
3. **進行測驗**：
   - 直接開始打字，計時器會自動啟動。
   - 跟隨上方顯示的文字輸入。
   - **打對變綠，打錯變紅**，請隨時修正。
4. **完成測驗**：打完最後一個字後，系統會自動顯示您的 WPM 成績。
5. **再次挑戰**：點顯「重置」按鈕即可開始新的一局。

## 🛠️ 技術棧

- **Python**: 核心程式語言
- **CustomTkinter**: 現代化 GUI 框架
- **uv**: 極速 Python 套件與專案管理工具

---
<div align="center">
  Made with ❤️ by Python
</div>
