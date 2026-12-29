# 二手教科書刊登

    pip install -r requirements.txt
    export GROQ_API_KEY=你的金鑰      # Windows PowerShell: $env:GROQ_API_KEY="..."
    python app.py

不連網測試：設定環境變數 `USE_FAKE_AI=1` 後執行 `python app.py`。
假 AI 只認得「微積分、Python、管理、通識」這幾個關鍵字。

## 系統架構

| 檔案 | 職責 | 內容 |
| --- | --- | --- |
| `config.py` | 設定 | 類別與書況清單、字數上限、價格範圍、模型名稱、資料庫檔名 |
| `ai.py` | AI 呼叫與解讀 | 讀取 API key、呼叫 Groq、把回覆整理成欄位、假的 AI |
| `db.py` | 資料 | 所有 SQL：建表、新增、查詢、標記售出 |
| `service.py` | 應用邏輯 | 輸入與欄位檢查、顯示訊息、書況預設值、排序、已售出不能再標記 |
| `app.py` | 介面 | Gradio 畫面 |