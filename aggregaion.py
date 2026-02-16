# to calculate aggregation functions like sum, mean, median, std, var ,max,min etc
#np.sum()=adds all the elements of array
#np.mean()=calculates mean of array
#np.median()=calculates median of array
#np.std()=calculates standard deviation of array    
#np.var()=calculates variance of array
#np.max()=gives maximum value from array
#np.min()=gives minimum value from array
import numpy as np
arr =  np.array([10,20,30,34,41,59])
print("Sum:",np.sum(arr))
print("Mean:",np.mean(arr))
print("Median:",np.median(arr))
print("Standard Deviation:",np.std(arr))
print("Variance:",np.var(arr))
print("Maximum:",np.max(arr))
print("Minimum:",np.min(arr))