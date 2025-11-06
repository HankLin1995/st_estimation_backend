# 資料庫遷移指南

## 變更摘要

### Projects 表變更
1. **移除欄位**: `project_id` (VARCHAR) - 不再需要唯一識別碼
2. **新增欄位**: 
   - `waterway_type` (VARCHAR(100)) - 水路分類
   - `benefit_description` (VARCHAR(500)) - 效益說明
3. **主鍵**: 使用自動遞增的 `id` (INTEGER)

### Coordinates 表變更
1. **外鍵變更**: `project_id` 從 VARCHAR(50) 改為 INTEGER，關聯到 `projects.id`
2. **欄位重命名**:
   - `lat` → `wgs84_lat`
   - `lon` → `wgs84_lng`
3. **移除欄位**: `label`

### 新增 ProjectImages 表
儲存專案相關圖片（近照、遠照、設計圖）

| 欄位 | 類型 | 說明 |
|------|------|------|
| id | INTEGER | 主鍵 |
| project_id | INTEGER | 外鍵 (projects.id) |
| image_type | VARCHAR(20) | 圖片類型: close_up, far, design |
| file_name | VARCHAR(255) | 檔案名稱 |
| file_path | VARCHAR(500) | 檔案路徑 |
| file_data | TEXT | Base64 編碼圖片資料 |
| mime_type | VARCHAR(50) | MIME 類型 |
| file_size | INTEGER | 檔案大小 |
| description | VARCHAR(200) | 圖片說明 |
| created_at | DATETIME | 建立時間 |
| updated_at | DATETIME | 更新時間 |

## 遷移步驟

### 方法 1: 刪除舊資料庫（開發環境）

**⚠️ 警告：此方法會刪除所有現有資料！**

```bash
# 停止服務
docker-compose down

# 刪除資料庫檔案
rm st_estimation_backend/data/app.db

# 重新建立並啟動
docker-compose up -d --build
```

### 方法 2: 手動遷移（保留資料）

如果需要保留現有資料，請執行以下 SQL：

```sql
-- 1. 備份現有資料
CREATE TABLE projects_backup AS SELECT * FROM projects;
CREATE TABLE coordinates_backup AS SELECT * FROM coordinates;

-- 2. 刪除舊表
DROP TABLE coordinates;
DROP TABLE projects;

-- 3. 建立新的 projects 表
CREATE TABLE projects (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    work_place VARCHAR(50),
    work_place2 VARCHAR(50),
    work_manage VARCHAR(50),
    work_station VARCHAR(50),
    work_name VARCHAR(200) NOT NULL,
    work_benefit VARCHAR(50),
    waterway_type VARCHAR(100),
    benefit_description VARCHAR(500),
    work_place_water VARCHAR(50),
    work_place_detail VARCHAR(50),
    work_water_check BOOLEAN DEFAULT 0,
    work_start_date DATETIME,
    work_end_date DATETIME,
    job_length FLOAT,
    job_cost FLOAT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- 4. 遷移 projects 資料（不包含 project_id）
INSERT INTO projects (
    work_place, work_place2, work_manage, work_station, work_name,
    work_benefit, work_place_water, work_place_detail, work_water_check,
    work_start_date, work_end_date, job_length, job_cost, created_at, updated_at
)
SELECT 
    work_place, work_place2, work_manage, work_station, work_name,
    work_benefit, work_place_water, work_place_detail, work_water_check,
    work_start_date, work_end_date, job_length, job_cost, created_at, updated_at
FROM projects_backup;

-- 5. 建立新的 coordinates 表
CREATE TABLE coordinates (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    project_id INTEGER NOT NULL,
    wgs84_lat FLOAT,
    wgs84_lng FLOAT,
    twd97_x FLOAT,
    twd97_y FLOAT,
    "order" INTEGER,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE
);

-- 6. 建立 project_images 表
CREATE TABLE project_images (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    project_id INTEGER NOT NULL,
    image_type VARCHAR(20) NOT NULL,
    file_name VARCHAR(255),
    file_path VARCHAR(500),
    file_data TEXT,
    mime_type VARCHAR(50),
    file_size INTEGER,
    description VARCHAR(200),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE
);

-- 7. 如果需要遷移座標資料（需要建立 project_id 對應關係）
-- 注意：由於 project_id 從 VARCHAR 改為 INTEGER，需要手動對應
-- 這裡假設使用 projects 表的新 id
```

## API 端點變更

### Projects API

#### 建立專案
```
POST /api/projects/
```

**請求 Body (變更)**:
```json
{
  "work_name": "工程名稱",
  "waterway_type": "灌溉渠道",  // 新增
  "benefit_description": "改善灌溉效率，受益農地100公頃",  // 新增
  "work_place": "台北市",
  // ... 其他欄位
  // 移除: project_id
}
```

**回應 (變更)**:
```json
{
  "id": 1,  // 自動遞增的 ID
  "work_name": "工程名稱",
  "waterway_type": "灌溉渠道",
  "benefit_description": "改善灌溉效率，受益農地100公頃",
  // ... 其他欄位
  // 移除: project_id
}
```

#### 取得/更新/刪除專案
```
GET    /api/projects/{id}     // 使用 INTEGER id
PUT    /api/projects/{id}
DELETE /api/projects/{id}
```

### Coordinates API

#### 建立座標
```
POST /api/coordinates/
```

**請求 Body (變更)**:
```json
{
  "project_id": 1,  // INTEGER，關聯到 projects.id
  "wgs84_lat": 25.0330,  // 重命名自 lat
  "wgs84_lng": 121.5654,  // 重命名自 lon
  "twd97_x": 250000.0,
  "twd97_y": 2750000.0,
  "order": 1
  // 移除: label
}
```

#### 取得專案座標
```
GET /api/coordinates/project/{project_id}  // project_id 為 INTEGER
```

### Images API (新增)

#### 建立圖片
```
POST /api/images/
```

**請求 Body**:
```json
{
  "project_id": 1,
  "image_type": "close_up",  // close_up, far, design
  "file_name": "photo.jpg",
  "file_data": "base64_encoded_string...",
  "mime_type": "image/jpeg",
  "file_size": 102400,
  "description": "工程近照"
}
```

#### 取得專案圖片
```
GET /api/images/project/{project_id}
GET /api/images/project/{project_id}?image_type=close_up
```

#### 取得/更新/刪除圖片
```
GET    /api/images/{id}
PUT    /api/images/{id}
DELETE /api/images/{id}
```

## 測試遷移

### 1. 測試專案建立
```bash
curl -X POST "http://localhost:8000/api/projects/" \
  -H "Content-Type: application/json" \
  -d '{
    "work_name": "測試工程",
    "waterway_type": "灌溉渠道",
    "benefit_description": "測試效益說明"
  }'
```

### 2. 測試座標建立
```bash
curl -X POST "http://localhost:8000/api/coordinates/" \
  -H "Content-Type: application/json" \
  -d '{
    "project_id": 1,
    "wgs84_lat": 25.0330,
    "wgs84_lng": 121.5654,
    "twd97_x": 250000.0,
    "twd97_y": 2750000.0,
    "order": 1
  }'
```

### 3. 測試圖片上傳
```bash
curl -X POST "http://localhost:8000/api/images/" \
  -H "Content-Type: application/json" \
  -d '{
    "project_id": 1,
    "image_type": "close_up",
    "file_name": "test.jpg",
    "description": "測試圖片"
  }'
```

## 前端需要的變更

1. **移除 project_id 生成邏輯** - 不再需要 UUID
2. **使用回傳的 id** - API 回傳的 id 用於後續操作
3. **新增水路分類和效益欄位** - 在表單中加入這兩個欄位
4. **更新座標欄位名稱** - lat/lon → wgs84_lat/wgs84_lng
5. **新增圖片上傳功能** - 實作近照、遠照、設計圖上傳

## 注意事項

1. **外鍵關聯**: 所有使用 project_id 的地方現在都關聯到 `projects.id`
2. **級聯刪除**: 刪除專案時會自動刪除相關的座標和圖片
3. **圖片儲存**: 支援 Base64 編碼或檔案路徑兩種方式
4. **圖片類型**: 限制為 close_up (近照)、far (遠照)、design (設計圖)

## 完成檢查清單

- [ ] 備份現有資料庫
- [ ] 停止後端服務
- [ ] 刪除或遷移資料庫
- [ ] 重新建立後端容器
- [ ] 測試 API 端點
- [ ] 更新前端代碼
- [ ] 測試完整流程
