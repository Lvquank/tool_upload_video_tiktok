@echo off
echo ========================================
echo     TikTok Multi-Video Uploader
echo ========================================

REM Thay đường dẫn video và mô tả bên dưới
REM Mỗi dòng là 1 video

uv run tiktok-uploader -v "C:\video\video1.mp4" -d "Mô tả video 1 #fyp" -c cookies.txt
echo.
echo Chờ 30 giây trước khi upload video tiếp theo...
timeout /t 30 /nobreak

uv run tiktok-uploader -v "C:\video\video2.mp4" -d "Mô tả video 2 #trending" -c cookies.txt
echo.
echo Chờ 30 giây...
timeout /t 30 /nobreak

uv run tiktok-uploader -v "C:\video\video3.mp4" -d "Mô tả video 3" -c cookies.txt

echo.
echo ========================================
echo     Hoàn thành tất cả video!
echo ========================================
pause
