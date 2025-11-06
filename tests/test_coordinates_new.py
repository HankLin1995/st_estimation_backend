"""Coordinates API 測試"""
import pytest


def test_create_coordinate(client, create_project, sample_coordinate_data):
    """測試建立座標"""
    project_id = create_project()
    
    coord_data = {**sample_coordinate_data, "project_id": project_id}
    response = client.post("/api/coordinates/", json=coord_data)
    assert response.status_code == 201
    
    data = response.json()
    assert data["project_id"] == project_id
    assert data["wgs84_lat"] == 25.0330
    assert data["wgs84_lng"] == 121.5654
    assert data["order"] == 1


def test_create_coordinate_with_renamed_fields(client, create_project):
    """測試使用重命名的欄位"""
    project_id = create_project()
    
    coord_data = {
        "project_id": project_id,
        "wgs84_lat": 25.0340,
        "wgs84_lng": 121.5664,
        "order": 1
    }
    
    response = client.post("/api/coordinates/", json=coord_data)
    assert response.status_code == 201
    
    data = response.json()
    assert "wgs84_lat" in data
    assert "wgs84_lng" in data
    assert "lat" not in data  # 確認舊欄位不存在
    assert "lon" not in data


def test_create_coordinate_nonexistent_project(client):
    """測試建立座標 - 專案不存在"""
    coord_data = {
        "project_id": 99999,
        "wgs84_lat": 25.0330,
        "wgs84_lng": 121.5654,
        "order": 1
    }
    
    response = client.post("/api/coordinates/", json=coord_data)
    assert response.status_code == 404


def test_get_project_coordinates(client, project_with_coordinates):
    """測試取得專案座標"""
    project_id = project_with_coordinates["project_id"]
    
    response = client.get(f"/api/coordinates/project/{project_id}")
    assert response.status_code == 200
    
    data = response.json()
    assert len(data) == 3
    assert all(c["project_id"] == project_id for c in data)


def test_coordinate_order(client, create_project, create_coordinate):
    """測試座標順序"""
    project_id = create_project()
    
    # 建立座標（順序不按照順序）
    create_coordinate(project_id, {"wgs84_lat": 25.0350, "wgs84_lng": 121.5674, "order": 3})
    create_coordinate(project_id, {"wgs84_lat": 25.0330, "wgs84_lng": 121.5654, "order": 1})
    create_coordinate(project_id, {"wgs84_lat": 25.0340, "wgs84_lng": 121.5664, "order": 2})
    
    # 取得座標（應該按 order 排序）
    response = client.get(f"/api/coordinates/project/{project_id}")
    data = response.json()
    
    assert data[0]["order"] == 1
    assert data[1]["order"] == 2
    assert data[2]["order"] == 3


def test_get_coordinate(client, create_project, create_coordinate):
    """測試取得單一座標"""
    project_id = create_project()
    coord_id = create_coordinate(project_id)
    
    response = client.get(f"/api/coordinates/{coord_id}")
    assert response.status_code == 200
    
    data = response.json()
    assert data["id"] == coord_id


def test_get_coordinate_not_found(client):
    """測試取得不存在的座標"""
    response = client.get("/api/coordinates/99999")
    assert response.status_code == 404


def test_update_coordinate(client, create_project, create_coordinate):
    """測試更新座標"""
    project_id = create_project()
    coord_id = create_coordinate(project_id)
    
    update_data = {
        "wgs84_lat": 25.0335,
        "wgs84_lng": 121.5659
    }
    
    response = client.put(f"/api/coordinates/{coord_id}", json=update_data)
    assert response.status_code == 200
    
    data = response.json()
    assert data["wgs84_lat"] == 25.0335
    assert data["wgs84_lng"] == 121.5659


def test_update_coordinate_not_found(client):
    """測試更新不存在的座標"""
    response = client.put("/api/coordinates/99999", json={"wgs84_lat": 25.0})
    assert response.status_code == 404


def test_delete_coordinate(client, create_project, create_coordinate):
    """測試刪除座標"""
    project_id = create_project()
    coord_id = create_coordinate(project_id)
    
    response = client.delete(f"/api/coordinates/{coord_id}")
    assert response.status_code == 204
    
    # 確認已刪除
    response = client.get(f"/api/coordinates/{coord_id}")
    assert response.status_code == 404


def test_delete_coordinate_not_found(client):
    """測試刪除不存在的座標"""
    response = client.delete("/api/coordinates/99999")
    assert response.status_code == 404


def test_cascade_delete_coordinates(client, project_with_coordinates):
    """測試級聯刪除座標"""
    project_id = project_with_coordinates["project_id"]
    
    # 確認座標存在
    response = client.get(f"/api/coordinates/project/{project_id}")
    assert len(response.json()) == 3
    
    # 刪除專案
    client.delete(f"/api/projects/{project_id}")
    
    # 確認座標也被刪除
    response = client.get(f"/api/coordinates/project/{project_id}")
    assert response.status_code == 404


def test_coordinate_with_twd97(client, create_project):
    """測試包含 TWD97 座標"""
    project_id = create_project()
    
    coord_data = {
        "project_id": project_id,
        "wgs84_lat": 25.0330,
        "wgs84_lng": 121.5654,
        "twd97_x": 306456.789,
        "twd97_y": 2769321.123,
        "order": 1
    }
    
    response = client.post("/api/coordinates/", json=coord_data)
    assert response.status_code == 201
    
    data = response.json()
    assert data["twd97_x"] == 306456.789
    assert data["twd97_y"] == 2769321.123


def test_coordinate_without_twd97(client, create_project):
    """測試不包含 TWD97 座標"""
    project_id = create_project()
    
    coord_data = {
        "project_id": project_id,
        "wgs84_lat": 25.0330,
        "wgs84_lng": 121.5654,
        "order": 1
    }
    
    response = client.post("/api/coordinates/", json=coord_data)
    assert response.status_code == 201
    
    data = response.json()
    assert data["twd97_x"] is None
    assert data["twd97_y"] is None
