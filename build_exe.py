#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
构建exe文件的脚本
"""

import os
import sys
import subprocess
import shutil

def install_requirements():
    """安装必要的依赖"""
    print("正在安装依赖包...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("依赖包安装完成！")
    except subprocess.CalledProcessError as e:
        print(f"安装依赖包失败: {e}")
        return False
    return True

def build_exe():
    """构建exe文件"""
    print("开始构建exe文件...")
    
    # PyInstaller命令参数
    cmd = [
        "pyinstaller",
        "--onefile",                    # 打包成单个exe文件
        "--console",                    # 显示控制台窗口
        "--name=proxy_simulator",       # exe文件名
        "--add-data=behavior_config.py;.",  # 包含配置文件
        "--hidden-import=bs4",          # 隐藏导入
        "--hidden-import=requests",     # 隐藏导入
        "--hidden-import=urllib3",      # 隐藏导入
        "--hidden-import=charset_normalizer",  # 隐藏导入
        "--hidden-import=idna",         # 隐藏导入
        "--hidden-import=certifi",      # 隐藏导入
        "--clean",                      # 清理临时文件
        "proxy_request.py"              # 主程序文件
    ]
    
    try:
        subprocess.check_call(cmd)
        print("exe文件构建完成！")
        return True
    except subprocess.CalledProcessError as e:
        print(f"构建exe文件失败: {e}")
        return False

def copy_config_files():
    """复制配置文件到dist目录"""
    print("复制配置文件...")
    try:
        # 复制配置文件
        if os.path.exists("behavior_config.py"):
            shutil.copy2("behavior_config.py", "dist/")
            print("配置文件复制完成！")
        
        # 复制README文件
        if os.path.exists("README.md"):
            shutil.copy2("README.md", "dist/")
            print("README文件复制完成！")
            
    except Exception as e:
        print(f"复制配置文件失败: {e}")
        return False
    return True

def main():
    """主函数"""
    print("=== 代理模拟器exe构建工具 ===")
    
    # 检查当前目录
    if not os.path.exists("proxy_request.py"):
        print("错误: 请在包含proxy_request.py的目录中运行此脚本")
        return
    
    # 安装依赖
    if not install_requirements():
        return
    
    # 构建exe
    if not build_exe():
        return
    
    # 复制配置文件
    if not copy_config_files():
        return
    
    print("\n=== 构建完成 ===")
    print("exe文件位置: dist/proxy_simulator.exe")
    print("配置文件位置: dist/behavior_config.py")
    print("说明文档位置: dist/README.md")
    print("\n使用方法:")
    print("1. 进入dist目录")
    print("2. 运行 proxy_simulator.exe")
    print("3. 根据需要修改 behavior_config.py 配置文件")

if __name__ == "__main__":
    main() 