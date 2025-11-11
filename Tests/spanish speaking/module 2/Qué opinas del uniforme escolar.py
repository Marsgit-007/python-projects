words = {
    "1": "Pienso que el uniforme escolar es bueno porque así las diferencias económicas no son tan obvias.",
    "2": "Mi amigo piensa que el uniforme es feo y no comodo.",
    "3": "Ademas lo limita la individualidad. ",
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
