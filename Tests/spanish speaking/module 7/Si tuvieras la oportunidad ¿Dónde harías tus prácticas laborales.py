words = {
    "1": "Si fuera rico, haría mis prácticas laborales en una oficina en España con mi primo",
    "2": "Pienso que podría aprender a ser organizada y puntual",
    "3": "Además, quizás podría mejorar mi español para aumentar mis perspectivas laborales en el futuro",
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
