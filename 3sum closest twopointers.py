class Solution:
    def threeSumClosest(self, nums, target):
        nums.sort()
        closest = nums[0] + nums[1] + nums[2]

        for i in range(len(nums) - 2):
            left = i + 1
            right = len(nums) - 1

            while left < right:
                total = nums[i] + nums[left] + nums[right]

                if abs(total - target) < abs(closest - target):
                    closest = total

                if total < target:
                    left += 1
                elif total > target:
                    right -= 1
                else:
                    return total
        return closest
    #two pointers also can be used for these problem previouly we used brute force now two pointers.
    #time complexity iss O(n^2). because for all two pointers, in which one outer+inner loop time complexity is O(n^2).
