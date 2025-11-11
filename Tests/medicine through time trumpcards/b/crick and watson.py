words = {
    "1": "DNA =Known about since late 1880’s",
    "2": "1953 = structure of DNA",
    "3": "Double Helix",
    "4": "Proved DNA in every human cell",
    "5": "Helped by Franklin = x ray photo",
    "6": "1986 –Human Genome Project- finished 2001",
    "7": "HGP = what every gene does",
    "8": "HGP-18 countries involved",
    "9": "Both studied at Cambridge",
    "10": "Genetic conditions= Diabetes – Parkinson's"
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
