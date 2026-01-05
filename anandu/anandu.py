import numpy as np
arr=np.array([1,2,3,4])
print(arr)
print(type(arr))
print(len(arr))



arr2d=np.array([[1,2,3],[4,5,6]])
print(arr2d)

arr=np.arange(1,11)
print(arr)

arr=np.linspace(0,1,7)
print(arr)


arr=np.array([[1,2,3],[4,5,6]])
print(arr.ndim)
print(arr.shape)
print(arr.size)
print(arr.dtype)

arr=np.array([[1,2,3],[4,5,6],[7,8,9]])
print(arr.ndim)
print(arr.shape)
print(arr.size)
print(arr.dtype)




import numpy as np

a=np.zeros((3,3))
print(a)

a=np.ones((3,3))
print(a)


a=np.ones((3,3),dtype=int)
print(a)


a=np.eye(3)
print(a)

a=np.full((2,3,),5)
print(a)

a=np.full((10,10),10)
print(a)

a=np.random.rand(2,3)
print(a)

a=np.random.randint(1,10,(2,3))
print(a)

a=np.identity(3)
print(a)


arr=np.arange(1,7)
new_arr=arr.reshape(2,3)
print(new_arr)

arr=np.array([[1,2,3],[4,5,6]])
flat=arr.flatten()
print(flat)


a=np.arange(0,10,2)
print(a)