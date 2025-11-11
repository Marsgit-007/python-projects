words = {
    "1": "Los institutos españoles y mi instituto son bastante parecidos",
    "2": "Ambos empiezan el instituto secundaria a la misma edad pero el instituto primaria empieza más tarde en España.",
    "3": "Mi amigo prefiere los institutos españoles porque son más divertidos",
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
