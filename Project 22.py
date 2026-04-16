def sort_binary_array(arr):
    left = 0
    for i in range(len(arr)):
        if arr[i] == 0:
            arr[i], arr[left] = arr[left], arr[i]
            left += 1
    return arr
my_arr = [1, 0, 1, 1, 0, 0, 1]
print(sort_binary_array(my_arr)) 



        