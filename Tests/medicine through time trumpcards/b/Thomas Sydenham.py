words = {
    "1": "Nickname = English Hippocrates",
    "2": "Born 1624 – studied at Oxford",
    "3": "1676 – “Observationes Medicae” - book",
    "4": "Keep notes – observe patient – take pulse",
    "5": "Said Four Humours not exist",
    "6": "Said God did not cause disease",
    "7": "Quinine to cure Malaria",
    "8": "Iron to treat Anemia", 
    "9": "Diseases could be classified into groups",
    "10": "Wrote first details of Scarlet Fever"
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
