import numpy as np

m = np.array([[32, 10, 7], [25, 8, 6], [41, 14, 9], [28, 12, 8]])

a = np.array([10, 20, 30, 40, 50])
print(a[0], a[-1])
print(a[1:4])
print(a[:2], a[3:1])
print(a[::2])

print(m[2, 1])
print(m[0])
print(m[:, 0])
print(m[1:3, :2])
print(m[:, 0].shape, m[1:3, :2].shape)

price = m[:, 0]
print(price > 30)
print(price[price > 30])
print(m[price > 30])
print(m[price < 30] & (m[:, 2 >= 8]))
print((price > (30.0).sum()))

row = m[0]
row[0] = 99
print(m[0])
m[0, 0] = 32
safe = m[0].copy()
safe = m[0].copy
safe[0] = 99
print(m[0])

b = np.array([3, -1, 5, -3, -4])
b[b < 0] = 0
print(b)
