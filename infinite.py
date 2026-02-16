import numpy as np
arr = np.array([1,2,np.inf,4,5,-np.inf,7,8])
print(np.isinf(arr)) 
#isinf function checks for both positive and negative infinity like 10*10000 OR 1/0C