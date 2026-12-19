import os
from pathlib import Path
from PIL import Image

# 如果 Pillow 版本較舊，載入 avif 外掛
try:
    import pillow_avif  # noqa: F401
except ImportError:
    pass

# 設定你要處理的圖片資料夾路徑
INPUT_DIR = Path("D:\python\japan_shopping_list\images")

# 要轉換的來源副檔名（小寫）
TARGET_EXTS = {".avif", ".webp", ".jpeg"}

def convert_to_jpg(folder: Path, quality: int = 90):
    if not folder.exists():
        print(f"找不到資料夾：{folder.resolve()}")
        return

    converted_count = 0
    for file_path in folder.iterdir():
        # 只處理檔案，且副檔名在清單內
        if not file_path.is_file() or file_path.suffix.lower() not in TARGET_EXTS:
            continue

        # 輸出路徑：同資料夾、同檔名，副檔名改為 .jpg
        output_path = file_path.with_suffix(".jpg")

        # 避免覆蓋已經存在的同名 .jpg
        if output_path.exists():
            print(f"[略過] 已存在：{output_path.name}")
            continue

        try:
            with Image.open(file_path) as img:
                # 處理透明背景（RGBA / LA / P 模式），補上白底再轉 RGB
                if img.mode in ("RGBA", "LA") or (img.mode == "P" and "transparency" in img.info):
                    img = img.convert("RGBA")
                    background = Image.new("RGB", img.size, (255, 255, 255))
                    background.paste(img, mask=img.split()[3])
                    rgb_img = background
                else:
                    rgb_img = img.convert("RGB")

                # 儲存為 .jpg（原檔案會保留不會刪除）
                rgb_img.save(output_path, "JPEG", quality=quality, optimize=True)
                print(f"[成功] {file_path.name} -> {output_path.name}")
                converted_count += 1
        except Exception as e:
            print(f"[失敗] {file_path.name}：{e}")

    print(f"\n完成！共轉換了 {converted_count} 張圖片。")

if __name__ == "__main__":
    convert_to_jpg(INPUT_DIR, quality=90)