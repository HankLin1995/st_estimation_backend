"""Images API 測試"""
import pytest


def test_create_image(client, create_project, sample_image_data):
    """測試建立圖片"""
    project_id = create_project()
    
    image_data = {**sample_image_data, "project_id": project_id}
    response = client.post("/api/images/", json=image_data)
    assert response.status_code == 201
    
    data = response.json()
    assert data["project_id"] == project_id
    assert data["image_type"] == "close_up"
    assert data["file_name"] == "test.jpg"


def test_create_image_invalid_type(client, create_project):
    """測試建立圖片 - 無效類型"""
    project_id = create_project()
    
    image_data = {
        "project_id": project_id,
        "image_type": "invalid_type",
        "file_name": "test.jpg"
    }
    
    response = client.post("/api/images/", json=image_data)
    assert response.status_code == 422


def test_create_image_nonexistent_project(client):
    """測試建立圖片 - 專案不存在"""
    image_data = {
        "project_id": 99999,
        "image_type": "close_up",
        "file_name": "test.jpg"
    }
    
    response = client.post("/api/images/", json=image_data)
    assert response.status_code == 404


def test_get_project_images(client, project_with_images):
    """測試取得專案所有圖片"""
    project_id = project_with_images["project_id"]
    
    response = client.get(f"/api/images/project/{project_id}")
    assert response.status_code == 200
    
    data = response.json()
    assert len(data) == 3


def test_get_project_images_by_type(client, project_with_images):
    """測試依類型篩選圖片"""
    project_id = project_with_images["project_id"]
    
    # 只取得近照
    response = client.get(f"/api/images/project/{project_id}?image_type=close_up")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["image_type"] == "close_up"
    
    # 只取得遠照
    response = client.get(f"/api/images/project/{project_id}?image_type=far")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["image_type"] == "far"


def test_get_image(client, create_project, create_image):
    """測試取得單一圖片"""
    project_id = create_project()
    image_id = create_image(project_id)
    
    response = client.get(f"/api/images/{image_id}")
    assert response.status_code == 200
    
    data = response.json()
    assert data["id"] == image_id


def test_get_image_not_found(client):
    """測試取得不存在的圖片"""
    response = client.get("/api/images/99999")
    assert response.status_code == 404


def test_update_image(client, create_project, create_image):
    """測試更新圖片"""
    project_id = create_project()
    image_id = create_image(project_id)
    
    update_data = {
        "file_name": "new.jpg",
        "file_path": "/uploads/new.jpg",
        "image_type": "far"
    }
    
    response = client.put(f"/api/images/{image_id}", json=update_data)
    assert response.status_code == 200
    
    data = response.json()
    assert data["file_name"] == "new.jpg"
    assert data["file_path"] == "/uploads/new.jpg"
    assert data["image_type"] == "far"


def test_update_image_not_found(client):
    """測試更新不存在的圖片"""
    response = client.put("/api/images/99999", json={"file_name": "new.jpg"})
    assert response.status_code == 404


def test_delete_image(client, create_project, create_image):
    """測試刪除圖片"""
    project_id = create_project()
    image_id = create_image(project_id)
    
    response = client.delete(f"/api/images/{image_id}")
    assert response.status_code == 204
    
    # 確認已刪除
    response = client.get(f"/api/images/{image_id}")
    assert response.status_code == 404


def test_delete_image_not_found(client):
    """測試刪除不存在的圖片"""
    response = client.delete("/api/images/99999")
    assert response.status_code == 404


def test_cascade_delete_images(client, project_with_images):
    """測試級聯刪除圖片"""
    project_id = project_with_images["project_id"]
    
    # 確認圖片存在
    response = client.get(f"/api/images/project/{project_id}")
    assert len(response.json()) == 3
    
    # 刪除專案
    client.delete(f"/api/projects/{project_id}")
    
    # 確認圖片也被刪除
    response = client.get(f"/api/images/project/{project_id}")
    assert response.status_code == 404


def test_multiple_image_types(client, create_project, create_image):
    """測試多種圖片類型"""
    project_id = create_project()
    
    # 建立三種類型的圖片
    for img_type in ["close_up", "far", "design"]:
        create_image(project_id, img_type)
    
    # 驗證每種類型都有圖片
    for img_type in ["close_up", "far", "design"]:
        response = client.get(f"/api/images/project/{project_id}?image_type={img_type}")
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 1
        assert data[0]["image_type"] == img_type


def test_image_file_info(client, create_project):
    """測試圖片檔案資訊"""
    project_id = create_project()
    
    image_data = {
        "project_id": project_id,
        "image_type": "close_up",
        "file_name": "photo.jpg",
        "file_path": "/uploads/2024/11/photo.jpg",
        "mime_type": "image/jpeg",
        "file_size": 204800
    }
    
    response = client.post("/api/images/", json=image_data)
    assert response.status_code == 201
    
    data = response.json()
    assert data["file_name"] == "photo.jpg"
    assert data["file_path"] == "/uploads/2024/11/photo.jpg"
    assert data["mime_type"] == "image/jpeg"
    assert data["file_size"] == 204800
