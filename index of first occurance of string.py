class Solution:
    def strStr(self, haystack, needle):
        return(haystack.find(needle))
#these is one of the most easiest problem in dsa it is python problem in leetcode
#question is haystack = "sadbutsad"
#            needle = "sad"
#            Output: 0
#just use find method in string concept
two pointers:
class Solution:
    def strStr(self, haystack: str, needle: str):
        n = len(haystack)
        m = len(needle)
        
        # Edge case
        if m == 0:
            return 0
        
        # i = pointer for haystack, j = pointer for needle
        i = 0
        j = 0
        
        while i < n:
            if haystack[i] == needle[j]:
                i += 1
                j += 1
                
                # If we matched full needle, return start index
                if j == m:
                    return i - j
            else:
                # Mismatch: go back to next start position
                i = i - j + 1
                j = 0
        
        return -1
