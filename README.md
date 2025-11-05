# 水利工程專案估算系統後端

## 快速開始

### 本地開發

```bash
# 安裝依賴
pip install -r requirements.txt

# 設定環境變數
cp .env.example .env

# 啟動服務
uvicorn app.main:app --reload
```

### Docker 部署

```bash
# 建置並啟動
docker-compose up --build

# 背景執行
docker-compose up -d
```

## API 文件

啟動服務後訪問：
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 測試

### 本地測試
```bash
pytest
```

### Docker 測試

**快速執行（推薦）：**
```bash
# Windows
run_tests.bat

# Linux/Mac
chmod +x run_tests.sh
./run_tests.sh
```

**手動執行：**
```bash
# 使用 docker-compose 執行測試
docker-compose --profile test run --rm test

# 或使用 docker 直接執行
docker build -t st-estimation-test -f Dockerfile.test .
docker run --rm st-estimation-test

# 執行特定測試檔案
docker-compose --profile test run --rm test pytest tests/test_projects.py -v

# 查看詳細輸出
docker-compose --profile test run --rm test pytest -v -s
```

## 專案結構

```
.
├── app/
│   ├── projects/          # 專案實體
│   │   ├── models.py
│   │   ├── schemas.py
│   │   └── routers.py
│   ├── coordinates/       # 座標實體
│   │   ├── models.py
│   │   ├── schemas.py
│   │   └── routers.py
│   ├── database.py        # 資料庫配置
│   └── main.py           # 應用入口
├── tests/                # 測試
├── Dockerfile
├── docker-compose.yml
└── requirements.txt
```
