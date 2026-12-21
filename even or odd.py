arr = [1, 4, 3, 6, 7, 8]
i = 0
j = len(arr) - 1

while i < j:
    if arr[i] % 2 == 0:
        i += 1
    elif arr[j] % 2 == 1:
        j -= 1
    else:
        arr[i], arr[j] = arr[j], arr[i]
        i += 1
        j -= 1

print(arr)

time complexity is O(n)

my logic is:
num = int(input( ))

if num % 2 == 0:
    print("Even")
else:
    print("Odd")
