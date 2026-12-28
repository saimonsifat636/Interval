import numpy as np
array1=np.array([0,10,20,40,60])
print(array1)
array2 = np.array([0, 40])
print("after checking each element: ", np.isin(array1, array2))