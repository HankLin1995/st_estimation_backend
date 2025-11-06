# API 使用範例

## 完整工作流程範例

### 1. 建立專案

```python
import requests

# 建立專案
project_data = {
    "work_place": "台北市",
    "work_place2": "信義區",
    "work_manage": "台北分處",
    "work_station": "信義工作站",
    "work_name": "信義區灌溉渠道改善工程",
    "work_benefit": "15.5",
    "waterway_type": "灌溉渠道",
    "benefit_description": "改善灌溉效率，受益農地15.5公頃，提升作物產量約20%",
    "work_place_water": "信義區農田水路",
    "work_place_detail": "已取得並確認妥處",
    "work_water_check": True,
    "work_start_date": "2024-03-01T00:00:00",
    "work_end_date": "2024-11-30T00:00:00",
    "job_length": 850.5,
    "job_cost": 5500000.0
}

response = requests.post(
    "http://localhost:8000/api/projects/",
    json=project_data
)

project = response.json()
project_id = project['id']  # 取得自動生成的 ID
print(f"專案已建立，ID: {project_id}")
```

### 2. 新增座標點

```python
# 新增第一個座標點
coord1 = {
    "project_id": project_id,
    "wgs84_lat": 25.0330,
    "wgs84_lng": 121.5654,
    "twd97_x": 306456.789,
    "twd97_y": 2769321.123,
    "order": 1
}

response = requests.post(
    "http://localhost:8000/api/coordinates/",
    json=coord1
)
print(f"座標 1 已新增: {response.json()}")

# 新增第二個座標點
coord2 = {
    "project_id": project_id,
    "wgs84_lat": 25.0340,
    "wgs84_lng": 121.5664,
    "twd97_x": 306556.789,
    "twd97_y": 2769421.123,
    "order": 2
}

response = requests.post(
    "http://localhost:8000/api/coordinates/",
    json=coord2
)
print(f"座標 2 已新增: {response.json()}")

# 新增第三個座標點
coord3 = {
    "project_id": project_id,
    "wgs84_lat": 25.0350,
    "wgs84_lng": 121.5674,
    "twd97_x": 306656.789,
    "twd97_y": 2769521.123,
    "order": 3
}

response = requests.post(
    "http://localhost:8000/api/coordinates/",
    json=coord3
)
print(f"座標 3 已新增: {response.json()}")
```

### 3. 上傳圖片

```python
import base64

# 讀取並編碼圖片
def encode_image(file_path):
    with open(file_path, 'rb') as f:
        return base64.b64encode(f.read()).decode('utf-8')

# 上傳近照
close_up_data = encode_image('close_up_photo.jpg')
image1 = {
    "project_id": project_id,
    "image_type": "close_up",
    "file_name": "close_up_photo.jpg",
    "file_data": close_up_data,
    "mime_type": "image/jpeg",
    "file_size": len(close_up_data),
    "description": "工程現場近照"
}

response = requests.post(
    "http://localhost:8000/api/images/",
    json=image1
)
print(f"近照已上傳: {response.json()['id']}")

# 上傳遠照
far_data = encode_image('far_photo.jpg')
image2 = {
    "project_id": project_id,
    "image_type": "far",
    "file_name": "far_photo.jpg",
    "file_data": far_data,
    "mime_type": "image/jpeg",
    "file_size": len(far_data),
    "description": "工程現場遠照"
}

response = requests.post(
    "http://localhost:8000/api/images/",
    json=image2
)
print(f"遠照已上傳: {response.json()['id']}")

# 上傳設計圖
design_data = encode_image('design_drawing.png')
image3 = {
    "project_id": project_id,
    "image_type": "design",
    "file_name": "design_drawing.png",
    "file_data": design_data,
    "mime_type": "image/png",
    "file_size": len(design_data),
    "description": "工程設計圖"
}

response = requests.post(
    "http://localhost:8000/api/images/",
    json=image3
)
print(f"設計圖已上傳: {response.json()['id']}")
```

### 4. 查詢專案資料

```python
# 取得專案詳細資料
response = requests.get(f"http://localhost:8000/api/projects/{project_id}")
project = response.json()
print(f"專案名稱: {project['work_name']}")
print(f"水路分類: {project['waterway_type']}")
print(f"效益說明: {project['benefit_description']}")

# 取得專案所有座標
response = requests.get(f"http://localhost:8000/api/coordinates/project/{project_id}")
coordinates = response.json()
print(f"座標數量: {len(coordinates)}")
for coord in coordinates:
    print(f"  座標 {coord['order']}: ({coord['wgs84_lat']}, {coord['wgs84_lng']})")

# 取得專案所有圖片
response = requests.get(f"http://localhost:8000/api/images/project/{project_id}")
images = response.json()
print(f"圖片數量: {len(images)}")
for img in images:
    print(f"  {img['image_type']}: {img['description']}")

# 只取得近照
response = requests.get(
    f"http://localhost:8000/api/images/project/{project_id}",
    params={"image_type": "close_up"}
)
close_ups = response.json()
print(f"近照數量: {len(close_ups)}")
```

### 5. 更新專案資料

```python
# 更新專案資訊
update_data = {
    "job_cost": 6000000.0,  # 更新預算
    "benefit_description": "改善灌溉效率，受益農地15.5公頃，提升作物產量約25%，增加農民收入"
}

response = requests.put(
    f"http://localhost:8000/api/projects/{project_id}",
    json=update_data
)
print(f"專案已更新: {response.json()}")
```

### 6. 查詢專案列表

```python
# 取得所有專案
response = requests.get("http://localhost:8000/api/projects/")
projects = response.json()
print(f"總專案數: {len(projects)}")

# 依縣市篩選
response = requests.get(
    "http://localhost:8000/api/projects/",
    params={"work_place": "台北市"}
)
taipei_projects = response.json()
print(f"台北市專案數: {len(taipei_projects)}")

# 依分處篩選
response = requests.get(
    "http://localhost:8000/api/projects/",
    params={"work_manage": "台北分處"}
)
manage_projects = response.json()
print(f"台北分處專案數: {len(manage_projects)}")

# 分頁查詢
response = requests.get(
    "http://localhost:8000/api/projects/",
    params={"skip": 0, "limit": 10}
)
first_page = response.json()
print(f"第一頁專案數: {len(first_page)}")
```

## 圖片處理範例

### 下載並顯示圖片

```python
import base64
from PIL import Image
import io

# 取得圖片資料
response = requests.get(f"http://localhost:8000/api/images/{image_id}")
image_data = response.json()

# 解碼 Base64 圖片
if image_data['file_data']:
    image_bytes = base64.b64decode(image_data['file_data'])
    image = Image.open(io.BytesIO(image_bytes))
    image.show()
    
    # 或儲存到檔案
    with open(f"downloaded_{image_data['file_name']}", 'wb') as f:
        f.write(image_bytes)
```

### 批次上傳圖片

```python
import os

def upload_images_from_folder(project_id, folder_path, image_type):
    """批次上傳資料夾中的圖片"""
    uploaded = []
    
    for filename in os.listdir(folder_path):
        if filename.lower().endswith(('.jpg', '.jpeg', '.png')):
            file_path = os.path.join(folder_path, filename)
            
            # 讀取並編碼
            with open(file_path, 'rb') as f:
                file_data = base64.b64encode(f.read()).decode('utf-8')
            
            # 上傳
            image_data = {
                "project_id": project_id,
                "image_type": image_type,
                "file_name": filename,
                "file_data": file_data,
                "mime_type": f"image/{filename.split('.')[-1]}",
                "file_size": os.path.getsize(file_path),
                "description": f"{image_type} - {filename}"
            }
            
            response = requests.post(
                "http://localhost:8000/api/images/",
                json=image_data
            )
            
            if response.status_code == 201:
                uploaded.append(response.json())
                print(f"✓ 已上傳: {filename}")
            else:
                print(f"✗ 上傳失敗: {filename}")
    
    return uploaded

# 使用範例
uploaded_images = upload_images_from_folder(
    project_id=1,
    folder_path="./photos/close_up/",
    image_type="close_up"
)
print(f"共上傳 {len(uploaded_images)} 張圖片")
```

## 錯誤處理範例

```python
def create_project_safe(project_data):
    """安全建立專案，包含錯誤處理"""
    try:
        response = requests.post(
            "http://localhost:8000/api/projects/",
            json=project_data,
            timeout=10
        )
        response.raise_for_status()
        return response.json()
    
    except requests.exceptions.HTTPError as e:
        if e.response.status_code == 400:
            print("錯誤：資料格式不正確")
        elif e.response.status_code == 422:
            print("錯誤：資料驗證失敗")
            print(e.response.json())
        else:
            print(f"HTTP 錯誤：{e}")
        return None
    
    except requests.exceptions.ConnectionError:
        print("錯誤：無法連接到伺服器")
        return None
    
    except requests.exceptions.Timeout:
        print("錯誤：請求逾時")
        return None
    
    except Exception as e:
        print(f"未預期的錯誤：{e}")
        return None

# 使用範例
project = create_project_safe({
    "work_name": "測試工程",
    "waterway_type": "灌溉渠道"
})

if project:
    print(f"專案建立成功，ID: {project['id']}")
else:
    print("專案建立失敗")
```

## 完整範例腳本

```python
#!/usr/bin/env python3
"""
完整的專案建立範例
"""
import requests
import base64
from datetime import datetime

API_BASE_URL = "http://localhost:8000"

def create_complete_project():
    """建立包含座標和圖片的完整專案"""
    
    # 1. 建立專案
    print("=" * 50)
    print("1. 建立專案")
    print("=" * 50)
    
    project_data = {
        "work_place": "台北市",
        "work_place2": "信義區",
        "work_manage": "台北分處",
        "work_station": "信義工作站",
        "work_name": "信義區灌溉渠道改善工程",
        "work_benefit": "15.5",
        "waterway_type": "灌溉渠道",
        "benefit_description": "改善灌溉效率，受益農地15.5公頃",
        "work_place_detail": "已取得並確認妥處",
        "work_water_check": True,
        "work_start_date": "2024-03-01T00:00:00",
        "work_end_date": "2024-11-30T00:00:00",
        "job_length": 850.5,
        "job_cost": 5500000.0
    }
    
    response = requests.post(f"{API_BASE_URL}/api/projects/", json=project_data)
    project = response.json()
    project_id = project['id']
    print(f"✓ 專案已建立，ID: {project_id}")
    print(f"  名稱: {project['work_name']}")
    print(f"  水路分類: {project['waterway_type']}")
    
    # 2. 新增座標
    print("\n" + "=" * 50)
    print("2. 新增座標")
    print("=" * 50)
    
    coordinates = [
        {"wgs84_lat": 25.0330, "wgs84_lng": 121.5654, "twd97_x": 306456.789, "twd97_y": 2769321.123, "order": 1},
        {"wgs84_lat": 25.0340, "wgs84_lng": 121.5664, "twd97_x": 306556.789, "twd97_y": 2769421.123, "order": 2},
        {"wgs84_lat": 25.0350, "wgs84_lng": 121.5674, "twd97_x": 306656.789, "twd97_y": 2769521.123, "order": 3},
    ]
    
    for coord in coordinates:
        coord['project_id'] = project_id
        response = requests.post(f"{API_BASE_URL}/api/coordinates/", json=coord)
        print(f"✓ 座標 {coord['order']} 已新增")
    
    # 3. 驗證資料
    print("\n" + "=" * 50)
    print("3. 驗證資料")
    print("=" * 50)
    
    response = requests.get(f"{API_BASE_URL}/api/projects/{project_id}")
    project = response.json()
    print(f"✓ 專案: {project['work_name']}")
    
    response = requests.get(f"{API_BASE_URL}/api/coordinates/project/{project_id}")
    coords = response.json()
    print(f"✓ 座標數量: {len(coords)}")
    
    print("\n" + "=" * 50)
    print("完成！")
    print("=" * 50)
    
    return project_id

if __name__ == "__main__":
    project_id = create_complete_project()
    print(f"\n專案 ID: {project_id}")
    print(f"查看專案: {API_BASE_URL}/api/projects/{project_id}")
    print(f"API 文件: {API_BASE_URL}/docs")
```

## 使用 curl 的範例

### 建立專案
```bash
curl -X POST "http://localhost:8000/api/projects/" \
  -H "Content-Type: application/json" \
  -d '{
    "work_name": "測試工程",
    "waterway_type": "灌溉渠道",
    "benefit_description": "測試效益說明",
    "work_water_check": false
  }'
```

### 取得專案列表
```bash
curl "http://localhost:8000/api/projects/"
```

### 新增座標
```bash
curl -X POST "http://localhost:8000/api/coordinates/" \
  -H "Content-Type: application/json" \
  -d '{
    "project_id": 1,
    "wgs84_lat": 25.0330,
    "wgs84_lng": 121.5654,
    "twd97_x": 306456.789,
    "twd97_y": 2769321.123,
    "order": 1
  }'
```

### 上傳圖片（簡化版，不含實際圖片資料）
```bash
curl -X POST "http://localhost:8000/api/images/" \
  -H "Content-Type: application/json" \
  -d '{
    "project_id": 1,
    "image_type": "close_up",
    "file_name": "photo.jpg",
    "description": "測試圖片"
  }'
```
