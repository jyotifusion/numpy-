import numpy as np
arr = np.array([[1, 2, 3], [4, 5, 6]])
stacked_arr = np.vstack((arr))
stacked_arr = np.hstack((arr))
print(stacked_arr)