"""Projects API 測試"""
import pytest


def test_create_project_full(client, sample_project_data):
    """測試建立完整專案"""
    response = client.post("/api/projects/", json=sample_project_data)
    assert response.status_code == 201
    
    data = response.json()
    assert data["work_name"] == "測試工程"
    assert data["waterway_type"] == "灌溉渠道"
    assert data["benefit_description"] == "改善灌溉效率，受益農地15.5公頃"
    assert "id" in data
    assert "project_id" not in data  # 確認沒有 project_id


def test_create_project_minimal(client, minimal_project_data):
    """測試建立最小專案"""
    response = client.post("/api/projects/", json=minimal_project_data)
    assert response.status_code == 201
    
    data = response.json()
    assert data["work_name"] == "最小測試工程"
    assert data["waterway_type"] is None
    assert data["benefit_description"] is None


def test_get_projects(client, create_project):
    """測試取得專案列表"""
    create_project({"work_name": "工程1"})
    create_project({"work_name": "工程2"})
    
    response = client.get("/api/projects/")
    assert response.status_code == 200
    assert len(response.json()) >= 2


def test_get_project_by_id(client, create_project):
    """測試使用 ID 取得專案"""
    project_id = create_project()
    
    response = client.get(f"/api/projects/{project_id}")
    assert response.status_code == 200
    
    data = response.json()
    assert data["id"] == project_id
    assert data["work_name"] == "測試工程"


def test_get_project_not_found(client):
    """測試取得不存在的專案"""
    response = client.get("/api/projects/99999")
    assert response.status_code == 404


def test_update_project(client, create_project):
    """測試更新專案"""
    project_id = create_project()
    
    update_data = {
        "work_name": "更新後的名稱",
        "waterway_type": "排水渠道",
        "benefit_description": "更新的效益說明"
    }
    
    response = client.put(f"/api/projects/{project_id}", json=update_data)
    assert response.status_code == 200
    
    data = response.json()
    assert data["work_name"] == "更新後的名稱"
    assert data["waterway_type"] == "排水渠道"
    assert data["benefit_description"] == "更新的效益說明"


def test_update_project_not_found(client):
    """測試更新不存在的專案"""
    response = client.put("/api/projects/99999", json={"work_name": "測試"})
    assert response.status_code == 404


def test_delete_project(client, create_project):
    """測試刪除專案"""
    project_id = create_project()
    
    response = client.delete(f"/api/projects/{project_id}")
    assert response.status_code == 204
    
    # 確認已刪除
    response = client.get(f"/api/projects/{project_id}")
    assert response.status_code == 404


def test_delete_project_not_found(client):
    """測試刪除不存在的專案"""
    response = client.delete("/api/projects/99999")
    assert response.status_code == 404


def test_auto_increment_id(client):
    """測試 ID 自動遞增"""
    ids = []
    for i in range(3):
        data = {"work_name": f"工程{i+1}"}
        response = client.post("/api/projects/", json=data)
        ids.append(response.json()["id"])
    
    assert ids[1] > ids[0]
    assert ids[2] > ids[1]


def test_query_projects_with_filters(client, create_project):
    """測試查詢專案（使用篩選）"""
    create_project({"work_name": "台北1", "work_place": "台北市", "work_manage": "台北分處"})
    create_project({"work_name": "台北2", "work_place": "台北市", "work_manage": "台北分處"})
    create_project({"work_name": "台中1", "work_place": "台中市", "work_manage": "台中分處"})
    
    # 依縣市篩選
    response = client.get("/api/projects/?work_place=台北市")
    assert response.status_code == 200
    assert len(response.json()) == 2
    
    # 依分處篩選
    response = client.get("/api/projects/?work_manage=台中分處")
    assert response.status_code == 200
    assert len(response.json()) == 1
