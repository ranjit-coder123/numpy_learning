import numpy as np


# print even odd using numpy

arr = np.arange(2,51)
even_arr = arr[arr%2 == 0]
odd_arr = arr[arr%2 == 1]
print(even_arr)
print(odd_arr)
print(arr)