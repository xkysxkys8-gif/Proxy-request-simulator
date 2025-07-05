@echo off
chcp 65001 >nul
echo ========================================
echo 代理模拟器exe构建工具
echo ========================================
echo.

echo 正在检查Python环境...
python --version >nul 2>&1
if errorlevel 1 (
    echo 错误: 未找到Python环境，请先安装Python
    pause
    exit /b 1
)

echo 正在安装依赖包...
pip install -r requirements.txt
if errorlevel 1 (
    echo 错误: 依赖包安装失败
    pause
    exit /b 1
)

echo.
echo 开始构建exe文件...
pyinstaller --onefile --console --name=proxy_simulator --add-data=behavior_config.py;. --hidden-import=bs4 --hidden-import=requests --hidden-import=urllib3 --hidden-import=charset_normalizer --hidden-import=idna --hidden-import=certifi --clean proxy_request.py

if errorlevel 1 (
    echo 错误: exe文件构建失败
    pause
    exit /b 1
)

echo.
echo 复制配置文件...
if exist behavior_config.py (
    copy behavior_config.py dist\ >nul
    echo 配置文件复制完成
)

if exist README.md (
    copy README.md dist\ >nul
    echo README文件复制完成
)

echo.
echo ========================================
echo 构建完成！
echo ========================================
echo exe文件位置: dist\proxy_simulator.exe
echo 配置文件位置: dist\behavior_config.py
echo 说明文档位置: dist\README.md
echo.
echo 使用方法:
echo 1. 进入dist目录
echo 2. 运行 proxy_simulator.exe
echo 3. 根据需要修改 behavior_config.py 配置文件
echo.
pause 