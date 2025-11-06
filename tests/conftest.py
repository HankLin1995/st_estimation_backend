import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.database import Base, get_db

SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


@pytest.fixture(scope="function")
def db_session():
    """資料庫 session fixture"""
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=engine)


@pytest.fixture(scope="function")
def client(db_session):
    """測試客戶端 fixture"""
    def override_get_db():
        try:
            yield db_session
        finally:
            pass
    
    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()


# ========== 常用資料 Fixtures ==========

@pytest.fixture
def sample_project_data():
    """範例專案資料"""
    return {
        "work_name": "測試工程",
        "work_place": "台北市",
        "work_place2": "信義區",
        "work_manage": "台北分處",
        "work_station": "信義工作站",
        "waterway_type": "灌溉渠道",
        "benefit_description": "改善灌溉效率，受益農地15.5公頃",
        "work_benefit": "15.5",
        "work_water_check": True,
        "job_length": 850.5,
        "job_cost": 5500000.0
    }


@pytest.fixture
def minimal_project_data():
    """最小專案資料"""
    return {"work_name": "最小測試工程"}


@pytest.fixture
def sample_coordinate_data():
    """範例座標資料（不含 project_id）"""
    return {
        "wgs84_lat": 25.0330,
        "wgs84_lng": 121.5654,
        "twd97_x": 306456.789,
        "twd97_y": 2769321.123,
        "order": 1
    }


@pytest.fixture
def sample_image_data():
    """範例圖片資料（不含 project_id）"""
    return {
        "image_type": "close_up",
        "file_name": "test.jpg",
        "file_path": "/uploads/test.jpg",
        "mime_type": "image/jpeg",
        "file_size": 102400
    }


# ========== 建立資料的 Fixtures ==========

@pytest.fixture
def create_project(client, sample_project_data):
    """建立測試專案並返回 ID"""
    def _create_project(data=None):
        project_data = data or sample_project_data
        response = client.post("/api/projects/", json=project_data)
        assert response.status_code == 201
        return response.json()["id"]
    return _create_project


@pytest.fixture
def create_coordinate(client):
    """建立測試座標"""
    def _create_coordinate(project_id, data=None):
        coord_data = data or {
            "wgs84_lat": 25.0330,
            "wgs84_lng": 121.5654,
            "order": 1
        }
        coord_data["project_id"] = project_id
        response = client.post("/api/coordinates/", json=coord_data)
        assert response.status_code == 201
        return response.json()["id"]
    return _create_coordinate


@pytest.fixture
def create_image(client):
    """建立測試圖片"""
    def _create_image(project_id, image_type="close_up", data=None):
        image_data = data or {
            "image_type": image_type,
            "file_name": f"{image_type}.jpg",
            "file_path": f"/uploads/{image_type}.jpg"
        }
        image_data["project_id"] = project_id
        response = client.post("/api/images/", json=image_data)
        assert response.status_code == 201
        return response.json()["id"]
    return _create_image


# ========== 完整資料的 Fixtures ==========

@pytest.fixture
def project_with_coordinates(client, create_project, create_coordinate):
    """建立包含座標的專案"""
    project_id = create_project()
    coord_ids = []
    for i in range(3):
        coord_data = {
            "wgs84_lat": 25.0330 + i * 0.001,
            "wgs84_lng": 121.5654 + i * 0.001,
            "order": i + 1
        }
        coord_id = create_coordinate(project_id, coord_data)
        coord_ids.append(coord_id)
    
    return {"project_id": project_id, "coordinate_ids": coord_ids}


@pytest.fixture
def project_with_images(client, create_project, create_image):
    """建立包含圖片的專案"""
    project_id = create_project()
    image_ids = {}
    for img_type in ["close_up", "far", "design"]:
        image_id = create_image(project_id, img_type)
        image_ids[img_type] = image_id
    
    return {"project_id": project_id, "image_ids": image_ids}


@pytest.fixture
def complete_project(client, create_project, create_coordinate, create_image):
    """建立完整的專案（包含座標和圖片）"""
    project_id = create_project()
    
    # 建立座標
    coord_ids = []
    for i in range(3):
        coord_data = {
            "wgs84_lat": 25.0330 + i * 0.001,
            "wgs84_lng": 121.5654 + i * 0.001,
            "order": i + 1
        }
        coord_id = create_coordinate(project_id, coord_data)
        coord_ids.append(coord_id)
    
    # 建立圖片
    image_ids = {}
    for img_type in ["close_up", "far", "design"]:
        image_id = create_image(project_id, img_type)
        image_ids[img_type] = image_id
    
    return {
        "project_id": project_id,
        "coordinate_ids": coord_ids,
        "image_ids": image_ids
    }
