import numpy as np

og_array = np.linspace(0, 9, 10, dtype=int)
modified_array = np.where(og_array % 2 != 0, -1, og_array)
reshaped_array = og_array.reshape(2, -1)

even_num = 0
for num in og_array:
    if num % 2 == 0:
        even_num += num

print("Original array:", og_array)
print("modified array:", modified_array)
print("2d remadee array:\n\n", reshaped_array)
print("Sum of all even numbers:", even_num)