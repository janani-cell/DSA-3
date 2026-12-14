def is_palindrome(s):
    left = 0
    right = len(s) - 1
    
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    
    return True

print(is_palindrome("madam"))    
print(is_palindrome("racecar"))  
print(is_palindrome("python"))   

my logic:
a="madam"
if a==a[::-1]:
  print("True")

time complexity is O(n)
