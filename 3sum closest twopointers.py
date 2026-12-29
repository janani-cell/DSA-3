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

also we can do:
a=[1,2,4,6]
target=3
for i in range(len(a)-2):
    left=i+1
    right=len(a)-1
    while left<right:
        total=a[i]+a[left]+a[right]
        if total<target:
            left+=1
       else:
           right-=1

    #two pointers also can be used for these problem previouly we used brute force now two pointers.
    #time complexity iss O(n^2). because for all two pointers, in which one outer+inner loop time complexity is O(n^2).
my logic:
a=[1,2,4,6]
target=3
left=0
right=len(a)-1
while left<right:
    if left<right:
        left+=1
return left


