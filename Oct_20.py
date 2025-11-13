import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
'''
arr1 = np.array(32)  #0-D
arr = np.array([[1,2,3],[1,2,3]])  #2-D
print('the 2nd element on 1st row is ', arr[0,2])
print(arry.dtype) # check the datatype of arr

arr = np.array(
    [1,2,3,4], ndmin = 5 #add layers to array
)
print(arr.ndim)# count the dimension of arr
'''


names = [1,2,3,4,5]
scores = [11,22,44,33,55]
df = pd.DataFrame({'name': names,'score': scores})
print(df)
