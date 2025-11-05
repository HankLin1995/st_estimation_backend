# 更新日誌

## [1.0.0] - 2025-11-05

### 新增功能
- ✅ 完整的 Projects CRUD API
- ✅ 完整的 Coordinates CRUD API
- ✅ SQLite 資料庫支援（可擴展至其他資料庫）
- ✅ Docker 與 docker-compose 部署支援
- ✅ 完整的單元測試（15 個測試，100% 通過）
- ✅ API 自動文檔（Swagger UI / ReDoc）
- ✅ CORS 中介軟體
- ✅ 健康檢查端點

### 技術規格
- FastAPI 0.104.1
- SQLAlchemy 2.0.23
- Pydantic 2.5.0
- Python 3.11

### 程式碼品質
- ✅ 符合 SQLAlchemy 2.0 標準
- ✅ 符合 Pydantic V2 標準
- ✅ 使用 FastAPI lifespan events
- ✅ 無 deprecation warnings
- ✅ 模組化架構（每個實體獨立資料夾）

### 測試
- 15 個單元測試全部通過
- Docker 測試環境配置完成
- 測試執行腳本（Windows/Linux）

### 文件
- README.md - 專案說明與使用指南
- database.md - 資料庫 Schema 定義
- design.md - 設計原則
- TEST_RESULTS.md - 測試結果報告
