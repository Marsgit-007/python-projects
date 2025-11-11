words = {
    "1": "Normalmente, juego al bádminton una vez a semana y me encanta jugar al baloncesto después de clase.",
    "2": "Tenía clases de natación cada semana sin embargo me hice alérgico al clora.",
    "3": "Si fuera rico, jugaría al golf despues del instituto todós los días",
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
