"""
圖片處理工具函數
"""
import os
import base64
from pathlib import Path
from datetime import datetime
from app.config import IMAGES_DIR, MAX_IMAGE_SIZE, ALLOWED_IMAGE_TYPES


def save_image_file(
    project_id: int,
    image_type: str,
    file_content: bytes,
    file_name: str,
    mime_type: str
) -> dict:
    """
    儲存圖片檔案到持久化目錄
    
    Args:
        project_id: 專案 ID
        image_type: 圖片類型 (近照/遠照/設計圖)
        file_content: 圖片二進位內容
        file_name: 原始檔案名稱
        mime_type: MIME 類型
    
    Returns:
        dict: 包含 file_path, file_size 等資訊
    """
    # 驗證檔案大小
    file_size = len(file_content)
    if file_size > MAX_IMAGE_SIZE:
        raise ValueError(f"檔案大小超過限制 ({MAX_IMAGE_SIZE / 1024 / 1024}MB)")
    
    # 驗證 MIME 類型
    if mime_type not in ALLOWED_IMAGE_TYPES:
        raise ValueError(f"不支援的圖片格式: {mime_type}")
    
    # 建立專案目錄
    project_dir = IMAGES_DIR / f"project_{project_id}"
    project_dir.mkdir(parents=True, exist_ok=True)
    
    # 將中文類型轉換為英文
    type_mapping = {
        "近照": "close",
        "遠照": "far",
        "設計圖": "design"
    }
    english_type = type_mapping.get(image_type, "image")
    
    # 生成唯一檔案名稱（使用英文避免編碼問題）
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_ext = Path(file_name).suffix or ".jpg"
    safe_file_name = f"{english_type}_{timestamp}{file_ext}"
    
    # 完整檔案路徑
    file_path = project_dir / safe_file_name
    
    # 儲存檔案
    with open(file_path, "wb") as f:
        f.write(file_content)
    
    # 返回相對路徑（相對於 BASE_DIR）
    from app.config import BASE_DIR
    relative_path = str(file_path.relative_to(BASE_DIR))
    
    return {
        "file_path": relative_path,
        "file_name": safe_file_name,
        "file_size": file_size,
        "mime_type": mime_type
    }


def delete_image_file(file_path: str) -> bool:
    """
    刪除圖片檔案
    
    Args:
        file_path: 檔案路徑（相對於 BASE_DIR）
    
    Returns:
        bool: 是否成功刪除
    """
    try:
        from app.config import BASE_DIR
        full_path = BASE_DIR / file_path
        if full_path.exists():
            full_path.unlink()
            return True
        return False
    except Exception as e:
        print(f"刪除檔案失敗: {e}")
        return False


def get_image_file(file_path: str) -> bytes:
    """
    讀取圖片檔案
    
    Args:
        file_path: 檔案路徑（相對於 BASE_DIR）
    
    Returns:
        bytes: 圖片二進位內容
    """
    from app.config import BASE_DIR
    full_path = BASE_DIR / file_path
    
    if not full_path.exists():
        raise FileNotFoundError(f"圖片檔案不存在: {file_path}")
    
    with open(full_path, "rb") as f:
        return f.read()


def image_to_base64(file_path: str) -> str:
    """
    將圖片轉換為 base64 字串
    
    Args:
        file_path: 檔案路徑
    
    Returns:
        str: base64 編碼的圖片
    """
    image_content = get_image_file(file_path)
    return base64.b64encode(image_content).decode('utf-8')


def base64_to_image(base64_string: str) -> bytes:
    """
    將 base64 字串轉換為圖片二進位
    
    Args:
        base64_string: base64 編碼的字串
    
    Returns:
        bytes: 圖片二進位內容
    """
    return base64.b64decode(base64_string)
