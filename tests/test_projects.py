import pytest
from datetime import datetime


def test_create_project(client):
    response = client.post(
        "/api/projects/",
        json={
            "project_id": "TEST001",
            "work_name": "測試工程",
            "work_place": "台北市",
            "work_place2": "信義區",
            "work_manage": "第一分處",
            "work_station": "信義工作站",
            "work_water_check": True,
            "job_length": 1500.5,
            "job_cost": 5000000.0
        }
    )
    assert response.status_code == 201
    data = response.json()
    assert data["project_id"] == "TEST001"
    assert data["work_name"] == "測試工程"
    assert data["work_place"] == "台北市"


def test_create_duplicate_project(client):
    client.post(
        "/api/projects/",
        json={"project_id": "TEST001", "work_name": "測試工程"}
    )
    response = client.post(
        "/api/projects/",
        json={"project_id": "TEST001", "work_name": "測試工程2"}
    )
    assert response.status_code == 400
    assert "already exists" in response.json()["detail"]


def test_get_projects(client):
    client.post(
        "/api/projects/",
        json={"project_id": "TEST001", "work_name": "測試工程1", "work_place": "台北市"}
    )
    client.post(
        "/api/projects/",
        json={"project_id": "TEST002", "work_name": "測試工程2", "work_place": "新北市"}
    )
    
    response = client.get("/api/projects/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2


def test_get_projects_with_filter(client):
    client.post(
        "/api/projects/",
        json={"project_id": "TEST001", "work_name": "測試工程1", "work_place": "台北市"}
    )
    client.post(
        "/api/projects/",
        json={"project_id": "TEST002", "work_name": "測試工程2", "work_place": "新北市"}
    )
    
    response = client.get("/api/projects/?work_place=台北市")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["work_place"] == "台北市"


def test_get_project_by_id(client):
    client.post(
        "/api/projects/",
        json={"project_id": "TEST001", "work_name": "測試工程"}
    )
    
    response = client.get("/api/projects/TEST001")
    assert response.status_code == 200
    data = response.json()
    assert data["project_id"] == "TEST001"


def test_get_nonexistent_project(client):
    response = client.get("/api/projects/NONEXISTENT")
    assert response.status_code == 404


def test_update_project(client):
    client.post(
        "/api/projects/",
        json={"project_id": "TEST001", "work_name": "測試工程"}
    )
    
    response = client.put(
        "/api/projects/TEST001",
        json={"work_name": "更新後的工程", "work_place": "台北市"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["work_name"] == "更新後的工程"
    assert data["work_place"] == "台北市"


def test_delete_project(client):
    client.post(
        "/api/projects/",
        json={"project_id": "TEST001", "work_name": "測試工程"}
    )
    
    response = client.delete("/api/projects/TEST001")
    assert response.status_code == 204
    
    response = client.get("/api/projects/TEST001")
    assert response.status_code == 404
