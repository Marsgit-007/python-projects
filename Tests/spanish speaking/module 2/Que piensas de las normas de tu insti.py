words = {
    "1": "Desde mi punto de visto, las normas de insti son demasiado severas",
    "2": "Si fuera el director, quisiera no prohibir piercings en el insti dado que son elegantes y modernos",
    "3": "Por un lado, las normas restringen a los estudiantes sin embargo por otro lado forman la buena disciplina",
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
