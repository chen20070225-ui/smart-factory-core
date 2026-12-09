import numpy as np
#轉置
x = np.array([[12,15,11,14],
             [9,10,13,12],
             [20,18,22,16]])
print("x的shape:",x.shape)
print("x.T的shape",x.T.shape)
print("x.T:\n",x.T)

#*和@的差別

A = np.array([[4,1],
              [2,3]])

B = np.array([[1,0],
              [2,1]])

print("A和B(逐格相乘):\n",A*B)
print("A@B(矩陣乘法):\n",A@B)
print("B@A:\n",B@A)

#反矩陣

print("det(A):",np.linalg.det(A))
A_inv = np.linalg.inv(A)
print("A@A的反矩陣\n",A_inv)
print("A@A_inv:\n",A@A_inv)
print("是不是單位矩陣",np.allclose(A@A_inv,np.eye(2)))

#特徵值與特徵向量

vals,vecs = np.linalg.eig(A)
vals = vals.real
vecs = vecs.real
print("特徵值",vals)
print("特徵向量(每一欄是一個):\n",vecs)

v = vecs[:,0]
print("A@v:",A@v)
print("λ * v:", vals[0] * v)
print("除以v[0]:",v/v[0])

v2 = vecs[:,1]
print("v2除以v2[0]",v2/v2[0])