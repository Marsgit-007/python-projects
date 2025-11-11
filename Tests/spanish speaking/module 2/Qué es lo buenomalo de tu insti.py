words = {
    "1": "Mi insti tiene muchas cosas buenas como buenos profesores",
    "2": "No obstante lo malo es que recibo demasiados deberes",
    "3": "Además las instalaciones son bastante antiquas.",
    "5": "Otro punto positivo es que el comedor sirve comida riquísima.",
    "6": "En general, mi instituto es geníal",
    "7": "",
    "8": "",
    "9": "",
    "10": ""
}

score = 0

for i in words:
    word = input(i + " : ")
    if words[i].lower().strip() == word.lower():
        print("correct")
        score += 1
    else:
        print("wrong")
        print(words[i])
        print(word)

print(str(score) + "/10")
