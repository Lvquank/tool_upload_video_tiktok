<h1 align="center">🚀 Tool Upload Video TikTok</h1>
<p align="center">Tự động đăng video lên TikTok bằng Playwright — không cần API chính thức</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square&logo=python" />
  <img src="https://img.shields.io/badge/Playwright-automated-green?style=flat-square&logo=playwright" />
  <img src="https://img.shields.io/badge/uv-package%20manager-orange?style=flat-square" />
  <img src="https://img.shields.io/badge/Windows-supported-brightgreen?style=flat-square&logo=windows" />
</p>

---

## 📋 Mục lục

- [Cài đặt](#cài-đặt)
- [Lấy cookies](#lấy-cookies)
- [Sử dụng CLI](#sử-dụng-cli)
- [Upload nhiều video](#upload-nhiều-video)
- [Tùy chọn nâng cao](#tùy-chọn-nâng-cao)
  - [Hashtag & Mention](#hashtag--mention)
  - [Lên lịch đăng](#lên-lịch-đăng)
  - [Ảnh bìa (Cover)](#ảnh-bìa-cover)
  - [Quyền riêng tư](#quyền-riêng-tư)
  - [Duet / Stitch / Comment](#duet--stitch--comment)
  - [Proxy](#proxy)
  - [Product Link](#product-link)
- [Dùng bằng Python](#dùng-bằng-python)
- [Lưu ý quan trọng](#lưu-ý-quan-trọng)

---

## ⚙️ Cài đặt

### Yêu cầu
- Python 3.10 trở lên
- [uv](https://docs.astral.sh/uv/) — trình quản lý package nhanh

### Các bước

```bash
# 1. Clone repo
git clone https://github.com/Lvquank/tool_upload_video_tiktok.git
cd tool_upload_video_tiktok

# 2. Cài dependencies
uv sync

# 3. Cài Playwright browsers
uv run playwright install

# 4. Kiểm tra hoạt động
uv run tiktok-uploader
```

Nếu thấy output như sau là thành công:

```
usage: tiktok-uploader [-h] -v VIDEO [-d DESCRIPTION] [-t SCHEDULE] ...
```

---

## 🍪 Lấy Cookies

Tool hoạt động bằng cách dùng **cookies** từ trình duyệt của bạn để giả lập đăng nhập TikTok.

### Cách 1 — JavaScript Console (không cần extension)

1. Mở [tiktok.com](https://www.tiktok.com) và đăng nhập tài khoản
2. Nhấn `F12` → chọn tab **Console**
3. Paste đoạn code sau và nhấn **Enter**:

```javascript
(function(){const c=document.cookie.split("; ").map(x=>{const i=x.indexOf("=");return ".tiktok.com\tTRUE\t/\tFALSE\t2147483647\t"+x.substring(0,i)+"\t"+x.substring(i+1)}).join("\n");const b=new Blob([c],{type:"text/plain"});const a=document.createElement("a");a.href=URL.createObjectURL(b);a.download="cookies.txt";a.textContent="Download cookies.txt";a.style="position:fixed;top:20px;right:20px;z-index:9999;padding:10px;background:#fe2c55;color:white;border-radius:5px;text-decoration:none;font-weight:bold;font-family:sans-serif;";document.body.appendChild(a);if(!document.cookie.includes("sessionid"))alert("⚠️ sessionid is missing (HttpOnly). You must add it manually!");})();
```

4. Nhấn nút **"Download cookies.txt"** xuất hiện góc phải màn hình

> ⚠️ **Nếu báo thiếu `sessionid`:** Vào **F12 → Application → Cookies → tiktok.com**, tìm `sessionid`, copy value rồi thêm dòng này vào cuối `cookies.txt`:
> ```
> .tiktok.com	TRUE	/	FALSE	2147483647	sessionid	GIÁ_TRỊ_CỦA_BẠN
> ```

### Cách 2 — Extension trình duyệt

Cài extension [🍪 Get cookies.txt LOCALLY](https://github.com/kairi003/Get-cookies.txt-LOCALLY) → vào TikTok → Export cookies.

---

## 💻 Sử dụng CLI

```bash
uv run tiktok-uploader -v "video.mp4" -d "Mô tả video #fyp" -c cookies.txt
```

### Tham số đầy đủ

| Tham số | Viết tắt | Bắt buộc | Mô tả |
|---|---|---|---|
| `--video` | `-v` | ✅ | Đường dẫn file video |
| `--description` | `-d` | Không | Mô tả / caption |
| `--cookies` | `-c` | Không | File cookies |
| `--sessionid` | `-s` | Không | Session ID trực tiếp |
| `--schedule` | `-t` | Không | Thời gian lên lịch (ISO format) |
| `--visibility` | | Không | `everyone` / `friends` / `only_you` |
| `--cover` | | Không | Ảnh bìa (`.jpg`, `.png`) |
| `--product-id` | | Không | ID sản phẩm TikTok Shop |
| `--headless` | | Không | Chạy ẩn (không hiện browser) |
| `--proxy` | | Không | Địa chỉ proxy |

---

## 📦 Upload nhiều video

### Cách 1 — Batch script (`upload.bat`)

Mở file `upload.bat`, chỉnh đường dẫn video, rồi double-click để chạy:

```bat
uv run tiktok-uploader -v "C:\video\video1.mp4" -d "Mô tả 1 #fyp" -c cookies.txt
timeout /t 30 /nobreak
uv run tiktok-uploader -v "C:\video\video2.mp4" -d "Mô tả 2 #trending" -c cookies.txt
```

### Cách 2 — Python script (`upload_many.py`)

Chỉnh danh sách `VIDEOS` trong file `upload_many.py` rồi chạy:

```bash
uv run python upload_many.py
```

```python
VIDEOS = [
    {"path": "C:/video/video1.mp4", "description": "Mô tả #fyp"},
    {"path": "C:/video/video2.mp4", "description": "Video 2 #viral"},
]
```

---

## 🛠️ Tùy chọn nâng cao

### Hashtag & Mention

Hashtag và mention hoạt động khi **theo sau bởi dấu cách**. Hãy kiểm tra hashtag/tài khoản tồn tại trước khi post.

```bash
uv run tiktok-uploader -v video.mp4 -d "#fyp #viral @username " -c cookies.txt
```

### Lên lịch đăng

Thời gian theo **múi giờ UTC**. Phải đặt lịch **tối thiểu 20 phút** và **tối đa 10 ngày** trong tương lai.

```python
import datetime
from tiktok_uploader.upload import TikTokUploader

schedule = datetime.datetime(2025, 6, 1, 8, 0)  # UTC

uploader = TikTokUploader(cookies='cookies.txt')
uploader.upload_video('video.mp4', schedule=schedule)
```

### Ảnh bìa (Cover)

Hỗ trợ định dạng `.png`, `.jpg`, `.jpeg`.

```python
uploader = TikTokUploader(cookies='cookies.txt')
uploader.upload_video('video.mp4', cover='thumbnail.jpg')
```

### Quyền riêng tư

```bash
# Chỉ mình tôi xem
uv run tiktok-uploader -v video.mp4 -c cookies.txt --visibility only_you

# Bạn bè
uv run tiktok-uploader -v video.mp4 -c cookies.txt --visibility friends
```

### Duet / Stitch / Comment

Mặc định đều được **bật**. Tắt bằng Python:

```python
uploader.upload_video('video.mp4', comment=False, stitch=False, duet=False)
```

### Proxy

```python
proxy = {'host': '111.111.111.111', 'port': '8080'}
# Hoặc có xác thực:
# proxy = {'host': '...', 'port': '...', 'user': 'u', 'pass': 'p'}

uploader = TikTokUploader(cookies='cookies.txt', proxy=proxy)
uploader.upload_video('video.mp4')
```

### Product Link

Yêu cầu tài khoản TikTok Shop có sản phẩm showcase.

```bash
uv run tiktok-uploader -v video.mp4 -d "Mô tả" -c cookies.txt --product-id ID_SẢN_PHẨM
```

---

## 🐍 Dùng bằng Python

```python
from tiktok_uploader.upload import TikTokUploader

# Upload 1 video
uploader = TikTokUploader(cookies='cookies.txt')
uploader.upload_video('video.mp4', description='Mô tả của tôi #fyp')

# Upload nhiều video
videos = [
    {'path': 'video1.mp4', 'description': 'Video 1 #fyp'},
    {'path': 'video2.mp4', 'description': 'Video 2 #trending'},
]

uploader = TikTokUploader(cookies='cookies.txt')
failed = uploader.upload_videos(videos=videos)

for v in failed:
    print(f"❌ Thất bại: {v['path']}")

uploader.close()
```

### Dùng cookies dạng list

```python
cookies_list = [
    {
        'name': 'sessionid',
        'value': 'your_session_id_here',
        'domain': 'https://tiktok.com',
        'path': '/',
        'expiry': '12/31/2025, 00:00:00 AM'
    }
]

uploader = TikTokUploader(cookies_list=cookies_list)
uploader.upload_video('video.mp4')
```

---

## ⚠️ Lưu ý quan trọng

- **Không phải spam bot** — Tool này phù hợp để đăng video theo lịch, không phải flood liên tục
- **Giới hạn upload** — Nếu upload quá nhiều, TikTok có thể tạm block. Nghỉ vài tiếng giữa các lần
- **Cookies hết hạn** — Nếu gặp lỗi xác thực, hãy lấy lại file `cookies.txt` mới
- **Chỉ tài khoản của bạn** — Không sử dụng tool này cho tài khoản người khác

---

> Dựa trên [wkaisertexas/tiktok-uploader](https://github.com/wkaisertexas/tiktok-uploader) với các cải tiến: fix URL upload, cập nhật user-agent, xử lý modal popup và hỗ trợ upload nhiều video.
