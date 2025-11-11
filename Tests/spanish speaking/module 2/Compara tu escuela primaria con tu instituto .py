words = {
    "1": "Tenía un campo de fútbol en mi escuela primaria pero mi escuela secundaria no tiene un campo de fútbol",
    "2": "Normalmente, la escuela primaria empezaba a los nuevo en punto sin embargo mi escuela secundaria empieza a las ocho y media",
    "3": "Mi secundaria es más difícil en comparación con mi escuela primaria",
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
