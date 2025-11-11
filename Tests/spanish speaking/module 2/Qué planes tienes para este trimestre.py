words = {
    "1": "Este trimestre he decidido que voy a ir al club de ajedrez dado que quiero ser mejor.",
    "2": "Iré de expedición para mi premio de Duke of Edinburgh en verano",
    "3": "Cuando sea mayor, ingresaré al equipo de baloncesto",
    "5": "Leeré más libros en la biblioteca para mejorar mi vocabulariá",
    "6": "",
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
