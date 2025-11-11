words = {
    "1": "German",
    "2": "Specialised in which germ = which disease",
    "3": "Used chemical dye to “label” germs",
    "4": "1876 – found bacteria = Anthrax - 1st time",
    "5": "1882- found bacteria = Tuberculosis",
    "6": "Doctor and scientist",
    "7": "1883 - found bacteria = Cholera",
    "8": "Bacteria grows easier on Agar jelly",
    "9": "Developed way of photographing germs",
    "10": "Grew bacteria on potatoes = easier to study"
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
