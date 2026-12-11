arr = [1, 2, 3, 4]

# these is my logic:
reversed_arr = arr[::-1]
print(reversed_arr)

# Using loop :
for i in range(len(arr)-1, -1, -1):
    print(arr[i])
  #time complexity is O(n) because linear data structure traversing we are!
