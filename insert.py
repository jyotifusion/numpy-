"""
np.insert(arr, index, values, axis=None)
array - original array
index - index before which values is to be inserted
values - values to be inserted  
axis - axis along which to insert values. if None, input array is flattened
axis = 0 -> insert rows
axis = 1 -> insert columns
"""
import numpy as np
arr = np.array([1,2,3,4,5,6,7,8,9])
new_arr = np.insert(arr, 1, 10,)  #flattened array
print(new_arr)


#2D array 
import numpy as np
arr_2d = np.array([[1,2,3],
                [4,5,6],
                [7,8,9]])
new_arr_2d = np.insert(arr_2d, 1, [3,4,5], axis=0)  #insert row before index 1
print(new_arr_2d)