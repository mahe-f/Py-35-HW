import numpy as np

arr = np.linspace(0, 9, 10, dtype=int)
print("Original Array:")
print(arr)

new_arr = np.where(arr % 2 != 0, -1, arr)
print("\nArray after replacing odd numbers with -1:")
print(new_arr)

arr_2d = arr.reshape(2, 5)
print("\n2D Array (2 rows):")
print(arr_2d)

sum_even = 0
for x in arr:
    if x % 2 == 0:
        sum_even += x

print("\nSum of all even numbers:")
print(sum_even)