"""
构建后处理脚本：将编译好的 DLL 复制到 Python 包目录
在 pip install 之前运行此脚本
"""
import shutil
from pathlib import Path

# 项目根目录
ROOT = Path(__file__).parent

# 源文件位置（build 目录）
BUILD_DIRS = [
    ROOT / "build" / "bin" / "Release",      # MSVC Multi-config
    ROOT / "build" / "lib" / "Release",
    ROOT / "build" / "bin" / "Debug",
    ROOT / "build" / "lib" / "Debug",
    ROOT / "build" / "bin",                  # Single-config
    ROOT / "build" / "lib",
]

# 目标位置（Python 包目录）
TARGET_DIR = ROOT / "src"/ "python" / "bspmap" / "bin" 

# DLL 文件名
DLL_NAMES = ["bspmap.dll", "libbspmap.so", "libbspmap.dylib"]


def copy_dll():
    """查找并复制 DLL 到 Python 包目录"""
    TARGET_DIR.mkdir(parents=True, exist_ok=True)
    
    found = False
    for build_dir in BUILD_DIRS:
        if not build_dir.exists():
            continue
        
        for dll_name in DLL_NAMES:
            dll_path = build_dir / dll_name
            if dll_path.exists():
                target_path = TARGET_DIR / dll_name
                print(f"复制 \t{dll_path} \n-> \t{target_path}")
                shutil.copy2(dll_path, target_path)
                found = True
    
    if not found:
        print("警告：未找到编译的 DLL 文件！")
        print("请先运行：")
        print("  mkdir build && cd build")
        print("  cmake .. -DCMAKE_BUILD_TYPE=Release")
        print("  cmake --build . --config Release")
    else:
        print("DLL 复制成功！")


if __name__ == "__main__":
    copy_dll()
