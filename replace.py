import numpy as np
arr = np.array([1,2,np.inf,4,5,-np.inf,7,8])
print(np.isinf(arr))
cleaned_arr = np.nan_to_num(arr, posinf=9999, neginf=-9999)
print(cleaned_arr)  # Output: [    1.     2. 9999.     4.     5. -9999.     7.     8.]