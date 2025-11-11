words = {
    "1": "Mi padre trabaja en la industria informática",
    "2": "Dice que le gusta su trabajo",
    "3": "Mi madre es una ama de casa y es muy trabajadora",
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
