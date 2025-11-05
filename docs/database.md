# SQLite 資料庫

### 1. projects (專案表)
儲存工程專案的基本資訊。

| 欄位名稱 | 類型 | 說明 |
|---------|------|------|
| id | INTEGER | 主鍵（自動遞增）|
| project_id | VARCHAR(50) | 專案唯一識別碼 |
| work_place | VARCHAR(50) | 縣市別 |
| work_place2 | VARCHAR(50) | 鄉鎮市別 |
| work_manage | VARCHAR(50) | 分處 |
| work_station | VARCHAR(50) | 工作站 |
| work_name | VARCHAR(200) | 工程名稱 |
| work_benefit | VARCHAR(50) | 受益面積 |
| work_place_water | VARCHAR(50) | 水路用地 |
| work_place_detail | VARCHAR(50) | 工程用地 |
| work_water_check | BOOLEAN | 是否需要配合斷水期施工 |
| work_start_date | DATETIME | 最佳施工起始日期 |
| work_end_date | DATETIME | 最佳施工結束日期 |
| job_length | FLOAT | 水路長度 |
| job_cost | FLOAT | 概估經費 |
| created_at | DATETIME | 創建時間 |
| updated_at | DATETIME | 更新時間 |

### 2. coordinates (座標表)
儲存專案的座標資訊。

| 欄位名稱 | 類型 | 說明 |
|---------|------|------|
| id | INTEGER | 主鍵（自動遞增）|
| project_id | VARCHAR(50) | 外鍵（關聯 projects.project_id）|
| lat | FLOAT | 緯度 (WGS84) |
| lon | FLOAT | 經度 (WGS84) |
| twd97_x | FLOAT | TWD97 X 座標 |
| twd97_y | FLOAT | TWD97 Y 座標 |
| label | VARCHAR(50) | 座標標籤 |
| order | INTEGER | 座標順序 |
| created_at | DATETIME | 創建時間 |
