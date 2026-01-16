# API 参考文档

## 核心类

### `bspmap.BSP`

`BSP` 类是库的核心，用于定义 B-Spline 映射。

#### `__init__(self, basis, size, control_points)`

初始化 BSP 映射。

* **参数**:
  * `basis` (`list[Basis] | tuple[Basis, ...]`): 每个维度的基函数对象列表。长度必须等于输入维度。
  * `size` (`list[int] | tuple[int, ...]`): 每个维度的网格大小。长度必须等于输入维度。
  * `control_points` (`np.ndarray`): 控制点张量。
    * 形状必须是 `(size[0] * size[1] * ... * size[D], output_dim)`。
    * 或者可以是多维形状，只要总元素数匹配。

#### `map(self, x)`

将输入点映射到输出空间。

* **参数**:
  * `x` (`np.ndarray`): 输入点张量，形状为 `(num_points, input_dimension)`。
* **返回**:
  * (`np.ndarray`): 输出点张量，形状为 `(num_points, output_dimension)`。

#### `get_weights(self, x)`

计算给定输入点的权重和控制点索引。这是一个低级接口，通常由 `map` 调用，但也可用于自定义插值逻辑。

* **参数**:
  * `x` (`np.ndarray`): 输入点张量。
* **返回**:
  * `tuple[np.ndarray, np.ndarray]`:
    * `weights`: 权重矩阵，形状 `(num_points, num_affected_cps)`。
    * `indices`: 扁平化的控制点索引矩阵，形状 `(num_points, num_affected_cps)`。

---

### `bspmap.Basis`

`Basis` 类表示一维 B-Spline 基函数。

#### `__init__(self, num_cps, degree)`

* **参数**:
  * `num_cps` (`int`): 控制点数量。
  * `degree` (`int`): B-Spline 的阶数（如 3 表示三次 B 样条）。

#### `get_weight(self, x)`

计算一维输入 x 的基函数权重。

* **参数**:
  * `x` (`np.ndarray`): 一维输入数组。
* **返回**:
  * `weights` (`np.ndarray`): 权重。
  * `indices` (`np.ndarray`): 对应的控制点索引。

---

## C++ 接口 (capi)

`bspmap.capi` 模块提供了到底层 C 函数的直接访问。这些函数通过 `ctypes` 暴露。通常用户不需要直接使用这些，但在进行底层调试或极高性能优化时可能会用到。

* `deboor_cox(...)`: 计算 Cox-de Boor 递归。
* `basis_derivative(...)`: 计算基函数导数。
* `find_interval(...)`: 查找节点区间。
* `compute_weight(...)`: 计算权重。
