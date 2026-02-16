import numpy as np
arr=np.array([1,2,3,4,np.nan,6,np.nan])
print(np.isnan(arr))  # Output: [False False False False  True False  True]
#we can not compare nan with anything, even with itself
print(arr==np.nan)  # Output: [False False False False False False False]