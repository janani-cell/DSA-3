#Here the question is:
#a="I Love DSA"
#output=3
a="I love DSA"
a1=a.split()
print(len(a1[-1]))
#these is my logic and it was correct!
#we write in leetcode in these way:
class Solution:
    def lengthOfLastWord(self, s):
        s1=s.split()
        return(len(s1[-1]))
time complexity is O(n) because it converts from strings to list know and visiting each element, it is linear data type.
