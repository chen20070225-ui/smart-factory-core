import numpy as np

# 1. list 與 array
lst = [1, 2, 3]
arr = np.array([1, 2, 3])
print(lst * 2)
print(arr * 2)
print(arr + 1)

# 2. 一維陣列的屬性
print(arr.shape, arr.ndim, arr.dtype)

# 3. 二維陣列（決策矩陣：3 個方案 x 2 個準則）
m = np.array([[250, 16], [200, 20], [300, 12]])
print(m)
print(m.shape, m.ndim, m.dtype)

# 4. dtype：整數 vs 小數
print(np.array([1, 2, 3]).dtype)
print(np.array([1.0, 2, 3]).dtype)
print(np.array([1, 2, 3], dtype=float))

# 5. 常用的建立方式
print(np.zeros((2, 3)))
print(np.arange(5))
print(np.ones(3))
