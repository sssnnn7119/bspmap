import numpy as np
import bspmap

# print current process PID
import os
print(f"Current PID: {os.getpid()}")
# input("Attach debugger and press Enter to continue...")

print(f"loaded dll path: {bspmap.capi._dll_path}")

# 获取版本
print(bspmap.get_version())

# 调试输出
bspmap.debug_print("测试消息")

# 计算 B-spline 基函数
knots = np.array([0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0], dtype=np.float64)
basis = bspmap.deboor_cox(knots, 4, 3)
print(basis)
print(basis.shape)


# 查找区间
x = np.arange(3.0, 4.0, 0.1)
interval_index = bspmap.find_interval(knots, 3, x)
print(f"Interval index for x={x}: {interval_index}")

# 计算权重
weights = bspmap.compute_weight(basis=basis, knot_vector=knots, x=x)
print(weights)