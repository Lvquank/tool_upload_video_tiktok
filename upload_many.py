"""
Script upload nhiều video lên TikTok
Chỉnh sửa danh sách VIDEOS bên dưới rồi chạy:
    uv run python upload_many.py
"""

from tiktok_uploader.upload import TikTokUploader

COOKIES = "cookies.txt"  # Đường dẫn file cookies

# =====================================================
# THÊM VIDEO VÀO ĐÂY
# Mỗi video là 1 dict với 'path' và 'description'
# =====================================================
VIDEOS = [
    {
        "path": "C:/video/video1.mp4",
        "description": "Mô tả video 1 #fyp #trending",
    },
    {
        "path": "C:/video/video2.mp4",
        "description": "Mô tả video 2 #viral",
    },
    {
        "path": "C:/video/video3.mp4",
        "description": "Mô tả video 3 #tiktok",
    },
]
# =====================================================


def main():
    print(f"Chuẩn bị upload {len(VIDEOS)} video...")
    print("=" * 50)

    uploader = TikTokUploader(cookies=COOKIES)
    failed = uploader.upload_videos(videos=VIDEOS)

    print("\n" + "=" * 50)
    if not failed:
        print(f"✅ Tất cả {len(VIDEOS)} video đã upload thành công!")
    else:
        print(f"✅ Upload thành công: {len(VIDEOS) - len(failed)}/{len(VIDEOS)} video")
        print(f"❌ Thất bại ({len(failed)} video):")
        for v in failed:
            print(f"   - {v['path']}: {v.get('description', '')}")

    uploader.close()


if __name__ == "__main__":
    main()
