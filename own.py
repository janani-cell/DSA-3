def count_vowels(word):
    vowels = "aeiouAEIOU"
    count = 0

    for letter in word:
        if letter in vowels:
            count = count + 1

    return count
print(count_vowels("hello"))  # 2
print(count_vowels("abc"))    # 1
print(count_vowels("xyz"))    # 0
print(count_vowels("AEIOU"))  # 5
#to count vowels in words.
#time complexity is O(n).
