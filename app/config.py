"""
應用配置
"""
import os
from pathlib import Path

# 基礎路徑
BASE_DIR = Path(__file__).resolve().parent.parent

# 資料目錄
DATA_DIR = BASE_DIR / "data"
IMAGES_DIR = DATA_DIR / "images"

# 確保目錄存在
IMAGES_DIR.mkdir(parents=True, exist_ok=True)

# 圖片儲存設定
MAX_IMAGE_SIZE = 10 * 1024 * 1024  # 10MB
ALLOWED_IMAGE_TYPES = ["image/jpeg", "image/jpg", "image/png", "image/gif", "image/webp"]

# 圖片類型對應
IMAGE_TYPE_MAPPING = {
    "近照": "近照",
    "遠照": "遠照",
    "設計圖": "設計圖"
}
