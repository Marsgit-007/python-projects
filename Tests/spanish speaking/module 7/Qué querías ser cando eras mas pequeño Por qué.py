words = {
    "1": "Cuando era más joven quería ser un bombero. ",
    "2": "Pensaba que seria un trabajo divertido, pero ahora me he dado cuenta de que es muy peligroso",
    "3": "",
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
