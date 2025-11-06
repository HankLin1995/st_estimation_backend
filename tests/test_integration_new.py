"""整合測試"""
import pytest


def test_complete_workflow(client, complete_project):
    """測試完整工作流程"""
    project_id = complete_project["project_id"]
    
    # 驗證專案
    response = client.get(f"/api/projects/{project_id}")
    assert response.status_code == 200
    project = response.json()
    assert project["work_name"] == "測試工程"
    assert project["waterway_type"] == "灌溉渠道"
    
    # 驗證座標
    response = client.get(f"/api/coordinates/project/{project_id}")
    assert response.status_code == 200
    coords = response.json()
    assert len(coords) == 3
    assert coords[0]["order"] == 1
    
    # 驗證圖片
    response = client.get(f"/api/images/project/{project_id}")
    assert response.status_code == 200
    images = response.json()
    assert len(images) == 3


def test_update_complete_project(client, complete_project):
    """測試更新完整專案"""
    project_id = complete_project["project_id"]
    coord_id = complete_project["coordinate_ids"][0]
    image_id = complete_project["image_ids"]["close_up"]
    
    # 更新專案
    update_project = {
        "work_name": "更新後的工程",
        "waterway_type": "排水渠道"
    }
    response = client.put(f"/api/projects/{project_id}", json=update_project)
    assert response.status_code == 200
    assert response.json()["work_name"] == "更新後的工程"
    
    # 更新座標
    update_coord = {"wgs84_lat": 25.0335}
    response = client.put(f"/api/coordinates/{coord_id}", json=update_coord)
    assert response.status_code == 200
    assert response.json()["wgs84_lat"] == 25.0335
    
    # 更新圖片
    update_image = {"file_name": "new.jpg"}
    response = client.put(f"/api/images/{image_id}", json=update_image)
    assert response.status_code == 200
    assert response.json()["file_name"] == "new.jpg"


def test_cascade_delete_all(client, complete_project):
    """測試級聯刪除所有資料"""
    project_id = complete_project["project_id"]
    
    # 確認資料存在
    assert client.get(f"/api/coordinates/project/{project_id}").status_code == 200
    assert client.get(f"/api/images/project/{project_id}").status_code == 200
    
    # 刪除專案
    response = client.delete(f"/api/projects/{project_id}")
    assert response.status_code == 204
    
    # 確認所有相關資料都被刪除
    assert client.get(f"/api/projects/{project_id}").status_code == 404
    assert client.get(f"/api/coordinates/project/{project_id}").status_code == 404
    assert client.get(f"/api/images/project/{project_id}").status_code == 404


def test_multiple_projects(client, create_project, create_coordinate, create_image):
    """測試多個專案的資料隔離"""
    # 建立兩個專案
    project1_id = create_project({"work_name": "專案1"})
    project2_id = create_project({"work_name": "專案2"})
    
    # 為專案1新增資料
    create_coordinate(project1_id, {"wgs84_lat": 25.0330, "wgs84_lng": 121.5654, "order": 1})
    create_image(project1_id, "close_up")
    
    # 為專案2新增資料
    create_coordinate(project2_id, {"wgs84_lat": 25.0340, "wgs84_lng": 121.5664, "order": 1})
    create_image(project2_id, "far")
    
    # 驗證資料隔離
    coords1 = client.get(f"/api/coordinates/project/{project1_id}").json()
    coords2 = client.get(f"/api/coordinates/project/{project2_id}").json()
    assert len(coords1) == 1
    assert len(coords2) == 1
    assert coords1[0]["wgs84_lat"] == 25.0330
    assert coords2[0]["wgs84_lat"] == 25.0340
    
    images1 = client.get(f"/api/images/project/{project1_id}").json()
    images2 = client.get(f"/api/images/project/{project2_id}").json()
    assert len(images1) == 1
    assert len(images2) == 1
    assert images1[0]["image_type"] == "close_up"
    assert images2[0]["image_type"] == "far"


def test_query_and_filter(client, create_project, create_image):
    """測試查詢和篩選功能"""
    # 建立多個專案
    proj1_id = create_project({
        "work_name": "台北工程1",
        "work_place": "台北市",
        "work_manage": "台北分處",
        "waterway_type": "灌溉渠道"
    })
    proj2_id = create_project({
        "work_name": "台北工程2",
        "work_place": "台北市",
        "work_manage": "台北分處",
        "waterway_type": "排水渠道"
    })
    proj3_id = create_project({
        "work_name": "台中工程",
        "work_place": "台中市",
        "work_manage": "台中分處",
        "waterway_type": "灌溉渠道"
    })
    
    # 為每個專案新增圖片
    for pid in [proj1_id, proj2_id, proj3_id]:
        create_image(pid, "close_up")
    
    # 查詢台北市的專案
    response = client.get("/api/projects/?work_place=台北市")
    taipei_projects = response.json()
    assert len(taipei_projects) == 2
    
    # 查詢台北分處的專案
    response = client.get("/api/projects/?work_manage=台北分處")
    manage_projects = response.json()
    assert len(manage_projects) == 2
    
    # 驗證每個專案都有圖片
    for pid in [proj1_id, proj2_id, proj3_id]:
        response = client.get(f"/api/images/project/{pid}")
        images = response.json()
        assert len(images) == 1


def test_project_with_all_data_types(client, create_project, create_coordinate, create_image):
    """測試專案包含所有類型的資料"""
    project_id = create_project()
    
    # 新增多個座標
    for i in range(5):
        create_coordinate(project_id, {
            "wgs84_lat": 25.0330 + i * 0.001,
            "wgs84_lng": 121.5654 + i * 0.001,
            "order": i + 1
        })
    
    # 新增所有類型的圖片
    for img_type in ["close_up", "far", "design"]:
        create_image(project_id, img_type)
    
    # 驗證資料
    coords = client.get(f"/api/coordinates/project/{project_id}").json()
    images = client.get(f"/api/images/project/{project_id}").json()
    
    assert len(coords) == 5
    assert len(images) == 3
    assert coords[0]["order"] == 1
    assert coords[4]["order"] == 5
