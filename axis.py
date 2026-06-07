import numpy as np
x=[[1,2,3],[4,5,6],[7,1,0]]
arr=np.array(x)
arr.sum(axis=0)
# arr.sum(axis=1)
arr.T
arr.flat

for item in arr.flat:
    print(item)
# arr.ndim   noof dimensions
# arr.size
arr.nbytes
one=np.array([4,6,7],[2,4,5])
# one.argmax() AS AA FUNCTION
# give index as max element
one.argsort()
arr.argmin()
# arr.argmax(axis=0 arr2=np.array([[1,5,9],
# [7,9,7],
# [6,4,8]
# ]))
ar+arr2
# but not with list but numpy allows matrix operations
# np.sqrt(arr)sq root
arr.sum()
arr.max()
arr.min(arr)
np.where(arr>5)
np.count_nonzero(arr)
np.nonzero(arr)
arr[1,2]=0
import sys
py_ar=[0,4,55,2]
np_ar=np.array(py_ar)
sys.getsizeof(1)+len(py_ar)
mport sys
ch_ar=[0,4,55,2]
np_ar=np.array(py_ar)
sys.getsizeof(1)+len(py_ar)
total_memory = np_ar.itemsize * np_ar.size
