a=[1,2,3]
a.sort()
print((a[2]-1)*(a[1]-1))
#these is my logic I used in maximum product of two elements in an sorted array.
#time complexity is O(nlog n) because we used sorted method so use O(nlog n)
#leetcode version:
class Solution:
    def maxProduct(self, nums):
        nums.sort()
        return((nums[-1]-1)*(nums[-2]-1))
  # time complexity is same O(nlog n) because we used O(nlog n).
        
