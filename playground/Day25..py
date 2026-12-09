import numpy as np

# ===== 第一段：axis =====
x = np.array([[12, 15, 11, 14],
              [9, 10, 13, 12],
              [20, 18, 22, 16]])

print("shape:", x.shape)
print("全部加總:", x.sum())
print("每天總產量 axis=0:", x.sum(axis=0))
print("每台機器總產量 axis=1:", x.sum(axis=1))
print("每台機器平均:", x.mean(axis=1))
print("每台機器最高產量:", x.max(axis=1))
print("最高產量在第幾天:", x.argmax(axis=1))
print("標準差 ddof=0:", x.std())
print("標準差 ddof=1:", x.std(ddof=1))


# ===== 第二段：廣播 =====
print("每格加 100:\n", x + 100)

col_total = x.sum(axis=0)
print("每天總和:", col_total)
print("按欄正規化:\n", (x / col_total).round(3))

row_total = x.sum(axis=1, keepdims=True)
print("row_total 的 shape:", row_total.shape)
print("按列正規化:\n", (x / row_total).round(3))


# ===== 第三段：MCDM 練習 =====
s = np.array([[80, 65, 90],
              [70, 88, 75],
              [95, 72, 60],
              [60, 90, 85]])
w = np.array([0.5, 0.3, 0.2])

print("每個準則平均:", s.mean(axis=0))
print("每個方案平均:", s.mean(axis=1))
print("每個準則最高分的方案:", s.argmax(axis=0))

weighted = s * w
total = weighted.sum(axis=1)
print("加權後:\n", weighted)
print("加權總分:", total)
print("最佳方案:", total.argmax())

mn = s.min(axis=0)
mx = s.max(axis=0)
print("Min-Max 正規化:\n", ((s - mn) / (mx - mn)).round(2))

print("每個方案有幾個準則 >= 80:", (s >= 80).sum(axis=1))