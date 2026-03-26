s = input("Enter a sentence: ")
vowels = "aeiouAEIOU"

print(''.join(c for c in s if c not in vowels))