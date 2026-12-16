def count_vowels(s):
    count = 0
    vowels = "aeiouAEIOU"

    for ch in s:
        if ch in vowels:
            count += 1

    return count

print(count_vowels("hello"))      # 2
print(count_vowels("education"))  # 5

my logic:
s="hello"
for x in s:
  if x in 'aeiou':
    print(len(x))

time complexity is O(n) because it is counting vowels and consonants.
  
