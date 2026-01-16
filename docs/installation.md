# 安装指南

`bspmap` 依赖于底层的 C++ 动态库来执行高性能计算。因此，安装过程分为两部分：编译 C++ 库和安装 Python 包。

## 先决条件

* **CMake**: 版本 3.15 或更高
* **C++ 编译器**:
  * Windows: MSVC (Visual Studio) 或 Clang
  * Linux: GCC 或 Clang
  * macOS: Clang (Xcode Command Line Tools)
* **Python**: 版本 3.8 或更高
* **Python 依赖**: `setuptools`, `numpy`, `build`

## 步骤 1: 获取源码

```bash
git clone https://github.com/your-repo/bspmap.git
cd bspmap
```

## 步骤 2: 编译 C++ 动态库

我们使用 CMake 来构建动态库。

### Windows

```powershell
# 创建构建目录
mkdir build
cd build

# 生成构建文件 (这里以 Visual Studio 为例，或者使用 Ninja)
cmake ..

# 编译 (Release 模式)
cmake --build . --config Release
```

编译完成后，你会在 `build/bin/Release/` 下找到 `bspmap.dll`。

### Linux / macOS

```bash
mkdir build
cd build

# 生成构建文件
cmake .. -DCMAKE_BUILD_TYPE=Release

# 编译
make -j4
```

编译完成后，你会在 `build/bin/` 或 `build/lib/` 下找到 `libbspmap.so` (Linux) 或 `libbspmap.dylib` (macOS)。

## 步骤 3: 放置动态库

Python 包需要能够找到这个动态库。目前的加载逻辑会在 `src/python/bspmap/bin/` 目录下查找。

请手动将编译好的库文件复制到该目录：

**Windows:**

```powershell
# 假设你在项目根目录
mkdir -p src/python/bspmap/bin
cp build/bin/Release/bspmap.dll src/python/bspmap/bin/
```

**Linux/macOS:**

```bash
mkdir -p src/python/bspmap/bin
cp build/bin/libbspmap.so src/python/bspmap/bin/
# 或
cp build/bin/libbspmap.dylib src/python/bspmap/bin/
```

## 步骤 4: 安装 Python 包

一旦动态库就位，就可以像安装普通 Python 包一样安装它。

**开发模式安装 (推荐用于开发):**

```bash
pip install -e .
```

**构建 Wheel 包:**

```bash
pip install build
python -m build
# 安装生成的 wheel
pip install dist/bspmap-*.whl
```

## 常见问题

**Q: 运行时报错 `FileNotFoundError: Could not find bspmap.dll ...`**
A: 请确保你已经将编译好的动态库文件复制到了 `bspmap/bin/` 文件夹下，并且文件名正确（Windows下是 `bspmap.dll`）。

**Q: 如何在不包含 C++ 源码的情况下分发?**
A: 可以在 CI/CD 流程中针对不同平台编译 wheel 包。生成的 wheel 包会包含已编译的动态库（需要正确配置 `setup.py` 或 `package_data` 使得 `.dll/.so` 被打包进 wheel）。
