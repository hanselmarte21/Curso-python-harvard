Text = input("Escribe un texto: ")
result = ""

for letter in Text:
    if letter != " ":
        result = result + letter
       

print(result)