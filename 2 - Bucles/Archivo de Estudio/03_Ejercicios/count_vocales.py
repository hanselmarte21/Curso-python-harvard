count = 0
word= input("Introduce una palabra: ")

for letter in word:
    if letter in ["a", "e", "i", "o", "u"]:
        count = count + 1

print(count)