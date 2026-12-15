# 安装 bspmap

## 安装平台 wheel

从 1.0.4 开始，发布的 wheel 包含与目标系统和 CPU 匹配的动态库。请使用 Python 3.10 或更新版本，并确保当前架构有兼容的 NumPy 2.x 及以上版本。Windows ARM64 推荐使用原生 ARM64 Python 3.12。

```bash
python -m pip install --upgrade pip
python -m pip install --only-binary=:all: "bspmap>=1.0.4"
python -c "import bspmap; print(bspmap.__version__, bspmap.capi._dll_path)"
```

| 系统 | 支持的 Python 进程架构 |
| --- | --- |
| Windows | x64、ARM64 |
| Linux，glibc | x86_64、aarch64 |
| macOS | arm64 |

pip 按 Python 进程架构选择 wheel。Linux 发布包在 manylinux_2_28 环境中构建。Windows 的 MSVC wheel 静态链接 C++ 运行库，不要求用户安装 OpenMP。Linux 默认启用 OpenMP，macOS 在编译工具链支持时启用。

## 从源码安装

本地编译需要支持 C++20 的编译器，例如 MSVC 2022、GCC 或 Apple Clang。安装前端会使用 scikit-build-core 和 CMake 构建动态库并放入包内的 `bspmap/bin`。

```bash
git clone https://github.com/sssnnn7119/bspmap.git
cd bspmap
python -m pip install .
```

普通安装将动态库放在当前环境的 `site-packages/bspmap/bin/`。开发时运行 `python -m pip install -e .`，构建会将动态库自动复制到源码目录 `src/python/bspmap/bin/`，Python 直接使用该目录中的库。更新 C++ 代码后重新执行安装命令并重启 Python 进程。测试和独立 C++ 构建见[开发指南](development.md)。
