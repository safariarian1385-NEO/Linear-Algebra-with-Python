import numpy as np
import scipy.stats as stats
array = np.array([[1, 2, 3], [4, 888, 6]])
print(array[1][1])
zero =np.zeros((6,6))
for i in range(6) :
    for j in range(6) :
        print(zero[i][j])
x =np.ones((2,2))*22
print(x)
#rint(array*2222)
#print(np.median(array))
print(np.std(array),np.sum(array),np.mean(array),np.var(x))
n=np.random.default_rng(seed=8)

c=n.random((5,994))
print(c)
xxx=np.random.default_rng(345)
ng=xxx.uniform(-114,555,9)
print(ng)
a = np.array([[0, 1, 2],
              [3, 4, 5],
              [6, 7, 8]])
sub_copy_a = a[2:4, 1:].copy()
sub_copy_a[0, 0] = 10
print(a)
