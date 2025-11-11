words = {
    "1": "después de los exámenes me gustaría quedarme en mi escuela por dos años antes de ir a la universidad. ",
    "2": "He decidido estudiar biología, química y matemáticas. Las asignaturas son difíciles, pero creo que valdrán la pena. ",
    "3": "Personalmente me gustaria estudiar en la universidad cuando sea mayor porque creo que es muy importante desarrollar tus conocimientos.",
    "4": "",
    "5": "",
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
