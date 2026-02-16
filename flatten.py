#to convert multi-dimensional array to 1d array
#flatten() -> copy
#.ravel() -> view
import numpy as np
arr = np.array([[1,2,3],
                [4,5,6],
                [7,8,9]])
flat_arr = arr.flatten()
ravel_arr = arr.ravel()
print(flat_arr)
print(ravel_arr)