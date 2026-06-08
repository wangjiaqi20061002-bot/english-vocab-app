@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo 正在启动 English Vocabulary Assistant...
echo.
python main.py
if errorlevel 1 (
    echo.
    echo 程序运行出错！
    echo 请确保已安装 Python。
    pause
)
