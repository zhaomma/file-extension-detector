@echo off
chcp 65001 >nul
:: 设置UTF-8编码以支持中文

:: 检查Python是否已安装
python --version >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo 错误: 未找到Python。请先安装Python 3.6或更高版本。
    pause
    exit /b 1
)

:: 检查是否安装了filetype库
python -c "import filetype" >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo 正在安装必要的依赖库...
    pip install filetype==1.2.0
    if %ERRORLEVEL% NEQ 0 (
        echo 错误: 安装依赖库失败。请手动安装filetype库。
        pause
        exit /b 1
    )
)

:: 提示用户输入目录
set /p input_dir=请输入要处理的目录路径: 

:: 检查目录是否存在
if not exist "%input_dir%" (
    echo 错误: 目录 "%input_dir%" 不存在。
    pause
    exit /b 1
)

:: 运行主程序
python main.py "%input_dir%"

pause
