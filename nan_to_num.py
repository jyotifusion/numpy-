import numpy as np
arr=np.array([1,2,3,np.nan,5,np.nan,7,np.nan])
cleaned_arr = np.nan_to_num(arr, nan=100)
print(cleaned_arr)  # Output: [  1.   2.   3. 100.   5. 100.   7. 100.]