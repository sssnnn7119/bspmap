# 测试与发布

## Python 测试

建议在独立虚拟环境安装 wheel，直接测试用户安装后看到的包。不要把 `src/python` 加入 `PYTHONPATH`。动态库由 CMake 安装到 wheel 内。

```bash
python -m pip install build pytest twine
python -m build
python -m twine check --strict dist/*
python -m pip install --force-reinstall --no-index --find-links dist --no-deps bspmap
python -m pip install "numpy>=2"
python -I -m pytest -q tests
```

`python -m build` 先构建源码包，再从源码包构建 wheel。请使用空的 dist 目录。测试覆盖基函数、周期接缝、端点、C API 权重、映射、导数有限差分、归档和自定义基函数。新增测试应使用 pytest 的 `test_*` 函数、固定输入或有种子的随机数，以及 `tmp_path` 或内存流。耗时测量应与数值回归测试分开。

## 独立 C++ 构建

```bash
cmake -S . -B build/native -DCMAKE_BUILD_TYPE=Release -DBUILD_TESTS=ON
cmake --build build/native --config Release --parallel 2
ctest --test-dir build/native -C Release --output-on-failure --no-tests=error
```

可添加 `-DCMAKE_DISABLE_FIND_PACKAGE_OpenMP=ON` 验证串行构建。C++ 的版本号直接读取 pyproject.toml 的项目版本。

## GitHub Actions

[release.yml](../.github/workflows/release.yml) 在 PR、推送到 master 或 main、手动触发和推送 v 开头的标签时运行。前面三种只构建和验包。五个原生运行器分别执行 CTest，再使用 cibuildwheel 从同一份源码包构建平台 wheel，并在隔离环境安装修复后的 wheel 运行 pytest。

| 目标 | GitHub 运行器 | wheel 平台标记 |
| --- | --- | --- |
| Linux x64 | ubuntu-24.04 | manylinux_*_x86_64 |
| Linux ARM64 | ubuntu-24.04-arm | manylinux_*_aarch64 |
| Windows x64 | windows-2022 | win_amd64 |
| Windows ARM64 | windows-11-arm | win_arm64 |
| macOS ARM64 | macos-15 | macosx_*_arm64 |

Python 通过 ctypes 调用 C ABI。使用 CPython 3.12 构建和测试，每个平台只发一个 `py3-none` wheel，支持的最低 Python 版本由项目元数据控制。全部通过后可下载 `verified-distributions`，其中包含五个 wheel 和一个源码包。

## 发布到 PyPI

首次发布前，在 GitHub 仓库的 Settings → Environments 中创建 `pypi`，建议只允许 `v*` 标签部署。在 [PyPI 项目发布设置](https://pypi.org/manage/project/bspmap/settings/publishing/) 中添加 GitHub Trusted Publisher。

| 字段 | 值 |
| --- | --- |
| Owner | `sssnnn7119` |
| Repository | `bspmap` |
| Workflow filename | `release.yml` |
| Environment | `pypi` |

发布时将 pyproject.toml 中的版本更新为未发布的三段版本号，运行 `uv lock` 并提交。先从 Actions 手动运行一次，确认通过后在同一提交上打标签。以 1.0.4 为例：

```bash
git tag v1.0.4
git push origin v1.0.4
```

只有推送与版本号一致的标签，且五个平台测试、Twine 检查和发布文件核对全部通过，才会使用 [PyPI Trusted Publishing](https://docs.pypi.org/trusted-publishers/using-a-publisher/) 发布。只有发布任务拥有 OIDC 令牌权限。不要重复使用已经发布的版本。
