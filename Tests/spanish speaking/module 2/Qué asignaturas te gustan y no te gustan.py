words = {
    "1": "Tengo muchas asignaturas todos los días.",
    "2": "La verdad es que no me gusta la biología porque mi profesora es aburrida y no me gusta escribir mucho.",
    "3": "Me mola Español porque los idiomas son divertidos.",
    "5": "Me gustaba el dibujo pero ahora prefiero la musica.",
    "6": "En el futuro voy a estudiar el ingles porque es interesante.",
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
