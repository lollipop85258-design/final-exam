# AI 校園餐廳評論分析

同學輸入對校園餐廳的評論後，系統透過 AI 分析餐廳、評分與情緒並存入 SQLite 資料庫，同時提供各餐廳統計排行。

## 執行步驟

1. 安裝套件：
   ```bash
   pip install -r requirements.txt

## 系統架構

- `config.py`：設定層（餐廳清單、情緒清單、字數上限、模型名稱、資料庫檔名）
- `ai_parser.py`：AI 呼叫與解讀層（讀取 API key、呼叫 Groq、解析回覆與提供假 AI）
- `repository.py`：資料層（所有 SQLite 建表、新增評論與統計查詢 SQL）
- `service.py`：應用邏輯層（輸入驗證、錯誤訊息、預設值、平均取位與排序規則）
- `app.py`：介面層（Gradio 網頁介面與事件綁定）