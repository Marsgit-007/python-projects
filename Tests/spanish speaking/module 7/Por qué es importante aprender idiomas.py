words = {
    "1": "En mi opinión pienso que es importante aprender idiomas por muchas razones",
    "2": "Por ejemplo, no solo te permite descubrir nuevas culturas, sino también te ayuda a mejorar tu lengua materna",
    "3": "Me encantaría aprender alemán",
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
