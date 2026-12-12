def reverse_array(nums):
    left = 0
    right = len(nums) - 1
    
    while left < right:
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        right -= 1
    
    return nums

print(reverse_array([1, 2, 3, 4, 5]))
time complexity is O(n) for all two pointers O(n) is common.
