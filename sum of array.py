my logic :
total = 0
for x in a:
    total = total + x

a = [1, 2, 3, 4, 5]

left = 0
right = len(a) - 1

while left < right:
    a[left], a[right] = a[right], a[left]
    left = left + 1
    right = right - 1

print(a)

time complexity is O(n)
