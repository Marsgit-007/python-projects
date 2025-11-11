words = {
    "1": "Mi instituto se llama St Marks Catholic School. ",
    "2": "Es muy grande y antiguo.",
    "3": "Hay cerca de ochenta profesores y dos mil estudiantes.",
    "4": "Lo bueno es que tenemos muchas instalaciones como una piscina, un gimnasio, una biblioteca y un comedor",
    "5": "sin embargo lo malo es que no tenemos un campó de futbol y que mi instituto no tiene mucho dinero",
    "6": "En el pasado teníamos un salón de actors.",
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
