"""
np.delete(arr, index, axis=None) 
"""
import numpy as np
arr = np.array([1,2,3,4,5,6,7,  8,9])
new_arr = np.delete(arr, 0) 
print(new_arr)

#2D array
import numpy as np
arr = np.array([[1,2,3],
                [4,5,6],
                [7,8,9]])
new_arr = np.delete(arr, 1, axis=0)
print(new_arr)