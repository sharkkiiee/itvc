s1 = input("Enter a string: ")
s2 = input("Enter a string: ")

print(''.join(sorted(set(s1)^set(s2))))