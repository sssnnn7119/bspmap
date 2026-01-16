# 开发指南

本指南旨在帮助开发者参与 `bspmap` 的开发和维护。

## 环境搭建

推荐使用 `uv` 或 `venv`创建一个虚拟环境：

```bash
python -m venv .venv
# 激活环境
# Windows
.venv\Scripts\activate
# Linux/macOS
source .venv/bin/activate

# 安装依赖
pip install -r requirements.txt  # 如果有
pip install numpy cffi pytest build
```

## 修改 C++ 代码

C++ 源码位于 `src/cpp`。

*   `src/cpp/include/`: 头文件接口。
*   `src/cpp/src/`: 具体实现。

如果你修改了 C++ 代码，必须重新编译动态库并复制到 Python 包目录才能生效。

每次修改后运行：
```bash
cd build
cmake --build . --config Release
cp bin/Release/bspmap.dll ../src/python/bspmap/bin/  # Windows
```

## 修改 Python 代码

Python 源码位于 `src/python`。

*   `bspmap/capi.py`: 定义了与 C++ 的 CFFI 接口。如果 C++ 的函数签名（在 `.h` 文件中）发生了变化，必须同步更新这里的 `ffi.cdef` 定义。

## 运行测试

使用 `pytest` 运行所有测试：

```bash
pytest tests/
```

确保在运行测试前已正确安装了包（`pip install -e .`）且动态库已更新。

## 添加新功能流程

1.  (可选) 在 C++ 中实现核心算法，并导出 C 兼容接口 (`extern "C"`).
2.  在 `src/python/bspmap/capi.py` 中添加对应的 CFFI 定义和 Python 包装函数。
3.  在 `src/python/bspmap/` 的上层类（如 `Basis` 或 `BSP`）中暴露新功能。
4.  编写测试用例。
5.  更新文档。
