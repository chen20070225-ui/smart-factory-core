import numpy as np

# 1. 從 list 建立陣列：四台機器的加工時間（分鐘）
times = [3, 5, 2, 8]
a = np.array(times)
print(a, a.shape, a.dtype, a.ndim)

# 2. list 和陣列做同一件事，結果完全不同
print(times * 2)  # list：重複兩次
print(a * 2)  # 陣列：每個元素乘 2
print(times + [1, 1, 1, 1])  # list：接在後面
print(a + 1)  # 陣列：每個元素加 1

# 3. dtype 會自動選「能裝下全部資料」的型別
b = np.array([3, 5.5, 2])
print(b, b.dtype)

# 4. 二維陣列：2 個工單 × 3 台機器
c = np.array([[3, 5, 2], [4, 1, 6]])
print(c.shape, c.ndim)
print(c.sum(axis=0))  # 每台機器的總時間（往下加）
print(c.sum(axis=1))  # 每個工單的總時間（往右加）

# 5. 型別固定的代價：放小數進整數陣列會被截斷
a[0] = 9.7
print(a)

# 6. 常用統計和條件篩選
print(a.mean(), a.max())
print(a > 4)
print(a[a > 4])
