import pytest


def test_create_coordinate(client):
    client.post(
        "/api/projects/",
        json={"project_id": "TEST001", "work_name": "測試工程"}
    )
    
    response = client.post(
        "/api/coordinates/",
        json={
            "project_id": "TEST001",
            "lat": 25.0330,
            "lon": 121.5654,
            "twd97_x": 304000.0,
            "twd97_y": 2770000.0,
            "label": "起點",
            "order": 1
        }
    )
    assert response.status_code == 201
    data = response.json()
    assert data["project_id"] == "TEST001"
    assert data["lat"] == 25.0330
    assert data["label"] == "起點"


def test_create_coordinate_nonexistent_project(client):
    response = client.post(
        "/api/coordinates/",
        json={
            "project_id": "NONEXISTENT",
            "lat": 25.0330,
            "lon": 121.5654
        }
    )
    assert response.status_code == 404


def test_get_project_coordinates(client):
    client.post(
        "/api/projects/",
        json={"project_id": "TEST001", "work_name": "測試工程"}
    )
    
    client.post(
        "/api/coordinates/",
        json={"project_id": "TEST001", "lat": 25.0330, "lon": 121.5654, "order": 2}
    )
    client.post(
        "/api/coordinates/",
        json={"project_id": "TEST001", "lat": 25.0340, "lon": 121.5664, "order": 1}
    )
    
    response = client.get("/api/coordinates/project/TEST001")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert data[0]["order"] == 1
    assert data[1]["order"] == 2


def test_get_coordinate_by_id(client):
    client.post(
        "/api/projects/",
        json={"project_id": "TEST001", "work_name": "測試工程"}
    )
    
    create_response = client.post(
        "/api/coordinates/",
        json={"project_id": "TEST001", "lat": 25.0330, "lon": 121.5654}
    )
    coordinate_id = create_response.json()["id"]
    
    response = client.get(f"/api/coordinates/{coordinate_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == coordinate_id


def test_update_coordinate(client):
    client.post(
        "/api/projects/",
        json={"project_id": "TEST001", "work_name": "測試工程"}
    )
    
    create_response = client.post(
        "/api/coordinates/",
        json={"project_id": "TEST001", "lat": 25.0330, "lon": 121.5654, "label": "起點"}
    )
    coordinate_id = create_response.json()["id"]
    
    response = client.put(
        f"/api/coordinates/{coordinate_id}",
        json={"label": "終點", "order": 10}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["label"] == "終點"
    assert data["order"] == 10


def test_delete_coordinate(client):
    client.post(
        "/api/projects/",
        json={"project_id": "TEST001", "work_name": "測試工程"}
    )
    
    create_response = client.post(
        "/api/coordinates/",
        json={"project_id": "TEST001", "lat": 25.0330, "lon": 121.5654}
    )
    coordinate_id = create_response.json()["id"]
    
    response = client.delete(f"/api/coordinates/{coordinate_id}")
    assert response.status_code == 204
    
    response = client.get(f"/api/coordinates/{coordinate_id}")
    assert response.status_code == 404


def test_cascade_delete_coordinates(client):
    client.post(
        "/api/projects/",
        json={"project_id": "TEST001", "work_name": "測試工程"}
    )
    
    client.post(
        "/api/coordinates/",
        json={"project_id": "TEST001", "lat": 25.0330, "lon": 121.5654}
    )
    
    client.delete("/api/projects/TEST001")
    
    response = client.get("/api/coordinates/project/TEST001")
    assert response.status_code == 404
