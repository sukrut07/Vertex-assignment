s = input("Enter a string: ")

s = s.lower()

vowels = "aeiou"
count = 0

for ch in s:
    if ch in vowels:
        count += 1

print("Total number of vowels:", count)
