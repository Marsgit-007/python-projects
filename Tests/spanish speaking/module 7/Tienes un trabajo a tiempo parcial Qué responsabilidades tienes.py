words = {
    "1": "El verano pasado trabajaba en una tienda de esquina. ",
    "2": "Era un dependiente y trabajaba para diez horas a semana. ",
    "3": "Limpiaba la puerta y el suelo.",
    "4": "Desafortunadamente no ganaba mucho dinero, pero era divertido",
    "5": "de momento, no tengo un trabajo a tiempo parcial dado que es tan difícil tener un trabajo con muchos exámenes ",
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
