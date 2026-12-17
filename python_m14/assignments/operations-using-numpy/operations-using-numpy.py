import numpy as np

arr = np.linspace(0, 9, 10, dtype=int)
print('Linearly spaced array from 0 to 9:')
print(arr)

new_arr = np.where(arr % 2 == 1, -1, arr)
print('Odd numbers replaced with -1:')
print(new_arr)
print('Original array is not changed:')
print(arr)

arr_2d = arr.reshape(2, 5)
print('Original array as a 2D array with two rows:')
print(arr_2d)

total = 0
for x in arr:
    if x % 2 == 0:
        total = total + x
print('Sum of all even numbers:', total)
